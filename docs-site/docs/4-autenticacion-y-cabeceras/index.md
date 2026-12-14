---
tags:
- 4. Autenticación y cabeceras
---

# :material-shield-key: 4. Autenticación y cabeceras

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Enviar cabeceras propias y autenticarse sin construir las cabeceras a mano.

## Peticiones
1. **Cabeceras personalizadas**: una fija y otra dinámica con `uuid.v4()`.
2. **Basic auth**: usuario y contraseña; Yaak genera la cabecera `Authorization`.
3. **Bearer token**: token tomado de la variable global `token`.

## Qué enseñar
- La pestaña **Auth** y sus tipos (Basic, Bearer, API Key, JWT, OAuth 2.0...).
- Que el token vive en una variable: se cambia en un solo sitio para todas las peticiones.
- Desactivar una cabecera con su casilla sin borrarla.

!!! warning "A tener en cuenta"

    La autenticación también se puede definir en la carpeta o el workspace y heredarse (bloque 3 y bloque 7).

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Cabeceras personalizadas](cabeceras-personalizadas.md)**

    ---

    Mostrar cabeceras personalizadas, estáticas y dinámicas.

-   <span class="http-method http-get">GET</span> **[Basic auth](basic-auth.md)**

    ---

    Mostrar la autenticación Basic.

-   <span class="http-method http-get">GET</span> **[Bearer token](bearer-token.md)**

    ---

    Mostrar la autenticación Bearer con un token guardado en una variable.

</div>

## Documentación relacionada

<div class="grid cards" markdown>

-   :material-file-document:{ .lg .middle } **[Gestión de secretos](../documentacion/02-seguridad/gestion-de-secretos.md)**

    ---

    Cómo manejar contraseñas, tokens y claves en las colecciones sin exponerlos en el repositorio.

</div>
