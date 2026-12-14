#!/usr/bin/env python3
"""Genera la documentación MkDocs de un workspace de Yaak y enlaza cada Info con su página.

Es genérico: sirve para cualquier colección de Yaak. Todo lo específico de un proyecto (grupos,
iconos, diagramas, botones de la portada, colores, textos...) va en docs-site/config.yml, que es
opcional. La colección de Yaak no necesita ninguna información adicional.

Fuentes:
  - Los archivos yaak.*.yaml de la carpeta padre (la Info de carpetas y peticiones).
  - documentacion/ en la raíz del repositorio: .md (se publican) y .pdf (solo se enlazan).
  - docs-site/extra/: páginas sobre el propio sitio y estilos.

El script:
  1. Añade (o actualiza) al principio de la Info de cada recurso un enlace directo a su página:
         > **Documentación:** [Título](URL)
  2. Genera las páginas en docs-site/docs/ y docs-site/mkdocs.yml con la navegación.
  3. Si se configura, mantiene las mismas descripciones en una exportación JSON de Yaak.

Es idempotente: se puede ejecutar tantas veces como se quiera.

Uso:
    python3 docs-site/generate.py
    DOCS_BASE_URL=https://docs.ejemplo.com python3 docs-site/generate.py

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
import unicodedata

import yaml

SITE_DIR = os.path.dirname(os.path.abspath(__file__))
WS_DIR = os.path.dirname(SITE_DIR)
DOCS_DIR = os.path.join(SITE_DIR, "docs")
EXTRA_DIR = os.path.join(SITE_DIR, "extra")
CONFIG_PATH = os.path.join(SITE_DIR, "config.yml")
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")

# Bloque de enlace que se añade a las descripciones (y se quita al generar las páginas)
LINK_RE = re.compile(r"\A> \*\*Documentación:\*\* \[[^\]]*\]\([^)]*\)\n*")
FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)

# ================================================================ configuración
# Valores por defecto: genéricos, sin nada de un proyecto concreto. config.yml los sobrescribe.
DEFAULTS = {
    "sitio": {
        "nombre": None,                     # None -> "<workspace> · Documentación"
        "descripcion": None,
        "url_base": "http://localhost:8086",
        "idioma": "es",
        "color_principal": "indigo",
        "color_acento": "deep orange",
        "enlaces": [],
        "exportacion_json": None,
    },
    "portada": {
        "introduccion_hasta": None,         # título "## ..." en el que se corta la Info del workspace
        "diagrama": None,
        "botones": [],
    },
    "api": {
        "grupos": [],
        "icono_por_defecto": "folder-outline",
        "iconos": {},
        "diagramas": {},
    },
    "avisos": [],
    "documentacion": {"carpeta": "documentacion"},
    "sobre_este_sitio": {"indice": "sobre-este-sitio/index.md"},
    "textos": {},
}

# Avisos predeterminados: títulos "## ..." de la Info que se muestran como avisos de colores
DEFAULT_ADMONITIONS = [
    ("Nota técnica", "info"), ("Nota", "note"), ("Truco", "tip"), ("Consejo", "tip"),
    ("A tener en cuenta", "warning"), ("Atención", "warning"), ("Limitaciones", "warning"),
    ("Seguridad", "danger"), ("Requisito", "note"), ("Ejemplo", "example"),
    ("Casos de uso", "example"), ("Resultado", "success"),
]

# Textos fijos del sitio (se pueden cambiar en config.yml, clave "textos")
TEXTOS = {
    "pestana_inicio": "Inicio",
    "pestana_api": "API",
    "pestana_equipo": "Documentación del equipo",
    "pestana_sitio": "Sobre este sitio",
    "grupo_otros": "Otros",
    "origen_api": "Documentación de la API · generada desde Yaak",
    "origen_equipo": "Documentación del equipo",
    "origen_sitio": "Sobre este sitio",
    "origen_api_carpeta": "Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.",
    "origen_api_peticion": "Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.",
    "origen_api_indice": "Todas las páginas de esta sección se generan desde la **Info** de las carpetas y peticiones de Yaak.",
    "origen_equipo_doc": "Documento del equipo, fuera de Yaak. Fuente: `{ruta}`.",
    "origen_equipo_carpeta": "Carpeta `{ruta}/` del repositorio. La lista se genera sola.",
    "origen_sitio_pagina": "Página de la herramienta de documentación. Fuente: `docs-site/extra/{ruta}`.",
    "api_titulo": "Documentación de la API",
    "equipo_titulo": "Documentación",
    "equipo_intro": ("Documentación del equipo que no forma parte de la colección de Yaak. Se publica sola: "
                     "basta con dejar el archivo en la carpeta `{carpeta}/` del repositorio y regenerar."),
    "portada_tres_tipos": "Este sitio reúne **tres tipos de documentación**, cada uno con su color:",
    "portada_caja_api": "Una página por carpeta y petición de la colección, generada desde la **Info de Yaak**.",
    "portada_caja_equipo": "Guías, normativa y PDF que no están en Yaak.",
    "portada_caja_sitio": "Cómo funciona esta documentación, cómo se actualiza y qué permite MkDocs.",
    "portada_ver_api": "Ver la API",
    "portada_ver_equipo": "Ver la documentación",
    "portada_ver_sitio": "Ver",
    "portada_seccion_equipo": ("Guías, normativa y manuales que no forman parte de la colección. Se publican desde "
                               "la carpeta\n`{carpeta}/`."),
    "contenido": "Contenido",
    "diagrama": "Diagrama",
    "relacionada": "Documentación relacionada",
    "detalles": "Detalles",
    "tab_peticion": "Petición",
    "tab_curl": "cURL",
    "tab_yaml": "YAML ({archivo})",
    "parametros": "Parámetros",
    "cabeceras": "Cabeceras",
    "autenticacion": "Autenticación",
    "body": "Body",
    "body_formulario": "Body (formulario)",
    "tipo": "Tipo",
    "activo": "Activo",
    "activa": "Activa",
    "nombre": "Nombre",
    "valor": "Valor",
    "ninguno": "*Ninguno.*",
    "curl_nota_titulo": "Variables sin resolver",
    "curl_nota": ("Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los "
                  "valores reales, usa **Copy as Curl** en Yaak."),
    "id_yaak": "ID en Yaak",
    "carpeta_documentacion": "Carpeta de documentación",
    "pdf_resumen": "PDF · {tamano} · se abre en una pestaña nueva",
    "etiqueta_documentacion": "Documentación",
    "etiqueta_api": "API",
    "titulo_enlace_workspace": "Inicio",
    "copyright": "Generado desde las descripciones de Yaak con <code>docs-site/generate.py</code>",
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


user_config = {}
if os.path.isfile(CONFIG_PATH):
    with open(CONFIG_PATH, encoding="utf-8") as fh:
        user_config = yaml.safe_load(fh) or {}
CFG = deep_merge(DEFAULTS, user_config)
T = {**TEXTOS, **(CFG["textos"] or {})}

BASE_URL = (os.environ.get("DOCS_BASE_URL") or CFG["sitio"]["url_base"]).rstrip("/")
DOC_FOLDER = CFG["documentacion"]["carpeta"]

# Avisos: los del proyecto y los predeterminados; los títulos más largos se comparan antes
ADMONITIONS = sorted([(a["titulo"], a["tipo"]) for a in CFG["avisos"]] + DEFAULT_ADMONITIONS,
                     key=lambda a: -len(a[0]))

warnings = []


def warn(msg):
    if msg not in warnings:
        warnings.append(msg)


def read_site_file(rel):
    """Lee un archivo de docs-site/ indicado en config.yml (diagramas, etc.)."""
    path = os.path.join(SITE_DIR, rel)
    if not os.path.isfile(path):
        warn(f"config.yml: no existe el archivo '{rel}'")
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


# Iconos y diagramas por carpeta (config.yml -> api.iconos / api.diagramas), por ID o nombre
ICON_BY_ID, DIAGRAM_BY_ID = {}, {}
for ref, icon in (CFG["api"]["iconos"] or {}).items():
    f = find_model(ref, folders)
    if f:
        ICON_BY_ID[f["id"]] = icon
    else:
        warn(f"config.yml: api.iconos: no existe la carpeta '{ref}'")
for ref, rel in (CFG["api"]["diagramas"] or {}).items():
    f = find_model(ref, folders)
    if f:
        DIAGRAM_BY_ID[f["id"]] = read_site_file(rel)
    else:
        warn(f"config.yml: api.diagramas: no existe la carpeta '{ref}'")


def icon_for(folder):
    """Icono de una carpeta: el suyo en config.yml, el de su carpeta raíz o el icono por defecto."""
    if not folder:
        return CFG["api"]["icono_por_defecto"]
    root = root_folder(folder)
    return ICON_BY_ID.get(folder["id"]) or ICON_BY_ID.get(root["id"]) or CFG["api"]["icono_por_defecto"]


def api_groups():
    """Grupos de la pestaña API: [(nombre o None, [carpetas raíz])]. Sin grupos: un único grupo sin nombre."""
    groups, used = [], set()
    for g in CFG["api"]["grupos"] or []:
        items = []
        for ref in g.get("carpetas") or []:
            f = find_model(ref, {k: v for k, v in folders.items() if not v.get("folderId")})
            if f is None:
                warn(f"config.yml: api.grupos '{g.get('nombre')}': no existe la carpeta raíz '{ref}'")
            elif f["id"] not in used:
                items.append(f)
                used.add(f["id"])
        if items:
            groups.append((g.get("nombre"), items))
    rest = [f for f in top if f["id"] not in used]
    if rest:
        groups.append((T["grupo_otros"] if groups else None, rest))
    return groups


# ================================================================ 1. enlaces en las descripciones
changed, new_desc = 0, {}
for mid, m in models.items():
    if m["model"] not in ("workspace", "folder", "http_request"):
        continue
    title = m["name"] if mid != workspace["id"] else T["titulo_enlace_workspace"]
    desc = with_link(m.get("description"), title, url_of(mid))
    new_desc[mid] = desc
    if desc != m.get("description"):
        m["description"] = desc
        m["updatedAt"] = max(NOW, str(m.get("updatedAt", "")))
        dump(m["_path"], {k: v for k, v in m.items() if not k.startswith("_")})
        changed += 1

if CFG["sitio"]["exportacion_json"]:
    json_path = os.path.join(WS_DIR, CFG["sitio"]["exportacion_json"])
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
        warn(f"config.yml: no existe la exportación '{CFG['sitio']['exportacion_json']}'")


# ================================================================ origen de cada página
# Tres fuentes, cada una con su color (ver extra/stylesheets/extra.css):
#   origen-api    -> generado desde la Info de Yaak
#   origen-equipo -> documentacion/
#   origen-sitio  -> docs-site/extra/
def origin_banner(kind, detail):
    return f'!!! origen-{kind} "{T["origen_" + kind]}"\n\n    {detail}\n'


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


# ================================================================ 2. páginas
if os.path.isdir(DOCS_DIR):
    shutil.rmtree(DOCS_DIR)
if os.path.isdir(EXTRA_DIR):
    shutil.copytree(EXTRA_DIR, DOCS_DIR)   # páginas y estilos escritos a mano
else:
    os.makedirs(DOCS_DIR)

# Páginas de extra/: cabecera "Sobre este sitio" y metadatos para el menú y las tarjetas.
# Cada página declara en su cabecera (todo opcional salvo "orden" para salir en el menú):
#   sitio:
#     orden: 10            # posición en la pestaña "Sobre este sitio"
#     titulo: Cómo funciona
#     icono: cog-transfer
#     resumen: Piezas, generador y limitaciones.
#     tarjeta: false       # no mostrar como tarjeta (sí en el menú)
SITE_INDEX = CFG["sobre_este_sitio"]["indice"]
site_pages = []
for _path in sorted(glob.glob(os.path.join(DOCS_DIR, "**", "*.md"), recursive=True)):
    _rel = os.path.relpath(_path, DOCS_DIR).replace(os.sep, "/")
    with open(_path, encoding="utf-8") as _fh:
        _text = _fh.read()
    _front, _body = split_front(_text)
    _head = _text[: len(_text) - len(_body)]
    _meta = _front.get("sitio") or {}
    if _rel == SITE_INDEX or "orden" in _meta:
        site_pages.append({"path": _rel, "orden": _meta.get("orden", 0),
                           "titulo": _meta.get("titulo") or md_title(_front, _body, _rel),
                           "icono": _meta.get("icono", "file-document-outline"),
                           "resumen": _meta.get("resumen") or summary(_body),
                           "tarjeta": _meta.get("tarjeta", True) and _rel != SITE_INDEX})
    _banner = origin_banner("sitio", T["origen_sitio_pagina"].format(ruta=_rel))
    with open(_path, "w", encoding="utf-8", newline="\n") as _fh:
        _fh.write(_head + insert_after_h1(_body, _banner))
site_pages.sort(key=lambda p: (p["path"] != SITE_INDEX, p["orden"], p["titulo"]))
site_index = next((p for p in site_pages if p["path"] == SITE_INDEX), None)


def site_cards(from_page):
    items = [p for p in site_pages if p["tarjeta"]]
    if not items:
        return ""
    lines = ['<div class="grid cards" markdown>', ""]
    for p in items:
        lines += [f"-   :material-{p['icono']}:{{ .lg .middle }} **[{p['titulo']}]({rel_from(from_page, p['path'])})**",
                  "", "    ---", "", f"    {p['resumen'] or '&nbsp;'}", ""]
    lines.append("</div>")
    return "\n".join(lines)


# Marcador para que una página de extra/ muestre las tarjetas de las demás
SITE_CARDS_MARK = "<!-- paginas-del-sitio -->"
for p in site_pages:
    _path = os.path.join(DOCS_DIR, p["path"])
    with open(_path, encoding="utf-8") as _fh:
        _text = _fh.read()
    if SITE_CARDS_MARK in _text:
        with open(_path, "w", encoding="utf-8", newline="\n") as _fh:
            _fh.write(_text.replace(SITE_CARDS_MARK, site_cards(p["path"])))


# ---------------------------------------------------------------- documentación propia (documentacion/)
# Fuente de contenido que no está en Yaak: .md (se publican) y .pdf (solo se enlazan).
# Se copia tal cual a docs/<carpeta>/ y se generan las páginas índice que falten.
DOC_SRC = os.path.join(WS_DIR, DOC_FOLDER)


def humanize(name):
    """'01-guias-de-uso' -> 'Guias de uso' (sin prefijo numérico de orden)."""
    name = re.sub(r"^\d+[-_ ]*", "", os.path.splitext(name)[0])
    name = name.replace("-", " ").replace("_", " ").strip()
    return name[:1].upper() + name[1:] if name else "Documento"


def file_size(path):
    size = os.path.getsize(path)
    return f"{size / 1024:.0f} KB" if size < 1024 * 1024 else f"{size / 1024 / 1024:.1f} MB"


def folder_for_ref(ref):
    """Carpeta raíz a la que se refiere 'bloques'/'carpetas': ID, nombre o número del nombre ("4. ...")."""
    roots = {k: v for k, v in folders.items() if not v.get("folderId")}
    if isinstance(ref, int) or (isinstance(ref, str) and ref.isdigit()):
        return next((f for f in roots.values() if re.match(rf"{int(ref)}\.\s", f["name"])), None)
    return find_model(ref, roots)


doc_tree = None          # árbol de documentacion/ para el menú y las páginas índice
doc_by_folder = {}       # ID de carpeta raíz -> documentos .md relacionados


def scan_docs(src_dir, rel_dir):
    """Recorre documentacion/, copia los archivos y devuelve el árbol del directorio."""
    node = {"dir": rel_dir, "title": None, "index": None, "subdirs": [], "docs": [], "pdfs": []}
    dst_dir = os.path.join(DOCS_DIR, rel_dir)
    os.makedirs(dst_dir, exist_ok=True)
    # Títulos opcionales de los PDF en la cabecera del index.md de la carpeta (no se lee el PDF):
    #   pdfs:
    #     nombre-del-archivo.pdf: Título que se muestra
    pdf_titles = {}
    index_src = os.path.join(src_dir, "index.md")
    if os.path.isfile(index_src):
        with open(index_src, encoding="utf-8") as fh:
            pdf_titles = split_front(fh.read())[0].get("pdfs") or {}
    for name in sorted(os.listdir(src_dir)):
        if name.startswith("."):
            continue
        src, rel = os.path.join(src_dir, name), f"{rel_dir}/{name}"
        if os.path.isdir(src):
            child = scan_docs(src, rel)
            if child["docs"] or child["pdfs"] or child["subdirs"] or child["index"]:
                node["subdirs"].append(child)
            continue
        ext = os.path.splitext(name)[1].lower()
        if ext == ".md":
            with open(src, encoding="utf-8") as fh:
                front, body = split_front(fh.read())
            title = md_title(front, body, humanize(name))
            # Etiqueta común para todo lo que viene de documentacion/
            tags = list(front.get("tags") or [])
            if T["etiqueta_documentacion"] not in tags:
                tags.append(T["etiqueta_documentacion"])
            front["tags"] = tags
            banner = origin_banner("equipo", T["origen_equipo_doc"].format(ruta=rel))
            with open(os.path.join(dst_dir, name), "w", encoding="utf-8", newline="\n") as fh:
                fh.write("---\n" + yaml.safe_dump(front, allow_unicode=True, sort_keys=False) + "---\n\n"
                         + insert_after_h1(body.lstrip("\n"), banner))
            doc = {"path": rel, "title": title, "summary": summary(body)}
            if name.lower() == "index.md":
                node["index"], node["title"] = doc, title
                continue
            node["docs"].append(doc)
            # Relación con carpetas de la API: 'carpetas' (o 'bloques') con IDs, nombres o números
            for ref in (front.get("carpetas") or []) + (front.get("bloques") or []):
                f = folder_for_ref(ref)
                if f:
                    doc_by_folder.setdefault(f["id"], []).append(doc)
                else:
                    warn(f"{rel}: no hay ninguna carpeta raíz que corresponda a {ref!r} (en 'carpetas'/'bloques')")
        else:
            shutil.copy2(src, os.path.join(dst_dir, name))   # PDF, imágenes y otros adjuntos
            if ext == ".pdf":
                node["pdfs"].append({"path": rel, "title": str(pdf_titles.get(name) or humanize(name)), "size": file_size(src)})
    if node["title"] is None:
        node["title"] = T["equipo_titulo"] if rel_dir == DOC_FOLDER else humanize(os.path.basename(rel_dir))
    return node


def doc_cards(from_page, subdirs=(), docs=(), pdfs=()):
    lines = ['<div class="grid cards" markdown>', ""]
    for d in subdirs:
        lines += [f"-   :material-folder-open:{{ .lg .middle }} **[{d['title']}]({rel_from(from_page, d['dir'] + '/index.md')})**",
                  "", "    ---", "", f"    {d['index']['summary'] if d['index'] and d['index']['summary'] else T['carpeta_documentacion']}", ""]
    for d in docs:
        lines += [f"-   :material-file-document:{{ .lg .middle }} **[{d['title']}]({rel_from(from_page, d['path'])})**",
                  "", "    ---", "", f"    {d['summary'] or '&nbsp;'}", ""]
    for p in pdfs:
        lines += [f"-   :material-file-pdf-box:{{ .lg .middle }} **[{p['title']}]({rel_from(from_page, p['path'])}){{ target=_blank }}**",
                  "", "    ---", "", f"    {T['pdf_resumen'].format(tamano=p['size'])}", ""]
    lines.append("</div>")
    return "\n".join(lines)


def write_doc_indexes(node):
    """Página índice de cada carpeta: la escrita a mano (index.md) más la lista de su contenido."""
    index_rel = f"{node['dir']}/index.md"
    path = os.path.join(DOCS_DIR, index_rel)
    listing = doc_cards(index_rel, node["subdirs"], node["docs"], node["pdfs"])
    if node["index"]:
        with open(path, encoding="utf-8") as fh:
            content = fh.read().rstrip()
        content += f"\n\n## {T['contenido']}\n\n" + listing + "\n"
    else:
        intro = (T["equipo_intro"].format(carpeta=DOC_FOLDER) + "\n\n") if node["dir"] == DOC_FOLDER else ""
        banner = origin_banner("equipo", T["origen_equipo_carpeta"].format(ruta=node["dir"]))
        content = (f"---\ntags:\n  - {T['etiqueta_documentacion']}\n---\n\n# :material-bookshelf: {node['title']}\n\n"
                   f"{banner}\n{intro}## {T['contenido']}\n\n{listing}\n")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    for child in node["subdirs"]:
        write_doc_indexes(child)


def doc_nav(node):
    items = [f"{node['dir']}/index.md"]
    for child in node["subdirs"]:
        items.append({child["title"]: doc_nav(child)})
    items += [{d["title"]: d["path"]} for d in node["docs"]]
    items += [{f"{p['title']} (PDF)": p["path"]} for p in node["pdfs"]]
    return items


if os.path.isdir(DOC_SRC):
    doc_tree = scan_docs(DOC_SRC, DOC_FOLDER)
    write_doc_indexes(doc_tree)


# ---------------------------------------------------------------- utilidades de las páginas de la API
def write(model_id, content, front=None):
    path = os.path.join(DOCS_DIR, page[model_id])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    head = ""
    if front:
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
cut = CFG["portada"]["introduccion_hasta"]
intro = (ws_desc.split(cut)[0] if cut else ws_desc).strip()
route_diagram = read_site_file(CFG["portada"]["diagrama"]) if CFG["portada"]["diagrama"] else ""


def button_target(dest):
    """Destino de un botón de la portada: ID o nombre de carpeta/petición, o ruta de una página."""
    m = find_model(dest, {**folders, **requests})
    if m:
        return page[m["id"]]
    if str(dest).endswith(".md"):
        return str(dest)
    warn(f"config.yml: portada.botones: no existe el destino '{dest}'")
    return None


buttons = []
for b in CFG["portada"]["botones"] or []:
    target = button_target(b.get("destino"))
    if target:
        icon = f":material-{b['icono']}: " if b.get("icono") else ""
        cls = ".md-button .md-button--primary" if b.get("principal") else ".md-button"
        buttons.append(f"[{icon}{b.get('texto', target)}]({target}){{ {cls} }}")
if doc_tree:
    buttons.append(f"[:material-bookshelf: {T['pestana_equipo']}]({DOC_FOLDER}/index.md){{ .md-button }}")
if any(p["path"] == "mkdocs/index.md" for p in site_pages):
    buttons.append("[:material-palette: Posibilidades de MkDocs](mkdocs/index.md){ .md-button }")

write(API_ID, f"""# :material-api: {T['api_titulo']}

