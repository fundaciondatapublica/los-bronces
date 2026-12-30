#!/usr/bin/env python3
"""Lee los informes del Laboratorio Ambiental de la DGA y arma la tabla de manganeso por punto,
con los análisis que cada informe todavía marca como pendientes.
Uso: python3 herramientas/extraer_dga.py [informes.json]"""
import csv, json, pathlib, sys, urllib.parse, urllib.request

BASE = "https://sniaqa.mop.gob.cl/informes-laboratorio-ambiental/"
R = pathlib.Path(__file__).resolve().parent.parent
SALIDA = R / "datos" / "manganeso-informes-dga.csv"
if len(sys.argv) > 1:
    texto = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
else:
    pedido = urllib.request.Request(BASE + "api/datos/informes.json", headers={"User-Agent": "Mozilla/5.0"})
    texto = urllib.request.urlopen(pedido, timeout=60).read().decode("utf-8")
iso = lambda f: "-".join(reversed(f.split("-")))
filas = []
for x in json.loads(texto)["informes"]:
    marcas = {o["simbolo"] for o in x["observaciones"] if "PENDIENTE" in o["texto"].upper() or "EN PROCESO" in o["texto"].upper()}
    for i, e in enumerate(x["estaciones"]):
        def valor(clave):
            v = next((p["valores"][i] for p in x["parametros"] if p["nombre"] == clave), "")
            v = v.replace(" ", "").replace(",", ".")
            return v if v.lstrip("<").replace(".", "", 1).isdigit() else ""
        faltan = []
        for p in x["parametros"]:
            nombre = p["nombre"].split(" · ")[0]
            if p["valores"][i] in marcas and nombre not in faltan:
                faltan.append(nombre)
        filas.append([f"{x['numero']}-{e['n']}", x["numero"], iso(x["fechaEmision"]), iso(e["fecha"]), e["hora"], e["corto"],
                      valor("Manganeso (Mn)"), valor("Manganeso disuelto"), "; ".join(faltan), BASE + urllib.parse.quote(x["archivo"])])
if not filas:
    sys.exit("La fuente no trae informes")
filas.sort(key=lambda f: (f[3], f[4].zfill(5), f[0]))
with SALIDA.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["muestra", "informe", "emitido", "fecha", "hora", "punto", "manganeso_total_mg_l", "manganeso_disuelto_mg_l", "analisis_pendientes", "enlace"])
    w.writerows(filas)
print(len({f[1] for f in filas}), "informes,", len(filas), "muestras, de", filas[0][3], "a", filas[-1][3])
