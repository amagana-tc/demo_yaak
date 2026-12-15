```mermaid
flowchart LR
    T["Terminal<br/>yaak send fl_demobat0001"] --> R1["1. Comprobar servicio"] --> R2["2. Crear"] --> R3["3. Actualizar"]
    R3 --> R4["4. Borrar"] --> R5["5. Cabecera"] --> R6["6. Estado 200"]
    R6 --> S{"¿Algún error?"}
    S -->|no| OK["Send summary: 6 succeeded<br/>código de salida 0"]
    S -->|sí| KO["código de salida ≠ 0<br/>el pipeline falla"]
    style OK fill:#2e7d32,color:#fff
    style KO fill:#c62828,color:#fff
```
