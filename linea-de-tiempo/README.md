# Línea de tiempo

[linea.csv](linea.csv) reúne en una sola tabla lo que ocurrió en el río, las decisiones del Estado, la justicia y la política, los pedidos de datos y los dichos de autoridades en ejercicio.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente. No se reutiliza |
| `fecha` | Día del hecho. Si `fecha_de_la_nota` dice «Sí», es la fecha de publicación |
| `tipo` | Río, Decisión, Justicia y política, Pedido de datos o Dicho |
| `actor` | Quién actuó, según su lugar en el Estado o fuera de él |
| `titulo`, `detalle` | El hecho en lenguaje claro. En los dichos, la cita textual |
| `datos_o_respuesta` | En las decisiones, si encontramos los datos o documentos; en los pedidos, si hubo respuesta; en los dichos, el medio |
| `enlace`, `respaldo` | La fuente y si es oficial, de prensa o de la empresa |

Criterios: las citas se cotejaron palabra por palabra con la nota original. Solo se incluyen dichos de quienes ejercen un cargo público, de cualquier sector. «No encontramos» no prueba que algo no exista.
