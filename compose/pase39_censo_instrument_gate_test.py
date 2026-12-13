#!/usr/bin/env python3
"""Pruebas de pase39_censo_instrument_gate. Sin red. Ejecutar: python3 -I <este fichero>."""
from __future__ import annotations
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pase39_censo_instrument_gate import (  # noqa: E402
    ANCLAS, UMBRAL_PRECISION, autocomprobar, check_ancla, clasificar,
    evaluar, mejor_instrumento, normalize_license, separador_es_ignorado,
)

FALLOS: list[str] = []
OK = 0


def comprueba(cond: bool, etiqueta: str) -> None:
    global OK
    if cond:
        OK += 1
    else:
        FALLOS.append(etiqueta)


def lanza(exc, fn, etiqueta: str) -> None:
    try:
        fn()
    except exc:
        comprueba(True, etiqueta)
        return
    except Exception as e:  # noqa: BLE001
        FALLOS.append(f"{etiqueta}: lanzo {type(e).__name__}, esperaba {exc.__name__}")
        return
    FALLOS.append(f"{etiqueta}: NO lanzo {exc.__name__}")


MIT = b"""MIT License

Copyright (c) 2026 Alguien Distinto

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
"""

# -- clasificador ----------------------------------------------------------
comprueba(clasificar('"machinery regulation"') == "QUOTED_PHRASE", "clas: frase")
comprueba(clasificar("2023/1230") == "NUMERO", "clas: numero con barra")
comprueba(clasificar("13849") == "NUMERO", "clas: numero desnudo")
comprueba(clasificar("1910.212") == "NUMERO", "clas: numero con punto")
comprueba(clasificar("OpenPLC") == "NOMBRE", "clas: nombre camel")
comprueba(clasificar("PFHd") == "NOMBRE", "clas: acronimo mixto")
comprueba(clasificar("NR-12") == "PALABRA", "clas: codigo en mayusculas no es NUMERO")
comprueba(clasificar('"a"') == "QUOTED_PHRASE", "clas: frase minima")

# -- invariancia de separador ---------------------------------------------
comprueba(separador_es_ignorado({"2023/1230": 37, "1230/2023": 37}) is True, "sep: iguales")
comprueba(separador_es_ignorado({"a": 37, "b": 38}) is False, "sep: distintos")
lanza(ValueError, lambda: separador_es_ignorado({"solo": 1}), "sep: exige >=2 variantes")

# -- la puerta -------------------------------------------------------------
v = evaluar("2023/1230", 37, 1, 6)
comprueba(v.fiable is False and v.clase == "NUMERO", "puerta: numero sucio rechazado")
comprueba("homonimo" in v.motivo, "puerta: motivo nombra el homonimo")
comprueba(evaluar("13849", 83, 4, 6).fiable is True, "puerta: numero raro aceptado")
comprueba(evaluar('"machinery directive"', 4, 4, 4).precision == 1.0, "puerta: precision 1.0")
comprueba(evaluar("x", 0, 0, 3).precision is None, "puerta: un cero no tiene precision")
comprueba(evaluar("x", 0, 0, 3).fiable is True, "puerta: el cero pasa, con control aparte")

# el umbral es una frontera, no una pendiente: 0.5 justo pasa
comprueba(evaluar("borde", 10, 3, 6).fiable is True, "puerta: 0.50 pasa (>=)")
comprueba(evaluar("borde", 10, 2, 6).fiable is False, "puerta: 0.33 no pasa")
comprueba(UMBRAL_PRECISION == 0.5, "puerta: umbral declarado")

lanza(ValueError, lambda: evaluar("x", 5, 1, 0), "puerta: k=0 invalido")
lanza(ValueError, lambda: evaluar("x", 5, 7, 6), "puerta: relevantes>k invalido")
lanza(ValueError, lambda: evaluar("x", 5, -1, 6), "puerta: relevantes<0 invalido")

# -- eleccion de instrumento ----------------------------------------------
cands = [evaluar("2023/1230", 37, 1, 6), evaluar('"machinery regulation"', 13, 7, 8)]
comprueba(mejor_instrumento(cands).clase == "QUOTED_PHRASE", "eleccion: gana la frase")
lanza(LookupError, lambda: mejor_instrumento([evaluar("2023/1230", 37, 1, 6)]),
      "eleccion: sin candidato fiable DECLARA HUECO, no devuelve basura")

# -- normalizador ----------------------------------------------------------
n_sp = normalize_license(MIT)
n_nl = normalize_license(MIT, join="\n")
comprueba(n_sp[0] == n_nl[0], "norm: la longitud es invariante al join")
comprueba(n_sp[1] != n_nl[1], "norm: el hash NO es invariante al join")
sin = normalize_license(MIT, drop_copyright=False)
comprueba(sin[0] > n_sp[0], "norm: sin quitar copyright el texto es mas largo")

# el titular del copyright es lo que impide converger
OTRO = MIT.replace(b"Alguien Distinto", b"Otra Persona Con Nombre Mas Largo")
comprueba(normalize_license(MIT) == normalize_license(OTRO),
          "norm: quitando copyright, dos titulares convergen")
comprueba(normalize_license(MIT, drop_copyright=False)
          != normalize_license(OTRO, drop_copyright=False),
          "norm: sin quitarlo, NO convergen (clausula load-bearing)")

# CRLF y espacios no deben cambiar el resultado
comprueba(normalize_license(MIT.replace(b"\n", b"\r\n")) == n_sp, "norm: CRLF neutral")
comprueba(normalize_license(MIT.replace(b"to deal", b"to    deal")) == n_sp,
          "norm: espacios internos colapsados")

# no se inventan anclas para familias no publicadas
lanza(KeyError, lambda: check_ancla(MIT, "Apache-2.0"), "ancla: no inventa familia")
comprueba(("MIT", " ") in ANCLAS and ("MIT", "\n") in ANCLAS, "ancla: MIT publicada con sus 2 joins")
comprueba(ANCLAS[("MIT", " ")][0] == ANCLAS[("MIT", "\n")][0], "ancla: misma longitud")
comprueba(ANCLAS[("MIT", " ")][1] != ANCLAS[("MIT", "\n")][1], "ancla: hash distinto")

# -- snapshot --------------------------------------------------------------
RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "pase39_snapshot_censo.json")
comprueba(autocomprobar(RUTA) == 22, "snapshot: 22 aserciones")
with open(RUTA, encoding="utf-8") as fh:
    snap = json.load(fh)
comprueba(len(set(snap["variantes_numero"].values())) == 1, "snapshot: 4 escrituras, 1 total")
comprueba(len(snap["licencias_mit"]) == 6, "snapshot: 6 ficheros MIT")
comprueba(all(c["v21_space"] == [1020, "fe2a9817987f"] for c in snap["licencias_mit"].values()),
          "snapshot: 6/6 a la constante de la flota")
comprueba(len({c["crudo"] for c in snap["licencias_mit"].values()}) >= 5,
          "snapshot: >=5 tamanos crudos distintos (por eso el crudo no es test)")
comprueba(all(v == 0 for v in snap["ceros_genuinos"].values()), "snapshot: ceros son ceros")
comprueba(snap["techos_por_capa"]["runtime_bus"] > snap["techos_por_capa"]["calculo_norma"]
          > snap["techos_por_capa"]["expediente"], "snapshot: orden de capas (b)>(a)>(c)")

print(f"pase39_censo_instrument_gate_test: {OK} aserciones, {OK - len(FALLOS)} ok, {len(FALLOS)} fallos")
for f in FALLOS:
    print("  FALLO:", f)
sys.exit(1 if FALLOS else 0)
