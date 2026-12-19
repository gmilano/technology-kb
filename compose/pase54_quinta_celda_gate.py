"""Pase 54 — la QUINTA CELDA de la puerta del nombre vigente.

Hallazgo que la origina (intel/trends.md §387): la puerta del pase 53
(`pase53_nombre_vigente_gate.py`) modela un 2x2 sobre dos instrumentos y por
tanto tiene CUATRO celdas. Al ejecutarla en el pase 54 contra un nombre
inventado, la sonda de indice NO devolvio `total_count = 0`: devolvio
**HTTP 422 Validation Failed**, y el mensaje literal de GitHub dice:

    "the resources do not exist OR you do not have permission to view them"

Es decir: el instrumento de indice **no distingue INEXISTENTE de INVISIBLE**.
La puerta del pase 53 llego al veredicto correcto para el nombre inventado,
pero por un ACCIDENTE del manejo de errores (el `jq` fallaba y el valor caia
al `else`), no por diseno. Para un repositorio PRIVADO que SI existe, la
puerta del pase 53 habria dicho INEXISTENTE, que es falso.

Esta puerta anade la quinta celda y, sobre todo, **distingue los tres
resultados posibles de la sonda de indice en vez de dos**:

    indice: SI / NO / INDETERMINADO(422)

    ls_remote  indice          veredicto
    ---------  --------------  -----------------------------
    ALIVE      SI              VIGENTE
    ALIVE      NO              NOMBRE_CADUCADO
    ALIVE      INDETERMINADO   VIGENTE_NO_INDEXABLE   <-- quinta celda
    DEAD       NO              INEXISTENTE
    DEAD       INDETERMINADO   INEXISTENTE_O_INVISIBLE <-- quinta celda (bis)
    DEAD       SI              INCOHERENTE

Casos REALES medidos en el pase 54, ambos invisibles para un solo instrumento:
  - `coinbase/x402`             -> ALIVE + NO  -> NOMBRE_CADUCADO
    (git devuelve SHA 0e6e8c55d86b4f14234fb6e49a4052074fb93e57; el nombre vivo
     es `x402-foundation/x402`, 6.877*)
  - `vendure-ecommerce/vendure` -> ALIVE + NO  -> NOMBRE_CADUCADO

Las sondas se inyectan para que el test corra sin red.
"""
from __future__ import annotations

import subprocess
from typing import Callable

# --- veredictos -------------------------------------------------------------
VIGENTE = "VIGENTE"
CADUCADO = "NOMBRE_CADUCADO"
INEXISTENTE = "INEXISTENTE"
INCOHERENTE = "INCOHERENTE"
NO_INDEXABLE = "VIGENTE_NO_INDEXABLE"
INEXISTENTE_O_INVISIBLE = "INEXISTENTE_O_INVISIBLE"

# --- resultados de la sonda de indice ---------------------------------------
SI = "SI"
NO = "NO"
INDETERMINADO = "INDETERMINADO"

#: Solo estos veredictos pueden escribirse en la KB o en una propuesta.
#: `VIGENTE_NO_INDEXABLE` queda FUERA a proposito: si el indice no puede
#: confirmarlo, no se publica como hallazgo; se declara como pendiente.
PUBLICABLE = frozenset({VIGENTE})


def clasificar(ls_remote_alive: bool, indice: str) -> str:
    """Las SEIS celdas. Sin heuristica, sin valor por defecto silencioso."""
    if indice not in (SI, NO, INDETERMINADO):
        raise ValueError(f"indice invalido: {indice!r}")
    if ls_remote_alive:
        if indice == SI:
            return VIGENTE
        if indice == NO:
            return CADUCADO
        return NO_INDEXABLE
    if indice == SI:
        return INCOHERENTE
    if indice == NO:
        return INEXISTENTE
    return INEXISTENTE_O_INVISIBLE


def es_publicable(veredicto: str) -> bool:
    return veredicto in PUBLICABLE


# ---------------------------------------------------------------- sondas reales
def sonda_ls_remote(slug: str, timeout: int = 45) -> bool:
    return subprocess.run(
        ["git", "ls-remote", "--exit-code", f"https://github.com/{slug}", "HEAD"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout,
    ).returncode == 0


def sonda_indice(slug: str, timeout: int = 45) -> str:
    """Devuelve SI / NO / INDETERMINADO.

    INDETERMINADO es el caso 422: GitHub no distingue "no existe" de
    "no puedes verlo". No se colapsa a NO, que es el defecto del pase 53.
    """
    r = subprocess.run(
        ["gh", "api", "-X", "GET", "search/repositories",
         "-f", f"q=repo:{slug}", "--jq", ".total_count"],
        capture_output=True, text=True, timeout=timeout,
    )
    salida = (r.stdout or "") + (r.stderr or "")
    if "422" in salida or "Validation Failed" in salida:
        return INDETERMINADO
    texto = (r.stdout or "").strip()
    if not texto.isdigit():
        return INDETERMINADO
    return SI if int(texto) >= 1 else NO


def verificar(slug: str,
              ls_remote: Callable[[str], bool] = sonda_ls_remote,
              indice: Callable[[str], str] = sonda_indice) -> str:
    return clasificar(ls_remote(slug), indice(slug))
