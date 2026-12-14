#!/usr/bin/env bash
# -----------------------------------------------------------------------------
# Actualiza la documentación MkDocs a partir de la Info de Yaak y del contenido de docs-site/estatico/.
# Es parte de la herramienta (docs-site/herramienta/); se ejecuta a través de docs-site/update-docs.sh.
#
# Pasos: (opcional) git pull -> generate.py -> compilación estricta -> resumen
#        -> (opcional) servidor local / commit / sitio estático para publicar.
#
# Uso habitual, desde cualquier carpeta del repositorio:
#   docs-site/update-docs.sh                 # regenerar y comprobar
#   docs-site/update-docs.sh --pull --serve  # traer cambios, regenerar y abrir la vista previa
#   docs-site/update-docs.sh --commit "docs: actualizar la Info de Login"
#   docs-site/update-docs.sh --publish https://docs.ejemplo.com/mi-api   # -> docs-site/generado/site/
#   docs-site/update-docs.sh --check         # para CI: falla si la documentación no está al día
#
# Valores del proyecto (un solo sitio cada uno):
#   URL de los enlaces    url_base de docs-site/config/sitio.yml (o DOCS_BASE_URL, -u, --publish)
#   puerto local          el de url_base si es local (http://localhost:PUERTO); si no, DOCS_PORT o 8086
#   contenedor            DOCS_CONTAINER o "<carpeta del repositorio>-docs"
# Versión de MkDocs: la imagen de herramienta/docker-compose.yml (este script la lee de ahí).
#
# Requisitos: git y Docker. Python 3 con PyYAML es opcional (si no está, se usa Docker).
# -----------------------------------------------------------------------------
set -euo pipefail

TOOL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"     # docs-site/herramienta/
SITE_DIR="$(cd "$TOOL_DIR/.." && pwd)"                        # docs-site/
REPO_DIR="$(cd "$SITE_DIR/.." && pwd)"                        # raíz del repositorio
SITE_REL="$(basename "$SITE_DIR")"                            # "docs-site"
COMPOSE_FILE="$TOOL_DIR/docker-compose.yml"

# Lee una clave de primer nivel ("clave: valor") de archivos YAML sencillos
# (los archivos que no existan se ignoran: toda la configuración del proyecto es opcional)
yaml_key() {
  local f files=()
  for f in "${@:2}"; do [[ -f "$f" ]] && files+=("$f"); done
  (( ${#files[@]} )) || return 0
  sed -nE "s/^$1:[[:space:]]*\"?([^\"[:space:]#]+)\"?.*/\1/p" "${files[@]}" | head -1
}

IMAGE="$(sed -nE 's/^[[:space:]]*image:[[:space:]]*([^[:space:]#]+).*/\1/p' "$COMPOSE_FILE" | head -1)"
SITE_URL="$(yaml_key url_base "$SITE_DIR/config/sitio.yml")"
SITE_URL="${SITE_URL:-http://localhost:8086}"
if [[ "$SITE_URL" =~ ^https?://(localhost|127\.0\.0\.1):([0-9]+) ]]; then
  DOCS_PORT="${DOCS_PORT:-${BASH_REMATCH[2]}}"
fi
DOCS_PORT="${DOCS_PORT:-8086}"
LOCAL_URL="http://localhost:$DOCS_PORT"
DOCS_CONTAINER="${DOCS_CONTAINER:-$(basename "$REPO_DIR" | tr '[:upper:]' '[:lower:]' | tr -c 'a-z0-9_\n-' '-')-docs}"

PULL=0; SERVE=0; CHECK=0; BUILD=1; COMMIT_MSG=""; PUBLISH_URL=""
BASE_URL="${DOCS_BASE_URL:-$SITE_URL}"

usage() {
  cat <<EOF
Uso: $(basename "$0") [opciones]

  --pull              Ejecuta 'git pull' antes de generar
  -u, --url URL       URL base de los enlaces de Yaak (por defecto, url_base de config/sitio.yml: $BASE_URL)
  --serve             Arranca (o reinicia) el servidor local en $LOCAL_URL
  --commit "MENSAJE"  Hace commit de los YAML de Yaak y de $SITE_REL/ con ese mensaje
  --publish URL       Genera los enlaces con URL y compila el sitio estático en $SITE_REL/generado/site/
  --no-build          No hace la compilación estricta de comprobación
  --check             Modo CI: falla si la Info de Yaak no tiene sus enlaces al día o si el sitio no compila
  -h, --help          Muestra esta ayuda
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --pull)     PULL=1; shift ;;
    -u|--url)   BASE_URL="$2"; shift 2 ;;
    --serve)    SERVE=1; shift ;;
    --commit)   COMMIT_MSG="$2"; shift 2 ;;
    --publish)  PUBLISH_URL="$2"; BASE_URL="$2"; shift 2 ;;
    --no-build) BUILD=0; shift ;;
    --check)    CHECK=1; shift ;;
    -h|--help)  usage; exit 0 ;;
    *) echo "Opción desconocida: $1" >&2; usage >&2; exit 2 ;;
  esac
