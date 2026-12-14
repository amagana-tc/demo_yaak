---
tags:
- 1. CRUD básico
---

# :material-database-edit: 1. CRUD básico

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Primer contacto con Yaak: las cinco operaciones básicas de una API REST (listar, consultar, crear, actualizar y borrar) contra JSONPlaceholder, una API pública de pruebas.

## Peticiones
1. **Listar posts**: GET con variables de entorno y query params.
2. **Obtener un post**: path params (`:id`).
3. **Crear post**: POST con body JSON y una función de plantilla.
4. **Actualizar post**: PUT y la información de la respuesta (estado, tiempo, tamaño, timeline).
5. **Borrar post**: DELETE y el historial de respuestas.

## Qué enseñar
- La interfaz: barra lateral, URL, pestañas de la petición y panel de respuesta.
- El selector de entornos: `${[ base_url ]}` cambia de valor sin tocar las peticiones.
- El historial: cada envío queda guardado y se puede consultar después.

!!! tip "Por qué está en la demo"

    Es la base del resto de bloques: todo lo que viene después se apoya en estas cinco peticiones.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Listar posts (con query params)](listar-posts-con-query-params.md)**

    ---

    Mostrar la petición más básica: un GET que usa variables de entorno y query params.

-   <span class="http-method http-get">GET</span> **[Obtener un post (path param)](obtener-un-post-path-param.md)**

    ---

    Mostrar los path params.

-   <span class="http-method http-post">POST</span> **[Crear post (JSON)](crear-post-json.md)**

    ---

    Mostrar un POST con body JSON y funciones de plantilla dentro del body.

-   <span class="http-method http-put">PUT</span> **[Actualizar post (PUT)](actualizar-post-put.md)**

    ---

    Completar el CRUD con un PUT y repasar la información de la respuesta.

-   <span class="http-method http-delete">DELETE</span> **[Borrar post](borrar-post.md)**

    ---

    Cerrar el CRUD con un DELETE y mostrar el historial de respuestas.

</div>

## Documentación relacionada

<div class="grid cards" markdown>

-   :material-file-document:{ .lg .middle } **[Primeros pasos con las colecciones](../documentacion/01-guias/primeros-pasos.md)**

    ---

    Lo mínimo para empezar a trabajar con las colecciones del equipo en tu equipo.

</div>
