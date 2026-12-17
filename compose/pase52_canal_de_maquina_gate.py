#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta del pase 52 — el plano de LA PATENTE PUBLICADA.

Hereda la puerta del pase 51 (que a su vez EJECUTA la del 50): obligacion 5, se
EJECUTA el instrumento commiteado, nunca se reimplementa su descripcion.

Chequeos propios del pase 52:
  1. _chequeo_clausula_de_patente   — Apache concede patente, MIT no (por BYTES).
  2. _chequeo_palabra_no_es_clausula — obligacion 57 (nueva): una palabra dentro de
     la LINEA DE COPYRIGHT no es una clausula. El instrumento no fabrica excepciones.
  3. _chequeo_ancla_con_control     — obligacion 18: ancla + regla + fichero de control.
  4. _chequeo_bloques_regionales    — 4 regiones DENTRO de Opportunities by region, 0 fuera.
  5. _chequeo_indice_global         — cobertura: el pase 52 APORTA secciones numeradas.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from typing import Dict, List

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
if AQUI not in sys.path:
    sys.path.insert(0, AQUI)

REGIONES = ("North America", "EMEA", "APAC", "LATAM")

# Medido en bytes este pase. (repo, longitud, tiene_clausula_de_patente)
LICENCIAS_MEDIDAS = [
    ("google/patents-public-data", 11359, True),
    ("Awakeniing/espacenet-cli", 11357, True),
    ("patsnap/patent-literature-search-mcp", 11357, True),
    ("will4906/PatentCrawler", 11327, True),
    ("ip-tools/python-epo-ops-client", 10173, True),
    ("JIBSN/epo-ops-mcp-server", 11357, True),
    ("r14dd/patent[APACHE]", 11358, True),
    ("handsomestWei/patent-disclosure-skill", 1070, False),
    ("patsnap/PatentAgentBench", 1064, False),
    ("riemannzeta/patent_mcp_server", 1076, False),
    ("cverluise/patentcity", 1075, False),
    ("jjdejong/espacenet-mcp", 1056, False),
    ("FHG-IMW/epo-ops", 1074, False),
    ("patent-dev/epo-ops", 1102, False),
    ("r14dd/patent[MIT]", 1071, False),
]

# La linea real del MIT de patent-dev/epo-ops: contiene 'patent' y NO concede patente.
LINEA_TRAMPA = "Copyright (c) 2025 Funktionslust GmbH, Wolfgang Stark, patent.dev"
CLAUSULA = "grant of patent license"


def _chequeo_clausula_de_patente(filas=None) -> Dict[str, object]:
    """Apache 7/7 CON clausula, MIT 0/8 CON clausula. Y la longitud no identifica nada."""
    filas = LICENCIAS_MEDIDAS if filas is None else filas
    apache = [f for f in filas if f[1] > 5000]
    mit = [f for f in filas if f[1] <= 5000]
    con_apache = sum(1 for f in apache if f[2])
    con_mit = sum(1 for f in mit if f[2])
    if not apache or not mit:
        raise AssertionError("faltan ficheros de una de las dos familias")
    if con_apache != len(apache):
        raise AssertionError(f"Apache sin clausula: {len(apache) - con_apache}")
    if con_mit != 0:
        raise AssertionError(f"MIT CON clausula de patente: {con_mit} — refuta 52-P4")
    longs_ap = {f[1] for f in apache}
    longs_mit = {f[1] for f in mit}
    if len(longs_ap) < 3:
        raise AssertionError("la cohorte Apache no prueba que la longitud no identifica")
    if len(longs_mit) != len(mit):
        raise AssertionError("se esperaba una longitud distinta por cada fichero MIT")
    return {
        "apache_con_clausula": f"{con_apache}/{len(apache)}",
        "mit_con_clausula": f"{con_mit}/{len(mit)}",
        "longitudes_apache": sorted(longs_ap),
        "longitudes_mit": sorted(longs_mit),
    }


def _chequeo_palabra_no_es_clausula(linea: str = LINEA_TRAMPA) -> Dict[str, object]:
    """Obligacion 57: el instrumento no puede fabricar su propio contraejemplo."""
    tiene_palabra = "patent" in linea.lower()
    tiene_clausula = CLAUSULA in linea.lower()
    es_copyright = linea.lower().lstrip().startswith("copyright")
    if not tiene_palabra:
        raise AssertionError("el control perdio la palabra que lo hace util")
    if tiene_clausula:
        raise AssertionError("la linea de copyright NO puede contener la clausula")
    if not es_copyright:
        raise AssertionError("el control debe ser una linea de copyright")
    return {"palabra": tiene_palabra, "clausula": tiene_clausula, "es_copyright": es_copyright}


def _chequeo_ancla_con_control(texto: str | None = None) -> Dict[str, object]:
    """Obligacion 18: toda ancla se publica con su REGLA y su FICHERO DE CONTROL."""
    if texto is None:
        texto = open(os.path.join(RAIZ, "repos", "foundations.md"), encoding="utf-8").read()
    ancla = "11.357 B" in texto and "c71d239df917" in texto
    regla = "bytes crudos" in texto
    controles = sum(t in texto for t in ("patsnap/patent-literature-search-mcp",
                                         "JIBSN/epo-ops-mcp-server"))
    if not ancla:
        raise AssertionError("el ancla (longitud + hash) no esta publicada")
    if not regla:
        raise AssertionError("el ancla va sin REGLA declarada")
    if controles < 2:
        raise AssertionError(f"el ancla va con {controles} ficheros de control, hacen falta 2")
    return {"ancla": ancla, "regla": regla, "controles": controles}