done

# ---------------------------------------------------------------- utilidades
bold() { printf '\033[1m%s\033[0m\n' "$*"; }
ok()   { printf '\033[32m✔\033[0m %s\n' "$*"; }
warn() { printf '\033[33m!\033[0m %s\n' "$*"; }
fail() { printf '\033[31m✘\033[0m %s\n' "$*" >&2; exit 1; }

need() { command -v "$1" >/dev/null 2>&1 || fail "Falta '$1'. $2"; }

# Ejecuta mkdocs dentro de Docker, en docs-site/generado/ (donde están mkdocs.yml y docs/)
mkdocs_docker() {
  docker run --rm --user "$(id -u):$(id -g)" -v "$SITE_DIR:/site" -w /site/generado \
    -e HOME=/tmp -e NO_MKDOCS_2_WARNING=1 "$IMAGE" "$@"
}

# Ejecuta generate.py con Python local si tiene PyYAML; si no, dentro de la imagen de MkDocs
run_generator() {
  if [[ "${FORCE_DOCKER:-0}" != 1 ]] && command -v python3 >/dev/null 2>&1 \
     && python3 -c "import yaml" >/dev/null 2>&1; then
    DOCS_BASE_URL="$BASE_URL" python3 "$TOOL_DIR/generate.py"
  else
    need docker "Instala Python 3 con PyYAML (pip install pyyaml) o Docker."
    # El generador lee la fecha de cada página de git: permitir que git lea el repositorio montado
    docker run --rm --user "$(id -u):$(id -g)" -v "$REPO_DIR:/repo" -w /repo -e HOME=/tmp \
      -e GIT_CONFIG_COUNT=1 -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0='*' \
      -e DOCS_BASE_URL="$BASE_URL" --entrypoint python "$IMAGE" "$SITE_REL/herramienta/generate.py"
  fi
}

cd "$REPO_DIR"
need git "Instala git."
[[ -n "$IMAGE" ]] || fail "No se encuentra la imagen de MkDocs en $COMPOSE_FILE."
# Exportación JSON de Yaak que mantiene generate.py (opcional, clave exportacion_json de la sección
# de tipo yaak, en config/secciones/*.yml)
EXPORT_JSON="$(yaml_key exportacion_json "$SITE_DIR"/config/secciones/*.y*ml)"
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || fail "$REPO_DIR no es un repositorio git."

# ---------------------------------------------------------------- 1. git pull
if (( PULL )); then
  bold "1. Trayendo cambios (git pull)"
  before="$(git rev-parse HEAD)"
  git pull --ff-only
  if [[ "$(git rev-parse HEAD)" != "$before" ]]; then
    warn "Han llegado cambios: vuelve a abrir el workspace en Yaak para que los cargue."
  fi
fi

# ---------------------------------------------------------------- 2. generar
bold "2. Generando la documentación (enlaces a $BASE_URL)"
if (( CHECK )); then
  # Partimos de un árbol limpio para que solo cuente lo que cambie el generador. generado/ no se
  # versiona: lo que se comprueba es que la Info de Yaak (y la exportación JSON) tenga sus enlaces.
  [[ -z "$(git status --porcelain -- "$SITE_REL" yaak.*.yaml ${EXPORT_JSON})" ]] \
    || fail "Hay cambios sin commit en la documentación o en los YAML: el modo --check necesita un árbol limpio."
fi
output="$(run_generator)"
echo "$output"
updated="$(sed -nE 's/.*descripciones actualizadas: ([0-9]+).*/\1/p' <<< "$output")"

