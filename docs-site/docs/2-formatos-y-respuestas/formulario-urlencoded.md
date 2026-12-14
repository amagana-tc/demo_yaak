---
tags:
- POST
- 2. Formatos y respuestas
---

# Formulario urlencoded

*[2. Formatos y respuestas](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ echo_url ]}/post`

## Objetivo
Mostrar otro tipo de body: formulario `application/x-www-form-urlencoded`.

## Qué enseñar
- El body se edita como una tabla clave/valor, no como texto.
- httpbin devuelve los campos recibidos en `form`.
- Desde el selector de tipo de body se ven las demás opciones (JSON, multipart, binario, XML...).

!!! tip "Por qué está en la demo"

    Muestra que Yaak no se limita a JSON y que cada tipo de body tiene su propio editor.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace

    #### Body (formulario)

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `nombre` | `Ada` |
    | :material-check-circle: | `lenguaje` | `Rust` |


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ echo_url ]}/post' \
      --data-urlencode nombre=Ada \
      --data-urlencode lenguaje=Rust
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoform0001.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoform0001
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoother01
    authentication: {}
    authenticationType: null
    body:
      form:
      - enabled: true
        name: nombre
        value: Ada
      - enabled: true
        name: lenguaje
        value: Rust
    bodyType: application/x-www-form-urlencoded
    description: |-
      > **Documentación:** [Formulario urlencoded](http://localhost:8086/2-formatos-y-respuestas/formulario-urlencoded/)

      ## Objetivo
      Mostrar otro tipo de body: formulario `application/x-www-form-urlencoded`.

      ## Qué enseñar
      - El body se edita como una tabla clave/valor, no como texto.
      - httpbin devuelve los campos recibidos en `form`.
      - Desde el selector de tipo de body se ven las demás opciones (JSON, multipart, binario, XML...).

      ## Por qué está en la demo
      Muestra que Yaak no se limita a JSON y que cada tipo de body tiene su propio editor.
    headers: []
    method: POST
    name: Formulario urlencoded
    sortPriority: 1.0
    url: ${[ echo_url ]}/post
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


<small>ID en Yaak: `rq_demoform0001`</small>
