---
title: Primeros pasos con las colecciones
bloques:
- 1
- 11
- 14
tags:
- Guía
- Documentación
---

# Primeros pasos con las colecciones

!!! origen-equipo "Documentación del equipo"

    Documento del equipo, fuera de Yaak. Fuente: `documentacion/01-guias/primeros-pasos.md`.


Lo mínimo para empezar a trabajar con las colecciones del equipo en tu equipo.

!!! tip "Documento de ejemplo"

    Este archivo vive en `documentacion/01-guias/primeros-pasos.md`, **fuera de Yaak**. Como declara
    `bloques: [1, 11, 14]` en su cabecera (el número del nombre de la carpeta), aparece también en
    las páginas de esos bloques, en la sección "Documentación relacionada". La otra forma, que no
    depende de la numeración, es `carpetas: [...]` con el ID o el nombre de la carpeta.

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
