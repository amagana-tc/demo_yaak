#!/usr/bin/env python3
"""Genera la documentación MkDocs de un workspace de Yaak y enlaza cada Info con su página.

Es genérico: sirve para cualquier colección de Yaak. docs-site/tool/ (este archivo, los
scripts, el tema y el manual) es igual en todos los proyectos y se puede sustituir entera por una
versión nueva. Todo lo específico de un proyecto va en docs-site/config/ (todo opcional):
  sitio.yml           general: datos del sitio, aspecto, portada y textos
  sections/*.yml     una por sección del sitio, todas con la misma estructura; "type" indica su fuente:
                        yaak        la colección de Yaak (la API)
                        auto        una carpeta de content/: todo se publica (.md) o se enlaza (.pdf)
                        list        una carpeta de content/: solo las páginas que se enumeran
  theme/               estilos (extra.css) y favicon que sustituyen a los de tool/theme/
La colección de Yaak no necesita ninguna información adicional.

Estructura de docs-site/:
  tool/ la herramienta (reutilizable): generate.py, update-docs.sh, docker-compose.yml,
               theme/ (por defecto), sections/ y manual/ (secciones que aporta la propia herramienta)
  config/      configuración del proyecto
  content/    contenido escrito a mano: una carpeta por sección (type auto: .md publicados y
               .pdf enlazados; type list: menú explícito). La de la API (api/) solo guarda los
               diagramas que inserta su configuración: no es una sección aparte. Los archivos
               sueltos (glosario.md) tampoco son secciones.
  build/    resultado: docs/, mkdocs.yml y site/. Se borra y se recrea; no se edita.

El script:
  1. Añade (o actualiza) al principio de la Info de cada recurso de Yaak un enlace a su página:
         > **Documentación:** [Título](URL)
  2. Genera docs-site/build/docs/ y docs-site/build/mkdocs.yml con la navegación.
  3. Si se configura, mantiene las mismas descripciones en una exportación JSON de Yaak.

Es idempotente: se puede ejecutar tantas veces como se quiera.

Uso:
    python3 docs-site/tool/generate.py
    DOCS_BASE_URL=https://docs.ejemplo.com python3 docs-site/tool/generate.py
(lo normal es usar docs-site/update-docs.sh, que además compila y comprueba el sitio)

Después de ejecutarlo, vuelve a abrir el workspace en Yaak si ha cambiado alguna descripción.
"""
import copy
import datetime
import glob
import json
import os
import re
import shlex
import shutil
import subprocess
import unicodedata

import yaml

import openapi                                                  # tool/openapi.py

TOOL_DIR = os.path.dirname(os.path.abspath(__file__))          # docs-site/tool/ (reutilizable)
SITE_DIR = os.path.dirname(TOOL_DIR)                           # docs-site/
WS_DIR = os.path.dirname(SITE_DIR)                             # raíz del repositorio (yaak.*.yaml)
CONFIG_DIR = os.path.join(SITE_DIR, "config")                  # configuración del proyecto
STATIC_DIR = os.path.join(SITE_DIR, "content")                 # contenido escrito a mano
OUT_DIR = os.path.join(SITE_DIR, "build")                      # resultado (se recrea)
DOCS_DIR = os.path.join(OUT_DIR, "docs")
GLOSSARY_PATH = os.path.join(STATIC_DIR, "glosario.md")        # términos con tooltip en todas las páginas
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")

# Bloque de enlace que se añade a las descripciones (y se quita al generar las páginas)
LINK_RE = re.compile(r"\A> \*\*Documentación:\*\* \[[^\]]*\]\([^)]*\)\n*")
FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)

# ================================================================ configuración
# docs-site/config/, todo opcional. Valores por defecto genéricos, sin nada de un proyecto concreto.
#   sitio.yml           general: datos, aspecto, portada y textos
#   sections/*.yml     una por sección, con la misma estructura (ver SECTION_COMMON y SECTION_BY_TYPE)
#   theme/               extra.css y favicon.svg
DEFAULTS = {
    "sitio.yml": {
        "name": None,                     # None -> "<workspace> · Documentación"
        "description": None,
        "base_url": "http://localhost:8086",
        "language": "es",
        "primary_color": "indigo",
        "accent_color": "deep orange",
        "links": [],
        "home": {
            "intro_until": None,     # título "## ..." en el que se corta la Info del workspace
            "buttons": [],
        },
        "texts": {},
    },
}
# Claves comunes a todas las secciones: cómo se presentan en el sitio
SECTION_COMMON = {
    "type": None,                           # yaak | auto | list
    "publish": True,                       # false: la sección no se publica (salvo la de tipo yaak)
    "tab": None,                        # nombre de la pestaña del menú
    "title": None,                         # título de su página principal; None -> pestaña
    "order": 50,                            # orden en el menú y en la portada (menor = antes)
    "description": None,                    # texto de su página principal
    "home": {"show": True, "summary": None},   # su caja y su bloque en la portada
    "origin": {"title": None, "color": None, "icon": "folder-text-outline"},  # cabecera de sus páginas
    "tag": None,                       # etiqueta que se añade a sus páginas
}
# Claves propias de cada tipo
SECTION_BY_TYPE = {
    "yaak": {                               # la colección de Yaak (yaak.*.yaml de la raíz del repositorio)
        "tab": "API", "title": "Documentación de la API", "order": 0,
        "home": {"show": True, "summary": "Una página por carpeta y petición de la colección, generada desde la **Info de Yaak**."},
        "origin": {"title": "Documentación de la API · generada desde Yaak", "color": "#3949ab", "icon": "api"},
        "tag": "API",
        "folder": None,                    # su contenido de content/ (diagramas); None -> el nombre del archivo
        "json_export": None,           # exportación JSON de Yaak que se mantiene con las mismas descripciones
        "tour": None,                  # diagrama de la portada y de la página principal de la sección
        "groups": [],
        "default_icon": "folder-outline",
        "icons": {},
        "diagrams": {},
        "admonitions": [],
        "openapi": {                        # especificación OpenAPI descargable desde la página de la API
            "publish": True,
            "file": None,                # uno propio en content/<carpeta>/ (se publica tal cual); si no
                                            # se indica y existe openapi.yaml/.yml/.json, se usa ese
            "environment": None,                # entorno de Yaak para resolver las URL (nombre o ID); None -> el primero
            "title": None,                 # título de la especificación; None -> el del sitio
            "version": "1.0.0",
        },
    },
    "auto": {                         # una carpeta de content/: todo se publica
        "folder": None,                    # None -> el nombre del archivo de configuración
        "relations": True,                 # sus .md pueden aparecer en carpetas de la API ("folders:")
        "pdfs": {},
    },
    "list": {                              # una carpeta de content/: solo las páginas de "pages"
        "folder": None,
        "index": "index.md",
        "relations": False,
        "pdfs": {},
        "pages": [],
    },
}
# Colores para las secciones que no indican el suyo
SECTION_COLORS = ["#00897b", "#607d8b", "#8e24aa", "#f4511e", "#039be5", "#6d4c41"]

# Avisos predeterminados: títulos "## ..." de la Info que se muestran como avisos de colores
DEFAULT_ADMONITIONS = [
    ("Nota técnica", "info"), ("Nota", "note"), ("Truco", "tip"), ("Consejo", "tip"),
    ("A tener en cuenta", "warning"), ("Atención", "warning"), ("Limitaciones", "warning"),
    ("Seguridad", "danger"), ("Requisito", "note"), ("Ejemplo", "example"),
    ("Casos de uso", "example"), ("Resultado", "success"),
]

