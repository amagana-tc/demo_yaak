---
tags:
- MkDocs
---

# :material-cog-transfer: Cómo funciona esta documentación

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
        C["config/<br/>.yml"]
        O["content/<br/>.md · .pdf"]
        G{{"generate.py"}}
        M["docs/*.md<br/>mkdocs.yml"]
    end
    subgraph MkDocs
        H["Sitio HTML<br/>tema Material"]
    end
    I -- "Directory Sync" --> Y
    Y --> G
    C --> G
    O --> G
    G --> M
    G -- "enlace en cada Info" --> Y
    M -- "mkdocs build / serve" --> H
    style G fill:#ef6c00,color:#fff
    style H fill:#3949ab,color:#fff
```

El proceso tiene **dos conversiones**:

1. **Yaak → Markdown**: la hace `docs-site/tool/generate.py`. Es el corazón del sistema: decide la
   estructura, transforma el texto y añade todo lo que no está en la Info.
2. **Markdown → HTML**: la hace **MkDocs** con el tema **Material** y sus extensiones. Se encarga
   de todo lo visual.

## Las piezas

Todo está en `docs-site/`, separado entre **la herramienta** (igual en todos los proyectos) y **el
proyecto** (su configuración y su contenido), más el resultado:

```text
docs-site/
├── update-docs.sh   ← punto de entrada (llama a tool/update-docs.sh)
├── tool/            ← LA HERRAMIENTA: igual en todos los proyectos; se sustituye entera al actualizarla
│   ├── generate.py      el generador: Yaak + content/ -> build/
│   ├── openapi.py       especificación OpenAPI a partir de la colección (la usa generate.py)
│   ├── update-docs.sh   regenera, comprueba, sirve, publica o hace commit
│   ├── docker-compose.yml  servidor local (y la versión de MkDocs, que el script lee de aquí)
│   ├── theme/           estilos (extra.css) y favicon por defecto
│   ├── sections/        secciones que aporta la herramienta (manual.yml)
│   └── manual/          las páginas de este manual
├── config/          ← CONFIGURACIÓN del proyecto: cómo se construye su sitio
│   ├── sitio.yml        general: datos, URL, aspecto, portada y textos
│   ├── sections/        un .yml por sección, con la misma estructura (su "tipo" dice de dónde sale)
│   └── theme/           (opcional) extra.css o favicon.svg propios, que sustituyen a los de la herramienta
├── content/         ← CONTENIDO del proyecto escrito a mano: una carpeta por sección
│   ├── glosario.md      términos con tooltip en todas las páginas (archivo suelto: no es una sección)
│   ├── api/             contenido de la sección de la API (diagramas); no se publica como sección
│   └── <carpeta>/       cualquier otra sección (tipo `auto` o `list`)
└── build/           ← RESULTADO: se borra y se recrea en cada ejecución; no se edita
    ├── docs/            páginas Markdown que lee MkDocs
    ├── mkdocs.yml       configuración de MkDocs, con el menú
    ├── includes/        copia del glosario para MkDocs
    └── site/            HTML compilado para publicar
