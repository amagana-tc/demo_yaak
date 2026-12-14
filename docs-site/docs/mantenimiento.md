---
tags:
- MkDocs
sitio:
  orden: 20
  titulo: Cómo actualizar
  icono: file-document-edit
  resumen: Qué hacer cuando cambia una Info o un documento.
---

# :material-file-document-edit: Cómo actualizar esta documentación

!!! origen-sitio "Sobre este sitio"

    Página de la herramienta de documentación. Fuente: `docs-site/extra/mantenimiento.md`.


Esta documentación **no se edita directamente**: se genera a partir de la pestaña **Info** de
cada carpeta y petición de Yaak. Si alguien cambia una Info, hay que regenerar el sitio.
Cómo está montado por dentro (piezas, decisiones del generador, limitaciones): [Cómo funciona](arquitectura.md).

```mermaid
flowchart LR
    A["Editar la Info<br/>en Yaak"] --> B["Yaak guarda<br/>yaak.&lt;id&gt;.yaml"] --> C["python3<br/>docs-site/generate.py"]
    C --> D["Revisar<br/>git diff + vista previa"] --> E["Commit y push<br/>YAML + docs-site"] --> F["Publicar<br/>(si aplica)"]
    style A fill:#3949ab,color:#fff
    style C fill:#ef6c00,color:#fff
```

!!! info "La fuente de verdad es Yaak"

    | Qué | Dónde se cambia |
    |-----|-----------------|
    | Texto de una carpeta o petición | Pestaña **Info** en Yaak |
    | Nombre, URL, cabeceras, body... | En Yaak (las páginas los leen del YAML) |
    | Grupos, iconos, diagramas, avisos automáticos, botones, colores | `docs-site/config.yml` (y `docs-site/diagramas/`) |
    | La conversión en sí | `docs-site/generate.py` (genérico) |
    | Documentación que no está en Yaak (`.md`, `.pdf`) | `documentacion/` |
    | Páginas sobre esta documentación, estilos | `docs-site/extra/` |
    | Glosario de los tooltips | `docs-site/includes/abbreviations.md` |
    | `docs-site/docs/` y `docs-site/mkdocs.yml` | **Nunca a mano**: se sobrescriben al generar |

## Forma rápida: `update-docs.sh`

El script `docs-site/update-docs.sh` hace todos los pasos de abajo de una vez: regenera, comprueba
el sitio en modo estricto, resume los cambios y avisa si hay que reabrir Yaak. Usa Python si tiene
PyYAML y, si no, Docker.

| Comando | Qué hace |
|---------|----------|
| `docs-site/update-docs.sh` | Regenerar y comprobar |
| `docs-site/update-docs.sh --pull --serve` | `git pull`, regenerar, comprobar y arrancar la vista previa en `http://localhost:8086` |
| `docs-site/update-docs.sh --commit "docs: actualizar la Info de Login"` | Regenerar, comprobar y hacer commit de los YAML y de `docs-site/` juntos |
| `docs-site/update-docs.sh --publish https://docs.ejemplo.com/demo-yaak` | Generar los enlaces con la URL final y compilar el sitio estático en `docs-site/site/` |
| `docs-site/update-docs.sh --check` | Para CI: falla si alguien cambió una Info sin regenerar (necesita un árbol sin cambios pendientes) |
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
    python3 docs-site/generate.py
    ```

    Requiere Python 3 y PyYAML (`pip install pyyaml`).

=== ":material-docker: Docker (sin instalar nada)"

    ```bash
    docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/repo" -w /repo \
      --entrypoint python squidfunk/mkdocs-material:9.8.2 docs-site/generate.py
    ```

    La imagen de MkDocs ya trae Python y PyYAML. `--user` evita que los archivos queden a nombre de root.

=== ":material-microsoft-windows: Windows (PowerShell)"

    ```powershell
    py docs-site\generate.py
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

Deberías ver el `yaak.<id>.yaml` que editaste en Yaak y la página correspondiente en
`docs-site/docs/`.

Vista previa con el servidor local (se recarga solo al regenerar):

```bash
cd docs-site && docker compose up -d     # http://localhost:8086
```

Comprobación completa, la misma que haría un pipeline (falla si hay enlaces rotos o avisos):

```bash
docker run --rm -v "$PWD:/repo" -w /repo/docs-site \
  -e GIT_CONFIG_COUNT=1 -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0='*' \
  squidfunk/mkdocs-material:9.8.2 build --strict --site-dir /tmp/site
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

!!! note "Pendiente"

    Cómo automatizar la publicación al hacer push está en análisis: ver
    [Despliegue en producción](despliegue.md).


Los enlaces de Yaak son absolutos. Para publicar hay que generar con la URL final y compilar:

```bash
DOCS_BASE_URL=https://docs.ejemplo.com/demo-yaak python3 docs-site/generate.py
docker run --rm -v "$PWD:/repo" -w /repo/docs-site \
  -e GIT_CONFIG_COUNT=1 -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0='*' \
  squidfunk/mkdocs-material:9.8.2 build        # -> docs-site/site/
```

Y copiar `docs-site/site/` al servidor web.

## Añadir documentación que no está en Yaak

Guías, normativa, manuales... que no pertenecen a ninguna petición van en la carpeta
**`documentacion/`** de la raíz del repositorio. No hay que registrar nada: el generador la recorre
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
carpetas: [fl_demoauth001]     # opcional: también en esas carpetas raíz (ID o nombre), en "Documentación relacionada"
                               # (se admite también bloques: [4, 7] con el número del nombre de la carpeta)
tags: [Seguridad]              # opcional: se añade siempre la etiqueta "Documentación"
---
```

Título de un PDF (opcional, en la cabecera del `index.md` de su carpeta; por defecto se usa el
nombre del archivo, sin tildes):

```markdown
---
pdfs:
  politica-de-acceso-a-apis.pdf: Política de acceso a APIs
---
```

Después, el flujo es el mismo: `docs-site/update-docs.sh` y commit. `--check` también detecta un
documento añadido sin regenerar, y la compilación estricta, un enlace roto entre documentos.

!!! tip "Nombres de archivo"

    Usa nombres sin espacios ni tildes (`gestion-de-secretos.md`): forman la dirección de la página.

## Qué pasa en cada tipo de cambio

| Cambio en Yaak | Páginas | YAML de Yaak | ¿Reabrir Yaak? | Atención |
|----------------|---------|--------------|:--------------:|----------|
| Texto de una Info | Se actualiza su página | No se tocan | No | — |
| URL, cabeceras, body, auth | Se actualizan las pestañas *Petición*, *cURL* y *YAML* | No se tocan | No | — |
| Nueva petición o carpeta | Página nueva y entrada en el menú | Se añade el enlace a su Info | **Sí** | — |
| Cambio de nombre | La página cambia de dirección | Se corrige el enlace | **Sí** | La dirección antigua deja de existir: los enlaces guardados fuera (marcadores, chats) se rompen |
| Mover a otra carpeta | La página cambia de dirección | Se corrige el enlace | **Sí** | Igual que el cambio de nombre |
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
    `avisos` de `docs-site/config.yml`.

- Los términos del glosario (CLI, JSONPath, TTL, OpenAPI...) muestran su definición al pasar el
  ratón. Para añadir uno, edita `docs-site/includes/abbreviations.md`.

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
- [ ] `docs-site/update-docs.sh` (o `python3 docs-site/generate.py`)
- [ ] Revisar `git diff` y la vista previa
- [ ] Reabrir Yaak si `descripciones actualizadas` > 0
- [ ] Commit de YAML y `docs-site/` juntos
