---
tags:
- GET
- 10. Plugins propios
---

# aws.secret: AWS Secrets Manager

*[10. Plugins propios](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Mostrar `aws.secret`: obtener una clave de un secreto JSON de AWS Secrets Manager en el momento de enviar, sin copiarla a Yaak.

!!! example "Antes de la demo"

    - Inicia sesión: `aws sso login --profile <perfil>` (en WSL si usas Windows).
    - En las variables de la carpeta, cambia `aws_profile`, `aws_secret_name` y `aws_secret_key` por un secreto real.

## Qué enseñar
- La etiqueta usa variables: `aws.secret(secret=aws_secret_name, key=aws_secret_key, profile=aws_profile)`, así el mismo secreto puede variar por entorno.
- El campo **key** admite rutas: `db.password`, `hosts[0]`, claves con puntos (`clients.admincli.secret`) o `['clave.rara']`.
- Si la clave no existe, el error indica qué claves hay disponibles en ese nivel.
- Si la sesión SSO ha caducado, el error indica el comando exacto para renovarla.

!!! danger "Seguridad"

    El valor real no se envía a httpbin: la petición manda solo su hash SHA-256 (`hash.sha256` anidado), que prueba que se ha resuelto sin exponerlo. Para ver el valor, haz clic en la etiqueta del plugin y pulsa la vista previa (`previewType: click`, solo se ejecuta bajo demanda).

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `from_secret_manager` | `${[ aws.secret(secret='keycloak/lsp2-repsol', distro='', key='clients.admincli.secret', profile='lsp2des') ]}` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/anything?from_secret_manager=${[ aws.secret(secret='"'"'keycloak/lsp2-repsol'"'"', distro='"'"''"'"', key='"'"'clients.admincli.secret'"'"', profile='"'"'lsp2des'"'"') ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoplugaws1.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoplugaws1
    createdAt: '2026-12-14T09:20:55.372786'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoplugin1
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [aws.secret: AWS Secrets Manager](http://localhost:8086/10-plugins-propios/aws-secret-aws-secrets-manager/)

      ## Objetivo
      Mostrar `aws.secret`: obtener una clave de un secreto JSON de AWS Secrets Manager en el momento de enviar, sin copiarla a Yaak.

      ## Antes de la demo
      - Inicia sesión: `aws sso login --profile <perfil>` (en WSL si usas Windows).
      - En las variables de la carpeta, cambia `aws_profile`, `aws_secret_name` y `aws_secret_key` por un secreto real.

      ## Qué enseñar
      - La etiqueta usa variables: `aws.secret(secret=aws_secret_name, key=aws_secret_key, profile=aws_profile)`, así el mismo secreto puede variar por entorno.
      - El campo **key** admite rutas: `db.password`, `hosts[0]`, claves con puntos (`clients.admincli.secret`) o `['clave.rara']`.
      - Si la clave no existe, el error indica qué claves hay disponibles en ese nivel.
      - Si la sesión SSO ha caducado, el error indica el comando exacto para renovarla.

      ## Seguridad
      El valor real no se envía a httpbin: la petición manda solo su hash SHA-256 (`hash.sha256` anidado), que prueba que se ha resuelto sin exponerlo. Para ver el valor, haz clic en la etiqueta del plugin y pulsa la vista previa (`previewType: click`, solo se ejecuta bajo demanda).
    headers: []
    method: GET
    name: 'aws.secret: AWS Secrets Manager'
    sortPriority: 5.0
    url: ${[ echo_url ]}/anything
    urlParameters:
    - enabled: true
      name: from_secret_manager
      value: ${[ aws.secret(secret='keycloak/lsp2-repsol', distro='', key='clients.admincli.secret', profile='lsp2des') ]}
      id: tBhTFS6QDQ
    - enabled: true
      name: ''
      value: ''
      id: rPe4WCtmIk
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


<small>ID en Yaak: `rq_demoplugaws1`</small>
