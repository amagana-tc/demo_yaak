---
tags:
- GET
- 7. Login y token automático
---

# 2. Mi perfil (token automático)

*[7. Login y token automático](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ login_url ]}/auth/me`

## Objetivo
Demostrar que el token se obtiene y se envía solo.

## Qué enseñar
1. Borra el historial de respuestas de "1. Login" (o no la envíes nunca).
2. Envía esta petición: Yaak lanza primero el login, extrae `accessToken` y lo pone en `Authorization: Bearer ...`.
3. La respuesta es el perfil de Emily: el token es válido.
4. Abre "1. Login" y verás que tiene una respuesta nueva que no has enviado tú.
5. Pasa el ratón por `access_token` en la pestaña Auth para ver el token resuelto.

!!! tip "Por qué está en la demo"

    Es el momento clave de la demo: autenticación sin scripts y sin copiar tokens a mano.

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
    curl -X GET '${[ login_url ]}/auth/me'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demologin02.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demologin02
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T08:59:24.746688'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demologin01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [2. Mi perfil (token automático)](http://localhost:8086/7-login-y-token-automatico/2-mi-perfil-token-automatico/)

      ## Objetivo
      Demostrar que el token se obtiene y se envía solo.

      ## Qué enseñar
      1. Borra el historial de respuestas de "1. Login" (o no la envíes nunca).
      2. Envía esta petición: Yaak lanza primero el login, extrae `accessToken` y lo pone en `Authorization: Bearer ...`.
      3. La respuesta es el perfil de Emily: el token es válido.
      4. Abre "1. Login" y verás que tiene una respuesta nueva que no has enviado tú.
      5. Pasa el ratón por `access_token` en la pestaña Auth para ver el token resuelto.

      ## Por qué está en la demo
      Es el momento clave de la demo: autenticación sin scripts y sin copiar tokens a mano.
    headers: []
    method: GET
    name: 2. Mi perfil (token automático)
    sortPriority: 2.0
    url: ${[ login_url ]}/auth/me
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demologin02`</small>
