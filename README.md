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

## Ejecutar desde la terminal

Con el CLI de Yaak (`npm install -g --allow-scripts=@yaakapp/cli @yaakapp/cli`), instalado en el
mismo sistema que la app:

```bash
yaak send fl_demobat0001                    # colección completa de la carpeta 12
yaak send fl_demousers01 -e ev_demodev0001  # una carpeta con el entorno Desarrollo
```

Más detalle en las carpetas 11, 12 y 13 del workspace.
