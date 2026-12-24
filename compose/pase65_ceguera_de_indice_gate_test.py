#!/usr/bin/env python3
"""Controles de regresion de la puerta de ceguera de indice del pase 65.

Incluye CONTROLES NEGATIVOS que exigen que la puerta NO se dispare donde no
debe. La flota ya perdio una puerta por marcar contenido correcto (travel,
titular 3): una puerta que señala lo bueno se apaga, y apagarla es perderla.
"""
import importlib.util
import os
import sys

_AQUI = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "p65", os.path.join(_AQUI, "pase65_ceguera_de_indice_gate.py"))
p65 = importlib.util.module_from_spec(_spec)
sys.modules["p65"] = p65
_spec.loader.exec_module(p65)

FALLOS = []


def ok(cond, nombre):
    print(("  [OK]   " if cond else "  [ROJO] ") + nombre)
    if not cond:
        FALLOS.append(nombre)


print("— clasificacion: los cuatro estados —")
ok(p65.clasificar(b_halla=True, a_sirve=True) == p65.VIVA,
   "B halla + A sirve => VIVA")
ok(p65.clasificar(b_halla=False, a_sirve=True) == p65.CIEGA,
   "B no halla + A sirve => CIEGA (el tercer estado del pase 64)")
ok(p65.clasificar(b_halla=False, a_sirve=False,
                  a_error="fatal: could not read Username for 'https://github.com'") == p65.INDETERMINADA,
   "pide credencial => INDETERMINADA, nunca MUERTA")
ok(p65.clasificar(b_halla=False, a_sirve=False,
                  a_error="GitHub access to this repository is not enabled (HTTP 403)") == p65.NO_PERMITIDA,
   "403 => NO_PERMITIDA: una NEGATIVA no es una AUSENCIA")

print("— control negativo: la puerta NO puede inventar muerte —")
ok(p65.clasificar(b_halla=False, a_sirve=True) != "MUERTA",
   "jamas se devuelve MUERTA por ausencia en B")
ok("MUERTA" not in (p65.VIVA, p65.CIEGA, p65.NO_PERMITIDA, p65.INDETERMINADA),
   "el vocabulario de estados no contiene MUERTA siquiera")

print("— tasas: denominador obligatorio —")
ok(p65.tasa(33, 1713) == 1.93, "33/1713 = 1,93 %")
ok(p65.tasa(27, 33) == 81.82, "27/33 = 81,82 % de los discordantes estan VIVOS")
ok(p65.tasa(77, 1713) == 4.5, "archivados 77/1713 = 4,5 %")
try:
    p65.tasa(1, 0)
    ok(False, "una tasa sin denominador debe reventar")
except ValueError:
    ok(True, "una tasa sin denominador revienta en vez de publicarse")

print("— precision de pagina (travel 83-L1) —")
ok(p65.precision_de_pagina(["open-gsd/gsd-core", "SWE-agent/mini-swe-agent",
                            "lintsinghua/DeepAudit"], "ai-verify") == 0.0,
   "'ai-verify' sobre 3 nombres leidos: precision 0 %")
ok(p65.precision_de_pagina(["aiverify-foundation/aiverify",
                            "aiverify-foundation/moonshot"], "aiverify") == 100.0,
   "CONTROL POSITIVO: 'aiverify' sobre el dueño real: precision 100 %")
try:
    p65.precision_de_pagina([], "lo que sea")
    ok(False, "sin nombres leidos debe reventar")
except ValueError:
    ok(True, "sin nombres leidos revienta: una cota sin precision no se publica")

print("— el snapshot se clasifica entero —")
ok(p65.main() == 0, "main() sobre el snapshot medido devuelve VERDE")

print(f"\n{'VERDE' if not FALLOS else 'ROJO: ' + ', '.join(FALLOS)}  "
      f"({len(FALLOS)} fallos)")
raise SystemExit(1 if FALLOS else 0)
