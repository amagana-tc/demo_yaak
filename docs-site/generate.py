#!/usr/bin/env python3
"""Genera la documentación MkDocs del workspace de Yaak y enlaza cada Info con su página.

Fuente de verdad: los archivos yaak.*.yaml de la carpeta padre (las descripciones que se
escriben en Yaak). El script:

  1. Añade (o actualiza) al principio de la descripción de cada recurso un enlace directo
     a su página:   > **Documentación:** [Título](URL)
  2. Genera una página por carpeta y por petición en docs-site/docs/, copia las páginas
     escritas a mano de docs-site/extra/ y crea docs-site/mkdocs.yml con la navegación.
  3. Mantiene las mismas descripciones en yaak-demo-collection.json.

Es idempotente: se puede ejecutar tantas veces como se quiera.

Uso:
    python3 docs-site/generate.py                                  # enlaces a http://localhost:8086
    DOCS_BASE_URL=https://docs.ejemplo.com python3 docs-site/generate.py

Después de ejecutarlo, vuelve a abrir el workspace en Yaak para que cargue las descripciones.
"""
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
BASE_URL = os.environ.get("DOCS_BASE_URL", "http://localhost:8086").rstrip("/")
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")

# Bloque de enlace que se añade a las descripciones (y se quita al generar las páginas)
LINK_RE = re.compile(r"\A> \*\*Documentación:\*\* \[[^\]]*\]\([^)]*\)\n*")

# Icono (Material Design) y grupo de pestaña para cada bloque, por su número
ICONS = {1: "database-edit", 2: "file-document-multiple", 3: "family-tree", 4: "shield-key",
         5: "function-variant", 6: "link-variant", 7: "login", 8: "lock", 9: "console",
         10: "puzzle", 11: "console-line", 12: "playlist-play", 13: "scale-balance",
         14: "git", 15: "share-variant"}
GROUPS = [("Fundamentos", range(1, 6)), ("Avanzado", range(6, 11)), ("CLI y equipo", range(11, 16))]

# Secciones de las descripciones que se muestran como avisos (admonitions) de colores
ADMONITIONS = [
    ("Por qué está en la demo", "tip"), ("Por qué existe", "question"), ("Truco", "tip"),
    ("Nota técnica", "info"), ("Sobre esta petición", "info"), ("Sobre esta Info", "info"), ("A tener en cuenta", "warning"),
    ("Limitaciones", "warning"), ("Seguridad", "danger"), ("Requisito", "note"),
    ("Antes de la demo", "example"), ("Extra", "example"), ("Casos de uso", "example"),
    ("Mensaje clave", "success"), ("Resultado", "success"),
]

# Diagramas Mermaid que se añaden a algunas carpetas
DIAGRAMS = {
    "fl_demoherenc1": """```mermaid
flowchart LR
    P["Petición"] -->|no definida| S["Subcarpeta 3.1"] -->|no definida| C["Carpeta 3"]
    C -->|no definida| E["Entorno activo<br/>Desarrollo / Producción"] -->|no definida| G["Global Variables"]
    style P fill:#3949ab,color:#fff
```
*Yaak busca cada variable del nivel más cercano al más lejano y usa el primer valor que encuentra.*""",
    "fl_demochain01": """```mermaid
sequenceDiagram
    autonumber
    participant Y as Yaak
    participant A as JSONPlaceholder
    Y->>A: GET /users/3 (Paso 1)
    A-->>Y: { "id": 3, ... }
    Note over Y: response.body.path('$.id') = 3
    Y->>A: GET /posts?userId=3 (Paso 2)
    A-->>Y: posts del usuario 3
```""",
    "fl_demologin01": """```mermaid
sequenceDiagram
    autonumber
    participant Y as Yaak
    participant D as dummyjson.com
    Y->>Y: Resolver ${[ access_token ]}
    alt Sin respuesta de "1. Login" o con más de 1800 s
        Y->>D: POST /auth/login (usuario, password)
        D-->>Y: { "accessToken": "eyJ..." }
    else Token vigente
        Note over Y: Reutiliza el token guardado
    end
    Y->>D: GET /auth/me (Authorization: Bearer eyJ...)
    D-->>Y: Perfil de Emily
```""",
    "fl_demobat0001": """```mermaid
flowchart LR
    T["Terminal<br/>yaak send fl_demobat0001"] --> R1["1. Comprobar servicio"] --> R2["2. Crear"] --> R3["3. Actualizar"]
    R3 --> R4["4. Borrar"] --> R5["5. Cabecera"] --> R6["6. Estado 200"]
    R6 --> S{"¿Algún error?"}
    S -->|no| OK["Send summary: 6 succeeded<br/>código de salida 0"]
    S -->|sí| KO["código de salida ≠ 0<br/>el pipeline falla"]
    style OK fill:#2e7d32,color:#fff
    style KO fill:#c62828,color:#fff
```""",
    "fl_demogit0001": """```mermaid
gitGraph
    commit id: "workspace"
    commit id: "bloques 1-5"
    commit id: "bloques 6-7"
    branch feature/secretos-y-curl
    commit id: "bloque 8"
    commit id: "bloque 9"
    checkout main
    commit id: "fix base64" type: HIGHLIGHT
    merge feature/secretos-y-curl
    branch feature/plugins-propios
    commit id: "bloque 10"
    checkout main
    merge feature/plugins-propios
    branch feature/cli
    commit id: "bloques 11-13"
    checkout main
    merge feature/cli
    commit id: "README y bloque 14"
```
*Historial real del repositorio, simplificado (`git log --graph --oneline --all`).*""",
    "fl_demoext0001": """```mermaid
flowchart TD
    A{"¿Usa Yaak?"} -->|sí| Y["Exportación JSON<br/>o repositorio aparte"]
    A -->|no| B{"¿Usa Postman?"}
    B -->|sí| P["Colección generada<br/>desde OpenAPI"]
    B -->|no| O["Especificación OpenAPI<br/>+ documentación"]
    A -.->|consulta puntual| C["cURL / snippet"]
    style O fill:#3949ab,color:#fff
```""",
}


