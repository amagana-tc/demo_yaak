---
tags:
- 3. Variables y herencia
---

# :material-family-tree: 3.1 Subcarpeta

*[3. Variables y herencia](../index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Mostrar que una subcarpeta puede redefinir variables de su carpeta padre.

Aquí solo se redefine `nivel`. Todo lo demás (`var_carpeta`, `api_version`, auth y cabeceras) se hereda de "3. Variables y herencia" y, por encima, del entorno y de Global.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Ver variables desde la subcarpeta](ver-variables-desde-la-subcarpeta.md)**

    ---

    Ver cómo una subcarpeta redefine una variable de su carpeta padre.

-   <span class="http-method http-get">GET</span> **[Sobrescribir en la petición](sobrescribir-en-la-peticion.md)**

    ---

    Mostrar que la propia petición tiene la última palabra.

</div>