```

`build/` **no se versiona** (está en `.gitignore`): se puede reconstruir en cualquier momento
con `docs-site/update-docs.sh`. En git solo están las fuentes: los `yaak.*.yaml` (con sus enlaces),
`config/`, `content/` y la herramienta.

| Zona | Pieza | Qué hace | ¿Se edita? |
|------|-------|----------|:----------:|
| Herramienta | **`tool/generate.py`** | Lee los YAML de Yaak y `content/` y genera `build/`. **Genérico**: no contiene nada de ninguna colección | Solo para mejorar la herramienta |
| Herramienta | `tool/update-docs.sh` | Lanza todo en orden y hace las comprobaciones | Solo para mejorar la herramienta |
| Herramienta | `tool/docker-compose.yml` | Sirve `build/` en local; define la versión de MkDocs | Solo para mejorar la herramienta |
| Herramienta | `tool/theme/`, `tool/sections/`, `tool/manual/` | Tema por defecto y manual | Solo para mejorar la herramienta |
| Proyecto | `update-docs.sh` | Punto de entrada; no hace nada más que llamar a la herramienta | No |
| Proyecto | **`config/`** | Todo lo específico del proyecto: `sitio.yml` (general) y uno por sección en `sections/` (la API incluida); opcionalmente, su tema | Sí |
| Proyecto | `content/<carpeta>/`, `content/glosario.md` | El contenido escrito a mano de cada sección y el glosario | Sí |
| Resultado | `build/` | Lo que lee **MkDocs + Material** para producir el HTML | **No**: se sobrescribe |

Los diagramas de la API son contenido: están en `content/api/`, la carpeta de la sección de la API.
No es una sección aparte (sus páginas salen de Yaak): el generador solo lee de ella los archivos que
cita `config/sections/api.yml` y los inserta en las páginas de las carpetas.

## Qué decide `generate.py`

El script trabaja en tres fases, en este orden:

=== "1. Enlaces en la Info"

    Añade (o corrige) al principio de la Info de cada workspace, carpeta y petición la línea
    `> **Documentación:** [...](...)` con la dirección de su página, y escribe el YAML solo si
    ha cambiado. También actualiza la exportación JSON, si se configura (`json_export`).

=== "2. Páginas"

    Borra `build/docs/`, copia el tema, publica cada sección de `content/` y de la herramienta
    (tipo `auto`: copia los `.md`, `.pdf` y adjuntos y genera las páginas índice; tipo `list`:
    copia la carpeta y arma el menú con `pages`) y escribe una página por carpeta y por petición
    de Yaak, más la portada.

=== "3. Navegación"

    Escribe `build/mkdocs.yml` completo: tema, extensiones, plugins y el menú con los grupos de
    pestañas.

### Estructura

- **Una página por recurso**: cada carpeta es `nombre-de-la-carpeta/index.md` y cada petición
  `nombre-de-la-carpeta/nombre-de-la-peticion.md`.
- **La dirección sale del nombre** (función `slug`: minúsculas, sin tildes, guiones). Por eso
  **renombrar o mover** una petición cambia su URL.
- **El orden** del menú y de las tarjetas es el de la barra lateral de Yaak (`sortPriority`).
- **Grupos de la pestaña API**: los que defina `sections/api.yml` (`groups`), con las carpetas
  por la ruta de su página. Sin grupos, cada carpeta raíz aparece directamente; las que no estén en ningún grupo van a
  "Otros".

### Transformaciones de la Info

| Transformación | Cómo | Dónde |
|----------------|------|-------|
| Quitar la línea del enlace | Expresión regular al principio del texto | `LINK_RE`, `strip_link` |
| Secciones → avisos de colores | Títulos `##` conocidos pasan a `!!! tipo "Título"` y se indenta su contenido hasta el siguiente `##` | `DEFAULT_ADMONITIONS` + `admonitions` de `sections/api.yml`, `admonitionize` |
| Resumen de las tarjetas | Primera frase normal (no título, lista, tabla, cita ni código), recortada a 150 caracteres | `summary` |

### Contenido que no está en la Info

- Pestañas **Petición** (parámetros, cabeceras, autenticación y body), **cURL** (comando
  equivalente, `curl_for`) y **YAML** (el archivo tal cual).
- **Tarjetas** de la portada y de las carpetas (`cards`), con el **icono** de cada carpeta
  (`icons` de `sections/api.yml`; las subcarpetas heredan el de su carpeta raíz).
- **Diagramas Mermaid** de las carpetas que indique `sections/api.yml` (`diagrams`), leídos de `content/api/diagramas/`.
- **Etiquetas** por método y bloque, y **etiquetas de color** por método HTTP.
- **Fecha de actualización** al pie (`revision_date` en la cabecera, que Material muestra sin plugins):
  el `updatedAt` que guarda Yaak en el YAML de la carpeta o petición. En las páginas de las secciones,
  la del último commit de su archivo fuente, o su fecha de modificación si tiene cambios sin commit;
  una página puede fijarla a mano con `revision_date` en su cabecera. Las páginas que agregan otras
  (portada, índices generados) no llevan fecha. Sale de las fuentes porque `build/` no se versiona.
