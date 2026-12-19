#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test de la puerta del olvido en los pesos — pase 60. Ejecutar: python3 -I <este fichero>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pase60_olvido_en_los_pesos_gate import (
    evaluar, contratable, clasificar_noassertion, normalizar_palabras,
    censo_necesita_auditoria, esta_vigente, redaccion_para_contrato,
    ErrorDeAusencia, CONSTANTES_PALABRAS, COLISIONES_CONOCIDAS,
    NO_DEMOSTRABLE, DE_COPIAS, APROXIMADO, EXACTO,
)

OK = []
def check(nombre, cond):
    OK.append((nombre, bool(cond)))

# --- Estados -----------------------------------------------------------------
check("borrado de API a secas => NO_DEMOSTRABLE",
      evaluar(True, True, False, False)["estado"] == NO_DEMOSTRABLE)
check("receta 139 completa => SUPRESION_DE_COPIAS y contratable",
      contratable(evaluar(True, True, True, True)))
check("unlearning aprobado por tests de salida NO es contratable",
      not contratable(evaluar(True, True, True, True,
                              metodo_unlearning="SalUn")))
check("unlearning aproximado => OLVIDO_APROXIMADO",
      evaluar(True, True, True, True, metodo_unlearning="SalUn")["estado"] == APROXIMADO)
check("reentrenamiento exacto => contratable",
      contratable(evaluar(True, False, False, False, reentrenado=True)))
check("ninguna redaccion promete borrado del modelo",
      all("borrado del modelo" not in redaccion_para_contrato(r) for r in (
          evaluar(True, True, True, True),
          evaluar(True, True, True, True, metodo_unlearning="x"),
          evaluar(True, False, False, False, reentrenado=True))))

# --- Obligacion 67: una ausencia exige la lista de nombres probados ------------
try:
    evaluar(False, False, False, False)
    check("ausencia sin lista de nombres debe fallar", False)
except ErrorDeAusencia:
    check("ausencia sin lista de nombres debe fallar", True)
check("ausencia CON lista de nombres se acepta",
      evaluar(False, False, False, False,
              nombres_probados=["document_id", "chunk_id", "doc_uid"]
              )["estado"] == NO_DEMOSTRABLE)

# --- 60-L1: las cuatro especies de NOASSERTION --------------------------------
amnesia = ("BSD 3-Clause License\nCopyright (c) 2019, dtsitsigkos\n"
           "Redistributions of source code must retain the above copyright notice.\n"
           "THIS LICENSE IS VALID FOR ALL SOFTWARE FILES EXCEPT FOR 4 FILES:\n"
           "1. /src/main/java/algorithms/flash/LatticeBuilder.java\n")
check("Amnesia => especie 3 por ENUMERACION DE RUTAS, no por verbo",
      clasificar_noassertion(amnesia) == "3_EXCLUSION_POR_LISTA_DE_RUTAS")
weav = ("Source code in this repository is variously licensed under the "
        "BSD-3-Clause License, or the Weaviate License.\n")
check("Weaviate => especie 4 ENRUTADORA",
      clasificar_noassertion(weav) == "4_LICENCIA_ENRUTADORA")
check("opensourcepos => especie 1 por verbo imperativo",
      clasificar_noassertion("This notice MUST be retained and CANNOT be modified.")
      == "1_CONCESION_RECORTADA")
check("LetsFG => especie 2 peticion cortes",
      clasificar_noassertion("For commercial use we ask that you contact us.")
      == "2_PETICION_CORTES")
check("la especie 3 gana al verbo aunque el verbo este presente",
      "must retain" in amnesia.lower()
      and clasificar_noassertion(amnesia) == "3_EXCLUSION_POR_LISTA_DE_RUTAS")

# --- 60-L2: normalizador y su cota -------------------------------------------
mit = ("MIT License\n\nCopyright (c) 2022 Un Titular Con Nombre Muy Largo\n\n"
       "Permission is hereby granted free of charge\n")
mit_corto = ("MIT License\n\nCopyright (c) 2022 x\n\n"
             "Permission is hereby granted free of charge\n")
check("el normalizador excluye el copyright: dos titulares, mismo recuento",
      normalizar_palabras(mit) == normalizar_palabras(mit_corto))
check("MIT=162 y BSD-3=208 quedan registradas",
      CONSTANTES_PALABRAS["MIT"] == 162 and CONSTANTES_PALABRAS["BSD-3-Clause"] == 208)
check("la cota: 162 colisiona entre MIT y PostgreSQL",
      set(COLISIONES_CONOCIDAS[162]) == {"MIT", "PostgreSQL"})

# --- 60-L4: contaminacion de `in:name` ----------------------------------------
check("un token => auditar", censo_necesita_auditoria("unlearning in:name"))
check("dos palabras => exento", not censo_necesita_auditoria("machine unlearning in:name"))
check("tres palabras => exento", not censo_necesita_auditoria("right to erasure in:name"))

# --- Obligacion 71 y su limite ------------------------------------------------
check("open-unlearning (2026-12-13) esta vigente", esta_vigente("2026-12-13"))
check("starting-kit (2023-09-02) NO esta vigente", not esta_vigente("2023-09-02"))
check("archived=False no salva a un repo parado",
      not esta_vigente("2023-09-02", archived=False))

fallos = [n for n, ok in OK if not ok]
print(f"{len(OK) - len(fallos)}/{len(OK)} comprobaciones OK")
for n in fallos:
    print("  FALLO:", n)
sys.exit(1 if fallos else 0)
