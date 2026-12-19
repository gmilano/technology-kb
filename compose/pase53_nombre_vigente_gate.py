"""Pase 53 — puerta del NOMBRE VIGENTE.

Hallazgo que la origina (intel/trends.md §375): `git ls-remote` devuelve ALIVE, con
SHA valido, para repositorios RENOMBRADOS, porque GitHub redirige en la capa `git`
sin decirlo. Un solo instrumento no distingue "nombre caducado" de "repo inexistente".

La puerta clasifica con DOS instrumentos independientes:

    ls_remote_alive : el nombre es ALCANZABLE por git
    en_indice       : el nombre aparece en search/repositories con `repo:`

    ALIVE + indice   -> VIGENTE
    ALIVE + sin ind. -> NOMBRE_CADUCADO   (el repo vive con OTRO nombre)
    DEAD  + sin ind. -> INEXISTENTE
    DEAD  + indice   -> INCOHERENTE       (nunca observado; se marca, no se asume)

Las sondas se inyectan para que el test corra sin red.
"""
from __future__ import annotations

import subprocess
from typing import Callable

VIGENTE = "VIGENTE"
CADUCADO = "NOMBRE_CADUCADO"
INEXISTENTE = "INEXISTENTE"
INCOHERENTE = "INCOHERENTE"

PUBLICABLE = frozenset({VIGENTE})


def clasificar(ls_remote_alive: bool, en_indice: bool) -> str:
    """Las cuatro celdas del 2x2. Sin heuristica y sin valor por defecto."""
    if ls_remote_alive and en_indice:
        return VIGENTE
    if ls_remote_alive and not en_indice:
        return CADUCADO
    if not ls_remote_alive and not en_indice:
        return INEXISTENTE
    return INCOHERENTE


def es_publicable(veredicto: str) -> bool:
    """Solo un nombre VIGENTE puede escribirse en la KB o en una propuesta."""
    return veredicto in PUBLICABLE


# ---------------------------------------------------------------- sondas reales
def sonda_ls_remote(slug: str, timeout: int = 45) -> bool:
    return subprocess.run(
        ["git", "ls-remote", "--exit-code", f"https://github.com/{slug}", "HEAD"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout,
    ).returncode == 0


def sonda_indice(slug: str, timeout: int = 45) -> bool:
    r = subprocess.run(
        ["gh", "api", "-X", "GET", "search/repositories",
         "-f", f"q=repo:{slug}", "--jq", ".total_count"],
        capture_output=True, text=True, timeout=timeout,
    )
    return r.returncode == 0 and r.stdout.strip() == "1"


def verificar(
    slug: str,
    ls_remote: Callable[[str], bool] = sonda_ls_remote,
    indice: Callable[[str], bool] = sonda_indice,
) -> str:
    return clasificar(ls_remote(slug), indice(slug))


# ------------------------------------------------------- prohibicion explicita
#  curl -sI NO sirve en este entorno: devuelve "HTTP/1.1 200 Connection
#  Established" tanto para un repo vivo como para uno inventado (es la respuesta
#  del tunel del proxy, no del recurso). Falla en direccion PERMISIVA.
CURL_PROHIBIDO = True

if __name__ == "__main__":  # pragma: no cover
    import sys
    for s in sys.argv[1:]:
        v = verificar(s)
        print(f"{s:46s} {v:16s} {'publicable' if es_publicable(v) else 'NO PUBLICAR'}")
