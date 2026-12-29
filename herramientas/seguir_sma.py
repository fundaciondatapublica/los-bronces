#!/usr/bin/env python3
"""Busca documentos nuevos en los expedientes de la SMA que sigue el catálogo.

Uso:  python3 herramientas/seguir_sma.py            solo muestra las novedades
      python3 herramientas/seguir_sma.py --guardar  además las agrega al catálogo

No publica nada. Antes de subir los cambios, revisar que los títulos nuevos no traigan nombres de
personas naturales.
"""
import csv, datetime, html, pathlib, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

SNIFA = "https://snifa.sma.gob.cl"
FICHAS = {
    "D-310-2026": "/Sancionatorio/Ficha/4797",
    "MP-016-2026": "/MedidaProvisional/Ficha/536",
    "MP-018-2026": "/MedidaProvisional/Ficha/538",
    "DFZ-2026-3207-XIII-RCA": "/Fiscalizacion/Ficha/1079244",
    "D-305-2024": "/Sancionatorio/Ficha/3981",
}
FAENA = "/UnidadFiscalizable/Ficha/229"
TABLA = pathlib.Path(__file__).resolve().parent.parent / "catalogo" / "expedientes-sma.csv"


def leer(ruta):
    pedido = urllib.request.Request(SNIFA + ruta, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pedido, timeout=40) as r:
        return r.read().decode("utf-8", "ignore")


def texto(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()


def documentos(pagina):
    for fila in re.findall(r"(?s)<tr[^>]*>(.*?)</tr>", pagina):
        enlace = re.search(r'href="(/General/Descargar/\d+)"', fila)
        c = [texto(x) for x in re.findall(r"(?s)<td[^>]*>(.*?)</td>", fila)]
        if not enlace or len(c) < 3:
            continue
        titulo = re.sub(r"(citación a declarar a ).*", r"\1un cargo directivo de la empresa", c[1])
        fecha = next((x for x in c if re.fullmatch(r"\d\d-\d\d-\d{4}", x)), "")
        yield c[0], titulo, c[2], "-".join(reversed(fecha.split("-"))), SNIFA + enlace[1]


def main():
    with TABLA.open(newline="", encoding="utf-8") as f:
        filas = list(csv.reader(f))
    conocidos = {x[5] for x in filas[1:]}
    hoy, nuevas, fallas = datetime.date.today().isoformat(), [], []
    with ThreadPoolExecutor(6) as grupo:
        tareas = {e: grupo.submit(leer, r) for e, r in [*FICHAS.items(), ("faena", FAENA)]}
    for exp in FICHAS:
        try:
            docs = list(documentos(tareas[exp].result()))
        except OSError as error:
            fallas.append(f"{exp}: {error}")
            continue
        if not docs:
            fallas.append(f"{exp}: la página no mostró documentos; puede haber cambiado su formato")
        nuevas += [[exp, *d, hoy] for d in docs if d[4] not in conocidos]
    try:
        otros = set(re.findall(r"\b(?:MP|[DF])-\d{3}-20(?:2[6-9]|[3-9]\d)\b", tareas["faena"].result()))
        for e in sorted(otros - set(FICHAS)):
            print("Expediente que el catálogo no sigue:", e)
    except OSError as error:
        fallas.append(f"faena: {error}")
    print(f"Documentos nuevos: {len(nuevas)}")
    for n in nuevas:
        print(f"  {n[0]} · {n[4]} · {n[2]} · {n[5]}")
    if nuevas and "--guardar" in sys.argv:
        with TABLA.open("a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(nuevas)
        print("Agregados a", TABLA.name)
    for f in fallas:
        print("No se pudo revisar", f)
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
