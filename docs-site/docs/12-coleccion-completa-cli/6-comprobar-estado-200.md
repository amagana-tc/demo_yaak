---
tags:
- GET
- 12. Colección completa (CLI)
---

# 6. Comprobar estado 200

*[12. Colección completa (CLI)](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ api ]}/status/200`

GET que siempre devuelve 200 sin body.

Se lanza con el resto de la carpeta: `yaak send fl_demobat0001`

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
    curl -X GET '${[ api ]}/status/200'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demobat0006.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demobat0006
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T10:51:21.865506'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demobat0001
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [6. Comprobar estado 200](http://localhost:8086/12-coleccion-completa-cli/6-comprobar-estado-200/)

      GET que siempre devuelve 200 sin body.

      Se lanza con el resto de la carpeta: `yaak send fl_demobat0001`
    headers: []
    method: GET
    name: 6. Comprobar estado 200
    sortPriority: 6.0
    url: ${[ api ]}/status/200
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demobat0006`</small>