{origin_banner("api", T["origen_api_indice"])}
{intro}

{route_diagram}

{group_cards(API_ID)}
""", {"tags": [T["etiqueta_api"]]})

doc_section = ""
equipo_box = ""
if doc_tree:
    doc_section = f"""## :material-bookshelf: {T['pestana_equipo']} {{ .seccion-equipo }}

{T['portada_seccion_equipo'].format(carpeta=DOC_FOLDER)}

{doc_cards("index.md", doc_tree["subdirs"], doc_tree["docs"], doc_tree["pdfs"])}
"""
    equipo_box = (f'!!! origen-equipo "{T["origen_equipo"]}"\n\n    {T["portada_caja_equipo"]}\n\n'
                  f'    [:material-arrow-right: {T["portada_ver_equipo"]}]({DOC_FOLDER}/index.md)\n')

sitio_box = sitio_section = ""
if site_pages:
    sitio_target = site_index["path"] if site_index else site_pages[0]["path"]
    sitio_box = (f'!!! origen-sitio "{T["origen_sitio"]}"\n\n    {T["portada_caja_sitio"]}\n\n'
                 f'    [:material-arrow-right: {T["portada_ver_sitio"]}]({sitio_target})\n')
    sitio_section = f"## :material-cog-outline: {T['pestana_sitio']} {{ .seccion-sitio }}\n\n{site_cards('index.md')}\n"

write(workspace["id"], f"""---
hide:
  - navigation
  - toc
