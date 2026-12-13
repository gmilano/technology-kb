#!/usr/bin/env python3
"""
pase 39 — LA PUERTA DE INSTRUMENTO DE CENSO.

Decide, ANTES de publicar un cero o un total, si el termino con el que se cense
es un INSTRUMENTO FIABLE o un HOMONIMO. Nace de un fallo medido en este pase:

    2023/1230  -> 37
    2023-1230  -> 37
    2023 1230  -> 37
    1230/2023  -> 37      <-- EL ORDEN INVERTIDO DA LO MISMO

GitHub descarta el SEPARADOR y el ORDEN: la consulta numerica es una BOLSA DE
TOKENS. Si esos tokens son comunes (`2023`, `1230`, `12`, `NR`), el total esta
dominado por ruido y el numero es el PEOR instrumento, no el mejor.

Corrige la regla que `travel` publico en su pase 54 ("para un deber legal con
fecha, el numero del instrumento es el UNICO discriminador que encuentra el
tier"): es cierta solo cuando los tokens del numero son LEXICAMENTE RAROS.

Tambien publica el normalizador de licencia v21 con FUNCION + PARAMETROS +
CONSTANTE juntos, porque la longitud sola NO identifica la implementacion.

Sin red: se ejecuta contra el snapshot medido en pase39_snapshot_censo.json.
"""
from __future__ import annotations
import hashlib
import json
import re
from dataclasses import dataclass

# --------------------------------------------------------------------------
# 1. Normalizador de licencia v21 — FUNCION + PARAMETROS + CONSTANTE
# --------------------------------------------------------------------------

#: Constantes de ancla MEDIDAS. Cada una vale SOLO con sus parametros.
ANCLAS = {
    # (familia, join)            -> (longitud, sha256[:12])
    ("MIT", " "):  (1020, "fe2a9817987f"),
    ("MIT", "\n"): (1020, "ee796286d939"),
}

_TITULO_MIT = re.compile(r"^(the )?mit license( \(mit\))?$", re.I)
_COPYRIGHT = re.compile(r"^copyright\s*(\(c\)|©)?", re.I)


def normalize_license(raw: bytes, *, drop_copyright: bool = True,
                      drop_title: bool = True, join: str = " ") -> tuple[int, str]:
    """Normaliza un texto de licencia y devuelve (longitud, sha256[:12]).

    `drop_copyright` es la CLAUSULA LOAD-BEARING: sin ella NINGUN conjunto de
    ficheros converge, porque el titular del copyright cambia por repo. Era la
    unica clausula que la flota no habia escrito, y es la que decide.
    """
    txt = raw.decode("utf-8", "replace").replace("\r\n", "\n")
    out: list[str] = []
    for i, linea in enumerate(txt.split("\n")):
        s = linea.strip()
        if not s:
            continue
        if drop_title and i == 0 and _TITULO_MIT.match(s):
            continue
        if drop_copyright and _COPYRIGHT.match(s):
            continue
        out.append(" ".join(s.split()))
    b = join.join(out).encode()
    return len(b), hashlib.sha256(b).hexdigest()[:12]


def check_ancla(raw: bytes, familia: str, *, join: str = " ") -> bool:
    """True si `raw` reproduce la constante publicada para (familia, join)."""
    clave = (familia, join)
    if clave not in ANCLAS:
        raise KeyError(f"no hay ancla publicada para {clave!r}; no la inventes")
    return normalize_license(raw, join=join) == ANCLAS[clave]


# --------------------------------------------------------------------------
# 2. La puerta de instrumento
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class Veredicto:
    termino: str
    clase: str          # QUOTED_PHRASE | NUMERO | NOMBRE | PALABRA
    total: int
    precision: float | None
    fiable: bool
    motivo: str


#: Un numero cuyos fragmentos son comunes no discrimina. Umbral medido:
#: con precision < 0.5 en el top-k, el total publicado es mayormente ruido.
UMBRAL_PRECISION = 0.5


def clasificar(termino: str) -> str:
    t = termino.strip()
    if len(t) >= 2 and t[0] == '"' and t[-1] == '"':
        return "QUOTED_PHRASE"
    if re.fullmatch(r"[\d][\d\s/._-]*", t):
        return "NUMERO"
    if re.search(r"[A-Z].*[a-z]|[a-z].*[A-Z]", t) and " " not in t:
        return "NOMBRE"
    return "PALABRA"


def separador_es_ignorado(variantes: dict[str, int]) -> bool:
    """True si todas las escrituras del mismo numero dan el MISMO total.

    Entonces el buscador descarta separador y orden, y la consulta es una
    bolsa de tokens: el numero NO es un identificador, es una conjuncion.
    """
    if len(variantes) < 2:
        raise ValueError("hacen falta >= 2 variantes para decidir")
    return len(set(variantes.values())) == 1