if (( CHECK )); then
  if git diff --quiet -- "$SITE_REL" yaak.*.yaml ${EXPORT_JSON} \
     && [[ -z "$(git ls-files --others --exclude-standard -- "$SITE_REL")" ]]; then
    ok "La Info de Yaak tiene sus enlaces al día."
  else
    git status --short -- "$SITE_REL" yaak.*.yaml ${EXPORT_JSON} >&2
    fail "La documentación no está al día: ejecuta $SITE_REL/update-docs.sh y haz commit."
  fi
fi

# ---------------------------------------------------------------- 3. comprobar
# (con --publish no hace falta: la compilación del paso 5 ya es estricta)
if (( BUILD )) && [[ -z "$PUBLISH_URL" ]]; then
  bold "3. Comprobando (compilación estricta)"
  need docker "La comprobación usa Docker; sáltala con --no-build."
  if log="$(mkdocs_docker build --strict --site-dir /tmp/site 2>&1)"; then
    ok "El sitio compila sin errores ni enlaces rotos."
  else
    # Salida completa en un archivo (en generado/, que no se versiona) para poder revisarla
    printf '%s\n' "$log" > "$SITE_DIR/generado/ultima-compilacion.log"
    echo "$log" | grep -E "WARNING|ERROR|Aborted" >&2 || echo "$log" | tail -30 >&2
    fail "La compilación estricta ha fallado (detalle arriba y en $SITE_REL/generado/ultima-compilacion.log)."
  fi
fi
(( CHECK )) && exit 0      # modo CI: comprobado que la Info está al día y que el sitio compila

# ---------------------------------------------------------------- 4. resumen
bold "4. Resumen"
changes="$(git status --porcelain -- "$SITE_REL" yaak.*.yaml ${EXPORT_JSON})"
if [[ -z "$changes" ]]; then
  ok "Nada que confirmar: la documentación ya estaba al día."
else
  count() { grep -c " $SITE_REL/$1" <<< "$changes" || true; }
  n_yaak="$(grep -cE ' yaak\.[^ ]+\.yaml$' <<< "$changes" || true)"
  printf '  %-38s %s\n' "Archivos de Yaak con cambios:" "$n_yaak" \
    "$SITE_REL/config/      (configuración):" "$(count config/)" \
    "$SITE_REL/estatico/    (contenido):" "$(count estatico/)" \
    "$SITE_REL/herramienta/ (herramienta):" "$(count herramienta/)"
fi
if [[ "${updated:-0}" -gt 0 ]]; then
  warn "El generador ha añadido o corregido el enlace en $updated descripción(es):"
  warn "vuelve a abrir el workspace en Yaak para que las cargue."
fi

# ---------------------------------------------------------------- 5. publicar
if [[ -n "$PUBLISH_URL" ]]; then
  bold "5. Compilando el sitio estático para $PUBLISH_URL"
  need docker "La compilación usa Docker."
  if ! log="$(mkdocs_docker build --strict --clean --site-dir site 2>&1)"; then
    echo "$log" | grep -E "WARNING|ERROR|Aborted" >&2 || echo "$log" >&2
    fail "La compilación del sitio ha fallado (detalle arriba)."
  fi
  ok "Sitio en $SITE_REL/generado/site/: cópialo al servidor web."
  warn "Los enlaces de Yaak apuntan ahora a $PUBLISH_URL. Si vas a seguir con el servidor local,"
  warn "vuelve a ejecutar sin --publish para restaurarlos."
fi

# ---------------------------------------------------------------- 6. servidor local
if (( SERVE )); then
  bold "6. Servidor local"
  need docker "El servidor usa Docker."
  (cd "$TOOL_DIR" && DOCS_PORT="$DOCS_PORT" DOCS_CONTAINER="$DOCS_CONTAINER" \
     docker compose -p "$DOCS_CONTAINER" up -d --force-recreate >/dev/null 2>&1) \
    || fail "No se ha podido arrancar el servidor (¿puerto $DOCS_PORT ocupado?): prueba con DOCS_PORT=otro."
  ok "Documentación en $LOCAL_URL (contenedor $DOCS_CONTAINER)"
fi

# ---------------------------------------------------------------- 7. commit
if [[ -n "$COMMIT_MSG" ]]; then
  bold "7. Commit"
  if [[ -z "$changes" ]]; then
    ok "No hay cambios que confirmar."
  else
    git add -- yaak.*.yaml "$SITE_REL"
    [[ -n "$EXPORT_JSON" && -f "$EXPORT_JSON" ]] && git add -- "$EXPORT_JSON"
    git commit -m "$COMMIT_MSG"
    ok "Commit creado. Súbelo con: git push"
  fi
fi
