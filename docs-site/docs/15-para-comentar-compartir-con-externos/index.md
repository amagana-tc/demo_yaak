---
tags:
- '15. Para comentar: compartir con externos'
---

# :material-share-variant: 15. Para comentar: compartir con externos

Punto abierto para comentar: cómo compartir colecciones con colaboradores externos y empresas que consumen nuestra API. Abre la petición de esta carpeta y mira su pestaña Info.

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
