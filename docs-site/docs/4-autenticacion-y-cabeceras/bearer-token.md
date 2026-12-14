---
tags:
- GET
- 4. Autenticación y cabeceras
---

# Bearer token

*[4. Autenticación y cabeceras](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/bearer`

## Objetivo
Mostrar la autenticación Bearer con un token guardado en una variable.

## Qué enseñar
- Pestaña Auth: tipo Bearer, con el token `${[ token ]}` definido en las variables globales.
- httpbin devuelve el token recibido, así que se ve que se ha enviado correctamente.
- Cambia el valor de `token` en el entorno global y vuelve a enviar: todas las peticiones que lo usan se actualizan.

!!! tip "Por qué está en la demo"

    Mantener los secretos en variables permite cambiarlos en un único sitio y no repetirlos en cada petición.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Bearer token

    ```json
    {
      "token": "${[ token ]}"
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/bearer' \
      -H 'Authorization: Bearer ${[ token ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demobearer01.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demobearer01
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoauth001
    authentication:
      token: ${[ token ]}
    authenticationType: bearer
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Bearer token](http://localhost:8086/4-autenticacion-y-cabeceras/bearer-token/)

      ## Objetivo
      Mostrar la autenticación Bearer con un token guardado en una variable.

      ## Qué enseñar
      - Pestaña Auth: tipo Bearer, con el token `${[ token ]}` definido en las variables globales.
      - httpbin devuelve el token recibido, así que se ve que se ha enviado correctamente.
      - Cambia el valor de `token` en el entorno global y vuelve a enviar: todas las peticiones que lo usan se actualizan.

      ## Por qué está en la demo
      Mantener los secretos en variables permite cambiarlos en un único sitio y no repetirlos en cada petición.
    headers: []
    method: GET
    name: Bearer token
    sortPriority: 3.0
    url: ${[ echo_url ]}/bearer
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


<small>ID en Yaak: `rq_demobearer01`</small>
