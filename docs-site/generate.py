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

# ---------------------------------------------------------------- origen de cada página
# Tres fuentes, cada una con su color (ver extra/stylesheets/extra.css):
#   origen-api    -> generado desde la Info de Yaak
#   origen-equipo -> documentacion/
#   origen-sitio  -> docs-site/extra/
def origin_banner(kind, detail):
    titles = {"api": "Documentación de la API · generada desde Yaak",
              "equipo": "Documentación del equipo",
              "sitio": "Sobre este sitio"}
    return f'!!! origen-{kind} "{titles[kind]}"\n\n    {detail}\n'


def insert_after_h1(body, banner):
    """Coloca la cabecera de origen justo después del primer '# Título' (o al principio)."""
    m = re.search(r"^# .+$", body, re.M)
    if not m:
        return banner + "\n" + body
    return body[: m.end()] + "\n\n" + banner + body[m.end():]


# ---------------------------------------------------------------- 2. páginas
if os.path.isdir(DOCS_DIR):
    shutil.rmtree(DOCS_DIR)
shutil.copytree(EXTRA_DIR, DOCS_DIR)   # páginas y estilos escritos a mano

# Cabecera "Sobre este sitio" en las páginas de extra/
for _path in glob.glob(os.path.join(DOCS_DIR, "**", "*.md"), recursive=True):
    _rel = os.path.relpath(_path, DOCS_DIR)
    with open(_path, encoding="utf-8") as _fh:
        _front_m = re.match(r"\A---\n.*?\n---\n?", _fh.read(), re.S) or None
    with open(_path, encoding="utf-8") as _fh:
        _text = _fh.read()
    _head = _front_m.group(0) if _front_m else ""
    _body = _text[len(_head):]
    _banner = origin_banner("sitio", f"Página de la herramienta de documentación. Fuente: `docs-site/extra/{_rel}`.")
    with open(_path, "w", encoding="utf-8", newline="\n") as _fh:
        _fh.write(_head + insert_after_h1(_body, _banner))


# ---------------------------------------------------------------- documentación propia (documentacion/)
# Fuente de contenido que no está en Yaak: .md (se publican) y .pdf (solo se enlazan).
# Se copia tal cual a docs/documentacion/ y se generan las páginas índice que falten.
DOC_SRC = os.path.join(WS_DIR, "documentacion")
DOC_DST = os.path.join(DOCS_DIR, "documentacion")
FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n?", re.S)


def humanize(name):
    """'01-guias-de-uso' -> 'Guias de uso' (sin prefijo numérico de orden)."""
    name = re.sub(r"^\d+[-_ ]*", "", os.path.splitext(name)[0])
    name = name.replace("-", " ").replace("_", " ").strip()
    return name[:1].upper() + name[1:] if name else "Documento"


def split_front(text):
    m = FRONT_RE.match(text)
    if not m:
        return {}, text
    return (yaml.safe_load(m.group(1)) or {}), text[m.end():]


def md_title(front, body, filename):
    if front.get("title"):
        return str(front["title"])
    m = re.search(r"^# (.+)$", body, re.M)
    return re.sub(r"[*`]|:[a-z0-9-]+:", "", m.group(1)).strip() if m else humanize(filename)


def file_size(path):
    size = os.path.getsize(path)
    return f"{size / 1024:.0f} KB" if size < 1024 * 1024 else f"{size / 1024 / 1024:.1f} MB"


doc_tree = None          # árbol de documentacion/ para el menú y las páginas índice
doc_by_block = {}        # número de bloque -> documentos .md relacionados
doc_warnings = []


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
            title = md_title(front, body, name)
            # Etiqueta común para todo lo que viene de documentacion/
            tags = list(front.get("tags") or [])
            if "Documentación" not in tags:
                tags.append("Documentación")
            front["tags"] = tags
            banner = origin_banner("equipo", f"Documento del equipo, fuera de Yaak. Fuente: `{rel}`.")
            with open(os.path.join(dst_dir, name), "w", encoding="utf-8", newline="\n") as fh:
                fh.write("---\n" + yaml.safe_dump(front, allow_unicode=True, sort_keys=False) + "---\n\n"
                         + insert_after_h1(body.lstrip("\n"), banner))
            doc = {"path": rel, "title": title, "summary": summary(body)}
            if name.lower() == "index.md":
                node["index"], node["title"] = doc, title
                continue
            node["docs"].append(doc)
            for b in front.get("bloques") or []:
                try:
                    doc_by_block.setdefault(int(b), []).append(doc)
                except (TypeError, ValueError):
                    doc_warnings.append(f"{rel}: 'bloques' debe ser una lista de números (valor: {b!r})")
        else:
            shutil.copy2(src, os.path.join(dst_dir, name))   # PDF, imágenes y otros adjuntos
            if ext == ".pdf":
                node["pdfs"].append({"path": rel, "title": str(pdf_titles.get(name) or humanize(name)), "size": file_size(src)})
    if node["title"] is None:
        node["title"] = "Documentación" if rel_dir == "documentacion" else humanize(os.path.basename(rel_dir))
    return node


