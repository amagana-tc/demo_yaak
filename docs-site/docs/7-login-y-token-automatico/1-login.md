---
tags:
- POST
- 7. Login y token automático
---

# 1. Login

*[7. Login y token automático](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ login_url ]}/auth/login`

## Objetivo
Obtener el token. Es la petición de la que dependen las demás de la carpeta.

## Qué enseñar
- Body JSON con `${[ usuario ]}` y `${[ password ]}`, variables de la carpeta.
- Auth en **No Auth**: anula el Bearer de la carpeta (si heredara, dependería de su propio token).
- La respuesta devuelve `accessToken`, que la variable `access_token` lee con JSONPath.
- No hace falta enviarla a mano: las demás peticiones la disparan cuando el token no existe o ha caducado.

!!! tip "Por qué está en la demo"

    Es el patrón "login y guarda el token" que en Postman se hace con un script; en Yaak no hace falta código.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    | Activa | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `Content-Type` | `application/json` |

    #### Autenticación

    Sin autenticación

    #### Body

    Tipo: `application/json`

    ```json
    {
      "username": "${[ usuario ]}",
      "password": "${[ password ]}",
      "expiresInMins": 30
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ login_url ]}/auth/login' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "username": "${[ usuario ]}",
      "password": "${[ password ]}",
      "expiresInMins": 30
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demologin01.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demologin01
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T08:59:24.746688'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demologin01
    authentication: {}
    authenticationType: none
    body:
      text: |-
        {
          "username": "${[ usuario ]}",
          "password": "${[ password ]}",
          "expiresInMins": 30
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [1. Login](http://localhost:8086/7-login-y-token-automatico/1-login/)

      ## Objetivo
      Obtener el token. Es la petición de la que dependen las demás de la carpeta.

      ## Qué enseñar
      - Body JSON con `${[ usuario ]}` y `${[ password ]}`, variables de la carpeta.
      - Auth en **No Auth**: anula el Bearer de la carpeta (si heredara, dependería de su propio token).
      - La respuesta devuelve `accessToken`, que la variable `access_token` lee con JSONPath.
      - No hace falta enviarla a mano: las demás peticiones la disparan cuando el token no existe o ha caducado.

      ## Por qué está en la demo
      Es el patrón "login y guarda el token" que en Postman se hace con un script; en Yaak no hace falta código.
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
    method: POST
    name: 1. Login
    sortPriority: 1.0
    url: ${[ login_url ]}/auth/login
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demologin01`</small>
