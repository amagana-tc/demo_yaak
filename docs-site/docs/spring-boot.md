---
tags:
- MkDocs
sitio:
  orden: 40
  titulo: Generación desde Spring Boot (pendiente)
  icono: leaf
  resumen: Skill para documentar APIs Spring Boot automáticamente.
---

# :material-leaf: Generación desde Spring Boot (pendiente de decidir)

!!! origen-sitio "Sobre este sitio"

    Página de la herramienta de documentación. Fuente: `docs-site/extra/spring-boot.md`.


!!! warning "Punto abierto"

    Esta página recoge la idea y una propuesta de diseño. **No hay nada implementado todavía**:
    faltan por responder las [preguntas](#preguntas-para-decidir) del final.

## Objetivo

Usar este proyecto como **germen** para generar de forma automática, y después adaptar, la
documentación de **APIs REST hechas con Spring Boot**: la colección de Yaak (`yaak.*.yaml`) con la
Info de cada carpeta y petición, y a partir de ella este mismo sitio MkDocs.

## Propuesta: una skill para el asistente de IA

Una **skill** de Kiro es una carpeta con un `SKILL.md` (instrucciones, proceso y convenciones) y,
junto a él, plantillas y scripts. Cuando alguien pide "documenta esta API", el asistente la carga y
sigue un proceso definido en lugar de improvisar. Si vive en el repositorio (`.kiro/skills/`), la
comparte todo el equipo por git.

### Qué aportaría

Casi todo lo aprendido en este proyecto son reglas que no son evidentes y que la skill recogería:

| Tipo | Ejemplos |
|------|----------|
| **Formato de Yaak** | Campo `model` obligatorio; fechas con `T` (`2026-12-14T10:00:00`); `updatedAt` nunca en el futuro; textos en bloque `\|-`; saltos de línea LF; entornos *sharable*; prefijos de ID (`wk_`, `ev_`, `fl_`, `rq_`) |
| **Trampas** | `\` escapa el carácter siguiente dentro de las plantillas (`\d` → `d`); las variables de carpeta no se ven en las vistas previas de Yaak; Yaak no detecta cambios externos en WSL hasta reabrir el workspace; el CLI necesita `-e` |
| **Convenciones de la Info** | Títulos que se convierten en avisos; la primera frase es el resumen de las tarjetas; Markdown estándar |
| **Flujo** | Colección → `docs-site/update-docs.sh` → MkDocs, con `--check` en CI |

### Diseño: separar lo mecánico de lo que requiere entender el código

```mermaid
flowchart LR
    subgraph Spring["Proyecto Spring Boot"]
        OA["springdoc<br/>OpenAPI (/v3/api-docs)"]
        SRC["Código fuente<br/>controllers, DTOs,<br/>validaciones, seguridad"]
    end
    OA --> S1{{"openapi_to_yaak.py<br/>(determinista)"}}
    SRC --> IA["Asistente de IA<br/>guiado por la skill"]
    S1 --> Y[("yaak.*.yaml<br/>estructura")]
    IA --> Y2[("Info de carpetas<br/>y peticiones")]
    Y --> V{{"validar_yaak.py"}}
    Y2 --> V
    V --> G["update-docs.sh<br/>→ MkDocs"]
    style S1 fill:#ef6c00,color:#fff
    style IA fill:#3949ab,color:#fff
```

| Parte | Quién la hace | Por qué |
|-------|---------------|---------|
| **Estructura**: una carpeta por controller o tag, una petición por endpoint, parámetros, body de ejemplo, auth y entornos | **Script determinista** a partir del OpenAPI | Resultado siempre igual y sin errores de formato. Yaak importa OpenAPI por sí mismo, pero con IDs aleatorios y sin nuestras convenciones |
| **Descripciones**: qué hace cada endpoint, reglas de negocio, validaciones (`@NotNull`, `@Size`...), errores (`@ControllerAdvice`), permisos (`@PreAuthorize`), ejemplos | **Asistente de IA**, leyendo el código con las plantillas de la skill | Es lo que el OpenAPI no cuenta y lo que da valor a la documentación |
| **Validación** de los YAML: campos obligatorios, fechas, IDs únicos, referencias entre peticiones | **Script** | Detecta errores antes de que Yaak los rechace |
| **Documentación** MkDocs | `generate.py` y `update-docs.sh` | Ya existen |

!!! tip "Decisión de diseño clave: IDs estables"

    Los IDs de carpetas y peticiones deberían derivarse del endpoint (por ejemplo, del `operationId`
    del OpenAPI). Así, cuando la API cambie, se puede **regenerar sin perder lo editado a mano en la
    Info** ni romper los enlaces de la documentación.

### Correspondencia Spring Boot → Yaak (borrador)

| Spring Boot | Yaak |
|-------------|------|
| `@RestController` / tag del OpenAPI | Carpeta |
| `@GetMapping`, `@PostMapping`... | Petición (método + URL) |
| `@PathVariable` | Parámetro de ruta `:id` |
| `@RequestParam` | Query param |
| `@RequestHeader` | Cabecera |
| `@RequestBody` (DTO) | Body JSON de ejemplo generado a partir del DTO |
| Validaciones (`@NotNull`, `@Size`, `@Pattern`...) | Sección de la Info sobre los campos obligatorios y sus límites |
| `@PreAuthorize`, Spring Security | Autenticación a nivel de carpeta o workspace; permisos en la Info |
| `@ControllerAdvice` / `@ExceptionHandler` | Sección de errores de la Info |
| Perfiles `application-<perfil>.yml` | Entornos (Desarrollo, Preproducción, Producción) |
| Javadoc y `@Operation(summary, description)` | Punto de partida de la Info |

### Contenido previsto de la skill

```text
.kiro/skills/documentar-api-spring/
├── SKILL.md                      ← cuándo usarla, proceso paso a paso, convenciones y trampas
├── plantillas/
│   ├── info-carpeta.md           ← estructura de la Info de un controller
│   └── info-peticion.md          ← estructura de la Info de un endpoint
├── referencia/
│   ├── formato-yaak.md           ← reglas del formato YAML aprendidas en este proyecto
│   └── spring-a-yaak.md          ← la correspondencia de la tabla anterior, detallada
└── scripts/
    ├── openapi_to_yaak.py        ← OpenAPI → yaak.*.yaml (IDs estables, fusión con lo existente)
    └── validar_yaak.py           ← comprobaciones del formato
```

Para probarla haría falta una API de ejemplo: un OpenAPI de muestra, o un proyecto Spring Boot
pequeño si se quiere probar también la lectura del código.

## A tener en cuenta

- **Revisión humana:** lo que redacta la IA hay que revisarlo. La skill hace el resultado coherente,
  no infalible. La revisión encaja en el flujo de pull request descrito en el `README.md` del
  repositorio (apartado "Compartir con el equipo usando git").
- **Datos sensibles:** el código puede contener URL internas, nombres de secretos o datos de ejemplo
  reales. La skill debe indicar que no se copien a la Info (en esta demo, ver la guía "Gestión de
  secretos" de la documentación del equipo).
- **Relación con el despliegue:** si cada API tiene su colección, habrá varios sitios o un portal
  común; ver la pregunta 7 de [Despliegue](despliegue.md#preguntas-para-decidir).

## Preguntas para decidir

| # | Pregunta | Por qué importa | Prioridad |
|:-:|----------|-----------------|:---------:|
| 1 | ¿Los proyectos usan **springdoc-openapi** (tienen `/v3/api-docs`)? | Si no, la estructura también tiene que salir del código y la parte determinista pierde peso | **Alta** |
| 2 | ¿Qué **seguridad** usan (OAuth2/OIDC con Keycloak, API key, JWT...)? | La skill puede dejar configurada la autenticación de la carpeta | Media |
| 3 | ¿Qué **entornos** hay y de dónde salen sus URL (perfiles de Spring, otra fuente)? | Generación de los entornos de Yaak | Media |
| 4 | Cuando la API cambie, ¿se **regenera respetando lo editado a mano** o se genera una vez y luego se mantiene en Yaak? | Determina si hace falta fusionar cambios (y los IDs estables) | **Alta** |
| 5 | ¿Dónde vive la skill: en **este repositorio** (como plantilla) o en uno de **herramientas** aparte? | Cómo se comparte y versiona | Baja |
| 6 | ¿**Una colección por API** (un repositorio cada una) o varias APIs en un workspace? | Estructura de carpetas y del sitio | Media |
| 7 | ¿Hay una **API real** con la que probar? | Si no, hay que preparar una de ejemplo | **Alta** |

Con las respuestas a las preguntas 1, 4 y 7 se puede empezar a construirla.
