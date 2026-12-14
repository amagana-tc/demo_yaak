---
tags:
- POST
- 9. Importar y copiar cURL
---

# Copiar como cURL

*[9. Importar y copiar cURL](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ echo_url ]}/anything`

## Objetivo
Hacer el camino inverso: exportar una petición de Yaak como comando cURL.

## Qué enseñar
1. Clic derecho sobre esta petición en la barra lateral > **Copy as Curl**.
2. Pégalo en una terminal y ejecútalo: obtienes la misma respuesta que en Yaak.
3. Fíjate en que las variables (`${[ echo_url ]}`, `${[ token ]}`) y la función `uuid.v4()` aparecen ya resueltas en el comando, con sus valores reales.

!!! tip "Por qué está en la demo"

    Sirve para compartir una petición con alguien que no usa Yaak o para usarla en scripts y CI.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    | Activa | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `Content-Type` | `application/json` |
    | :material-check-circle: | `X-Request-Id` | `${[ uuid.v4() ]}` |

    #### Autenticación

    Bearer token

    ```json
    {
      "token": "${[ token ]}"
    }
    ```

    #### Body

    Tipo: `application/json`

    ```json
    {
      "mensaje": "copiado desde Yaak",
      "entorno": "${[ ctx.environment() ]}"
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ echo_url ]}/anything' \
      -H 'Content-Type: application/json' \
      -H 'X-Request-Id: ${[ uuid.v4() ]}' \
      -H 'Authorization: Bearer ${[ token ]}' \
      --data-raw '{
      "mensaje": "copiado desde Yaak",
      "entorno": "${[ ctx.environment() ]}"
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_democurl002.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_democurl002
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T08:59:24.746688'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_democurl001
    authentication:
      token: ${[ token ]}
    authenticationType: bearer
    body:
      text: |-
        {
          "mensaje": "copiado desde Yaak",
          "entorno": "${[ ctx.environment() ]}"
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [Copiar como cURL](http://localhost:8086/9-importar-y-copiar-curl/copiar-como-curl/)

      ## Objetivo
      Hacer el camino inverso: exportar una petición de Yaak como comando cURL.

      ## Qué enseñar
      1. Clic derecho sobre esta petición en la barra lateral > **Copy as Curl**.
      2. Pégalo en una terminal y ejecútalo: obtienes la misma respuesta que en Yaak.
      3. Fíjate en que las variables (`${[ echo_url ]}`, `${[ token ]}`) y la función `uuid.v4()` aparecen ya resueltas en el comando, con sus valores reales.

      ## Por qué está en la demo
      Sirve para compartir una petición con alguien que no usa Yaak o para usarla en scripts y CI.
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
    - enabled: true
      name: X-Request-Id
      value: ${[ uuid.v4() ]}
    method: POST
    name: Copiar como cURL
    sortPriority: 2.0
    url: ${[ echo_url ]}/anything
    urlParameters: []
    ```


<small>ID en Yaak: `rq_democurl002`</small>
