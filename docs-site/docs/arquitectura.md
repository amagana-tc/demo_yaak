---
tags:
  - MkDocs
---

# :material-cog-transfer: Cómo funciona esta documentación

!!! origen-sitio "Sobre este sitio"

    Página de la herramienta de documentación. Fuente: `docs-site/extra/arquitectura.md`.


Esta página explica **cómo se convierte la Info de Yaak en este sitio**: qué pieza hace cada cosa,
qué decisiones toma el generador y dónde tocar para cambiar el resultado. Para el día a día
(qué hacer cuando alguien cambia una Info) está la guía [Cómo actualizar](mantenimiento.md).

## Visión general

```mermaid
flowchart LR
    subgraph Yaak
        I["Info de carpetas<br/>y peticiones"]
    end
    subgraph Repositorio
        Y[("yaak.*.yaml")]
        X["extra/ · includes/"]
        O["documentacion/<br/>.md · .pdf"]
        G{{"generate.py"}}
        M["docs/*.md<br/>mkdocs.yml"]
    end
    subgraph MkDocs
        H["Sitio HTML<br/>tema Material"]
    end
    I -- "Directory Sync" --> Y
    Y --> G
    X --> G
    O --> G
    G --> M
    G -- "enlace en cada Info" --> Y
    M -- "mkdocs build / serve" --> H
    style G fill:#ef6c00,color:#fff
    style H fill:#3949ab,color:#fff
```

El proceso tiene **dos conversiones**:

1. **Yaak → Markdown**: la hace `docs-site/generate.py`. Es el corazón del sistema: decide la
   estructura, transforma el texto y añade todo lo que no está en la Info.
2. **Markdown → HTML**: la hace **MkDocs** con el tema **Material** y sus extensiones. Se encarga
   de todo lo visual.

## Las piezas

| Pieza | Qué hace | Entrada → salida | ¿Se edita? |
|-------|----------|------------------|:----------:|
| **`generate.py`** | Lee los YAML de Yaak y genera páginas, navegación y enlaces | `yaak.*.yaml` → `docs/*.md`, `mkdocs.yml` y el enlace en cada Info | Sí |
| **MkDocs + Material** | Convierte el Markdown en el sitio | `docs/*.md` → HTML | No (configuración generada) |
| `documentacion/` (raíz del repositorio) | Documentación del equipo que no está en Yaak: `.md` y `.pdf` | `.md` publicados, `.pdf` enlazados, páginas índice y menú generados | Sí |
| `extra/` | Páginas sobre esta documentación, estilos e imágenes | Se copian a `docs/` | Sí |
| `includes/abbreviations.md` | Glosario de los tooltips | Se añade al final de todas las páginas | Sí |
| `update-docs.sh` | Lanza todo en orden y hace las comprobaciones | `generate.py` → compilación → publicar / commit | Sí |
| `docker-compose.yml` | Sirve el sitio en `http://localhost:8086` | — | Sí |
| `docs/`, `mkdocs.yml` | Resultado del generador | — | **No**: se sobrescriben |

## Qué decide `generate.py`

El script trabaja en tres fases, en este orden:

=== "1. Enlaces en la Info"

    Añade (o corrige) al principio de la Info de cada workspace, carpeta y petición la línea
    `> **Documentación:** [...](...)` con la dirección de su página, y escribe el YAML solo si
    ha cambiado. También actualiza `yaak-demo-collection.json`.

=== "2. Páginas"

    Borra `docs/`, copia `extra/`, recorre `documentacion/` (copia los `.md`, `.pdf` y adjuntos y
    genera las páginas índice) y escribe una página por carpeta y por petición, más la portada.

=== "3. Navegación"

    Escribe `mkdocs.yml` completo: tema, extensiones, plugins y el menú con los grupos de pestañas.

### Estructura

- **Una página por recurso**: cada carpeta es `nombre-de-la-carpeta/index.md` y cada petición
  `nombre-de-la-carpeta/nombre-de-la-peticion.md`.
- **La dirección sale del nombre** (función `slug`: minúsculas, sin tildes, guiones). Por eso
  **renombrar o mover** una petición cambia su URL.
- **El orden** del menú y de las tarjetas es el de la barra lateral de Yaak (`sortPriority`).
- **Grupos de pestañas** según el número del bloque (`GROUPS`): Fundamentos (1-5), Avanzado (6-10)
  y CLI y equipo (11-15).

### Transformaciones de la Info

| Transformación | Cómo | Dónde |
|----------------|------|-------|
| Quitar la línea del enlace | Expresión regular al principio del texto | `LINK_RE`, `strip_link` |
| Secciones → avisos de colores | Títulos `##` conocidos pasan a `!!! tipo "Título"` y se indenta su contenido hasta el siguiente `##` | `ADMONITIONS`, `admonitionize` |
| Resumen de las tarjetas | Primera frase normal (no título, lista, tabla, cita ni código), recortada a 150 caracteres | `summary` |

### Contenido que no está en la Info

- Pestañas **Petición** (parámetros, cabeceras, autenticación y body), **cURL** (comando
  equivalente, `curl_for`) y **YAML** (el archivo tal cual).
