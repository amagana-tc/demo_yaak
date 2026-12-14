---
tags:
- GET
- 1. CRUD básico
---

# Obtener un post (path param)

*[1. CRUD básico](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ base_url ]}/posts/:id`

## Objetivo
Mostrar los path params.

## Qué enseñar
- La URL contiene `:id`. Yaak lo detecta y lo muestra como un parámetro editable en la pestaña de params, separado de los query params.
- Cambia el valor de `id` (1, 2, 50...) y envía: la URL final se construye automáticamente.

!!! tip "Por qué está en la demo"

    Evita editar la URL a mano y deja claro qué partes de la ruta son variables.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `:id` | `1` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ base_url ]}/posts/1'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoget0001.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoget0001
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demousers01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Obtener un post (path param)](http://localhost:8086/1-crud-basico/obtener-un-post-path-param/)

      ## Objetivo
      Mostrar los path params.

      ## Qué enseñar
      - La URL contiene `:id`. Yaak lo detecta y lo muestra como un parámetro editable en la pestaña de params, separado de los query params.
      - Cambia el valor de `id` (1, 2, 50...) y envía: la URL final se construye automáticamente.

      ## Por qué está en la demo
      Evita editar la URL a mano y deja claro qué partes de la ruta son variables.
    headers: []
    method: GET
    name: Obtener un post (path param)
    sortPriority: 2.0
    url: ${[ base_url ]}/posts/:id
    urlParameters:
    - enabled: true
      name: :id
      value: '1'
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


<small>ID en Yaak: `rq_demoget0001`</small>
