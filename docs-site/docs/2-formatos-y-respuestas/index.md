---
tags:
- 2. Formatos y respuestas
---

# :material-file-document-multiple: 2. Formatos y respuestas

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Ver que Yaak no se limita a JSON y cómo muestra las respuestas que no son un 200 inmediato.

## Peticiones
1. **Formulario urlencoded**: body `application/x-www-form-urlencoded` editado como tabla.
2. **Error 404**: cómo se resalta un código de error.
3. **Respuesta lenta (2 s)**: indicador de carga, cancelación y tiempo de respuesta.

## Qué enseñar
- El selector de tipo de body (JSON, formulario, multipart, binario, XML...).
- Los colores de los códigos de estado: cambia `/status/404` por `/status/500` o `/status/201`.
- Cancelar la petición lenta antes de que termine.

!!! tip "Por qué está en la demo"

    En el trabajo real hay errores, timeouts y formatos distintos: conviene ver que la herramienta los muestra con claridad.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-post">POST</span> **[Formulario urlencoded](formulario-urlencoded.md)**

    ---

    Mostrar otro tipo de body: formulario application/x-www-form-urlencoded.

-   <span class="http-method http-get">GET</span> **[Error 404](error-404.md)**

    ---

    Mostrar cómo se ve una respuesta de error.

-   <span class="http-method http-get">GET</span> **[Respuesta lenta (2s)](respuesta-lenta-2s.md)**

    ---

    Mostrar el comportamiento de Yaak ante una respuesta lenta.

</div>
