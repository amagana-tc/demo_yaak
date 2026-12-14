---
tags:
- 5. Funciones y prompt
---

# :material-function-variant: 5. Funciones y prompt

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Generar datos dinámicos y pedir datos al usuario en el momento de enviar, sin scripts.

## Peticiones
1. **Funciones de plantilla**: uuid, timestamp, random, hash y base64.
2. **Más funciones**: fechas relativas, HMAC, regex, cabeceras de otras respuestas y contexto; funciones anidadas.
3. **Prompt**: diálogo al enviar, con contraseña oculta.
4. **Reutilizar respuesta anterior**: puente al bloque 6.

## Qué enseñar
- El autocompletado: escribe `${[` o pulsa Ctrl+Espacio en cualquier campo.
- Clic en una etiqueta de función para editar sus argumentos con vista previa.
- Que cada envío genera valores nuevos.

!!! tip "Por qué está en la demo"

    Las funciones cubren lo que en otras herramientas se hace con scripts pre-request.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-post">POST</span> **[Funciones de plantilla (uuid, random, hash, base64...)](funciones-de-plantilla-uuid-random-hash-base64.md)**

    ---

    Mostrar el catálogo de funciones de plantilla.

-   <span class="http-method http-post">POST</span> **[Más funciones (fechas, HMAC, regex, contexto)](mas-funciones-fechas-hmac-regex-contexto.md)**

    ---

    Mostrar funciones de plantilla más avanzadas y que se pueden anidar (el resultado de una función como argumento de otra).

-   <span class="http-method http-post">POST</span> **[Prompt: pedir datos al enviar](prompt-pedir-datos-al-enviar.md)**

    ---

    Mostrar la función prompt.text: pedir datos al usuario en el momento de enviar.

-   <span class="http-method http-get">GET</span> **[Reutilizar respuesta anterior (prompt + uuid)](reutilizar-respuesta-anterior-prompt-uuid.md)**

    ---

    Combinar funciones de plantilla con encadenamiento de peticiones.

</div>
