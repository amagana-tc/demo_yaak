---
tags:
- 8. Secretos cifrados
---

# :material-lock: 8. Secretos cifrados

## Objetivo
Mostrar cómo Yaak protege valores sensibles para poder compartir el workspace (por ejemplo en git) sin exponer secretos.

## Conceptos
- `secure(...)` guarda el valor cifrado (ChaCha20-Poly1305). En el YAML de la carpeta sincronizada solo aparece el texto cifrado.
- Al activar el cifrado se crea una **clave de workspace** (formato `YKV2DK-...`). Hay que guardarla: es necesaria para descifrar en otro equipo.
- Con el cifrado activo, los campos sensibles (cabecera `Authorization`, contraseñas de auth, valores de variables de entorno) se cifran por defecto.
- Si un entorno compartible tiene valores sin cifrar, Yaak muestra un aviso.

Este workspace ya tiene el cifrado activado.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Usar un secreto cifrado](usar-un-secreto-cifrado.md)**

    ---

    Ver el antes y el después de cifrar un valor.

</div>
