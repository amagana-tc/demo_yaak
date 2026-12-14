---
tags:
- GET
- 6. Encadenar peticiones
---

# Paso 2: posts del usuario (usa respuesta del paso 1)

*[6. Encadenar peticiones](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ base_url ]}/posts`

## Objetivo
Mostrar el encadenamiento de peticiones: usar datos de una respuesta en otra petición.

## Qué enseñar
- El query param `userId` vale `${[ response.body.path(...) ]}`: lee `$.id` de la respuesta de "Paso 1".
- Haz clic en la etiqueta de la función para ver sus argumentos (petición origen, JSONPath, comportamiento) y la vista previa del valor.
- Con `behavior='smart'`, si "Paso 1" no tiene respuesta, Yaak la lanza automáticamente antes.
- Cambia el id en "Paso 1" (por ejemplo a 5), envía las dos y comprueba que el resultado cambia.

!!! tip "Por qué está en la demo"

    Elimina el copiar y pegar entre peticiones: típico con ids recién creados o tokens de login.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `userId` | `${[ response.body.path(request='rq_demochain01', path='$.id', behavior='smart') ]}` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ base_url ]}/posts?userId=${[ response.body.path(request='"'"'rq_demochain01'"'"', path='"'"'$.id'"'"', behavior='"'"'smart'"'"') ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demochain02.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demochain02
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demochain01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Paso 2: posts del usuario (usa respuesta del paso 1)](http://localhost:8086/6-encadenar-peticiones/paso-2-posts-del-usuario-usa-respuesta-del-paso-1/)

      ## Objetivo
      Mostrar el encadenamiento de peticiones: usar datos de una respuesta en otra petición.

      ## Qué enseñar
      - El query param `userId` vale `${[ response.body.path(...) ]}`: lee `$.id` de la respuesta de "Paso 1".
      - Haz clic en la etiqueta de la función para ver sus argumentos (petición origen, JSONPath, comportamiento) y la vista previa del valor.
      - Con `behavior='smart'`, si "Paso 1" no tiene respuesta, Yaak la lanza automáticamente antes.
      - Cambia el id en "Paso 1" (por ejemplo a 5), envía las dos y comprueba que el resultado cambia.

      ## Por qué está en la demo
      Elimina el copiar y pegar entre peticiones: típico con ids recién creados o tokens de login.
    headers: []
    method: GET
    name: 'Paso 2: posts del usuario (usa respuesta del paso 1)'
    sortPriority: 2.0
    url: ${[ base_url ]}/posts
    urlParameters:
    - enabled: true
      name: userId
      value: ${[ response.body.path(request='rq_demochain01', path='$.id', behavior='smart') ]}
      id: null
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


<small>ID en Yaak: `rq_demochain02`</small>
