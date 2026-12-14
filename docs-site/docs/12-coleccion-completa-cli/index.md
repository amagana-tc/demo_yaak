---
tags:
- 12. Colección completa (CLI)
---

# :material-playlist-play: 12. Colección completa (CLI)

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Una colección pequeña que se lanza **entera, de una vez y sin intervención** desde el CLI: el caso de una batería de comprobaciones en un pipeline o una tarea programada.

## Cómo lanzarla
```
yaak send fl_demobat0001
```
- Las 6 peticiones se envían una detrás de otra, en el orden de la lista.
- Resultado esperado: `Send summary: 6 succeeded, 0 failed`.
- No hace falta `-e`: la URL está en una variable de esta carpeta (`api` = `https://httpbin.org`).
- Variantes: `-v` para ver cada petición y su código de estado, `--parallel` para enviarlas todas a la vez, `--fail-fast` para parar en el primer fallo.

## Las peticiones
1. **Comprobar servicio**: GET simple.
2. **Crear elemento**: POST con body JSON.
3. **Actualizar elemento**: PUT con body JSON.
4. **Borrar elemento**: DELETE.
5. **Enviar cabecera**: GET con una cabecera propia.
6. **Comprobar estado 200**: GET que debe devolver 200.

Todas son independientes: no dependen de otras peticiones, de entornos ni de plugins.

## Qué enseñar
1. Ejecuta el comando en una terminal junto a Yaak.
2. Abre cualquier petición de esta carpeta: la respuesta recién recibida aparece en su historial.
3. Ejecuta `echo $?` (bash) o `$LASTEXITCODE` (PowerShell): `0` si todo ha ido bien. Si la API no responde, el código es distinto de 0 y un pipeline se marcaría como fallido.

## Comparativa con el runner
Para comentar después de la demo: ver la petición **"Comparativa: Yaak CLI vs Collection Runner / Newman"** en la carpeta "13. Para comentar: Yaak vs runner".

!!! note "Requisito"

    CLI de Yaak instalado en el mismo sistema que la app (ver la Info de "11. Ejecutar desde el CLI").

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Diagrama

```mermaid
flowchart LR
    T["Terminal<br/>yaak send fl_demobat0001"] --> R1["1. Comprobar servicio"] --> R2["2. Crear"] --> R3["3. Actualizar"]
    R3 --> R4["4. Borrar"] --> R5["5. Cabecera"] --> R6["6. Estado 200"]
    R6 --> S{"¿Algún error?"}
    S -->|no| OK["Send summary: 6 succeeded<br/>código de salida 0"]
    S -->|sí| KO["código de salida ≠ 0<br/>el pipeline falla"]
    style OK fill:#2e7d32,color:#fff
    style KO fill:#c62828,color:#fff
```

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[1. Comprobar servicio](1-comprobar-servicio.md)**

    ---

    GET simple: comprueba que el servicio responde.

-   <span class="http-method http-post">POST</span> **[2. Crear elemento](2-crear-elemento.md)**

    ---

    POST con un body JSON fijo. httpbin lo devuelve en json.

-   <span class="http-method http-put">PUT</span> **[3. Actualizar elemento](3-actualizar-elemento.md)**

    ---

    PUT con un body JSON fijo.

-   <span class="http-method http-delete">DELETE</span> **[4. Borrar elemento](4-borrar-elemento.md)**

    ---

    DELETE sin body.

-   <span class="http-method http-get">GET</span> **[5. Enviar cabecera](5-enviar-cabecera.md)**

    ---

    GET con la cabecera X-Origen: yaak-cli. httpbin devuelve las cabeceras recibidas.

-   <span class="http-method http-get">GET</span> **[6. Comprobar estado 200](6-comprobar-estado-200.md)**

    ---

    GET que siempre devuelve 200 sin body.

</div>
