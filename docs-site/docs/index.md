---
hide:
  - navigation
  - toc
---

# :material-api: Demo Yaak

Colección para demostrar las capacidades de Yaak. Las carpetas siguen el orden de la demo, de lo básico a lo avanzado; cada bloque se apoya en los anteriores.

[:material-rocket-launch: Empezar por el bloque 1](1-crud-basico/index.md){ .md-button .md-button--primary }
[:material-palette: Posibilidades de MkDocs](mkdocs/index.md){ .md-button }

```mermaid
flowchart LR
    F["Fundamentos<br/>bloques 1-5"] --> A["Avanzado<br/>bloques 6-10"] --> C["CLI y equipo<br/>bloques 11-15"]
    style F fill:#3949ab,color:#fff
    style A fill:#5c6bc0,color:#fff
    style C fill:#7986cb,color:#fff
```

## Fundamentos

<div class="grid cards" markdown>

-   :material-database-edit:{ .lg .middle } **[1. CRUD básico](1-crud-basico/index.md)**

    ---

    Primer contacto con Yaak: las cinco operaciones básicas de una API REST (listar, consultar, crear, actualizar y borrar) contra JSONPlaceholder, una…

-   :material-file-document-multiple:{ .lg .middle } **[2. Formatos y respuestas](2-formatos-y-respuestas/index.md)**

    ---

    Ver que Yaak no se limita a JSON y cómo muestra las respuestas que no son un 200 inmediato.

-   :material-family-tree:{ .lg .middle } **[3. Variables y herencia](3-variables-y-herencia/index.md)**

    ---

    Explicar cómo Yaak hereda variables, autenticación y cabeceras entre niveles.

-   :material-shield-key:{ .lg .middle } **[4. Autenticación y cabeceras](4-autenticacion-y-cabeceras/index.md)**

    ---

    Enviar cabeceras propias y autenticarse sin construir las cabeceras a mano.

-   :material-function-variant:{ .lg .middle } **[5. Funciones y prompt](5-funciones-y-prompt/index.md)**

    ---

    Generar datos dinámicos y pedir datos al usuario en el momento de enviar, sin scripts.

</div>
## Avanzado

<div class="grid cards" markdown>

-   :material-link-variant:{ .lg .middle } **[6. Encadenar peticiones](6-encadenar-peticiones/index.md)**

    ---

    Usar un dato de la respuesta de una petición en otra, sin copiar y pegar.

-   :material-login:{ .lg .middle } **[7. Login y token automático](7-login-y-token-automatico/index.md)**

    ---

    Mostrar cómo Yaak sustituye a los scripts pre/post request (que no tiene) para el caso más típico: hacer login, guardar el token y usarlo en el…

-   :material-lock:{ .lg .middle } **[8. Secretos cifrados](8-secretos-cifrados/index.md)**

    ---

    Mostrar cómo Yaak protege valores sensibles para poder compartir el workspace (por ejemplo en git) sin exponer secretos.

-   :material-console:{ .lg .middle } **[9. Importar y copiar cURL](9-importar-y-copiar-curl/index.md)**

    ---

    Mostrar la integración con cURL, el formato habitual para compartir peticiones (documentación de APIs, DevTools del navegador, compañeros).

-   :material-puzzle:{ .lg .middle } **[10. Plugins propios](10-plugins-propios/index.md)**

    ---

    Mostrar que Yaak se puede ampliar con plugins propios escritos en TypeScript, y enseñar los que hemos desarrollado.

</div>
## CLI y equipo

<div class="grid cards" markdown>

-   :material-console-line:{ .lg .middle } **[11. Ejecutar desde el CLI](11-ejecutar-desde-el-cli/index.md)**

    ---

    Mostrar que una colección de Yaak se puede ejecutar desde la terminal con el CLI, sin abrir la aplicación: útil para scripts, tareas programadas o…

-   :material-playlist-play:{ .lg .middle } **[12. Colección completa (CLI)](12-coleccion-completa-cli/index.md)**

    ---

    Una colección pequeña que se lanza entera, de una vez y sin intervención desde el CLI: el caso de una batería de comprobaciones en un pipeline o una…

-   :material-scale-balance:{ .lg .middle } **[13. Para comentar: Yaak vs runner](13-para-comentar-yaak-vs-runner/index.md)**

    ---

    Material para comentar con el equipo tras la demo: si yaak send puede sustituir al Collection Runner de Postman o a Newman.

-   :material-git:{ .lg .middle } **[14. Compartir con git](14-compartir-con-git/index.md)**

    ---

    Explicar cómo compartimos las colecciones dentro del equipo: el workspace se sincroniza con una carpeta y esa carpeta es un repositorio git.

-   :material-share-variant:{ .lg .middle } **[15. Para comentar: compartir con externos](15-para-comentar-compartir-con-externos/index.md)**

    ---

    Punto abierto para comentar: cómo compartir colecciones con colaboradores externos y empresas que consumen nuestra API, que pueden no usar Yaak (lo…

</div>

!!! info "Cómo se genera esta documentación"

    Cada página sale de la descripción (pestaña **Info**) de su carpeta o petición en Yaak, con
    `docs-site/generate.py`. En Yaak, cada Info empieza con un enlace directo a su página.
    Si cambias una Info, sigue la guía [Cómo actualizar esta documentación](mantenimiento.md).
    Cómo está montado por dentro: [Cómo funciona](arquitectura.md).
    Despliegue en producción (pendiente de decidir): [Despliegue](despliegue.md).
