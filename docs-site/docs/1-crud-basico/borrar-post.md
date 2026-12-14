---
tags:
- DELETE
- 1. CRUD básico
---

# Borrar post

*[1. CRUD básico](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-delete">DELETE</span> `${[ base_url ]}/posts/1`

## Objetivo
Cerrar el CRUD con un DELETE y mostrar el historial de respuestas.

## Qué enseñar
- Envía la petición varias veces y abre el historial de respuestas: Yaak guarda cada una y puedes volver a consultarlas o compararlas.
- La respuesta de un DELETE suele venir vacía; Yaak lo indica claramente.

!!! tip "Por qué está en la demo"

    El historial es muy útil para depurar: puedes comparar respuestas sin repetir la petición.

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
    curl -X DELETE '${[ base_url ]}/posts/1'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demodelete1.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demodelete1
    createdAt: '2026-12-14T10:00:00'
    updatedAt: '2026-12-14T12:24:42.075368'
    workspaceId: wk_demo000001
    folderId: fl_demousers01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Borrar post](http://localhost:8086/1-crud-basico/borrar-post/)

      ## Objetivo
      Cerrar el CRUD con un DELETE y mostrar el historial de respuestas.

      ## Qué enseñar
      - Envía la petición varias veces y abre el historial de respuestas: Yaak guarda cada una y puedes volver a consultarlas o compararlas.
      - La respuesta de un DELETE suele venir vacía; Yaak lo indica claramente.

      ## Por qué está en la demo
      El historial es muy útil para depurar: puedes comparar respuestas sin repetir la petición.
    headers: []
    method: DELETE
    name: Borrar post
    sortPriority: 5.0
    url: ${[ base_url ]}/posts/1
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


<small>ID en Yaak: `rq_demodelete1`</small>
