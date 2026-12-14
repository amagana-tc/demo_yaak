---
tags:
- GET
- 10. Plugins propios
---

# aws.parameter: AWS Parameter Store

*[10. Plugins propios](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Mostrar `aws.parameter`: leer un parámetro de AWS SSM Parameter Store (también `SecureString`, que se descifra) y, si su valor es JSON, extraer una clave.

!!! example "Antes de la demo"

    - Sesión SSO activa e IAM con `ssm:GetParameter`.
    - En las variables de la carpeta, cambia `aws_parameter_name`, `aws_parameter_key`, `aws_region` y `aws_profile` por un parámetro real.

## Qué enseñar
- `parametro_completo_sha256`: el parámetro entero (sin `key`).
- `clave_json_sha256`: solo una clave del JSON del parámetro (con `key`), con la misma sintaxis de rutas que `aws.secret`.
- `region` permite consultar otra región sin cambiar el perfil.

!!! danger "Seguridad"

    El valor real no se envía a httpbin: la petición manda solo su hash SHA-256 (`hash.sha256` anidado), que prueba que se ha resuelto sin exponerlo. Para ver el valor, haz clic en la etiqueta del plugin y pulsa la vista previa (`previewType: click`, solo se ejecuta bajo demanda).

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `from_parameter_sgt` | `${[ aws.parameter(parameter='/config/application_aws/RPB_c4Xv8BgZY/otps', key='.services[1].path', profile='lsp2des') ]}` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/anything?from_parameter_sgt=${[ aws.parameter(parameter='"'"'/config/application_aws/RPB_c4Xv8BgZY/otps'"'"', key='"'"'.services[1].path'"'"', profile='"'"'lsp2des'"'"') ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoplugaws2.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoplugaws2
    createdAt: '2026-12-14T09:20:55.372786'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoplugin1
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [aws.parameter: AWS Parameter Store](http://localhost:8086/10-plugins-propios/aws-parameter-aws-parameter-store/)

      ## Objetivo
      Mostrar `aws.parameter`: leer un parámetro de AWS SSM Parameter Store (también `SecureString`, que se descifra) y, si su valor es JSON, extraer una clave.

      ## Antes de la demo
      - Sesión SSO activa e IAM con `ssm:GetParameter`.
      - En las variables de la carpeta, cambia `aws_parameter_name`, `aws_parameter_key`, `aws_region` y `aws_profile` por un parámetro real.

      ## Qué enseñar
      - `parametro_completo_sha256`: el parámetro entero (sin `key`).
      - `clave_json_sha256`: solo una clave del JSON del parámetro (con `key`), con la misma sintaxis de rutas que `aws.secret`.
      - `region` permite consultar otra región sin cambiar el perfil.

      ## Seguridad
      El valor real no se envía a httpbin: la petición manda solo su hash SHA-256 (`hash.sha256` anidado), que prueba que se ha resuelto sin exponerlo. Para ver el valor, haz clic en la etiqueta del plugin y pulsa la vista previa (`previewType: click`, solo se ejecuta bajo demanda).
    headers: []
    method: GET
    name: 'aws.parameter: AWS Parameter Store'
    sortPriority: 6.0
    url: ${[ echo_url ]}/anything
    urlParameters:
    - enabled: true
      name: from_parameter_sgt
      value: ${[ aws.parameter(parameter='/config/application_aws/RPB_c4Xv8BgZY/otps', key='.services[1].path', profile='lsp2des') ]}
      id: V7nBFTP3EJ
    - enabled: true
      name: ''
      value: ''
      id: FAz36dKkni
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


<small>ID en Yaak: `rq_demoplugaws2`</small>
