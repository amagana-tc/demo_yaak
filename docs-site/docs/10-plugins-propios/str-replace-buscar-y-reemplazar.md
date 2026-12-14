---
tags:
- POST
- 10. Plugins propios
---

# str.replace: buscar y reemplazar

*[10. Plugins propios](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-post">POST</span> `${[ echo_url ]}/anything`

## Objetivo
Mostrar `str.replace`: reemplazo literal o con expresiones regulares y grupos de captura.

## Qué enseñar
- **Literal:** `foo-bar-baz` pasa a `foo_bar_baz` (reemplaza todas las apariciones).
- **Regex con grupos:** la fecha de hoy en formato `yyyy-MM-dd` (generada con `timestamp.format`) se reordena a `dd/MM/yyyy` usando `$3/$2/$1`.
- **Limpieza:** quita todo lo que no sea letra o espacio de un texto con símbolos.
- **Combinación de plugins:** el resultado de `str.replace` se pasa a `str.transform` para obtener un identificador en kebab-case.
- Al editar la etiqueta, el campo **Regex flags** solo aparece cuando se marca "Treat pattern as regex" (argumento dinámico).

!!! info "Nota técnica"

    Dentro de una cadena de plantilla de Yaak, `\` escapa el carácter siguiente, así que `\d` se convierte en `d`. Por eso los ejemplos usan `[0-9]` en vez de `\d`.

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
      "literal": "${[ str.replace(text='foo-bar-baz', pattern='-', replacement='_') ]}",
      "fecha_original": "${[ timestamp.format(format='yyyy-MM-dd') ]}",
      "fecha_reordenada": "${[ str.replace(text=timestamp.format(format='yyyy-MM-dd'), pattern='([0-9]{4})-([0-9]{2})-([0-9]{2})', replacement='$3/$2/$1', regex='true') ]}",
      "limpio": "${[ str.replace(text='¡Hola, Mundo! (v2.0) #demo', pattern='[^a-zA-Z ]+', replacement='', regex='true') ]}",
      "limpio_y_kebab": "${[ str.transform(text=str.replace(text='¡Hola, Mundo! (v2.0) #demo', pattern='[^a-zA-Z ]+', replacement='', regex='true'), style='kebab-case') ]}"
    }
    ```


=== ":material-console: cURL"

    ```bash
    curl -X POST '${[ echo_url ]}/anything' \
      -H 'Content-Type: application/json' \
      --data-raw '{
      "literal": "${[ str.replace(text='"'"'foo-bar-baz'"'"', pattern='"'"'-'"'"', replacement='"'"'_'"'"') ]}",
      "fecha_original": "${[ timestamp.format(format='"'"'yyyy-MM-dd'"'"') ]}",
      "fecha_reordenada": "${[ str.replace(text=timestamp.format(format='"'"'yyyy-MM-dd'"'"'), pattern='"'"'([0-9]{4})-([0-9]{2})-([0-9]{2})'"'"', replacement='"'"'$3/$2/$1'"'"', regex='"'"'true'"'"') ]}",
      "limpio": "${[ str.replace(text='"'"'¡Hola, Mundo! (v2.0) #demo'"'"', pattern='"'"'[^a-zA-Z ]+'"'"', replacement='"'"''"'"', regex='"'"'true'"'"') ]}",
      "limpio_y_kebab": "${[ str.transform(text=str.replace(text='"'"'¡Hola, Mundo! (v2.0) #demo'"'"', pattern='"'"'[^a-zA-Z ]+'"'"', replacement='"'"''"'"', regex='"'"'true'"'"'), style='"'"'kebab-case'"'"') ]}"
    }'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoplugstr2.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoplugstr2
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T09:20:55.372786'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demoplugin1
    authentication: {}
    authenticationType: null
    body:
      text: |-
        {
          "literal": "${[ str.replace(text='foo-bar-baz', pattern='-', replacement='_') ]}",
          "fecha_original": "${[ timestamp.format(format='yyyy-MM-dd') ]}",
          "fecha_reordenada": "${[ str.replace(text=timestamp.format(format='yyyy-MM-dd'), pattern='([0-9]{4})-([0-9]{2})-([0-9]{2})', replacement='$3/$2/$1', regex='true') ]}",
          "limpio": "${[ str.replace(text='¡Hola, Mundo! (v2.0) #demo', pattern='[^a-zA-Z ]+', replacement='', regex='true') ]}",
          "limpio_y_kebab": "${[ str.transform(text=str.replace(text='¡Hola, Mundo! (v2.0) #demo', pattern='[^a-zA-Z ]+', replacement='', regex='true'), style='kebab-case') ]}"
        }
    bodyType: application/json
    description: |-
      > **Documentación:** [str.replace: buscar y reemplazar](http://localhost:8086/10-plugins-propios/str-replace-buscar-y-reemplazar/)

      ## Objetivo
      Mostrar `str.replace`: reemplazo literal o con expresiones regulares y grupos de captura.

      ## Qué enseñar
      - **Literal:** `foo-bar-baz` pasa a `foo_bar_baz` (reemplaza todas las apariciones).
      - **Regex con grupos:** la fecha de hoy en formato `yyyy-MM-dd` (generada con `timestamp.format`) se reordena a `dd/MM/yyyy` usando `$3/$2/$1`.
      - **Limpieza:** quita todo lo que no sea letra o espacio de un texto con símbolos.
      - **Combinación de plugins:** el resultado de `str.replace` se pasa a `str.transform` para obtener un identificador en kebab-case.
      - Al editar la etiqueta, el campo **Regex flags** solo aparece cuando se marca "Treat pattern as regex" (argumento dinámico).

      ## Nota técnica
      Dentro de una cadena de plantilla de Yaak, `\` escapa el carácter siguiente, así que `\d` se convierte en `d`. Por eso los ejemplos usan `[0-9]` en vez de `\d`.
    headers:
    - enabled: true
      name: Content-Type
      value: application/json
    method: POST
    name: 'str.replace: buscar y reemplazar'
    sortPriority: 2.0
    url: ${[ echo_url ]}/anything
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demoplugstr2`</small>
