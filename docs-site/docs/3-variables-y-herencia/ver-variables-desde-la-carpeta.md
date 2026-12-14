---
tags:
- GET
- 3. Variables y herencia
---

# Ver variables desde la carpeta

*[3. Variables y herencia](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Ver qué valor toma cada variable cuando la petición está en la carpeta 3.

## Qué enseñar
- Envía la petición y mira `args` en la respuesta de httpbin:
  - `nivel` = **Carpeta 3**: la carpeta gana al entorno y a Global.
  - `api_version` = **v2**: la carpeta redefine el `v1` de Global.
  - `var_entorno` viene del entorno activo y `var_global` de Global, porque la carpeta no las redefine.
- Cambia de entorno (Desarrollo/Producción) y vuelve a enviar: solo cambia `var_entorno`; `nivel` sigue siendo "Carpeta 3".
- En `headers` aparecen `Authorization: Bearer mi-token-secreto` y `X-Nivel-Cabecera`, ambos heredados de la carpeta (la petición tiene auth en Inherit y no define cabeceras).

!!! tip "Por qué está en la demo"

    Muestra que la carpeta es un nivel más de configuración: agrupa peticiones que comparten valores sin tocar el entorno global.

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

=== ":material-file-code: YAML (yaak.rq_demoherenc1.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoherenc1
    createdAt: '2026-12-14T08:51:02.886234'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoherenc1
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Ver variables desde la carpeta](http://localhost:8086/3-variables-y-herencia/ver-variables-desde-la-carpeta/)

      ## Objetivo
      Ver qué valor toma cada variable cuando la petición está en la carpeta 3.

      ## Qué enseñar
      - Envía la petición y mira `args` en la respuesta de httpbin:
        - `nivel` = **Carpeta 3**: la carpeta gana al entorno y a Global.
        - `api_version` = **v2**: la carpeta redefine el `v1` de Global.
        - `var_entorno` viene del entorno activo y `var_global` de Global, porque la carpeta no las redefine.
      - Cambia de entorno (Desarrollo/Producción) y vuelve a enviar: solo cambia `var_entorno`; `nivel` sigue siendo "Carpeta 3".
      - En `headers` aparecen `Authorization: Bearer mi-token-secreto` y `X-Nivel-Cabecera`, ambos heredados de la carpeta (la petición tiene auth en Inherit y no define cabeceras).

      ## Por qué está en la demo
      Muestra que la carpeta es un nivel más de configuración: agrupa peticiones que comparten valores sin tocar el entorno global.
    headers: []
    method: GET
    name: Ver variables desde la carpeta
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


<small>ID en Yaak: `rq_demoherenc1`</small>
