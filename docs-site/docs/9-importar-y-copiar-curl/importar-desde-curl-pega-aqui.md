---
tags:
- GET
- 9. Importar y copiar cURL
---

# Importar desde cURL (pega aquí)

*[9. Importar y copiar cURL](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Convertir un comando cURL en una petición de Yaak pegándolo en la barra de URL.

## Qué enseñar
1. Copia este comando:

```
curl -X POST 'https://httpbin.org/anything?origen=curl' -H 'Content-Type: application/json' -H 'X-Demo: importado-desde-curl' -d '{"importado": true, "herramienta": "curl"}'
```

2. Selecciona toda la URL de esta petición y pega: Yaak la sustituye por el método POST, la URL con el query param, las dos cabeceras y el body JSON del comando.
3. Revisa las pestañas Params, Headers y Body para enseñar que todo se ha separado correctamente.
4. Envía: httpbin devuelve lo recibido.
5. Variante: copia el comando sin estar en Yaak y vuelve a la ventana; aparece el botón para importarlo como petición nueva.

Truco: en Chrome/Firefox, DevTools > Network > clic derecho en una petición > Copy as cURL, y pégalo aquí.

!!! tip "Por qué está en la demo"

    Reproducir en Yaak una petición de la documentación o del navegador lleva segundos.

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
    curl -X GET '${[ echo_url ]}/anything'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_democurl001.yaml)"

    ````yaml
    type: http_request
    model: http_request
    id: rq_democurl001
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T08:59:24.746688'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_democurl001
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Importar desde cURL (pega aquí)](http://localhost:8086/9-importar-y-copiar-curl/importar-desde-curl-pega-aqui/)

      ## Objetivo
      Convertir un comando cURL en una petición de Yaak pegándolo en la barra de URL.

      ## Qué enseñar
      1. Copia este comando:

      ```
      curl -X POST 'https://httpbin.org/anything?origen=curl' -H 'Content-Type: application/json' -H 'X-Demo: importado-desde-curl' -d '{"importado": true, "herramienta": "curl"}'
      ```

      2. Selecciona toda la URL de esta petición y pega: Yaak la sustituye por el método POST, la URL con el query param, las dos cabeceras y el body JSON del comando.
      3. Revisa las pestañas Params, Headers y Body para enseñar que todo se ha separado correctamente.
      4. Envía: httpbin devuelve lo recibido.
      5. Variante: copia el comando sin estar en Yaak y vuelve a la ventana; aparece el botón para importarlo como petición nueva.

      Truco: en Chrome/Firefox, DevTools > Network > clic derecho en una petición > Copy as cURL, y pégalo aquí.

      ## Por qué está en la demo
      Reproducir en Yaak una petición de la documentación o del navegador lleva segundos.
    headers: []
    method: GET
    name: Importar desde cURL (pega aquí)
    sortPriority: 1.0
    url: ${[ echo_url ]}/anything
    urlParameters: []
    ````


<small>ID en Yaak: `rq_democurl001`</small>
