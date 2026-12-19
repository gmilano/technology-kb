#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test de la puerta de portabilidad — pase 58. Ejecutar: python3 -I <este fichero>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pase58_portabilidad_gate import (
    evaluar, contratable, clasificar_licencia, nombre_es_vigente,
    ErrorDeAusencia, ATADO, DECLARADO, PROBADO,
)

OK = []
def check(nombre, cond):
    OK.append((nombre, bool(cond)))

# 1. Un solo silicio nunca es portable.
check("un silicio => ATADO",
      evaluar(["cuda"], [], nombres_licencia=["LICENSE"])["estado"] == ATADO)

# 2. Dos silicios sin suite es promesa, no hecho.
check("dos silicios sin suite => DECLARADO",
      evaluar(["cuda", "rocm"], [], nombres_licencia=["LICENSE"])["estado"] == DECLARADO)

# 3. Dos silicios con suite reconocida es hecho.
check("dos silicios + OpenCL-CTS => PROBADO",
      evaluar(["cuda", "rocm"], ["OpenCL-CTS"], nombres_licencia=["LICENSE"])["estado"] == PROBADO)

# 4. El vocabulario exclusivo manda sobre el numero de backends (58-L4).
check("vocabulario exclusivo vence a 3 silicios",
      evaluar(["cuda", "rocm", "sycl"], ["OpenCL-CTS"], vocabulario_usado=["cutlass"],
              nombres_licencia=["LICENSE"])["estado"] == ATADO)

# 5. Tile IR es vocabulario de fabricante aunque la fuente Python no cambie.
check("tile_ir ata aunque la fuente sea Triton",
      evaluar(["cuda", "rocm"], [], vocabulario_usado=["tile_ir"],
              nombres_licencia=["LICENSE"])["estado"] == ATADO)

# 6. Solo PROBADO es contratable.
check("solo PROBADO es contratable",
      contratable(evaluar(["a", "b"], ["SYCL-CTS"], nombres_licencia=["LICENSE"]))
      and not contratable(evaluar(["a", "b"], [], nombres_licencia=["LICENSE"])))

# 7. Una suite inventada no asciende a PROBADO, y avisa.
r7 = evaluar(["a", "b"], ["SuiteInventadaDelProveedor"], nombres_licencia=["LICENSE"])
check("suite no reconocida no asciende y avisa",
      r7["estado"] == DECLARADO and any("no reconocida" in a for a in r7["avisos"]))

# 8. 58-L6: afirmar ausencia sin lista de nombres es un error, no un resultado.
try:
    clasificar_licencia(None)
    check("ausencia sin lista levanta error", False)
except ErrorDeAusencia:
    check("ausencia sin lista levanta error", True)

# 9. Lista vacia SI es una ausencia legitima, con su nota.
et, nota = clasificar_licencia([])
check("lista vacia => SIN_FICHERO con nota", et == "SIN_FICHERO" and "nombres" in nota)

# 10. Cuarta especie: concesion doble que el campo nombra a medias (ZLUDA).
et10, nota10 = clasificar_licencia(["LICENSE-APACHE", "LICENSE-MIT"], campo_api="Apache-2.0")
check("doble fichero => CONCESION_MULTIPLE", et10 == "CONCESION_MULTIPLE" and "UNA de 2" in nota10)

# 11. Obligacion 68: misma HEAD => el nombre no es vigente (ROCm/ROCm).
heads = {"ROCm/ROCm": "63fd8390", "ROCm/legacy-rocm-build": "63fd8390",
         "ROCm/TheRock": "fc68693a"}
vig, motivo = nombre_es_vigente(heads, "ROCm/ROCm")
check("misma HEAD => nombre no vigente", vig is False and "renombrado" in motivo)

# 12. ...y un nombre con HEAD propia si es vigente.
check("HEAD propia => vigente", nombre_es_vigente(heads, "ROCm/TheRock")[0] is True)

fallos = [n for n, ok in OK if not ok]
for n, ok in OK:
    print("%s %s" % ("ok  " if ok else "FALLA", n))
print("\n%d/%d OK" % (len(OK) - len(fallos), len(OK)))
sys.exit(1 if fallos else 0)
