---
tags:
- Documentación
---

# Glosario

!!! origen-equipo "Documentación del equipo"

    Documento del equipo, fuera de Yaak. Fuente: `documentacion/glosario.md`.


Términos que aparecen en las colecciones y en esta documentación. Este documento está en la raíz
de `documentacion/` y no declara `bloques`, así que solo aparece en la pestaña **Documentación**.

Directory Sync
:   Función de Yaak que guarda cada recurso del workspace como un archivo `yaak.<id>.yaml` en una
    carpeta. Es lo que permite usar git.

Entorno
:   Conjunto de variables (Desarrollo, Producción...) que se aplica a todas las peticiones. Se
    cambia desde la cabecera de Yaak.

Variable de carpeta
:   Variable definida en una carpeta. Tiene prioridad sobre las del entorno y la heredan las
    peticiones y subcarpetas.

Función de plantilla
:   Expresión `${[ ... ]}` que Yaak evalúa al enviar: `uuid.v4()`, `timestamp.iso8601()`,
    `response.body.path(...)`...

Info
:   Pestaña de descripción de carpetas y peticiones en Yaak. Es la fuente de esta documentación.
