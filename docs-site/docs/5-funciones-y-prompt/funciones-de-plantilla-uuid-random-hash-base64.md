---
tags:
- POST
- 5. Funciones y prompt
---

# Funciones de plantilla (uuid, random, hash, base64...)

*[5. Funciones y prompt](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ echo_url ]}/post`

## Objetivo
Mostrar el catálogo de funciones de plantilla.

## Qué enseñar
- El body usa `uuid.v4()`, `timestamp.unix()`, `timestamp.iso8601()`, `random.range()`, `hash.sha256()` y `base64.encode()`.
- Envía varias veces: los valores cambian en cada envío (salvo el hash y el base64, que dependen solo de su entrada).
- Escribe `${[` en cualquier campo (o pulsa Ctrl+Espacio) para ver el autocompletado con todas las funciones y variables.
- Haz clic en una etiqueta para editar sus argumentos con vista previa del resultado.

!!! tip "Por qué está en la demo"

    Las funciones evitan generar datos de prueba a mano y se pueden ampliar con plugins.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    | Activa | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `Content-Type` | `application/json` |

    #### Autenticación

    Heredada de la carpeta o del workspace

    #### Body

    Tipo: `application/json`

    ```json
    {
      "uuid": "${[ uuid.v4() ]}",
      "timestamp_unix": "${[ timestamp.unix() ]}",
      "fecha_iso": "${[ timestamp.iso8601() ]}",
      "aleatorio": "${[ random.range(min='1', max='100') ]}",
      "sha256": "${[ hash.sha256(input='yaak') ]}",
      "base64": "${[ base64.encode(encoding='base64', value='prueba') ]}"  
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ echo_url ]}/post' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "uuid": "${[ uuid.v4() ]}",
      "timestamp_unix": "${[ timestamp.unix() ]}",
      "fecha_iso": "${[ timestamp.iso8601() ]}",
      "aleatorio": "${[ random.range(min='"'"'1'"'"', max='"'"'100'"'"') ]}",
      "sha256": "${[ hash.sha256(input='"'"'yaak'"'"') ]}",
      "base64": "${[ base64.encode(encoding='"'"'base64'"'"', value='"'"'prueba'"'"') ]}"  
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demofuncs001.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demofuncs001
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demofunc001
    authentication: {}
    authenticationType: null
    body:
      text: "{\n  \"uuid\": \"${[ uuid.v4() ]}\",\n  \"timestamp_unix\": \"${[ timestamp.unix() ]}\",\n  \"fecha_iso\": \"${[ timestamp.iso8601() ]}\",\n  \"aleatorio\": \"${[ random.range(min='1', max='100') ]}\",\n  \"sha256\": \"${[ hash.sha256(input='yaak') ]}\",\n  \"base64\": \"${[ base64.encode(encoding='base64', value='prueba') ]}\"  \n}"
    bodyType: application/json
    description: |-
      > **Documentación:** [Funciones de plantilla (uuid, random, hash, base64...)](http://localhost:8086/5-funciones-y-prompt/funciones-de-plantilla-uuid-random-hash-base64/)

      ## Objetivo
      Mostrar el catálogo de funciones de plantilla.

      ## Qué enseñar
      - El body usa `uuid.v4()`, `timestamp.unix()`, `timestamp.iso8601()`, `random.range()`, `hash.sha256()` y `base64.encode()`.
      - Envía varias veces: los valores cambian en cada envío (salvo el hash y el base64, que dependen solo de su entrada).
      - Escribe `${[` en cualquier campo (o pulsa Ctrl+Espacio) para ver el autocompletado con todas las funciones y variables.
      - Haz clic en una etiqueta para editar sus argumentos con vista previa del resultado.

      ## Por qué está en la demo
      Las funciones evitan generar datos de prueba a mano y se pueden ampliar con plugins.
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
      id: null
    method: POST
    name: Funciones de plantilla (uuid, random, hash, base64...)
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


<small>ID en Yaak: `rq_demofuncs001`</small>
