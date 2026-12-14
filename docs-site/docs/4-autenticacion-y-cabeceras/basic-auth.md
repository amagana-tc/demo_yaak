---
tags:
- GET
- 4. Autenticación y cabeceras
---

# Basic auth

*[4. Autenticación y cabeceras](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/basic-auth/usuario/clave`

## Objetivo
Mostrar la autenticación Basic.

## Qué enseñar
- Pestaña Auth: tipo Basic con usuario `usuario` y clave `clave`. Yaak genera la cabecera `Authorization` por ti.
- Respuesta 200 con `authenticated: true`.
- Cambia la clave y envía: la respuesta pasa a 401, lo que permite enseñar también un fallo de autenticación.

!!! tip "Por qué está en la demo"

    Muestra que Yaak soporta varios tipos de autenticación sin construir las cabeceras a mano.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Basic

    ```json
    {
      "password": "••••••",
      "username": "usuario"
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/basic-auth/usuario/clave' \
      -u usuario:clave
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demobasic001.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demobasic001
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoauth001
    authentication:
      password: clave
      username: usuario
    authenticationType: basic
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Basic auth](http://localhost:8086/4-autenticacion-y-cabeceras/basic-auth/)

      ## Objetivo
      Mostrar la autenticación Basic.

      ## Qué enseñar
      - Pestaña Auth: tipo Basic con usuario `usuario` y clave `clave`. Yaak genera la cabecera `Authorization` por ti.
      - Respuesta 200 con `authenticated: true`.
      - Cambia la clave y envía: la respuesta pasa a 401, lo que permite enseñar también un fallo de autenticación.

      ## Por qué está en la demo
      Muestra que Yaak soporta varios tipos de autenticación sin construir las cabeceras a mano.
    headers: []
    method: GET
    name: Basic auth
    sortPriority: 2.0
    url: ${[ echo_url ]}/basic-auth/usuario/clave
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


<small>ID en Yaak: `rq_demobasic001`</small>
