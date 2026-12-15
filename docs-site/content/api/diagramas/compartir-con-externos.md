```mermaid
flowchart TD
    A{"¿Usa Yaak?"} -->|sí| Y["Exportación JSON<br/>o repositorio aparte"]
    A -->|no| B{"¿Usa Postman?"}
    B -->|sí| P["Colección generada<br/>desde OpenAPI"]
    B -->|no| O["Especificación OpenAPI<br/>+ documentación"]
    A -.->|consulta puntual| C["cURL / snippet"]
    style O fill:#3949ab,color:#fff
```
