---
tags:
- '15. Para comentar: compartir con externos'
---

# :material-share-variant: 15. Para comentar: compartir con externos

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Punto abierto para comentar: cómo compartir colecciones con colaboradores externos y empresas que consumen nuestra API, que pueden no usar Yaak (lo habitual es Postman u OpenAPI).

## Cómo usarla
Abre la petición **"Compartir con externos: Postman, OpenAPI y Yaak"** y mira su pestaña Info: qué importa y exporta Yaak, opciones según el destinatario, qué se pierde al salir de Yaak, lista de comprobación y preguntas abiertas.

!!! warning "A tener en cuenta"

    Yaak solo exporta a su propio formato JSON: para destinatarios sin Yaak, la recomendación es una especificación OpenAPI.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Diagrama

```mermaid
flowchart TD
    A{"¿Usa Yaak?"} -->|sí| Y["Exportación JSON<br/>o repositorio aparte"]
    A -->|no| B{"¿Usa Postman?"}
    B -->|sí| P["Colección generada<br/>desde OpenAPI"]
    B -->|no| O["Especificación OpenAPI<br/>+ documentación"]
    A -.->|consulta puntual| C["cURL / snippet"]
    style O fill:#3949ab,color:#fff
```

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Compartir con externos: Postman, OpenAPI y Yaak](compartir-con-externos-postman-openapi-y-yaak.md)**

    ---

    Punto abierto para comentar en el equipo. Los destinatarios serían colaboradores externos y

</div>
