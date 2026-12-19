"""Test de la puerta del pase 53. Sin red: las sondas se inyectan."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pase53_nombre_vigente_gate import (  # noqa: E402
    CADUCADO, INCOHERENTE, INEXISTENTE, VIGENTE,
    clasificar, es_publicable, verificar,
)

SNAP = pathlib.Path(__file__).resolve().parent / "pase53_snapshot_nombres.json"


def test_las_cuatro_celdas():
    assert clasificar(True, True) == VIGENTE
    assert clasificar(True, False) == CADUCADO
    assert clasificar(False, False) == INEXISTENTE
    assert clasificar(False, True) == INCOHERENTE


def test_solo_vigente_es_publicable():
    assert es_publicable(VIGENTE)
    for v in (CADUCADO, INEXISTENTE, INCOHERENTE):
        assert not es_publicable(v), v


def test_reproduce_las_observaciones_del_pase():
    """Reproduce EXACTAMENTE lo medido el 2026-12-19 (ver snapshot)."""
    obs = json.loads(SNAP.read_text(encoding="utf-8"))["observaciones"]
    for o in obs:
        got = verificar(
            o["slug"],
            ls_remote=lambda _s, a=o["ls_remote_alive"]: a,
            indice=lambda _s, i=o["en_indice"]: i,
        )
        assert got == o["veredicto"], (o["slug"], got, o["veredicto"])


def test_el_caducado_no_se_publica_aunque_ls_remote_diga_alive():
    """La regresion que esta puerta existe para impedir."""
    v = verificar("kagenti/kagenti",
                  ls_remote=lambda _s: True, indice=lambda _s: False)
    assert v == CADUCADO and not es_publicable(v)


if __name__ == "__main__":
    import traceback
    fallos = 0
    for nombre, fn in sorted(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"  ok   {nombre}")
            except Exception:
                fallos += 1
                print(f"  FALLO {nombre}")
                traceback.print_exc()
    print("TODOS OK" if not fallos else f"{fallos} FALLOS")
    sys.exit(1 if fallos else 0)
