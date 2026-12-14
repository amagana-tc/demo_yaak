---
title: Gestión de secretos
carpetas:
- fl_demoauth001
- 7. Login y token automático
- fl_demosecur01
- fl_demoplugin1
tags:
- Seguridad
- Documentación
---

# Gestión de secretos

!!! origen-equipo "Documentación del equipo"

    Documento del equipo, fuera de Yaak. Fuente: `documentacion/02-seguridad/gestion-de-secretos.md`.


Cómo manejar contraseñas, tokens y claves en las colecciones sin exponerlos en el repositorio.

!!! danger "Regla principal"

    Ningún secreto se escribe en claro en una petición, un entorno o una Info. Todo lo que está en
    el repositorio lo puede leer cualquiera con acceso a él, también en el historial de git.

## Qué opción usar

```mermaid
flowchart TD
    A{"¿El secreto ya está en<br/>AWS o LastPass?"} -->|AWS Secrets Manager| S["aws.secret(...)<br/>bloque 10"]
    A -->|AWS Parameter Store| P["aws.parameter(...)<br/>bloque 10"]
    A -->|LastPass| L["lastpass.field(...)<br/>bloque 10"]
    A -->|no| B{"¿Se usa a menudo?"}
    B -->|sí| E["secure(...) en una variable<br/>cifrada del entorno · bloque 8"]
    B -->|no, es puntual| PR["prompt.text(password=true)<br/>se pide al enviar · bloque 5"]
```

| Opción | Dónde vive el valor | Ventaja | Inconveniente |
|--------|---------------------|---------|---------------|
| `secure(...)` | Cifrado en el YAML | Funciona sin servicios externos | Hay que compartir la clave del workspace por un canal seguro |
| `aws.secret` / `aws.parameter` | En AWS | Nunca se guarda en el repositorio | Requiere sesión SSO activa |
| `lastpass.field` | En LastPass | Reutiliza el gestor que ya usamos | Requiere sesión de `lpass` |
| `prompt.text(password=true)` | En ningún sitio | Ideal para valores puntuales | Se pide en cada envío |

## Tokens de sesión

Los tokens que se obtienen con un login (bloque 7) no son secretos permanentes: se piden
automáticamente con `response.body.path(...)` y caducan. No hace falta guardarlos.

## Más información

- [Política de acceso a APIs](politica-de-acceso-a-apis.pdf) (PDF)
- [Primeros pasos](../01-guias/primeros-pasos.md)
