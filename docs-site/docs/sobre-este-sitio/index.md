---
tags:
  - MkDocs
---

# :material-cog-outline: Sobre este sitio

!!! origen-sitio "Sobre este sitio"

    Página de la herramienta de documentación. Fuente: `docs-site/extra/sobre-este-sitio/index.md`.


Páginas sobre **la propia documentación y su herramienta**: cómo está montada, cómo se actualiza,
cómo se desplegará y qué permite MkDocs. No documentan la API ni el trabajo del equipo.

## Las tres fuentes de este sitio

Cada página lleva, bajo el título, una cabecera de color que indica de dónde sale y dónde se edita:

<div class="grid" markdown>

!!! origen-api "Documentación de la API"

    **Fuente:** la Info de las carpetas y peticiones de **Yaak** (`yaak.*.yaml`).

    **Se edita en:** Yaak. El generador la convierte.

!!! origen-equipo "Documentación del equipo"

    **Fuente:** la carpeta **`documentacion/`** del repositorio (`.md` y `.pdf`).

    **Se edita en:** esos archivos. Se descubren solos.

!!! origen-sitio "Sobre este sitio"

    **Fuente:** la carpeta **`docs-site/extra/`**.

    **Se edita en:** esos archivos, y cada página se da de alta en el menú (`generate.py`).

</div>

## ¿Qué diferencia `extra/` de `documentacion/`?

Las dos contienen Markdown escrito a mano, pero tienen **propósitos distintos**:

| | `documentacion/` | `docs-site/extra/` |
|---|---|---|
| **Es** | Contenido **para quien usa la API**: guías, normativa, manuales, PDF | El **manual de la herramienta** de documentación (estas páginas) y sus estilos |
| **Lo escribe** | Cualquiera del equipo, sin saber nada de MkDocs | Quien mantiene el generador |
| **Cómo entra** | Se descubre sola: basta con dejar el archivo | Se copia, y cada página nueva se da de alta en el menú |
| **PDF** | Se enlazan | No se usan |
| **Relación con la API** | Un `.md` puede aparecer en los bloques que declare (`bloques: [...]`) | Ninguna |
| **Si se cambiara de herramienta** | Se queda: es contenido | Desaparece con la herramienta |

## Páginas de esta sección

<div class="grid cards" markdown>

-   :material-cog-transfer:{ .lg .middle } **[Cómo funciona](../arquitectura.md)**

    ---

    Piezas, qué decide el generador, puntos de extensión y limitaciones.

-   :material-file-document-edit:{ .lg .middle } **[Cómo actualizar](../mantenimiento.md)**

    ---

    Qué hacer cuando cambia una Info o se añade un documento.

-   :material-server-network:{ .lg .middle } **[Despliegue (pendiente)](../despliegue.md)**

    ---

    Opciones para publicar en otra máquina al hacer push.

-   :material-leaf:{ .lg .middle } **[Generación desde Spring Boot (pendiente)](../spring-boot.md)**

    ---

    Skill para que el asistente de IA documente APIs Spring Boot de forma automática.

-   :material-palette:{ .lg .middle } **[Posibilidades de MkDocs](../mkdocs/index.md)**

    ---

    Escaparate de lo que permite el tema Material.

-   :material-tag-multiple:{ .lg .middle } **[Etiquetas](../etiquetas.md)**

    ---

    Todas las páginas agrupadas por etiqueta.

</div>
