---
tags:
- GET
- 2. Formatos y respuestas
---

# Error 404

*[2. Formatos y respuestas](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/status/404`

## Objetivo
Mostrar cómo se ve una respuesta de error.

## Qué enseñar
- El código 404 aparece resaltado en otro color, frente al verde de las respuestas correctas.
- Cambia el número de la URL (`/status/500`, `/status/401`, `/status/201`) para mostrar otros códigos y sus colores.

!!! tip "Por qué está en la demo"

    Identificar errores de un vistazo es clave al depurar.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/status/404'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demostatus01.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demostatus01
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoother01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Error 404](http://localhost:8086/2-formatos-y-respuestas/error-404/)

      ## Objetivo
      Mostrar cómo se ve una respuesta de error.

      ## Qué enseñar
      - El código 404 aparece resaltado en otro color, frente al verde de las respuestas correctas.
      - Cambia el número de la URL (`/status/500`, `/status/401`, `/status/201`) para mostrar otros códigos y sus colores.

      ## Por qué está en la demo
      Identificar errores de un vistazo es clave al depurar.
    headers: []
    method: GET
    name: Error 404
    sortPriority: 2.0
    url: ${[ echo_url ]}/status/404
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


<small>ID en Yaak: `rq_demostatus01`</small>
