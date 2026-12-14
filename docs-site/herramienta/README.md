# Herramienta de documentación para colecciones de Yaak

Genera un sitio [MkDocs](https://www.mkdocs.org) (tema Material) a partir de la **Info** de las
carpetas y peticiones de una colección de Yaak, y lo combina con documentación escrita a mano.
Cada Info de Yaak empieza con un enlace directo a su página:

```markdown
> **Documentación:** [1. GET simple](http://localhost:8086/11-ejecutar-desde-el-cli/1-get-simple/)
```

Esta carpeta es **igual en todos los proyectos**: no contiene nada de ninguna colección. Lo propio
de cada proyecto está fuera, en `docs-site/config/` y `docs-site/estatico/`.

## Instalar en un proyecto

```text
mi-repositorio/
├── yaak.*.yaml              la colección (Directory Sync de Yaak)
└── docs-site/
    ├── update-docs.sh       copia de docs-site/update-docs.sh (punto de entrada)
    └── herramienta/         copia de esta carpeta
```

```bash
docs-site/update-docs.sh --serve      # -> http://localhost:8086
```

Sin configuración ya sale un sitio con la API y el manual. Después se añade lo del proyecto cuando
haga falta:

| Qué | Dónde |
|-----|-------|
| Nombre, URL de los enlaces (y puerto local), portada, textos | `docs-site/config/sitio.yml` |
| Grupos, iconos, diagramas y avisos de la API | `docs-site/config/secciones/api.yml` (diagramas en `docs-site/estatico/api/`) |
| Otras secciones (documentación del equipo, runbooks...) | Una carpeta en `docs-site/estatico/` y, opcional, `docs-site/config/secciones/<carpeta>.yml` |
| Glosario con tooltips | `docs-site/estatico/glosario.md` |
| OpenAPI propio para descargar (si no, se genera desde la colección) | `docs-site/estatico/api/openapi.yaml`; opciones en `openapi` de `config/secciones/api.yml` |
| Estilos o favicon propios | `docs-site/config/tema/extra.css`, `favicon.svg` (sustituyen a los de `tema/`) |
| Cambiar u ocultar el manual | `docs-site/config/secciones/manual.yml` (p. ej. `publicar: false`) |

Referencia completa de la configuración: [`manual/arquitectura.md`](manual/arquitectura.md), apartado
"Puntos de extensión" (también en el sitio, pestaña *Manual* → *Cómo funciona*).

## Actualizar la herramienta

Sustituir `docs-site/herramienta/` por la versión nueva. `config/` y `estatico/` no se tocan.

## Uso

```bash
docs-site/update-docs.sh                 # regenerar y comprobar (compilación estricta)
docs-site/update-docs.sh --serve         # además, servidor local
docs-site/update-docs.sh --pull          # git pull antes
docs-site/update-docs.sh --commit "msg"  # commit de los YAML de Yaak y de docs-site/
docs-site/update-docs.sh --publish URL   # enlaces con URL y HTML en docs-site/generado/site/
docs-site/update-docs.sh --check         # CI: falla si la documentación no está al día
```

Después de regenerar, vuelve a abrir el workspace en Yaak si el generador ha cambiado alguna Info.
Guía completa: [`manual/mantenimiento.md`](manual/mantenimiento.md).

Requisitos: git y Docker. Python 3 con PyYAML es opcional (si no está, el generador se ejecuta en
Docker).

## Contenido

| Archivo | Qué hace |
|---------|----------|
| `generate.py` | El generador: Yaak + `estatico/` + `config/` → `docs-site/generado/` |
| `openapi.py` | Especificación OpenAPI aproximada a partir de la colección (la usa `generate.py`) |
| `update-docs.sh` | Regenera, comprueba, sirve, publica o hace commit |
| `docker-compose.yml` | Servidor local (monta solo `docs-site/`). **Única definición de la versión de MkDocs** (el script la lee de aquí) |
| `tema/` | Estilos y favicon por defecto |
| `secciones/manual.yml`, `manual/` | El manual, publicado como una sección más |

Valores que vienen del proyecto, cada uno en un solo sitio:

- **URL de los enlaces**: `url_base` de `config/sitio.yml` (o `DOCS_BASE_URL`, `-u`, `--publish`).
- **Puerto local**: el de `url_base` si es local (`http://localhost:PUERTO`); si no, `DOCS_PORT` u 8086.
- **Contenedor**: `<carpeta del repositorio>-docs` (o `DOCS_CONTAINER`). Así varios proyectos pueden
  servirse a la vez en el mismo equipo.

## Supuestos

- Los `yaak.*.yaml` están en la raíz del repositorio y `docs-site/` cuelga directamente de ella.
- Una colección de Yaak por sitio.
- `docs-site/generado/` no se versiona (su `.gitignore` está en `docs-site/`). La fecha de cada
  página sale de su fuente: el `updatedAt` de Yaak o el último commit del archivo escrito a mano.
  Por eso no se usa el plugin de fechas de git, que necesitaría el historial de `generado/`.
