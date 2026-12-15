#!/usr/bin/env bash
# Punto de entrada de la documentación de este proyecto: ejecuta la herramienta (docs-site/tool/).
# Opciones: docs-site/update-docs.sh --help
exec "$(dirname "${BASH_SOURCE[0]}")/tool/update-docs.sh" "$@"