def rel_from(from_page, to_path):
    return os.path.relpath(to_path, os.path.dirname(from_page) or ".")


def doc_cards(from_page, subdirs=(), docs=(), pdfs=()):
    lines = ['<div class="grid cards" markdown>', ""]
    for d in subdirs:
        lines += [f"-   :material-folder-open:{{ .lg .middle }} **[{d['title']}]({rel_from(from_page, d['dir'] + '/index.md')})**",
                  "", "    ---", "", f"    {d['index']['summary'] if d['index'] and d['index']['summary'] else 'Carpeta de documentación'}", ""]
    for d in docs:
        lines += [f"-   :material-file-document:{{ .lg .middle }} **[{d['title']}]({rel_from(from_page, d['path'])})**",
                  "", "    ---", "", f"    {d['summary'] or '&nbsp;'}", ""]
    for p in pdfs:
        lines += [f"-   :material-file-pdf-box:{{ .lg .middle }} **[{p['title']}]({rel_from(from_page, p['path'])}){{ target=_blank }}**",
                  "", "    ---", "", f"    PDF · {p['size']} · se abre en una pestaña nueva", ""]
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
        content += "\n\n## Contenido\n\n" + listing + "\n"
    else:
        intro = ""
        if node["dir"] == "documentacion":
            intro = ("Documentación del equipo que no forma parte de la colección de Yaak. Se publica sola: "
                     "basta con dejar el archivo en la carpeta `documentacion/` del repositorio y regenerar.\n\n")
        banner = origin_banner("equipo", f"Carpeta `{node['dir']}/` del repositorio. La lista se genera sola.")
        content = (f"---\ntags:\n  - Documentación\n---\n\n# :material-bookshelf: {node['title']}\n\n{banner}\n{intro}"
                   f"## Contenido\n\n{listing}\n")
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
    doc_tree = scan_docs(DOC_SRC, "documentacion")
    write_doc_indexes(doc_tree)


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


# Portada y página de entrada de la API -------------------------------
ws_desc = strip_link(workspace.get("description"))
intro = ws_desc.split("## Guion")[0].strip()
top, _ = children(None)

API_ID = "__api__"
page[API_ID] = "api/index.md"

ROUTE_DIAGRAM = """```mermaid
flowchart LR
    F["Fundamentos<br/>bloques 1-5"] --> A["Avanzado<br/>bloques 6-10"] --> C["CLI y equipo<br/>bloques 11-15"]
    style F fill:#3949ab,color:#fff
    style A fill:#5c6bc0,color:#fff
    style C fill:#7986cb,color:#fff
```"""


def group_cards(from_id):
    out = []
    for gname, nums in GROUPS:
        items = [f for f in top if block_number(f["name"]) in nums]
        if items:
            out.append(f"### {gname}\n\n{cards(from_id, items)}")
    return "\n\n".join(out)


write(API_ID, f"""# :material-api: Documentación de la API

{origin_banner("api", "Todas las páginas de esta sección se generan desde la **Info** de las carpetas y peticiones de Yaak.")}
{intro}

{ROUTE_DIAGRAM}

{group_cards(API_ID)}
""", {"tags": ["API"]})

doc_section = ""
if doc_tree:
    doc_section = f"""## :material-bookshelf: Documentación del equipo {{ .seccion-equipo }}

Guías, normativa y manuales que no forman parte de la colección. Se publican desde la carpeta
`documentacion/`.

{doc_cards("index.md", doc_tree["subdirs"], doc_tree["docs"], doc_tree["pdfs"])}
"""

