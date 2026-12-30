# Cambios

## Cada hecho con su fuente y su trámite, 30-12-2026

- `linea.csv` suma las columnas `fuente` (52 hechos) y `tramite` (42 hechos). En los otros 48, la única fuente es la nota de prensa enlazada.
- Un hecho se une a un trámite solo si es un paso de ese trámite o si sus documentos lo recogen.
- Se suman al catálogo 15 documentos que la línea ya citaba (LB-068 a LB-082). LB-080, del INDH, no respondió al comprobarlo.
- Se suman tres trámites: cierre de bocatomas (T-15), querella del Gobierno (T-16) y querella de los municipios (T-17).
- T-13: la emergencia agrícola se decretó el 19 de diciembre, según el Gobierno. Antes decíamos 20, el día de la nota de prensa.
- L-070: la querella la ingresó el delegado presidencial metropolitano, según La Tercera.

## Columnas nuevas y estudios encargados, 30-12-2026

- `linea.csv` suma tres columnas al final, sin cambiar las anteriores: `fecha_prensa` (día de la nota enlazada), `comuna` e `institucion`. Con `fecha`, cada hecho distingue cuándo ocurrió y cuándo salió en prensa.
- `comuna` está en 28 hechos: dónde ocurrió, o la del municipio que actuó. El resto queda vacío porque no corresponde a una comuna o no la sabemos.
- `fuentes.csv` suma el tipo «Estudio encargado», para informes técnicos que una institución pide a otra. La nota dice quién lo encargó, quién lo hizo y quién lo cuestiona. LB-065 pasa de «Oficial» a este tipo.

## Fechas de los hechos con prensa, 30-12-2026

Revisamos los 53 hechos que citan prensa para separar el día del hecho del día de la nota.

- Cambian de día: L-022 (del 12 al 11 de diciembre), L-054 (del 21 al 20), L-072 (del 24 al 23) y L-079 (del 26 al 23). También cambia su enlace, para que muestre la fecha.
- L-013, L-021, L-061, L-066, L-084, L-088 y L-093: la fecha es la del hecho; se quita el aviso «fecha de la nota».
- L-057: la fecha es la de la nota; no sabemos qué día murieron los animales.
- L-001: se aclara que el 20 de mayo de 2025 es el día en que la DGA recibió la denuncia. Cambia su enlace.
- L-067: cambia el enlace por uno que indica el día de la votación.
- Dieciséis hechos siguen con la fecha de la nota, porque la prensa no precisa el día.

## Fecha de L-067, 30-12-2026

- L-067: la Cámara votó el 22 de diciembre (resolución 317, sesión 110ª), no el 23, que es la fecha de la nota de prensa.

## Fuentes de origen, 30-12-2026

- L-007, L-033 y L-062 pasan de prensa a una fuente oficial. L-090 y L-091, al reporte que la empresa entregó a la SMA.
- L-090: se suma el manganeso total de la muestra, 95,25 mg/L. Antes solo aparecía el disuelto, 32,85.
- L-062: cambia el detalle para que diga lo que dice la resolución 3562. L-091: se retira un cálculo de volumen hecho por la prensa.

## Línea de tiempo, 30-12-2026

- L-073: la fuente pasa de prensa a la nota oficial del INDH. La fecha es el 23 de diciembre, día del envío según [otra nota del Instituto](https://www.indh.cl/indh-valparaiso-oficio-calidad-agua-y-medidas/); antes decíamos 24.

## Decreto de alerta sanitaria, 30-12-2026

- Gracias a un aporte recibido por correo, se suma el decreto supremo 100 (LB-067) y se cierra B-05.
- Corrección en L-035: el decreto es del 19 de diciembre y se publicó el 22. Antes decíamos que tenía fecha del 22.
- Se revisan otra vez siete faltantes (B-04, B-10, B-11, B-12, B-15, B-18 y B-19) y las ediciones del Diario Oficial del 19 al 30 de diciembre. No encontramos esos documentos.

## Expedientes de la SMA, 30-12-2026

- Expediente MP-018-2026: se suma el documento 14, carta de la empresa del 29 de diciembre con su reporte diario. El archivo publicado trae la carta, sin los anexos que menciona.

## Lo que falta, 30-12-2026

- Se suman B-15 a B-20: documentos que la línea de tiempo ya decía no haber encontrado y que faltaban en esta lista.

## Informes de la DGA, 30-12-2026

- Gracias a un aporte ciudadano, se revisaron de nuevo los informes del Laboratorio Ambiental de la DGA. Ya son 41.
- Nueva tabla con el manganeso de las 136 muestras, en `datos/manganeso-informes-dga.csv`. Antes solo estaba la serie de Los Almendros.
- Se suman L-096 a L-100, con las mediciones junto a la faena.
- B-02: los informes están publicados. Se corrige la lista de los que tienen resultados pendientes: son nueve, no cuatro.
- La revisión diaria ahora también vigila estos informes.

## Línea de tiempo, 30-12-2026

- Se suman seis hechos, L-090 a L-095: muestra de manganeso disuelto del 20 de diciembre, escurrimiento informado el 27, solicitud de más plazo de la empresa, rechazo del Gobierno al Estado de Catástrofe y dichos del gobernador y del ministro de Minería. Cinco tienen respaldo de prensa y uno, oficial.

## Datos, 30-12-2026

- Expediente D-310-2026: se suma el documento 17, copia de la resolución 3562 que renueva la paralización. El hecho ya estaba en L-081.

## Herramientas, 30-12-2026

- Se activa la revisión diaria, que avisa de novedades y no cambia los datos por su cuenta.
- El README explica qué aporta este repositorio junto a otras iniciativas y cómo se mantiene al día.

## 1.0.2, 30-12-2026

- L-005: precisa que la SMA describe descargas de solución ácida y neutralizada, no solo neutralizada.
- L-081: suma los 17 derrames que cuenta la resolución de la SMA.
- L-064: atribuye a Sernageomin el motivo de la clausura.
- Tres títulos de prensa del catálogo quedan en lenguaje neutro.
- El método aclara que la línea de tiempo incluye dichos de autoridades.
- Se actualiza el resumen de trámites, que había quedado atrás de su tabla.
- Se suman el diccionario de datos, la guía para colaborar y los formularios.

## 1.0.1, 29-12-2026

- L-004: el título atribuye al CDE la demora en el aviso a Aguas Andinas. Antes lo daba como un hecho.
- L-034: precisa que 32,4 mg/L corresponde a una muestra de la DGA y no necesariamente al máximo del día.
- L-058: suma el segundo delito de la querella del CDE.
- Se precisa que la mina es de Anglo American Sur, controlada por Anglo American.
- LB-066: se suma el Observatorio Ciudadano Río Mapocho a las fuentes.

## 1.0.0, 29-12-2026

- Primera versión con la línea de tiempo.
