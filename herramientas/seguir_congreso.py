#!/usr/bin/env python3
"""Busca en los datos abiertos de la Cámara proyectos nuevos relacionados y votaciones de los que se siguen.

No cubre el Senado ni las sesiones de comisiones: sus sitios bloquean las consultas automáticas.
Solo muestra novedades; una persona decide si se agregan a tramites/congreso.csv.
"""
import csv, datetime, html, pathlib, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://opendata.camara.cl/camaradiputados/WServices/WSLegislativo.asmx/"
DESDE = "2026-11-25"
CLAVES = re.compile(
    r"bronces|mapocho|relave|faena|miner[oa]s?\b|superintendencia del medio ambiente|20\.417|"
    r"evaluaci.n de impacto ambiental|bases generales del medio ambiente|da.o ambiental|"
    r"contaminaci.n de (las )?aguas|c.digo de aguas|regantes", re.I)
TABLA = pathlib.Path(__file__).resolve().parent.parent / "tramites" / "congreso.csv"


def leer(ruta):
    pedido = urllib.request.Request(API + ruta, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pedido, timeout=45) as r:
        return r.read().decode("utf-8", "ignore")


def dato(x, etiqueta):
    m = re.search(rf"<{etiqueta}[^>]*>([^<]*)<", x)
    return html.unescape(m[1]).strip() if m else ""


def main():
    with TABLA.open(newline="", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    seguidos = {x["boletin"]: x["ultima_votacion"] for x in filas if x["boletin"]}
    descartados = set((TABLA.parent / "congreso-descartados.txt").read_text(encoding="utf-8").split())
    anios = range(int(DESDE[:4]), datetime.date.today().year + 1)
    fallas, vistos, novedades = [], 0, 0
    pedidos = [f"{t}?prmAnno={a}" for a in anios for t in ("retornarMocionesXAnno", "retornarMensajesXAnno")]
    pedidos += [f"retornarProyectoLey?prmNumeroBoletin={b}" for b in seguidos]
    with ThreadPoolExecutor(6) as grupo:
        tareas = {p: grupo.submit(leer, p) for p in pedidos}
    for p, t in tareas.items():
        try:
            pagina = t.result()
        except OSError as error:
            fallas.append(f"{p}: {error}")
            continue
        if "prmAnno" in p:
            for x in re.findall(r"(?s)<ProyectoLey>(.*?)</ProyectoLey>", pagina):
                vistos += 1
                b, n = dato(x, "NumeroBoletin"), dato(x, "Nombre")
                if dato(x, "FechaIngreso")[:10] >= DESDE and CLAVES.search(n) and b not in seguidos and b not in descartados:
                    novedades += 1
                    print(f"Proyecto nuevo: {b} · {dato(x, 'FechaIngreso')[:10]} · {n}")
        else:
            b = p.split("=")[1]
            if dato(pagina, "NumeroBoletin") != b:
                fallas.append(f"{b}: la Cámara no devolvió el proyecto")
                continue
            fechas = [dato(v, "Fecha")[:10] for v in re.findall(r"(?s)<VotacionProyectoLey>(.*?)</VotacionProyectoLey>", pagina)]
            ultima = max(fechas, default="")
            if ultima > seguidos[b]:
                novedades += 1
                print(f"Votación nueva en la Cámara: {b} · {ultima}")
    if not vistos:
        fallas.append("la Cámara no devolvió proyectos; puede haber cambiado su servicio")
    print(f"Novedades del Congreso: {novedades}")
    for f in fallas:
        print("No se pudo revisar", f)
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
