"""Tests de la puerta de la quinta celda (pase 54). Sin red: sondas inyectadas."""
from __future__ import annotations

import pase54_quinta_celda_gate as g


def _fijo(alive: bool, indice: str):
    return (lambda _s: alive), (lambda _s: indice)


# ----------------------------------------------- las seis celdas, una por una
def test_vigente():
    assert g.clasificar(True, g.SI) == g.VIGENTE


def test_nombre_caducado():
    assert g.clasificar(True, g.NO) == g.CADUCADO


def test_quinta_celda_vigente_no_indexable():
    assert g.clasificar(True, g.INDETERMINADO) == g.NO_INDEXABLE


def test_inexistente():
    assert g.clasificar(False, g.NO) == g.INEXISTENTE


def test_quinta_celda_inexistente_o_invisible():
    assert g.clasificar(False, g.INDETERMINADO) == g.INEXISTENTE_O_INVISIBLE


def test_incoherente():
    assert g.clasificar(False, g.SI) == g.INCOHERENTE


# --------------------------------------------------- la regla de publicacion
def test_solo_vigente_es_publicable():
    assert g.es_publicable(g.VIGENTE)
    for v in (g.CADUCADO, g.INEXISTENTE, g.INCOHERENTE,
              g.NO_INDEXABLE, g.INEXISTENTE_O_INVISIBLE):
        assert not g.es_publicable(v), v


def test_no_indexable_no_se_publica():
    """La quinta celda NO es publicable: es un pendiente, no un hallazgo."""
    assert not g.es_publicable(g.NO_INDEXABLE)


# ------------------------------------------------- el defecto del pase 53
def test_el_422_no_se_colapsa_a_no():
    """Regresion del defecto que origina esta puerta.

    Con el mismo `ls_remote`, un 422 y un `total_count=0` deben dar
    veredictos DISTINTOS. La puerta del pase 53 los daba iguales.
    """
    assert g.clasificar(False, g.INDETERMINADO) != g.clasificar(False, g.NO)
    assert g.clasificar(True, g.INDETERMINADO) != g.clasificar(True, g.NO)


def test_indice_invalido_falla_fuerte():
    """Nada de valores por defecto silenciosos (M2 / AP-4 de AGENTS.md)."""
    try:
        g.clasificar(True, "quiza")
    except ValueError:
        return
    raise AssertionError("un indice invalido debe levantar ValueError")


# ------------------------------------------- los dos casos REALES del pase 54
def test_caso_real_coinbase_x402():
    """ALIVE por git (SHA valido) y AUSENTE del indice -> nombre caducado."""
    ls, ix = _fijo(True, g.NO)
    assert g.verificar("coinbase/x402", ls, ix) == g.CADUCADO


def test_caso_real_vendure():
    ls, ix = _fijo(True, g.NO)
    assert g.verificar("vendure-ecommerce/vendure", ls, ix) == g.CADUCADO


def test_caso_real_nombre_vivo():
    ls, ix = _fijo(True, g.SI)
    assert g.verificar("x402-foundation/x402", ls, ix) == g.VIGENTE
    assert g.es_publicable(g.verificar("x402-foundation/x402", ls, ix))


def test_caso_real_control_inventado():
    """El control inventado del pase 54: git DEAD + indice 422."""
    ls, ix = _fijo(False, g.INDETERMINADO)
    v = g.verificar("gmilano/repo-inventado-pase54-control", ls, ix)
    assert v == g.INEXISTENTE_O_INVISIBLE
    assert not g.es_publicable(v)


if __name__ == "__main__":
    fallos = 0
    for nombre, fn in sorted(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"  PASS {nombre}")
            except Exception as exc:                     # noqa: BLE001
                fallos += 1
                print(f"  FAIL {nombre}: {exc}")
    print(f"\n{'OK' if not fallos else f'{fallos} FALLOS'}")
    raise SystemExit(1 if fallos else 0)
