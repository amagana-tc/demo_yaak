---
tags:
- MkDocs
sitio:
  orden: 30
  titulo: Despliegue (pendiente)
  icono: server-network
  resumen: Publicar en otra máquina al hacer push.
---

# :material-server-network: Despliegue en producción (pendiente de decidir)

!!! origen-sitio "Sobre este sitio"

    Página de la herramienta de documentación. Fuente: `docs-site/extra/despliegue.md`.


!!! warning "Punto abierto"

    Esta página recoge el análisis para desplegar la documentación en producción. **No hay nada
    implementado todavía**: faltan por responder las [preguntas](#preguntas-para-decidir) del final.

## Situación actual y objetivo

En la demo todo está en el mismo equipo: el workspace de Yaak, el generador y el servidor MkDocs
(`docker compose`, `mkdocs serve` en `http://localhost:8086`).

En producción, **el servidor de documentación estará en otra máquina**, y la documentación debe
**actualizarse sola cuando se haga push de la colección**.

```mermaid
flowchart LR
    D["Equipo del dev<br/>Yaak + git"] -- "git push" --> R[("GitHub<br/>amagana-tc/demo_yaak")]
    R -- "¿qué lo lleva?" --> S["Servidor de documentación<br/>(otra máquina)"]
    style R fill:#3949ab,color:#fff
    style S fill:#ef6c00,color:#fff
```

!!! question "Pendiente de confirmar: ¿Yaak o Postman?"

    Todo el sistema actual se basa en **Yaak**: un repositorio con los `yaak.*.yaml` y un generador
    que lee ese formato. Si en producción la colección fuera de **Postman** (JSON exportado o
    Postman Cloud), el generador habría que reescribirlo, y también cómo se escriben los enlaces de
    vuelta en las descripciones. Este análisis supone Yaak.

## Qué cambia al separar las máquinas

| | Demo (ahora) | Producción |
|---|---|---|
| Quién genera las páginas | El dev, con `update-docs.sh` | El dev (y el pipeline comprueba) o el pipeline |
| Cómo se sirve | `mkdocs serve` en un contenedor (servidor de desarrollo, con recarga) | **HTML estático** de `mkdocs build` en un servidor web (nginx, Apache, S3...) |
| URL de los enlaces en la Info | `http://localhost:8086` | La URL de producción |
| Disparador | Manual | Cada push a la rama principal |

!!! danger "No usar `mkdocs serve` en producción"

    Es un servidor de desarrollo. En producción se compila con `mkdocs build` (o
    `update-docs.sh --publish URL`) y se publica la carpeta `site/` en un servidor web normal.

## Opciones para actualizar el servidor

=== "A. Pipeline que empuja"

    En cada push a `main`, un job de CI (por ejemplo, **GitHub Actions**) genera el sitio, lo
    compila en modo estricto y lo copia al servidor (rsync/SSH, S3, etc.).

    - **Encaja si:** el servidor es accesible desde GitHub.
    - **Ventajas:** estándar, deja un registro de cada despliegue, puede bloquear documentación rota.
    - **Inconvenientes:** GitHub necesita credenciales para escribir en el servidor (clave SSH o
      credenciales de nube como *secret* del repositorio).

=== "B. Runner propio"

    Igual que A, pero el job corre en una máquina de la red de la empresa (*self-hosted runner*),
    que sí llega al servidor interno.

    - **Encaja si:** el servidor es interno y no se puede abrir a internet.
    - **Ventajas:** el servidor no se expone; las credenciales no salen de la red interna.
    - **Inconvenientes:** hay que mantener la máquina del runner.

=== "C. El servidor tira"

    El propio servidor comprueba el repositorio cada X minutos (tarea programada con `git pull` y
    compilación) o recibe un **webhook** de GitHub en cada push.

    - **Encaja si:** no hay CI disponible o no se quiere dar a GitHub acceso al servidor.
    - **Ventajas:** sencillo; el servidor solo necesita permiso de **lectura** del repositorio.
    - **Inconvenientes:** con sondeo hay retraso; el webhook exige que GitHub llegue al servidor;
      sin un pipeline, nadie bloquea un push que rompa la documentación.

=== "D. Imagen Docker"

    El pipeline construye una imagen (nginx + el sitio compilado), la sube a un registro y el
    servidor se actualiza con la nueva versión (Kubernetes, ECS, Watchtower...).

    - **Encaja si:** ya desplegáis otros servicios así.
    - **Ventajas:** versionado, vuelta atrás inmediata a la imagen anterior.
    - **Inconvenientes:** más piezas (registro, orquestador) para algo que es HTML estático.

**Primera recomendación:** la opción **A**, o la **B** si el servidor es interno.

Esquema de la opción A/B con lo que ya existe:

```mermaid
sequenceDiagram
    autonumber
    participant Dev as Dev
    participant GH as GitHub
    participant CI as Pipeline (Actions / runner)
    participant Web as Servidor web
    Dev->>Dev: update-docs.sh (regenera y comprueba)
    Dev->>GH: git push (YAML + docs-site)
    GH->>CI: push a main
    CI->>CI: update-docs.sh --check
    alt La documentación no está al día
        CI-->>GH: falla el job (aviso al dev)
    else Al día
        CI->>CI: update-docs.sh --publish URL_PRODUCCION
        CI->>Web: copiar site/ (rsync, S3...)
    end
```

## El problema de los enlaces en la Info

Es la parte delicada y **hay que decidirla antes de montar nada**: `generate.py` no solo crea
páginas, también **escribe en los YAML de Yaak** el enlace `> **Documentación:** [...](URL)`.

### 1. ¿A qué URL apuntan los enlaces?

Hoy, a `http://localhost:8086`. En producción deben apuntar al servidor real.

!!! tip "Propuesta"

    Fijar la **URL de producción como valor por defecto** en el repositorio (en lugar de
    `localhost`). Quien regenere en local escribirá ya los enlaces correctos, y la vista previa en
    `localhost` seguirá sirviendo para revisar las páginas. Así los YAML no cambian según quién
    regenere ni dónde.

### 2. ¿Quién añade el enlace a una petición nueva?

| Modelo | Cómo | Ventajas | Inconvenientes |
|--------|------|----------|----------------|
| **El dev regenera antes del push** y el pipeline solo comprueba (`--check`) y despliega | Lo que ya existe, más el pipeline | El pipeline nunca escribe en el repositorio; lo publicado es lo subido | Si alguien olvida regenerar, el job falla y tiene que repetir. Mitigable con un *hook* `pre-commit` |
| **El pipeline regenera y hace commit** de los enlaces | Un bot añade un commit tras cada push | Nadie tiene que acordarse | Commits automáticos en `main`, posibles conflictos con quien esté trabajando; todos tienen que hacer pull y reabrir Yaak |
| **El pipeline regenera sin hacer commit** | Las páginas se generan en el pipeline; los enlaces solo existen si alguien los regeneró | Repositorio más limpio (`docs-site/docs/` podría no estar en git) | Las peticiones nuevas no tienen enlace en Yaak hasta que alguien regenera |

**Recomendación:** el primer modelo. Es el más predecible y el que ya está casi montado
(`update-docs.sh --check` y `--publish`).

## Otras consideraciones

- **Fechas de git:** el plugin de fechas necesita el historial completo. En el pipeline hay que
  clonar con historial (`fetch-depth: 0` en GitHub Actions); si no, todas las páginas mostrarán la
  fecha del despliegue.
- **Acceso restringido:** si la documentación es interna, el servidor web debe estar detrás de la
  VPN, de SSO o de autenticación. Un bucket S3 público, por ejemplo, no serviría.
- **Pestaña YAML:** muestra los archivos sin enmascarar (ver
  [limitaciones](arquitectura.md#limitaciones-conocidas)). Hay que decidir qué hacer con ella antes
  de publicar fuera del equipo.
- **Vuelta atrás:** con la opción A basta volver a desplegar un commit anterior; con la D, la
  imagen anterior.
- **Credenciales:** nunca en el repositorio; como *secrets* del CI o en el propio runner/servidor.

## Preguntas para decidir

| # | Pregunta | Por qué importa | Prioridad |
|:-:|----------|-----------------|:---------:|
| 1 | ¿La colección de producción es de **Yaak o de Postman**? | Si es Postman, hay que rehacer el generador | **Alta** |
| 2 | ¿**Dónde** estará el servidor (VM interna, AWS, Kubernetes...)? ¿Accesible desde internet o solo desde la red interna o la VPN? | Decide entre las opciones A, B, C y D | **Alta** |
| 3 | ¿Qué **CI** hay disponible? ¿GitHub Actions en `amagana-tc`, GitLab CI, Jenkins...? | Decide dónde se escribe el pipeline | **Alta** |
| 4 | ¿Cuál es la **URL de producción**? | Es la que llevarán los enlaces de la Info | Media |
| 5 | ¿El acceso debe estar **protegido** (SSO, VPN, contraseña)? | Tipo de servidor web y de alojamiento | **Alta** |
| 6 | ¿Se despliega **solo `main`** o también **vistas previas** de cada pull request? | Complejidad del pipeline | Baja |
| 7 | ¿Habrá **más colecciones** (varios workspaces o repositorios)? ¿Un sitio por colección o un portal común? | Cambia bastante el diseño | Media |

Con las respuestas a las preguntas de prioridad alta se puede pasar a una propuesta concreta.
