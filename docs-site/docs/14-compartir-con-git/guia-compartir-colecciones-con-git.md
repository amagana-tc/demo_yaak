---
tags:
- GET
- 14. Compartir con git
---

# Guía: compartir colecciones con git

*[14. Compartir con git](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `https://httpbin.org/get`

## Objetivo
Mostrar cómo compartimos las colecciones dentro del equipo: el workspace está sincronizado con una carpeta y esa carpeta es un repositorio git.

## Qué enseñar
1. **La carpeta**: un archivo `yaak.<id>.yaml` por recurso. Abre uno (por ejemplo `yaak.rq_demolist001.yaml`) y muestra que es legible.
2. **El historial**, en una terminal dentro de la carpeta:
   ```
   git log --graph --oneline --all --decorate
   ```
   Se ve la evolución de la demo por bloques y tres ramas de funcionalidad fusionadas en `main`.
3. **Un cambio pequeño y su diff**: el commit "fix: usar base64.encode..." cambia una sola línea de una petición:
   ```
   git log --oneline -- yaak.rq_demofuncs001.yaml
   git show <commit> -- yaak.rq_demofuncs001.yaml
   ```
4. **Un cambio en vivo**: edita una petición en Yaak y ejecuta `git diff`: solo cambia su archivo.
5. **El cliente git de Yaak**: desplegable de sincronización del workspace → ramas, commit, push, pull e historial, con diff por petición.
6. **Secretos**: recuerda el bloque 8. Lo que se sube cifrado no se puede leer sin la clave del workspace.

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

El mismo texto está en el `README.md` del repositorio.

## Detalles

=== ":material-format-list-bulleted: Petición"

    #### Parámetros

    *Ninguno.*

    #### Cabeceras

    *Ninguno.*

    #### Autenticación

    Heredada de la carpeta o del workspace


=== ":material-console: cURL"

    ```bash
    curl -X GET https://httpbin.org/get
    ```

    !!! note "Variables sin resolver"

        Las expresiones `${[ ... ]}` las resuelve Yaak al enviar. Para obtener el comando con los valores reales, usa **Copy as Curl** en Yaak.

=== ":material-file-code: YAML (yaak.rq_demogit0001.yaml)"

    ````yaml
    type: http_request
    model: http_request
    id: rq_demogit0001
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T11:02:15.669332'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demogit0001
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Guía: compartir colecciones con git](http://localhost:8086/14-compartir-con-git/guia-compartir-colecciones-con-git/)

      ## Objetivo
      Mostrar cómo compartimos las colecciones dentro del equipo: el workspace está sincronizado con una carpeta y esa carpeta es un repositorio git.

      ## Qué enseñar
      1. **La carpeta**: un archivo `yaak.<id>.yaml` por recurso. Abre uno (por ejemplo `yaak.rq_demolist001.yaml`) y muestra que es legible.
      2. **El historial**, en una terminal dentro de la carpeta:
         ```
         git log --graph --oneline --all --decorate
         ```
         Se ve la evolución de la demo por bloques y tres ramas de funcionalidad fusionadas en `main`.
      3. **Un cambio pequeño y su diff**: el commit "fix: usar base64.encode..." cambia una sola línea de una petición:
         ```
         git log --oneline -- yaak.rq_demofuncs001.yaml
         git show <commit> -- yaak.rq_demofuncs001.yaml
         ```
      4. **Un cambio en vivo**: edita una petición en Yaak y ejecuta `git diff`: solo cambia su archivo.
      5. **El cliente git de Yaak**: desplegable de sincronización del workspace → ramas, commit, push, pull e historial, con diff por petición.
      6. **Secretos**: recuerda el bloque 8. Lo que se sube cifrado no se puede leer sin la clave del workspace.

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

      El mismo texto está en el `README.md` del repositorio.
    headers: []
    method: GET
    name: 'Guía: compartir colecciones con git'
    sortPriority: 1.0
    url: https://httpbin.org/get
    urlParameters: []
    ````


<small>ID en Yaak: `rq_demogit0001`</small>