SITE_PAGES = [("cog-transfer", "Cómo funciona", "arquitectura.md", "Piezas, generador y limitaciones."),
              ("file-document-edit", "Cómo actualizar", "mantenimiento.md", "Qué hacer cuando cambia una Info o un documento."),
              ("server-network", "Despliegue (pendiente)", "despliegue.md", "Publicar en otra máquina al hacer push."),
              ("leaf", "Generación desde Spring Boot (pendiente)", "spring-boot.md", "Skill para documentar APIs Spring Boot automáticamente."),
              ("palette", "Posibilidades de MkDocs", "mkdocs/index.md", "Escaparate del tema Material.")]
site_cards = "\n".join(['<div class="grid cards" markdown>', ""] + [
    f"-   :material-{i}:{{ .lg .middle }} **[{t}]({p})**\n\n    ---\n\n    {d}\n" for i, t, p, d in SITE_PAGES] + ["</div>"])

equipo_box = ('!!! origen-equipo "Documentación del equipo"\n\n    Guías, normativa y PDF que no están en Yaak.\n\n'
              '    [:material-arrow-right: Ver la documentación](documentacion/index.md)\n') if doc_tree else ""

write(workspace["id"], f"""---
hide:
  - navigation
  - toc
---

# :material-api: {workspace['name']}

{intro}

Este sitio reúne **tres tipos de documentación**, cada uno con su color:

<div class="grid" markdown>

!!! origen-api "Documentación de la API"

    Una página por carpeta y petición de la colección, generada desde la **Info de Yaak**.

    [:material-arrow-right: Ver la API](api/index.md)

{equipo_box}
!!! origen-sitio "Sobre este sitio"

    Cómo funciona esta documentación, cómo se actualiza y qué permite MkDocs.

    [:material-arrow-right: Ver](sobre-este-sitio/index.md)

</div>

## :material-api: Documentación de la API {{ .seccion-api }}

{ROUTE_DIAGRAM}

{group_cards(workspace["id"])}

{doc_section}
## :material-cog-outline: Sobre este sitio {{ .seccion-sitio }}

{site_cards}
""")

# Carpetas ---------------------------------------------------------------
for fid, f in folders.items():
    subs, reqs = children(fid)
    body = [f"# :material-{icon_for(root_folder(f))}: {f['name']}", ""]
    if crumb(f):
        body += [f"*{crumb(f)}*", ""]
    body += [origin_banner("api", "Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera."), ""]
    body += [admonitionize(strip_link(f.get("description"))), ""]
    if fid in DIAGRAMS:
        body += ["## Diagrama", "", DIAGRAMS[fid], ""]
    if subs or reqs:
        body += ["## Contenido", "", cards(fid, subs + reqs), ""]
    related = doc_by_block.get(block_number(f["name"])) if not f.get("folderId") else None
    if related:
        body += ["## Documentación relacionada", "", doc_cards(page[fid], docs=related), ""]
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
        origin_banner("api", "Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera."),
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
api_nav = [page[API_ID]]
for gname, nums in GROUPS:
    group = [f for f in top if block_number(f["name"]) in nums]
    if group:
        api_nav.append({gname: [{f["name"]: [page[f["id"]]] + nav_items(f["id"])} for f in group]})
nav.append({"API": api_nav})
if doc_tree:
    nav.append({"Documentación del equipo": doc_nav(doc_tree)})
# Páginas de extra/: hay que darlas de alta aquí
nav.append({"Sobre este sitio": ["sobre-este-sitio/index.md",
                                 {"Cómo funciona": "arquitectura.md"},
                                 {"Cómo actualizar": "mantenimiento.md"},
                                 {"Despliegue (pendiente)": "despliegue.md"},
                                 {"Generación desde Spring Boot (pendiente)": "spring-boot.md"},
                                 {"Posibilidades de MkDocs": "mkdocs/index.md"},
                                 {"Etiquetas": "etiquetas.md"}]})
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

n_docs = n_pdfs = 0
def _count(node):
    global n_docs, n_pdfs
    n_docs += len(node["docs"]) + (1 if node["index"] else 0); n_pdfs += len(node["pdfs"])
    for c in node["subdirs"]: _count(c)
if doc_tree:
    _count(doc_tree)
for w in doc_warnings:
    print(f"AVISO: {w}")
print(f"Páginas: {len(page)} | descripciones actualizadas: {changed} | enlaces a {BASE_URL}"
      f" | documentacion/: {n_docs} md, {n_pdfs} pdf")
