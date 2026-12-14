```mermaid
gitGraph
    commit id: "workspace"
    commit id: "bloques 1-5"
    commit id: "bloques 6-7"
    branch feature/secretos-y-curl
    commit id: "bloque 8"
    commit id: "bloque 9"
    checkout main
    commit id: "fix base64" type: HIGHLIGHT
    merge feature/secretos-y-curl
    branch feature/plugins-propios
    commit id: "bloque 10"
    checkout main
    merge feature/plugins-propios
    branch feature/cli
    commit id: "bloques 11-13"
    checkout main
    merge feature/cli
    commit id: "README y bloque 14"
```
*Historial real del repositorio, simplificado (`git log --graph --oneline --all`).*
