---
tags:
- POST
- 5. Funciones y prompt
---

# Más funciones (fechas, HMAC, regex, contexto)

*[5. Funciones y prompt](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ echo_url ]}/anything`

## Objetivo
Mostrar funciones de plantilla más avanzadas y que se pueden **anidar** (el resultado de una función como argumento de otra).

## Qué enseñar
Envía y mira `json` en la respuesta de httpbin:
- **Fechas:** `timestamp.format` con formato propio, `timestamp.offset` con expresiones como `+1d` o `-7d` (unidades y, M, d, h, m, s) y combinaciones anidadas (`format(offset(...))`).
- **Seguridad:** `hmac.sha256` firma un texto usando la variable `token` como clave, el caso típico de APIs que exigen firmar peticiones. `hash.sha256` en hexadecimal.
- **Texto:** `regex.match` extrae el dominio de la variable `echo_url` (devuelve el primer grupo de captura). `url.encode` codifica caracteres especiales.
- **Otras peticiones:** `response.header` lee una cabecera de la respuesta de "Listar posts" (la envía sola si no tiene respuesta).
- **Contexto:** `request.name(ctx.request())` devuelve el nombre de esta misma petición; `ctx.environment()` y `ctx.workspace()` los IDs activos. Cambia de entorno y vuelve a enviar para ver cambiar el ID.

!!! tip "Truco"

    Haz clic en cualquier etiqueta para ver sus argumentos y la vista previa del resultado sin enviar la petición.

!!! tip "Por qué está en la demo"

    Cubre lo que en otras herramientas se resuelve con scripts: fechas relativas, firmas, extracción de texto y metadatos.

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
      "fechas": {
        "ahora": "${[ timestamp.format(format='dd/MM/yyyy HH:mm:ss') ]}",
        "manana_iso": "${[ timestamp.offset(expression='+1d') ]}",
        "hace_una_semana": "${[ timestamp.format(date=timestamp.offset(expression='-7d'), format='dd/MM/yyyy') ]}",
        "caduca_en_2h_unix": "${[ timestamp.unix(date=timestamp.offset(expression='+2h')) ]}"
      },
      "seguridad": {
        "firma_hmac_hex": "${[ hmac.sha256(input='POST /anything', encoding='hex', key='abra_calabra') ]}",
        "sha256_hex": "${[ hash.sha256(input='yaak', encoding='hex') ]}"
      },
      "texto": {
        "dominio_extraido_con_regex": "${[ regex.match(regex='https?://([^/]+)', input='https://inloyalty.es/v1/service1') ]}",
        "url_codificada": "${[ url.encode(value='hola mundo & más') ]}"
      },
      "de_otras_peticiones": {
        "content_type_de_listar_posts": "${[ response.header(request='rq_demolist001', header='content-type', behavior='smart') ]}"
      },
      "contexto": {
        "nombre_de_esta_peticion": "${[ request.name(requestId='rq_demofuncs002') ]}",
        "id_entorno_activo": "${[ ctx.environment() ]}",
        "id_workspace": "${[ ctx.workspace() ]}"
      }
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ echo_url ]}/anything' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "fechas": {
        "ahora": "${[ timestamp.format(format='"'"'dd/MM/yyyy HH:mm:ss'"'"') ]}",
        "manana_iso": "${[ timestamp.offset(expression='"'"'+1d'"'"') ]}",
        "hace_una_semana": "${[ timestamp.format(date=timestamp.offset(expression='"'"'-7d'"'"'), format='"'"'dd/MM/yyyy'"'"') ]}",
        "caduca_en_2h_unix": "${[ timestamp.unix(date=timestamp.offset(expression='"'"'+2h'"'"')) ]}"
      },
      "seguridad": {
        "firma_hmac_hex": "${[ hmac.sha256(input='"'"'POST /anything'"'"', encoding='"'"'hex'"'"', key='"'"'abra_calabra'"'"') ]}",
        "sha256_hex": "${[ hash.sha256(input='"'"'yaak'"'"', encoding='"'"'hex'"'"') ]}"
      },
      "texto": {
        "dominio_extraido_con_regex": "${[ regex.match(regex='"'"'https?://([^/]+)'"'"', input='"'"'https://inloyalty.es/v1/service1'"'"') ]}",
        "url_codificada": "${[ url.encode(value='"'"'hola mundo & más'"'"') ]}"
      },
      "de_otras_peticiones": {
        "content_type_de_listar_posts": "${[ response.header(request='"'"'rq_demolist001'"'"', header='"'"'content-type'"'"', behavior='"'"'smart'"'"') ]}"
      },
      "contexto": {
        "nombre_de_esta_peticion": "${[ request.name(requestId='"'"'rq_demofuncs002'"'"') ]}",
        "id_entorno_activo": "${[ ctx.environment() ]}",
        "id_workspace": "${[ ctx.workspace() ]}"
      }
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demofuncs002.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demofuncs002
    createdAt: '2026-12-14T08:59:24.746688'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demofunc001
    authentication: {}
    authenticationType: null
    body:
      text: |-
        {
          "fechas": {
            "ahora": "${[ timestamp.format(format='dd/MM/yyyy HH:mm:ss') ]}",
            "manana_iso": "${[ timestamp.offset(expression='+1d') ]}",
            "hace_una_semana": "${[ timestamp.format(date=timestamp.offset(expression='-7d'), format='dd/MM/yyyy') ]}",
            "caduca_en_2h_unix": "${[ timestamp.unix(date=timestamp.offset(expression='+2h')) ]}"
          },
          "seguridad": {
            "firma_hmac_hex": "${[ hmac.sha256(input='POST /anything', encoding='hex', key='abra_calabra') ]}",
            "sha256_hex": "${[ hash.sha256(input='yaak', encoding='hex') ]}"
          },
          "texto": {
            "dominio_extraido_con_regex": "${[ regex.match(regex='https?://([^/]+)', input='https://inloyalty.es/v1/service1') ]}",
            "url_codificada": "${[ url.encode(value='hola mundo & más') ]}"
          },
          "de_otras_peticiones": {
            "content_type_de_listar_posts": "${[ response.header(request='rq_demolist001', header='content-type', behavior='smart') ]}"
          },
          "contexto": {
            "nombre_de_esta_peticion": "${[ request.name(requestId='rq_demofuncs002') ]}",
            "id_entorno_activo": "${[ ctx.environment() ]}",
            "id_workspace": "${[ ctx.workspace() ]}"
          }
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [Más funciones (fechas, HMAC, regex, contexto)](http://localhost:8086/5-funciones-y-prompt/mas-funciones-fechas-hmac-regex-contexto/)

      ## Objetivo
      Mostrar funciones de plantilla más avanzadas y que se pueden **anidar** (el resultado de una función como argumento de otra).

      ## Qué enseñar
      Envía y mira `json` en la respuesta de httpbin:
      - **Fechas:** `timestamp.format` con formato propio, `timestamp.offset` con expresiones como `+1d` o `-7d` (unidades y, M, d, h, m, s) y combinaciones anidadas (`format(offset(...))`).
      - **Seguridad:** `hmac.sha256` firma un texto usando la variable `token` como clave, el caso típico de APIs que exigen firmar peticiones. `hash.sha256` en hexadecimal.
      - **Texto:** `regex.match` extrae el dominio de la variable `echo_url` (devuelve el primer grupo de captura). `url.encode` codifica caracteres especiales.
      - **Otras peticiones:** `response.header` lee una cabecera de la respuesta de "Listar posts" (la envía sola si no tiene respuesta).
      - **Contexto:** `request.name(ctx.request())` devuelve el nombre de esta misma petición; `ctx.environment()` y `ctx.workspace()` los IDs activos. Cambia de entorno y vuelve a enviar para ver cambiar el ID.

      ## Truco
      Haz clic en cualquier etiqueta para ver sus argumentos y la vista previa del resultado sin enviar la petición.

      ## Por qué está en la demo
      Cubre lo que en otras herramientas se resuelve con scripts: fechas relativas, firmas, extracción de texto y metadatos.
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
      id: null
    method: POST
    name: Más funciones (fechas, HMAC, regex, contexto)
    sortPriority: 2.0
    url: ${[ echo_url ]}/anything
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


<small>ID en Yaak: `rq_demofuncs002`</small>
