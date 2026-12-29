# Cómo colaborar

Este repositorio reúne lo que se sabe, con su fuente, sobre los vertimientos de Los Bronces al Mapocho. Puedes ayudar sin saber programar.

## Cuatro formas de empezar

1. **Corregir un dato.** Usa el formulario [Corregir un dato](https://github.com/fundaciondatapublica/los-bronces/issues/new?template=1-corregir.yml) e indica su identificador, por ejemplo `L-034` o `LB-012`.
2. **Aportar un documento.** Si tienes el enlace a un documento público que no está en el [catálogo](catalogo/fuentes.csv), usa [Aportar un documento](https://github.com/fundaciondatapublica/los-bronces/issues/new?template=2-documento.yml).
3. **Encontrar lo que falta.** La [lista de brechas](catalogo/brechas.csv) dice qué buscamos y quién podría tenerlo. Elige una y cuenta en un formulario qué encontraste, aunque sea que no está.
4. **Usar los datos.** Haz un gráfico, un mapa o un análisis y [cuéntanos](https://github.com/fundaciondatapublica/los-bronces/issues/new?template=3-uso.yml). Saber para qué sirven nos ayuda a mejorarlos.

También hace falta reemplazar fuentes de prensa por documentos oficiales. Son las filas de la [línea de tiempo](linea-de-tiempo/linea.csv) que dicen «Prensa» en la columna `respaldo`.

Sin cuenta de GitHub, escribe a fundaciondatapublica@proton.me.

## Qué se acepta

- Hechos con un enlace que cualquiera pueda abrir y con su fecha.
- Documentos oficiales antes que prensa. La prensa sirve para orientar.
- Lenguaje de hechos: una investigación, un cargo o una querella no son una condena.
- Aportes de cualquier sector, con las mismas reglas.

No se aceptan datos personales, información de salud, testimonios ni documentos obtenidos sin autorización. **Lo que se escribe aquí es público.** Si tienes dudas sobre un documento, escríbenos antes y no lo subas.

## Qué pasa después

Una persona del equipo revisa cada aporte contra su fuente. Si entra, queda anotado en [CAMBIOS.md](CAMBIOS.md); si no entra, explicamos por qué. Somos un equipo pequeño y no podemos prometer un plazo.

## Si propones un cambio directo

1. Edita el CSV sin cambiar los identificadores ni el orden de las columnas. El [diccionario](DICCIONARIO.md) explica cada una.
2. Para una fila nueva, usa el número siguiente. Los identificadores no se reutilizan.
3. Ejecuta `python3 herramientas/validar.py`. Debe decir «Modelo válido».
4. Abre un *pull request* con la fuente de cada cambio.

Al colaborar aceptas que tu aporte se comparta con la licencia [CC BY-SA 4.0](LICENSE).

## Trato

Discutimos datos y documentos, no personas. Retiramos los mensajes con insultos, acusaciones sin fuente o datos de terceros.
