#!/usr/bin/env bash
# -----------------------------------------------------------------------------
# Actualiza la documentación MkDocs a partir de la Info de Yaak y de documentacion/.
#
# Pasos: (opcional) git pull -> generate.py -> compilación estricta -> resumen
#        -> (opcional) servidor local / commit / sitio estático para publicar.
#
# Uso habitual, desde cualquier carpeta del repositorio:
#   docs-site/update-docs.sh                 # regenerar y comprobar
#   docs-site/update-docs.sh --pull --serve  # traer cambios, regenerar y abrir la vista previa
#   docs-site/update-docs.sh --commit "docs: actualizar la Info de Login"
#   docs-site/update-docs.sh --publish https://docs.ejemplo.com/demo-yaak
#   docs-site/update-docs.sh --check         # para CI: falla si la documentación no está al día
#
# Requisitos: git y Docker. Python 3 con PyYAML es opcional (si no está, se usa Docker).
# -----------------------------------------------------------------------------
set -euo pipefail

IMAGE="squidfunk/mkdocs-material:9.8.2"
DEFAULT_URL="http://localhost:8086"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

PULL=0; SERVE=0; CHECK=0; BUILD=1; COMMIT_MSG=""; PUBLISH_URL=""
BASE_URL="${DOCS_BASE_URL:-$DEFAULT_URL}"

usage() {
  cat <<EOF
Uso: $(basename "$0") [opciones]

  --pull              Ejecuta 'git pull' antes de generar
  -u, --url URL       URL base de los enlaces de Yaak (por defecto: $BASE_URL)
  --serve             Arranca (o reinicia) el servidor local en $DEFAULT_URL
  --commit "MENSAJE"  Hace commit de los YAML de Yaak y de docs-site/ con ese mensaje
  --publish URL       Genera los enlaces con URL y compila el sitio estático en docs-site/site/
  --no-build          No hace la compilación estricta de comprobación
  --check             Modo CI: genera y falla si cambia algún archivo (no modifica git)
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

# Ejecuta mkdocs dentro de Docker con el repositorio montado (el plugin de fechas necesita git)
mkdocs_docker() {
  docker run --rm --user "$(id -u):$(id -g)" -v "$REPO_DIR:/repo" -w /repo/docs-site \
    -e HOME=/tmp -e NO_MKDOCS_2_WARNING=1 \
    -e GIT_CONFIG_COUNT=1 -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0='*' \
    "$IMAGE" "$@"
}

# Ejecuta generate.py con Python local si tiene PyYAML; si no, dentro de la imagen de MkDocs
run_generator() {
  if [[ "${FORCE_DOCKER:-0}" != 1 ]] && command -v python3 >/dev/null 2>&1 \
     && python3 -c "import yaml" >/dev/null 2>&1; then
    DOCS_BASE_URL="$BASE_URL" python3 "$SCRIPT_DIR/generate.py"
  else
    need docker "Instala Python 3 con PyYAML (pip install pyyaml) o Docker."
    docker run --rm --user "$(id -u):$(id -g)" -v "$REPO_DIR:/repo" -w /repo \
      -e DOCS_BASE_URL="$BASE_URL" --entrypoint python "$IMAGE" docs-site/generate.py
  fi
}

cd "$REPO_DIR"
need git "Instala git."
# Exportación JSON de Yaak que mantiene generate.py (opcional, clave sitio.exportacion_json de config.yml)
EXPORT_JSON="$(sed -nE 's/^[[:space:]]*exportacion_json:[[:space:]]*([^[:space:]#]+).*/\1/p' "$SCRIPT_DIR/config.yml" 2>/dev/null | head -1)"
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
  # Partimos de un árbol limpio para que solo cuente lo que cambie el generador
  [[ -z "$(git status --porcelain -- docs-site documentacion yaak.*.yaml ${EXPORT_JSON})" ]] \
    || fail "Hay cambios sin commit en la documentación o en los YAML: el modo --check necesita un árbol limpio."
fi
output="$(run_generator)"
echo "$output"
updated="$(sed -nE 's/.*descripciones actualizadas: ([0-9]+).*/\1/p' <<< "$output")"

if (( CHECK )); then
  if git diff --quiet -- docs-site documentacion yaak.*.yaml ${EXPORT_JSON} \
     && [[ -z "$(git ls-files --others --exclude-standard -- docs-site)" ]]; then
    ok "La documentación está al día."
    exit 0
  fi
  git status --short -- docs-site documentacion yaak.*.yaml ${EXPORT_JSON} >&2
  fail "La documentación no está al día: ejecuta docs-site/update-docs.sh y haz commit."
fi

# ---------------------------------------------------------------- 3. comprobar
if (( BUILD )) && [[ -z "$PUBLISH_URL" ]]; then
  bold "3. Comprobando (compilación estricta)"
  need docker "La comprobación usa Docker; sáltala con --no-build."
  if log="$(mkdocs_docker build --strict --site-dir /tmp/site 2>&1)"; then
    ok "El sitio compila sin errores ni enlaces rotos."
  else
    echo "$log" | grep -E "WARNING|ERROR|Aborted" >&2 || echo "$log" >&2
    fail "La compilación estricta ha fallado (detalle arriba)."
  fi
fi

# ---------------------------------------------------------------- 4. resumen
bold "4. Resumen"
changes="$(git status --porcelain -- docs-site documentacion yaak.*.yaml ${EXPORT_JSON})"
if [[ -z "$changes" ]]; then
  ok "Nada que confirmar: la documentación ya estaba al día."
else
  n_yaak="$(grep -cE ' yaak\.[^ ]+\.yaml$' <<< "$changes" || true)"
  n_docs="$(grep -c ' docs-site/' <<< "$changes" || true)"
  n_own="$(grep -c ' documentacion/' <<< "$changes" || true)"
  echo "  Archivos de Yaak con cambios: $n_yaak"
  echo "  Archivos de documentacion/ con cambios: $n_own"
  echo "  Archivos de docs-site/ con cambios: $n_docs"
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
  ok "Sitio en docs-site/site/: cópialo al servidor web."
  warn "Los enlaces de Yaak apuntan ahora a $PUBLISH_URL. Si vas a seguir con el servidor local,"
  warn "vuelve a ejecutar sin --publish para restaurarlos."
fi

# ---------------------------------------------------------------- 6. servidor local
if (( SERVE )); then
  bold "6. Servidor local"
  need docker "El servidor usa Docker."
  (cd "$SCRIPT_DIR" && docker compose up -d --force-recreate >/dev/null 2>&1)
  ok "Documentación en $DEFAULT_URL"
fi

# ---------------------------------------------------------------- 7. commit
if [[ -n "$COMMIT_MSG" ]]; then
  bold "7. Commit"
  if [[ -z "$changes" ]]; then
    ok "No hay cambios que confirmar."
  else
    git add -- yaak.*.yaml docs-site
    [[ -d documentacion ]] && git add -- documentacion
    [[ -n "$EXPORT_JSON" && -f "$EXPORT_JSON" ]] && git add -- "$EXPORT_JSON"
    git commit -m "$COMMIT_MSG"
    ok "Commit creado. Súbelo con: git push"
  fi
fi
