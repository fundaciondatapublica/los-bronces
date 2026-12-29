#!/usr/bin/env python3
"""Escribe CITATION.cff y .zenodo.json desde publicacion.json, para que la autoría se corrija en un solo lugar."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
p = json.loads((R / "publicacion.json").read_text(encoding="utf-8"))
q = lambda t: json.dumps(t, ensure_ascii=False)
c = ["cff-version: 1.2.0", 'message: "Si usas estos datos, cítalos así."', "type: dataset", f"title: {q(p['titulo'])}", f"version: {q(p['version'])}",
     f"date-released: {p['fecha']}", "license: CC-BY-SA-4.0", 'url: "https://fundaciondatapublica.org/mapocho/"', 'repository-code: "https://github.com/fundaciondatapublica/los-bronces"']
if p["doi"]: c.append(f"doi: {p['doi']}")
c += ["authors:", '  - name: "Fundación Data Pública"', '    website: "https://fundaciondatapublica.org/"']
for a in p["autores"]:
    c += [f"  - family-names: {q(a['apellido'])}", f"    given-names: {q(a['nombre'])}", '    affiliation: "Fundación Data Pública"']
    if a["orcid"]: c.append(f'    orcid: "https://orcid.org/{a["orcid"]}"')
c += ["keywords:"] + [f"  - {q(k)}" for k in p["palabras_clave"]]
(R / "CITATION.cff").write_text("\n".join(c) + "\n", encoding="utf-8")
z = {"title": p["titulo"], "upload_type": "dataset", "version": p["version"], "publication_date": p["fecha"], "language": "spa", "access_right": "open", "license": "cc-by-sa-4.0",
     "description": p["descripcion"], "keywords": p["palabras_clave"],
     "creators": [{"name": "Fundación Data Pública"}] + [dict({"name": f"{a['apellido']}, {a['nombre']}", "affiliation": "Fundación Data Pública"}, **({"orcid": a["orcid"]} if a["orcid"] else {})) for a in p["autores"]],
     "related_identifiers": [{"identifier": "https://fundaciondatapublica.org/mapocho/", "relation": "isSupplementTo", "scheme": "url"}]}
(R / ".zenodo.json").write_text(json.dumps(z, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("Listo.", "Falta el DOI." if not p["doi"] else "", "Faltan ORCID: " + ", ".join(a["apellido"] for a in p["autores"] if not a["orcid"]) if any(not a["orcid"] for a in p["autores"]) else "")
