---
tags:
- 6. Encadenar peticiones
---

# :material-link-variant: 6. Encadenar peticiones



## Diagrama

```mermaid
sequenceDiagram
    autonumber
    participant Y as Yaak
    participant A as JSONPlaceholder
    Y->>A: GET /users/3 (Paso 1)
    A-->>Y: { "id": 3, ... }
    Note over Y: response.body.path('$.id') = 3
    Y->>A: GET /posts?userId=3 (Paso 2)
    A-->>Y: posts del usuario 3
```

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Paso 1: obtener un usuario](paso-1-obtener-un-usuario.md)**

    ---

    Primera parte del encadenamiento de peticiones.

-   <span class="http-method http-get">GET</span> **[Paso 2: posts del usuario (usa respuesta del paso 1)](paso-2-posts-del-usuario-usa-respuesta-del-paso-1.md)**

    ---

    Mostrar el encadenamiento de peticiones: usar datos de una respuesta en otra petición.

</div>
