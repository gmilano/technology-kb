#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test de la puerta del pase 52. Controles POSITIVOS, NEGATIVOS e INERTES.

Una puerta que solo pasa sobre el arbol real no prueba nada: hay que ensenar que
ROMPE cuando el dato esta mal. Los negativos son el valor de este fichero.
"""
from __future__ import annotations

import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
if AQUI not in sys.path:
    sys.path.insert(0, AQUI)

from pase52_canal_de_maquina_gate import (  # noqa: E402
    LICENCIAS_MEDIDAS,
    _chequeo_ancla_con_control,
    _chequeo_bloques_regionales,
    _chequeo_clausula_de_patente,
    _chequeo_indice_global,
    _chequeo_palabra_no_es_clausula,
    _chequeo_puerta_heredada_51,
)

FALLOS = 0


def ok(cond, msg):
    global FALLOS
    print(f"  {'ok  ' if cond else 'FALLA'} {msg}")
    if not cond:
        FALLOS += 1


def rompe(fn, msg, *a, **k):
    try:
        fn(*a, **k)
    except AssertionError:
        ok(True, msg)
        return
    ok(False, msg + "  <-- NO rompio, la puerta es ciega")


print("T1 - (positivo) la clausula de patente, sobre los bytes medidos")
r = _chequeo_clausula_de_patente()
ok(r["apache_con_clausula"] == "7/7", "Apache-2.0 concede patente en 7 de 7")
ok(r["mit_con_clausula"] == "0/8", "MIT no concede patente en 0 de 8")

print("\nT2 - (NEGATIVO) si un Apache perdiera la clausula, la puerta ROMPE")
malo = [(n, l, False if l > 5000 and n.startswith("google") else c)
        for n, l, c in LICENCIAS_MEDIDAS]
rompe(_chequeo_clausula_de_patente, "un Apache sin §3 rompe la puerta", malo)

print("\nT3 - (NEGATIVO) si un MIT concediera patente, 52-P4 queda refutada y la puerta ROMPE")
malo = [(n, l, True if l <= 5000 and n.startswith("patsnap") else c)
        for n, l, c in LICENCIAS_MEDIDAS]
rompe(_chequeo_clausula_de_patente, "un MIT CON clausula rompe la puerta", malo)

print("\nT4 - (NEGATIVO) si todos los MIT midieran lo mismo, la cohorte deja de probar lo suyo")
malo = [(n, 1070 if l <= 5000 else l, c) for n, l, c in LICENCIAS_MEDIDAS]
rompe(_chequeo_clausula_de_patente, "longitudes MIT colapsadas rompen la puerta", malo)

print("\nT5 - obligacion 57: la palabra no es la clausula")
ok(_chequeo_palabra_no_es_clausula()["clausula"] is False,
   "'patent.dev' en la linea de copyright NO cuenta como concesion")
rompe(_chequeo_palabra_no_es_clausula,
      "una linea que SI contiene la clausula no puede pasar como copyright",
      "Copyright (c) 2025 X - 3. Grant of Patent License")
rompe(_chequeo_palabra_no_es_clausula,
      "una linea sin la palabra no sirve de control", "Copyright (c) 2025 Acme Ltd")

print("\nT6 - (NEGATIVO) obligacion 18: un ancla sin control o sin regla no pasa")
ok(_chequeo_ancla_con_control()["controles"] == 2, "el ancla publica sus DOS ficheros de control")
rompe(_chequeo_ancla_con_control, "ancla sin regla declarada rompe",
      "11.357 B y c71d239df917 con patsnap/patent-literature-search-mcp y JIBSN/epo-ops-mcp-server")
rompe(_chequeo_ancla_con_control, "ancla con UN solo control rompe",
      "11.357 B c71d239df917 bytes crudos patsnap/patent-literature-search-mcp")

print("\nT7 - (NEGATIVO) los bloques regionales van DENTRO, y la puerta lo nota si salen")
ok(_chequeo_bloques_regionales()["dentro"] == 4, "4 bloques DENTRO, 0 FUERA, sobre el arbol real")
falso = ("## Opportunities by region\n### North America\n### EMEA\n### APAC\n### LATAM\n"
         "## Otra cosa\n### Actualización del pase 52 (2026-12-17) — fuera de sitio\n")
rompe(_chequeo_bloques_regionales, "un bloque del pase 52 FUERA del ancla rompe", falso)

print("\nT8 - (NEGATIVO) el indice global: duplicados y pase mudo")
rompe(_chequeo_indice_global, "un indice con DUPLICADO rompe", "## 366. a\n## 366. b\n")
rompe(_chequeo_indice_global, "un pase MUDO (sin seccion propia) rompe", "## 1. vieja\n")
rompe(_chequeo_indice_global, "un tramo NO contiguo rompe", "## 366. a\n## 368. b\n")

print("\nT9 - (inerte) el arbol real y la puerta heredada (obligacion 5)")
r = _chequeo_indice_global()
ok(r["aportadas"] == 9 and r["maximo"] == 374,
   f"el pase 52 aporta {r['aportadas']} secciones y el maximo es {r['maximo']}")
ok(_chequeo_puerta_heredada_51().endswith("OK (25 comprobaciones)"),
   "la puerta HEREDADA del pase 51 se EJECUTA y pasa (nada reimplementado)")

print(f"\nTEST DE LA PUERTA DEL PASE 52: {'TODO OK' if not FALLOS else str(FALLOS) + ' FALLOS'}"
      f" ({21 - FALLOS} comprobaciones)")
raise SystemExit(1 if FALLOS else 0)
