---
tags:
- 14. Compartir con git
---

# :material-git: 14. Compartir con git

Compartir las colecciones con el equipo usando git. Abre la petición de esta carpeta y mira su pestaña Info.

## Diagrama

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

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Guía: compartir colecciones con git](guia-compartir-colecciones-con-git.md)**

    ---

    Mostrar cómo compartimos las colecciones dentro del equipo: el workspace está sincronizado con una carpeta y esa carpeta es un repositorio git.

</div>
