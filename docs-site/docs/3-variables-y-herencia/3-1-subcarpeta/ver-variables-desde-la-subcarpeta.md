---
tags:
- GET
- 3. Variables y herencia
---

# Ver variables desde la subcarpeta

*[3. Variables y herencia](../index.md) › [3.1 Subcarpeta](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Ver cómo una subcarpeta redefine una variable de su carpeta padre.

## Qué enseñar
- Compara con "Ver variables desde la carpeta":
  - `nivel` = **Subcarpeta 3.1**: la subcarpeta gana a la carpeta.
  - `var_carpeta` y `api_version` = v2 se heredan de la carpeta 3.
  - `var_entorno` y `var_global` siguen viniendo del entorno y de Global.
- La auth Bearer y `X-Nivel-Cabecera` también llegan heredadas de la carpeta 3, dos niveles por encima.

!!! tip "Por qué está en la demo"

    Demuestra que la herencia es en cadena: cada nivel solo redefine lo que necesita y el resto lo recibe de arriba.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `nivel` | `${[ nivel ]}` |
    | :material-check-circle: | `var_global` | `${[ var_global ]}` |
    | :material-check-circle: | `var_entorno` | `${[ var_entorno ]}` |
    | :material-check-circle: | `var_carpeta` | `${[ var_carpeta ]}` |
    | :material-check-circle: | `api_version` | `${[ api_version ]}` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/anything?nivel=${[ nivel ]}&var_global=${[ var_global ]}&var_entorno=${[ var_entorno ]}&var_carpeta=${[ var_carpeta ]}&api_version=${[ api_version ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoherenc2.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoherenc2
    createdAt: '2026-12-14T08:51:02.886234'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoherenc2
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Ver variables desde la subcarpeta](http://localhost:8086/3-variables-y-herencia/3-1-subcarpeta/ver-variables-desde-la-subcarpeta/)

      ## Objetivo
      Ver cómo una subcarpeta redefine una variable de su carpeta padre.

      ## Qué enseñar
      - Compara con "Ver variables desde la carpeta":
        - `nivel` = **Subcarpeta 3.1**: la subcarpeta gana a la carpeta.
        - `var_carpeta` y `api_version` = v2 se heredan de la carpeta 3.
        - `var_entorno` y `var_global` siguen viniendo del entorno y de Global.
      - La auth Bearer y `X-Nivel-Cabecera` también llegan heredadas de la carpeta 3, dos niveles por encima.

      ## Por qué está en la demo
      Demuestra que la herencia es en cadena: cada nivel solo redefine lo que necesita y el resto lo recibe de arriba.
    headers: []
    method: GET
    name: Ver variables desde la subcarpeta
    sortPriority: 1.0
    url: ${[ echo_url ]}/anything
    urlParameters:
    - enabled: true
      name: nivel
      value: ${[ nivel ]}
      id: null
    - enabled: true
      name: var_global
      value: ${[ var_global ]}
      id: null
    - enabled: true
      name: var_entorno
      value: ${[ var_entorno ]}
      id: null
    - enabled: true
      name: var_carpeta
      value: ${[ var_carpeta ]}
      id: null
    - enabled: true
      name: api_version
      value: ${[ api_version ]}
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


<small>ID en Yaak: `rq_demoherenc2`</small>
