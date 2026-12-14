---
tags:
- GET
- '15. Para comentar: compartir con externos'
---

# Compartir con externos: Postman, OpenAPI y Yaak

*[15. Para comentar: compartir con externos](index.md)*

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta petición** en Yaak: para cambiarla, edita la Info y regenera.

<span class="http-method http-get">GET</span> `https://httpbin.org/get`

## Compartir con colaboradores externos (pendiente de decidir)

Punto abierto para comentar en el equipo. Los destinatarios serían colaboradores externos y
empresas que consumen nuestra API. **Puede que no usen Yaak**: lo habitual es que usen Postman
(estándar de facto) o que esperen una especificación **OpenAPI**.

## Qué permite Yaak hoy
| Dirección | Formatos |
|-----------|----------|
| **Importar** | OpenAPI 3.0/3.1, Swagger 2.0, Postman v2/v2.1 (y entornos de Postman), Insomnia, Bruno, cURL |
| **Exportar** | Solo su propio formato JSON. Además, "Copy as cURL" y el plugin HTTP Snippet (código en 21 lenguajes), **petición a petición** |

Yaak **no exporta a Postman ni a OpenAPI**, y la API de plugins no tiene un tipo "exportador"
(solo importadores, funciones de plantilla, autenticación, filtros y acciones). Comprobado en la
documentación y en el código fuente de Yaak.

## Opciones según el destinatario
| Destinatario | Opción | Comentario |
|--------------|--------|------------|
| Cualquiera (recomendado) | **Especificación OpenAPI** como fuente de verdad | Estándar, sirve como documentación y la importan Postman, Insomnia, Yaak, Swagger UI... Nosotros también podemos importarla en Yaak. Hay que generarla y mantenerla fuera de Yaak (idealmente desde el código de la API) |
| Usa Postman | Colección generada **a partir del OpenAPI** | Postman importa OpenAPI directamente. Si se necesita una colección con ejemplos y entornos, habría que crearla aparte o con un conversor |
| Usa Postman | Conversor propio Yaak JSON → Postman v2.1 | Posible con un script sobre la exportación de Yaak, o con un plugin de tipo "acción". Requiere desarrollo y no todo se traduce (ver abajo) |
| Usa Yaak | Exportación JSON o **repositorio git aparte** | La forma más fiel. El repositorio debe empezar de cero (sin nuestro historial) y contener solo lo publicable |
| Consulta puntual | cURL o snippet de código | Rápido y sin herramientas. Sin entornos ni encadenamiento |

## Qué se pierde al salir de Yaak
- **Sintaxis de variables:** Yaak usa `${[ variable ]}` y Postman `{{variable}}`. Un conversor tendría que traducirlas.
- **Funciones de plantilla** (`uuid.v4()`, `timestamp.*`, `hash.*`, `prompt.text`...): no tienen equivalente directo. En Postman serían variables dinámicas (`{{$guid}}`, `{{$timestamp}}`) o scripts.
- **Encadenamiento** (`response.body.path(...)`): en Postman requiere scripts (`pm.environment.set(...)`).
- **Plugins propios** (`aws.*`, `lastpass.*`, `select.*`, `str.*`): no existen fuera de nuestro Yaak y además revelan infraestructura interna. No deben salir.
- **Valores cifrados** (`secure(...)`): ilegibles sin la clave del workspace, que nunca se comparte.

## Lista de comprobación antes de compartir
- [ ] Sin secretos, tokens ni contraseñas (ni en claro ni cifrados): el externo usa **sus propias credenciales**.
- [ ] Sin hosts, rutas ni nombres internos (URLs de entornos internos, nombres de secretos o perfiles de AWS, patrones de LastPass).
- [ ] Entornos con **valores de ejemplo o marcadores** (`<tu-api-key>`) y URLs públicas o de sandbox.
- [ ] Descripciones revisadas: sin referencias a sistemas, personas o decisiones internas.
- [ ] Si se comparte por git: **repositorio nuevo**, nunca una copia de este (el historial puede contener datos borrados).
- [ ] Versión indicada (qué versión de la API cubre) y responsable de mantenerla.

## Preguntas abiertas
1. ¿Tenemos ya una especificación OpenAPI de la API? ¿Se genera desde el código?
2. ¿Los consumidores piden una colección de Postman o les basta con OpenAPI y documentación?
3. ¿Hay un entorno de sandbox con credenciales de prueba para externos?
4. ¿Por qué canal se entrega (portal de desarrolladores, repositorio público, envío directo)?
5. ¿Quién revisa y aprueba lo que sale, y cada cuánto se actualiza?
6. Si algún externo usa Yaak con fines comerciales, necesita su propia licencia.

!!! info "Sobre esta petición"

    Solo sirve para mostrar este texto en la pestaña Info. Si la envías, hace un GET a httpbin.org sin más efecto. El mismo texto está en el `README.md` del repositorio.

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