# Textos fijos del sitio (se pueden cambiar en sitio.yml, clave "texts")
TEXTOS = {
    "tab_home": "Inicio",
    "tab_api": "API",
    "group_others": "Otros",
    "origin_api": "Documentación de la API · generada desde Yaak",
    # Cabecera de origen de cada página: siempre "Fuente: <archivo o carpeta>. Para cambiarla, ..."
    "origin_api_folder": "Fuente: la **Info de la carpeta** en Yaak (`{path}`). Para cambiarla, edita la Info en Yaak y regenera.",
    "origin_api_request": "Fuente: la **Info de la petición** en Yaak (`{path}`). Para cambiarla, edita la Info en Yaak y regenera.",
    "origin_api_index": "Fuente: la colección de Yaak (`yaak.*.yaml`); la lista de carpetas se genera sola. Para cambiarla, edita la colección en Yaak y regenera.",
    "origin_section_page": "Fuente: `{path}`. Para cambiarla, edita ese archivo y regenera.",
    "origin_section_index": "Fuente: la carpeta `{path}/`; la lista se genera sola. Para cambiarla, añade, quita o edita archivos de esa carpeta y regenera.",
    # Índice generado de la raíz de una sección: la lista sale de la carpeta; el título y el texto, de su configuración
    "origin_section_root": ("Fuente: la carpeta `{path}/` (la lista, que se genera sola) y `{config}` (el título y el "
                            "texto: claves `title` y `description`). Para cambiarla, edita esos archivos y regenera."),
    "origin_section_root_no_config": ("Fuente: la carpeta `{path}/` (la lista, que se genera sola). El título y el texto "
                                       "son los de por defecto: para cambiarlos, crea `{config}` con las claves `title` "
                                       "y `description` y regenera."),
    "section_intro": "Se publica sola: basta con dejar el archivo en la carpeta `{folder}/` y regenerar.",
    "api_title": "Documentación de la API",
    "home_kinds": "Este sitio reúne **{n} tipos de documentación**, cada uno con su color:",
    "home_box_api": "Una página por carpeta y petición de la colección, generada desde la **Info de Yaak**.",
    "home_see_api": "Ver la API",
    "openapi_title": "Especificación OpenAPI",
    "openapi_button": "Descargar {file}",
    "openapi_own": "Especificación OpenAPI de la API. Se puede importar en Postman, Insomnia, Yaak o Swagger UI.",
    "openapi_generated": ("Especificación **generada a partir de la colección de Yaak**. "
                         "Incluye las rutas, los parámetros, los cuerpos de ejemplo y el tipo de autenticación de "
                         "cada petición, pero **no las respuestas**, que la colección no guarda. Se puede importar "
                         "en Postman, Insomnia, Yaak o Swagger UI."),
    "openapi_home": "Descargar la especificación OpenAPI",
    "home_see_section": "Ver",
    "contents": "Contenido",
    "diagram": "Diagrama",
    "related": "Documentación relacionada",
    "details": "Detalles",
    "tab_request": "Petición",
    "tab_curl": "cURL",
    "tab_yaml": "YAML ({file})",
    "parameters": "Parámetros",
    "headers": "Cabeceras",
    "authentication": "Autenticación",
    "body": "Body",
    "body_form": "Body (formulario)",
    "type_label": "Tipo",
    "active": "Activo",
    "active_f": "Activa",
    "name_label": "Nombre",
    "value_label": "Valor",
    "none_label": "*Ninguno.*",
    "curl_note_title": "Variables sin resolver",
    "curl_note": ("Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los "
                  "valores reales, usa **Copy as Curl** en Yaak."),
    "yaak_id": "ID en Yaak",
    "docs_folder": "Carpeta de documentación",
    "pdf_summary": "PDF · {size} · se abre en una pestaña nueva",
    "tag_api": "API",
    "workspace_link_title": "Inicio",
    # Fecha de actualización de cada página ("Actualizado: 14 de diciembre de 2026")
    "months": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
              "septiembre", "octubre", "noviembre", "diciembre"],
    "date_format": "{day} de {month} de {year}",
    "copyright": "Generado desde las descripciones de Yaak con <code>docs-site/tool/generate.py</code>",
}
AUTH_NAMES = {None: "Heredada de la carpeta o del workspace", "none": "Sin autenticación",
              "bearer": "Bearer token", "basic": "Basic", "apikey": "API Key", "jwt": "JWT",
              "oauth2": "OAuth 2.0", "oauth1": "OAuth 1.0", "aws": "AWS Signature", "ntlm": "NTLM",
              "digest": "Digest"}


def deep_merge(base, override):
    out = copy.deepcopy(base)
    for k, v in (override or {}).items():
        out[k] = deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def read_yaml(path):
    if not os.path.isfile(path):
        return {}
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


_SITIO_RAW = read_yaml(os.path.join(CONFIG_DIR, "sitio.yml"))
SITIO = deep_merge(DEFAULTS["sitio.yml"], _SITIO_RAW)
T = {**TEXTOS, **(SITIO["texts"] or {})}

warnings = []


def warn(msg):
    if msg not in warnings:
        warnings.append(msg)


# Nombres anteriores (en español) de las claves y valores: se avisa con el nombre nuevo
OLD_KEYS = {
    "nombre": "name", "descripcion": "description", "url_base": "base_url", "idioma": "language",
    "color_principal": "primary_color", "color_acento": "accent_color", "enlaces": "links", "icono": "icon",
    "portada": "home", "introduccion_hasta": "intro_until", "botones": "buttons", "texto": "text",
    "destino": "target", "principal": "primary", "textos": "texts", "tipo": "type", "modo": "type",
    "publicar": "publish", "pestana": "tab", "titulo": "title", "orden": "order", "mostrar": "show",
    "resumen": "summary", "resumen_portada": "home.summary", "origen": "origin", "etiqueta": "tag",
    "carpeta": "folder", "exportacion_json": "json_export", "recorrido": "tour", "grupos": "groups",
    "carpetas": "folders", "icono_por_defecto": "default_icon", "iconos": "icons", "diagramas": "diagrams",
    "avisos": "admonitions", "archivo": "file", "entorno": "environment", "indice": "index",
    "relaciones": "relations", "paginas": "pages", "ruta": "path", "tarjeta": "card",
}
OLD_TYPES = {"automatico": "auto", "lista": "list"}
FREE_MAPS = {"icons", "diagrams", "pdfs"}            # sus claves son rutas, no nombres de clave
LIST_ITEM_KEYS = {                                   # claves de los elementos de las listas
    "groups": {"name", "folders"}, "pages": {"path", "title", "icon", "summary", "card"},
    "admonitions": {"title", "type"}, "buttons": {"text", "icon", "target", "primary"},
    "links": {"icon", "url", "name"},
}


def check_keys(raw, allowed, where):
    """Avisa de las claves que no existen (p. ej. las de antes, en español, o una errata)."""
    def unknown(key, place):
        hint = OLD_KEYS.get(key)
        warn(f"{place}: la clave '{key}' no existe" + (f" (ahora se llama '{hint}')" if hint else ""))
    for key, value in (raw or {}).items():
        if key not in allowed:
            unknown(key, where)
        elif key == "texts":
            for t in value or {}:
                if t not in TEXTOS:
                    warn(f"{where}: texts: el texto '{t}' no existe (lista en TEXTOS, en tool/generate.py)")
        elif key in FREE_MAPS:
            continue
        elif key in LIST_ITEM_KEYS and isinstance(value, list):
            for item in value:
                for k in (item or {}) if isinstance(item, dict) else ():
                    if k not in LIST_ITEM_KEYS[key]:
                        unknown(k, f"{where}: {key}")
        elif isinstance(allowed[key], dict) and isinstance(value, dict):
            check_keys(value, allowed[key], f"{where}: {key}")


check_keys(_SITIO_RAW, DEFAULTS["sitio.yml"], "sitio.yml")


def section_config(name, raw):
    """Configuración de una sección con sus valores por defecto (comunes y de su tipo)."""
    raw = dict(raw or {})
    kind = raw.get("type") or "auto"
    if kind in OLD_TYPES:
        warn(f"sections/{name}.yml: type '{kind}' ahora se llama '{OLD_TYPES[kind]}'")
        kind = OLD_TYPES[kind]
    if kind not in SECTION_BY_TYPE:
        warn(f"sections/{name}.yml: type '{kind}' no existe (yaak, auto o list); se usa 'auto'")
        kind = "auto"
    allowed = deep_merge(SECTION_COMMON, SECTION_BY_TYPE[kind])
    check_keys(raw, allowed, f"sections/{name}.yml")
    cfg = deep_merge(allowed, raw)
    cfg["type"], cfg["nombre_config"] = kind, name
    return cfg


def read_section_files(folder):
    """Archivos de configuración de secciones de una carpeta: nombre (sin .yml) -> contenido."""
    if not os.path.isdir(folder):
        return {}
    return {os.path.splitext(f)[0]: read_yaml(os.path.join(folder, f))
            for f in sorted(os.listdir(folder)) if f.endswith((".yml", ".yaml"))}


