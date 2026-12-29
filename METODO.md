# Método

**Corte:** 29 de diciembre de 2026.

## Qué se incluye

- Documentos y datos de organismos del Estado sobre los vertimientos desde el 25 de noviembre de 2026.
- Antecedentes de la faena: permisos ambientales, fiscalizaciones y sanciones anteriores.
- Comunicados de la empresa, rotulados como su versión.
- Prensa, solo cuando orienta hacia un hecho o un documento que no encontramos en su origen.

No se incluyen testimonios, columnas de opinión ni declaraciones políticas. Los testimonios quedan para otra etapa, con consentimiento y resguardo de datos personales.

## Columnas de `fuentes.csv`

| Columna | Significado |
|---|---|
| `tema` | Causa, agua, salud, ecosistemas, economía y comunidades, o antecedentes |
| `tipo` | Oficial, empresa, prensa o iniciativa independiente |
| `fecha` | La del documento. Vacía si la página no la muestra o no la confirmamos |
| `estado_enlace` | Si la página respondió al comprobarla |
| `comprobado` | Fecha de esa comprobación |

## De dónde salió

- Los expedientes se leyeron del Sistema Nacional de Información de Fiscalización Ambiental (SNIFA). Su índice es del 29 de diciembre y cambia cuando la SMA agrega documentos.
- Parte de los enlaces de prensa viene del registro de fuentes de [bronces-mapocho](https://github.com/juanjoberger/bronces-mapocho), un proyecto personal de un integrante de la fundación, hecho para orientar a la militancia de un partido político. Se volvieron a comprobar uno por uno. No se tomaron sus textos ni sus posturas.
- La búsqueda y el ordenamiento se hicieron con ayuda de inteligencia artificial. Falta la revisión del equipo.

## Límites

- No leímos completos todos los documentos: se comprobó que existen y de qué tratan.
- En los títulos de los expedientes reemplazamos los nombres de personas citadas a declarar por su función.
- No guardamos copias de los documentos. Si una página cambia o se cae, el enlace deja de servir.
