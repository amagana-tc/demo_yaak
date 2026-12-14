---
tags:
- 14. Compartir con git
---

# :material-git: 14. Compartir con git

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Explicar cómo compartimos las colecciones dentro del equipo: el workspace se sincroniza con una carpeta y esa carpeta es un repositorio git.

## Cómo usarla
Abre la petición **"Guía: compartir colecciones con git"** y mira su pestaña Info: cómo abrir el repositorio en Yaak, flujo de trabajo, reglas del equipo, saltos de línea y cambios de rama.

## Qué enseñar
- `git log --graph --oneline --all` en la carpeta del workspace.
- El diff de un cambio pequeño en una petición.
- El cliente git integrado en Yaak.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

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

## Documentación relacionada

<div class="grid cards" markdown>

-   :material-file-document:{ .lg .middle } **[Primeros pasos con las colecciones](../documentacion/01-guias/primeros-pasos.md)**

    ---

    Lo mínimo para empezar a trabajar con las colecciones del equipo en tu equipo.

</div>
