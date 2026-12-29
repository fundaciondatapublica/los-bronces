#!/usr/bin/env python3
"""Escribe linea-de-tiempo/README.md a partir de sus cuatro tablas."""
import csv, pathlib

L = pathlib.Path(__file__).resolve().parent.parent / "linea-de-tiempo"
t = lambda n: list(csv.DictReader((L / f"{n}.csv").open(newline="", encoding="utf-8")))
f = []
for x in t("hitos"):
    f.append((x["fecha"], 0, "Hito", x["que_paso"] + (f" ({x['cifra']})" if x["cifra"] else "") + f". Lo afirma: {x['quien_lo_afirma']}", x["enlaces"].split("; ")[0], x["respaldo"], x["id"]))
for x in t("decisiones"):
    f.append((x["fecha"], 1, "**Decisión**", f"**{x['organismo']}:** {x['decision']}. Datos que cita: {x['datos_que_cita'] or 'ninguno'}. ¿Publicados? {x['datos_publicados']}", x["enlace"], x["respaldo"], x["id"]))
for x in t("pedidos"):
    f.append((x["fecha"], 2, "Pedido de datos", f"{x['quien_pide']} pide a {x['a_quien']}: {x['que_pide']}. Respuesta: {x['respuesta'].lower()}", x["enlace"], x["respaldo"], x["id"]))
for x in t("dichos"):
    f.append((x["fecha"], 3, "Dicho", f"{x['quien']}: «{x['cita']}»", x["enlace"], "Prensa", x["id"]))
m = ["# Línea de tiempo: decisiones y datos", "",
     "> **Borrador.** Que un dato figure como «no encontrado» no prueba que no exista. Las citas y cifras con «No» en la columna `cotejado` de cada tabla deben revisarse en su fuente antes de usarse. Que dos hechos aparezcan juntos no significa que uno cause el otro.", "",
     "| Fecha | Tipo | Qué pasó | Respaldo | N° |", "|---|---|---|---|---|"]
for a, _, b, c, e, r, i in sorted(f, key=lambda x: (x[0] or "9999", x[1])):
    m.append(f"| {'-'.join(reversed(a.split('-'))) if a else 'Sin fecha'} | {b} | {c.replace('|', '/')} | [{r}]({e}) | {i} |")
(L / "README.md").write_text("\n".join(m) + "\n", encoding="utf-8")
print(len(f), "hechos")
