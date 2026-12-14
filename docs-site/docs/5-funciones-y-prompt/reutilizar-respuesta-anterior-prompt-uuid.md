---
tags:
- GET
- 5. Funciones y prompt
---

# Reutilizar respuesta anterior (prompt + uuid)

*[5. Funciones y prompt](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Combinar funciones de plantilla con encadenamiento de peticiones.

## Qué enseñar
- El query param `uuid_previo` lee `$.json.uuid` de la respuesta de "Funciones de plantilla".
- Ejecuta antes aquella petición y comprueba que el UUID que devuelve esta coincide con el generado allí.
- Vuelve a enviar "Funciones de plantilla" y después esta: el valor se actualiza.

!!! tip "Por qué está en la demo"

    Demuestra que un valor generado dinámicamente en una petición se puede reutilizar en otra, sin copiarlo a mano.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `uuid_previo` | `${[ response.body.path(request='rq_demofuncs001', behavior='smart', ttl='0', result='first', join=', ', path='$.json.uuid') ]}` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/anything?uuid_previo=${[ response.body.path(request='"'"'rq_demofuncs001'"'"', behavior='"'"'smart'"'"', ttl='"'"'0'"'"', result='"'"'first'"'"', join='"'"', '"'"', path='"'"'$.json.uuid'"'"') ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoprmchain1.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoprmchain1
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demofunc001
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Reutilizar respuesta anterior (prompt + uuid)](http://localhost:8086/5-funciones-y-prompt/reutilizar-respuesta-anterior-prompt-uuid/)

      ## Objetivo
      Combinar funciones de plantilla con encadenamiento de peticiones.

      ## Qué enseñar
      - El query param `uuid_previo` lee `$.json.uuid` de la respuesta de "Funciones de plantilla".
      - Ejecuta antes aquella petición y comprueba que el UUID que devuelve esta coincide con el generado allí.
      - Vuelve a enviar "Funciones de plantilla" y después esta: el valor se actualiza.

      ## Por qué está en la demo
      Demuestra que un valor generado dinámicamente en una petición se puede reutilizar en otra, sin copiarlo a mano.
    headers: []
    method: GET
    name: Reutilizar respuesta anterior (prompt + uuid)
    sortPriority: 4.0
    url: ${[ echo_url ]}/anything
    urlParameters:
    - enabled: true
      name: uuid_previo
      value: ${[ response.body.path(request='rq_demofuncs001', behavior='smart', ttl='0', result='first', join=', ', path='$.json.uuid') ]}
      id: 0E4TFf0VK7
    - enabled: true
      name: ''
      value: ''
      id: HXIpVw0ZET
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


<small>ID en Yaak: `rq_demoprmchain1`</small>
