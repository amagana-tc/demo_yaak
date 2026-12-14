---
tags:
- GET
- 12. Colección completa (CLI)
---

# 1. Comprobar servicio

*[12. Colección completa (CLI)](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ api ]}/get`

GET simple: comprueba que el servicio responde.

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
    curl -X GET '${[ api ]}/get'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demobat0001.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demobat0001
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T10:51:21.865506'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demobat0001
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [1. Comprobar servicio](http://localhost:8086/12-coleccion-completa-cli/1-comprobar-servicio/)

      GET simple: comprueba que el servicio responde.

      Se lanza con el resto de la carpeta: `yaak send fl_demobat0001`
    headers: []
    method: GET
    name: 1. Comprobar servicio
    sortPriority: 1.0
    url: ${[ api ]}/get
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demobat0001`</small>
