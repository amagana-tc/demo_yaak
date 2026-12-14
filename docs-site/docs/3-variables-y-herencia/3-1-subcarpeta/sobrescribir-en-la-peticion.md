---
tags:
- GET
- 3. Variables y herencia
---

# Sobrescribir en la petición

*[3. Variables y herencia](../index.md) › [3.1 Subcarpeta](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/anything`

## Objetivo
Mostrar que la propia petición tiene la última palabra.

## Qué enseñar
- El query param `nivel` está escrito a mano como **Petición**: un valor fijo en la petición no depende de ninguna variable.
- `api_version` usa `${[ api_version ]}` (v2, heredado) para comparar con el valor fijo.
- La cabecera `X-Nivel-Cabecera: petición` sustituye a la de la carpeta porque tiene el mismo nombre.
- La auth está en **No Auth**: anula la Bearer heredada; en la respuesta ya no aparece `Authorization`.
- Cambia la auth a "Inherit" y vuelve a enviar para que reaparezca el token.

!!! tip "Por qué está en la demo"

    Cierra la explicación: Global > Entorno > Carpeta > Subcarpeta > Petición, y cada nivel puede redefinir lo heredado.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    | Activo | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `nivel` | `Petición` |
    | :material-check-circle: | `api_version` | `${[ api_version ]}` |

    #### Cabeceras

    | Activa | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `X-Nivel-Cabecera` | `petición` |

    #### Autenticación

    Sin autenticación


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/anything?nivel=Petición&api_version=${[ api_version ]}' \
      -H 'X-Nivel-Cabecera: petición'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demoherenc3.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoherenc3
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T08:51:02.886234'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demoherenc2
    authentication: {}
    authenticationType: none
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Sobrescribir en la petición](http://localhost:8086/3-variables-y-herencia/3-1-subcarpeta/sobrescribir-en-la-peticion/)

      ## Objetivo
      Mostrar que la propia petición tiene la última palabra.

      ## Qué enseñar
      - El query param `nivel` está escrito a mano como **Petición**: un valor fijo en la petición no depende de ninguna variable.
      - `api_version` usa `${[ api_version ]}` (v2, heredado) para comparar con el valor fijo.
      - La cabecera `X-Nivel-Cabecera: petición` sustituye a la de la carpeta porque tiene el mismo nombre.
      - La auth está en **No Auth**: anula la Bearer heredada; en la respuesta ya no aparece `Authorization`.
      - Cambia la auth a "Inherit" y vuelve a enviar para que reaparezca el token.

      ## Por qué está en la demo
      Cierra la explicación: Global > Entorno > Carpeta > Subcarpeta > Petición, y cada nivel puede redefinir lo heredado.
    headers:
    - enabled: true
      name: X-Nivel-Cabecera
      value: petición
    method: GET
    name: Sobrescribir en la petición
    sortPriority: 2.0
    url: ${[ echo_url ]}/anything
    urlParameters:
    - enabled: true
      name: nivel
      value: Petición
    - enabled: true
      name: api_version
      value: ${[ api_version ]}
    ```


<small>ID en Yaak: `rq_demoherenc3`</small>