---

# :material-api: {workspace['name']}

{intro}

{chr(10).join(buttons)}

{T['portada_tres_tipos']}

<div class="grid" markdown>

!!! origen-api "{T['api_titulo']}"

    {T['portada_caja_api']}

    [:material-arrow-right: {T['portada_ver_api']}](api/index.md)

{equipo_box}
{sitio_box}
</div>

## :material-api: {T['api_titulo']} {{ .seccion-api }}

{route_diagram}

{group_cards(workspace["id"])}

{doc_section}
{sitio_section}""")

# ---------------------------------------------------------------- carpetas
for fid, f in folders.items():
    subs, reqs = children(fid)
    body = [f"# :material-{icon_for(root_folder(f))}: {f['name']}", ""]
    if crumb(f):
        body += [f"*{crumb(f)}*", ""]
    body += [origin_banner("api", T["origen_api_carpeta"]), ""]
    body += [admonitionize(strip_link(f.get("description"))), ""]
    if fid in DIAGRAM_BY_ID:
        body += [f"## {T['diagrama']}", "", DIAGRAM_BY_ID[fid], ""]
    if subs or reqs:
        body += [f"## {T['contenido']}", "", cards(fid, subs + reqs), ""]
    related = doc_by_folder.get(fid)
    if related:
        body += [f"## {T['relacionada']}", "", doc_cards(page[fid], docs=related), ""]
    write(fid, "\n".join(body), {"tags": [root_folder(f)["name"]]})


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
        return T["ninguno"]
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

    detail = [f"#### {T['parametros']}", "", table(params, [T["activo"], T["nombre"], T["valor"]]), "",
              f"#### {T['cabeceras']}", "", table(headers, [T["activa"], T["nombre"], T["valor"]]), "",
              f"#### {T['autenticacion']}", "", AUTH_NAMES.get(auth_type, auth_type), ""]
    if auth:
        shown = {k: ("••••••" if k in ("password", "secret") else v) for k, v in auth.items()}
        detail += [fence(json.dumps(shown, ensure_ascii=False, indent=2), "json"), ""]
    if body.get("text"):
        lang = "json" if "json" in (r.get("bodyType") or "") else ""
        detail += [f"#### {T['body']}", "", f"{T['tipo']}: `{r.get('bodyType')}`", "", fence(body["text"], lang), ""]
    elif body.get("form"):
        detail += [f"#### {T['body_formulario']}", "", table(body["form"], [T["activo"], T["nombre"], T["valor"]]), ""]

    with open(r["_path"], encoding="utf-8") as fh:
        raw_yaml = fh.read().strip()

    tabs = "\n".join([
        f'=== ":material-format-list-bulleted: {T["tab_peticion"]}"', "", indent("\n".join(detail)), "",
        f'=== ":material-console: {T["tab_curl"]}"', "", indent(fence(curl_for(r), "bash")), "",
        indent(f'!!! note "{T["curl_nota_titulo"]}"\n\n    {T["curl_nota"]}'), "",
        f'=== ":material-file-code: {T["tab_yaml"].format(archivo=os.path.basename(r["_path"]))}"', "",
        indent(fence(raw_yaml, "yaml")), "",
    ])

    content = "\n".join([
        f"# {r['name']}", "",
        f"*{crumb(r)}*", "",
        origin_banner("api", T["origen_api_peticion"]),
        f"{method_badge(method)} `{r.get('url', '')}`", "",
        admonitionize(strip_link(r.get("description"))), "",
        f"## {T['detalles']}", "", tabs, "",
        f"<small>{T['id_yaak']}: `{rid}`</small>",
    ])
    write(rid, content, {"tags": [method.upper(), root_folder(r)["name"]]})


# ================================================================ 3. navegación y mkdocs.yml
def nav_items(parent_id):
    subs, reqs = children(parent_id)
    items = []
    for f in subs:
        items.append({f["name"]: [page[f["id"]]] + nav_items(f["id"])})
    for r in reqs:
        items.append({r["name"]: page[r["id"]]})
    return items


nav = [{T["pestana_inicio"]: "index.md"}]
api_nav = [page[API_ID]]
for gname, items in api_groups():
    entries = [{f["name"]: [page[f["id"]]] + nav_items(f["id"])} for f in items]
    if gname:
        api_nav.append({gname: entries})
    else:
        api_nav += entries
nav.append({T["pestana_api"]: api_nav})
if doc_tree:
    nav.append({T["pestana_equipo"]: doc_nav(doc_tree)})
if site_pages:
    sitio_nav = []
    for p in site_pages:
        sitio_nav.append(p["path"] if p["path"] == SITE_INDEX else {p["titulo"]: p["path"]})
    nav.append({T["pestana_sitio"]: sitio_nav})
nav_yaml = yaml.safe_dump({"nav": nav}, allow_unicode=True, sort_keys=False, width=10**9)

S = CFG["sitio"]
site_name = S["nombre"] or f"{workspace['name']} · Documentación"
social = ""
if S["enlaces"]:
    social = "  social:\n" + "".join(
        f"    - icon: {e.get('icono', 'material/link')}\n      link: {e['url']}\n      name: {e.get('nombre', e['url'])}\n"
        for e in S["enlaces"])
description = f"site_description: {json.dumps(S['descripcion'], ensure_ascii=False)}\n" if S["descripcion"] else ""
favicon = "  favicon: assets/favicon.svg\n" if os.path.isfile(os.path.join(DOCS_DIR, "assets", "favicon.svg")) else ""
extra_css = "extra_css:\n  - stylesheets/extra.css\n\n" if os.path.isfile(os.path.join(DOCS_DIR, "stylesheets", "extra.css")) else ""
snippets = ("  - pymdownx.snippets:\n      base_path: [includes]\n      auto_append: [abbreviations.md]\n"
            if os.path.isfile(os.path.join(SITE_DIR, "includes", "abbreviations.md")) else "")

MKDOCS_YML = f"""# Generado por generate.py: no editar a mano (se sobrescribe en cada ejecución).
# Para cambiar algo del sitio, edita config.yml.
site_name: {json.dumps(site_name, ensure_ascii=False)}
{description}site_url: {BASE_URL}/
docs_dir: docs
copyright: {T['copyright']}

