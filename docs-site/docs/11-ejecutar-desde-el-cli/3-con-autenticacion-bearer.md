---
tags:
- GET
- 11. Ejecutar desde el CLI
---

# 3. Con autenticación Bearer

*[11. Ejecutar desde el CLI](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/bearer`

## Objetivo
Comprobar que la autenticación y las variables funcionan desde el CLI: usa `${[ token ]}` de Global Variables y `echo_url` del entorno.

```
yaak send rq_demostres05 -e ev_demodev0001 -v
```
En la salida aparece la cabecera `authorization: Bearer mi-token-secreto` y httpbin responde `authenticated: true`.

> Requiere el **CLI de Yaak** (`npm install -g @yaakapp/cli`). Ver la Info de la carpeta "11. Ejecutar desde el CLI".

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Bearer token

    ```json
    {
      "token": "${[ token ]}"
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/bearer' \
      -H 'Authorization: Bearer ${[ token ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demostres05.yaml)"

    ````yaml
    type: http_request
    model: http_request
    id: rq_demostres05
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T10:31:39.820780'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demostress1
    authentication:
      token: ${[ token ]}
    authenticationType: bearer
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [3. Con autenticación Bearer](http://localhost:8086/11-ejecutar-desde-el-cli/3-con-autenticacion-bearer/)

      ## Objetivo
      Comprobar que la autenticación y las variables funcionan desde el CLI: usa `${[ token ]}` de Global Variables y `echo_url` del entorno.

      ```
      yaak send rq_demostres05 -e ev_demodev0001 -v
      ```
      En la salida aparece la cabecera `authorization: Bearer mi-token-secreto` y httpbin responde `authenticated: true`.

      > Requiere el **CLI de Yaak** (`npm install -g @yaakapp/cli`). Ver la Info de la carpeta "11. Ejecutar desde el CLI".
    headers: []
    method: GET
    name: 3. Con autenticación Bearer
    sortPriority: 3.0
    url: ${[ echo_url ]}/bearer
    urlParameters: []
    ````


<small>ID en Yaak: `rq_demostres05`</small>
