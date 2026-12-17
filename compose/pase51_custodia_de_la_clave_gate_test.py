# -*- coding: utf-8 -*-
"""Test de la puerta del pase 51. Controles POSITIVOS, NEGATIVOS e INERTES.

Un chequeo que solo se prueba contra el corpus real no esta probado: pasa tambien
si no comprueba nada. Cada chequeo nuevo lleva aqui un caso que DEBE romper.
"""
from __future__ import annotations

import copy
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

from pase51_custodia_de_la_clave_gate import (  # noqa: E402
    PERMISIVAS,
    PuertaRota,
    _chequeo_anclas_con_control,
    _chequeo_custodia,
    _chequeo_pase51_extendio_el_indice,
    _chequeo_puerta_heredada_50,
    _chequeo_sonda_triple,
    _snap,
    es_permisiva,
)

OK = FAIL = 0


def ok(cond, msg):
    global OK, FAIL
    if cond:
        OK += 1
        print(f"  ok   {msg}")
    else:
        FAIL += 1
        print(f"  FAIL {msg}")


def rompe(fn, msg):
    """El chequeo DEBE levantar PuertaRota."""
    try:
        fn()
    except PuertaRota:
        ok(True, msg)
        return
    except Exception as e:  # noqa: BLE001
        ok(False, f"{msg} -- rompio con {type(e).__name__}, no con PuertaRota: {e}")
        return
    ok(False, f"{msg} -- NO rompio")


SNAP = _snap()

print("\nT1 - es_permisiva: la concesion se decide por los BYTES, no por la etiqueta")
ok(es_permisiva("MIT") and es_permisiva("Apache-2.0") and es_permisiva("BSD-3-Clause"),
   "MIT / Apache-2.0 / BSD-3-Clause son permisivas")
ok(not es_permisiva("GPL-3.0") and not es_permisiva("LGPL-3.0"),
   "GPL-3.0 y LGPL-3.0 NO son permisivas")
ok(not es_permisiva(None), "SIN concesion no es permisiva (None nunca cuenta)")
ok(not es_permisiva("DUAL GPL-3.0 (C/C++) + MIT (python y el resto)"),
   "un DUAL no se cuenta como permisivo: se declara aparte, no se promedia")
ok(not es_permisiva("PROPIETARIA MSLA por defecto (+ Zlib en algunos ficheros)"),
   "una propietaria con excepcion Zlib NO es permisiva")

print("\nT2 - custodia: los tres escalones del corpus real")
cust = _chequeo_custodia(SNAP)
ok(cust["T3"]["C3_repos"] == 12,
   f"T3 tiene clase aficionada VIVA: {cust['T3']['C3_repos']} repos, "
   f"{cust['T3']['C3_estrellas']}*  (la ley de travel p76 predecia que desapareciera)")
ok(cust["T2"]["tope"] == "Koenkk/zigbee2mqtt" and cust["T3"]["tope_estrellas"] < cust["T2"]["tope_estrellas"],
   f"el tope absoluto esta en T2 ({cust['T2']['tope_estrellas']}*), no en T3 ({cust['T3']['tope_estrellas']}*)")
ok(cust["razon_T2_T3"] == 3.41 and "CON RESERVA" in cust["razon_T2_T3_lectura"],
   f"razon permisiva T2/T3 = {cust['razon_T2_T3']}x -> se cobra CON RESERVA contra la cota sellada de 10x")
ok(cust["celda_permisivo_ruta_protegida"] == ["intel/hdcp"],
   "la celda pre-declarada esta LLENA, y la llena un fabricante de silicio, no un aficionado")

print("\nT3 - (negativo) la rama de DIVISION POR CERO, pre-declarada (obligacion 17)")
s0 = copy.deepcopy(SNAP)
for r in s0["repos"]:
    if r[5] == "T3" and r[2] in PERMISIVAS:
        r[2] = "GPL-3.0"                     # T3 se queda sin permisivos
# exigir_celda=False: en el snapshot REAL esta rama es INALCANZABLE, porque la celda
# llena exige una fila T3 permisiva y esa fila aporta estrellas al denominador.
c0 = _chequeo_custodia(s0, exigir_celda=False)
ok(c0["razon_T2_T3"] is None and "INDEFINIDA" in c0["razon_T2_T3_lectura"],
   "con denominador 0 la razon es INDEFINIDA y NO se publica como infinito")
