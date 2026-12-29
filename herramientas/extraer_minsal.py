#!/usr/bin/env python3
"""Extrae el manganeso total del río Mapocho en Los Almendros desde la vigilancia de Minsal y DGA.
Los datos vienen dentro de la página; se leen como JSON, sin ejecutar su código.
Uso: python3 herramientas/extraer_minsal.py [archivo.html]"""
import csv, json, pathlib, sys, urllib.request

URL = "https://repositoriodeis.minsal.cl/Publicaciones/vigilancia_calidad_de_aguas.html"
PUNTO = "Río Mapocho en Los Almendros"
R = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) > 1:
    s = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
else:
    s = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read().decode("utf-8")
i = s.index("const {M:M0")
o, _ = json.JSONDecoder().raw_decode(s, s.index("=", i) + 1)
k = {j for j, x in enumerate(o["S"]) if x[0] == "Manganeso" and x[1] == "total" and x[2] == "mg/L" and x[3].startswith("Superficial")}
filas = sorted((o["M"][m][6], o["M"][m][1], o["M"][m][0], v if v is not None else "", o["E"][e], l if l is not None else "", o["S"][p][6])
               for m, p, e, v, l in o["R"] if p in k and o["M"][m][5] == PUNTO)
with (R / "datos/manganeso-los-almendros.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["fecha", "muestra", "institucion", "valor_mg_l", "estado", "limite_cuantificacion_mg_l", "norma_riego_mg_l"])
    w.writerows(filas)
print(len(filas), "muestras, de", filas[0][0], "a", filas[-1][0])
