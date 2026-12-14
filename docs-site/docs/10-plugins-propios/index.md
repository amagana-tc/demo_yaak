---
tags:
- 10. Plugins propios
---

# :material-puzzle: 10. Plugins propios

!!! origen-api "Documentación de la API · generada desde Yaak"

    Generada desde la **Info de esta carpeta** en Yaak: para cambiarla, edita la Info y regenera.


## Objetivo
Mostrar que Yaak se puede ampliar con plugins propios escritos en TypeScript, y enseñar los que hemos desarrollado.

## Plugins
| Plugin | Funciones | Para qué sirve |
|---|---|---|
| yaak-str-transform | `str.transform`, `str.replace` | Convertir textos entre estilos (camelCase, snake_case, slug...) y buscar/reemplazar con regex |
| yaak-select | `select.choose`, `select.fromEnv` | Mostrar un desplegable al enviar para elegir un valor, con opciones fijas o tomadas de una variable de entorno |
| yaak-aws-secret | `aws.secret` | Leer una clave de un secreto JSON de AWS Secrets Manager |
| yaak-aws-parameter | `aws.parameter` | Leer un parámetro (o una clave dentro de su JSON) de AWS SSM Parameter Store |
| yaak-lastpass-field | `lastpass.field` | Leer usuario, contraseña, URL, notas o un campo personalizado de LastPass |

## Instalación
1. Compilar cada plugin: `npm install` y `npm run build` (o `npx yaak plugin build`) en su carpeta de `yaak_collections/pluggins`.
2. En Yaak: Settings > Plugins > añadir plugin local apuntando a la carpeta del plugin (la que contiene `build/`).
3. Las funciones aparecen en el autocompletado (`${[` o Ctrl+Espacio), igual que las de Yaak.

!!! note "Requisitos de los plugins de secretos"

    - **AWS**: AWS CLI v2 con sesión SSO activa (`aws sso login --profile <perfil>`). En Windows se ejecuta dentro de WSL (distro `Debian` por defecto).
    - **LastPass**: `lpass` con sesión iniciada (`lpass login <email>`), también vía WSL en Windows.
    - Antes de la demo, cambia en las variables de esta carpeta los valores de ejemplo (`aws_*`, `lastpass_entry`) por recursos reales.

!!! danger "Seguridad en la demo"

    Las peticiones de secretos **no envían el valor real** a httpbin.org (es un servicio público): envían solo su hash SHA-256 para demostrar que se ha resuelto. El valor real se ve haciendo clic en la etiqueta (vista previa local).

!!! success "Mensaje clave"

    Si Yaak no tiene una integración, se programa: los plugins de secretos tienen unas 300 líneas y se apoyan en las CLIs que ya usamos.

!!! info "Sobre esta Info"

    Este texto es la **Info de la carpeta** en Yaak, escrito en Markdown normal. Al ejecutar `docs-site/update-docs.sh` se publica como la **página de introducción de la carpeta** en MkDocs (enlace al principio de esta Info). Allí:

    - Las secciones con títulos conocidos ("Por qué está en la demo", "A tener en cuenta", "Sobre esta Info"...) se muestran como **avisos de colores**. Esta misma sección aparece como un aviso azul.
    - Las peticiones de la carpeta aparecen como **tarjetas**, con su método y la primera frase de su Info.
    - Algunas carpetas añaden un **diagrama**.

    Compara esta pestaña con su página para ver la diferencia.

## Contenido

<div class="grid cards" markdown>

-   <span class="http-method http-post">POST</span> **[str.transform: estilos de texto](str-transform-estilos-de-texto.md)**

    ---

    Mostrar str.transform, que convierte un texto a distintos estilos de nomenclatura.

-   <span class="http-method http-post">POST</span> **[str.replace: buscar y reemplazar](str-replace-buscar-y-reemplazar.md)**

    ---

    Mostrar str.replace: reemplazo literal o con expresiones regulares y grupos de captura.

-   <span class="http-method http-get">GET</span> **[select.choose: desplegable al enviar](select-choose-desplegable-al-enviar.md)**

    ---

    Mostrar select.choose: al enviar, Yaak abre un desplegable para elegir un valor de una lista fija. Es un prompt.text con opciones cerradas, sin…

-   <span class="http-method http-get">GET</span> **[select.fromEnv: opciones según el entorno](select-fromenv-opciones-segun-el-entorno.md)**

    ---

    Mostrar select.fromEnv: las opciones del desplegable salen de una variable de entorno, así que cada entorno puede ofrecer una lista distinta sin…

-   <span class="http-method http-get">GET</span> **[aws.secret: AWS Secrets Manager](aws-secret-aws-secrets-manager.md)**

    ---

    Mostrar aws.secret: obtener una clave de un secreto JSON de AWS Secrets Manager en el momento de enviar, sin copiarla a Yaak.

-   <span class="http-method http-get">GET</span> **[aws.parameter: AWS Parameter Store](aws-parameter-aws-parameter-store.md)**

    ---

    Mostrar aws.parameter: leer un parámetro de AWS SSM Parameter Store (también SecureString, que se descifra) y, si su valor es JSON, extraer una clave.

-   <span class="http-method http-get">GET</span> **[lastpass.field: campos de LastPass](lastpass-field-campos-de-lastpass.md)**

    ---

    Mostrar lastpass.field: leer usuario, contraseña, URL, notas o campos personalizados de una entrada de LastPass localizada por expresión regular.

</div>

## Documentación relacionada

<div class="grid cards" markdown>

-   :material-file-document:{ .lg .middle } **[Gestión de secretos](../documentacion/02-seguridad/gestion-de-secretos.md)**

    ---

    Cómo manejar contraseñas, tokens y claves en las colecciones sin exponerlos en el repositorio.

</div>
