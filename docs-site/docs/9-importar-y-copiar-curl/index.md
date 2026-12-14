---
tags:
- 9. Importar y copiar cURL
---

# :material-console: 9. Importar y copiar cURL

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Mostrar la integración con cURL, el formato habitual para compartir peticiones (documentación de APIs, DevTools del navegador, compañeros).

## Funcionalidades
- **Pegar en la barra de URL:** un comando cURL pegado en la URL se convierte en la petición (método, cabeceras, body).
- **Detección en el portapapeles:** si copias un cURL, Yaak muestra un botón en la cabecera para importarlo como petición nueva.
- **Importar fichero:** un fichero con varios comandos cURL crea una petición por comando.
- **Copiar como cURL:** clic derecho en cualquier petición > Copy as Curl.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Importar desde cURL (pega aquí)](importar-desde-curl-pega-aqui.md)**

    ---

    Convertir un comando cURL en una petición de Yaak pegándolo en la barra de URL.

-   <span class="http-method http-post">POST</span> **[Copiar como cURL](copiar-como-curl.md)**

    ---

    Hacer el camino inverso: exportar una petición de Yaak como comando cURL.

</div>
