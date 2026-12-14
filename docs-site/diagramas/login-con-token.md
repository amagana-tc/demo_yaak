```mermaid
sequenceDiagram
    autonumber
    participant Y as Yaak
    participant D as dummyjson.com
    Y->>Y: Resolver ${[ access_token ]}
    alt Sin respuesta de "1. Login" o con más de 1800 s
        Y->>D: POST /auth/login (usuario, password)
        D-->>Y: { "accessToken": "eyJ..." }
    else Token vigente
        Note over Y: Reutiliza el token guardado
    end
    Y->>D: GET /auth/me (Authorization: Bearer eyJ...)
    D-->>Y: Perfil de Emily
```
