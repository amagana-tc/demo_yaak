# Demo Yaak

Workspace de demostración de [Yaak](https://yaak.app). Cada archivo `yaak.<id>.yaml` es un
recurso del workspace (workspace, entorno, carpeta o petición) sincronizado con la función
**Directory Sync** de Yaak.

| Prefijo  | Recurso     |
|----------|-------------|
| `wk_`    | Workspace   |
| `ev_`    | Entorno     |
| `fl_`    | Carpeta     |
| `rq_`    | Petición    |

`yaak-demo-collection.json` es una exportación en un solo fichero, para importar la colección
sin usar git (Import Data en Yaak).

## Abrir el workspace en Yaak

1. Clona el repositorio:
   ```bash
   git clone <url-del-repositorio> demo_yaak
   ```
2. En Yaak: menú de workspaces → **New Workspace** → **Open Folder**, y elige la carpeta clonada.
   Yaak importa los archivos y deja configurada la sincronización.

> No uses "Directory Sync" en Workspace Settings para abrir un repositorio clonado: esa opción
> exige una carpeta vacía. Para un repositorio existente es **Open Folder**.

En Windows con el repositorio dentro de WSL, la ruta es del tipo
`\\wsl.localhost\<distro>\home\<usuario>\demo_yaak`. En ese caso Yaak no detecta los cambios
hechos desde WSL (por ejemplo, un `git pull`) hasta que se vuelve a abrir el workspace.

## Compartir con el equipo usando git

### Cómo funciona
- Yaak escribe un archivo YAML por recurso cada vez que cambias algo en la app.
- Si cambias los archivos desde fuera (por ejemplo, con `git pull`), Yaak muestra un resumen
  de los cambios y pide confirmación antes de aplicarlos.
- Cada petición es un archivo, así que los diffs son pequeños y legibles, y dos personas
  pueden trabajar en peticiones distintas sin conflictos.

### Flujo de trabajo
1. Actualiza antes de empezar: `git pull`.
2. Crea una rama para tu cambio: `git switch -c feature/mi-cambio`.
3. Trabaja en Yaak con normalidad; los archivos se actualizan solos.
4. Revisa y confirma:
   ```bash
   git status
   git diff
   git add yaak.*.yaml
   git commit -m "feat: peticiones de pedidos"
   git push -u origin feature/mi-cambio
   ```
5. Abre una pull/merge request para que otra persona lo revise.

Yaak también tiene un cliente de git integrado (desplegable de sincronización del workspace):
ramas, commit, push, pull e historial, con diff por petición.

### Reglas del equipo
- **Nunca subas secretos en claro.** Usa el cifrado de Yaak (`secure(...)`, Workspace Settings
  → Encryption) o funciones que lean el secreto en el momento (AWS Secrets Manager, Parameter
  Store, LastPass con nuestros plugins). Revisa el diff antes de cada commit.
- **Entornos:** Yaak solo sincroniza los entornos marcados como **sharable** (clic derecho sobre
  el entorno). Los privados se quedan en tu equipo: úsalos para valores personales.
- **Clave de cifrado:** los valores cifrados solo se descifran con la clave del workspace
  (`YKV2DK-...`, en Workspace Settings). Compártela por un canal seguro (gestor de contraseñas),
  **nunca** en el repositorio.
- **Plugins propios:** quien use las funciones `str.*`, `select.*`, `aws.*` o `lastpass.*` debe
  tener instalados los plugins (ver la carpeta 10 del workspace).
- **Conflictos:** si dos personas editan la misma petición, git marca el conflicto en su YAML.
  Resuélvelo en el archivo y vuelve a abrir el workspace en Yaak para que lo cargue.
- **Licencias:** el uso comercial de Yaak requiere una licencia por persona
  ([Team License Management](https://yaak.app/docs/teams-and-licensing/team-license-management)).

### Saltos de línea (Windows)
Yaak en Windows escribe los archivos con saltos de línea CRLF. Sin configuración, git marca el
archivo **entero** como cambiado aunque el contenido sea el mismo, y los diffs dejan de ser
legibles. El repositorio incluye un `.gitattributes` que normaliza los YAML a LF:

```
*.yaml text eol=lf
*.json text eol=lf
*.md   text eol=lf
```

Con él, `git diff` solo muestra cambios reales. `git status` puede seguir marcando como
modificado un archivo que Yaak acaba de reescribir en CRLF; al hacer `git add` se normaliza
y desaparece. Para limpiarlos todos de una vez: `git add --renormalize .`

### Cambiar de rama con Yaak abierto
Al hacer `git switch` o `git checkout`, los archivos de la carpeta cambian y Yaak los aplica al
workspace: las peticiones que no existen en la rama desaparecen de la app (con su historial de
respuestas) y vuelven al regresar a la rama original. Es el comportamiento esperado, pero conviene
saberlo antes de cambiar de rama en mitad del trabajo.

## Compartir con colaboradores externos (pendiente de decidir)

Punto abierto para comentar en el equipo. Los destinatarios serían colaboradores externos y
empresas que consumen nuestra API. **Puede que no usen Yaak**: lo habitual es que usen Postman
(estándar de facto) o que esperen una especificación **OpenAPI**.

### Qué permite Yaak hoy
| Dirección | Formatos |
|-----------|----------|
| **Importar** | OpenAPI 3.0/3.1, Swagger 2.0, Postman v2/v2.1 (y entornos de Postman), Insomnia, Bruno, cURL |
| **Exportar** | De serie, solo su propio formato JSON. Además, "Copy as cURL" y el plugin HTTP Snippet (código en 21 lenguajes), **petición a petición**. Con un plugin de la comunidad, también **OpenAPI** (ver abajo) |

De serie, Yaak **no exporta a Postman ni a OpenAPI**. Sí lo hace un plugin de la comunidad,
[openapi-exporter](https://yaak.app/plugins/@azumia-azu/openapi-exporter) (versión 0.0.1): desde el
menú contextual de un workspace o una carpeta genera un **OpenAPI 3.1 en JSON**, con las respuestas
sacadas del historial de cada petición. Es muy reciente y conviene revisar lo que exporta antes de
enviarlo fuera: las respuestas del historial pueden contener datos reales. La documentación MkDocs
de este repositorio también ofrece un OpenAPI descargable, generado desde la colección y sin respuestas.

### Opciones según el destinatario
| Destinatario | Opción | Comentario |
|--------------|--------|------------|
| Cualquiera (recomendado) | **Especificación OpenAPI** como fuente de verdad | Estándar, sirve como documentación y la importan Postman, Insomnia, Yaak, Swagger UI... Nosotros también podemos importarla en Yaak. Lo ideal es generarla desde el código de la API; como punto de partida sirven el plugin openapi-exporter o la descarga de la documentación MkDocs |
| Usa Postman | Colección generada **a partir del OpenAPI** | Postman importa OpenAPI directamente. Si se necesita una colección con ejemplos y entornos, habría que crearla aparte o con un conversor |
| Usa Postman | Conversor propio Yaak JSON → Postman v2.1 | Posible con un script sobre la exportación de Yaak, o con un plugin de tipo "acción". Requiere desarrollo y no todo se traduce (ver abajo) |
| Usa Yaak | Exportación JSON o **repositorio git aparte** | La forma más fiel. El repositorio debe empezar de cero (sin nuestro historial) y contener solo lo publicable |
| Consulta puntual | cURL o snippet de código | Rápido y sin herramientas. Sin entornos ni encadenamiento |

### Qué se pierde al salir de Yaak
- **Sintaxis de variables:** Yaak usa `${[ variable ]}` y Postman `{{variable}}`. Un conversor tendría que traducirlas.
- **Funciones de plantilla** (`uuid.v4()`, `timestamp.*`, `hash.*`, `prompt.text`...): no tienen equivalente directo. En Postman serían variables dinámicas (`{{$guid}}`, `{{$timestamp}}`) o scripts.
- **Encadenamiento** (`response.body.path(...)`): en Postman requiere scripts (`pm.environment.set(...)`).
- **Plugins propios** (`aws.*`, `lastpass.*`, `select.*`, `str.*`): no existen fuera de nuestro Yaak y además revelan infraestructura interna. No deben salir.
- **Valores cifrados** (`secure(...)`): ilegibles sin la clave del workspace, que nunca se comparte.

### Lista de comprobación antes de compartir
- [ ] Sin secretos, tokens ni contraseñas (ni en claro ni cifrados): el externo usa **sus propias credenciales**.
- [ ] Sin hosts, rutas ni nombres internos (URLs de entornos internos, nombres de secretos o perfiles de AWS, patrones de LastPass).
- [ ] Entornos con **valores de ejemplo o marcadores** (`<tu-api-key>`) y URLs públicas o de sandbox.
- [ ] Descripciones revisadas: sin referencias a sistemas, personas o decisiones internas.
- [ ] Si se comparte por git: **repositorio nuevo**, nunca una copia de este (el historial puede contener datos borrados).
- [ ] Versión indicada (qué versión de la API cubre) y responsable de mantenerla.

### Preguntas abiertas
1. ¿Tenemos ya una especificación OpenAPI de la API? ¿Se genera desde el código?
2. ¿Los consumidores piden una colección de Postman o les basta con OpenAPI y documentación?
3. ¿Hay un entorno de sandbox con credenciales de prueba para externos?
4. ¿Por qué canal se entrega (portal de desarrolladores, repositorio público, envío directo)?
5. ¿Quién revisa y aprueba lo que sale, y cada cuánto se actualiza?
6. Si algún externo usa Yaak con fines comerciales, necesita su propia licencia.

## Documentación MkDocs

Las descripciones (Info) de Yaak se publican como sitio MkDocs en `docs-site/`, y cada Info
enlaza con su página. **Si cambias una Info, regenera la documentación**:

```bash
docs-site/update-docs.sh
```

La herramienta que lo genera está en `docs-site/herramienta/` y es reutilizable en otros proyectos
([`docs-site/herramienta/README.md`](docs-site/herramienta/README.md)); la configuración y el
contenido de esta demo, en `docs-site/config/` y `docs-site/estatico/` ([`docs-site/README.md`](docs-site/README.md)).

Guía completa: [`docs-site/herramienta/manual/mantenimiento.md`](docs-site/herramienta/manual/mantenimiento.md)
(también en el propio sitio, pestaña *Manual* → *Cómo actualizar*).
Cómo está montado por dentro: [`docs-site/herramienta/manual/arquitectura.md`](docs-site/herramienta/manual/arquitectura.md)
(*Cómo funciona*).
Despliegue en producción, pendiente de decidir: [`docs-site/estatico/extra/despliegue.md`](docs-site/estatico/extra/despliegue.md).
Generación automática para APIs Spring Boot (skill de IA), pendiente de decidir: [`docs-site/estatico/extra/spring-boot.md`](docs-site/estatico/extra/spring-boot.md).

## Documentación que no está en Yaak

Guías, normativa o manuales van en `docs-site/estatico/documentacion/`: los `.md` se publican y los `.pdf` se enlazan
en la pestaña **Documentación** del sitio. Basta con dejar el archivo y ejecutar `docs-site/update-docs.sh`.
Detalle en la guía *Cómo actualizar* (`docs-site/herramienta/manual/mantenimiento.md`).

## Ejecutar desde la terminal

Con el CLI de Yaak (`npm install -g --allow-scripts=@yaakapp/cli @yaakapp/cli`), instalado en el
mismo sistema que la app:

```bash
yaak send fl_demobat0001                    # colección completa de la carpeta 12
yaak send fl_demousers01 -e ev_demodev0001  # una carpeta con el entorno Desarrollo
```

Más detalle en las carpetas 11, 12 y 13 del workspace.