ok("cero absoluto" in c0["razon_T2_T3_lectura"],
   "y se publica el cero absoluto CON su denominador")
rompe(lambda: _chequeo_custodia(s0),
      "y con exigir_celda, el MISMO snapshot rompe: denominador 0 y celda llena son "
      "INCOMPATIBLES en este plano -- la rama queda declarada INALCANZABLE, no omitida")

print("\nT4 - (negativo) si T3 se quedara sin aficionados, la puerta ROMPE")
s1 = copy.deepcopy(SNAP)
s1["repos"] = [r for r in s1["repos"] if not (r[5] == "T3" and r[6] == "C3")]
rompe(lambda: _chequeo_custodia(s1),
      "un T3 sin clase C3 rompe: la prosa de este pase afirma lo contrario")

print("\nT5 - (negativo) la celda vacia no se puede declarar llena sin la fila")
s2 = copy.deepcopy(SNAP)
s2["repos"] = [r for r in s2["repos"] if r[0] != "intel/hdcp"]
rompe(lambda: _chequeo_custodia(s2),
      "sin intel/hdcp la celda queda vacia y la puerta ROMPE contra la prosa")

print("\nT6 - (negativo) un escalon vacio no se mide, se denuncia")
s3 = copy.deepcopy(SNAP)
s3["repos"] = [r for r in s3["repos"] if r[5] != "T1"]
rompe(lambda: _chequeo_custodia(s3), "un escalon VACIO rompe en vez de dar 0")

print("\nT7 - anclas: regla Y control concreto, SIEMPRE (obligacion 18)")
rep = _chequeo_anclas_con_control(SNAP)
ok(rep["MIT-con-titulo"] == 4,
   "el ancla MIT-con-titulo de travel p76 queda reproducida por CUATRO controles nuevos "
   "sobre CUATRO longitudes crudas (1.062 / 1.064 / 1.070 / 1.071 B)")
ok(all(v >= 1 for v in rep.values()), "las 4 anclas tienen >=1 reproduccion fuera de muestra")
for campo in ("regla", "control", "reproducido_fuera_de_muestra"):
    s4 = copy.deepcopy(SNAP)
    s4["anclas"]["Apache-2.0"][campo] = "" if campo != "reproducido_fuera_de_muestra" else []
    rompe(lambda s=s4: _chequeo_anclas_con_control(s),
          f"un ancla sin {campo!r} rompe -- es el defecto que travel p76 cometio con su propio anclaje")

print("\nT8 - sonda triple: el recuento no es la medicion")
st = _chequeo_sonda_triple(SNAP)
ok(st["razon"] is None and "INDEFINIDA" in st["lectura"],
   f"censo por NOMBRE: {st['nombre_del_plano']['en_plano']} en plano sobre "
   f"{st['nombre_del_plano']['leidas']} filas LEIDAS -> razon INDEFINIDA, cota NO cobrable")
ok(st["vocabulario_de_practica"]["en_plano"] == 61,
   f"censo por VOCABULARIO: {st['vocabulario_de_practica']['en_plano']} en plano sobre "
   f"{st['vocabulario_de_practica']['leidas']} leidas")
s5 = copy.deepcopy(SNAP)
s5["censos"]["nombre_del_plano"] = [("x", 1, 0, 0)]
rompe(lambda: _chequeo_sonda_triple(s5), "un censo con 0 filas LEIDAS rompe: no es una medicion")

print("\nT9 - (inerte) el indice global y la puerta heredada, sobre el arbol real")
ok(_chequeo_puerta_heredada_50().endswith("OK (34 comprobaciones)"),
   "la puerta HEREDADA del pase 50 se EJECUTA y pasa (obligacion 5, nada reimplementado)")
try:
    idx = _chequeo_pase51_extendio_el_indice()
    ok(idx["desde"] == 356, f"el pase 51 reanuda el indice global en {idx['desde']} "
                            f"y aporta {idx['secciones_nuevas']} secciones")
except PuertaRota as e:
    ok(False, f"indice global: {e}")

print(f"\nTEST DE LA PUERTA DEL PASE 51: {'TODO OK' if not FAIL else str(FAIL)+' FALLOS'} "
      f"({OK} comprobaciones)")
sys.exit(1 if FAIL else 0)
