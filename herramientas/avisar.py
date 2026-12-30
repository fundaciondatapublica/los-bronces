#!/usr/bin/env python3
"""Arma el aviso «Novedades por revisar» con lo que encuentran los programas de seguimiento.

Uso:  python3 herramientas/avisar.py aviso.md
Escribe el archivo solo si hay algo que revisar. No agrega nada a las tablas, salvo la serie de
manganeso, que queda modificada para proponer el cambio en una rama aparte.

El aviso es público: no copia los títulos de los documentos de la SMA, que pueden traer nombres.
"""
import csv, hashlib, pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from zoneinfo import ZoneInfo

R = pathlib.Path(__file__).resolve().parent.parent
SERIE = R / "datos" / "manganeso-los-almendros.csv"
REPO = "https://github.com/fundaciondatapublica/los-bronces"
RAMA = "propuesta-manganeso"
DGA = R / "datos" / "manganeso-informes-dga.csv"


def correr(programa):
    try:
        p = subprocess.run([sys.executable, str(R / "herramientas" / programa)], capture_output=True, text=True, timeout=200)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return 1, "No se pudo revisar: la página tardó demasiado\n"


def serie():
    with SERIE.open(newline="", encoding="utf-8") as f:
        return {x["muestra"]: x for x in csv.DictReader(f)}


def dia(f):
    return "-".join(reversed(f.split("-")))


def manganeso():
    antes, original = serie(), SERIE.read_bytes()
    codigo, _ = correr("extraer_minsal.py")
    if codigo:
        SERIE.write_bytes(original)
        return [], ["Manganeso: la página del Ministerio de Salud no respondió o cambió de formato"]
    ahora = serie()
    faltan = len(antes.keys() - ahora.keys())
    if faltan:
        SERIE.write_bytes(original)
        return [], [f"Manganeso: la fuente ya no muestra {faltan} muestras que sí teníamos. No se propone ningún cambio"]
    lineas = []
    for m, x in ahora.items():
        valor = f"{x['valor_mg_l'].replace('.', ',')} mg/L" if x["valor_mg_l"] else x["estado"]
        if m not in antes:
            lineas.append(f"- [ ] Muestra nueva del {dia(x['fecha'])}: {valor}")
        elif x != antes[m]:
            lineas.append(f"- [ ] La fuente corrigió la muestra del {dia(x['fecha'])}: ahora dice {valor}")
    return lineas, []


def informes():
    """Informes de la DGA nuevos o con resultados que cambiaron. Deja la tabla como estaba."""
    def leer():
        with DGA.open(newline="", encoding="utf-8") as f:
            return {x["muestra"]: x for x in csv.DictReader(f)}
    antes, original = leer(), DGA.read_bytes()
    try:
        codigo, _ = correr("extraer_dga.py")
        ahora = leer()
    finally:
        DGA.write_bytes(original)
    if codigo:
        return [], ["Informes de la DGA: la página no respondió o cambió de formato"]
    lineas, conocidos = {}, {x["informe"] for x in antes.values()}
    for m, x in ahora.items():
        if x != antes.get(m):
            que = "cambió" if x["informe"] in conocidos else "nuevo"
            lineas[x["informe"]] = f"- [ ] Informe {x['informe']} {que}: [abrir el documento]({x['enlace']})"
    fallas = [f"Informes de la DGA: la fuente ya no muestra {len(antes.keys() - ahora.keys())} muestras que sí teníamos"] if antes.keys() - ahora.keys() else []
    return list(lineas.values()), fallas


def main():
    with ThreadPoolExecutor(4) as g:
        a, b, c = g.submit(correr, "seguir_sma.py"), g.submit(correr, "seguir_congreso.py"), g.submit(manganeso)
        d = g.submit(informes)
        (cs, sma), (cc, con), (mn, fallas), (dga, fallas_dga) = a.result(), b.result(), c.result(), d.result()
    fallas += fallas_dga
    docs = []
    for x in re.findall(r"(?m)^  (\S+) · (\S*) · .* · (https://\S+)$", sma):
        docs.append(f"- [ ] Expediente {x[0]}, {dia(x[1]) or 'sin fecha'}: [abrir el documento]({x[2]})")
    docs += [f"- [ ] Expediente nuevo de la faena, que todavía no seguimos: {x}" for x in re.findall(r"(?m)^Expediente que el catálogo no sigue: (\S+)$", sma)]
    camara = [f"- [ ] {x}" for x in re.findall(r"(?m)^((?:Proyecto nuevo|Votación nueva en la Cámara): .+)$", con)]
    for nombre, codigo, salida in (("SMA", cs, sma), ("Cámara", cc, con)):
        f = re.findall(r"(?m)^No se pudo revisar:? (.+)$", salida)
        fallas += [f"{nombre}: {x}" for x in f] or ([f"{nombre}: el programa falló"] if codigo else [])
    if not (docs or camara or mn or dga or fallas):
        print("Sin novedades")
        return
    t = [f"GitHub revisó las fuentes el {datetime.now(ZoneInfo('America/Santiago')):%d-%m-%Y} y encontró esto. **Todavía no cambia nada en los datos ni en la página:** falta que una persona lo revise.", ""]
    if docs:
        t += ["## Superintendencia del Medio Ambiente", "", *docs, ""]
    if camara:
        t += ["## Cámara de Diputadas y Diputados", "", *camara, ""]
    if mn:
        t += ["## Manganeso en Los Almendros", "", *mn, "", f"El cambio está preparado. [Compararlo y aprobarlo]({REPO}/compare/main...{RAMA}?expand=1): botón «Create pull request» y después «Merge pull request».", ""]
    if dga:
        t += ["## Laboratorio Ambiental de la DGA", "", *dga, "", "Para actualizar la tabla: `python3 herramientas/extraer_dga.py`.", ""]
    if fallas:
        t += ["## Lo que no se pudo revisar", "", *[f"- {x}" for x in fallas], "", "Si se repite varios días, hay que mirar la fuente a mano.", ""]
    t += ["## Qué hacer", "", "1. Abre cada enlace y comprueba qué dice.", "2. Si corresponde, agrégalo a su tabla, como explica la [guía](" + REPO + "/blob/main/CONTRIBUTING.md). Al quedar en la rama principal, la página se actualiza sola.",
          "3. No escribas aquí nombres de personas ni datos personales: este aviso es público.", "", "El aviso se cierra solo cuando no queda nada pendiente."]
    texto = "\n".join(t)
    marca = hashlib.sha1("\n".join(docs + camara + mn + dga + fallas).encode()).hexdigest()[:10]
    pathlib.Path(sys.argv[1]).write_text(texto + f"\n\n<!-- marca:{marca} -->\n", encoding="utf-8")
    print(texto)


if __name__ == "__main__":
    main()
