# Los Bronces en el Mapocho: qué pasó y con qué datos se decidió

Línea de tiempo y catálogo de fuentes. Página: [fundaciondatapublica.org/mapocho](https://fundaciondatapublica.org/mapocho/).

> **Borrador en revisión.** Lo publica la Fundación Data Pública para que se pueda revisar y corregir mientras se construye.

Reunimos la información disponible sobre los vertimientos de la faena Los Bronces (Anglo American Sur) a la cuenca del Mapocho desde noviembre de 2026, y los antecedentes que ayudan a explicarlos. Lo hacemos pensando en organizaciones y equipos jurídicos que necesitan saber qué documentos existen, quién los tiene y qué falta por conocer.

## Qué hay

| Archivo | Contenido |
|---|---|
| [linea-de-tiempo/](linea-de-tiempo/README.md) | Los hechos día por día, cada uno con su fuente |
| [catalogo/fuentes.csv](catalogo/fuentes.csv) | Las fuentes, con tema, institución, fecha, enlace y estado |
| [catalogo/expedientes-sma.csv](catalogo/expedientes-sma.csv) | Cada documento de cinco expedientes de la Superintendencia del Medio Ambiente (SMA), con enlace de descarga |
| [tramites/](tramites/README.md) | Cómo avanza cada investigación, sanción y causa, con sus próximas fechas |
| [modelo/](modelo/README.md) | Cómo se conectan los datos y a quién le sirven |
| [catalogo/brechas.md](catalogo/brechas.md) | Lo que no encontramos o no pudimos confirmar |
| [datos/manganeso-los-almendros.csv](datos/manganeso-los-almendros.csv) | Manganeso en el Mapocho, en Los Almendros, desde 1995: 83 muestras |
| [DICCIONARIO.md](DICCIONARIO.md) | Qué significa cada columna |
| [METODO.md](METODO.md) | Cómo se construyó y cuáles son sus límites |

## Cómo leerlo

Un enlace comprobado significa que la página respondió en la fecha indicada. No significa que la fundación confirme lo que dice el documento. Los cargos, querellas y demandas son procedimientos en curso, no condenas.

## Trabaja con estos datos

Descarga el archivo que necesites o ábrelo directo desde su enlace. Por ejemplo, en Python:

```python
import pandas as pd
base = "https://raw.githubusercontent.com/fundaciondatapublica/los-bronces/main/"
linea = pd.read_csv(base + "linea-de-tiempo/linea.csv")
linea[linea["tipo"] == "Decisión"][["fecha", "titulo", "datos_o_respuesta"]]
```

En una planilla de cálculo, importa el CSV con codificación UTF-8 y coma como separador.

## Ayúdanos a mejorarlos

Puedes corregir un dato, aportar un documento o ayudar a encontrar lo que falta. Empieza por la [guía para colaborar](CONTRIBUTING.md). Si no usas GitHub, escribe a fundaciondatapublica@proton.me.

No publiques datos personales ni información de salud.

## Licencia

Lo que produce la fundación se comparte con licencia [CC BY-SA 4.0](LICENSE). Los documentos enlazados conservan las condiciones de quien los publicó.
