---
tags:
- GET
- 1. CRUD básico
---

# Listar posts (con query params)

*[1. CRUD básico](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ base_url ]}/posts`

## Objetivo
Mostrar la petición más básica: un GET que usa variables de entorno y query params.

## Qué enseñar
- La URL usa `${[ base_url ]}`: el valor sale del entorno activo. Cambia de entorno (Desarrollo / Producción) y la petición apunta al nuevo servidor sin tocarla.
- La pestaña de params muestra `userId` y `_limit` como tabla editable.
- `_limit` está desactivado: actívalo con el checkbox y vuelve a enviar para ver cómo cambia la respuesta (5 resultados).
- En la respuesta, el visor JSON con resaltado y el filtro JSONPath (por ejemplo `$[*].title`).

!!! tip "Por qué está en la demo"

    Es el punto de partida: enseña la interfaz básica y el concepto de entornos, en el que se apoya el resto de la colección.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `userId` | `1` |
    | :material-close-circle-outline: | `_limit` | `5` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ base_url ]}/posts?userId=1'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demolist001.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demolist001
    createdAt: 2026-12-14T10:00:00
    updatedAt: 2026-12-14T13:00:44.373756800
    workspaceId: wk_demo000001
    folderId: fl_demousers01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Listar posts (con query params)](http://localhost:8086/1-crud-basico/listar-posts-con-query-params/)

      ## Objetivo
      Mostrar la petición más básica: un GET que usa variables de entorno y query params.

      ## Qué enseñar
      - La URL usa `${[ base_url ]}`: el valor sale del entorno activo. Cambia de entorno (Desarrollo / Producción) y la petición apunta al nuevo servidor sin tocarla.
      - La pestaña de params muestra `userId` y `_limit` como tabla editable.
      - `_limit` está desactivado: actívalo con el checkbox y vuelve a enviar para ver cómo cambia la respuesta (5 resultados).
      - En la respuesta, el visor JSON con resaltado y el filtro JSONPath (por ejemplo `$[*].title`).

      ## Por qué está en la demo
      Es el punto de partida: enseña la interfaz básica y el concepto de entornos, en el que se apoya el resto de la colección.
    headers:
    - enabled: true
      name: ''
      value: ''
      id: wakn8nTqsa
    method: GET
    name: Listar posts (con query params)
    sortPriority: 1.0
    url: ${[ base_url ]}/posts
    urlParameters:
    - enabled: true
      name: userId
      value: '1'
      id: dJmGH7b2xQ
    - enabled: false
      name: _limit
      value: '5'
      id: aR3nMPsrJw
    - enabled: true
      name: ''
      value: ''
      id: uJAxf5AQBj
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


<small>ID en Yaak: `rq_demolist001`</small>
