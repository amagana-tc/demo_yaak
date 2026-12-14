---
tags:
- GET
- 12. Colección completa (CLI)
---

# 5. Enviar cabecera

*[12. Colección completa (CLI)](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ api ]}/headers`

GET con la cabecera `X-Origen: yaak-cli`. httpbin devuelve las cabeceras recibidas.

Se lanza con el resto de la carpeta: `yaak send fl_demobat0001`

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    | Activa | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `X-Origen` | `yaak-cli` |

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ api ]}/headers' \
      -H 'X-Origen: yaak-cli'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demobat0005.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demobat0005
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T10:51:21.865506'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demobat0001
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [5. Enviar cabecera](http://localhost:8086/12-coleccion-completa-cli/5-enviar-cabecera/)

      GET con la cabecera `X-Origen: yaak-cli`. httpbin devuelve las cabeceras recibidas.

      Se lanza con el resto de la carpeta: `yaak send fl_demobat0001`
    headers:
    - enabled: true
      name: X-Origen
      value: yaak-cli
    method: GET
    name: 5. Enviar cabecera
    sortPriority: 5.0
    url: ${[ api ]}/headers
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demobat0005`</small>
