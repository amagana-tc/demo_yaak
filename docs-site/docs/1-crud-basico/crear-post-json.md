---
tags:
- POST
- 1. CRUD básico
---

# Crear post (JSON)

*[1. CRUD básico](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ base_url ]}/posts`

## Objetivo
Mostrar un POST con body JSON y funciones de plantilla dentro del body.

## Qué enseñar
- Editor JSON con resaltado de sintaxis y formateo.
- El body incluye `${[ timestamp.unix() ]}`: se evalúa en cada envío, así que cada petición lleva un valor distinto.
- La respuesta (201 Created) devuelve el objeto creado con su nuevo `id`.

!!! tip "Por qué está en la demo"

    Es el caso más habitual al probar APIs: crear recursos con datos dinámicos sin editarlos a mano cada vez.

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
      "title": "Hola desde Yaak",
      "body": "Creado el ${[ timestamp.unix() ]}",
      "userId": 1
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ base_url ]}/posts' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "title": "Hola desde Yaak",
      "body": "Creado el ${[ timestamp.unix() ]}",
      "userId": 1
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_democreate01.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_democreate01
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demousers01
    authentication: {}
    authenticationType: null
    body:
      text: |-
        {
          "title": "Hola desde Yaak",
          "body": "Creado el ${[ timestamp.unix() ]}",
          "userId": 1
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [Crear post (JSON)](http://localhost:8086/1-crud-basico/crear-post-json/)

      ## Objetivo
      Mostrar un POST con body JSON y funciones de plantilla dentro del body.

      ## Qué enseñar
      - Editor JSON con resaltado de sintaxis y formateo.
      - El body incluye `${[ timestamp.unix() ]}`: se evalúa en cada envío, así que cada petición lleva un valor distinto.
      - La respuesta (201 Created) devuelve el objeto creado con su nuevo `id`.

      ## Por qué está en la demo
      Es el caso más habitual al probar APIs: crear recursos con datos dinámicos sin editarlos a mano cada vez.
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
      id: null
    method: POST
    name: Crear post (JSON)
    sortPriority: 3.0
    url: ${[ base_url ]}/posts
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


<small>ID en Yaak: `rq_democreate01`</small>
