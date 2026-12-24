#!/usr/bin/env python3
"""Controles de pase66_alias_canonico_gate. Sin red: las sondas se inyectan.

Incluye controles NEGATIVOS: un CANONICO legitimo debe quedar CALLADO (no marcarse
alias), porque una puerta que marca lo correcto se acaba apagando (leccion travel 83).
"""
import pathlib
import sys

# `python3 -I` quita el directorio del script de sys.path a proposito; se reinserta
# SOLO el del propio fichero, que es lo que la convencion de esta KB manda ejecutar.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pase66_alias_canonico_gate as G

FALLOS = []


def check(nombre, ok):
    print(("  OK   " if ok else "  FALLO ") + nombre)
    if not ok:
        FALLOS.append(nombre)


# --- 1. ALIAS: no visible, sirve refs, hay destino con el mismo SHA
r = G.clasificar("facebook/react",
                 sonda_sha=lambda s: "aaaaaaaaaaaa",
                 sonda_vis=lambda s: False,
                 sonda_cand=lambda s, tope=5: ["react/react"])
check("alias detectado y resuelto al nombre nuevo",
      r["clase"] == "ALIAS" and r["canonico"] == "react/react")

# --- 2. CANONICO: visible por repo: -> debe quedar CALLADO (control negativo)
r = G.clasificar("torvalds/linux",
                 sonda_sha=lambda s: "bbbbbbbbbbbb",
                 sonda_vis=lambda s: True,
                 sonda_cand=lambda s, tope=5: ["otro/linux"])
check("canonico legitimo NO se marca alias (negativo)",
      r["clase"] == "CANONICO" and r["canonico"] == "torvalds/linux")

# --- 3. SIN_REFS: el canal git no da nada
r = G.clasificar("nadie/nada",
                 sonda_sha=lambda s: None,
                 sonda_vis=lambda s: False,
                 sonda_cand=lambda s, tope=5: [])
check("sin refs se clasifica SIN_REFS", r["clase"] == "SIN_REFS")

# --- 4. VIVO_SIN_RESOLVER: vive, invisible, ningun candidato casa por SHA
r = G.clasificar("dueno/repo",
                 sonda_sha=lambda s: "ccccccccccc1" if s == "dueno/repo" else "dddddddddddd",
                 sonda_vis=lambda s: False,
                 sonda_cand=lambda s, tope=5: ["otro/repo"])
check("vivo e irresoluble -> INDETERMINADA, no 'muerto'",
      r["clase"] == "VIVO_SIN_RESOLVER" and r["canonico"] is None)

# --- 5. el propio slug entre los candidatos no se auto-resuelve como alias
r = G.clasificar("a/b",
                 sonda_sha=lambda s: "eeeeeeeeeeee",
                 sonda_vis=lambda s: False,
                 sonda_cand=lambda s, tope=5: ["A/B"])
check("el propio slug no se resuelve como su propio alias",
      r["clase"] == "VIVO_SIN_RESOLVER")

# --- 6. un 422 (modelado como no-visible) con refs vivas JAMAS es SIN_REFS
r = G.clasificar("great-expectations/great_expectations",
                 sonda_sha=lambda s: "ffffffffffff",
                 sonda_vis=lambda s: False,
                 sonda_cand=lambda s, tope=5: ["fivetran/great_expectations"])
check("422 con refs vivas no se confunde con ausencia (66-L1)",
      r["clase"] == "ALIAS")

print()
if FALLOS:
    print(f"ROJO: {len(FALLOS)} fallo(s)")
    sys.exit(1)
print("VERDE: 6/6 controles, 2 de ellos negativos")
