#!/usr/bin/env python3
"""Escribe tramites/README.md a partir de las tablas."""
import csv, pathlib

R = pathlib.Path(__file__).resolve().parent.parent


def tabla(p):
    with (R / p).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fecha(d):
    return "-".join(reversed(d.split("-"))) if d else "Sin fecha"


t, c, o = tabla("tramites/tramites.csv"), tabla("tramites/congreso.csv"), tabla("modelo/obligaciones.csv")
hitos = [(x["fecha_proximo"], x["proximo_hito"], x["tramite"], x["enlace"]) for x in t if x["fecha_proximo"]]
hitos += [(x["fecha_proximo"], x["proximo_hito"], x["proyecto"], x["enlace_estado"]) for x in c if x["fecha_proximo"]]
hitos += [(x["vence"], x["que_debe_hacer_la_empresa"] + (" (fecha calculada)" if x["calculo_propio"] == "Sí" else ""),
           x["quien_ordena"], x["enlace"]) for x in o if x["vence"]]
m = ["# Cómo avanza cada trámite", "",
     f"**Última revisión:** {fecha(max(x['revisado'] for x in t + c + o))}. Son procedimientos en curso: ninguno es una condena.",
     "", "## Fechas y plazos", "", "| Fecha | Qué pasa o qué vence | Trámite u organismo |", "|---|---|---|"]
m += [f"| {fecha(a)} | [{b}]({e}) | {d} |" for a, b, d, e in sorted(hitos)]
m += ["", "## Investigaciones, sanciones y causas", "", "| N° | Trámite | Organismo | Estado | Último movimiento | Respaldo |", "|---|---|---|---|---|---|"]
m += [f"| {x['id']} | [{x['tramite']}]({x['enlace']}) | {x['organismo']} | {x['estado']} | {fecha(x['fecha_ultimo'])}: {x['ultimo_movimiento']} | {x['respaldo']} |" for x in t]
m += ["", "## Proyectos de ley", "", "| N° | Boletín | Proyecto | Estado | Respaldo |", "|---|---|---|---|---|"]
m += [f"| {x['id']} | {x['boletin'] or 'Sin confirmar'} | [{x['proyecto']}]({x['enlace_estado']}) | {x['estado']} | {x['respaldo_estado']} |" for x in c]
m += ["", "## Más detalle", "", "- [bitacora.csv](bitacora.csv): qué pasó en cada fecha.",
      "- [obligaciones.csv](../modelo/obligaciones.csv): lo que cada autoridad ordenó a la empresa.",
      "- [solicitudes.csv](solicitudes.csv): las solicitudes de información de la fundación. Todavía no hay ninguna.",
      "- [El modelo de datos](../modelo/README.md): cómo se conectan las tablas y a quién le sirven.", "",
      "Esta página se genera con `python3 herramientas/vista.py`. No se edita a mano.", ""]
(R / "tramites/README.md").write_text("\n".join(m), encoding="utf-8")
