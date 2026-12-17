# -*- coding: utf-8 -*-
"""TEST de la puerta del pase 50. Sin red. Solo biblioteca estandar.

Controles POSITIVOS (deben pasar), NEGATIVOS (deben romper) e INERTES (no deben
mover nada), mas la recomputacion de las TRES anclas desde sus ficheros de control
commiteados (obligacion 18) y la validacion de la REGLA contra el ancla publicada
por travel p76 (obligacion 5).
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pase50_canal_que_casa_gate import (  # noqa: E402
    ANCLAS_PASE50,
    Atribucion,
    Canal,
    Discrepancia,
    PuertaRota,
    RAIZ,
    _chequeo_lengua_no_es_region,
    _chequeo_ley_del_canal,
    _chequeo_longitud_no_decide,
    _chequeo_cobertura_indice,
    _es_cabecera_como_dato,
    ancla,
    cuerpo_mit,
    informe,
    normaliza,
)

OK = FAIL = 0


def ok(cond: bool, msg: str) -> None:
    global OK, FAIL
    if cond:
        OK += 1
        print("  ok   " + msg)
    else:
        FAIL += 1
        print("  FALLA " + msg)


def rompe(fn, msg: str) -> None:
    try:
        fn()
    except PuertaRota:
        ok(True, msg)
        return
    ok(False, msg + "  (NO rompio y deberia)")


SNAP = json.load(open(os.path.join(RAIZ, "compose", "pase50_snapshot_licencias.json"),
                      encoding="utf-8"))

print("\nT1 - la REGLA reproduce el ancla que travel p76 PUBLICO (obligacion 5)")
ap = SNAP["controles"]["eclipse-aas4j/aas4j@main:LICENSE"]
ok(len(ap) == 11357, "el control Apache mide 11.357 B crudos")
ok(ancla(ap) == (10221, "0ffddef9e48f"),
   "la regla CORREGIDA da 10.221 B / 0ffddef9e48f, el ancla de travel p76")
import re as _re
regla_travel = _re.sub(r"[ \t]+", " ", ap)
ok((len(regla_travel), __import__("hashlib").sha256(regla_travel.encode()).hexdigest()[:12])
   != (10221, "0ffddef9e48f"),
   "la regla LITERAL de travel p76 NO reproduce su propia ancla (por eso (5) existe)")

print("\nT2 - las TRES anclas se recomputan desde su fichero de control (obligacion 18)")
for a in ANCLAS_PASE50:
    clave = f"{a.control_repo}@{a.control_rama}:{a.control_ruta}"
    crudo = SNAP["controles"][clave]
    try:
        a.verifica(crudo)
        ok(True, f"{a.licencia}: {a.longitud} B / {a.hash12} desde {clave}")
    except PuertaRota as e:
        ok(False, f"{a.licencia}: {e}")

print("\nT3 - MIT solo colapsa si se corta por el CUERPO")
mit = SNAP["controles"]["eclipse-basyx/basyx-java-server-sdk@main:LICENSE"]
ok(ancla(cuerpo_mit(mit)) == (1020, "fe2a9817987f"), "el cuerpo MIT da el ancla heredada")
con_cabecera = "MIT License\n\nCopyright (c) 2023 Quien Sea AUTHORS\n\n" + mit
ok(ancla(con_cabecera) != (1020, "fe2a9817987f"),
   "con cabecera de copyright NO colapsa (la sospecha de travel p76, probada)")
ok(ancla(cuerpo_mit(con_cabecera)) == (1020, "fe2a9817987f"),
   "cortando por el cuerpo colapsa aunque la cabecera cambie")

print("\nT4 - (N1) un matcher NO arbitra contra un reader")
api = Canal("etiqueta de la API", "matcher", cobertura=1.0, aciertos=1, fallos=9)
byt = Canal("bytes del fichero", "reader", cobertura=0.92, aciertos=9, fallos=0)
d_ok = Discrepancia("eclipse-aascw/aas-core-codegen", api, byt, gana="bytes del fichero")
_chequeo_ley_del_canal([d_ok])
ok(True, "la discrepancia resuelta a favor del LECTOR pasa")
rompe(lambda: _chequeo_ley_del_canal(
    [Discrepancia("x", api, byt, gana="etiqueta de la API")]),
    "resolver a favor del MATCHER rompe")
ok(api.cobertura > byt.cobertura,
   "el matcher tiene MAS cobertura y aun asi pierde: celda (d) de la seccion 347")

print("\nT5 - (N1) que un matcher PIERDA no lo convierte en inutil")
mudo = Canal("matcher sin aciertos", "matcher", cobertura=1.0, aciertos=0, fallos=9)
rompe(lambda: _chequeo_ley_del_canal([Discrepancia("y", mudo, byt, gana=byt.nombre)]),
      "un matcher declarado con 0 aciertos y fallos>0 rompe (gs1/EPCIS acerto)")

print("\nT6 - (N1) dos LECTORES que discrepan se declaran INDECIDIBLES, no se inventan")
b2 = Canal("segundo lector", "reader", cobertura=0.5, aciertos=0, fallos=0)
_chequeo_ley_del_canal([Discrepancia("gs1/EPCIS", byt, b2, gana="cualquiera")])
ok(True, "la celda vacia nombrada de la nominacion 355 NO se resuelve a la fuerza")

print("\nT7 - (N3) ninguna regla de LONGITUD decide que es una licencia (obligacion 51)")
muestras = [
    (SNAP["corto_que_concede"]["repo"], 560, "Apache-2.0"),
    (SNAP["largo_que_no_concede"]["repo"], 2349, None),
    ("eclipse-aas4j/aas4j", 11357, "Apache-2.0"),
]
_chequeo_longitud_no_decide(muestras)
ok(True, "560 B conceden y 2.349 B no: la longitud queda refutada como criterio")
rompe(lambda: _chequeo_longitud_no_decide(
    [("a", 5000, "MIT"), ("b", 100, None)]),
    "una muestra donde la longitud SI separa rompe (falta el contraejemplo)")
rompe(lambda: _chequeo_longitud_no_decide([("a", 5000, None)]),
      "una muestra sin ninguna concesion rompe (no prueba nada)")

print("\nT8 - (N4) la lengua no es la region (obligacion 52)")
_chequeo_lengua_no_es_region([
    Atribucion("ComunidadIA-OS/PasaporteAbierto-...", "es", "EMEA", "afiliacion_escrita"),
    Atribucion("JaewookByun/epcis", "en", "APAC", "afiliacion_escrita"),
])
ok(True, "atribuir por afiliacion escrita pasa")
rompe(lambda: _chequeo_lengua_no_es_region(
    [Atribucion("ComunidadIA-OS/PasaporteAbierto-...", "es", "LATAM", "lengua")]),
    "atribuir a LATAM POR LENGUA rompe (habria sido un falso positivo real)")
rompe(lambda: _chequeo_lengua_no_es_region(
    [Atribucion("z", "pt", "Brazil", "afiliacion_escrita")]),
    "una region fuera del vocabulario cerrado rompe")

print("\nT9 - (N2) cobertura del indice global, que la monotonia no ve")
falso_49 = (
    "## Pase 48 (2026-12-15) - x\n\n## 338. a\n\n"
    "## Pase 49 (2026-12-16) - y\n\n### TITULAR 1\n\n"
    "## Pase 50 (2026-12-17) - z\n\n## 339. b\n"
)
nums = [338, 339]
ok(all(b > a for a, b in zip(nums, nums[1:])),
   "la secuencia 338,339 es estrictamente creciente AUNQUE el pase 49 no aporto nada")
rep = _chequeo_cobertura_indice(falso_49)
ok(rep["mudos"] == [49], "la COBERTURA si detecta el pase mudo que la monotonia no ve")
rompe(lambda: _chequeo_cobertura_indice(
    "## Pase 50 (2026-12-17) - z\n\n### solo subsecciones\n"),
    "un pase mudo NO declarado como excepcion rompe")

print("\nT10 - (inerte) cabecera-como-dato contra SU PROPIA cabecera, no contra un diccionario")
cab = "| Censo | Consulta | Canal | Unidad | Total |"
fila_legitima = "| Nombre | `oscal` | `search/repositories` | **repositorios** | **1.052** |"
ok(not _es_cabecera_como_dato(fila_legitima, cab),
   "la fila real de intel/market.md:9140 NO se acusa (falso positivo corregido)")
ok(_es_cabecera_como_dato("| Censo | Consulta | Canal | Unidad | Total |", cab),
   "una fila que REPITE su propia cabecera si se acusa")
ok(_es_cabecera_como_dato("| Nombre | Repo | Licencia |", "| a | b | c |"),
   "una fila de campos pelados si se acusa (el defecto que el encargo prohibe)")

print("\nT11 - higiene del corpus REAL, ejecutada entera")
inf = informe()
ok(inf["puerta_heredada_pase48"].endswith("TODO OK"),
   "la puerta HEREDADA del pase 48 se EJECUTA y pasa (obligacion 5)")
ok(len(inf["frontmatter"]) == 8, "frontmatter 8/8 con region en vocabulario cerrado")
ok(inf["ancla_regional"]["exacta"] == 1 and inf["ancla_regional"]["suelta"] > 1,
   f"'## Opportunities by region': 1 como linea completa, "
   f"{inf['ancla_regional']['suelta']} como subcadena -> regex de linea obligatoria")
ok(inf["ancla_regional"]["dentro"] == 4 and inf["ancla_regional"]["fuera"] == 0,
   "4 bloques regionales DENTRO, 0 fuera, ninguna seccion LATAM-only")
# PASE 51: estas dos comprobaciones estaban congeladas en el estado del pase 50
# (max==355, 47 secciones) y por tanto FALLABAN en cuanto un pase posterior escribia,
# sin que nada estuviera roto. Se reescriben como INVARIANTES y no como foto: el
# indice arranca en 1, es contiguo (lo garantiza _chequeo_cobertura_indice) y NUNCA
# ENCOGE. No se quita ninguna comprobacion; se le quita la fecha de caducidad.
ok(inf["indice_global"]["min"] == 1
   and inf["indice_global"]["max"] == inf["indice_global"]["n"]
   and inf["indice_global"]["max"] >= 355,
   f"indice global 1..{inf['indice_global']['max']} sin huecos ni duplicados "
   f"(contiguo y no decreciente respecto al pase 50)")
ok(inf["indice_global"]["mudos"] == [18, 19, 20, 21, 22, 35, 49],
   "SIETE pases abandonaron el indice, no uno: medido, no supuesto")
ok(inf["tablas"]["filas"] > 4000 and inf["tablas"]["tablas"] > 700,
   f"{inf['tablas']['tablas']} tablas y {inf['tablas']['filas']} filas de datos, "
   f"0 cabeceras-como-dato, 0 tablas sin fila")
vs = list(inf["append_only"].values())
ok(len(set(vs)) == 1 and vs[0] >= 47,
   f"append-only intacto en los dos trending ({vs[0]} secciones fechadas, descendentes, "
   f"y las dos al mismo nivel)")

print()
if FAIL:
    print(f"TEST DE LA PUERTA DEL PASE 50: {FAIL} FALLOS de {OK + FAIL}")
    sys.exit(1)
print(f"TEST DE LA PUERTA DEL PASE 50: TODO OK ({OK} comprobaciones)")
