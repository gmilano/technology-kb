#!/usr/bin/env python3
"""
Gate del pase 61 (technology) — LA CLASE DE APERTURA DE LOS PESOS.

Regla que implementa, y que este pase MIDIÓ en bytes:
  el campo SPDX de una sola línea que publica la plataforma NO ES CITABLE
  cuando el propio fichero de licencia:
    (a) nombra DOS O MÁS familias de licencia distintas, o
    (b) nombra una concesión COMERCIAL / PROPIETARIA junto a una permisiva, o
    (c) tiene un hermano de licencia de MODELO separado del de CÓDIGO.
En esos tres casos hay que leer el fichero; en el resto, el campo sirve.

NORMALIZADOR DE PALABRAS DECLARADO (obligación 73), y es el de ESTE pase:
    tokens = re.findall(r"[A-Za-z0-9]+", texto)       # equivale a tr -cs 'A-Za-z0-9' '\n' | grep -c .
    CONJUNTO DE EXCLUSIÓN = vacío  (no se excluye nada: ni cabecera, ni copyright, ni URLs)
Se dice porque sin normalizador y sin conjunto de exclusión una constante de
palabras no es ni comparable ni refutable.
"""
import re

FAMILIAS = {
    "MIT":        [r"\bMIT License\b", r"\bMIT license\b"],
    "Apache-2.0": [r"\bApache License\b"],
    "AGPL-3.0":   [r"GNU AFFERO GENERAL PUBLIC LICENSE", r"GNU Affero General Public License"],
    "GPL":        [r"GNU GENERAL PUBLIC LICENSE"],
    "BUSL-1.1":   [r"Business Source License"],
}
COMERCIAL = [r"[Cc]ommercial [Ll]icense", r"Commercial Edition", r"COMMERCIAL USE"]


def contar_palabras(texto: str) -> int:
    return len(re.findall(r"[A-Za-z0-9]+", texto))


def familias_nombradas(texto: str):
    return sorted({f for f, pats in FAMILIAS.items() if any(re.search(p, texto) for p in pats)})


def tiene_concesion_comercial(texto: str) -> bool:
    return any(re.search(p, texto) for p in COMERCIAL)


def campo_spdx_citable(texto: str, hermano_de_modelo: bool = False):
    """Devuelve (citable: bool, motivo: str)."""
    fams = familias_nombradas(texto)
    if hermano_de_modelo:
        return False, "hay LICENSE de MODELO separado del de CODIGO: el campo refleja solo el codigo"
    if len(fams) >= 2:
        return False, f"el fichero nombra {len(fams)} familias: {'+'.join(fams)}"
    if tiene_concesion_comercial(texto) and fams:
        return False, f"concesion COMERCIAL junto a {fams[0]}"
    if tiene_concesion_comercial(texto):
        return False, "concesion COMERCIAL sin familia abierta reconocible"
    if len(fams) == 1:
        return True, f"fichero de una sola familia: {fams[0]}"
    return False, "ninguna familia reconocida"
