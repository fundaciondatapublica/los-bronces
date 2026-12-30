# Diccionario de datos

Qué guarda cada columna. Los archivos son CSV en UTF-8, separados por comas, con fechas AAAA-MM-DD.

## [catalogo/fuentes.csv](catalogo/fuentes.csv)

66 filas.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente (LB-001). No se reutiliza |
| `tema` | Causa, agua, salud, ecosistemas, economía y comunidades, o antecedentes |
| `tipo` | Oficial, empresa, prensa, iniciativa independiente o estudio encargado. En este último, la nota dice quién lo encargó, quién lo hizo y quién lo cuestiona |
| `institucion` | Quién publica el documento |
| `titulo` | De qué trata, en palabras de la fundación. No siempre es el título original |
| `fecha` | La del documento. Vacía si no aparece o no la confirmamos |
| `formato` | Web, PDF, planilla u otro |
| `enlace` | Dirección del documento |
| `estado_enlace` | Si la página respondió al comprobarla |
| `comprobado` | Fecha de esa comprobación |
| `nota` | Aclaraciones |

## [catalogo/expedientes-sma.csv](catalogo/expedientes-sma.csv)

130 filas.

| Columna | Qué guarda |
|---|---|
| `expediente` | Expediente de la SMA (por ejemplo, D-310-2026) |
| `numero` | Número del documento dentro del expediente |
| `documento` | Título del documento, con las personas citadas reemplazadas por su función |
| `tipo` | Clase de documento |
| `fecha` | Fecha del documento |
| `enlace` | Descarga directa |
| `indice_consultado` | Fecha en que se leyó el índice |

## [catalogo/brechas.csv](catalogo/brechas.csv)

20 filas.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente (B-01) |
| `tema` | El mismo tema que en fuentes |
| `que_falta` | El dato o documento que buscamos |
| `organismo` | Quién podría tenerlo |
| `tramite` | Trámite relacionado, si existe |
| `estado` | Abierta, En parte o Encontrada |
| `revisado` | Última revisión |

## [tramites/tramites.csv](tramites/tramites.csv)

14 filas.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente (T-01) |
| `tramite` | Nombre del procedimiento o causa |
| `organismo` | Quién lo lleva |
| `inicio` | Fecha de inicio |
| `estado` | En qué va |
| `fecha_ultimo` | Fecha del último movimiento |
| `ultimo_movimiento` | Qué pasó en esa fecha |
| `proximo_hito` | Qué viene |
| `fecha_proximo` | Fecha de lo que viene |
| `respaldo` | Si la fuente es oficial o de prensa |
| `enlace` | Dirección de la fuente |
| `nota` | Aclaraciones |
| `revisado` | Última revisión |

## [tramites/bitacora.csv](tramites/bitacora.csv)

25 filas.

| Columna | Qué guarda |
|---|---|
| `fecha` | Día del movimiento |
| `tramite` | Trámite al que pertenece |
| `que_paso` | Qué pasó |
| `enlace` | Dirección de la fuente |

## [tramites/congreso.csv](tramites/congreso.csv)

7 filas.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente (C-01) |
| `boletin` | Número de boletín |
| `proyecto` | De qué trata |
| `camara_origen` | Dónde ingresó |
| `ingreso` | Fecha de ingreso |
| `estado` | En qué va |
| `proximo_hito` | Qué viene |
| `fecha_proximo` | Fecha de lo que viene |
| `relacion` | Cómo se relaciona con el caso |
| `ultima_votacion` | Resultado de la última votación |
| `respaldo_estado` | Si el estado viene de fuente oficial o de prensa |
| `enlace` | Dirección del proyecto |
| `enlace_estado` | Dirección de la fuente del estado |
| `revisado` | Última revisión |

## [tramites/solicitudes.csv](tramites/solicitudes.csv)

Todavía sin filas.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente |
| `organismo` | A quién se pide |
| `que_se_pide` | Información solicitada |
| `brecha` | Brecha que busca cerrar |
| `fecha_ingreso` | Fecha de ingreso |
| `folio` | Número que asigna el organismo |
| `vence` | Plazo de respuesta |
| `prorroga` | Si el organismo amplió el plazo |
| `respuesta_fecha` | Fecha de la respuesta |
| `resultado` | Qué respondió |
| `enlace_respuesta` | Dirección de la respuesta |

