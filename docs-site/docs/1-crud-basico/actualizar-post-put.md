---
tags:
- PUT
- 1. CRUD básico
---

# Actualizar post (PUT)

*[1. CRUD básico](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-put">PUT</span> `${[ base_url ]}/posts/1`

## Objetivo
Completar el CRUD con un PUT y repasar la información de la respuesta.

## Qué enseñar
- Barra de la respuesta: código de estado, tiempo y tamaño.
- Pestaña de cabeceras de la respuesta.
- Pestaña Timeline: los pasos de la petición (DNS, conexión, envío, recepción).

!!! tip "Por qué está en la demo"

    Sirve para detenerse en todo lo que Yaak muestra de una respuesta, más allá del body.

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
      "id": 1,
      "title": "Título actualizado",
      "body": "Contenido nuevo",
      "userId": 1
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X PUT '${[ base_url ]}/posts/1' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "id": 1,
      "title": "Título actualizado",
      "body": "Contenido nuevo",
      "userId": 1
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoupdate1.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoupdate1
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demousers01
    authentication: {}
    authenticationType: null
    body:
      text: |-
        {
          "id": 1,
          "title": "Título actualizado",
          "body": "Contenido nuevo",
          "userId": 1
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [Actualizar post (PUT)](http://localhost:8086/1-crud-basico/actualizar-post-put/)

      ## Objetivo
      Completar el CRUD con un PUT y repasar la información de la respuesta.

      ## Qué enseñar
      - Barra de la respuesta: código de estado, tiempo y tamaño.
      - Pestaña de cabeceras de la respuesta.
      - Pestaña Timeline: los pasos de la petición (DNS, conexión, envío, recepción).

      ## Por qué está en la demo
      Sirve para detenerse en todo lo que Yaak muestra de una respuesta, más allá del body.
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
      id: null
    method: PUT
    name: Actualizar post (PUT)
    sortPriority: 4.0
    url: ${[ base_url ]}/posts/1
    urlParameters: []
    settingSendCookies:
      enabled: false
      value: true
    settingStoreCookies:
      enabled: false
      value: true
    settingValidateCertificates:
      enabled: false
      value: true
    settingFollowRedirects:
      enabled: false
      value: true
    settingRequestTimeout:
      enabled: false
      value: 0
    settingHttpVersion:
      enabled: false
      value: auto
    ```


<small>ID en Yaak: `rq_demoupdate1`</small>
