---
tags:
- 3. Variables y herencia
---

# :material-family-tree: 3. Variables y herencia

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Explicar cómo Yaak hereda variables, autenticación y cabeceras entre niveles.

## Orden de resolución de variables
Cuando una petición usa `${[ variable ]}`, Yaak busca su valor del nivel más cercano al más lejano y se queda con el primero que encuentra:

1. **Subcarpeta** (variables de carpeta de "3.1 Subcarpeta")
2. **Carpeta** (variables de carpeta de esta carpeta)
3. **Entorno activo** (Desarrollo o Producción)
4. **Global Variables** (entorno base, siempre activo)

## Variables de la demo
| Variable | Global | Entorno | Carpeta 3 | Subcarpeta 3.1 |
|---|---|---|---|---|
| `nivel` | Global | Entorno Desarrollo / Producción | Carpeta 3 | Subcarpeta 3.1 |
| `var_global` | sí | | | |
| `var_entorno` | | sí | | |
| `api_version` | v1 | | v2 | |
| `var_carpeta` | | | sí | |

## Autenticación y cabeceras
- Esta carpeta define auth Bearer con `${[ token ]}` y la cabecera `X-Nivel-Cabecera: carpeta 3`.
- Las peticiones con auth en "Inherit" (heredar) la reciben de la carpeta; si no la tuviera, de la carpeta padre o del workspace.
- Las cabeceras se acumulan desde el workspace hasta la petición; si una petición define una cabecera con el mismo nombre, gana la de la petición.

## Dónde verlo en Yaak
- Variables de carpeta: ajustes de la carpeta (clic derecho > Settings) > pestaña Variables.
- Pasa el ratón por encima de una variable en una petición para ver su valor resuelto.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Diagrama

```mermaid
flowchart LR
    P["Petición"] -->|no definida| S["Subcarpeta 3.1"] -->|no definida| C["Carpeta 3"]
    C -->|no definida| E["Entorno activo<br/>Desarrollo / Producción"] -->|no definida| G["Global Variables"]
    style P fill:#3949ab,color:#fff
```
*Yaak busca cada variable del nivel más cercano al más lejano y usa el primer valor que encuentra.*

## Contenido

<div class="grid cards" markdown>

-   :material-family-tree:{ .lg .middle } **[3.1 Subcarpeta](3-1-subcarpeta/index.md)**

    ---

    Mostrar que una subcarpeta puede redefinir variables de su carpeta padre.

-   <span class="http-method http-get">GET</span> **[Ver variables desde la carpeta](ver-variables-desde-la-carpeta.md)**

    ---

    Ver qué valor toma cada variable cuando la petición está en la carpeta 3.

</div>
