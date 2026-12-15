#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test de la puerta del pase 47. Se ejecuta con:  python3 -I pase47_relacion_de_conjuntos_gate_test.py
Cero dependencias, cero red. Comprueba la LEY contra los signos REALMENTE MEDIDOS en el pase,
que viven en `pase47_snapshot_relacion.json` (instantanea, no se re-descarga nada).
"""
from __future__ import annotations
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pase47_relacion_de_conjuntos_gate import (  # noqa: E402
    INSTRUMENTOS_PASE47, Ausencia, apache_es_formulario_corto, autocomprobacion,
    contradice_la_prediccion, familia_licencia, razon_entre_censos, signo_medido,
)

FALLOS: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        FALLOS.append(msg)


def main() -> int:
    autocomprobacion()
    aqui = os.path.dirname(os.path.abspath(__file__))
    snap = json.load(open(os.path.join(aqui, "pase47_snapshot_relacion.json"), encoding="utf8"))

    # --- 1. Ningun instrumento contradice la relacion declarada ANTES de medir -----------
    por_nombre = {i.nombre: i for i in INSTRUMENTOS_PASE47}
    for clave, datos in snap["instrumentos"].items():
        inst = por_nombre[clave]
        medidos = datos["signos_medidos"]
        check(not contradice_la_prediccion(inst, medidos),
              f"{clave}: los signos medidos {sorted(set(medidos))} CONTRADICEN "
              f"la relacion declarada {inst.relacion}")
        check(datos["relacion"] == inst.relacion,
              f"{clave}: la instantanea declara {datos['relacion']} y el codigo {inst.relacion}")

    # --- 2. I1: 12 de 12 negativos, ni un solo positivo ---------------------------------
    i1 = snap["instrumentos"]["I1 --depth=1"]
    check(i1["signos_medidos"].count("NEGATIVO") == 12, "I1 deberia dar 12 negativos")
    check("POSITIVO" not in i1["signos_medidos"], "I1 NO puede dar un positivo")

    # --- 3. I4 y I5 salen de la MISMA plataforma y tienen signos OPUESTOS ---------------
    #        => la rama (g) de §328 (confusion por herramienta comun) queda REFUTADA.
    i4 = snap["instrumentos"]["I4 pushed_at"]["signos_medidos"]
    i5 = snap["instrumentos"]["I5 etiqueta de licencia"]["signos_medidos"]
    check("POSITIVO" in i4, "I4 debe sobrevalorar")
    check("NEGATIVO" in i5, "I5 debe infravalorar")
    check("NEGATIVO" not in i4, "I4 no puede infravalorar: pushed_at >= ultimo commit SIEMPRE")
    check("POSITIVO" not in i5, "I5 no puede sobrevalorar en este corpus")

    # --- 4. I7 yerra en AMBOS sentidos (el solapamiento parcial no tiene signo) ---------
    i7 = snap["instrumentos"]["I7 grep por alternacion"]["signos_medidos"]
    check(len({s for s in i7 if s != "SIN SIGNO ESTABLE"}) == 2,
          "I7 debe aparecer con los DOS signos (positivo aqui, negativo en travel 73)")

    # --- 5. signo_medido() es coherente con los pares crudos ----------------------------
    for par in snap["pares_crudos_I1"]:
        check(signo_medido(par["instrumento"], par["verdad"]) == par["signo"],
              f"signo_medido discrepa en {par['repo']}")

    # --- 6. Licencias: los bytes mandan ------------------------------------------------
    for caso in snap["licencias"]:
        if caso.get("texto_control"):
            check(familia_licencia(caso["texto_control"]) == caso["familia"],
                  f"familia_licencia falla en {caso['repo']}")
    corto = snap["apache_formulario_corto"]
    check(apache_es_formulario_corto(corto["texto"], corto["bytes"]),
          "el formulario corto de Apache debe reconocerse como concesion valida")

    # --- 7. Las longitudes de Apache NO son una constante -------------------------------
    largos = snap["apache_longitudes"]
    check(len(set(largos)) >= 10,
          f"se midieron {len(set(largos))} longitudes distintas de Apache-2.0; se esperaban >=10")
    check(11357 in largos and 11358 in largos,
          "faltan las dos longitudes que difieren en UN byte con hashes distintos")

    # --- 8. Toda ausencia publicada pasa la puerta --------------------------------------
    for a in snap["ausencias"]:
        ok, fallos = Ausencia(**a).valida()
        check(ok, f"ausencia invalida: {a['afirmacion']} -> {fallos}")

    # --- 9. Razones entre censos de distinta unidad: jamas como factor ------------------
    txt = razon_entre_censos(snap["censo_nombre"]["n"], snap["censo_nombre"]["unidad"],
                             snap["censo_codigo"]["n"], snap["censo_codigo"]["unidad"])
    check("NO CONMENSURABLES" in txt, "la razon nombre/codigo debe declararse no conmensurable")

    # --- 10. La cohorte es de historia COMPLETA ----------------------------------------
    check(snap["cohorte"]["clon_superficial_usado_como_fuente"] is False,
          "obligacion 33: --depth jamas como fuente")
    check(snap["cohorte"]["commits_historia_completa"] == 4549,
          "el denominador de commits cambio")

    if FALLOS:
        print(f"\nFALLOS ({len(FALLOS)}):")
        for f in FALLOS:
            print("  -", f)
        return 1
    print(f"\nOK — {snap['n_controles']} comprobaciones sobre los signos REALMENTE medidos")
    print("La ley de la relacion de conjuntos NO es contradicha por ningun instrumento.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
