#!/usr/bin/env python3
"""Comprueba que las tablas cumplan datapackage.json: columnas, identificadores, relaciones y fechas."""
import csv, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent
paquete = json.loads((R / "datapackage.json").read_text(encoding="utf-8"))
tablas, errores = {}, []
for r in paquete["resources"]:
    with (R / r["path"]).open(newline="", encoding="utf-8") as f:
        filas = list(csv.reader(f))
    campos = [c["name"] for c in r["schema"]["fields"]]
    if filas[0] != campos:
        errores.append(f"{r['name']}: las columnas no coinciden con el modelo")
    for i, x in enumerate(filas[1:], 2):
        if len(x) != len(campos):
            errores.append(f"{r['name']}, fila {i}: número de columnas incorrecto")
    tablas[r["name"]] = [dict(zip(campos, x)) for x in filas[1:]]
for r in paquete["resources"]:
    clave = r["schema"].get("primaryKey")
    valores = [x[clave] for x in tablas[r["name"]]] if clave else []
    if len(valores) != len(set(valores)) or "" in valores:
        errores.append(f"{r['name']}: identificadores repetidos o vacíos")
    for fk in r["schema"].get("foreignKeys", []):
        destino = {x["id"] for x in tablas[fk["reference"]["resource"]]}
        for x in tablas[r["name"]]:
            if x[fk["fields"]] and x[fk["fields"]] not in destino:
                errores.append(f"{r['name']}: {fk['fields']} «{x[fk['fields']]}» no existe")
    for x in tablas[r["name"]]:
        for c in ("revisado", "vence", "fecha_proximo", "fecha_ultimo", "ingreso"):
            if x.get(c) and not re.fullmatch(r"\d{4}-\d\d(-\d\d)?", x[c]):
                errores.append(f"{r['name']}: fecha inválida en {c}: {x[c]}")
# La línea de tiempo admite varios identificadores por celda, separados con punto y coma.
for columna, tabla in (("fuente", "fuentes"), ("tramite", "tramites")):
    destino = {x["id"] for x in tablas[tabla]}
    for x in tablas["linea"]:
        for i in filter(None, x[columna].split("; ")):
            if i not in destino:
                errores.append(f"linea, {x['id']}: {columna} «{i}» no existe")
print("\n".join(errores) or f"Modelo válido: {len(tablas)} tablas, {sum(map(len, tablas.values()))} filas")
sys.exit(bool(errores))
