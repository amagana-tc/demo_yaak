---
tags:
- 6. Encadenar peticiones
---

# :material-link-variant: 6. Encadenar peticiones

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Usar un dato de la respuesta de una petición en otra, sin copiar y pegar.

## Peticiones
1. **Paso 1**: obtiene un usuario.
2. **Paso 2**: lista los posts de ese usuario leyendo su `id` de la respuesta del paso 1 con `response.body.path(...)` y JSONPath.

## Qué enseñar
- La etiqueta de la función y su configuración: petición de origen, JSONPath y comportamiento.
- Con `behavior='smart'`, si el paso 1 no tiene respuesta, Yaak lo envía antes automáticamente.
- Cambia el usuario del paso 1 y comprueba que el paso 2 se adapta.

!!! tip "Por qué está en la demo"

    Es la base del login automático del bloque 7 y de cualquier flujo de varias peticiones.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Diagrama

```mermaid
sequenceDiagram
    autonumber
    participant Y as Yaak
    participant A as JSONPlaceholder
    Y->>A: GET /users/3 (Paso 1)
    A-->>Y: { "id": 3, ... }
    Note over Y: response.body.path('$.id') = 3
    Y->>A: GET /posts?userId=3 (Paso 2)
    A-->>Y: posts del usuario 3
```

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Paso 1: obtener un usuario](paso-1-obtener-un-usuario.md)**

    ---

    Primera parte del encadenamiento de peticiones.

-   <span class="http-method http-get">GET</span> **[Paso 2: posts del usuario (usa respuesta del paso 1)](paso-2-posts-del-usuario-usa-respuesta-del-paso-1.md)**

    ---

    Mostrar el encadenamiento de peticiones: usar datos de una respuesta en otra petición.

</div>
