"""Especificación OpenAPI 3.0 a partir de una colección de Yaak (parte de docs-site/tool/).

Yaak no exporta a OpenAPI de serie (hay un plugin de la comunidad, openapi-exporter, que lo hace
desde la app). Esto construye una especificación APROXIMADA con lo que guardan los archivos de la
colección, sin necesidad de Yaak, en cada regeneración. Cada petición es una operación (método + ruta); si varias peticiones comparten método y
ruta, la primera define la operación y las demás se citan en su descripción.

Lo que se publica:
  - servidores y rutas: la URL de cada petición, con las variables resueltas con un entorno de Yaak
    (variables globales < entorno < carpetas, de fuera adentro);
  - parámetros de ruta (:id -> {id}), de consulta y cabeceras, con su valor como ejemplo;
  - cuerpo (JSON, formulario o texto) como ejemplo;
  - autenticación: solo el TIPO (basic / bearer), nunca usuarios, contraseñas ni tokens;
  - nombre, Info (sin la línea del enlace) y enlace a la página de la documentación.
Lo que no puede saber: respuestas y esquemas (Yaak no guarda respuestas en los archivos). Los
ejemplos que contienen plantillas ${[ ... ]} se omiten para no publicar valores internos.
"""
import json
import re

VAR_RE = re.compile(r"\$\{\[\s*([A-Za-z_][\w.-]*)\s*\]\}")      # ${[ nombre ]}
TEMPLATE_RE = re.compile(r"\$\{\[.*?\]\}")                       # cualquier plantilla
URL_RE = re.compile(r"^(https?://[^/?#]+)(.*)$")
SKIP_HEADERS = {"authorization", "content-type", "cookie"}


def _vars(env):
    return {v["name"]: str(v.get("value", "")) for v in (env or {}).get("variables") or []
            if v.get("enabled", True) and v.get("name")}


def _resolve(text, values, depth=5):
    """Sustituye ${[ nombre ]} por su valor (también si el valor tiene otras variables)."""
    for _ in range(depth):
        new = VAR_RE.sub(lambda m: values.get(m.group(1), m.group(0)), text)
        if new == text:
            break
        text = new
    return text


def _example(value):
    """Valor de ejemplo, salvo si tiene plantillas de Yaak (podrían ser valores internos)."""
    value = "" if value is None else str(value)
    return None if (not value or TEMPLATE_RE.search(value)) else value


def _param(name, where, value, required=False):
    p = {"name": name, "in": where, "schema": {"type": "string"}}
    if required:
        p["required"] = True
    ex = _example(value)
    if ex is not None:
        p["example"] = ex
    return p


def _json_example(text):
    try:
        return json.loads(text)
    except (ValueError, TypeError):
        pass
    # Plantillas sin comillas (p. ej. "id": ${[ id ]}): se sustituyen por un texto para que sea JSON
    try:
        return json.loads(TEMPLATE_RE.sub('"…"', text))
    except (ValueError, TypeError):
        return None