- **Tarjetas** de la portada y de las carpetas (`cards`), con **iconos** por bloque (`ICONS`).
- **Diagramas Mermaid** de algunas carpetas (`DIAGRAMS`).
- **Etiquetas** por método y bloque, y **etiquetas de color** por método HTTP.
- **Enmascarado**: en la pestaña Petición, los campos `password` y `secret` de la autenticación
  se muestran como `••••••`.

## Documentación que no está en Yaak

La carpeta `documentacion/` es una **segunda fuente de contenido**, independiente de Yaak:

- **`.md`**: se copian con su cabecera; se les añade la etiqueta "Documentación". Si declaran
  `bloques: [N, ...]`, el bloque N muestra una sección "Documentación relacionada" con tarjetas.
- **`.pdf`**: solo se **enlazan** (menú y página de su carpeta, con `target=_blank`). El generador no
  los abre: el título sale del nombre del archivo o de `pdfs:` en el `index.md` de su carpeta.
- **Carpetas**: cada una tiene página índice (la escrita a mano o una generada) y es una sección de la
  pestaña **Documentación**.

Diferencia con `extra/`: `extra/` es parte de la **herramienta** (páginas sobre esta documentación y
estilos, dadas de alta a mano en la navegación); `documentacion/` es **contenido del equipo**, que se
descubre solo y no requiere tocar `generate.py`.

## La línea del enlace

Cada Info empieza con `> **Documentación:** [Título](URL)`, pero esa línea **no aparece en las
páginas**: el generador la quita antes de escribirlas.

```python
LINK_RE = re.compile(r"\A> \*\*Documentación:\*\* \[[^\]]*\]\([^)]*\)\n*")  # (1)!


def strip_link(desc):  # (2)!
    return LINK_RE.sub("", desc or "")


def with_link(desc, title, url):  # (3)!
    return f"> **Documentación:** [{title}]({url})\n\n" + strip_link(desc).lstrip("\n")
```

1.  `\A` solo reconoce la línea **al principio** del texto y con ese formato exacto: otras citas
    `> ...` dentro de la Info se respetan.
2.  Se aplica a todo lo que se publica: portada, carpetas, peticiones y resúmenes de las tarjetas.
3.  Quita el enlace anterior antes de poner el nuevo: por eso el script es **idempotente** y, al
    renombrar o publicar con otra URL, el enlace se sustituye en vez de duplicarse.

Motivos para quitarla:

- En el sitio sería un enlace a la misma página que se está leyendo.
- Saldría como cita encima de cada página.
- Las tarjetas empezarían todas por "Documentación: ..." (además, `summary` ignora las líneas que
  empiezan por `>`).

