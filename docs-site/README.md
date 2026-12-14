# Documentación MkDocs del workspace

Sitio [MkDocs](https://www.mkdocs.org) (tema Material) generado a partir de las descripciones de
las peticiones y carpetas del workspace de Yaak. Cada pestaña **Info** de Yaak empieza con un
enlace directo a su página:

```markdown
> **Documentación:** [1. GET simple](http://localhost:8086/11-ejecutar-desde-el-cli/1-get-simple/)
```

## Cómo funciona

Arquitectura, qué decide el generador, puntos de extensión y limitaciones: página
**Cómo funciona** del propio sitio, fuente en [`extra/arquitectura.md`](extra/arquitectura.md).

## Despliegue en producción

Pendiente de decidir (servidor en otra máquina, actualización al hacer push): análisis, opciones y
preguntas abiertas en la página **Despliegue (pendiente)**, fuente en [`extra/despliegue.md`](extra/despliegue.md).

## Generación desde Spring Boot

Pendiente de decidir (skill de IA para documentar APIs Spring Boot de forma automática): página
**Generación desde Spring Boot (pendiente)**, fuente en [`extra/spring-boot.md`](extra/spring-boot.md).

## Reutilizar en otro proyecto

`generate.py` es genérico: copia `docs-site/` junto a los `yaak.*.yaml` de otra colección, borra o
adapta `config.yml` y `diagramas/` (son de esta demo) y ejecuta `docs-site/update-docs.sh`. Sin
`config.yml` se genera un sitio correcto con valores por defecto. Detalle en la página **Cómo
funciona** del sitio ("Puntos de extensión").

## Flujo

> Guía completa (casos, convenciones, problemas habituales y automatización): página
> **Cómo actualizar** del propio sitio, fuente en [`extra/mantenimiento.md`](extra/mantenimiento.md).

1. Escribe o cambia la descripción de una petición en Yaak (fuente de verdad).
2. Regenera el sitio y los enlaces (y compruébalo):
   ```bash
   docs-site/update-docs.sh            # o: python3 docs-site/generate.py
   ```
   Opciones: `--pull`, `--serve`, `--commit "mensaje"`, `--publish URL`, `--check` (CI). Ver `docs-site/update-docs.sh -h`.
3. Vuelve a abrir el workspace en Yaak para que cargue las descripciones con el enlace.
4. Haz commit de los cambios (`docs-site/` y los `yaak.*.yaml`).

El script es idempotente: sustituye el enlace existente en lugar de duplicarlo. Requiere Python 3
y PyYAML (`pip install pyyaml`).

## Servidor

```bash
cd docs-site
docker compose up -d        # http://localhost:8086 (se recarga solo al regenerar)
docker compose down
```

## Publicar en un servidor externo

Los enlaces de las descripciones son absolutos, así que hay que generarlos con la URL final:

```bash
DOCS_BASE_URL=https://docs.ejemplo.com/demo-yaak python3 docs-site/generate.py
docker run --rm -v "$PWD:/repo" -w /repo/docs-site -e GIT_CONFIG_COUNT=1 -e GIT_CONFIG_KEY_0=safe.directory -e GIT_CONFIG_VALUE_0="*" squidfunk/mkdocs-material:9.8.2 build   # -> docs-site/site/
```

El contenido de `docs-site/site/` es HTML estático: se sirve con cualquier servidor web (nginx,
GitHub/GitLab Pages, S3...).

## Postman

El mismo patrón sirve para una colección de Postman: su campo de descripción también es Markdown,
así que el enlace `> **Documentación:** [...](...)` se muestra igual en la documentación de la
colección y de cada petición.

## Qué muestra el sitio

- **Portada** con tarjetas por bloque, agrupadas en pestañas (Fundamentos, Avanzado, CLI y equipo),
  un diagrama del recorrido y botones.
- **Avisos de colores**: las secciones de las descripciones con títulos conocidos ("Por qué está en
  la demo", "Seguridad", "A tener en cuenta", "Requisito"...) se convierten en avisos automáticamente
  (predeterminados en `generate.py` y los del proyecto en `config.yml`, clave `avisos`).
- **Pestañas en cada petición**: *Petición* (parámetros, cabeceras, auth y body), *cURL* (comando
  equivalente) y *YAML* (el archivo tal como lo guarda Yaak).
- **Diagramas Mermaid** en las carpetas de herencia, encadenamiento, login, CLI, git y externos
  (archivos de `diagramas/`, asociados a carpetas en `config.yml`).
- **Etiquetas** por método HTTP y bloque, con página de índice.
- **Etiquetas de color por método** (`GET`, `POST`, `PUT`, `DELETE`), modo claro/oscuro,
  búsqueda en español, **tooltips de glosario** y **fecha de la última modificación** según git.
- **Posibilidades de MkDocs**: página de muestra con ejemplos y su Markdown.

## Estructura

| Ruta | Contenido | ¿Se edita? |
|------|-----------|------------|
| `generate.py` | Generador **genérico** (no contiene nada de esta colección) | Solo para cambiar la conversión |
| `config.yml` | Todo lo específico del proyecto: grupos, iconos, diagramas, botones, avisos, colores, textos | Sí |
| `diagramas/` | Diagramas Mermaid que `config.yml` asocia a carpetas | Sí |
| `update-docs.sh` | Regenerar, comprobar, servir, publicar o hacer commit en un paso | Sí |
| `../documentacion/` | Documentación del equipo que no está en Yaak (`.md` publicados, `.pdf` enlazados) | Sí |
| `extra/` | Páginas sobre esta documentación, estilos e imágenes (se copian a `docs/`): `arquitectura.md`, `mantenimiento.md`, `etiquetas.md`, `mkdocs/` | Sí |
| `includes/abbreviations.md` | Glosario de los tooltips | Sí |
| `docker-compose.yml` | Servidor local | Sí |
| `docs/`, `mkdocs.yml` | Generados | **No**: se sobrescriben |

## Notas

- Las páginas se generan en `docs/` y la navegación en `mkdocs.yml`: no se editan a mano,
  se sobrescriben en cada ejecución. Lo escrito a mano va en `extra/`.
- La fecha de modificación sale del historial de git: las páginas sin commit muestran la fecha
  actual hasta que se confirman.
- Yaak solo sincroniza los archivos de la raíz del repositorio, así que esta carpeta no interfiere
  con el workspace.
- En las páginas, las contraseñas de autenticación se muestran enmascaradas.
