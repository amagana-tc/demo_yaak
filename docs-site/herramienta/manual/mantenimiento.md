---
tags:
- MkDocs
---

# :material-file-document-edit: Cómo actualizar esta documentación

Esta documentación **no se edita directamente**: se genera a partir de la pestaña **Info** de
cada carpeta y petición de Yaak. Si alguien cambia una Info, hay que regenerar el sitio.
Cómo está montado por dentro (piezas, decisiones del generador, limitaciones): [Cómo funciona](arquitectura.md).

```mermaid
flowchart LR
    A["Editar la Info<br/>en Yaak"] --> B["Yaak guarda<br/>yaak.&lt;id&gt;.yaml"] --> C["docs-site/<br/>update-docs.sh"]
    C --> D["Revisar<br/>git diff + vista previa"] --> E["Commit y push<br/>YAML + fuentes"] --> F["Publicar<br/>(si aplica)"]
    style A fill:#3949ab,color:#fff
    style C fill:#ef6c00,color:#fff
```

!!! info "La fuente de verdad es Yaak"

    | Qué | Dónde se cambia |
    |-----|-----------------|
    | Texto de una carpeta o petición | Pestaña **Info** en Yaak |
    | Nombre, URL, cabeceras, body... | En Yaak (las páginas los leen del YAML) |
    | Grupos, iconos, avisos automáticos, botones, colores | `docs-site/config/` |
    | Términos del glosario | `docs-site/estatico/glosario.md` |
    | Diagramas de las carpetas de la API | `docs-site/estatico/api/diagramas/` (y se asocian en `config/secciones/api.yml`) |
    | Una sección nueva (otra carpeta de documentación) | Una carpeta en `docs-site/estatico/` y, si hace falta, `docs-site/config/secciones/<carpeta>.yml` |
    | Documentación que no está en Yaak (`.md`, `.pdf`) | La carpeta de su sección en `docs-site/estatico/` |
    | Estilos y favicon propios | `docs-site/config/tema/` (sustituyen a los de la herramienta) |
    | La conversión en sí, este manual | `docs-site/herramienta/` (igual en todos los proyectos) |
    | `docs-site/generado/` | **Nunca a mano**: se borra y se recrea al generar (y no se versiona) |

## Forma rápida: `update-docs.sh`

El script `docs-site/update-docs.sh` hace todos los pasos de abajo de una vez: regenera, comprueba
el sitio en modo estricto, resume los cambios y avisa si hay que reabrir Yaak. Usa Python si tiene
PyYAML y, si no, Docker.

| Comando | Qué hace |
|---------|----------|
| `docs-site/update-docs.sh` | Regenerar y comprobar |
| `docs-site/update-docs.sh --pull --serve` | `git pull`, regenerar, comprobar y arrancar la vista previa en `http://localhost:8086` |
| `docs-site/update-docs.sh --commit "docs: actualizar la Info de Login"` | Regenerar, comprobar y hacer commit de los YAML y de las fuentes de `docs-site/` juntos |
| `docs-site/update-docs.sh --publish https://docs.ejemplo.com/mi-api` | Generar los enlaces con la URL final y compilar el sitio estático en `docs-site/generado/site/` |
| `docs-site/update-docs.sh --check` | Para CI: falla si alguien cambió la colección sin regenerar (faltan o sobran enlaces en la Info) o si el sitio no compila. Necesita un árbol sin cambios pendientes |
| `docs-site/update-docs.sh --no-build` | Regenerar sin la compilación de comprobación (más rápido) |

Ejemplo de salida:

```text
2. Generando la documentación (enlaces a http://localhost:8086)
Páginas: 62 | descripciones actualizadas: 0 | enlaces a http://localhost:8086
3. Comprobando (compilación estricta)
✔ El sitio compila sin errores ni enlaces rotos.
4. Resumen
  Archivos de Yaak con cambios: 1
  Archivos de docs-site/ con cambios: 1
```

!!! warning "Después de `--publish`"

    Los enlaces de la Info de Yaak quedan apuntando a la URL publicada. Si vas a seguir usando el
    servidor local, vuelve a ejecutar el script sin `--publish` para restaurarlos.

