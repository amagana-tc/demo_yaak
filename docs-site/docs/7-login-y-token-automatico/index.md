---
tags:
- 7. Login y token automático
---

# :material-login: 7. Login y token automático

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Mostrar cómo Yaak sustituye a los scripts pre/post request (que no tiene) para el caso más típico: hacer login, guardar el token y usarlo en el resto de peticiones.

## Cómo está montado
1. La carpeta tiene una variable de carpeta `access_token` cuyo valor no es fijo, sino `${[ response.body.path(request='rq_demologin01' (la petición "1. Login"), path='$.accessToken', behavior='ttl', ttl='1800') ]}`.
2. La carpeta usa auth **Bearer** con `${[ access_token ]}`; las peticiones la heredan.
3. "1. Login" tiene auth **No Auth** para no depender de sí misma.

!!! success "Resultado"

    - Sin enviar el login, lanza "2. Mi perfil": Yaak ve que el login no tiene respuesta, lo envía automáticamente, extrae el token y lo usa.
    - Con `behavior='ttl'` y `ttl='1800'`, el login se repite solo cuando su última respuesta tiene más de 30 minutos (el token caduca a los 30 minutos: `expiresInMins: 30`).

## Dónde verlo
Ajustes de la carpeta (clic derecho > Settings) > Variables y Auth.

API usada: dummyjson.com (usuario de prueba público).

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Diagrama

```mermaid
sequenceDiagram
    autonumber
    participant Y as Yaak
    participant D as dummyjson.com
    Y->>Y: Resolver ${[ access_token ]}
    alt Sin respuesta de "1. Login" o con más de 1800 s
        Y->>D: POST /auth/login (usuario, password)
        D-->>Y: { "accessToken": "eyJ..." }
    else Token vigente
        Note over Y: Reutiliza el token guardado
    end
    Y->>D: GET /auth/me (Authorization: Bearer eyJ...)
    D-->>Y: Perfil de Emily
```

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-post">POST</span> **[1. Login](1-login.md)**

    ---

    Obtener el token. Es la petición de la que dependen las demás de la carpeta.

-   <span class="http-method http-get">GET</span> **[2. Mi perfil (token automático)](2-mi-perfil-token-automatico.md)**

    ---

    Demostrar que el token se obtiene y se envía solo.

-   <span class="http-method http-get">GET</span> **[3. Productos (reutiliza el token)](3-productos-reutiliza-el-token.md)**

    ---

    Mostrar que el token se reutiliza y no se pide uno nuevo en cada petición.

</div>

## Documentación relacionada

<div class="grid cards" markdown>

-   :material-file-document:{ .lg .middle } **[Gestión de secretos](../documentacion/02-seguridad/gestion-de-secretos.md)**

    ---

    Cómo manejar contraseñas, tokens y claves en las colecciones sin exponerlos en el repositorio.

</div>
