---
tags:
- GET
- 6. Encadenar peticiones
---

# Paso 1: obtener un usuario

*[6. Encadenar peticiones](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ base_url ]}/users/3`

## Objetivo
Primera parte del encadenamiento de peticiones.

## Qué enseñar
- Pide el usuario con id 3. Su respuesta es la fuente de datos de "Paso 2".
- Ejecútala primero y señala el campo `id` en la respuesta: es el que usará la siguiente petición.

!!! tip "Por qué está en la demo"

    Prepara el ejemplo de encadenamiento, uno de los puntos fuertes de Yaak.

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
    curl -X GET '${[ base_url ]}/users/3'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demochain01.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demochain01
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demochain01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Paso 1: obtener un usuario](http://localhost:8086/6-encadenar-peticiones/paso-1-obtener-un-usuario/)

      ## Objetivo
      Primera parte del encadenamiento de peticiones.

      ## Qué enseñar
      - Pide el usuario con id 3. Su respuesta es la fuente de datos de "Paso 2".
      - Ejecútala primero y señala el campo `id` en la respuesta: es el que usará la siguiente petición.

      ## Por qué está en la demo
      Prepara el ejemplo de encadenamiento, uno de los puntos fuertes de Yaak.
    headers: []
    method: GET
    name: 'Paso 1: obtener un usuario'
    sortPriority: 1.0
    url: ${[ base_url ]}/users/3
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


<small>ID en Yaak: `rq_demochain01`</small>
