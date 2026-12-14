---
tags:
- GET
- 10. Plugins propios
---

# lastpass.field: campos de LastPass

*[10. Plugins propios](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Mostrar `lastpass.field`: leer usuario, contraseña, URL, notas o campos personalizados de una entrada de LastPass localizada por expresión regular.

!!! example "Antes de la demo"

    - Inicia sesión: `lpass login <email>` (en WSL si usas Windows).
    - En las variables de la carpeta, cambia `lastpass_entry` por un patrón que identifique **una sola** entrada (si coincide con varias, el plugin da error en vez de devolver la equivocada).

## Qué enseñar
- `usuario` y `password_sha256`: dos campos de la misma entrada (Field = Username / Password).
- `host_desde_url`: Field = URL con una **regex de post-proceso** (`^[a-z]+://[^/]+`) que se queda solo con el esquema y el host. El host no es secreto, por eso se envía en claro.
- Al editar la etiqueta, "Custom field name" solo aparece si eliges "Custom field…" y "Regex capture group" solo si hay regex (argumentos dinámicos).
- En la práctica se define en una variable de entorno (`KC_ADMIN_PASS = ${[ lastpass.field(...) ]}`) y las peticiones usan la variable.

!!! danger "Seguridad"

    El valor real no se envía a httpbin: la petición manda solo su hash SHA-256 (`hash.sha256` anidado), que prueba que se ha resuelto sin exponerlo. Para ver el valor, haz clic en la etiqueta del plugin y pulsa la vista previa (`previewType: click`, solo se ejecuta bajo demanda).

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `pass_from_lastpass` | `${[ lastpass.field(field='Password', entry='DEMO_SECRET') ]}` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/anything?pass_from_lastpass=${[ lastpass.field(field='"'"'Password'"'"', entry='"'"'DEMO_SECRET'"'"') ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoplugpass.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoplugpass
    createdAt: '2026-12-14T09:20:55.372786'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoplugin1
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [lastpass.field: campos de LastPass](http://localhost:8086/10-plugins-propios/lastpass-field-campos-de-lastpass/)

      ## Objetivo
      Mostrar `lastpass.field`: leer usuario, contraseña, URL, notas o campos personalizados de una entrada de LastPass localizada por expresión regular.

      ## Antes de la demo
      - Inicia sesión: `lpass login <email>` (en WSL si usas Windows).
      - En las variables de la carpeta, cambia `lastpass_entry` por un patrón que identifique **una sola** entrada (si coincide con varias, el plugin da error en vez de devolver la equivocada).

      ## Qué enseñar
      - `usuario` y `password_sha256`: dos campos de la misma entrada (Field = Username / Password).
      - `host_desde_url`: Field = URL con una **regex de post-proceso** (`^[a-z]+://[^/]+`) que se queda solo con el esquema y el host. El host no es secreto, por eso se envía en claro.
      - Al editar la etiqueta, "Custom field name" solo aparece si eliges "Custom field…" y "Regex capture group" solo si hay regex (argumentos dinámicos).
      - En la práctica se define en una variable de entorno (`KC_ADMIN_PASS = ${[ lastpass.field(...) ]}`) y las peticiones usan la variable.

      ## Seguridad
      El valor real no se envía a httpbin: la petición manda solo su hash SHA-256 (`hash.sha256` anidado), que prueba que se ha resuelto sin exponerlo. Para ver el valor, haz clic en la etiqueta del plugin y pulsa la vista previa (`previewType: click`, solo se ejecuta bajo demanda).
    headers: []
    method: GET
    name: 'lastpass.field: campos de LastPass'
    sortPriority: 7.0
    url: ${[ echo_url ]}/anything
    urlParameters:
    - enabled: true
      name: pass_from_lastpass
      value: ${[ lastpass.field(field='Password', entry='DEMO_SECRET') ]}
      id: y2k0dM4DCY
    - enabled: true
      name: ''
      value: ''
      id: GgvibUHJPT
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


<small>ID en Yaak: `rq_demoplugpass`</small>