=== ":material-file-code: YAML (yaak.rq_demoext0001.yaml)"

    ```yaml
    type: http_request
    model: http_request
    id: rq_demoext0001
    workspaceId: wk_demo000001
    createdAt: '2026-12-14T11:13:04.113190'
    updatedAt: '2026-12-14T12:24:42.075368'
    folderId: fl_demoext0001
    authentication: {}
    authenticationType: null
    body: {}
    bodyType: null
    description: |-
      > **Documentación:** [Compartir con externos: Postman, OpenAPI y Yaak](http://localhost:8086/15-para-comentar-compartir-con-externos/compartir-con-externos-postman-openapi-y-yaak/)

      ## Compartir con colaboradores externos (pendiente de decidir)

      Punto abierto para comentar en el equipo. Los destinatarios serían colaboradores externos y
      empresas que consumen nuestra API. **Puede que no usen Yaak**: lo habitual es que usen Postman
      (estándar de facto) o que esperen una especificación **OpenAPI**.

      ## Qué permite Yaak hoy
      | Dirección | Formatos |
      |-----------|----------|
      | **Importar** | OpenAPI 3.0/3.1, Swagger 2.0, Postman v2/v2.1 (y entornos de Postman), Insomnia, Bruno, cURL |
      | **Exportar** | Solo su propio formato JSON. Además, "Copy as cURL" y el plugin HTTP Snippet (código en 21 lenguajes), **petición a petición** |

      Yaak **no exporta a Postman ni a OpenAPI**, y la API de plugins no tiene un tipo "exportador"
      (solo importadores, funciones de plantilla, autenticación, filtros y acciones). Comprobado en la
      documentación y en el código fuente de Yaak.

      ## Opciones según el destinatario
      | Destinatario | Opción | Comentario |
      |--------------|--------|------------|
      | Cualquiera (recomendado) | **Especificación OpenAPI** como fuente de verdad | Estándar, sirve como documentación y la importan Postman, Insomnia, Yaak, Swagger UI... Nosotros también podemos importarla en Yaak. Hay que generarla y mantenerla fuera de Yaak (idealmente desde el código de la API) |
      | Usa Postman | Colección generada **a partir del OpenAPI** | Postman importa OpenAPI directamente. Si se necesita una colección con ejemplos y entornos, habría que crearla aparte o con un conversor |
      | Usa Postman | Conversor propio Yaak JSON → Postman v2.1 | Posible con un script sobre la exportación de Yaak, o con un plugin de tipo "acción". Requiere desarrollo y no todo se traduce (ver abajo) |
      | Usa Yaak | Exportación JSON o **repositorio git aparte** | La forma más fiel. El repositorio debe empezar de cero (sin nuestro historial) y contener solo lo publicable |
      | Consulta puntual | cURL o snippet de código | Rápido y sin herramientas. Sin entornos ni encadenamiento |

      ## Qué se pierde al salir de Yaak
      - **Sintaxis de variables:** Yaak usa `${[ variable ]}` y Postman `{{variable}}`. Un conversor tendría que traducirlas.
      - **Funciones de plantilla** (`uuid.v4()`, `timestamp.*`, `hash.*`, `prompt.text`...): no tienen equivalente directo. En Postman serían variables dinámicas (`{{$guid}}`, `{{$timestamp}}`) o scripts.
      - **Encadenamiento** (`response.body.path(...)`): en Postman requiere scripts (`pm.environment.set(...)`).
      - **Plugins propios** (`aws.*`, `lastpass.*`, `select.*`, `str.*`): no existen fuera de nuestro Yaak y además revelan infraestructura interna. No deben salir.
      - **Valores cifrados** (`secure(...)`): ilegibles sin la clave del workspace, que nunca se comparte.

      ## Lista de comprobación antes de compartir
      - [ ] Sin secretos, tokens ni contraseñas (ni en claro ni cifrados): el externo usa **sus propias credenciales**.
      - [ ] Sin hosts, rutas ni nombres internos (URLs de entornos internos, nombres de secretos o perfiles de AWS, patrones de LastPass).
      - [ ] Entornos con **valores de ejemplo o marcadores** (`<tu-api-key>`) y URLs públicas o de sandbox.
      - [ ] Descripciones revisadas: sin referencias a sistemas, personas o decisiones internas.
      - [ ] Si se comparte por git: **repositorio nuevo**, nunca una copia de este (el historial puede contener datos borrados).
      - [ ] Versión indicada (qué versión de la API cubre) y responsable de mantenerla.

      ## Preguntas abiertas
      1. ¿Tenemos ya una especificación OpenAPI de la API? ¿Se genera desde el código?
      2. ¿Los consumidores piden una colección de Postman o les basta con OpenAPI y documentación?
      3. ¿Hay un entorno de sandbox con credenciales de prueba para externos?
      4. ¿Por qué canal se entrega (portal de desarrolladores, repositorio público, envío directo)?
      5. ¿Quién revisa y aprueba lo que sale, y cada cuánto se actualiza?
      6. Si algún externo usa Yaak con fines comerciales, necesita su propia licencia.

      ## Sobre esta petición
      Solo sirve para mostrar este texto en la pestaña Info. Si la envías, hace un GET a httpbin.org sin más efecto. El mismo texto está en el `README.md` del repositorio.
    headers: []
    method: GET
    name: 'Compartir con externos: Postman, OpenAPI y Yaak'
    sortPriority: 1.0
    url: https://httpbin.org/get
    urlParameters: []
    ```


<small>ID en Yaak: `rq_demoext0001`</small>
