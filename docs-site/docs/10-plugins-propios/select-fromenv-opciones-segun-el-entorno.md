---
tags:
- GET
- 10. Plugins propios
---

# select.fromEnv: opciones según el entorno

*[10. Plugins propios](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Mostrar `select.fromEnv`: las opciones del desplegable salen de una variable de entorno, así que cada entorno puede ofrecer una lista distinta sin tocar la petición.

## Qué enseñar
1. Con el entorno **Desarrollo** activo, envía: el desplegable ofrece Irlanda y París.
2. Cambia a **Producción** y envía: ahora ofrece Irlanda y Fráncfort.
3. Abre los entornos y enseña la variable `regiones_aws`: cambiar la lista ahí cambia el desplegable sin editar ninguna petición.

!!! tip "Por qué está en la demo"

    Combina el plugin con la herencia de variables del bloque 3: la lista se mantiene en un solo sitio por entorno.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `region` | `${[ select.fromEnv(var='regiones_aws', label='Región', title='Elige la región de AWS', sticky=true) ]}` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/anything?region=${[ select.fromEnv(var='"'"'regiones_aws'"'"', label='"'"'Región'"'"', title='"'"'Elige la región de AWS'"'"', sticky=true) ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoplugsel2.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoplugsel2
    createdAt: '2026-12-14T09:20:55.372786'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demoplugin1
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [select.fromEnv: opciones según el entorno](http://localhost:8086/10-plugins-propios/select-fromenv-opciones-segun-el-entorno/)

      ## Objetivo
      Mostrar `select.fromEnv`: las opciones del desplegable salen de una variable de entorno, así que cada entorno puede ofrecer una lista distinta sin tocar la petición.

      ## Qué enseñar
      1. Con el entorno **Desarrollo** activo, envía: el desplegable ofrece Irlanda y París.
      2. Cambia a **Producción** y envía: ahora ofrece Irlanda y Fráncfort.
      3. Abre los entornos y enseña la variable `regiones_aws`: cambiar la lista ahí cambia el desplegable sin editar ninguna petición.

      ## Por qué está en la demo
      Combina el plugin con la herencia de variables del bloque 3: la lista se mantiene en un solo sitio por entorno.
    headers: []
    method: GET
    name: 'select.fromEnv: opciones según el entorno'
    sortPriority: 4.0
    url: ${[ echo_url ]}/anything
    urlParameters:
    - enabled: true
      name: region
      value: ${[ select.fromEnv(var='regiones_aws', label='Región', title='Elige la región de AWS', sticky=true) ]}
      id: 7skKcnnkwb
    - enabled: true
      name: ''
      value: ''
      id: NavyrDHHxv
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


<small>ID en Yaak: `rq_demoplugsel2`</small>
