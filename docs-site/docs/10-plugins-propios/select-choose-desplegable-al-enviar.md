---
tags:
- GET
- 10. Plugins propios
---

# select.choose: desplegable al enviar

*[10. Plugins propios](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Mostrar `select.choose`: al enviar, Yaak abre un desplegable para elegir un valor de una lista fija. Es un `prompt.text` con opciones cerradas, sin errores al escribir.

## Qué enseñar
1. Envía: aparece el diálogo "Elige el entorno destino" con Desarrollo, Preproducción y Producción.
2. Elige una opción: httpbin devuelve en `args.entorno` el **valor** (`dev`, `pre`, `pro`), no la etiqueta.
3. Vuelve a enviar: con `sticky=true` aparece preseleccionada la última elección.
4. El parámetro `formato` usa otro desplegable con opciones sin etiqueta (`json;xml;csv`), en las que etiqueta y valor coinciden.
5. Si el mismo desplegable se usa varias veces en una petición, solo pregunta una vez.

## Formato de las opciones
`Etiqueta=valor; Etiqueta2=valor2` (separadas por `;`). El valor puede contener `/`, `#`, `:` o `,`.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `entorno` | `${[ select.choose(options='Desarrollo=dev; Preproducción=pre; Producción=pro', label='Entorno', title='Elige el entorno destino', sticky=true) ]}` |
    | :material-check-circle: | `formato` | `${[ select.choose(options='json;xml;csv', label='Formato', title='Formato de salida', default='json') ]}` |

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/anything?entorno=${[ select.choose(options='"'"'Desarrollo=dev; Preproducción=pre; Producción=pro'"'"', label='"'"'Entorno'"'"', title='"'"'Elige el entorno destino'"'"', sticky=true) ]}&formato=${[ select.choose(options='"'"'json;xml;csv'"'"', label='"'"'Formato'"'"', title='"'"'Formato de salida'"'"', default='"'"'json'"'"') ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoplugsel1.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoplugsel1
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T09:20:55.372786'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demoplugin1
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [select.choose: desplegable al enviar](http://localhost:8086/10-plugins-propios/select-choose-desplegable-al-enviar/)

      ## Objetivo
      Mostrar `select.choose`: al enviar, Yaak abre un desplegable para elegir un valor de una lista fija. Es un `prompt.text` con opciones cerradas, sin errores al escribir.

      ## Qué enseñar
      1. Envía: aparece el diálogo "Elige el entorno destino" con Desarrollo, Preproducción y Producción.
      2. Elige una opción: httpbin devuelve en `args.entorno` el **valor** (`dev`, `pre`, `pro`), no la etiqueta.
      3. Vuelve a enviar: con `sticky=true` aparece preseleccionada la última elección.
      4. El parámetro `formato` usa otro desplegable con opciones sin etiqueta (`json;xml;csv`), en las que etiqueta y valor coinciden.
      5. Si el mismo desplegable se usa varias veces en una petición, solo pregunta una vez.

      ## Formato de las opciones
      `Etiqueta=valor; Etiqueta2=valor2` (separadas por `;`). El valor puede contener `/`, `#`, `:` o `,`.
    headers: []
    method: GET
    name: 'select.choose: desplegable al enviar'
    sortPriority: 3.0
    url: ${[ echo_url ]}/anything
    urlParameters:
    - enabled: true
      name: entorno
      value: ${[ select.choose(options='Desarrollo=dev; Preproducción=pre; Producción=pro', label='Entorno', title='Elige el entorno destino', sticky=true) ]}
    - enabled: true
      name: formato
      value: ${[ select.choose(options='json;xml;csv', label='Formato', title='Formato de salida', default='json') ]}
    ```


<small>ID en Yaak: `rq_demoplugsel1`</small>
