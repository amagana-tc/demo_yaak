---
tags:
- GET
- 7. Login y token automático
---

# 3. Productos (reutiliza el token)

*[7. Login y token automático](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ login_url ]}/auth/products`

## Objetivo
Mostrar que el token se reutiliza y no se pide uno nuevo en cada petición.

## Qué enseñar
- Envíala después de "2. Mi perfil": usa el mismo token, sin nuevo login (mira que "1. Login" no tiene respuestas nuevas).
- El login solo se repetirá cuando su última respuesta tenga más de 1800 s (TTL configurado en la variable).
- Cambia el TTL a `10` en la variable `access_token`, espera 10 segundos y envía: ahora sí se hace login de nuevo.

!!! tip "Por qué está en la demo"

    Enseña el control de caducidad (`behavior='ttl'`), que evita tokens caducados sin repetir el login en cada envío.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `limit` | `3` |
    | :material-check-circle: | `select` | `title,price` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ login_url ]}/auth/products?limit=3&select=title,price'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demologin03.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demologin03
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T08:59:24.746688'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demologin01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [3. Productos (reutiliza el token)](http://localhost:8086/7-login-y-token-automatico/3-productos-reutiliza-el-token/)

      ## Objetivo
      Mostrar que el token se reutiliza y no se pide uno nuevo en cada petición.

      ## Qué enseñar
      - Envíala después de "2. Mi perfil": usa el mismo token, sin nuevo login (mira que "1. Login" no tiene respuestas nuevas).
      - El login solo se repetirá cuando su última respuesta tenga más de 1800 s (TTL configurado en la variable).
      - Cambia el TTL a `10` en la variable `access_token`, espera 10 segundos y envía: ahora sí se hace login de nuevo.

      ## Por qué está en la demo
      Enseña el control de caducidad (`behavior='ttl'`), que evita tokens caducados sin repetir el login en cada envío.
    headers: []
    method: GET
    name: 3. Productos (reutiliza el token)
    sortPriority: 3.0
    url: ${[ login_url ]}/auth/products
    urlParameters:
    - enabled: true
      name: limit
      value: '3'
    - enabled: true
      name: select
      value: title,price
    ```


<small>ID en Yaak: `rq_demologin03`</small>
