# Modelo de datos

> **Propuesta en revisión, versión 0.1.**

El modelo responde tres preguntas: **qué se sabe y con qué documento**, **quién debe hacer qué y cuándo**, y **qué falta saber**.

## Tres capas

**1. Núcleo.** Solo entra lo que tiene un documento o dato que lo respalde.

| Tabla | Qué guarda | Se conecta con |
|---|---|---|
| [fuentes](../catalogo/fuentes.csv) | Páginas, expedientes y bases de datos | |
| [expedientes-sma](../catalogo/expedientes-sma.csv) | Cada documento de los expedientes de la SMA | |
| [tramites](../tramites/tramites.csv) | Investigaciones, sanciones y causas | |
| [bitacora](../tramites/bitacora.csv) | Qué pasó y cuándo | trámites |
| [obligaciones](obligaciones.csv) | Lo que una autoridad ordenó a la empresa y su plazo | trámites |
| [congreso](../tramites/congreso.csv) | Proyectos de ley relacionados | |
| [brechas](../catalogo/brechas.csv) | Lo que no se sabe y qué organismo podría responder | trámites |
| [solicitudes](../tramites/solicitudes.csv) | Lo que la fundación pida por Transparencia | brechas |

**2. Usos.** La tabla [usos](usos.csv) relaciona nueve públicos con la decisión que enfrentan, las tablas que les sirven y lo que podrían aportar. Son hipótesis: ninguna está validada con esas personas.

**3. Prensa.** Irá aparte y nunca será requisito para que el núcleo funcione. Registrará medio, fecha, tema, enlace y a quién se cita, para ver qué se cubre y qué no. No se copiará el texto de las notas. Hoy el núcleo todavía se apoya en prensa donde no encontramos un documento oficial; esas filas dicen «Prensa» y se deben reemplazar.

## Reglas

- Cada hecho lleva enlace y fecha de revisión.
- «Vence» no quiere decir «incumplido». El cumplimiento parte como «Sin verificar».
- Las fechas que calculamos nosotros quedan marcadas.
- No se guardan datos personales.
- La automatización avisa; una persona decide qué entra.

## Lo que viene

Lugares, mediciones y organizaciones, para responder por comuna, canal o pozo. Se agregan cuando un uso validado los necesite.

El archivo [datapackage.json](../datapackage.json) describe las tablas con el estándar Data Package, para que otros las puedan reutilizar. `python3 herramientas/validar.py` comprueba que todo calce.
