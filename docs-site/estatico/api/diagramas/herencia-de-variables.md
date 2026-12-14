```mermaid
flowchart LR
    P["Petición"] -->|no definida| S["Subcarpeta 3.1"] -->|no definida| C["Carpeta 3"]
    C -->|no definida| E["Entorno activo<br/>Desarrollo / Producción"] -->|no definida| G["Global Variables"]
    style P fill:#3949ab,color:#fff
```
*Yaak busca cada variable del nivel más cercano al más lejano y usa el primer valor que encuentra.*
