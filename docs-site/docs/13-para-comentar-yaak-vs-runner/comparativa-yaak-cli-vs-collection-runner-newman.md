---
tags:
- GET
- '13. Para comentar: Yaak vs runner'
---

# Comparativa: Yaak CLI vs Collection Runner / Newman

*[13. Para comentar: Yaak vs runner](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `https://httpbin.org/get`

## ¿Sustituye Yaak CLI al Collection Runner de Postman / Newman?
**Respuesta corta:** cubre *lanzar* la colección, pero no *comprobar* los resultados ni *iterar* con datos.

| Funcionalidad del runner | Yaak | Cómo / comentario |
|---|---|---|
| Ejecutar colección o carpeta en orden | Sí | `yaak send <carpeta>` |
| Ejecutar en paralelo | Sí | `--parallel`, o **Send All** en la app |
| Parar en el primer fallo | Sí | `--fail-fast` |
| Elegir entorno | Sí | `-e <id_entorno>` |
| Pasar datos entre peticiones | Sí | `response.body.path(...)` en lugar de scripts |
| Resumen y código de salida para CI | Parcial | `Send summary: X succeeded, Y failed`; solo falla por errores de red o de plantilla |
| Tests / aserciones (`pm.test`, `pm.expect`) | No | Yaak no tiene scripts pre/post request |
| Fallar si la respuesta es 4xx/5xx | No | Un 500 cuenta como envío correcto |
| Iteraciones (repetir N veces) | No | Solo con un bucle en un script de shell |
| Datos desde CSV/JSON (data-driven) | No | Según la documentación, aún no existe |
| Retardo entre peticiones | No | — |
| Informes (HTML, JUnit...) | No | — |
| Runner con interfaz en la app | No | Solo **Send All**, que lanza todo a la vez y sin orden |

## Cuándo sirve
- Comprobación de humo: confirmar que todo responde, en local o en un pipeline.
- Preparar datos encadenando peticiones (login, crear, consultar).
- Lanzar a mano una carpeta sin abrir la app.

## Cuándo no sirve (todavía)
- Colecciones con tests que validan códigos de estado, campos del body o tiempos: Yaak no puede comprobarlos y el pipeline pasaría en verde aunque la API devolviera 500.
- Ejecuciones con ficheros CSV/JSON o que dependen de los informes de Newman.

## Opciones para la discusión
1. **Convivir:** Yaak para el día a día y la exploración; Newman (o el CLI de Bruno, que sí tiene aserciones) para las pruebas automáticas.
2. **Script envoltorio:** `yaak send ... -v` y revisar los códigos de estado (fallar si alguno es >= 400). Cubre lo básico, no valida el contenido.
3. **Plugin propio:** es lo que sugiere la documentación de Yaak. Requiere desarrollo y habría que comprobar si la API de plugins permite validar respuestas.

## Preguntas para el equipo
- ¿Nuestras colecciones del runner usan tests (`pm.test`)? ¿Cuántos y de qué tipo?
- ¿Usamos ficheros de datos o iteraciones?
- ¿Dependemos de los informes de Newman en CI?
- ¿Nos basta con un "todo responde" o necesitamos validar respuestas?

## Fuentes
- [Running Multiple Requests](https://yaak.app/docs/advanced/running-multiple-requests): sin interfaz de runner, ejecución ordenada desde el CLI, CSV no implementado, posibilidad de hacerlo como plugin.
- [Pre/Post Request Scripting](https://yaak.app/docs/templating/pre-post-request-scripting): Yaak no admite scripts; usa funciones de plantilla.
- Código fuente del CLI (`crates-cli/yaak-cli/src/commands/send.rs`): un envío solo falla por errores de red o de plantilla, no por el código HTTP.

!!! info "Sobre esta petición"

    Esta petición solo sirve para mostrar el texto en la pestaña Info. Si la envías, hace un GET a httpbin.org sin más efecto, y no se lanza con `yaak send fl_demobat0001` porque está en otra carpeta.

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
    curl -X GET https://httpbin.org/get
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_democomp01.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_democomp01
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T10:56:18.002559'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_democomp01
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Comparativa: Yaak CLI vs Collection Runner / Newman](http://localhost:8086/13-para-comentar-yaak-vs-runner/comparativa-yaak-cli-vs-collection-runner-newman/)

      ## ¿Sustituye Yaak CLI al Collection Runner de Postman / Newman?
      **Respuesta corta:** cubre *lanzar* la colección, pero no *comprobar* los resultados ni *iterar* con datos.

      | Funcionalidad del runner | Yaak | Cómo / comentario |
      |---|---|---|
      | Ejecutar colección o carpeta en orden | Sí | `yaak send <carpeta>` |
      | Ejecutar en paralelo | Sí | `--parallel`, o **Send All** en la app |
      | Parar en el primer fallo | Sí | `--fail-fast` |
      | Elegir entorno | Sí | `-e <id_entorno>` |
      | Pasar datos entre peticiones | Sí | `response.body.path(...)` en lugar de scripts |
      | Resumen y código de salida para CI | Parcial | `Send summary: X succeeded, Y failed`; solo falla por errores de red o de plantilla |
      | Tests / aserciones (`pm.test`, `pm.expect`) | No | Yaak no tiene scripts pre/post request |
      | Fallar si la respuesta es 4xx/5xx | No | Un 500 cuenta como envío correcto |
      | Iteraciones (repetir N veces) | No | Solo con un bucle en un script de shell |
      | Datos desde CSV/JSON (data-driven) | No | Según la documentación, aún no existe |
      | Retardo entre peticiones | No | — |
      | Informes (HTML, JUnit...) | No | — |
      | Runner con interfaz en la app | No | Solo **Send All**, que lanza todo a la vez y sin orden |

      ## Cuándo sirve
      - Comprobación de humo: confirmar que todo responde, en local o en un pipeline.
      - Preparar datos encadenando peticiones (login, crear, consultar).
      - Lanzar a mano una carpeta sin abrir la app.

      ## Cuándo no sirve (todavía)
      - Colecciones con tests que validan códigos de estado, campos del body o tiempos: Yaak no puede comprobarlos y el pipeline pasaría en verde aunque la API devolviera 500.
      - Ejecuciones con ficheros CSV/JSON o que dependen de los informes de Newman.

      ## Opciones para la discusión
      1. **Convivir:** Yaak para el día a día y la exploración; Newman (o el CLI de Bruno, que sí tiene aserciones) para las pruebas automáticas.
      2. **Script envoltorio:** `yaak send ... -v` y revisar los códigos de estado (fallar si alguno es >= 400). Cubre lo básico, no valida el contenido.
      3. **Plugin propio:** es lo que sugiere la documentación de Yaak. Requiere desarrollo y habría que comprobar si la API de plugins permite validar respuestas.

      ## Preguntas para el equipo
      - ¿Nuestras colecciones del runner usan tests (`pm.test`)? ¿Cuántos y de qué tipo?
      - ¿Usamos ficheros de datos o iteraciones?
      - ¿Dependemos de los informes de Newman en CI?
      - ¿Nos basta con un "todo responde" o necesitamos validar respuestas?

      ## Fuentes
      - [Running Multiple Requests](https://yaak.app/docs/advanced/running-multiple-requests): sin interfaz de runner, ejecución ordenada desde el CLI, CSV no implementado, posibilidad de hacerlo como plugin.
      - [Pre/Post Request Scripting](https://yaak.app/docs/templating/pre-post-request-scripting): Yaak no admite scripts; usa funciones de plantilla.
      - Código fuente del CLI (`crates-cli/yaak-cli/src/commands/send.rs`): un envío solo falla por errores de red o de plantilla, no por el código HTTP.

      ## Sobre esta petición
      Esta petición solo sirve para mostrar el texto en la pestaña Info. Si la envías, hace un GET a httpbin.org sin más efecto, y no se lanza con `yaak send fl_demobat0001` porque está en otra carpeta.
    headers: []
    method: GET
    name: 'Comparativa: Yaak CLI vs Collection Runner / Newman'
    sortPriority: 1.0
    url: https://httpbin.org/get
    urlParameters: []
    ```


<small>ID en Yaak: `rq_democomp01`</small>
