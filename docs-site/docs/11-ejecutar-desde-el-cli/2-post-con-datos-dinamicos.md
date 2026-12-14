---
tags:
- POST
- 11. Ejecutar desde el CLI
---

# 2. POST con datos dinámicos

*[11. Ejecutar desde el CLI](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ echo_url ]}/post`

## Objetivo
Comprobar que las funciones de plantilla se evalúan también desde el CLI: cada ejecución envía un `uuid` y una marca de tiempo distintos.

Ejecuta dos veces `yaak send rq_demostres02 -e ev_demodev0001` y compara el campo `json` de las respuestas.

> Requiere el **CLI de Yaak** (`npm install -g @yaakapp/cli`). Ver la Info de la carpeta "11. Ejecutar desde el CLI".

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    | Activa | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `Content-Type` | `application/json` |

    #### Autenticación

    Heredada de la carpeta o del workspace

    #### Body

    Tipo: `application/json`

    ```json
    {
      "id": "${[ uuid.v4() ]}",
      "momento": "${[ timestamp.iso8601() ]}",
      "origen": "yaak-cli"
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ echo_url ]}/post' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "id": "${[ uuid.v4() ]}",
      "momento": "${[ timestamp.iso8601() ]}",
      "origen": "yaak-cli"
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demostres02.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demostres02
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T10:31:39.820780'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demostress1
    authentication: {}
    authenticationType: null
    body:
      text: |-
        {
          "id": "${[ uuid.v4() ]}",
          "momento": "${[ timestamp.iso8601() ]}",
          "origen": "yaak-cli"
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [2. POST con datos dinámicos](http://localhost:8086/11-ejecutar-desde-el-cli/2-post-con-datos-dinamicos/)

      ## Objetivo
      Comprobar que las funciones de plantilla se evalúan también desde el CLI: cada ejecución envía un `uuid` y una marca de tiempo distintos.

      Ejecuta dos veces `yaak send rq_demostres02 -e ev_demodev0001` y compara el campo `json` de las respuestas.

      > Requiere el **CLI de Yaak** (`npm install -g @yaakapp/cli`). Ver la Info de la carpeta "11. Ejecutar desde el CLI".
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
    method: POST
    name: 2. POST con datos dinámicos
    sortPriority: 2.0
    url: ${[ echo_url ]}/post
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demostres02`</small>
