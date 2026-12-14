---
tags:
- MkDocs
sitio:
  orden: 50
  titulo: Posibilidades de MkDocs
  icono: palette
  resumen: Escaparate del tema Material.
---

# :material-palette: Posibilidades de MkDocs

!!! origen-sitio "Sobre este sitio"

    Página de la herramienta de documentación. Fuente: `docs-site/extra/mkdocs/index.md`.


Escaparate de lo que permite **MkDocs** con el tema **Material**. Todo se escribe en Markdown:
cada ejemplo muestra el resultado y, debajo, el código que lo produce.

!!! tip "Dónde se ve en esta documentación"

    Las páginas generadas desde Yaak ya usan muchas de estas funciones: tarjetas en la portada,
    avisos de colores, pestañas **Petición / cURL / YAML**, diagramas, etiquetas, iconos,
    etiquetas de método HTTP, tooltips del glosario y la fecha de la última modificación según git.

## Avisos (admonitions)

!!! note "Nota"
    Información complementaria.

!!! tip "Consejo"
    Una forma mejor de hacerlo.

!!! warning "Atención"
    Algo que puede dar problemas.

!!! danger "Peligro"
    No subas secretos al repositorio.

??? question "Pregunta desplegable (cerrada por defecto)"
    Con `???` el aviso empieza plegado; con `???+` empieza abierto.

```markdown
!!! warning "Atención"
    Algo que puede dar problemas.

??? question "Pregunta desplegable"
    Contenido oculto hasta hacer clic.
```

## Pestañas de contenido

=== "Yaak"

    ```text
    ${[ response.body.path(request='rq_login', path='$.token') ]}
    ```

=== "Postman"

    ```javascript
    pm.environment.set("token", pm.response.json().token);
    ```

=== "cURL + jq"

    ```bash
    TOKEN=$(curl -s https://api.ejemplo.com/login | jq -r .token)
    ```

````markdown
=== "Yaak"

    ```text
    ${[ response.body.path(...) ]}
    ```

=== "Postman"

    ```javascript
    pm.environment.set("token", ...);
    ```
````

## Código con anotaciones y líneas resaltadas

```yaml hl_lines="4 5" title="yaak.rq_ejemplo.yaml"
type: http_request
model: http_request
id: rq_ejemplo
method: GET # (1)!
url: ${[ base_url ]}/posts # (2)!
```

1.  Método HTTP de la petición.
2.  `${[ base_url ]}` se resuelve con el entorno activo.

Pulsa el **+** de cada línea para ver su anotación, y el botón de la esquina para copiar el código.

## Diagramas (Mermaid)

=== "Flujo"

    ```mermaid
    flowchart LR
        A[Yaak] -->|Directory Sync| B[(Archivos YAML)] -->|git push| C[Repositorio]
        C -->|generate.py| D[MkDocs]
    ```

=== "Secuencia"

    ```mermaid
    sequenceDiagram
        Usuario->>Yaak: Send
        Yaak->>API: GET /posts
        API-->>Yaak: 200 OK
        Yaak-->>Usuario: Respuesta e historial
    ```

=== "Estados"

    ```mermaid
    stateDiagram-v2
        [*] --> SinToken
        SinToken --> ConToken: login
        ConToken --> SinToken: TTL caducado
        ConToken --> ConToken: petición
    ```

=== "Gantt"

    ```mermaid
    gantt
        title Preparación de la demo
        dateFormat YYYY-MM-DD
        section Colección
        Bloques 1-7      :done, 2026-12-01, 4d
        Bloques 8-10     :done, 2026-12-07, 3d
        section CLI y equipo
        Bloques 11-15    :done, 2026-12-11, 4d
        Documentación    :active, 2026-12-14, 1d
    ```

````markdown
```mermaid
flowchart LR
    A[Yaak] -->|Directory Sync| B[(Archivos YAML)]
```
````

## Tarjetas

<div class="grid cards" markdown>

-   :material-database-edit:{ .lg .middle } **CRUD**

    ---

    Peticiones básicas contra una API REST.

-   :material-shield-key:{ .lg .middle } **Autenticación**

    ---

    Basic, Bearer, login con token automático.

-   :material-console-line:{ .lg .middle } **CLI**

    ---

    `yaak send` desde la terminal o un pipeline.

</div>

```markdown
<div class="grid cards" markdown>

-   :material-database-edit:{ .lg .middle } **CRUD**

    ---

    Peticiones básicas contra una API REST.

</div>
```

## Iconos, emojis y botones

:material-api: :material-git: :material-lock: :fontawesome-brands-docker: :octicons-rocket-24: :smile: :rocket: :white_check_mark:

[Botón principal](#iconos-emojis-y-botones){ .md-button .md-button--primary }
[Botón secundario](#iconos-emojis-y-botones){ .md-button }

```markdown
:material-api: :fontawesome-brands-docker: :rocket:

[Botón principal](#){ .md-button .md-button--primary }
```

## Formato de texto

- ==Texto resaltado==, ^^insertado^^, ~~tachado~~, H~2~O y x^2^
- Teclas: ++ctrl+space++ abre el autocompletado de Yaak, ++ctrl+enter++ envía la petición
- Críticas de edición: {--texto eliminado--}{++texto añadido++} y {~~antes~>después~~}
- Símbolos inteligentes: (c) (tm) --> <-- 1/2 +/-

```markdown
==resaltado==, ^^insertado^^, ~~tachado~~, H~2~O, x^2^
++ctrl+space++
{--eliminado--}{++añadido++}
```

## Listas de tareas

- [x] Montar la colección de demo
- [x] Generar la documentación
- [ ] Decidir cómo compartir con externos

```markdown
- [x] Hecho
- [ ] Pendiente
```

## Tablas

| Bloque | Tema | Estado |
|:------:|------|:------:|
| 1 | CRUD básico | :material-check-circle:{ style="color: #2e7d32" } |
| 7 | Login y token | :material-check-circle:{ style="color: #2e7d32" } |
| 15 | Compartir con externos | :material-progress-question:{ style="color: #ef6c00" } |

## Glosario con tooltips

Pasa el ratón por encima de CLI, JSONPath, TTL o OpenAPI: el significado sale de un glosario
común (`docs-site/includes/abbreviations.md`) que se añade a todas las páginas.

```markdown
*[TTL]: Time To Live: tiempo que un valor se considera vigente
```

## Notas al pie y definiciones

Yaak sincroniza un archivo por recurso[^1].

[^1]: Con el nombre `yaak.<id>.yaml`.

Directory Sync
:   Sincronización del workspace con una carpeta del disco.

Sharable
:   Entorno que se incluye en la sincronización y en las exportaciones.

```markdown
Yaak sincroniza un archivo por recurso[^1].

[^1]: Con el nombre `yaak.<id>.yaml`.

Directory Sync
:   Sincronización del workspace con una carpeta.
```

## Y además, sin escribir nada

- **Modo claro / oscuro** con el botón de la cabecera.
- **Búsqueda** con sugerencias, resaltado y enlace para compartir resultados.
- **Navegación** por pestañas, migas de pan, índice que sigue el scroll y botón "volver arriba".
- **Etiquetas**: página [Etiquetas](../etiquetas.md) con todas las páginas agrupadas.
- **Fecha de modificación** al pie de cada página, sacada del historial de git.