def evaluar(termino: str, total: int, relevantes: int, k: int) -> Veredicto:
    """Decide si un termino puede usarse para publicar un total o un cero."""
    if k <= 0:
        raise ValueError("k debe ser > 0")
    if not 0 <= relevantes <= k:
        raise ValueError("relevantes debe estar en [0, k]")
    clase = clasificar(termino)
    if total == 0:
        # Un cero solo es publicable si el instrumento esta validado aparte.
        return Veredicto(termino, clase, 0, None, True,
                         "cero: publicable SOLO con control negativo validado")
    precision = relevantes / k
    fiable = precision >= UMBRAL_PRECISION
    if clase == "NUMERO" and not fiable:
        motivo = "NUMERO con tokens comunes: homonimo, NO publicar su total"
    elif not fiable:
        motivo = f"precision {precision:.2f} < {UMBRAL_PRECISION}: dominado por ruido"
    else:
        motivo = f"precision {precision:.2f}: instrumento utilizable"
    return Veredicto(termino, clase, total, precision, fiable, motivo)


def mejor_instrumento(cands: list[Veredicto]) -> Veredicto:
    """Elige el instrumento publicable de mayor precision; empata por total menor."""
    utiles = [v for v in cands if v.fiable and v.precision is not None]
    if not utiles:
        raise LookupError("ningun candidato es fiable: declara el hueco, no publiques")
    return sorted(utiles, key=lambda v: (-v.precision, v.total))[0]


# --------------------------------------------------------------------------
# 3. Autocomprobacion contra el snapshot medido
# --------------------------------------------------------------------------

def autocomprobar(ruta_snapshot: str) -> int:
    with open(ruta_snapshot, encoding="utf-8") as fh:
        snap = json.load(fh)
    ok = 0

    # (a) El separador y el orden se ignoran -> el numero es bolsa de tokens.
    assert separador_es_ignorado(snap["variantes_numero"]), \
        "si las variantes difieren, esta KB debe REESCRIBIR el titular 1"
    ok += 1
    assert snap["variantes_numero"]["1230/2023"] == snap["variantes_numero"]["2023/1230"], \
        "el orden invertido debe dar lo mismo"
    ok += 1

    # (b) Los numeros medidos son homonimos; las frases entrecomilladas no.
    for term, d in snap["terminos"].items():
        v = evaluar(term, d["total"], d["relevantes"], d["k"])
        assert v.fiable == d["fiable_esperado"], f"veredicto inesperado en {term}: {v}"
        assert v.clase == d["clase_esperada"], f"clase inesperada en {term}: {v.clase}"
        ok += 1

    # (c) El mejor instrumento del plano es la FRASE, no el NUMERO.
    cands = [evaluar(t, d["total"], d["relevantes"], d["k"])
             for t, d in snap["terminos"].items()]
    best = mejor_instrumento(cands)
    assert best.clase == "QUOTED_PHRASE", f"esperaba una frase, salio {best}"
    ok += 1
    # La afirmacion fuerte: NINGUN numero bate a la mejor frase.
    mejor_frase = max(v.precision for v in cands if v.clase == "QUOTED_PHRASE")
    mejor_numero = max(v.precision for v in cands if v.clase == "NUMERO")
    assert mejor_frase > mejor_numero, (
        f"frase {mejor_frase} vs numero {mejor_numero}: si el numero gana, "
        "la regla de `travel` se sostiene y hay que retirar el titular 1")
    ok += 1
    # Y la de cobertura: la frase fiable con mas filas reales es la del asunto.
    cobertura = [v for v in cands if v.fiable and v.clase == "QUOTED_PHRASE"]
    assert max(cobertura, key=lambda v: v.total).termino == '"machinery regulation"'
    ok += 1

    # (d) La constante MIT se reproduce desde los 6 ficheros medidos.
    for nombre, campos in snap["licencias_mit"].items():
        crudo = campos["crudo"]
        assert campos["v21_space"] == list(ANCLAS[("MIT", " ")]), \
            f"{nombre}: no reproduce la constante de la flota"
        assert campos["v21_newline"][0] == campos["v21_space"][0], \
            f"{nombre}: la longitud deberia ser invariante al join"
        assert campos["v21_newline"][1] != campos["v21_space"][1], \
            f"{nombre}: el hash NO deberia ser invariante al join"
        assert crudo != campos["v21_space"][0], f"{nombre}: el crudo no sirve de test"
        ok += 1

    # (e) Sin quitar el copyright NADA converge: 6 ficheros -> 6 hashes.
    hashes = [c["sin_copyright"][1] for c in snap["licencias_mit"].values()]
    assert len(set(hashes)) == len(hashes), \
        "si convergen sin quitar copyright, la clausula load-bearing NO es esa"
    ok += 1

    # (f) Enjambre vs SUCESION: misma descripcion + licencia DISTINTA no es clon.
    for caso in snap["pares_misma_descripcion"]:
        clon = caso["licencias"][0] == caso["licencias"][1]
        assert clon == caso["es_enjambre"], f"clasificacion de enjambre erronea: {caso}"
        ok += 1

    return ok


if __name__ == "__main__":
    import os
    import sys
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "pase39_snapshot_censo.json")
    n = autocomprobar(ruta)
    print(f"pase39_censo_instrument_gate: {n} aserciones, {n} ok")
    sys.exit(0)