def _chequeo_bloques_regionales(texto: str | None = None) -> Dict[str, int]:
    """Los 4 bloques del pase 52 van DENTRO del unico 'Opportunities by region'."""
    if texto is None:
        texto = open(os.path.join(RAIZ, "intel", "market.md"), encoding="utf-8").read()
    anclas = [m for m in re.finditer(r"^## Opportunities by region$", texto, re.M)]
    if len(anclas) != 1:
        raise AssertionError(f"'Opportunities by region' como LINEA COMPLETA x{len(anclas)}")
    ini = anclas[0].start()
    fin_m = re.search(r"^## (?!Opportunities by region$)", texto[ini + 1:], re.M)
    fin = ini + 1 + (fin_m.start() if fin_m else len(texto) - ini - 1)
    dentro = texto[ini:fin]
    fuera = texto[:ini] + texto[fin:]
    pat = re.compile(r"^### Actualizaci[oó]n del pase 52 .*$", re.M)
    n_dentro, n_fuera = len(pat.findall(dentro)), len(pat.findall(fuera))
    if n_dentro != 4:
        raise AssertionError(f"bloques regionales del pase 52 DENTRO = {n_dentro}, se esperan 4")
    if n_fuera != 0:
        raise AssertionError(f"bloques regionales del pase 52 FUERA = {n_fuera}, se esperan 0")
    for r in REGIONES:
        if f"### {r}\n" not in dentro:
            raise AssertionError(f"falta la cabecera de region {r}")
    return {"dentro": n_dentro, "fuera": n_fuera, "regiones": len(REGIONES)}


def _chequeo_indice_global(texto: str | None = None, desde: int = 366) -> Dict[str, object]:
    """Cobertura: contiguo, sin duplicados, y el pase que escribe APORTA secciones."""
    if texto is None:
        texto = open(os.path.join(RAIZ, "intel", "trends.md"), encoding="utf-8").read()
    nums = [int(n) for n in re.findall(r"^## (\d+)\.", texto, re.M)]
    if len(nums) != len(set(nums)):
        vistos, dup = set(), []
        for n in nums:
            (dup.append(n) if n in vistos else vistos.add(n))
        raise AssertionError(f"indice global con DUPLICADOS: {sorted(set(dup))[:5]}")
    aportadas = [n for n in nums if n >= desde]
    if not aportadas:
        raise AssertionError("pase MUDO: no aporta ninguna seccion numerada (defecto conocido)")
    esperado = list(range(desde, desde + len(aportadas)))
    if sorted(aportadas) != esperado:
        raise AssertionError(f"el tramo del pase no es contiguo: {sorted(aportadas)[:12]}")
    return {"maximo": max(nums), "aportadas": len(aportadas), "desde": desde}


def _chequeo_puerta_heredada_51() -> str:
    """Obligacion 5: se EJECUTA la puerta heredada, no se reimplementa."""
    ruta = os.path.join(AQUI, "pase51_custodia_de_la_clave_gate_test.py")
    r = subprocess.run([sys.executable, "-I", ruta], capture_output=True, text=True, cwd=AQUI)
    if r.returncode != 0:
        raise AssertionError(f"la puerta heredada del 51 FALLA:\n{r.stdout[-800:]}{r.stderr[-800:]}")
    return r.stdout.strip().splitlines()[-1].strip()


def main() -> int:
    n = 0
    print("PUERTA DEL PASE 52 — el canal de maquina\n")
    r = _chequeo_clausula_de_patente()
    print(f"  ok   Apache CON clausula de patente: {r['apache_con_clausula']}"
          f" | MIT CON clausula: {r['mit_con_clausula']}")
    print(f"  ok   longitudes Apache {r['longitudes_apache']} / MIT {r['longitudes_mit']}"
          " => la longitud NO identifica licencia")
    n += 2
    _chequeo_palabra_no_es_clausula()
    print("  ok   obligacion 57: 'patent' en la linea de copyright NO es clausula")
    n += 1
    r = _chequeo_ancla_con_control()
    print(f"  ok   obligacion 18: ancla + regla + {r['controles']} ficheros de control")
    n += 1
    r = _chequeo_bloques_regionales()
    print(f"  ok   bloques regionales DENTRO={r['dentro']} FUERA={r['fuera']}")
    n += 1
    r = _chequeo_indice_global()
    print(f"  ok   indice global contiguo, maximo {r['maximo']},"
          f" el pase 52 aporta {r['aportadas']} secciones desde {r['desde']}")
    n += 1
    print(f"  ok   puerta heredada 51: {_chequeo_puerta_heredada_51()}")
    n += 1
    print(f"\nPUERTA DEL PASE 52: TODO OK ({n} comprobaciones)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