theme:
  name: material
  language: {S['idioma']}
  icon:
    logo: material/api
    repo: material/git
{favicon}  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: {S['color_principal']}
      accent: {S['color_acento']}
      toggle:
        icon: material/weather-night
        name: Cambiar a modo oscuro
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: {S['color_principal']}
      accent: {S['color_acento']}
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
      lang: {S['idioma']}
  - tags
  - git-revision-date-localized:
      type: timeago
      locale: {S['idioma']}
      enable_creation_date: true
      fallback_to_build_date: true
      strict: false          # páginas recién generadas sin commit: usar la fecha actual sin avisar
      enable_git_follow: false  # evita fechas incoherentes al seguir renombrados de archivos generados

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

with open(os.path.join(SITE_DIR, "mkdocs.yml"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(MKDOCS_YML)


# ================================================================ resumen
def count(node):
    n_md = len(node["docs"]) + (1 if node["index"] else 0)
    n_pdf = len(node["pdfs"])
    for c in node["subdirs"]:
        a, b = count(c)
        n_md, n_pdf = n_md + a, n_pdf + b
    return n_md, n_pdf


n_docs, n_pdfs = count(doc_tree) if doc_tree else (0, 0)
for w in warnings:
    print(f"AVISO: {w}")
print(f"Páginas: {len(page)} | descripciones actualizadas: {changed} | enlaces a {BASE_URL}"
      f" | {DOC_FOLDER}/: {n_docs} md, {n_pdfs} pdf")
