---
tags:
- GET
- 2. Formatos y respuestas
---

# Respuesta lenta (2s)

*[2. Formatos y respuestas](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/delay/2`

## Objetivo
Mostrar el comportamiento de Yaak ante una respuesta lenta.

!!! question "Por qué existe"

    En una demo las APIs responden en milisegundos y no se aprecia qué ocurre mientras se espera. `httpbin.org/delay/2` tarda 2 segundos a propósito para que dé tiempo a enseñarlo.

## Qué enseñar
- El indicador de carga mientras la petición está en curso.
- Cancelar la petición antes de que termine (útil con APIs lentas o colgadas).
- El tiempo de respuesta: unos 2 s frente a los ~100 ms del resto, lo que da pie a hablar de rendimiento.
- Que la interfaz no se bloquea: mientras espera puedes seguir navegando y editando otras peticiones.

!!! example "Extra"

    - Cambia el número de la URL (`/delay/5`) para alargar la espera. El máximo de httpbin es 10 s.
    - Si pones un valor mayor que el timeout configurado (Workspace Settings > Request timeout), enseñas cómo Yaak gestiona un timeout.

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
    curl -X GET '${[ echo_url ]}/delay/2'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demodelay001.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demodelay001
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoother01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Respuesta lenta (2s)](http://localhost:8086/2-formatos-y-respuestas/respuesta-lenta-2s/)

      ## Objetivo
      Mostrar el comportamiento de Yaak ante una respuesta lenta.

      ## Por qué existe
      En una demo las APIs responden en milisegundos y no se aprecia qué ocurre mientras se espera. `httpbin.org/delay/2` tarda 2 segundos a propósito para que dé tiempo a enseñarlo.

      ## Qué enseñar
      - El indicador de carga mientras la petición está en curso.
      - Cancelar la petición antes de que termine (útil con APIs lentas o colgadas).
      - El tiempo de respuesta: unos 2 s frente a los ~100 ms del resto, lo que da pie a hablar de rendimiento.
      - Que la interfaz no se bloquea: mientras espera puedes seguir navegando y editando otras peticiones.

      ## Extra
      - Cambia el número de la URL (`/delay/5`) para alargar la espera. El máximo de httpbin es 10 s.
      - Si pones un valor mayor que el timeout configurado (Workspace Settings > Request timeout), enseñas cómo Yaak gestiona un timeout.
    headers: []
    method: GET
    name: Respuesta lenta (2s)
    sortPriority: 3.0
    url: ${[ echo_url ]}/delay/2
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


<small>ID en Yaak: `rq_demodelay001`</small>
