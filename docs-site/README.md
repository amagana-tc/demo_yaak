# Documentación MkDocs del workspace de la demo

Sitio [MkDocs](https://www.mkdocs.org) (tema Material) generado a partir de las descripciones de
las peticiones y carpetas del workspace de Yaak de esta demo, más documentación escrita a mano.

```bash
docs-site/update-docs.sh --serve      # regenera, comprueba y sirve en http://localhost:8086
```

## Herramienta y proyecto

```text
docs-site/
├── update-docs.sh   ← punto de entrada (llama a herramienta/update-docs.sh)
├── herramienta/     ← LA HERRAMIENTA: igual en todos los proyectos; se sustituye entera al actualizarla
├── config/          ← configuración de ESTE proyecto
│   ├── sitio.yml        general: datos, URL, portada y textos
│   └── secciones/       api.yml (tipo yaak), documentacion.yml (automatico), extra.yml (lista)
├── estatico/        ← contenido de ESTE proyecto escrito a mano
│   ├── glosario.md      términos con tooltip
│   ├── api/diagramas/   diagramas Mermaid de las carpetas de la API
│   ├── documentacion/   documentación del equipo (.md publicados, .pdf enlazados)
│   └── extra/           "Sobre este sitio": fuentes del sitio y puntos pendientes
└── generado/        ← resultado; se borra y se recrea; no se edita
```

- **Cómo usar la herramienta**, instalarla en otro proyecto y actualizarla:
  [`herramienta/README.md`](herramienta/README.md).
- **Cómo funciona** y **cómo actualizar la documentación**: el manual de la herramienta, en el sitio
  (pestaña *Manual*) y en [`herramienta/manual/`](herramienta/manual/).

## Pendiente de decidir en este proyecto

- **Despliegue en producción** (servidor en otra máquina, actualización al hacer push):
  [`estatico/extra/despliegue.md`](estatico/extra/despliegue.md).
- **Generación desde Spring Boot** (skill de IA para documentar APIs Spring Boot):
  [`estatico/extra/spring-boot.md`](estatico/extra/spring-boot.md).

## Qué muestra el sitio

- **Portada** con tarjetas por bloque, agrupadas (Fundamentos, Avanzado, CLI y equipo), un diagrama
  del recorrido, botones y una caja por cada fuente.
- **Avisos de colores**: las secciones de las descripciones con títulos conocidos ("Por qué está en
  la demo", "Seguridad", "A tener en cuenta"...) se convierten en avisos (los propios de la demo, en
  `config/secciones/api.yml`, clave `avisos`).
- **Pestañas en cada petición**: *Petición*, *cURL* y *YAML*.
- **Especificación OpenAPI** descargable desde la página de la API y la portada, generada desde la
  colección con el entorno *Producción* (aproximada: sin respuestas).
- **Diagramas Mermaid** en las carpetas de herencia, encadenamiento, login, CLI, git y externos.
- **Documentación del equipo** relacionada con las carpetas de la API (`carpetas:` en su cabecera).
- Etiquetas, búsqueda en español, tooltips de glosario y fecha de actualización de cada página (de Yaak o del último commit de su fuente).

## Notas

- `generado/` no se versiona: tras clonar el repositorio, `docs-site/update-docs.sh --serve` lo
  reconstruye.
- Yaak solo sincroniza los archivos de la raíz del repositorio, así que `docs-site/` no interfiere
  con el workspace.
- La Info de Yaak cita `docs-site/update-docs.sh`: por eso el punto de entrada sigue en esa ruta.
- El mismo patrón sirve para una colección de Postman: su descripción también es Markdown, así que
  el enlace `> **Documentación:** [...](...)` se muestra igual.
