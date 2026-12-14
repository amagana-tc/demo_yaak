---
tags:
- POST
- 12. Colección completa (CLI)
---

# 2. Crear elemento

*[12. Colección completa (CLI)](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ api ]}/post`

POST con un body JSON fijo. httpbin lo devuelve en `json`.

Se lanza con el resto de la carpeta: `yaak send fl_demobat0001`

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
      "nombre": "Elemento de prueba",
      "activo": true
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ api ]}/post' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "nombre": "Elemento de prueba",
      "activo": true
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demobat0002.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demobat0002
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T10:51:21.865506'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demobat0001
    authentication: {}
    authenticationType: null
    body:
      text: |-
        {
          "nombre": "Elemento de prueba",
          "activo": true
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [2. Crear elemento](http://localhost:8086/12-coleccion-completa-cli/2-crear-elemento/)

      POST con un body JSON fijo. httpbin lo devuelve en `json`.

      Se lanza con el resto de la carpeta: `yaak send fl_demobat0001`
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
    method: POST
    name: 2. Crear elemento
    sortPriority: 2.0
    url: ${[ api ]}/post
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demobat0002`</small>