## [modelo/obligaciones.csv](modelo/obligaciones.csv)

14 filas.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente (O-01) |
| `tramite` | Trámite del que nace |
| `quien_ordena` | Autoridad que la ordenó |
| `que_debe_hacer_la_empresa` | Qué se ordenó |
| `plazo` | Plazo, como está escrito |
| `vence` | Fecha de vencimiento. No quiere decir que se haya incumplido |
| `calculo_propio` | «Sí» si la fecha la calculó la fundación |
| `cumplimiento` | Qué se sabe de su cumplimiento |
| `enlace` | Dirección de la fuente |
| `revisado` | Última revisión |

## [modelo/usos.csv](modelo/usos.csv)

9 filas.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente (U-01) |
| `quien` | Público |
| `que_necesita_decidir_o_hacer` | Qué decisión o tarea enfrenta |
| `pregunta` | Pregunta que se haría |
| `tablas` | Tablas que le sirven |
| `que_puede_aportar` | Qué podría aportar |
| `validado` | Si se conversó con ese público |

## [linea-de-tiempo/linea.csv](linea-de-tiempo/linea.csv)

100 filas.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente (L-001). No se reutiliza |
| `fecha` | Día del hecho |
| `tipo` | Río, Decisión, Justicia y política, Pedido de datos o Dicho |
| `actor` | Quién actuó, según su lugar en el Estado o fuera de él |
| `titulo` | El hecho en una frase |
| `detalle` | Contexto. En los dichos, la cita textual |
| `datos_o_respuesta` | En decisiones, si encontramos el respaldo; en pedidos, si hubo respuesta; en dichos, el medio |
| `enlace` | Dirección de la fuente |
| `respaldo` | Oficial, de prensa o de la empresa |
| `fecha_de_la_nota` | «Sí» si la fecha es la de publicación y no la del hecho |
| `fecha_prensa` | Día en que se publicó la nota de prensa enlazada. Vacío si la fuente no es prensa |
| `comuna` | Comuna donde ocurrió el hecho, o la del municipio que actuó. Varias se separan con punto y coma. Vacía si no corresponde a una comuna o no lo sabemos |
| `institucion` | Organismo, empresa o entidad que actuó, habló, midió o informó. Varias se separan con punto y coma |
| `fuente` | Documentos del catálogo (LB) que respaldan el hecho. Varios se separan con punto y coma. Vacía si la única fuente es la nota o página de `enlace` |
| `tramite` | Trámites (T) de los que el hecho es un paso, o cuyos documentos lo recogen. Varios se separan con punto y coma. Vacía si no encontramos ninguno |

## [datos/manganeso-los-almendros.csv](datos/manganeso-los-almendros.csv)

83 filas.

| Columna | Qué guarda |
|---|---|
| `fecha` | Día de la muestra |
| `muestra` | Código de la muestra |
| `institucion` | Quién la tomó |
| `valor_mg_l` | Manganeso, en miligramos por litro |
| `estado` | Si el laboratorio pudo cuantificarlo |
| `limite_cuantificacion_mg_l` | Mínimo que el laboratorio puede cuantificar |
| `norma_riego_mg_l` | Norma de riego: 0,2 |

## [datos/manganeso-informes-dga.csv](datos/manganeso-informes-dga.csv)

136 filas.

| Columna | Qué guarda |
|---|---|
| `muestra` | Informe y número del punto |
| `informe` | Número del informe de ensayo |
| `emitido` | Fecha de emisión del informe |
| `fecha` | Día de la muestra |
| `hora` | Hora de la muestra |
| `punto` | Lugar, como lo nombra el informe |
| `manganeso_total_mg_l` | Manganeso total, en miligramos por litro. «<» indica bajo el límite de detección |
| `manganeso_disuelto_mg_l` | Manganeso disuelto, en miligramos por litro. «<» indica bajo el límite de detección |
| `analisis_pendientes` | Análisis que el informe marca como pendientes o en proceso |
| `enlace` | Informe en PDF |
