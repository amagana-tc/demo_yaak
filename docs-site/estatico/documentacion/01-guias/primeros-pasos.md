---
title: Primeros pasos con las colecciones
carpetas:
  - 1-crud-basico/index.md
  - 11-ejecutar-desde-el-cli/index.md
  - 14-compartir-con-git/index.md
tags:
  - Guía
---

# Primeros pasos con las colecciones

Lo mínimo para empezar a trabajar con las colecciones del equipo en tu equipo.

!!! tip "Documento de ejemplo"

    Este archivo vive en `docs-site/estatico/documentacion/01-guias/primeros-pasos.md`, **fuera de Yaak**.
    Como declara en su cabecera `carpetas:` con la ruta de la página de tres carpetas de la API
    (`1-crud-basico/index.md`...), aparece también en esas páginas, en la sección "Documentación
    relacionada".

## 1. Instalar las herramientas

| Herramienta | Para qué | Cómo |
|-------------|----------|------|
| Yaak | Trabajar con las colecciones | [yaak.app](https://yaak.app) |
| git | Compartir los cambios | `winget install Git.Git` |
| CLI de Yaak (opcional) | Lanzar colecciones desde la terminal | `npm install -g --allow-scripts=@yaakapp/cli @yaakapp/cli` |

## 2. Abrir el repositorio en Yaak

1. Clona el repositorio:
   ```bash
   git clone <url-del-repositorio> demo_yaak
   ```
2. En Yaak: **New Workspace** → **Open Folder** y elige la carpeta clonada.
3. Selecciona el entorno **Desarrollo** en la cabecera.

## 3. Primera petición

Abre **1. CRUD básico** → **Listar posts** y pulsa ++ctrl+enter++. La respuesta aparece a la
derecha y queda guardada en el historial.

## 4. Antes de subir cambios

- Lee las reglas en la [política de acceso a APIs](../02-seguridad/politica-de-acceso-a-apis.pdf)
  y la guía de [gestión de secretos](../02-seguridad/gestion-de-secretos.md).
- Sigue el [manual de estilo](manual-de-estilo-de-colecciones.pdf) para nombres y descripciones.
- Regenera la documentación con `docs-site/update-docs.sh` si has cambiado alguna Info.
