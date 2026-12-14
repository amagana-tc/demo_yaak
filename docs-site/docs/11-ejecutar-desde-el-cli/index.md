---
tags:
- 11. Ejecutar desde el CLI
---

# :material-console-line: 11. Ejecutar desde el CLI

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Mostrar que una colección de Yaak se puede ejecutar desde la terminal con el CLI, sin abrir la aplicación: útil para scripts, tareas programadas o integración continua.

!!! note "Requisito: Yaak CLI"

    Este apartado necesita el **CLI de Yaak**, que es un programa aparte de la aplicación de escritorio y no viene incluido con ella.

    - Necesita Node.js y npm para instalarse.
    - Instalación (una sola vez):
      ```
      npm install -g --allow-scripts=@yaakapp/cli @yaakapp/cli
      ```
      El paquete ejecuta un script `postinstall` que prepara el binario. Las versiones recientes de npm lo bloquean por defecto y avisan con `install-scripts ... not yet covered by allowScripts`; `--allow-scripts=@yaakapp/cli` lo autoriza. **Ojo:** el comando que propone ese aviso no incluye el nombre del paquete al final y falla con `Could not read package.json`.
      Alternativa (autoriza el script para siempre):
      ```
      npm config set allow-scripts=@yaakapp/cli --location=user
      npm install -g @yaakapp/cli
      ```
    - Comprobación:
      ```
      yaak --version
      ```
      Si responde `command not found` / "no se reconoce como comando", el CLI no está instalado o la carpeta global de npm no está en el `PATH`.
    - Debe instalarse en el **mismo equipo y sistema** que la aplicación (en Windows, en Windows y no en WSL), porque lee la misma base de datos local.
    - Antes de la demo, comprueba que `yaak workspace list` muestra "Demo Yaak".
    - En **PowerShell**, si `yaak` falla con "la ejecución de scripts está deshabilitada en este sistema", es la política de ejecución de Windows bloqueando el `yaak.ps1` que instala npm. Usa `yaak.cmd` en su lugar (`yaak.cmd send fl_demobat0001`), ejecútalo desde CMD, o permite scripts locales para tu usuario con `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (consúltalo antes si el equipo está gestionado por la empresa).
    - Si `yaak send` responde `Could not resolve ID '...' as request, folder, or workspace` o `yaak workspace list` dice `No workspaces found`, el CLI está leyendo otra base de datos: casi siempre es que se ha instalado en WSL y la app está en Windows. El CLI **no lee los archivos `yaak.*.yaml`**, sino la base de datos de la app (en Windows, `%APPDATA%\app.yaak.desktop`). Solución: instálalo y ejecútalo desde PowerShell. Desde una terminal de WSL se puede llamar al de Windows con `cmd.exe /c yaak send rq_demostres01 -e ev_demodev0001`.

## Descubrir los IDs
Los comandos trabajan con IDs. Para consultarlos:
```
yaak workspace list
yaak folder list wk_demo000001
yaak request list wk_demo000001
yaak environment list wk_demo000001
```
En la app también se ven en el nombre de los archivos sincronizados (`yaak.<id>.yaml`).

## Entorno: usa siempre `-e`
El CLI **no usa el entorno seleccionado en la app**. Sin `-e` solo aplica Global Variables y las variables de carpeta, así que las peticiones que usan `echo_url` (definida en Desarrollo y Producción) fallan con:
```
Variable "echo_url" is not defined in active environment
```
`-e` recibe el **ID** del entorno, no el nombre: Desarrollo es `ev_demodev0001` y Producción `ev_demoprod001` (lista completa con `yaak environment list wk_demo000001`).

## Lanzar peticiones
| Comando | Qué hace |
|---|---|
| `yaak send rq_demostres01 -e ev_demodev0001` | Envía una sola petición |
| `yaak send fl_demostress1 -e ev_demodev0001` | Envía todas las peticiones de esta carpeta, en el orden de la barra lateral |
| `yaak send fl_demostress1 -e ev_demodev0001 --parallel` | Las envía todas a la vez |
| `yaak send fl_demostress1 -e ev_demodev0001 --fail-fast` | Para en la primera que falle |
| `yaak send fl_demostress1 -e ev_demoprod001` | Usa el entorno Producción en vez de Desarrollo |
| `yaak send fl_demostress1 -e ev_demodev0001 -v` | Muestra los detalles: URL, cabeceras enviadas y recibidas, y el código de estado |

Al enviar una carpeta termina con un resumen:
```
Send summary: 3 succeeded, 0 failed
```

## Lanzar toda la colección
`yaak send` acepta también el ID de un workspace o de una carpeta raíz, e incluye todas las subcarpetas:
```
yaak send wk_demo000001 -e ev_demodev0001
```
- Sin `--parallel`, las peticiones se envían **una detrás de otra** en el orden de la barra lateral; con `--parallel`, todas a la vez.
- Sin `--fail-fast` continúa aunque alguna falle y al final muestra `Send summary: X succeeded, Y failed`; con `--fail-fast` para en la primera.
- El código de salida es distinto de 0 si algún envío falla.

**En este workspace no conviene lanzarlo entero**:
- `prompt.text`, `select.choose` y `select.fromEnv` **preguntan en la terminal** y la ejecución se queda esperando; sin terminal interactiva (por ejemplo, en un pipeline) fallan con `cannot prompt in non-interactive mode`.
- Los plugins de AWS y LastPass (carpeta 10) fallan con los valores de ejemplo o sin sesión iniciada.
- Las peticiones lentas alargan la ejecución si no se usa `--parallel`.

Para enseñarlo está la carpeta **"12. Colección completa (CLI)"**: 6 peticiones sencillas e independientes que se lanzan sin intervención y sin `-e`.
```
yaak send fl_demobat0001
```
Resultado esperado: `Send summary: 6 succeeded, 0 failed`.

## Qué enseñar
1. Ejecuta `yaak send fl_demostress1 -e ev_demodev0001` en una terminal junto a Yaak.
2. Abre las peticiones de esta carpeta en Yaak: las respuestas aparecen en su historial, igual que si las hubieras enviado desde la app.
3. Repite con `-v` para ver el detalle y con `-e ev_demoprod001` para cambiar de entorno.
4. Comprueba el código de salida (`echo $?` o `$LASTEXITCODE` en PowerShell): es distinto de 0 si algún envío falla, así que se puede usar en un pipeline.

!!! warning "A tener en cuenta"

    - Un 4xx o 5xx cuenta como envío correcto; solo fallan los errores de red o de plantilla.
    - Variables, autenticación y funciones de plantilla funcionan igual que en la app. Las que piden datos al usuario (`prompt.text`, `select.choose`) no tienen sentido en una ejecución desatendida: evita esas carpetas o lanza peticiones concretas.
    - En la app existe el equivalente: clic derecho en una carpeta > **Send All** (las envía a la vez).

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[1. GET simple](1-get-simple.md)**

    ---

    La petición más sencilla para la primera ejecución desde la terminal.

-   <span class="http-method http-post">POST</span> **[2. POST con datos dinámicos](2-post-con-datos-dinamicos.md)**

    ---

    Comprobar que las funciones de plantilla se evalúan también desde el CLI: cada ejecución envía un uuid y una marca de tiempo distintos.

-   <span class="http-method http-get">GET</span> **[3. Con autenticación Bearer](3-con-autenticacion-bearer.md)**

    ---

    Comprobar que la autenticación y las variables funcionan desde el CLI: usa ${[ token ]} de Global Variables y echo_url del entorno.

</div>

## Documentación relacionada

<div class="grid cards" markdown>

-   :material-file-document:{ .lg .middle } **[Primeros pasos con las colecciones](../documentacion/01-guias/primeros-pasos.md)**

    ---

    Lo mínimo para empezar a trabajar con las colecciones del equipo en tu equipo.

</div>