# Secciones de la herramienta (tool/sections/, p. ej. su manual; su carpeta está en
# tool/) y del proyecto (config/sections/, carpetas en content/). Un archivo del proyecto
# con el mismo nombre que uno de la herramienta lo completa o lo cambia (p. ej. publish: false).
SECTIONS_CFG_DIR = os.path.join(CONFIG_DIR, "sections")
TOOL_SECTION_FILES = read_section_files(os.path.join(TOOL_DIR, "sections"))
SECTION_FILES = {n: copy.deepcopy(c or {}) for n, c in TOOL_SECTION_FILES.items()}
for _n, _c in read_section_files(SECTIONS_CFG_DIR).items():
    SECTION_FILES[_n] = deep_merge(SECTION_FILES[_n], _c or {}) if _n in SECTION_FILES else _c

# La sección de tipo yaak (la API). De momento se admite una; sin archivo, valores por defecto.
_yaak = [n for n, c in SECTION_FILES.items() if (c or {}).get("type") == "yaak"]
if len(_yaak) > 1:
    warn(f"secciones: hay varias secciones de tipo yaak ({', '.join(_yaak)}); de momento solo se admite una: se usa '{_yaak[0]}'")
API = section_config(_yaak[0], SECTION_FILES[_yaak[0]]) if _yaak else section_config("api", {"type": "yaak"})
for _n in _yaak[1:]:
    SECTION_FILES.pop(_n)
T["tab_api"] = API["tab"]
T["origin_api"] = API["origin"]["title"]
T["api_title"] = API["title"]
T["home_box_api"] = API["home"]["summary"] or ""
API_CFG_NAME = API["nombre_config"]
# Contenido escrito a mano de la API (diagramas): content/<carpeta>/. No es una sección aparte.
API["folder"] = API["folder"] or API_CFG_NAME
API_STATIC_DIR = os.path.join(STATIC_DIR, API["folder"])

BASE_URL = (os.environ.get("DOCS_BASE_URL") or SITIO["base_url"]).rstrip("/")


# ================================================================ fechas de actualización
# build/ no se versiona, así que la fecha de cada página sale de su FUENTE y se escribe en su
# cabecera (revision_date, que Material muestra al pie): el updatedAt de Yaak en la API y, en las
# secciones, el último commit del archivo (o su fecha de modificación si tiene cambios sin commit).
def format_date(dt):
    return T["date_format"].format(day=dt.day, month=T["months"][dt.month - 1], year=dt.year)


def yaak_date(model):
    """Fecha de un recurso de Yaak (updatedAt, p. ej. 2026-12-14T10:00:00.123456)."""
    try:
        return format_date(datetime.datetime.fromisoformat(str(model.get("updatedAt", ""))[:19]))
    except ValueError:
        return None


def _git(*args):
    try:
        out = subprocess.run(["git", "-C", WS_DIR, "-c", "core.quotePath=false", *args],
                             capture_output=True, text=True, timeout=30)
        return out.stdout if out.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


_GIT_STATUS = _git("status", "--porcelain", "--untracked-files=all", "--", os.path.relpath(SITE_DIR, WS_DIR))
_UNCOMMITTED = {line[3:].split(" -> ")[-1].strip('"') for line in (_GIT_STATUS or "").splitlines()}


def source_date(path):
    """Fecha de un archivo escrito a mano: su último commit; si tiene cambios sin commit o no hay
    git, su fecha de modificación."""
    rel = os.path.relpath(path, WS_DIR).replace(os.sep, "/")
    if _GIT_STATUS is not None and rel not in _UNCOMMITTED:
        out = _git("log", "-1", "--format=%ct", "--", rel)
        if out and out.strip():
            return format_date(datetime.datetime.fromtimestamp(int(out.strip())))
    return format_date(datetime.datetime.fromtimestamp(os.path.getmtime(path)))

# Avisos: los del proyecto y los predeterminados; los títulos más largos se comparan antes
ADMONITIONS = sorted([(a["title"], a["type"]) for a in API["admonitions"]] + DEFAULT_ADMONITIONS,
                     key=lambda a: -len(a[0]))

def read_api_file(rel, origen):
    """Lee un archivo de la API indicado en su configuración (diagramas), relativo a content/<carpeta>/."""
    path = os.path.join(API_STATIC_DIR, rel)
    if not os.path.isfile(path):
        warn(f"{origen}: no existe el archivo 'content/{API['folder']}/{rel}'")
        return ""
    with open(path, encoding="utf-8") as fh:
        return fh.read().strip()


# ================================================================ YAML sin convertir fechas
class _Loader(yaml.SafeLoader):
    """Carga las fechas como texto para reescribirlas tal cual (Yaak es estricto con el formato)."""