!!! note "Excepción: la pestaña YAML"

    La pestaña **YAML** de cada petición muestra el archivo completo, sin pasar por `strip_link`,
    así que ahí sí se ve la línea (ver [limitaciones](#limitaciones-conocidas)).

## Origen de cada página

El sitio separa visualmente sus **tres fuentes**: cada una tiene su pestaña en el menú, su color y una
cabecera bajo el título de cada página que indica de dónde sale y dónde se edita.

| Pestaña | Fuente | Color | Cabecera |
|---------|--------|-------|----------|
| **API** | Info de Yaak (`yaak.*.yaml`) | Azul | `!!! origen-api` |
| **Documentación del equipo** | `documentacion/` | Verde | `!!! origen-equipo` |
| **Sobre este sitio** | `docs-site/extra/` | Gris | `!!! origen-sitio` |

- Las cabeceras las añade `generate.py` (`origin_banner` e `insert_after_h1`) **en las copias** que
  escribe en `docs/`: los archivos de `documentacion/` y `extra/` no se modifican.
- Son tres tipos de aviso propios, definidos en `extra/stylesheets/extra.css` (color, icono y tamaño).
- La portada repite la separación: tres cuadros de entrada y una sección de cada color.
- La diferencia entre las tres fuentes se explica en [Sobre este sitio](sobre-este-sitio/index.md).

## Detalles del formato YAML

Los archivos de Yaak son delicados: si se reescriben mal, Yaak no los carga o los diffs de git se
vuelven ilegibles. El generador:

- **Lee las fechas como texto** (`_Loader` sin el resolutor de fechas de PyYAML). Si no, PyYAML las
  convierte en fechas de Python y al escribirlas cambia el formato (`2026-12-14 10:00:00` en vez de
  `2026-12-14T10:00:00`), que Yaak rechaza.
- **Escribe los textos multilínea como bloque literal `|-`** (`_Dumper`), igual que Yaak: el diff de
  un cambio en la Info es solo la línea cambiada.
- **Escribe con saltos de línea LF**, coherente con el `.gitattributes` del repositorio.
- **Solo reescribe un YAML si cambia el enlace**, y en ese caso actualiza `updatedAt` para que la
  sincronización de Yaak dé por buena la versión del archivo.

## Qué hace MkDocs

Todo lo visual. `generate.py` solo escribe la sintaxis; MkDocs, el tema Material y las extensiones
`pymdownx` la convierten en:

<div class="grid cards" markdown>

-   :material-palette:{ .lg .middle } **Tema**

    ---

    Colores, modo claro/oscuro, iconos, pestañas de navegación, migas de pan.

-   :material-magnify:{ .lg .middle } **Búsqueda**

    ---

    En español, con sugerencias, resaltado y enlace para compartir.

-   :material-message-alert:{ .lg .middle } **Avisos y pestañas**

    ---

    `!!!`, `???` y `===` se renderizan como cajas de colores, desplegables y pestañas.

-   :material-chart-timeline-variant:{ .lg .middle } **Diagramas**

    ---

    Los bloques `mermaid` se dibujan en el navegador.

-   :material-card-text-outline:{ .lg .middle } **Glosario**

    ---

    Las abreviaturas de `includes/abbreviations.md` muestran su significado al pasar el ratón.

-   :material-git:{ .lg .middle } **Fechas de git**

    ---

    El plugin `git-revision-date-localized` añade la fecha de la última modificación de cada página.

</div>

Ejemplos de todo esto en [Posibilidades de MkDocs](mkdocs/index.md).

## Por qué la Info de Yaak es Markdown normal

La Info **no lleva sintaxis de MkDocs** (`!!!`, `===`, `mermaid`); todo lo vistoso lo añade el
generador. Es una decisión deliberada:

- **Se lee bien en Yaak.** La sintaxis de MkDocs, probablemente, se vería como texto literal en la
  pestaña Info (no se ha comprobado cómo la renderiza Yaak).
- **Es portable.** El mismo texto sirve en una colección de Postman, que también usa Markdown
  estándar en las descripciones.
- **Una sola fuente.** Quien escribe en Yaak no necesita conocer MkDocs: basta con usar los
  [títulos convenidos](mantenimiento.md#convenciones-para-escribir-la-info).

La contrapartida: un diagrama o un aviso nuevo en una página concreta se añade en `generate.py`,
no en Yaak.

## Puntos de extensión

Todo lo configurable está al principio de `generate.py`:

| Constante | Para qué | Ejemplo de cambio |
|-----------|----------|-------------------|
| `ICONS` | Icono de cada bloque, por su número | Icono para un bloque 16 nuevo |
| `GROUPS` | Grupos de pestañas del menú | Separar "CLI" y "Equipo" |
| `ADMONITIONS` | Títulos que se convierten en avisos y su tipo | Añadir `("Ejemplo", "example")` |
| `DIAGRAMS` | Diagrama Mermaid por ID de carpeta | Diagrama para la carpeta de autenticación |
| `AUTH_NAMES` | Texto de cada tipo de autenticación | Añadir `"aws": "AWS Signature"` |

Y fuera del script:

| Ruta | Para qué |
|------|----------|
| `extra/` | Páginas escritas a mano (como esta) y estilos (`extra/stylesheets/extra.css`) |
| `includes/abbreviations.md` | Términos del glosario |
| Plantilla `MKDOCS_YML` en `generate.py` | Tema, colores, extensiones, plugins |

Las páginas nuevas de `extra/` hay que añadirlas también a la navegación (lista de la pestaña
*Sobre este sitio*, al final de `generate.py`).

## Limitaciones conocidas

!!! warning "Punto único de fallo"

    Toda la conversión está en un solo archivo (unas 630 líneas). Si `generate.py` se rompe, deja
    de actualizarse toda la documentación.

!!! warning "Formato de Yaak"

    El generador conoce el formato actual de los YAML de Yaak (campos `model`, `folderId`,
    `sortPriority`, `urlParameters`, `body`...). Si una versión futura lo cambia, habrá que adaptarlo.

!!! warning "La pestaña YAML es una copia"

    Es una foto del archivo en el momento de generar: no se actualiza sola, repite la descripción
    completa y **no enmascara** valores (una contraseña escrita en claro en una petición aparecería
    ahí). Opciones pendientes de decidir: quitar la pestaña, enmascararla o sustituirla por un enlace
    al archivo en el repositorio remoto.

!!! warning "Las direcciones dependen del nombre"

    Renombrar o mover una carpeta o petición cambia su URL; los enlaces guardados fuera
    (marcadores, chats, otras documentaciones) dejan de funcionar.

!!! warning "Enlaces absolutos"

    Los enlaces de la Info llevan la URL completa. Al publicar en otro servidor hay que regenerar
    con `DOCS_BASE_URL` (o `update-docs.sh --publish URL`).

## Recomendaciones si el equipo va a depender de esto

- [ ] Ejecutar `docs-site/update-docs.sh --check` en un pipeline para detectar Info sin regenerar.
- [ ] Añadir tests del generador: por ejemplo, una Info con todas las secciones convenidas y la
      comprobación de que produce los avisos esperados.
- [ ] Revisar el generador al actualizar Yaak a una versión nueva.
- [ ] Decidir qué hacer con la pestaña YAML antes de publicar fuera de la empresa.
- [ ] Decidir cómo se despliega en producción: ver [Despliegue en producción](despliegue.md).
- [ ] Decidir si se automatiza la generación para APIs Spring Boot: ver [Generación desde Spring Boot](spring-boot.md).
