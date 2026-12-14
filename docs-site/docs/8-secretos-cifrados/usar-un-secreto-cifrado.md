---
tags:
- GET
- 8. Secretos cifrados
---

# Usar un secreto cifrado

*[8. Secretos cifrados](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `${[ echo_url ]}/headers`

## Objetivo
Ver el antes y el después de cifrar un valor.

## Qué enseñar
1. **Antes:** abre `yaak.ev_demodev0001.yaml` (entorno Desarrollo) en un editor o con `git diff`: `secreto` se ve en claro (`palabra_secreta_desa`).
2. Envía esta petición: httpbin devuelve la cabecera `X-Secreto` con el valor.
3. **Cifrar:** edita el entorno Desarrollo y convierte el valor de `secreto` en un valor cifrado (opción de cifrar del campo, o escribiendo `secure` con Ctrl+Espacio).
4. **Después:** vuelve a abrir el YAML: el valor es ahora un texto cifrado ilegible.
5. Envía de nuevo: la petición sigue funcionando igual, porque Yaak descifra el valor al enviar.
6. Muestra dónde está la clave del workspace: Workspace Settings > Encryption.

!!! tip "Por qué está en la demo"

    Responde a la pregunta típica: "si guardo la colección en git, ¿se suben las contraseñas?". Con el cifrado, no.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    | Activa | Nombre | Valor |
    |---|---|---|
    | :material-check-circle: | `X-Secreto` | `${[ secreto ]}` |

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET '${[ echo_url ]}/headers' \
      -H 'X-Secreto: ${[ secreto ]}'
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demosecur01.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demosecur01
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T08:59:24.746688'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demosecur01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Usar un secreto cifrado](http://localhost:8086/8-secretos-cifrados/usar-un-secreto-cifrado/)

      ## Objetivo
      Ver el antes y el después de cifrar un valor.

      ## Qué enseñar
      1. **Antes:** abre `yaak.ev_demodev0001.yaml` (entorno Desarrollo) en un editor o con `git diff`: `secreto` se ve en claro (`palabra_secreta_desa`).
      2. Envía esta petición: httpbin devuelve la cabecera `X-Secreto` con el valor.
      3. **Cifrar:** edita el entorno Desarrollo y convierte el valor de `secreto` en un valor cifrado (opción de cifrar del campo, o escribiendo `secure` con Ctrl+Espacio).
      4. **Después:** vuelve a abrir el YAML: el valor es ahora un texto cifrado ilegible.
      5. Envía de nuevo: la petición sigue funcionando igual, porque Yaak descifra el valor al enviar.
      6. Muestra dónde está la clave del workspace: Workspace Settings > Encryption.

      ## Por qué está en la demo
      Responde a la pregunta típica: "si guardo la colección en git, ¿se suben las contraseñas?". Con el cifrado, no.
    headers:
    - enabled: true
      name: X-Secreto
      value: ${[ secreto ]}
    method: GET
    name: Usar un secreto cifrado
    sortPriority: 1.0
    url: ${[ echo_url ]}/headers
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demosecur01`</small>
