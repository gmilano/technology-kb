#!/usr/bin/env python3
"""
pase 65 — LA PUERTA DE CEGUERA DE INDICE.

Decide si una ruta AUSENTE de `search/repositories` esta MUERTA, TRANSFERIDA o
simplemente CIEGA EN EL INDICE, que es un tercer estado que el pase 64 no
ofrecia y que resulta ser el MAYORITARIO.

Medido en este pase sobre el censo COMPLETO de 1.713 slugs publicados:

    canal B no halla ................ 33 / 1.713 = 1,93 %
    de esos 33, canal A SIRVE refs ... 27 / 33    = 81,8 %   <-- CIEGOS, NO MUERTOS
    de esos 33, canal A no sirve ......6 / 33     = 18,2 %

=> la "discordancia" del pase 64 (2,5 % sobre muestra de 200) es REPRODUCIBLE
   pero NO es una tasa de ranciedad: 4 de cada 5 discordantes estan VIVOS.

Y la ceguera tiene FORMA, medida con control discriminante: el indice guarda
los repos SATELITE del dueño y omite el BUQUE INSIGNIA.

    user:ROCm      ROCm in:name        -> legacy-rocm-build, rocm-systems, hip ... y NO ROCm/ROCm
    user:dbt-labs  dbt-core in:name    -> dbt-core-bundles ...                 y NO dbt-labs/dbt-core
    user:block     goose in:name       -> goose-plugins, goose2 ...            y NO block/goose
    user:intel     cve-bin-tool in:name-> cve-bin-tool-action                  y NO intel/cve-bin-tool
    user:openai    agents.md in:name   -> VACIO
    user:facebook  react in:name       -> VACIO    (user:facebook = 1 repo, de 9 estrellas)

=> la ceguera esta SESGADA justo hacia los repos que una KB mas quiere citar,
   que es el signo CONTRARIO al que sospechaba la nominacion del pase 64 (§486):
   no es que los grandes se TRANSFIERAN mas; es que los grandes DESAPARECEN DEL
   INDICE mas. Mismo observable, causa opuesta.

REGLA QUE ESTA PUERTA IMPONE
----------------------------
Ninguna fila se marca muerta, transferida ni rancia por AUSENCIA en el canal B.
La ausencia en B es una PREGUNTA, no una respuesta. Y un 403 o un
`could not read Username` es NO PERMITIDO, jamas NO EXISTE.

Sin red: se ejecuta contra el snapshot medido en pase65_snapshot_ceguera.json.
"""
from __future__ import annotations
import json
import os
import re

RUTA_SNAPSHOT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "pase65_snapshot_ceguera.json")

#: Los unicos estados que esta KB admite para una ruta publicada.
VIVA          = "VIVA"            # canal A sirve refs
CIEGA         = "CIEGA_EN_INDICE"  # A sirve, B no halla  -> VIVA pero invisible
NO_PERMITIDA  = "NO_PERMITIDA"     # el canal NIEGA; no dice nada del mundo
INDETERMINADA = "INDETERMINADA"    # A no sirve y no se puede separar 404 de privado

#: `could not read Username` es GitHub pidiendo credenciales: cubre repo privado
#: Y repo inexistente con el MISMO texto. No se puede desempatar desde aqui.
_PIDE_CREDENCIAL = re.compile(r"could not read Username|Authentication failed", re.I)
_NEGATIVA = re.compile(r"\b403\b|access to this repository is not enabled|denied", re.I)


def clasificar(*, b_halla: bool, a_sirve: bool, a_error: str = "") -> str:
    """Clasifica una ruta a partir de los DOS canales, nunca de uno.

    `b_halla` es FALSO tanto cuando el repo no existe como cuando el indice no
    lo tiene. Por si solo no decide nada: por eso `a_sirve` es obligatorio.
    """
    if _NEGATIVA.search(a_error or ""):
        return NO_PERMITIDA
    if a_sirve:
        return VIVA if b_halla else CIEGA
    if _PIDE_CREDENCIAL.search(a_error or ""):
        return INDETERMINADA
    return INDETERMINADA


def tasa(numerador: int, denominador: int) -> float:
    """Tasa en %, con el denominador SIEMPRE explicito. Nunca se suman dos
    tasas de denominadores distintos (mina declarada en §486)."""
    if denominador <= 0:
        raise ValueError("denominador vacio: una tasa sin denominador no se publica")
    return round(100.0 * numerador / denominador, 2)


def precision_de_pagina(nombres: list[str], termino: str) -> float:
    """travel 83-L1, obligacion de flota: una cota de busqueda libre se publica
    con su PRECISION DE PAGINA, que solo se obtiene LEYENDO LOS NOMBRES.

    El termino se parte por no-alfanumericos porque GitHub tokeniza igual: por
    eso `ai-verify` cosecha `ai` + `verify` y su precision de pagina es 0 %.
    """
    if not nombres:
        raise ValueError("sin nombres leidos no hay precision que publicar")
    piezas = [p for p in re.split(r"[^a-z0-9]+", termino.lower()) if p]
    aciertos = sum(1 for n in nombres if all(p in n.lower() for p in piezas))
    return round(100.0 * aciertos / len(nombres), 1)


def cargar_snapshot(ruta: str = RUTA_SNAPSHOT) -> dict:
    with open(ruta, encoding="utf-8") as fh:
        return json.load(fh)


def main() -> int:
    s = cargar_snapshot()
    n = s["censo"]["slugs"]
    nb = s["censo"]["no_hallados_por_B"]
    av = s["censo"]["de_esos_A_sirve"]
    print(f"censo completo ................ {n} slugs")
    print(f"canal B no halla .............. {nb} = {tasa(nb, n)} %")
    print(f"  de esos, canal A SIRVE ...... {av} = {tasa(av, nb)} %  -> CIEGOS, NO MUERTOS")
    print(f"  de esos, A no sirve ......... {nb - av} = {tasa(nb - av, nb)} %  -> INDETERMINADOS")
    print(f"archivados (MISMO denominador)  {s['censo']['archivados']} = "
          f"{tasa(s['censo']['archivados'], n)} %   [NO se suma a la anterior]")
    for caso in s["control_discriminante"]:
        est = clasificar(b_halla=caso["b_halla"], a_sirve=caso["a_sirve"],
                         a_error=caso.get("a_error", ""))
        marca = "OK" if est == caso["esperado"] else "ROJO"
        print(f"  [{marca}] {caso['slug']:44s} -> {est}")
        if est != caso["esperado"]:
            return 1
    for p in s["precision_de_pagina"]:
        pr = precision_de_pagina(p["nombres_leidos"], p["termino"])
        print(f"  cota '{p['termino']}' = {p['total']} con precision de pagina {pr} % "
              f"sobre {len(p['nombres_leidos'])} nombres LEIDOS")
    print("VERDE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
