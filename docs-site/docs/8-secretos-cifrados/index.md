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

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-get">GET</span> **[Usar un secreto cifrado](usar-un-secreto-cifrado.md)**

    ---

    Ver el antes y el después de cifrar un valor.

</div>
