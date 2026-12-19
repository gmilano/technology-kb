#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pase 55 (2026-12-19) — PUERTA DEL ESTADO DEL NOMBRE, con TRES instrumentos.

Qué corrige respecto de los pases 53 y 54
-----------------------------------------
El pase 53 estableció que un nombre no se publica con un solo instrumento
(obligación 58) y el 54 descubrió que su puerta "tenía una celda de menos".
Este pase encuentra el motivo exacto, y es un defecto de MI PROPIA puerta:

    `total_count = 0` y `HTTP 422 Validation Failed` son respuestas DISTINTAS
    de la API de búsqueda, y la primera versión de esta puerta las colapsó en
    un único bucket "NO-RESUELVE".

Con ellas colapsadas, `securesign/model-transparency` salió etiquetado
NOMBRE_CADUCADO cuando en realidad es un FORK que la búsqueda excluye por
defecto. El experimento decisivo (ejecutado, no supuesto):

    repo:securesign/model-transparency             -> total_count = 0
    repo:securesign/model-transparency fork:true   -> total_count = 1, fork=True
    repo:huggingface/safetensors     fork:true     -> HTTP 422

Es decir: `fork:true` RESCATA a un fork y NO rescata a un nombre caducado.
Esa asimetría es la que separa las dos celdas.

Cuatro estados, y el instrumento que decide cada uno
----------------------------------------------------
    VIVO   + OK1                      -> NOMBRE_VIGENTE
    VIVO   + ZERO + fork:true OK1     -> FORK_NO_INDEXADO
    VIVO   + E422                     -> NOMBRE_CADUCADO  (confirmable por HEAD)
    MUERTO + E422/ZERO                -> NO_EXISTE

Y la confirmación fuerte del caducado: si el HEAD del nombre viejo es
IDÉNTICO al del candidato canónico, es el MISMO repositorio renombrado.
`huggingface/safetensors` y `safetensors/safetensors` comparten
`8e8e522e58371d7ea7590d51810481b890b6bd62` ⇒ renombrado, probado y no inferido.

⚠️ Lo que esta puerta NO hace: no dice si un modelo es benigno, ni si una
licencia permite redistribuir. Sólo responde "¿este nombre es el nombre con el
que hay que escribirlo en una propuesta?".
"""

from __future__ import annotations

VIVO, MUERTO = "VIVO", "MUERTO"
OK1, ZERO, E422, NA = "OK1", "ZERO", "E422", "NA"

NOMBRE_VIGENTE = "NOMBRE_VIGENTE"
FORK_NO_INDEXADO = "FORK_NO_INDEXADO"
NOMBRE_CADUCADO = "NOMBRE_CADUCADO"
NO_EXISTE = "NO_EXISTE"
ANOMALIA = "ANOMALIA"


def clasificar(ls_remote: str, repo_q: str, fork_q: str = NA) -> str:
    """Clasifica el estado de un nombre a partir de los tres instrumentos.

    No colapsa ZERO con E422: ésa fue exactamente la falta del pase 54.
    """
    if ls_remote not in (VIVO, MUERTO):
        raise ValueError("ls_remote debe ser VIVO o MUERTO, no %r" % (ls_remote,))
    if repo_q not in (OK1, ZERO, E422):
        raise ValueError("repo_q debe ser OK1, ZERO o E422, no %r" % (repo_q,))
    if fork_q not in (OK1, ZERO, E422, NA):
        raise ValueError("fork_q invalido: %r" % (fork_q,))

    if ls_remote == MUERTO:
        # Un nombre que git no resuelve no existe, diga lo que diga la busqueda.
        # Si la busqueda lo encontrara, el desacuerdo es una ANOMALIA de red.
        return NO_EXISTE if repo_q in (E422, ZERO) else ANOMALIA

    # ls_remote == VIVO
    if repo_q == OK1:
        return NOMBRE_VIGENTE
    if repo_q == ZERO:
        # Existe pero la busqueda lo filtra. El unico filtro por defecto
        # documentado que produce esto es la exclusion de forks.
        if fork_q == OK1:
            return FORK_NO_INDEXADO
        if fork_q == NA:
            # Honesto: sin el tercer instrumento NO se puede decidir.
            return ANOMALIA
        return ANOMALIA
    # repo_q == E422: el recurso no es buscable -> el nombre ya no es el vigente.
    return NOMBRE_CADUCADO


def confirma_renombrado(head_viejo: str | None, head_canonico: str | None) -> bool:
    """HEAD idéntico prueba que los dos nombres son el MISMO repositorio."""
    if not head_viejo or not head_canonico:
        return False
    return head_viejo == head_canonico


def publicable(estado: str) -> bool:
    """¿Se puede escribir este nombre en una propuesta a cliente?"""
    return estado == NOMBRE_VIGENTE


if __name__ == "__main__":
    import json
    import os
    import sys

    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "pase55_snapshot_nombres.json")
    with open(ruta, encoding="utf-8") as fh:
        datos = json.load(fh)

    fallos = 0
    for fila in datos["filas"]:
        obtenido = clasificar(fila["ls_remote"], fila["repo_q"], fila.get("fork_q", NA))
        marca = "ok " if obtenido == fila["esperado"] else "FALLO"
        if obtenido != fila["esperado"]:
            fallos += 1
        print("%s %-52s %s" % (marca, fila["slug"], obtenido))

    hf = next(f for f in datos["filas"] if f["slug"] == "huggingface/safetensors")
    canon = next(f for f in datos["filas"] if f["slug"] == "safetensors/safetensors")
    print("\nrenombrado confirmado por HEAD: %s" %
          confirma_renombrado(hf["head"], canon["head"]))
    print("publicables: %d de %d" %
          (sum(1 for f in datos["filas"] if publicable(clasificar(
              f["ls_remote"], f["repo_q"], f.get("fork_q", NA)))), len(datos["filas"])))
    sys.exit(1 if fallos else 0)