def _strip_templates(value):
    """Ejemplo JSON sin valores con plantillas (se cambian por "…")."""
    if isinstance(value, dict):
        return {k: _strip_templates(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_strip_templates(v) for v in value]
    if isinstance(value, str) and TEMPLATE_RE.search(value):
        return "…"
    return value


def _request_body(r):
    body, kind = r.get("body") or {}, r.get("bodyType") or ""
    if body.get("text"):
        if "json" in kind:
            ex = _json_example(body["text"])
            media = {"schema": {"type": "object"}}
            if ex is not None:
                media["example"] = _strip_templates(ex)
            return {"content": {kind: media}}
        return {"content": {kind or "text/plain": {"schema": {"type": "string"}}}}
    if body.get("form"):
        props = {}
        for p in body["form"]:
            if p.get("enabled", True) and p.get("name"):
                props[p["name"]] = {"type": "string"}
                ex = _example(p.get("value"))
                if ex is not None:
                    props[p["name"]]["example"] = ex
        return {"content": {kind or "application/x-www-form-urlencoded":
                            {"schema": {"type": "object", "properties": props}}}}
    return None


def build(workspace, folders, requests, environments, cfg, *, title, description, doc_url, ancestors,
          root_folder, strip_link, summarize, order):
    """Devuelve (especificación, avisos, resumen).

    cfg: la clave "openapi" de la sección de tipo yaak (environment, title, version). doc_url(id) da la dirección de la página de un
    recurso; ancestors(m) sus carpetas, de la raíz hacia dentro; order es la lista de peticiones en el orden
    de la barra lateral de Yaak. summarize(texto) da la primera frase de una Info (para las etiquetas).
    """
    avisos = []
    base = next((e for e in environments if e.get("parentModel") == "workspace"), None)
    named = [e for e in environments if e.get("parentModel") == "environment"]
    env = None
    if cfg.get("environment"):
        env = next((e for e in named if cfg["environment"] in (e.get("id"), e.get("name"))), None)
        if not env:
            avisos.append(f"openapi: no existe el entorno '{cfg['environment']}' "
                          f"(hay: {', '.join(e.get('name', e['id']) for e in named) or 'ninguno'})")
    elif named:
        env = sorted(named, key=lambda e: (e.get("sortPriority", 0), e.get("name", "")))[0]
    folder_env = {e.get("parentId"): e for e in environments if e.get("parentModel") == "folder"}

    def values_for(r):
        values = {**_vars(base), **_vars(env)}
        for f in ancestors(r):                                    # de la carpeta raíz hacia dentro
            values.update(_vars(folder_env.get(f["id"])))
        return values

    def auth_of(m):
        for x in [m] + list(reversed(ancestors(m))):             # la petición y sus carpetas, de dentro afuera
            at = x.get("authenticationType")
            if at:                                                  # None = heredar
                return at
        return None

    paths, server_count, op_servers, used_ids, tags = {}, {}, {}, set(), []
    schemes = {}
    merged = 0
    for r in order:
        method = (r.get("method") or "GET").lower()
        url = _resolve(r.get("url", ""), values_for(r))
        m = URL_RE.match(url)
        server, path = (m.group(1), m.group(2)) if m else ("", url)
        if not server and path.startswith("${["):                  # variable sin resolver al principio
            v = VAR_RE.match(path)
            server, path = (f"{{{v.group(1)}}}", path[v.end():]) if v else ("", path)
        path, _, inline_query = path.partition("?")
        path = path or "/"
        params = []
        # Parámetros de ruta: ":id" de Yaak y variables que hayan quedado sin resolver
        url_params = {p["name"]: p for p in r.get("urlParameters") or [] if p.get("name")}
        for seg in re.findall(r":([A-Za-z_]\w*)", path):
            params.append(_param(seg, "path", url_params.get(":" + seg, {}).get("value"), required=True))
        path = re.sub(r":([A-Za-z_]\w*)", r"{\1}", path)
        for v in VAR_RE.findall(path):
            params.append(_param(v, "path", None, required=True))
        path = VAR_RE.sub(lambda x: "{" + x.group(1) + "}", path)
        for q in filter(None, inline_query.split("&")):
            name, _, value = q.partition("=")
            params.append(_param(name, "query", value))
        for p in url_params.values():
            if not p["name"].startswith(":") and p.get("enabled", True):
                params.append(_param(p["name"], "query", p.get("value")))
        for h in r.get("headers") or []:
            if h.get("enabled", True) and h.get("name") and h["name"].lower() not in SKIP_HEADERS:
                params.append(_param(h["name"], "header", h.get("value")))

        link = f"[{r['name']}]({doc_url(r['id'])})"
        if method in paths.get(path, {}):
            op = paths[path][method]
            op.setdefault("x-tambien", []).append(link)
            merged += 1
            continue

        root = root_folder(r)
        tag = root["name"] if root else None
        if tag and tag not in [t["name"] for t in tags]:
            tag_desc = summarize(root.get("description"))
            tags.append({"name": tag, "description": tag_desc} if tag_desc else {"name": tag})
        op_id = re.sub(r"[^A-Za-z0-9]+", "_", r["name"]).strip("_").lower() or r["id"]
        while op_id in used_ids:
            op_id += "_"
        used_ids.add(op_id)
        desc = strip_link(r.get("description")).strip()
        op = {"operationId": op_id, "summary": r["name"]}
        if tag:
            op["tags"] = [tag]
        op["description"] = (desc + "\n\n" if desc else "") + f"Documentación: {link}"
        unique = {}
        for p in params:                                            # OpenAPI: nombre + ubicación únicos
            unique.setdefault((p["name"].lower() if p["in"] == "header" else p["name"], p["in"]), p)
        if unique:
            op["parameters"] = list(unique.values())
        body = _request_body(r)
        if body:
            op["requestBody"] = body
        at = auth_of(r)
        if at == "basic":
            schemes["basicAuth"] = {"type": "http", "scheme": "basic"}
            op["security"] = [{"basicAuth": []}]
        elif at == "bearer":
            schemes["bearerAuth"] = {"type": "http", "scheme": "bearer"}
            op["security"] = [{"bearerAuth": []}]
        elif at == "none":
            op["security"] = []
        elif at:
            avisos.append(f"openapi: '{r['name']}': autenticación '{at}' no se traduce a OpenAPI")
        op["responses"] = {"default": {"description": "Respuesta (la colección de Yaak no guarda su formato)"}}
        paths.setdefault(path, {})[method] = op
        server_count[server] = server_count.get(server, 0) + 1
        op_servers[(path, method)] = server

    # "x-tambien" (peticiones agrupadas) pasa a la descripción
    for item in paths.values():
        for op in item.values():
            also = op.pop("x-tambien", None)
            if also:
                op["description"] += "\n\nTambién la usan en la colección: " + ", ".join(also) + "."

    # Servidor más usado, general; el resto, en cada operación
    main = max(server_count, key=server_count.get) if server_count else ""
    for (path, method), server in op_servers.items():
        if server != main:
            paths[path][method]["servers"] = [_server(server)]

    spec = {"openapi": "3.0.3",
            "info": {"title": cfg.get("title") or title, "version": str(cfg.get("version") or "1.0.0"),
                     "description": description}}
    if main:
        spec["servers"] = [_server(main)]
    if tags:
        spec["tags"] = tags
    spec["paths"] = paths
    if schemes:
        spec["components"] = {"securitySchemes": schemes}
    resumen = {"operaciones": sum(len(v) for v in paths.values()), "agrupadas": merged,
               "environment": (env or {}).get("name")}
    return spec, avisos, resumen


def _server(url):
    s = {"url": url or "/"}
    names = re.findall(r"\{(\w[\w.-]*)\}", url)
    if names:
        s["variables"] = {n: {"default": ""} for n in names}
    return s
