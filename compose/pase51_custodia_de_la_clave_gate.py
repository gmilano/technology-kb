# -*- coding: utf-8 -*-
"""Puerta del pase 51 (`technology`) — LA CUSTODIA DE LA CLAVE.

Hereda LITERALMENTE la puerta del pase 50 (que a su vez EJECUTA la del 48) y no
quita nada suyo. Anade UN chequeo nuevo, (N6), sobre el objeto que este pase
midio: la masa de estrellas por ESCALON DE CUSTODIA y por CLASE.

Por que (N6) y no otro: la nominacion de `travel` p76 pregunto que pasa cuando la
senal se CIFRA. La respuesta de este pase es que el cifrado no es el predictor y la
CUSTODIA si, y esa afirmacion es una ARITMETICA sobre un denominador. El pase 50
dejo escrito que el defecto estaba en el MEDIDOR y no en el dato; aqui el medidor
es una suma, asi que la suma se commitea con sus asserts en vez de escribirse a mano
en la prosa.

OBLIGACION 17, aplicada en codigo: la razon T2/T3 lleva su rama de DIVISION POR CERO
pre-declarada. Si el denominador es 0 NO se publica infinito: se publica el cero
absoluto con su denominador.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from typing import Dict, List, Tuple

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)

from pase50_canal_que_casa_gate import (  # noqa: E402
    PuertaRota,
    informe as informe_pase50,
)

SNAPSHOT = os.path.join(AQUI, "pase51_snapshot_custodia.json")

PERMISIVAS = {"MIT", "Apache-2.0", "BSD-3-Clause", "BSD-2-Clause", "ISC", "Zlib"}


def _snap() -> Dict[str, object]:
    with open(SNAPSHOT, encoding="utf-8") as fh:
        return json.load(fh)


def es_permisiva(spdx) -> bool:
    """Permisiva SOLO si el texto leido POR BYTES concede permisivamente.

    Un DUAL cuenta como permisivo unicamente para la parte que lo sea, asi que
    aqui NO se cuenta: se declara aparte. Sin concesion (None) nunca es permisiva.
    """
    if not spdx:
        return False
    return spdx in PERMISIVAS


# ------------------------------------------------- (N6) custodia de la clave
def _chequeo_custodia(snap: Dict[str, object], exigir_celda: bool = True) -> Dict[str, object]:
    """exigir_celda=False SOLO para probar en aislamiento la rama de division por
    cero: en el snapshot real esa rama es INALCANZABLE, porque la celda llena exige
    una fila T3 permisiva y esa fila aporta estrellas al denominador. Que la rama
    sea inalcanzable es un RESULTADO medido, no un chequeo que sobre."""
    repos = snap["repos"]
    out: Dict[str, object] = {}
    for tier in ("T1", "T2", "T3"):
        fil = [r for r in repos if r[5] == tier]
        if not fil:
            raise PuertaRota(f"escalon {tier} VACIO en el snapshot: nada que medir")
        perm = [r for r in fil if es_permisiva(r[2])]
        perm_c3 = [r for r in perm if r[6] == "C3"]
        c3 = [r for r in fil if r[6] == "C3"]
        sin = [r for r in fil if r[2] is None]
        out[tier] = {
            "repos": len(fil),
            "estrellas": sum(r[1] for r in fil),
            "permisivos": len(perm),
            "estrellas_permisivas": sum(r[1] for r in perm),
            "estrellas_permisivas_C3": sum(r[1] for r in perm_c3),
            "C3_repos": len(c3),
            "C3_estrellas": sum(r[1] for r in c3),
            "sin_concesion": len(sin),
            "tope": max(fil, key=lambda r: r[1])[0],
            "tope_estrellas": max(r[1] for r in fil),
        }

    # --- la prediccion 51-P0, con su cota y su rama indecidible DECLARADAS ---
    num = out["T2"]["estrellas_permisivas"]
    den = out["T3"]["estrellas_permisivas"]
    if den == 0:
        out["razon_T2_T3"] = None
        out["razon_T2_T3_lectura"] = (
            "INDEFINIDA: denominador 0. Se publica el cero absoluto con su "
            "denominador, NO infinito (obligacion 17)."
        )
    else:
        out["razon_T2_T3"] = round(num / den, 2)
        out["razon_T2_T3_lectura"] = (
            f"{num}/{den} = {num/den:.2f}x. Cota sellada: >=10x. "
            + ("ACIERTO" if num / den >= 10 else
               ("CON RESERVA: direccion si, magnitud no" if num / den > 1 else "REFUTADA"))
        )

    # (N6.a) La clase C3 NO desaparece al cifrar: es el nucleo de la ley del pase.
    if out["T3"]["C3_repos"] == 0:
        raise PuertaRota(
            "T3 sin clase aficionada: ESO seria la ley de travel p76 tal cual, y "
            "este pase afirma lo contrario. Si el snapshot dice 0, la prosa miente."
        )

    # (N6.b) La celda vacia pre-declarada: permisivo Y ruta protegida en T3.
    celda = [r for r in repos
             if r[5] == "T3" and es_permisiva(r[2]) and "ruta protegida" in (r[8] or "")]
    out["celda_permisivo_ruta_protegida"] = [r[0] for r in celda]
    if exigir_celda and not celda:
        raise PuertaRota(
            "la celda pre-declarada figura como VACIA, pero el pase 51 la declaro "
            "LLENA por intel/hdcp. Snapshot y prosa no concuerdan."
        )

    # (N6.c) El recuento no es la medicion: toda fila publicada se leyo.
    no_leidas = [r[0] for r in repos if not r[7]]
    if no_leidas:
        raise PuertaRota(f"filas en el snapshot NO declaradas en plano: {no_leidas}")
    return out


# ------------------------------- (N7) anclas: regla Y control, SIEMPRE (obl. 18)
def _chequeo_anclas_con_control(snap: Dict[str, object]) -> Dict[str, int]:
    anclas = snap["anclas"]
    for nombre, a in anclas.items():
        for campo in ("bytes", "sha12", "regla", "control", "reproducido_fuera_de_muestra"):
            if not a.get(campo):
                raise PuertaRota(
                    f"ancla {nombre}: falta {campo!r}. Obligacion 18: toda ancla se "
                    f"publica con su REGLA y su FICHERO DE CONTROL concreto."
                )
        if not a["reproducido_fuera_de_muestra"]:
            raise PuertaRota(f"ancla {nombre}: 0 reproducciones fuera de muestra")
    return {n: len(a["reproducido_fuera_de_muestra"]) for n, a in anclas.items()}


# --------------------- (N8) el censo por NOMBRE no arbitra: denominador cero
def _chequeo_sonda_triple(snap: Dict[str, object]) -> Dict[str, object]:
    c = snap["censos"]
    nombre_en_plano = sum(x[3] for x in c["nombre_del_plano"])
    nombre_leidas = sum(x[2] for x in c["nombre_del_plano"])
    voc_en_plano = sum(x[3] for x in c["vocabulario_de_practica"])
    voc_leidas = sum(x[2] for x in c["vocabulario_de_practica"])
    if nombre_leidas == 0 or voc_leidas == 0:
        raise PuertaRota("un censo sin filas LEIDAS no es una medicion")
    res = {
        "nombre_del_plano": {"leidas": nombre_leidas, "en_plano": nombre_en_plano},
        "vocabulario_de_practica": {"leidas": voc_leidas, "en_plano": voc_en_plano},
    }
    if nombre_en_plano == 0:
        res["razon"] = None
        res["lectura"] = (
            f"INDEFINIDA: el censo por NOMBRE da {nombre_en_plano} aciertos en plano "
            f"sobre {nombre_leidas} filas LEIDAS. La cota sellada (>=50x) no se puede "
            f"cobrar ni refutar: no hay denominador. Se publica el cero con su "
            f"denominador (obligacion 17)."
        )
    else:
        res["razon"] = round(voc_en_plano / nombre_en_plano, 2)
    return res


def _chequeo_pase51_extendio_el_indice() -> Dict[str, object]:
    """El defecto que el pase 50 hallo: un pase MUDO deja el indice DETENIDO y la
    monotonia no lo ve. Aqui se exige que el pase 51 aporte seccion numerada."""
    with open(os.path.join(RAIZ, "intel", "trends.md"), encoding="utf-8") as fh:
        t = fh.read()
    m = re.search(r"^## Pase 51 \(", t, re.M)
    if not m:
        raise PuertaRota("intel/trends.md no tiene bloque '## Pase 51 ('")
    nums = [int(x) for x in re.findall(r"^## (\d+)\.", t[m.start():], re.M)]
    if not nums:
        raise PuertaRota(
            "el pase 51 seria el OCTAVO pase mudo: tiene bloque pero NINGUNA seccion "
            "numerada. La monotonia no lo veria; la cobertura si."
        )
    if min(nums) != 356:
        raise PuertaRota(f"el pase 51 debe reanudar el indice en 356, empieza en {min(nums)}")
    return {"secciones_nuevas": len(nums), "desde": min(nums), "hasta": max(nums)}


def _chequeo_puerta_heredada_50() -> str:
    """Obligacion 5: se EJECUTA el instrumento commiteado, no se reimplementa."""
    ruta = os.path.join(AQUI, "pase50_canal_que_casa_gate_test.py")
    if not os.path.exists(ruta):
        raise PuertaRota("la puerta heredada del pase 50 NO esta en el arbol")
    r = subprocess.run([sys.executable, "-I", ruta], capture_output=True, text=True, cwd=AQUI)
    if r.returncode != 0:
        raise PuertaRota(f"la puerta heredada del pase 50 FALLA:\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}")
    return r.stdout.strip().splitlines()[-1]


def informe() -> Dict[str, object]:
    snap = _snap()
    return {
        "puerta_heredada_pase50": _chequeo_puerta_heredada_50(),
        "higiene_pase50": informe_pase50(),
        "custodia": _chequeo_custodia(snap),
        "anclas": _chequeo_anclas_con_control(snap),
        "sonda_triple": _chequeo_sonda_triple(snap),
        "indice_global_pase51": _chequeo_pase51_extendio_el_indice(),
    }


if __name__ == "__main__":
    print(json.dumps(informe(), indent=2, ensure_ascii=False))
