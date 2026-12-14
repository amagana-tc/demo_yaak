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
