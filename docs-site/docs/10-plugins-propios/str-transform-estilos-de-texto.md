---
tags:
- POST
- 10. Plugins propios
---

# str.transform: estilos de texto

*[10. Plugins propios](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ echo_url ]}/anything`

## Objetivo
Mostrar `str.transform`, que convierte un texto a distintos estilos de nomenclatura.

## Qué enseñar
- Envía y mira `json` en la respuesta: el mismo texto (`texto_demo` = "Mi Primer Texto de Demo") en camelCase, snake_case, kebab-case, PascalCase, SCREAMING_SNAKE, Title Case y dot.case.
- `slug` elimina tildes y eñes: "Canción del Ñandú Pingüino" pasa a `cancion-del-nandu-pinguino`.
- Haz clic en una etiqueta: el desplegable **Style** muestra los 23 estilos con un ejemplo de cada uno y la vista previa se actualiza en directo (`previewType: live`).
- El texto de entrada puede ser una variable (`text=texto_demo`), así que sirve para derivar identificadores de otros valores.

!!! example "Casos de uso"

    Generar nombres de recursos, claves o slugs coherentes a partir de un único valor.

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
      "original": "${[ texto_demo ]}",
      "camelCase": "${[ str.transform(text=texto_demo, style='camelCase') ]}",
      "snake_case": "${[ str.transform(text=texto_demo, style='snake_case') ]}",
      "kebab-case": "${[ str.transform(text=texto_demo, style='kebab-case') ]}",
      "PascalCase": "${[ str.transform(text=texto_demo, style='PascalCase') ]}",
      "SCREAMING_SNAKE": "${[ str.transform(text=texto_demo, style='SCREAMING_SNAKE') ]}",
      "Title Case": "${[ str.transform(text=texto_demo, style='Title Case') ]}",
      "dot.case": "${[ str.transform(text=texto_demo, style='dot.case') ]}",
      "slug_con_acentos": "${[ str.transform(text=texto_acentos, style='slug') ]}"
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ echo_url ]}/anything' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "original": "${[ texto_demo ]}",
      "camelCase": "${[ str.transform(text=texto_demo, style='"'"'camelCase'"'"') ]}",
      "snake_case": "${[ str.transform(text=texto_demo, style='"'"'snake_case'"'"') ]}",
      "kebab-case": "${[ str.transform(text=texto_demo, style='"'"'kebab-case'"'"') ]}",
      "PascalCase": "${[ str.transform(text=texto_demo, style='"'"'PascalCase'"'"') ]}",
      "SCREAMING_SNAKE": "${[ str.transform(text=texto_demo, style='"'"'SCREAMING_SNAKE'"'"') ]}",
      "Title Case": "${[ str.transform(text=texto_demo, style='"'"'Title Case'"'"') ]}",
      "dot.case": "${[ str.transform(text=texto_demo, style='"'"'dot.case'"'"') ]}",
      "slug_con_acentos": "${[ str.transform(text=texto_acentos, style='"'"'slug'"'"') ]}"
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoplugstr1.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoplugstr1
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T09:20:55.372786'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demoplugin1
    authentication: {}
    authenticationType: null
    body:
      text: |-
        {
          "original": "${[ texto_demo ]}",
          "camelCase": "${[ str.transform(text=texto_demo, style='camelCase') ]}",
          "snake_case": "${[ str.transform(text=texto_demo, style='snake_case') ]}",
          "kebab-case": "${[ str.transform(text=texto_demo, style='kebab-case') ]}",
          "PascalCase": "${[ str.transform(text=texto_demo, style='PascalCase') ]}",
          "SCREAMING_SNAKE": "${[ str.transform(text=texto_demo, style='SCREAMING_SNAKE') ]}",
          "Title Case": "${[ str.transform(text=texto_demo, style='Title Case') ]}",
          "dot.case": "${[ str.transform(text=texto_demo, style='dot.case') ]}",
          "slug_con_acentos": "${[ str.transform(text=texto_acentos, style='slug') ]}"
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [str.transform: estilos de texto](http://localhost:8086/10-plugins-propios/str-transform-estilos-de-texto/)

      ## Objetivo
      Mostrar `str.transform`, que convierte un texto a distintos estilos de nomenclatura.

      ## Qué enseñar
      - Envía y mira `json` en la respuesta: el mismo texto (`texto_demo` = "Mi Primer Texto de Demo") en camelCase, snake_case, kebab-case, PascalCase, SCREAMING_SNAKE, Title Case y dot.case.
      - `slug` elimina tildes y eñes: "Canción del Ñandú Pingüino" pasa a `cancion-del-nandu-pinguino`.
      - Haz clic en una etiqueta: el desplegable **Style** muestra los 23 estilos con un ejemplo de cada uno y la vista previa se actualiza en directo (`previewType: live`).
      - El texto de entrada puede ser una variable (`text=texto_demo`), así que sirve para derivar identificadores de otros valores.

      ## Casos de uso
      Generar nombres de recursos, claves o slugs coherentes a partir de un único valor.
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
    method: POST
    name: 'str.transform: estilos de texto'
    sortPriority: 1.0
    url: ${[ echo_url ]}/anything
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demoplugstr1`</small>
