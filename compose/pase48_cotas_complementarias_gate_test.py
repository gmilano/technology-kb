#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test de la puerta del pase 48. Cero dependencias, cero red, no importa nada de terceros.
Se ejecuta con:  python3 -I compose/pase48_cotas_complementarias_gate_test.py
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pase48_cotas_complementarias_gate import (  # noqa: E402
    Ausencia, Par, SIGNO_POR_RELACION, familia_licencia, independencia,
    particion_exhaustiva, PERMISIVAS_API, CORTE_VIVO, SNAPSHOT,
)

fallos: list[str] = []


def check(nombre: str, cond: bool, detalle: str = "") -> None:
    if cond:
        print(f"  ok   {nombre}")
    else:
        print(f"  FALLO {nombre} {detalle}")
        fallos.append(nombre)


print("T1 — el signo se deriva de la relacion de conjuntos (heredado del pase 47, §329)")
check("subconjunto -> negativo", SIGNO_POR_RELACION["SUBCONJUNTO"] == "NEGATIVO")
check("superconjunto -> positivo", SIGNO_POR_RELACION["SUPERCONJUNTO"] == "POSITIVO")
check("parcial -> sin signo estable",
      SIGNO_POR_RELACION["PARCIAL"] == "SIN SIGNO ESTABLE")

print("\nT2 — precedencia de clausula: USO > RECIPROCIDAD > CONCESION")
check("non-commercial gana a una concesion BSD",
      familia_licencia("Non-Commercial License Agreement. Redistribution and use in source "
                       "and binary forms are permitted.") == "RESTRINGIDA-POR-USO")
check("LGPL gana a 'Apache License' citada de pasada",
      familia_licencia("GNU LESSER GENERAL PUBLIC LICENSE ... see also the Apache License")
      == "COPYLEFT")
check("Solderpad es permisiva",
      familia_licencia("SOLDERPAD HARDWARE LICENSE version 0.51") == "PERMISIVA")
check("Mulan PSL en chino es permisiva",
      familia_licencia("木兰宽松许可证, 第2版") == "PERMISIVA")
check("Mulan PSL en ingles es permisiva",
      familia_licencia("iEDA is licensed under Mulan PSL v2.") == "PERMISIVA")
check("CERN-OHL-P permisiva y CERN-OHL-S copyleft, misma sigla",
      familia_licencia("CERN-OHL-P v2") == "PERMISIVA"
      and familia_licencia("CERN-OHL-S v2") == "COPYLEFT")
check("'permitted' NO produce un falso MIT (obligacion 43)",
      familia_licencia("are permitted provided that") == "INDETERMINADA")
check("un stub SPDX en comentario C++ se clasifica por la clausula",
      familia_licencia("// SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
                       "// Licensed under the Apache License, Version 2.0") == "PERMISIVA")
check("un fichero que no es licencia sale INDETERMINADA",
      familia_licencia("License.schema.json") == "INDETERMINADA")

print("\nT3 — la complementacion da VALIDEZ gratis y ESTRECHEZ nunca")
p = Par("m", N=30, inferior=16, excluidos=1, canal="c", universal=False)
check("superior = N - excluidos", p.superior == 29)
check("valido", p.valido)
check("informativo cuando excluye a alguien", p.informativo)
v = Par("m", N=30, inferior=27, excluidos=0, canal="c", universal=False)
check("excluidos=0 -> superior = N", v.superior == 30)
check("excluidos=0 -> VALIDO pero NO informativo", v.valido and not v.informativo)
check("un ancho pequeno con superior=N no es merito del par",
      v.ancho_pct < 15.0 and not v.informativo)
x = Par("m", N=30, inferior=20, excluidos=15, canal="c", universal=False)
check("cruce detectado (celda vacia (d) de §337)", not x.valido)
check("el cruce se reporta como hallazgo, no como intervalo",
      "CRUCE" in x.veredicto() and "MAL CLASIFICADA" in x.veredicto())

print("\nT4 — el cuantificador universal colapsa el poder de exclusion")
u = Par("m", N=30, inferior=1, excluidos=0, canal="correo", universal=True)
check("se emite aviso de cuantificador", u.aviso_cuantificador() is not None)
nu = Par("m", N=30, inferior=1, excluidos=0, canal="correo", universal=False)
check("sin cuantificador universal no se emite ese aviso",
      nu.aviso_cuantificador() is None)

print("\nT5 — la particion tiene que ser EXHAUSTIVA antes de complementar")
ok, terceras = particion_exhaustiva(["PERMISIVA", "COPYLEFT-DEBIL", "NO-COMERCIAL"],
                                    "PERMISIVA", "COPYLEFT")
