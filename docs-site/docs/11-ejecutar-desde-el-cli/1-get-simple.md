---
tags:
- GET
- 11. Ejecutar desde el CLI
---

# 1. GET simple

*[11. Ejecutar desde el CLI](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/get`

## Objetivo
La petición más sencilla para la primera ejecución desde la terminal.

```
yaak send rq_demostres01 -e ev_demodev0001
```
El CLI imprime el body de la respuesta. Con `-v` se ven también la URL, las cabeceras y el código de estado.

> Requiere el **CLI de Yaak** (`npm install -g @yaakapp/cli`). Ver la Info de la carpeta "11. Ejecutar desde el CLI".

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/get'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demostres01.yaml)"

    ````yaml
    type: http_request
    model: http_request
    id: rq_demostres01
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T10:31:39.820780'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demostress1
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [1. GET simple](http://localhost:8086/11-ejecutar-desde-el-cli/1-get-simple/)

      ## Objetivo
      La petición más sencilla para la primera ejecución desde la terminal.

      ```
      yaak send rq_demostres01 -e ev_demodev0001
      ```
      El CLI imprime el body de la respuesta. Con `-v` se ven también la URL, las cabeceras y el código de estado.

      > Requiere el **CLI de Yaak** (`npm install -g @yaakapp/cli`). Ver la Info de la carpeta "11. Ejecutar desde el CLI".
    headers: []
    method: GET
    name: 1. GET simple
    sortPriority: 1.0
    url: ${[ echo_url ]}/get
    urlParameters: []
    ````


<small>ID en Yaak: `rq_demostres01`</small>
