---
tags:
- GET
- 4. Autenticación y cabeceras
---

# Cabeceras personalizadas

*[4. Autenticación y cabeceras](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/headers`

## Objetivo
Mostrar cabeceras personalizadas, estáticas y dinámicas.

## Qué enseñar
- `X-Demo` es una cabecera fija.
- `X-Request-Id` usa `${[ uuid.v4() ]}`, que genera un UUID nuevo en cada envío.
- httpbin devuelve las cabeceras recibidas: envía dos veces y compara el UUID.
- Desactiva una cabecera con el checkbox para enseñar que se puede excluir sin borrarla.

!!! tip "Por qué está en la demo"

    Las cabeceras de correlación o trazabilidad son habituales y aquí se generan solas.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    | Activa | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `X-Demo` | `yaak` |
    | :material-check-circle: | `X-Request-Id` | `${[ uuid.v4() ]}` |

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/headers' \
      -H 'X-Demo: yaak' \
      -H 'X-Request-Id: ${[ uuid.v4() ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoheaders1.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoheaders1
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoauth001
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Cabeceras personalizadas](http://localhost:8086/4-autenticacion-y-cabeceras/cabeceras-personalizadas/)

      ## Objetivo
      Mostrar cabeceras personalizadas, estáticas y dinámicas.

      ## Qué enseñar
      - `X-Demo` es una cabecera fija.
      - `X-Request-Id` usa `${[ uuid.v4() ]}`, que genera un UUID nuevo en cada envío.
      - httpbin devuelve las cabeceras recibidas: envía dos veces y compara el UUID.
      - Desactiva una cabecera con el checkbox para enseñar que se puede excluir sin borrarla.

      ## Por qué está en la demo
      Las cabeceras de correlación o trazabilidad son habituales y aquí se generan solas.
    headers:
    - enabled: true
      name: X-Demo
      value: yaak
      id: null
    - enabled: true
      name: X-Request-Id
      value: ${[ uuid.v4() ]}
      id: null
    method: GET
    name: Cabeceras personalizadas
    sortPriority: 1.0
    url: ${[ echo_url ]}/headers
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


<small>ID en Yaak: `rq_demoheaders1`</small>