check("tercera clase detectada y nombrada", not ok and terceras == ["NO-COMERCIAL"])
ok2, t2 = particion_exhaustiva(["PERMISIVA", "COPYLEFT"], "PERMISIVA", "COPYLEFT")
check("particion binaria aceptada", ok2 and t2 == [])

print("\nT6 — calidad del par = independencia de los conjuntos ciegos")
mismo = independencia(40.0, 40.0, 40.0)
check("dos canales identicos se detectan", mismo["canales_son_el_mismo"] is True)
real = independencia(47.9, 16.0, 6.2)
check("el par medido NO comparte conjunto ciego",
      real["canales_son_el_mismo"] is False)
check("mejor que independientes (cociente < 1)",
      real["cociente_sobre_independencia"] < 1.0)
check("poder decisorio conjunto 93,8 %",
      abs(real["poder_decisorio_conjunto_pct"] - 93.8) < 0.05)

print("\nT7 — ninguna ausencia sin denominador y unidad")
try:
    Ausencia("x", 0, 0, "repos", 0.0, "SUBCONJUNTO", "git")
    check("denominador 0 rechazado", False)
except ValueError:
    check("denominador 0 rechazado", True)
try:
    Ausencia("x", 0, 10, "", 0.0, "SUBCONJUNTO", "git")
    check("unidad vacia rechazada", False)
except ValueError:
    check("unidad vacia rechazada", True)
a = Ausencia("LATAM", 1, 30, "repositorios", 47.9, "SUBCONJUNTO", "correo")
check("la ausencia publicable lleva signo", "NEGATIVO" in a.publicable())
check("la ausencia publicable lleva fraccion ciega", "47.9" in a.publicable())

print("\nT8 — el corpus congelado concuerda con lo publicado en intel/trends.md §338")
with open(SNAPSHOT, encoding="utf-8") as fh:
    snap = json.load(fh)
C = snap["cohorte"]
check("N = 30", len(C) == 30)
check("sello citado 3feed8a89e2d", snap["sello"]["sha256_12"] == "3feed8a89e2d")
inf = sum(1 for r in C if r["api_spdx"] in PERMISIVAS_API)
verdad = sum(1 for r in C if r["clase_verdad"].startswith("PERMISIVA"))
cop = sum(1 for r in C if r["clase_verdad"].startswith("COPYLEFT"))
check("M1 = [16, 29] con verdad 28", (inf, 30 - cop, verdad) == (16, 29, 28))
check("la verdad cae DENTRO del intervalo", inf <= verdad <= 30 - cop)
check("0 falsos positivos de la etiqueta de la API -> signo negativo puro",
      sum(1 for r in C if r["api_spdx"] in PERMISIVAS_API
          and not r["clase_verdad"].startswith("PERMISIVA")) == 0)
check("el huso esta en el 100 % de los commits por construccion",
      all(r["husos"]["total"] == r["commits"] for r in C))
check("ningun repositorio es excluible por el canal correo (cuantificador universal)",
      all(r["commits_ciegos_dominio"] > 0 for r in C))
check("LATAM por dominio = 1 repositorio",
      sum(1 for r in C if "LATAM" in r["regiones_por_dominio"]) == 1)
check("RoaLogic/RV12 es la tercera clase, y esta en la cohorte",
      any(r["repo"] == "RoaLogic_RV12" and r["clase_verdad"] == "NO-COMERCIAL" for r in C))
check("M3 inferior = 27",
      sum(1 for r in C if r["ultimo_commit"] >= CORTE_VIVO and r["committers"] >= 2) == 27)
check("las unidades del censo se declaran NO conmensurables",
      "NO conmensurables" in snap["censo"]["aviso"])
check("3 identidades de committer SIN arroba",
      len(snap["identidades_sin_arroba"]) == 3)
check("una de ellas escribe la arroba con la palabra 'at'",
      any(" at " in i["identidad"] for i in snap["identidades_sin_arroba"]))

print("\nT9 — plantillas: la longitud NO identifica una licencia, en NINGUNA direccion")
por_bytes: dict[int, set[str]] = {}
for r in C:
    por_bytes.setdefault(r["licencia_bytes"], set()).add(r["licencia_blob12"])
check("777 B con DOS hashes distintos (picorv32 vs yosys)",
      len(por_bytes.get(777, set())) == 2)
check("11357 B con UN solo hash (plantilla Apache canonica, 2 duenos)",
      len(por_bytes.get(11357, set())) == 1)
apaches = sorted({r["licencia_bytes"] for r in C
                  if r["licencia_familia_por_clausula"].startswith("Apache")})
check("Apache-2.0 tiene >= 3 longitudes distintas en la cohorte", len(apaches) >= 3)

print()
if fallos:
    print(f"FALLOS: {len(fallos)} -> {fallos}")
    raise SystemExit(1)
print("TEST DE LA PUERTA DEL PASE 48: TODO OK")
