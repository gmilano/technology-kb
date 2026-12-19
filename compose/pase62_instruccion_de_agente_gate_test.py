#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test de `pase62_instruccion_de_agente_gate.py` — pase 62, technology KB.

Prueba el NORMALIZADOR y el instrumento de AUSENCIA de forma independiente de
los datos medidos, para que un cambio de cifra no enmascare una regresion de
metodo.  Uso: python3 -I pase62_instruccion_de_agente_gate_test.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pase62_instruccion_de_agente_gate as G  # noqa: E402

fallos = []


def t(cond, etiqueta):
    print(("  OK   " if cond else "  FALLO ") + etiqueta)
    if not cond:
        fallos.append(etiqueta)


# --- normalizador ----------------------------------------------------------
t(G.contar("Copyright (c) 2025 A\nhola mundo") == 2,
  "T1 la linea de copyright se EXCLUYE del recuento")
t(G.contar("COPYRIGHT 2025 A\nhola mundo") == 2,
  "T2 la exclusion es insensible a la caja")
t(G.contar("\ufeffhola mundo") == 2,
  "T3 el BOM no cuenta como palabra")
t(G.contar("hola    \n\n   mundo") == 2,
  "T4 el espacio en blanco se colapsa")
t(G.contar("Hola Mundo") == G.contar("hola mundo"),
  "T5 el recuento es insensible a la caja")
t(G.contar("a, b") == 2 and G.contar("a b") == 2,
  "T6 la puntuacion NO se colapsa pero tampoco crea palabras")
t(G.contar("") == 0, "T7 el texto vacio da cero")
apx = "cuerpo\nAPPENDIX: How to apply the Apache License to your work.\nbasura basura"
t(G.contar(apx) == 1, "T8 el apendice de Apache-2.0 se EXCLUYE entero")

# --- instrumento de ausencia (obligacion 57) --------------------------------
t(G.fichero_existe_ingenuo(G.CUERPO_DE_RECHAZO) is True,
  "T9 el instrumento ingenuo REPRODUCE el defecto permisivo")
t(G.fichero_existe_correcto(G.CUERPO_DE_RECHAZO) is False,
  "T10 el corregido trata el rechazo TRUNCADO como ausencia")
t(G.fichero_existe_correcto('{"message":"Not Found"}') is False,
  "T11 el corregido trata un 404 con JSON valido como ausencia")
t(G.fichero_existe_correcto('{"name":"LICENSE","size":1066}') is True,
  "T12 el corregido reconoce una respuesta real")
t(G.fichero_existe_correcto('[]') is False,
  "T13 una lista (directorio) no es un fichero presente")
t(G.fichero_existe_correcto(None) is False, "T14 None es ausencia")

# --- coherencia de los datos publicados -------------------------------------
t(all(v >= 0 for v in G.CENSO_FICHEROS.values()),
  "T15 ningun recuento de censo es negativo")
t(G.CENSO_FICHEROS["filename:README.md"] > G.CENSO_FICHEROS["filename:AGENTS.md"],
  "T16 README sigue siendo el techo del plano")
t(sum(G.RFC2119.values()) == 0,
  "T17 el censo RFC2119 publicado es cero")
t(len(G.NOMBRES_PROBADOS) == len(set(G.NOMBRES_PROBADOS)),
  "T18 la lista de nombres probados no tiene duplicados")
t(sorted(G.CENSO_LICENCIA_POR_CLON) == sorted(set(G.CENSO_LICENCIA_POR_CLON)),
  "T19 el censo de licencia no repite slug")

print("\n%d/%d en verde" % (19 - len(fallos), 19))
sys.exit(1 if fallos else 0)