_Loader.yaml_implicit_resolvers = {
    k: [r for r in v if r[0] != "tag:yaml.org,2002:timestamp"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


class _Dumper(yaml.SafeDumper):
    """Textos multilínea como bloque literal (|-), igual que los escribe Yaak: diffs legibles."""


def _str_representer(dumper, value):
    if "\n" in value:
        return dumper.represent_scalar("tag:yaml.org,2002:str", value, style="|")
    return dumper.represent_scalar("tag:yaml.org,2002:str", value)


_Dumper.add_representer(str, _str_representer)


def load(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.load(fh, Loader=_Loader)


def dump(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        yaml.dump(data, fh, Dumper=_Dumper, allow_unicode=True, sort_keys=False, width=10**9)


# ================================================================ utilidades
def slug(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text or "sin-nombre"


def strip_link(desc):
    return LINK_RE.sub("", desc or "")


def with_link(desc, title, url):
    return f"> **Documentación:** [{title}]({url})\n\n" + strip_link(desc).lstrip("\n")


def md_cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def fence(text, lang=""):
    ticks = "````" if "```" in text else "```"
    return f"{ticks}{lang}\n{text}\n{ticks}"


def indent(text, n=4):
    return "\n".join((" " * n + line) if line.strip() else "" for line in text.split("\n"))


def split_front(text):
    m = FRONT_RE.match(text)
    if not m:
        return {}, text
    return (yaml.safe_load(m.group(1)) or {}), text[m.end():]


def summary(desc, limit=150):
    """Primera frase útil de una descripción (para las tarjetas)."""
    for line in strip_link(desc).split("\n"):
        line = line.strip()
        if line and not line.startswith(("#", "|", "```", ">", "-", "!!!", "<")):
            line = re.sub(r"[*`]", "", line)
            return line if len(line) <= limit else line[: limit - 1].rsplit(" ", 1)[0] + "…"
    return ""


def admonitionize(desc):
    """Convierte secciones '## Título' conocidas en avisos de MkDocs Material (!!! tipo "Título")."""
    out, in_fence, current = [], False, None
    for line in desc.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
        if not in_fence and line.startswith("## "):
            title = line[3:].strip()
            kind = next((k for prefix, k in ADMONITIONS if title.startswith(prefix)), None)
            current = kind
            if kind:
                out.append(f'!!! {kind} "{title}"')
                out.append("")
                continue
        out.append(("    " + line if line.strip() else "") if current else line)
    return "\n".join(out)


def rel_from(from_page, to_path):
    return os.path.relpath(to_path, os.path.dirname(from_page) or ".")


# ================================================================ leer el workspace
models = {}
for path in sorted(glob.glob(os.path.join(WS_DIR, "yaak.*.yaml"))):
    m = load(path)
    m["_path"] = path
    models[m["id"]] = m

workspace = next(m for m in models.values() if m["model"] == "workspace")
folders = {i: m for i, m in models.items() if m["model"] == "folder"}
requests = {i: m for i, m in models.items() if m["model"] == "http_request"}


def children(parent_id):
    subs = sorted((f for f in folders.values() if f.get("folderId") == parent_id), key=lambda f: f.get("sortPriority", 0))
    reqs = sorted((r for r in requests.values() if r.get("folderId") == parent_id), key=lambda r: r.get("sortPriority", 0))
    return subs, reqs


top, _ = children(None)


def find_model(ref, candidates):
    """Busca un recurso por ID o por nombre exacto."""
    ref = str(ref)
    return candidates.get(ref) or next((m for m in candidates.values() if m["name"] == ref), None)


page = {}   # id -> ruta relativa del .md


def assign_pages(parent_id, base):
    subs, reqs = children(parent_id)
    for f in subs:
        d = f"{base}{slug(f['name'])}/"
        page[f["id"]] = d + "index.md"
        assign_pages(f["id"], d)
    for r in reqs:
        page[r["id"]] = f"{base}{slug(r['name'])}.md"


assign_pages(None, "")
page[workspace["id"]] = "index.md"
API_ID = "__api__"
page[API_ID] = "api/index.md"


def url_of(model_id):
    p = page[model_id]
    p = p[: -len("index.md")] if p.endswith("index.md") else p[: -len(".md")] + "/"
    return f"{BASE_URL}/{p}"


def rel_link(from_id, to_id):
    return os.path.relpath(page[to_id], os.path.dirname(page[from_id]) or ".")


def ancestors(model):
    parts, fid = [], model.get("folderId")
    while fid:
        parts.insert(0, folders[fid])
        fid = folders[fid].get("folderId")
    return parts


def root_folder(model):
    a = ancestors(model)
    return a[0] if a else (model if model.get("model") == "folder" else None)


# Referencias a carpetas de la API: siempre la ruta del .md de su página dentro del sitio
# (la misma que su dirección), p. ej. '1-crud-basico/index.md'. Igual que los destinos de los botones.
FOLDER_BY_PAGE = {page[fid]: f for fid, f in folders.items()}


def folder_by_path(ref, origen, solo_raiz=False):
    """Carpeta de la API cuya página es 'ref'. Avisa (con la ruta correcta si la adivina) si no existe."""
    path = str(ref or "").strip().lstrip("/")
    if path.endswith("/"):
        path += "index.md"
    f = FOLDER_BY_PAGE.get(path)
    if f and solo_raiz and f.get("folderId"):
        warn(f"{origen}: '{path}' no es una carpeta raíz")
        return None
    if f:
        return f
    guess = find_model(ref, folders)       # ¿han puesto el ID, el nombre o la carpeta sin /index.md?
    guess_path = page[guess["id"]] if guess else (path + "/index.md" if path + "/index.md" in FOLDER_BY_PAGE else None)
    hint = f"; ¿quieres decir '{guess_path}'?" if guess_path else ""
    warn(f"{origen}: '{ref}' no es la ruta de la página de ninguna carpeta (p. ej. '1-crud-basico/index.md'){hint}")
    return None


# Iconos y diagramas por carpeta (sección de la API -> iconos / diagramas)
ICON_BY_ID, DIAGRAM_BY_ID = {}, {}
for ref, icon in (API["icons"] or {}).items():
    f = folder_by_path(ref, f"sections/{API_CFG_NAME}.yml: icons")
    if f:
        ICON_BY_ID[f["id"]] = icon
for ref, rel in (API["diagrams"] or {}).items():
    f = folder_by_path(ref, f"sections/{API_CFG_NAME}.yml: diagrams")
    if f:
        DIAGRAM_BY_ID[f["id"]] = read_api_file(rel, f"sections/{API_CFG_NAME}.yml: diagrams")


def icon_for(folder):
    """Icono de una carpeta: el suyo en la sección de la API, el de su carpeta raíz o el icono por defecto."""
    if not folder:
        return API["default_icon"]
    root = root_folder(folder)
    return ICON_BY_ID.get(folder["id"]) or ICON_BY_ID.get(root["id"]) or API["default_icon"]


def api_groups():
    """Grupos de la pestaña API: [(nombre o None, [carpetas raíz])]. Sin grupos: un único grupo sin nombre."""
    groups, used = [], set()
    for g in API["groups"] or []:
        items = []
        for ref in g.get("folders") or []:
            f = folder_by_path(ref, f"sections/{API_CFG_NAME}.yml: groups '{g.get('name')}'", solo_raiz=True)
            if f and f["id"] not in used:
                items.append(f)
                used.add(f["id"])
        if items:
            groups.append((g.get("name"), items))
    rest = [f for f in top if f["id"] not in used]
    if rest:
        groups.append((T["group_others"] if groups else None, rest))
    return groups


# ================================================================ 1. enlaces en las descripciones
changed, new_desc = 0, {}
for mid, m in models.items():
    if m["model"] not in ("workspace", "folder", "http_request"):
        continue
    title = m["name"] if mid != workspace["id"] else T["workspace_link_title"]
    desc = with_link(m.get("description"), title, url_of(mid))
    new_desc[mid] = desc
    if desc != m.get("description"):
        m["description"] = desc
        m["updatedAt"] = max(NOW, str(m.get("updatedAt", "")))
        dump(m["_path"], {k: v for k, v in m.items() if not k.startswith("_")})
        changed += 1

if API["json_export"]:
    json_path = os.path.join(WS_DIR, API["json_export"])
    if os.path.exists(json_path):
        with open(json_path, encoding="utf-8") as fh:
            data = json.load(fh)
        for key in ("workspaces", "folders", "httpRequests"):
            for m in data["resources"].get(key, []):
                if m["id"] in new_desc:
                    m["description"] = new_desc[m["id"]]
        with open(json_path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
    else:
        warn(f"sections/{API_CFG_NAME}.yml: no existe la exportación '{API['json_export']}'")


# ================================================================ origen de cada página
# Cada página lleva bajo el título una cabecera de origen (un aviso "origen-<clave>") con el color
# y el icono de su fuente: la API o una sección de content/ (config/sections/*.yml).
# Los estilos se generan en stylesheets/origenes.css.
ORIGINS = {}     # clave -> {"title", "color", "icon"}


def origin_banner(key, detail):
    o = ORIGINS[key]
    return f'!!! origen-{key} ":material-{o["icon"]}: {o["title"]}"\n\n    {detail}\n'


def insert_after_h1(body, banner):
    """Coloca la cabecera de origen justo después del primer '# Título' (o al principio)."""
    m = re.search(r"^# .+$", body, re.M)
    if not m:
        return banner + "\n" + body
    return body[: m.end()] + "\n\n" + banner + body[m.end():]


def md_title(front, body, fallback):
    if front.get("title"):
        return str(front["title"])
    m = re.search(r"^# (.+)$", body, re.M)
    return re.sub(r"[*`]|:[a-z0-9-]+:", "", m.group(1)).strip() if m else fallback


def humanize(name):
    """'01-guias-de-uso' -> 'Guias de uso' (sin prefijo numérico de orden)."""
    name = re.sub(r"^\d+[-_ ]*", "", os.path.splitext(name)[0])
    name = name.replace("-", " ").replace("_", " ").strip()
    return name[:1].upper() + name[1:] if name else "Documento"


def file_size(path):
    size = os.path.getsize(path)
    return f"{size / 1024:.0f} KB" if size < 1024 * 1024 else f"{size / 1024 / 1024:.1f} MB"


def write_text(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def with_front(front, body):
    return ("---\n" + yaml.safe_dump(front, allow_unicode=True, sort_keys=False) + "---\n\n" if front else "") + body


ORIGINS["api"] = {"title": T["origin_api"], "color": API["origin"]["color"], "icon": API["origin"]["icon"]}

# ================================================================ secciones de content/
# Cada carpeta de docs-site/content/ es una sección del sitio, con su pestaña. Su configuración
# (opcional) está en docs-site/config/sections/<carpeta>.yml. Dos modos:
#   auto        todos los .md se publican, los .pdf se enlazan y se generan los índices que falten
#   list        solo salen en el menú las páginas de "pages", en ese orden
# Secciones de type auto/list: las carpetas de content/ (con o sin archivo de configuración)
# y los archivos de configuración que indiquen su carpeta.
_static_cfgs = {}
for _n, _raw in SECTION_FILES.items():
    if (_raw or {}).get("type") == "yaak":
        continue
    _c = section_config(_n, _raw)
    _c["folder"] = _c["folder"] or _n
    # Las secciones de la herramienta tienen su carpeta en tool/; las del proyecto, en content/
    _c["base"] = TOOL_DIR if _n in TOOL_SECTION_FILES else STATIC_DIR
    if _c["folder"] == API["folder"]:
        warn(f"sections/{_n}.yml: la carpeta content/{_c['folder']}/ es de la API; se ignora la sección")
        continue
    _static_cfgs[_c["folder"]] = _c
if os.path.isdir(STATIC_DIR):
    for _n in sorted(os.listdir(STATIC_DIR)):
        if not os.path.isdir(os.path.join(STATIC_DIR, _n)) or _n.startswith(".") or _n == API["folder"]:
            continue
        if _n in _static_cfgs:
            if _static_cfgs[_n]["base"] != STATIC_DIR:
                warn(f"content/{_n}/: hay una sección de la herramienta con ese nombre; la carpeta no se publica")
            continue
        _c = section_config(_n, {})
        _c["folder"], _c["base"] = _n, STATIC_DIR
        _static_cfgs[_n] = _c

sections = []
for _i, (_n, _cfg) in enumerate(sorted(_static_cfgs.items())):
    if not _cfg["publish"]:
        continue
    _src = os.path.join(_cfg["base"], _n)
    if not os.path.isdir(_src):
        warn(f"sections/{_cfg['nombre_config']}.yml: no existe la carpeta {os.path.relpath(_src, WS_DIR)}/")
        continue
    _key = "s-" + slug(_n)
    _own_cfg = next((p for p in (os.path.join(SECTIONS_CFG_DIR, _cfg["nombre_config"] + e) for e in (".yml", ".yaml"))
                     if os.path.isfile(p)), None)
    if not _own_cfg and _cfg["nombre_config"] in TOOL_SECTION_FILES:
        _own_cfg = os.path.join(TOOL_DIR, "sections", _cfg["nombre_config"] + ".yml")
    _cfg["config"] = os.path.relpath(_own_cfg or os.path.join(SECTIONS_CFG_DIR, _cfg["nombre_config"] + ".yml"),
                                     WS_DIR).replace(os.sep, "/")
    _cfg["config_existe"] = bool(_own_cfg)
    _cfg.update({"clave": _key, "src": _src, "fuente": os.path.relpath(_src, WS_DIR).replace(os.sep, "/"),
                 "tab": _cfg["tab"] or humanize(_n)})
    _cfg["title"] = _cfg["title"] or _cfg["tab"]
    ORIGINS[_key] = {"title": _cfg["origin"]["title"] or _cfg["tab"],
                     "color": _cfg["origin"]["color"] or SECTION_COLORS[_i % len(SECTION_COLORS)],
                     "icon": _cfg["origin"]["icon"]}
    sections.append(_cfg)
sections.sort(key=lambda s: (s["order"], s["folder"]))


doc_by_folder = {}       # ID de carpeta de la API -> documentos .md relacionados


def doc_cards(from_page, subdirs=(), docs=(), pdfs=()):
    lines = ['<div class="grid cards" markdown>', ""]
    for d in subdirs:
        lines += [f"-   :material-folder-open:{{ .lg .middle }} **[{d['title']}]({rel_from(from_page, d['dir'] + '/index.md')})**",
                  "", "    ---", "", f"    {d['index']['summary'] if d['index'] and d['index']['summary'] else T['docs_folder']}", ""]
    for d in docs:
        icon = d.get("icon", "file-document")
        lines += [f"-   :material-{icon}:{{ .lg .middle }} **[{d['title']}]({rel_from(from_page, d['path'])})**",
                  "", "    ---", "", f"    {d['summary'] or '&nbsp;'}", ""]
    for p in pdfs:
        lines += [f"-   :material-file-pdf-box:{{ .lg .middle }} **[{p['title']}]({rel_from(from_page, p['path'])}){{ target=_blank }}**",
                  "", "    ---", "", f"    {T['pdf_summary'].format(size=p['size'])}", ""]
    lines.append("</div>")
    return "\n".join(lines)


def source_of(sec, rel):
    """Ruta en el repositorio del archivo que se publica en 'rel' (p. ej. docs-site/content/extra/x.md)."""
    return sec["fuente"] + rel[len(sec["folder"]):]


def section_root_banner(sec):
    """Cabecera del índice generado de una sección: la carpeta (la lista) y su configuración (título y texto)."""
    key = "origin_section_root" if sec["config_existe"] else "origin_section_root_no_config"
    return origin_banner(sec["clave"], T[key].format(path=sec["fuente"], config=sec["config"]))


def process_md(sec, src, rel):
    """Copia un .md de una sección con su cabecera de origen y su etiqueta. Devuelve (front, body)."""
    with open(src, encoding="utf-8") as fh:
        front, body = split_front(fh.read())
    if sec["tag"]:
        tags = list(front.get("tags") or [])
        if sec["tag"] not in tags:
            tags.append(sec["tag"])
        front["tags"] = tags
    front.setdefault("revision_date", source_date(src))     # se puede fijar a mano en la cabecera
    banner = origin_banner(sec["clave"], T["origin_section_page"].format(path=source_of(sec, rel)))
    write_text(os.path.join(DOCS_DIR, rel), with_front(front, insert_after_h1(body.lstrip("\n"), banner)))
    return front, body


def add_relations(sec, front, doc, rel):
    """'folders: [...]' en la cabecera de un .md: rutas de las páginas de carpetas de la API."""
    for old in ("bloques", "carpetas"):
        if front.get(old):
            warn(f"{rel}: '{old}' ya no se usa en la cabecera: indica las carpetas con 'folders' y la ruta de su página")
    refs = front.get("folders") or []
    if refs and not sec["relations"]:
        warn(f"{rel}: la sección '{sec['folder']}' no admite relaciones con la API (relations: false)")
        return
    for ref in refs:
        f = folder_by_path(ref, f"{rel}: folders")
        if f:
            doc_by_folder.setdefault(f["id"], []).append(doc)


# ---------------------------------------------------------------- type auto
def scan_auto(sec, src_dir, rel_dir):
    """Recorre una carpeta de type auto, copia sus archivos y devuelve su árbol."""
    node = {"dir": rel_dir, "title": None, "index": None, "subdirs": [], "docs": [], "pdfs": []}
    os.makedirs(os.path.join(DOCS_DIR, rel_dir), exist_ok=True)
    sub = rel_dir[len(sec["folder"]):].lstrip("/")
    pdf_titles = {os.path.basename(p): t for p, t in (sec["pdfs"] or {}).items() if os.path.dirname(p) == sub}
    for name in sorted(os.listdir(src_dir)):
        if name.startswith("."):
            continue
        src, rel = os.path.join(src_dir, name), f"{rel_dir}/{name}"
        if os.path.isdir(src):
            child = scan_auto(sec, src, rel)
            if child["docs"] or child["pdfs"] or child["subdirs"] or child["index"]:
                node["subdirs"].append(child)
            continue
        ext = os.path.splitext(name)[1].lower()
        if ext == ".md":
            front, body = process_md(sec, src, rel)
            doc = {"path": rel, "title": md_title(front, body, humanize(name)), "summary": summary(body)}
            if name.lower() == "index.md":
                node["index"], node["title"] = doc, doc["title"]
                continue
            node["docs"].append(doc)
            add_relations(sec, front, doc, rel)
        else:
            shutil.copy2(src, os.path.join(DOCS_DIR, rel))   # PDF, imágenes y otros adjuntos
            if ext == ".pdf":
                node["pdfs"].append({"path": rel, "title": str(pdf_titles.get(name) or humanize(name)), "size": file_size(src)})
    if node["title"] is None:
        node["title"] = sec["title"] if rel_dir == sec["folder"] else humanize(os.path.basename(rel_dir))
    return node


def write_auto_indexes(sec, node):
    """Página índice de cada carpeta: la escrita a mano (index.md) más la lista de su contenido."""
    index_rel = f"{node['dir']}/index.md"
    path = os.path.join(DOCS_DIR, index_rel)
    listing = doc_cards(index_rel, node["subdirs"], node["docs"], node["pdfs"])
    if node["index"]:
        with open(path, encoding="utf-8") as fh:
            content = fh.read().rstrip() + f"\n\n## {T['contents']}\n\n" + listing + "\n"
    else:
        intro = ""
        banner = origin_banner(sec["clave"], T["origin_section_index"].format(path=source_of(sec, node["dir"])))
        if node["dir"] == sec["folder"]:
            intro = (sec["description"] or T["section_intro"].format(folder=sec["fuente"])) + "\n\n"
            banner = section_root_banner(sec)
        front = {"tags": [sec["tag"]]} if sec["tag"] else {}
        content = with_front(front, f"# :material-{ORIGINS[sec['clave']]['icon']}: {node['title']}\n\n{banner}\n{intro}"
                                    f"## {T['contents']}\n\n{listing}\n")
    write_text(path, content)
    for child in node["subdirs"]:
        write_auto_indexes(sec, child)


def auto_nav(node):
    items = [f"{node['dir']}/index.md"]
    for child in node["subdirs"]:
        items.append({child["title"]: auto_nav(child)})
    items += [{d["title"]: d["path"]} for d in node["docs"]]
    items += [{f"{p['title']} (PDF)": p["path"]} for p in node["pdfs"]]
    return items


# ---------------------------------------------------------------- type list
def process_list(sec):
    """Copia la sección; el menú y las tarjetas son las páginas de 'pages', en orden."""
    base = sec["folder"]
    for root, _, files in os.walk(sec["src"]):
        for name in files:
            src = os.path.join(root, name)
            rel = f"{base}/" + os.path.relpath(src, sec["src"]).replace(os.sep, "/")
            if name.endswith(".md"):
                process_md(sec, src, rel)
            else:
                os.makedirs(os.path.dirname(os.path.join(DOCS_DIR, rel)), exist_ok=True)
                shutil.copy2(src, os.path.join(DOCS_DIR, rel))
    pages = []
    for p in sec["pages"] or []:
        rel = f"{base}/{p.get('path', '')}"
        path = os.path.join(DOCS_DIR, rel)
        if not p.get("path") or not os.path.isfile(path):
            warn(f"sections/{sec['nombre_config']}.yml: pages: no existe la página '{p.get('path')}' en {sec['fuente']}/")
            continue
        with open(path, encoding="utf-8") as fh:
            front, body = split_front(fh.read())
        pages.append({"path": rel, "title": p.get("title") or md_title(front, body, humanize(p["path"])),
                      "summary": p.get("summary") or summary(body), "icon": p.get("icon", "file-document-outline"),
                      "card": p.get("card", True)})
    index_rel = f"{base}/{sec['index']}"
    if not os.path.isfile(os.path.join(DOCS_DIR, index_rel)):
        index_rel = f"{base}/index.md"
        banner = section_root_banner(sec)
        intro = (sec["description"] + "\n\n") if sec["description"] else ""
        write_text(os.path.join(DOCS_DIR, index_rel),
                   f"# :material-{ORIGINS[sec['clave']]['icon']}: {sec['title']}\n\n{banner}\n{intro}"
                   f"## {T['contents']}\n\n<!-- paginas-de-la-seccion -->\n")
    # Marcador para que una página muestre las tarjetas de las demás (también el antiguo)
    for p in [{"path": index_rel}] + pages:
        path = os.path.join(DOCS_DIR, p["path"])
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        for mark in ("<!-- paginas-de-la-seccion -->", "<!-- paginas-del-sitio -->"):
            if mark in text:
                text = text.replace(mark, doc_cards(p["path"], docs=[x for x in pages if x["card"]]))
        write_text(path, text)
    return {"index": index_rel, "pages": pages}


# ================================================================ 2. páginas
if os.path.isdir(DOCS_DIR):
    shutil.rmtree(DOCS_DIR)
os.makedirs(DOCS_DIR)
# Tema: estilos y favicon de tool/theme/; los de config/theme/ del proyecto los sustituyen
for _name, _dest in (("extra.css", "stylesheets"), ("favicon.svg", "assets")):
    for _dir in (os.path.join(CONFIG_DIR, "theme"), os.path.join(TOOL_DIR, "theme")):
        if os.path.isfile(os.path.join(_dir, _name)):
            os.makedirs(os.path.join(DOCS_DIR, _dest), exist_ok=True)
            shutil.copy2(os.path.join(_dir, _name), os.path.join(DOCS_DIR, _dest, _name))
            break
# Glosario de los tooltips: se copia junto a mkdocs.yml para que lo encuentre pymdownx.snippets
_inc = os.path.join(OUT_DIR, "includes")
if os.path.isdir(_inc):
    shutil.rmtree(_inc)
if os.path.isfile(GLOSSARY_PATH):
    os.makedirs(_inc)
    shutil.copy2(GLOSSARY_PATH, os.path.join(_inc, "abbreviations.md"))

for sec in sections:
    if sec["type"] == "auto":
        sec["tree"] = scan_auto(sec, sec["src"], sec["folder"])
        write_auto_indexes(sec, sec["tree"])
        sec["index_path"] = f"{sec['folder']}/index.md"
        sec["nav"] = auto_nav(sec["tree"])
        t = sec["tree"]
        sec["home_cards"] = doc_cards("index.md", t["subdirs"], t["docs"], t["pdfs"])
    else:
        res = process_list(sec)
        sec["index_path"] = res["index"]
        sec["nav"] = [res["index"]] + [{p["title"]: p["path"]} for p in res["pages"]]
        sec["home_cards"] = doc_cards("index.md", docs=[p for p in res["pages"] if p["card"]])
        sec["page_list"] = res["pages"]

# Estilos de las cabeceras de origen: color e icono de la API y de cada sección
_css = ["/* Generado por generate.py a partir de config/sections/: no editar */"]
for key, o in ORIGINS.items():
    c = o["color"]
    _css.append(f""".md-typeset .admonition.origen-{key}, .md-typeset details.origen-{key} {{ border-color: {c}; font-size: 0.68rem; }}
.md-typeset .origen-{key} > .admonition-title, .md-typeset .origen-{key} > summary {{ background-color: {c}1a; padding-left: 0.6rem; }}
.md-typeset .origen-{key} > .admonition-title::before, .md-typeset .origen-{key} > summary::before {{ display: none; }}
.md-typeset .origen-{key} > .admonition-title .twemoji {{ color: {c}; }}
.md-typeset h2.seccion-{key} {{ color: {c}; border-bottom: 2px solid {c}; padding-bottom: 0.2em; }}""")
write_text(os.path.join(DOCS_DIR, "stylesheets", "origenes.css"), "\n".join(_css) + "\n")


# ---------------------------------------------------------------- utilidades de las páginas de la API
def write(model_id, content, front=None):
    path = os.path.join(DOCS_DIR, page[model_id])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    head = ""
    if front:
        front = {k: v for k, v in front.items() if v is not None}
        head = "---\n" + yaml.safe_dump(front, allow_unicode=True, sort_keys=False) + "---\n\n"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(head + content.rstrip() + "\n")


def method_badge(method):
    method = (method or "GET").upper()
    return f'<span class="http-method http-{method.lower()}">{method}</span>'


def cards(from_id, items):
    """Rejilla de tarjetas de Material (grid cards)."""
    lines = ['<div class="grid cards" markdown>', ""]
    for m in items:
        if m["model"] == "folder":
            head = f":material-{icon_for(m)}:{{ .lg .middle }} **[{m['name']}]({rel_link(from_id, m['id'])})**"
        else:
            head = f"{method_badge(m.get('method'))} **[{m['name']}]({rel_link(from_id, m['id'])})**"
        lines += [f"-   {head}", "", "    ---", "", f"    {summary(m.get('description')) or '&nbsp;'}", ""]
    lines.append("</div>")
    return "\n".join(lines)


def crumb(model):
    return " › ".join(f"[{f['name']}]({rel_link(model['id'], f['id'])})" for f in ancestors(model))


def group_cards(from_id):
    out = []
    for gname, items in api_groups():
        out.append((f"### {gname}\n\n" if gname else "") + cards(from_id, items))
    return "\n\n".join(out)


# ---------------------------------------------------------------- portada y entrada de la API
ws_desc = strip_link(workspace.get("description"))
cut = SITIO["home"]["intro_until"]
intro = (ws_desc.split(cut)[0] if cut else ws_desc).strip()
route_diagram = read_api_file(API["tour"], f"sections/{API_CFG_NAME}.yml: tour") if API["tour"] else ""


def button_target(dest):
    """Destino de un botón de la portada: ruta de un .md dentro del sitio (la misma que su dirección):
    la de una página de la API (p. ej. '1-crud-basico/index.md') o la de una sección de content/
    (p. ej. 'extra/index.md' para content/extra/index.md)."""
    dest = str(dest or "").strip().lstrip("/")
    if not dest.endswith(".md"):
        warn(f"sitio.yml: home.buttons: el destino (target) '{dest}' debe ser la ruta de un .md")
        return None
    if dest not in set(page.values()) and not os.path.isfile(os.path.join(DOCS_DIR, dest)):
        warn(f"sitio.yml: home.buttons: no existe la página '{dest}'")
        return None
    return dest


buttons = []
for b in SITIO["home"]["buttons"] or []:
    target = button_target(b.get("target"))
    if target:
        icon = f":material-{b['icon']}: " if b.get("icon") else ""
        cls = ".md-button .md-button--primary" if b.get("primary") else ".md-button"
        buttons.append(f"[{icon}{b.get('text', target)}]({target}){{ {cls} }}")

# ---------------------------------------------------------------- OpenAPI (tool/openapi.py)
OPENAPI = None          # {"path": "api/openapi.yaml", "generado": bool, ...}
_oa = API["openapi"] or {}
if _oa.get("publish", True):
    _own = _oa.get("file") or next((n for n in ("openapi.yaml", "openapi.yml", "openapi.json")
                                       if os.path.isfile(os.path.join(API_STATIC_DIR, n))), None)
    _api_dir = os.path.dirname(os.path.join(DOCS_DIR, page[API_ID]))
    os.makedirs(_api_dir, exist_ok=True)
    if _own and os.path.isfile(os.path.join(API_STATIC_DIR, _own)):
        _name = "openapi" + os.path.splitext(_own)[1]
        shutil.copy2(os.path.join(API_STATIC_DIR, _own), os.path.join(_api_dir, _name))
        OPENAPI = {"file": _name, "generado": False, "detalle": f"content/{API['folder']}/{_own}"}
    else:
        if _own:
            warn(f"sections/{API_CFG_NAME}.yml: openapi: no existe 'content/{API['folder']}/{_own}'; se genera desde Yaak")
        _order = []

        def _walk(parent):
            subs, reqs = children(parent)
            for f_ in subs:
                _walk(f_["id"])
            _order.extend(reqs)
        # Orden de la barra lateral de Yaak: carpetas y peticiones de cada nivel
        for _f in top:
            _walk(_f["id"])
        _order.extend(children(None)[1])
        _spec, _avisos, _res = openapi.build(
            workspace, folders, requests, [m for m in models.values() if m["model"] == "environment"], _oa,
            title=SITIO["name"] or workspace["name"],
            description=(intro + "\n\n" if intro else "") + T["openapi_generated"].replace("**", ""),
            doc_url=url_of, ancestors=ancestors, root_folder=root_folder, strip_link=strip_link,
            summarize=lambda d: summary(strip_link(d), 300), order=_order)
        for _w in _avisos:
            warn(f"sections/{API_CFG_NAME}.yml: {_w}")
        with open(os.path.join(_api_dir, "openapi.yaml"), "w", encoding="utf-8", newline="\n") as fh:
            yaml.dump(_spec, fh, Dumper=_Dumper, allow_unicode=True, sort_keys=False, width=10**9)
        OPENAPI = {"file": "openapi.yaml", "generado": True,
                   "detalle": f"{_res['operaciones']} operaciones"
                              + (f", {_res['agrupadas']} peticiones agrupadas" if _res["agrupadas"] else "")
                              + (f", entorno {_res['environment']}" if _res["environment"] else "")}
    OPENAPI["path"] = os.path.dirname(page[API_ID]) + "/" + OPENAPI["file"]

openapi_box = ""
if OPENAPI:
    openapi_box = (f'!!! tip ":material-download: {T["openapi_title"]}"\n\n'
                   f'    {T["openapi_generated"] if OPENAPI["generado"] else T["openapi_own"]}\n\n'
                   f'    [:material-download: {T["openapi_button"].format(file=OPENAPI["file"])}]'
                   f'({OPENAPI["file"]}){{ .md-button download="{OPENAPI["file"]}" }}\n')

write(API_ID, f"""# :material-{ORIGINS['api']['icon']}: {T['api_title']}

{origin_banner("api", T["origin_api_index"])}
{API["description"] or intro}

{openapi_box}

{route_diagram}

{group_cards(API_ID)}
""", {"tags": [API["tag"]]} if API["tag"] else None)

# La API y las demás secciones, en el orden de "order"
home = []
if API["home"]["show"]:
    api_text = API["home"]["summary"] or ""
    home.append((API["order"], "api",
                 f'!!! origen-api ":material-{ORIGINS["api"]["icon"]}: {T["api_title"]}"\n\n    {api_text}\n\n'
                 f'    [:material-arrow-right: {T["home_see_api"]}](api/index.md)'
                 + (f' · [:material-download: {T["openapi_home"]}]({OPENAPI["path"]}){{ download="{OPENAPI["file"]}" }}'
                    if OPENAPI else "") + "\n",
                 f"## :material-{ORIGINS['api']['icon']}: {T['api_title']} {{ .seccion-api }}\n\n"
                 + (f"{route_diagram}\n\n" if route_diagram else "") + f"{group_cards(workspace['id'])}\n"))
for s_ in sections:
    if not s_["home"]["show"]:
        continue
    o = ORIGINS[s_["clave"]]
    text = s_["home"]["summary"] or s_["description"] or ""
    home.append((s_["order"], s_["folder"],
                 f'!!! origen-{s_["clave"]} ":material-{o["icon"]}: {s_["tab"]}"\n\n    {text}\n\n'
                 f'    [:material-arrow-right: {T["home_see_section"]}]({s_["index_path"]})\n',
                 f"## :material-{o['icon']}: {s_['tab']} {{ .seccion-{s_['clave']} }}\n\n"
                 + (f"{text}\n\n" if text else "") + f"{s_['home_cards']}\n"))
home.sort(key=lambda h: (h[0], h[1]))
boxes = [h[2] for h in home]
blocks = [h[3] for h in home]

write(workspace["id"], f"""---
hide:
  - navigation
  - toc
---

# :material-api: {workspace['name']}

{intro}

{chr(10).join(buttons)}

{T['home_kinds'].format(n=len(home))}

<div class="grid" markdown>

{chr(10).join(boxes)}
</div>

{chr(10).join(blocks)}""")

# ---------------------------------------------------------------- carpetas
for fid, f in folders.items():
    subs, reqs = children(fid)
    body = [f"# :material-{icon_for(root_folder(f))}: {f['name']}", ""]
    if crumb(f):
        body += [f"*{crumb(f)}*", ""]
    body += [origin_banner("api", T["origin_api_folder"].format(path=os.path.basename(f["_path"]))), ""]
    body += [admonitionize(strip_link(f.get("description"))), ""]
    if fid in DIAGRAM_BY_ID:
        body += [f"## {T['diagram']}", "", DIAGRAM_BY_ID[fid], ""]
    if subs or reqs:
        body += [f"## {T['contents']}", "", cards(fid, subs + reqs), ""]
    related = doc_by_folder.get(fid)
    if related:
        body += [f"## {T['related']}", "", doc_cards(page[fid], docs=related), ""]
    write(fid, "\n".join(body), {"tags": [root_folder(f)["name"]], "revision_date": yaak_date(f)})


# ---------------------------------------------------------------- peticiones
def curl_for(r):
    url = r.get("url", "")
    query = []
    for p in r.get("urlParameters") or []:
        if not p.get("enabled", True) or not p.get("name"):
            continue
        if p["name"].startswith(":"):
            url = url.replace(p["name"], str(p.get("value", "")))
        else:
            query.append(f"{p['name']}={p.get('value', '')}")
    if query:
        url += ("&" if "?" in url else "?") + "&".join(query)
    lines = [f"curl -X {r.get('method', 'GET')} {shlex.quote(url)}"]
    for h in r.get("headers") or []:
        if h.get("enabled", True) and h.get("name"):
            lines.append(f"-H {shlex.quote(h['name'] + ': ' + str(h.get('value', '')))}")
    auth, at = r.get("authentication") or {}, r.get("authenticationType")
    if at == "bearer":
        lines.append(f"-H {shlex.quote('Authorization: Bearer ' + str(auth.get('token', '')))}")
    elif at == "basic":
        lines.append(f"-u {shlex.quote(str(auth.get('username', '')) + ':' + str(auth.get('password', '')))}")
    body = r.get("body") or {}
    if body.get("text"):
        lines.append(f"--data-raw {shlex.quote(body['text'])}")
    for p in body.get("form") or []:
        if p.get("enabled", True):
            lines.append(f"--data-urlencode {shlex.quote(p.get('name', '') + '=' + str(p.get('value', '')))}")
    return " \\\n  ".join(lines)


def table(rows, cols):
    if not rows:
        return T["none_label"]
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        out.append(f"| {':material-check-circle:' if r.get('enabled', True) else ':material-close-circle-outline:'} "
                   f"| `{md_cell(r.get('name', ''))}` | `{md_cell(r.get('value', ''))}` |")
    return "\n".join(out)


for rid, r in requests.items():
    method = r.get("method", "GET")
    params = [p for p in r.get("urlParameters") or [] if p.get("name")]
    headers = [h for h in r.get("headers") or [] if h.get("name")]
    auth_type, auth = r.get("authenticationType"), r.get("authentication") or {}
    body = r.get("body") or {}

    detail = [f"#### {T['parameters']}", "", table(params, [T["active"], T["name_label"], T["value_label"]]), "",
              f"#### {T['headers']}", "", table(headers, [T["active_f"], T["name_label"], T["value_label"]]), "",
              f"#### {T['authentication']}", "", AUTH_NAMES.get(auth_type, auth_type), ""]
    if auth:
        shown = {k: ("••••••" if k in ("password", "secret") else v) for k, v in auth.items()}
        detail += [fence(json.dumps(shown, ensure_ascii=False, indent=2), "json"), ""]
    if body.get("text"):
        lang = "json" if "json" in (r.get("bodyType") or "") else ""
        detail += [f"#### {T['body']}", "", f"{T['type_label']}: `{r.get('bodyType')}`", "", fence(body["text"], lang), ""]
    elif body.get("form"):
        detail += [f"#### {T['body_form']}", "", table(body["form"], [T["active"], T["name_label"], T["value_label"]]), ""]

    with open(r["_path"], encoding="utf-8") as fh:
        raw_yaml = fh.read().strip()

    tabs = "\n".join([
        f'=== ":material-format-list-bulleted: {T["tab_request"]}"', "", indent("\n".join(detail)), "",
        f'=== ":material-console: {T["tab_curl"]}"', "", indent(fence(curl_for(r), "bash")), "",
        indent(f'!!! note "{T["curl_note_title"]}"\n\n    {T["curl_note"]}'), "",
        f'=== ":material-file-code: {T["tab_yaml"].format(file=os.path.basename(r["_path"]))}"', "",
        indent(fence(raw_yaml, "yaml")), "",
    ])

    content = "\n".join([
        f"# {r['name']}", "",
        f"*{crumb(r)}*", "",
        origin_banner("api", T["origin_api_request"].format(path=os.path.basename(r["_path"]))),
        f"{method_badge(method)} `{r.get('url', '')}`", "",
        admonitionize(strip_link(r.get("description"))), "",
        f"## {T['details']}", "", tabs, "",
        f"<small>{T['yaak_id']}: `{rid}`</small>",
    ])
    write(rid, content, {"tags": [method.upper(), root_folder(r)["name"]], "revision_date": yaak_date(r)})


# ================================================================ 3. navegación y mkdocs.yml
def nav_items(parent_id):
    subs, reqs = children(parent_id)
    items = []
    for f in subs:
        items.append({f["name"]: [page[f["id"]]] + nav_items(f["id"])})
    for r in reqs:
        items.append({r["name"]: page[r["id"]]})
    return items


nav = [{T["tab_home"]: "index.md"}]
api_nav = [page[API_ID]]
for gname, items in api_groups():
    entries = [{f["name"]: [page[f["id"]]] + nav_items(f["id"])} for f in items]
    if gname:
        api_nav.append({gname: entries})
    else:
        api_nav += entries
tabs = [(API["order"], "", {T["tab_api"]: api_nav})]
tabs += [(sec["order"], sec["folder"], {sec["tab"]: sec["nav"]}) for sec in sections]
nav += [t[2] for t in sorted(tabs, key=lambda t: (t[0], t[1]))]
nav_yaml = yaml.safe_dump({"nav": nav}, allow_unicode=True, sort_keys=False, width=10**9)

S = SITIO
site_name = S["name"] or f"{workspace['name']} · Documentación"
social = ""
if S["links"]:
    social = "  social:\n" + "".join(
        f"    - icon: {e.get('icon', 'material/link')}\n      link: {e['url']}\n      name: {e.get('name', e['url'])}\n"
        for e in S["links"])
description = f"site_description: {json.dumps(S['description'], ensure_ascii=False)}\n" if S["description"] else ""
favicon = "  favicon: assets/favicon.svg\n" if os.path.isfile(os.path.join(DOCS_DIR, "assets", "favicon.svg")) else ""
extra_css = "extra_css:\n" + "".join(f"  - stylesheets/{c}\n" for c in ("extra.css", "origenes.css")
                                        if os.path.isfile(os.path.join(DOCS_DIR, "stylesheets", c))) + "\n"
snippets = ("  - pymdownx.snippets:\n      base_path: [includes]\n      auto_append: [abbreviations.md]\n"
            if os.path.isfile(os.path.join(OUT_DIR, "includes", "abbreviations.md")) else "")

MKDOCS_YML = f"""# Generado por generate.py: no editar a mano (se sobrescribe en cada ejecución).
# Para cambiar algo del sitio, edita los archivos de docs-site/config/.
site_name: {json.dumps(site_name, ensure_ascii=False)}
{description}site_url: {BASE_URL}/
docs_dir: docs
copyright: {T['copyright']}

theme:
  name: material
  language: {S['language']}
  icon:
    logo: material/api
    repo: material/git
{favicon}  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: {S['primary_color']}
      accent: {S['accent_color']}
      toggle:
        icon: material/weather-night
        name: Cambiar a modo oscuro
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: {S['primary_color']}
      accent: {S['accent_color']}
      toggle:
        icon: material/weather-sunny
        name: Cambiar a modo claro
  features:
    - navigation.instant
    - navigation.instant.progress
    - navigation.tracking
    - navigation.tabs
    - navigation.tabs.sticky
    - navigation.sections
    - navigation.indexes
    - navigation.top
    - navigation.footer
    - search.suggest
    - search.highlight
    - search.share
    - content.code.copy
    - content.code.annotate
    - content.tabs.link
    - content.tooltips
    - toc.follow

plugins:
  - search:
      lang: {S['language']}
  - tags

{extra_css}extra:
  generator: false
{social}
markdown_extensions:
  - abbr
  - admonition
  - attr_list
  - def_list
  - footnotes
  - md_in_html
  - tables
  - toc:
      permalink: true
  - pymdownx.betterem
  - pymdownx.caret
  - pymdownx.critic
  - pymdownx.details
  - pymdownx.inlinehilite
  - pymdownx.keys
  - pymdownx.mark
  - pymdownx.smartsymbols
  - pymdownx.tilde
  - pymdownx.highlight:
      anchor_linenums: true
      line_spans: __span
      pygments_lang_class: true
  - pymdownx.emoji:
      emoji_index: !!python/name:material.extensions.emoji.twemoji
      emoji_generator: !!python/name:material.extensions.emoji.to_svg
{snippets}  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
  - pymdownx.tabbed:
      alternate_style: true
  - pymdownx.tasklist:
      custom_checkbox: true

{nav_yaml}"""

with open(os.path.join(OUT_DIR, "mkdocs.yml"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(MKDOCS_YML)


# ================================================================ resumen
def count(node):
    n_md = len(node["docs"]) + (1 if node["index"] else 0)
    n_pdf = len(node["pdfs"])
    for c in node["subdirs"]:
        a, b = count(c)
        n_md, n_pdf = n_md + a, n_pdf + b
    return n_md, n_pdf


parts = []
for sec in sections:
    if sec["type"] == "auto":
        a, b = count(sec["tree"])
        parts.append(f"{sec['folder']}/: {a} md, {b} pdf")
    else:
        parts.append(f"{sec['folder']}/: {len(sec['page_list'])} en el menú")
for w in warnings:
    print(f"AVISO: {w}")
if OPENAPI:
    parts.insert(0, f"openapi: {OPENAPI['path']} ({'generado' if OPENAPI['generado'] else 'propio'}: {OPENAPI['detalle']})")
print(f"Páginas de la API: {len(page)} | descripciones actualizadas: {changed} | enlaces a {BASE_URL}"
      + (" | " + " | ".join(parts) if parts else ""))
