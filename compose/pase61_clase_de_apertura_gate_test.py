#!/usr/bin/env python3
"""Test del gate del pase 61. Fixtures = TEXTO REAL medido este pase (2026-12-19)."""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pase61_clase_de_apertura_gate import (contar_palabras, familias_nombradas,
                                           tiene_concesion_comercial, campo_spdx_citable)

# Extractos LITERALES de los ficheros medidos (recortados; las cifras de bytes/palabras
# completas viven en el snapshot y se midieron sobre el fichero entero).
TWENTY = """This project is mostly licensed under the GNU Affero General Public License v3.0 (AGPLv3) as described below
1. Certain files are licensed under a commercial license. These files are clearly marked.
2. Certain packages are licensed under the MIT license instead of the AGPLv3.
                    GNU AFFERO GENERAL PUBLIC LICENSE
                       Version 3, 19 November 2007
"""
NOCOBASE = """Updated Date: February 24, 2026
NocoBase License Agreement
NOCOBASE PTE. LTD. a Singaporean Exempt Private Company Limited by Shares
1.2 "Community Edition" refers to the free version of the Software.
1.3 "Commercial Edition" refers to the paid version of the Software.
plugins are licensed under the Apache License Version 2.0
"""
MIT_SOLO = """MIT License

Copyright (c) 2023 DeepSeek

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction.
"""
APACHE_SOLO = """                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/
"""

fallos = []
def chk(nombre, got, exp):
    if got != exp:
        fallos.append(f"{nombre}: esperaba {exp!r}, obtuvo {got!r}")
    print(f"  {'OK ' if got == exp else 'FAIL'} {nombre}: {got!r}")

print("== familias nombradas ==")
chk("twenty -> 2 familias + concesion comercial", familias_nombradas(TWENTY), ["AGPL-3.0", "MIT"])
chk("nocobase -> Apache dentro de acuerdo propietario", familias_nombradas(NOCOBASE), ["Apache-2.0"])
chk("mit solo", familias_nombradas(MIT_SOLO), ["MIT"])
chk("apache solo", familias_nombradas(APACHE_SOLO), ["Apache-2.0"])

print("== concesion comercial ==")
chk("twenty comercial", tiene_concesion_comercial(TWENTY), True)
chk("nocobase comercial", tiene_concesion_comercial(NOCOBASE), True)
chk("mit solo comercial", tiene_concesion_comercial(MIT_SOLO), False)

print("== el campo SPDX, citable o no ==")
chk("twenty NO citable", campo_spdx_citable(TWENTY)[0], False)
chk("nocobase NO citable", campo_spdx_citable(NOCOBASE)[0], False)
chk("apache solo SI citable", campo_spdx_citable(APACHE_SOLO)[0], True)
chk("deepseek: MIT limpio PERO con hermano de modelo -> NO citable",
    campo_spdx_citable(MIT_SOLO, hermano_de_modelo=True)[0], False)
chk("deepseek sin el hermano seria citable", campo_spdx_citable(MIT_SOLO)[0], True)

print("== normalizador declarado (obligacion 73) ==")
chk("contar_palabras('MIT License') == 2", contar_palabras("MIT License"), 2)
chk("no excluye el copyright", contar_palabras("Copyright (c) 2023 DeepSeek"), 4)

snap = pathlib.Path(__file__).resolve().parent / "pase61_clase_de_apertura_snapshot.json"
if snap.exists():
    s = json.loads(snap.read_text())
    print("== snapshot: cifras medidas en la web este pase ==")
    for k, v in s["ficheros_medidos"].items():
        print(f"  {k}: bytes={v['bytes']} palabras={v['palabras']}")
    chk("Apache-2.0 constante en palabras entre DOS ficheros distintos",
        s["ficheros_medidos"]["google-deepmind/gemma:LICENSE"]["palabras"]
        == s["ficheros_medidos"]["aboutcode-org/scancode-toolkit:apache-2.0.LICENSE"]["palabras"], True)
    chk("MIT NO constante bajo ESTE normalizador",
        len({s["ficheros_medidos"]["deepseek-ai/DeepSeek-V3:LICENSE-CODE"]["palabras"],
             s["ficheros_medidos"]["lfai/model_openness_tool:LICENSE"]["palabras"],
             s["ficheros_medidos"]["licensee/licensee:LICENSE.md"]["palabras"]}) > 1, True)

print()
if fallos:
    print(f"FALLOS: {len(fallos)}")
    for f in fallos: print("  -", f)
    sys.exit(1)
print("TODOS LOS TESTS PASAN")