- **Especificación OpenAPI** descargable (`api/openapi.yaml`), desde la página de la API y la
  portada. Si el proyecto tiene una propia (por ejemplo, la de springdoc), se publica esa; si no, la
  construye `tool/openapi.py` a partir de la colección: una operación por método y ruta
  (las peticiones que repiten método y ruta se citan en la primera), servidores con las variables
  resueltas con un entorno, parámetros, cuerpos de ejemplo y tipo de autenticación. Es
  **aproximada**: no incluye respuestas (la colección no las guarda), y omite los ejemplos con
  plantillas `${[ ... ]}` y cualquier credencial.

    ??? info "Alternativa: exportar desde Yaak con el plugin openapi-exporter"

        El plugin de la comunidad [openapi-exporter](https://yaak.app/plugins/@azumia-azu/openapi-exporter)
        exporta un workspace o una carpeta a OpenAPI 3.1 (JSON) desde el menú contextual de Yaak, y
        **sí incluye respuestas**, sacadas del historial de cada petición. Para publicar esa
        exportación en vez de la generada, guárdala como `docs-site/content/api/openapi.json`.

        | | Generada (`openapi.py`) | Exportada con el plugin |
        |---|---|---|
        | Respuestas | No | Sí, de la última respuesta de cada petición (si la hay) |
        | Al día | Siempre: se regenera con el sitio, también en un pipeline | Hay que volver a exportarla a mano |
        | Necesita | Solo los archivos de la colección | Yaak con el plugin y un historial de respuestas |
        | Credenciales y datos | Omite credenciales y ejemplos con plantillas | Revisarla: las respuestas del historial pueden tener datos reales |

        Lo ideal sigue siendo la especificación generada desde el código de la API (por ejemplo, la
        de springdoc), en el mismo sitio.
- **Enmascarado**: en la pestaña Petición, los campos `password` y `secret` de la autenticación
  se muestran como `••••••`.

## Documentación que no está en Yaak

Cada carpeta de `docs-site/content/` es una **fuente de contenido** independiente de Yaak. En una de
tipo `auto` (por ejemplo, la documentación del equipo):

- **`.md`**: se copian con su cabecera; se les añade la etiqueta de la sección, si tiene. Si declaran
  `folders: [...]` con la ruta de la página de carpetas de la API (`4-autenticacion-y-cabeceras/index.md`),
  esas carpetas muestran una sección "Documentación relacionada" con tarjetas.
- **`.pdf`**: solo se **enlazan** (menú y página de su carpeta, con `target=_blank`). El generador no
  los abre: el título sale de `pdfs` en la configuración de la sección o, si no, del nombre del archivo.
- **Carpetas**: cada una tiene página índice (la escrita a mano o una generada) y es un apartado de
  la pestaña de la sección.

Una sección de tipo `list` (como este manual) publica solo las páginas que enumera su configuración.
Ninguna requiere tocar `generate.py`.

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

El sitio separa visualmente sus fuentes: **la API** y **una sección por cada carpeta de
`content/`**. Cada una tiene su pestaña en el menú, su color, su icono y una cabecera bajo el título
de cada página que indica de dónde sale.

| Fuente | Configuración | Por defecto |
|--------|---------------|-------------|
| **API** (Info de Yaak) | `config/sections/api.yml` → `origin` | Azul, icono `api` |
| **Sección** `content/<carpeta>/` | `config/sections/<carpeta>.yml` → `origin` | Un color de una paleta, icono `folder-text-outline` |
| **Manual** (`tool/manual/`) | `tool/sections/manual.yml`; el proyecto lo cambia en `config/sections/manual.yml` | Gris azulado, icono `book-cog-outline` |

- Las cabeceras las añade `generate.py` (`origin_banner` e `insert_after_h1`) **en las copias** que
  escribe en `build/docs/`: los archivos de `content/` y del manual no se modifican.
- Cada fuente es un tipo de aviso propio (`origen-api`, `origen-s-<carpeta>`). Sus colores se generan
  en `build/docs/stylesheets/origenes.css` a partir de la configuración; el icono va en el título.
- La portada repite la separación: un cuadro de entrada y una sección de color por fuente.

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

    Las abreviaturas de `content/glosario.md` muestran su significado al pasar el ratón.

-   :material-clock-edit-outline:{ .lg .middle } **Fecha de actualización**

    ---

    Al pie de cada página, la fecha que el generador escribe en su cabecera (`revision_date`).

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

La contrapartida: un diagrama o un aviso nuevo se configura en `docs-site/config/` (`sections/api.yml`
y `diagramas/`), no en Yaak. Así la colección no lleva información que solo sirve al sitio.

## Puntos de extensión

`generate.py` es **genérico**: todo lo específico de un proyecto está en **`docs-site/config/`**: un
archivo general (`sitio.yml`), uno por **sección** en `sections/` y, si se quiere, un tema propio en
`theme/`. Todos son opcionales y todas sus claves también: sin ellos se genera un sitio correcto con
valores por defecto (la API y este manual).

Todas las referencias a páginas son **la ruta del `.md` dentro del sitio**, que coincide con su
dirección: los destinos de los botones, las carpetas de la API (grupos, iconos, diagramas) y las
relaciones `folders:` de los `.md`. Por ejemplo, la carpeta *1. CRUD básico* es
`1-crud-basico/index.md`, y una página de una sección, `extra/index.md` (la misma ruta que en
`content/`) o `manual/mkdocs/index.md`. La ruta de una carpeta de la API sale de su nombre: **si se renombra en Yaak, cambia**,
y el generador avisa de las referencias que han quedado rotas (y sugiere la ruta correcta si la
reconoce). Las rutas de los diagramas son relativas a la carpeta de la API en `content/` (`content/api/`).

### Secciones

La API, cada carpeta de `content/` y el manual son **secciones** del sitio, configuradas igual:
cada una tiene su archivo con un **bloque común** (cómo se presenta) y las **claves de su tipo** (de
dónde sale el contenido). Se pueden añadir tantas como se quiera; una carpeta nueva de `content/`
aparece sola aunque no tenga archivo (tipo `auto`, con su nombre como pestaña).

| Tipo | Contenido | Ejemplo |
|------|-----------|---------|
| `yaak` | La colección de Yaak (`yaak.*.yaml` de la raíz). De momento, **una por sitio**: si hay varias, se avisa y se usa la primera | `config/sections/api.yml` |
| `auto` | Una carpeta de `content/`: todos los `.md` se publican y los `.pdf` se enlazan, con índices generados | Documentación del equipo |
| `list` | Una carpeta: solo las páginas de `pages`, en orden | `tool/sections/manual.yml` |

**Secciones de la herramienta.** La herramienta aporta las suyas en `tool/sections/` (hoy,
el manual), con su carpeta en `tool/`. El proyecto no toca esos archivos: crea uno con el
mismo nombre en `config/sections/` y solo con las claves que quiera cambiar, que se combinan con
las de la herramienta (por ejemplo, `manual.yml` con `publish: false` para no publicar el manual, u
`order: 20` para moverlo). Si `content/` tiene una carpeta con el nombre de una sección de la
herramienta, se avisa y no se publica.

=== "Claves comunes"

    | Clave | Para qué | Por defecto |
    |-------|----------|-------------|
    | `type` | `yaak`, `auto` o `list` | `auto` |
    | `publish` | `false`: la sección no se publica (no se aplica a la de tipo `yaak`) | Sí |
    | `tab` | Nombre de la pestaña del menú | API; en las carpetas, su nombre legible |
    | `title` | Título de su página principal | Documentación de la API; en las carpetas, la pestaña |
    | `order` | Orden en el menú y en la portada (menor = antes) | 0 en la API, 50 en las demás |
    | `description` | Texto de su página principal | La Info del workspace en la API; una frase genérica en las carpetas |
    | `home.show`, `home.summary` | Si aparece en la portada y el texto de su caja | Sí; un texto genérico o la descripción |
    | `origin.title`, `origin.color`, `origin.icon` | Cabecera de origen de sus páginas | Azul y `api` en la API; en las carpetas, la pestaña, un color de una paleta y `folder-text-outline` |
    | `tag` | Etiqueta de sus páginas | API (solo en su página principal); ninguna en las carpetas |

=== "Tipo yaak"

    | Clave | Para qué | Por defecto |
    |-------|----------|-------------|
    | `folder` | Su carpeta de `content/`, con los diagramas (no se publica como sección: sus páginas salen de Yaak) | El nombre del archivo de configuración (`api`) |
    | `json_export` | Exportación JSON de Yaak que se mantiene con las mismas descripciones | Ninguna |
    | `tour` | Diagrama de la portada y de la entrada de la API | Ninguno |
    | `groups` | Grupos de la pestaña (`name` y `folders`, por ruta) | Sin grupos |
    | `icons`, `default_icon` | Icono de cada carpeta | `folder-outline` |
    | `diagrams` | Diagrama (archivo Mermaid de su carpeta de `content/`) de cada carpeta | Ninguno |
    | `admonitions` | Títulos `##` de la Info que se convierten en avisos, además de los predeterminados | Nota, Truco, Seguridad, Requisito... |
    | `openapi.publish` | Si se ofrece la especificación OpenAPI para descargar (página de la API y portada) | Sí |
    | `openapi.file` | OpenAPI propio (en su carpeta de `content/`) que se publica tal cual en vez del generado | `openapi.yaml`, `.yml` o `.json` si existe; si no, se genera |
    | `openapi.environment` | Entorno de Yaak (nombre o ID) con el que se resuelven las variables de las URL | El primero |
    | `openapi.title`, `openapi.version` | `info` de la especificación generada | El nombre del sitio; `1.0.0` |

=== "Tipos auto y list"

    | Clave | Para qué | Por defecto |
    |-------|----------|-------------|
    | `folder` | Carpeta de `content/` (en las secciones de la herramienta, de `tool/`) | El nombre del archivo de configuración |
    | `relations` | Si sus `.md` pueden aparecer en carpetas de la API (`folders: [rutas]` en su cabecera) | Sí en `auto`, no en `list` |
    | `pdfs` | Título de cada PDF (ruta relativa a la carpeta) | El nombre del archivo |
    | `index` | Solo `list`: página principal (en `auto` es siempre `index.md`, y se genera si no existe) | `index.md` |
    | `pages` | Solo `list`: páginas del menú en orden (`path` y, opcionales, `title`, `icon`, `summary`, `card: false`) | Ninguna |

    En `list`, una página puede mostrar las tarjetas de las demás con el marcador
    `<!-- paginas-de-la-seccion -->`.

**Claves desconocidas.** El generador avisa de cualquier clave que no exista, en todos los archivos
de configuración (también en los elementos de `groups`, `pages`, `admonitions`, `home.buttons` y
`links`, y en los textos de `texts`). Si es el nombre anterior en español, el aviso dice cómo se
llama ahora (por ejemplo, `pestana` → `tab`); también para los valores de `type` (`automatico` →
`auto`, `lista` → `list`) y para `carpetas:` en la cabecera de los `.md` (→ `folders:`).

### General: sitio.yml

| Clave | Para qué | Por defecto |
|-------|----------|-------------|
| `name`, `description`, `language`, `primary_color`, `accent_color`, `links` | Datos y aspecto del sitio | Nombre del workspace, español, índigo |
| `base_url` | URL de los enlaces de la Info (la variable `DOCS_BASE_URL` tiene prioridad). Si es local (`http://localhost:PUERTO`), `update-docs.sh --serve` usa ese puerto | `http://localhost:8086` |
| `home.intro_until` | Título en el que se corta la Info del workspace para la portada | La Info completa |
| `home.buttons` | Botones de la portada: `text`, `icon`, `primary` y `target`, que es siempre la ruta del `.md` dentro del sitio (p. ej. `1-crud-basico/index.md` o `manual/mkdocs/index.md`) | Ninguno |
| `texts` | Cualquier texto fijo del sitio (por ejemplo, para otro idioma; p. ej. `api_title`) | Ver `TEXTOS` en `tool/generate.py` |

Además, `docs-site/config/theme/` puede tener un `extra.css` o un `favicon.svg` propios: cada uno
sustituye al de `tool/theme/`.

### Reutilizar en otro proyecto

1. Copiar `docs-site/tool/` y `docs-site/update-docs.sh` al repositorio de la otra colección,
   en una carpeta `docs-site/` junto a sus `yaak.*.yaml`. Nada más: ni `config/`, ni `content/`,
   ni `build/`.
2. Ejecutar `docs-site/update-docs.sh --serve`. Sin configuración ya sale un sitio con la API y el
   manual.
3. Añadir lo propio del proyecto cuando haga falta: `config/sitio.yml` (nombre, URL, portada),
   `config/sections/api.yml` (grupos, iconos, diagramas en `content/api/`), secciones en
   `content/` y el glosario en `content/glosario.md`.

**Actualizar la herramienta** en un proyecto es sustituir `docs-site/tool/` por la versión
nueva: `config/` y `content/` no se tocan. Varios proyectos pueden servirse a la vez en el mismo
equipo: cada uno usa el puerto de su `base_url` y un contenedor con el nombre de su repositorio.

## Limitaciones conocidas

!!! warning "Punto único de fallo"

    Toda la conversión está en un solo archivo (`generate.py`). Si se rompe, deja de actualizarse
    toda la documentación.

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
- [ ] Si la usan varios proyectos, llevar `tool/` a un repositorio propio (o a una imagen
      Docker) para que las mejoras lleguen a todos sin copiarla a mano.
- [ ] Decidir qué hacer con la pestaña YAML antes de publicar fuera de la empresa.
- [ ] Decidir cómo se despliega en producción (cada proyecto puede documentarlo en su propia sección).
