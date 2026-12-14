#!/usr/bin/env bash
# Punto de entrada de la documentación de este proyecto: ejecuta la herramienta (docs-site/herramienta/).
# Opciones: docs-site/update-docs.sh --help
exec "$(dirname "${BASH_SOURCE[0]}")/herramienta/update-docs.sh" "$@"