El resto de la página explica cada paso por separado, por si se quiere hacer a mano.

## Paso a paso

### 1. Partir de la última versión

```bash
cd ~/demo_yaak
git pull
```

Si el `pull` trae cambios, vuelve a abrir el workspace en Yaak para que los cargue antes de editar.

### 2. Editar la Info en Yaak

Escribe en la pestaña Info de la carpeta o petición. Yaak guarda el cambio en su
`yaak.<id>.yaml` al momento.

!!! warning "No borres la primera línea"

    Cada Info empieza con `> **Documentación:** [...](...)`. Es el enlace a esta documentación.
    Si se borra o se modifica, el generador la vuelve a poner, pero mejor no tocarla.

Usa **Markdown estándar** (títulos, listas, tablas, código, enlaces). La sintaxis propia de
MkDocs (`!!!`, `===`, `mermaid`) se vería como texto en Yaak y en Postman: para eso están las
[convenciones](#convenciones-para-escribir-la-info).

### 3. Regenerar

=== ":material-linux: Linux / WSL"

    ```bash
    python3 docs-site/herramienta/generate.py
    ```

    Requiere Python 3 y PyYAML (`pip install pyyaml`).

=== ":material-docker: Docker (sin instalar nada)"

    ```bash
    FORCE_DOCKER=1 docs-site/update-docs.sh
    ```

    `update-docs.sh` usa Docker solo si no hay Python con PyYAML; `FORCE_DOCKER=1` lo fuerza. La
    imagen de MkDocs ya trae Python y PyYAML, y los archivos no quedan a nombre de root.

=== ":material-microsoft-windows: Windows (PowerShell)"

    ```powershell
    py docs-site\herramienta\generate.py
    ```

    Con Python instalado en Windows y `py -m pip install pyyaml`.

El script muestra un resumen:

```text
Páginas: 62 | descripciones actualizadas: 0 | enlaces a http://localhost:8086
```

`descripciones actualizadas` cuenta los YAML de Yaak en los que ha tenido que **añadir o
corregir el enlace**. Si solo se ha cambiado texto, es `0`: el script regenera las páginas y no
toca ningún archivo de Yaak.

### 4. Revisar

```bash
git status
git diff
```

Deberías ver el `yaak.<id>.yaml` que editaste en Yaak. Las páginas de `docs-site/generado/docs/` no
aparecen: no se versionan. Revísalas en la vista previa.

Vista previa con el servidor local (se recarga solo al regenerar):

```bash
docs-site/update-docs.sh --serve         # en el puerto de url_base (por defecto, http://localhost:8086)
```

Comprobación completa, la misma que haría un pipeline (falla si hay enlaces rotos o avisos):

```bash
docs-site/update-docs.sh            # paso 3: compilación estricta
docs-site/update-docs.sh --check    # en un pipeline: además, falla si la Info no tiene sus enlaces al día
```

### 5. Si `descripciones actualizadas` es mayor que 0

El generador ha reescrito algún YAML de Yaak (para añadir o corregir el enlace). **Vuelve a abrir
el workspace en Yaak** para que lo cargue; si no, Yaak podría sobrescribirlo con su versión
anterior en el siguiente cambio.

### 6. Commit y push

Confirma **juntos** los YAML de Yaak y la documentación, para que nunca estén desfasados:

```bash
git add yaak.*.yaml yaak-demo-collection.json docs-site/ documentacion/
git commit -m "docs: actualizar la Info de <petición>"
git push
```

### 7. Publicar (si la documentación está en un servidor externo)

!!! note "Publicación automática"

    La herramienta no automatiza la publicación al hacer push: depende del servidor de cada
    proyecto. Este paso es la publicación manual.


Los enlaces de Yaak son absolutos. Para publicar hay que generar con la URL final y compilar:

```bash
docs-site/update-docs.sh --publish https://docs.ejemplo.com/mi-api   # -> docs-site/generado/site/
```

Si la URL de publicación es fija, mejor ponerla en `url_base` de `config/sitio.yml`.

Y copiar `docs-site/generado/site/` al servidor web.

## Añadir documentación que no está en Yaak

Guías, normativa, manuales... que no pertenecen a ninguna petición van en la carpeta
**`docs-site/estatico/documentacion/`**. No hay que registrar nada: el generador la recorre
en cada ejecución.

| Archivo | En el sitio | Búsqueda |
|---------|-------------|----------|
| `.md` | Página completa, con todas las [posibilidades de MkDocs](mkdocs/index.md) | Todo su contenido |
| `.pdf` | Enlace en el menú y en la página de su carpeta; **se abre en una pestaña nueva** al pulsarlo | Solo el título (el contenido del PDF **no se analiza**) |
| Imágenes y otros adjuntos | Se copian tal cual para que los `.md` los enlacen | — |

Las **subcarpetas** se convierten en secciones de la pestaña **Documentación** (un prefijo numérico,
como `01-guias`, fija el orden y no se muestra). Cada carpeta tiene una página índice con tarjetas;
si contiene un `index.md` escrito a mano, se usa y la lista se añade debajo.

Opciones en la cabecera de un `.md`:

```markdown
---
title: Gestión de secretos     # opcional: si no, el primer "# Título" o el nombre del archivo
carpetas:                      # opcional: también en esas carpetas de la API, en "Documentación relacionada"
  - 4-autenticacion-y-cabeceras/index.md   # ruta de la página de la carpeta (la misma que su dirección)
tags: [Seguridad]              # opcional: se añade siempre la etiqueta "Documentación"
---
```

Título de un PDF (opcional, en `docs-site/config/secciones/documentacion.yml`; por defecto se usa el nombre
del archivo, sin tildes):

```yaml
pdfs:
  02-seguridad/politica-de-acceso-a-apis.pdf: Política de acceso a APIs   # ruta relativa a la carpeta
```

Después, el flujo es el mismo: `docs-site/update-docs.sh` y commit. `--check` también detecta un
documento añadido sin regenerar, y la compilación estricta, un enlace roto entre documentos.

!!! tip "Nombres de archivo"

    Usa nombres sin espacios ni tildes (`gestion-de-secretos.md`): forman la dirección de la página.

## Añadir una sección nueva

Cada carpeta de `docs-site/estatico/` es una sección del sitio con su propia pestaña. Para añadir
otra (por ejemplo, *Runbooks* o *Novedades*):

1. Crea la carpeta: `docs-site/estatico/runbooks/` y deja dentro sus `.md` y `.pdf`.
2. Ejecuta `docs-site/update-docs.sh`: aparece sola, de tipo automatico y con el nombre de la
   carpeta como pestaña.
3. Si quieres personalizarla, crea `docs-site/config/secciones/runbooks.yml`, con la misma estructura
   que las demás secciones (por ejemplo, `config/secciones/api.yml`):

    ```yaml
    tipo: automatico                   # o lista, para elegir qué páginas salen en el menú
    pestana: Runbooks
    orden: 20                          # posición en el menú y en la portada (API = 0)
    descripcion: Qué hacer ante cada incidencia.
    portada: { resumen: Procedimientos ante incidencias. }
    origen: { titulo: Runbooks de operación, color: "#c62828", icono: lifebuoy }
    ```

## Añadir una página a una sección de tipo lista

En una sección de tipo lista solo se publican las páginas que enumera su configuración. Una página
nueva se escribe en su carpeta (por ejemplo, `docs-site/estatico/extra/mi-pagina.md`) y se añade a
`paginas` en su archivo de `docs-site/config/secciones/` (por ejemplo, `extra.yml`), en el orden deseado:

```yaml
paginas:
  - ruta: mi-pagina.md
    titulo: Mi página          # opcional: si no, su primer "# Título"
    icono: book-open-variant   # opcional: icono de su tarjeta
    resumen: Para qué sirve.   # opcional: si no, su primera frase
```

## Qué pasa en cada tipo de cambio

| Cambio en Yaak | Páginas | YAML de Yaak | ¿Reabrir Yaak? | Atención |
|----------------|---------|--------------|:--------------:|----------|
| Texto de una Info | Se actualiza su página | No se tocan | No | — |
| URL, cabeceras, body, auth | Se actualizan las pestañas *Petición*, *cURL* y *YAML* | No se tocan | No | — |
| Nueva petición o carpeta | Página nueva y entrada en el menú | Se añade el enlace a su Info | **Sí** | — |
| Cambio de nombre | La página cambia de dirección | Se corrige el enlace | **Sí** | La dirección antigua deja de existir: los enlaces guardados fuera (marcadores, chats) se rompen |
| Mover a otra carpeta | La página cambia de dirección | Se corrige el enlace | **Sí** | Igual que el cambio de nombre |
| Renombrar o mover una carpeta referenciada en `config/` o en `carpetas:` | Cambia su ruta | — | — | **Si se renombra una carpeta en Yaak**, actualiza su ruta en `config/secciones/api.yml` y en los `.md` que la citen: el generador avisa y sugiere la ruta nueva |
| Cambio de orden | Cambia el orden del menú y de las tarjetas | No se tocan | No | — |
| Borrar | La página desaparece | — | No | Revisa que ninguna otra Info la mencione |

## Convenciones para escribir la Info

Para que la página quede bien sin escribir nada específico de MkDocs:

- **La primera frase normal** (que no sea título, lista ni tabla) es el resumen de la tarjeta en
  la portada y en la carpeta: que se entienda sola.
- **Estos títulos `##` se convierten en avisos de colores:**

    | Título que empieza por | Aviso |
    |------------------------|-------|
    | Por qué está en la demo, Truco | :material-lightbulb-on: consejo (verde) |
    | Por qué existe | :material-help-circle: pregunta |
    | Nota técnica, Sobre esta petición | :material-information: información (azul) |
    | A tener en cuenta, Limitaciones | :material-alert: atención (naranja) |
    | Seguridad | :material-alert-octagon: peligro (rojo) |
    | Requisito | :material-pencil: nota |
    | Antes de la demo, Extra, Casos de uso | :material-test-tube: ejemplo |
    | Mensaje clave, Resultado | :material-check-circle: éxito |

    El aviso abarca desde el título hasta el siguiente `##`. Para añadir otros títulos, añádelos en
    `avisos` de `docs-site/config/secciones/api.yml`.

- Los términos del glosario (CLI, JSONPath, TTL, OpenAPI...) muestran su definición al pasar el
  ratón. Para añadir uno, edita `docs-site/estatico/glosario.md`.

## Problemas habituales

??? question "Yaak no muestra el enlace nuevo en la Info"

    El generador escribió el YAML, pero Yaak no lo ha releído. Con el repositorio en WSL y Yaak en
    Windows, Yaak no detecta los cambios hechos desde fuera hasta que se vuelve a abrir el workspace.

??? question "La página muestra el texto antiguo"

    No se ha regenerado después del cambio, o Yaak aún no había guardado el archivo. Comprueba con
    `git diff yaak.<id>.yaml` que el cambio está en el YAML y vuelve a ejecutar `generate.py`.

??? question "`ModuleNotFoundError: No module named 'yaml'`"

    Falta PyYAML: `pip install pyyaml`, o usa la opción de Docker del paso 3.

??? question "`git diff` marca archivos enteros como cambiados"

    Son saltos de línea CRLF de Yaak en Windows. El `.gitattributes` del repositorio los normaliza;
    si aparecen, `git add --renormalize .` los deja limpios.

??? question "La compilación estricta falla"

    El mensaje indica la página y el problema (normalmente un enlace a otra página que ya no
    existe). Corrige la Info en Yaak y vuelve a generar.

## Automatizarlo (opcional)

Un pipeline puede comprobar que nadie ha olvidado regenerar: ejecuta el generador y falla si
cambia algún archivo.

```bash
docs-site/update-docs.sh --check
```

Se puede usar como paso de CI (GitLab CI, GitHub Actions...) o como *hook* `pre-commit` local.

- [ ] Editar la Info en Yaak
- [ ] `docs-site/update-docs.sh` (o `python3 docs-site/herramienta/generate.py`)
- [ ] Revisar `git diff` y la vista previa
- [ ] Reabrir Yaak si `descripciones actualizadas` > 0
- [ ] Commit de YAML y `docs-site/` juntos
