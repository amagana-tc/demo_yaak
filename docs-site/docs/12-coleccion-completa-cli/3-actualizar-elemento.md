---
tags:
- PUT
- 12. Colección completa (CLI)
---

# 3. Actualizar elemento

*[12. Colección completa (CLI)](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-put">PUT</span> `${[ api ]}/put`

PUT con un body JSON fijo.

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
      "nombre": "Elemento actualizado",
      "activo": false
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X PUT '${[ api ]}/put' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "nombre": "Elemento actualizado",
      "activo": false
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demobat0003.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demobat0003
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T10:51:21.865506'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demobat0001
    authentication: {}
    authenticationType: null
    body:
      text: |-
        {
          "nombre": "Elemento actualizado",
          "activo": false
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [3. Actualizar elemento](http://localhost:8086/12-coleccion-completa-cli/3-actualizar-elemento/)

      PUT con un body JSON fijo.

      Se lanza con el resto de la carpeta: `yaak send fl_demobat0001`
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
    method: PUT
    name: 3. Actualizar elemento
    sortPriority: 3.0
    url: ${[ api ]}/put
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demobat0003`</small>
