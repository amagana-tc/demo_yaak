---
tags:
  - MkDocs
---

# :material-cog-outline: Sobre este sitio

Páginas sobre **la documentación de este proyecto**: de dónde sale cada parte y qué queda pendiente
de decidir (despliegue, generación desde Spring Boot). Cómo funciona la herramienta en general está
en la pestaña [Manual](../manual/index.md).

## Las fuentes de este sitio

El sitio tiene **la API** y una **sección por cada carpeta de `docs-site/content/`**: pueden ser
tantas como se quiera. Además, la herramienta aporta su propio **manual**. Cada página lleva, bajo
el título, una cabecera de color que indica de dónde sale:

<div class="grid" markdown>

!!! origen-api ":material-api: Documentación de la API"

    **Fuente:** la Info de las carpetas y peticiones de **Yaak** (`yaak.*.yaml`).

    **Se edita en:** Yaak. El generador la convierte. **Configuración:** `config/sections/api.yml` (tipo `yaak`).

!!! origen-s-documentacion ":material-bookshelf: Documentación del equipo"

    **Fuente:** `docs-site/content/documentacion/` (`.md` y `.pdf`), de tipo **`auto`**.

    **Se edita en:** esos archivos: se descubren solos. **Configuración:** `config/sections/documentacion.yml`.

!!! origen-s-extra ":material-cog-outline: Sobre este sitio"

    **Fuente:** `docs-site/content/extra/`, de tipo **`list`**.

    **Se edita en:** esos archivos; el menú, en `config/sections/extra.yml`.

!!! origen-s-manual ":material-book-cog-outline: Manual"

    **Fuente:** `docs-site/tool/manual/`: es parte de la **herramienta**, igual en todos los proyectos.

    **Se edita en:** la herramienta. **Configuración:** `tool/sections/manual.yml`; el proyecto
    puede cambiarla (u ocultarla con `publish: false`) en `config/sections/manual.yml`.

</div>

Una carpeta nueva en `docs-site/content/` aparece sola como sección, de tipo `auto` y con su
nombre como pestaña. Todas se configuran igual, cada una con su archivo en `config/sections/`
(opcional): ver [Cómo funciona → Puntos de extensión](../manual/arquitectura.md#puntos-de-extension).

## ¿Qué diferencia `extra/`, `documentacion/` y el manual?

Las tres son secciones del mismo tipo; la diferencia está en su **propósito** y en **de quién son**:

| | `documentacion/` | `extra/` | Manual |
|---|---|---|---|
| **Es** | Contenido **para quien usa la API**: guías, normativa, manuales, PDF | Lo propio de **la documentación de este proyecto** (estas páginas) | El manual de la **herramienta** |
| **Está en** | `docs-site/content/` | `docs-site/content/` | `docs-site/tool/` |
| **Lo escribe** | Cualquiera del equipo, sin saber nada de MkDocs | Quien mantiene la documentación del proyecto | Quien mantiene la herramienta |
| **Tipo** | `auto`: todo lo que hay en la carpeta se publica | `list`: solo las páginas que enumera su configuración | `list` |
| **Al actualizar la herramienta** | No cambia | No cambia | Se sustituye con ella |

## Pendiente de decidir en este proyecto

- [ ] Cómo se despliega en producción: ver [Despliegue en producción](despliegue.md).
- [ ] Si se automatiza la generación para APIs Spring Boot: ver [Generación desde Spring Boot](spring-boot.md).

## Páginas de esta sección

<!-- paginas-de-la-seccion -->