# ---------------------------------------------------------------- YAML sin convertir fechas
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


# ---------------------------------------------------------------- utilidades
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


def block_number(name):
    m = re.match(r"(\d+)\.", name)
    return int(m.group(1)) if m else None


def summary(desc, limit=150):
    """Primera frase útil de una descripción (para las tarjetas)."""
    for line in strip_link(desc).split("\n"):
        line = line.strip()
        if line and not line.startswith(("#", "|", "```", ">", "-")):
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


# ---------------------------------------------------------------- leer el workspace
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


def icon_for(folder):
    n = block_number(folder["name"]) if folder else None
    return ICONS.get(n, "folder-outline")


# ---------------------------------------------------------------- 1. enlaces en las descripciones
changed, new_desc = 0, {}
for mid, m in models.items():
    if m["model"] not in ("workspace", "folder", "http_request"):
        continue
    title = m["name"] if mid != workspace["id"] else "Inicio"
    desc = with_link(m.get("description"), title, url_of(mid))
    new_desc[mid] = desc
    if desc != m.get("description"):
        m["description"] = desc
        m["updatedAt"] = max(NOW, str(m.get("updatedAt", "")))
        dump(m["_path"], {k: v for k, v in m.items() if not k.startswith("_")})
        changed += 1

json_path = os.path.join(WS_DIR, "yaak-demo-collection.json")
if os.path.exists(json_path):
    with open(json_path, encoding="utf-8") as fh:
        data = json.load(fh)
    for key in ("workspaces", "folders", "httpRequests"):
        for m in data["resources"].get(key, []):
            if m["id"] in new_desc:
                m["description"] = new_desc[m["id"]]
    with open(json_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)

# ---------------------------------------------------------------- 2. páginas
if os.path.isdir(DOCS_DIR):
    shutil.rmtree(DOCS_DIR)
shutil.copytree(EXTRA_DIR, DOCS_DIR)   # páginas y estilos escritos a mano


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


# Portada --------------------------------------------------------------
ws_desc = strip_link(workspace.get("description"))
intro = ws_desc.split("## Guion")[0].strip()
top, _ = children(None)
group_sections = []
for gname, nums in GROUPS:
    items = [f for f in top if block_number(f["name"]) in nums]
    if items:
        group_sections.append(f"## {gname}\n\n{cards(workspace['id'], items)}")

write(workspace["id"], f"""---
hide:
  - navigation
  - toc
---

# :material-api: {workspace['name']}

{intro}

[:material-rocket-launch: Empezar por el bloque 1]({rel_link(workspace['id'], top[0]['id'])}){{ .md-button .md-button--primary }}
[:material-palette: Posibilidades de MkDocs](mkdocs/index.md){{ .md-button }}

```mermaid
flowchart LR
    F["Fundamentos<br/>bloques 1-5"] --> A["Avanzado<br/>bloques 6-10"] --> C["CLI y equipo<br/>bloques 11-15"]
    style F fill:#3949ab,color:#fff
    style A fill:#5c6bc0,color:#fff
    style C fill:#7986cb,color:#fff
```

{chr(10).join(group_sections)}

!!! info "Cómo se genera esta documentación"

    Cada página sale de la descripción (pestaña **Info**) de su carpeta o petición en Yaak, con
    `docs-site/generate.py`. En Yaak, cada Info empieza con un enlace directo a su página.
    Si cambias una Info, sigue la guía [Cómo actualizar esta documentación](mantenimiento.md).
    Cómo está montado por dentro: [Cómo funciona](arquitectura.md).
    Despliegue en producción (pendiente de decidir): [Despliegue](despliegue.md).
""")

# Carpetas ---------------------------------------------------------------
for fid, f in folders.items():
    subs, reqs = children(fid)
    body = [f"# :material-{icon_for(root_folder(f))}: {f['name']}", ""]
    if crumb(f):
        body += [f"*{crumb(f)}*", ""]
    body += [admonitionize(strip_link(f.get("description"))), ""]
    if fid in DIAGRAMS:
        body += ["## Diagrama", "", DIAGRAMS[fid], ""]
    if subs or reqs:
        body += ["## Contenido", "", cards(fid, subs + reqs), ""]
    write(fid, "\n".join(body), {"tags": [root_folder(f)["name"]]})


