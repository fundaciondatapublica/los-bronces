# Línea de tiempo

[linea.csv](linea.csv) reúne en una sola tabla lo que ocurrió en el río, las decisiones del Estado, la justicia y la política, los pedidos de datos y los dichos de autoridades en ejercicio.

| Columna | Qué guarda |
|---|---|
| `id` | Identificador permanente. No se reutiliza |
| `fecha` | Día en que ocurrió el hecho o fecha del documento. Si `fecha_de_la_nota` dice «Sí», ese día no se conoce y se usa el de la nota |
| `fecha_prensa` | Día en que se publicó la nota de prensa enlazada. Vacío si la fuente no es prensa |
| `comuna` | Comuna donde ocurrió el hecho, o la del municipio que actuó. Varias se separan con punto y coma. Vacía si no corresponde a una comuna o no lo sabemos |
| `institucion` | Organismo, empresa o entidad que actuó, habló, midió o informó. Varias se separan con punto y coma |
| `fuente` | Documentos del catálogo (LB) que respaldan el hecho. Varios se separan con punto y coma. Vacía si la única fuente es la nota o página de `enlace` |
| `tramite` | Trámites (T) de los que el hecho es un paso, o cuyos documentos lo recogen. Varios se separan con punto y coma. Vacía si no encontramos ninguno |
| `tipo` | Río, Decisión, Justicia y política, Pedido de datos o Dicho |
| `actor` | Quién actuó, según su lugar en el Estado o fuera de él |
| `titulo`, `detalle` | El hecho en lenguaje claro. En los dichos, la cita textual |
| `datos_o_respuesta` | En las decisiones, si encontramos los datos o documentos; en los pedidos, si hubo respuesta; en los dichos, el medio |
| `enlace`, `respaldo` | La fuente y si es oficial, de prensa o de la empresa |

Criterios: las citas se cotejaron palabra por palabra con la nota original. Solo se incluyen dichos de quienes ejercen un cargo público, de cualquier sector. «No encontramos» no prueba que algo no exista.
