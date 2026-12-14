---
tags:
- POST
- 5. Funciones y prompt
---

# Prompt: pedir datos al enviar

*[5. Funciones y prompt](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ echo_url ]}/post`

## Objetivo
Mostrar la función `prompt.text`: pedir datos al usuario en el momento de enviar.

## Qué enseñar
- Al pulsar Send, Yaak abre un diálogo pidiendo el nombre (con valor por defecto `Ada`) y la contraseña.
- La contraseña usa `password=true`, así que se escribe oculta.
- httpbin devuelve el body recibido en `json`, donde se ven los valores introducidos.
- Haz clic en la etiqueta `prompt.text` del body para mostrar sus opciones (label, título, valor por defecto, password).

!!! tip "Por qué está en la demo"

    Permite trabajar con datos sensibles o variables (contraseñas, códigos OTP, ids puntuales) sin guardarlos en la colección ni en git.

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
      "nombre": "${[ prompt.text(label='Nombre', title='¿Quién eres?', defaultValue='Ada') ]}",
      "password": "${[ prompt.text(label='Contraseña', title='Introduce la contraseña', password=true) ]}"
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ echo_url ]}/post' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "nombre": "${[ prompt.text(label='"'"'Nombre'"'"', title='"'"'¿Quién eres?'"'"', defaultValue='"'"'Ada'"'"') ]}",
      "password": "${[ prompt.text(label='"'"'Contraseña'"'"', title='"'"'Introduce la contraseña'"'"', password=true) ]}"
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoprompt01.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoprompt01
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demofunc001
    authentication: {}
    authenticationType: null
    body:
      text: |-
        {
          "nombre": "${[ prompt.text(label='Nombre', title='¿Quién eres?', defaultValue='Ada') ]}",
          "password": "${[ prompt.text(label='Contraseña', title='Introduce la contraseña', password=true) ]}"
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [Prompt: pedir datos al enviar](http://localhost:8086/5-funciones-y-prompt/prompt-pedir-datos-al-enviar/)

      ## Objetivo
      Mostrar la función `prompt.text`: pedir datos al usuario en el momento de enviar.

      ## Qué enseñar
      - Al pulsar Send, Yaak abre un diálogo pidiendo el nombre (con valor por defecto `Ada`) y la contraseña.
      - La contraseña usa `password=true`, así que se escribe oculta.
      - httpbin devuelve el body recibido en `json`, donde se ven los valores introducidos.
      - Haz clic en la etiqueta `prompt.text` del body para mostrar sus opciones (label, título, valor por defecto, password).

      ## Por qué está en la demo
      Permite trabajar con datos sensibles o variables (contraseñas, códigos OTP, ids puntuales) sin guardarlos en la colección ni en git.
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
      id: null
    method: POST
    name: 'Prompt: pedir datos al enviar'
    sortPriority: 3.0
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


<small>ID en Yaak: `rq_demoprompt01`</small>