# Peticiones ----------------------------------------------------------------
AUTH_NAMES = {None: "Heredada de la carpeta o del workspace", "none": "Sin autenticación",
              "bearer": "Bearer token", "basic": "Basic", "apikey": "API Key", "jwt": "JWT",
              "oauth2": "OAuth 2.0"}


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
        return "*Ninguno.*"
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

    detail = ["#### Parámetros", "", table(params, ["Activo", "Nombre", "Valor"]), "",
              "#### Cabeceras", "", table(headers, ["Activa", "Nombre", "Valor"]), "",
              "#### Autenticación", "", AUTH_NAMES.get(auth_type, auth_type), ""]
    if auth:
        shown = {k: ("••••••" if k in ("password", "secret") else v) for k, v in auth.items()}
        detail += [fence(json.dumps(shown, ensure_ascii=False, indent=2), "json"), ""]
    if body.get("text"):
        lang = "json" if "json" in (r.get("bodyType") or "") else ""
        detail += ["#### Body", "", f"Tipo: `{r.get('bodyType')}`", "", fence(body["text"], lang), ""]
    elif body.get("form"):
        detail += ["#### Body (formulario)", "", table(body["form"], ["Activo", "Nombre", "Valor"]), ""]

    with open(r["_path"], encoding="utf-8") as fh:
        raw_yaml = fh.read().strip()

    tabs = "\n".join([
        '=== ":material-format-list-bulleted: Petición"', "", indent("\n".join(detail)), "",
        '=== ":material-console: cURL"', "", indent(fence(curl_for(r), "bash")), "",
        indent('!!! note "Variables sin resolver"\n\n    Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. '
               'Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.'), "",
        f'=== ":material-file-code: YAML ({os.path.basename(r["_path"])})"', "", indent(fence(raw_yaml, "yaml")), "",
    ])

    content = "\n".join([
        f"# {r['name']}", "",
        f"*{crumb(r)}*", "",
        f"{method_badge(method)} `{r.get('url', '')}`", "",
        admonitionize(strip_link(r.get("description"))), "",
        "## Detalles", "", tabs, "",
        f"<small>ID en Yaak: `{rid}`</small>",
    ])
    write(rid, content, {"tags": [method.upper(), root_folder(r)["name"]]})


# ---------------------------------------------------------------- 3. navegación y mkdocs.yml
def nav_items(parent_id):
    subs, reqs = children(parent_id)
    items = []
    for f in subs:
        items.append({f["name"]: [page[f["id"]]] + nav_items(f["id"])})
    for r in reqs:
        items.append({r["name"]: page[r["id"]]})
    return items


nav = [{"Inicio": "index.md"}]
for gname, nums in GROUPS:
    group = [f for f in top if block_number(f["name"]) in nums]
    if group:
        nav.append({gname: [{f["name"]: [page[f["id"]]] + nav_items(f["id"])} for f in group]})
nav += [{"Cómo funciona": "arquitectura.md"}, {"Cómo actualizar": "mantenimiento.md"}, {"Despliegue (pendiente)": "despliegue.md"}, {"Etiquetas": "etiquetas.md"}, {"Posibilidades de MkDocs": "mkdocs/index.md"}]
nav_yaml = yaml.safe_dump({"nav": nav}, allow_unicode=True, sort_keys=False, width=10**9)

MKDOCS_YML = f"""# Generado por generate.py: no editar a mano (se sobrescribe en cada ejecución)
site_name: "{workspace['name']} · Documentación"
site_description: Documentación del workspace de demostración de Yaak
site_url: {BASE_URL}/
docs_dir: docs
copyright: Generado desde las descripciones de Yaak con <code>docs-site/generate.py</code>

theme:
  name: material
  language: es
  icon:
    logo: material/api
    repo: material/git
  favicon: assets/favicon.svg
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: indigo
      accent: deep orange
      toggle:
        icon: material/weather-night
        name: Cambiar a modo oscuro
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: indigo
      accent: deep orange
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
      lang: es
  - tags
  - git-revision-date-localized:
      type: timeago
      locale: es
      enable_creation_date: true
      fallback_to_build_date: true
      strict: false          # páginas recién generadas sin commit: usar la fecha actual sin avisar
      enable_git_follow: false  # evita fechas incoherentes al seguir renombrados de archivos generados

extra_css:
  - stylesheets/extra.css

extra:
  generator: false
  social:
    - icon: material/api
      link: https://yaak.app/docs
      name: Documentación de Yaak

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
  - pymdownx.snippets:
      base_path: [includes]
      auto_append: [abbreviations.md]
  - pymdownx.superfences:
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

print(f"Páginas: {len(page)} | descripciones actualizadas: {changed} | enlaces a {BASE_URL}")
