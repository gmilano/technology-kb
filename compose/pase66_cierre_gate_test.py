#!/usr/bin/env python3
"""Controles de la puerta de cierre. Los NEGATIVOS son los importantes: una cabecera
legitima y una tabla dentro de un bloque de codigo deben quedar CALLADAS."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pase66_cierre_gate as G

FALLOS = []


def check(nombre, ok):
    print(("  OK   " if ok else "  FALLO ") + nombre)
    if not ok:
        FALLOS.append(nombre)


# NEGATIVO 1: cabecera legitima (con separadora) -> callada
legit = "| Agente | Repo | Licencia |\n|---|---|---|\n| goose | aaif-goose/goose | Apache-2.0 |\n"
check("cabecera legitima con separadora queda CALLADA", G.filas_huerfanas(legit) == [])

# NEGATIVO 2: tabla dentro de bloque de codigo -> callada
codigo = "```\n| Nombre | Repo | Licencia |\n```\n"
check("tabla en bloque de codigo queda CALLADA", G.filas_huerfanas(codigo) == [])

# NEGATIVO 3: fila de datos reales sin separadora (fila interior) -> callada
interior = "| Agente | Repo |\n|---|---|\n| OpenHands | OpenHands/OpenHands |\n| goose | aaif-goose/goose |\n"
check("filas interiores de datos quedan CALLADAS", G.filas_huerfanas(interior) == [])

# POSITIVO 1: cabecera huerfana de puro relleno -> se marca
trampa = "Texto previo.\n\n| Nombre | Repo | Licencia |\n\nMas texto.\n"
check("cabecera HUERFANA de relleno SE MARCA", len(G.filas_huerfanas(trampa)) == 1)

# POSITIVO 2: fila de puntos suspensivos huerfana -> se marca
puntos = "Texto.\n\n| ... | ... |\n\nfin\n"
check("fila de relleno '...' huerfana SE MARCA", len(G.filas_huerfanas(puntos)) == 1)

# NEGATIVO 4: fila huerfana con CONTENIDO real -> callada (no es relleno)
real = "Texto.\n\n| react/react | 251.514 | MIT |\n\nfin\n"
check("fila huerfana con datos reales queda CALLADA", G.filas_huerfanas(real) == [])

# frontmatter
check("frontmatter se parsea",
      G.frontmatter("---\nindustry: technology\nregion: Global\nupdated: 2026-12-24\n---\n\n# x")
      == {"industry": "technology", "region": "Global", "updated": "2026-12-24"})
check("sin frontmatter devuelve None", G.frontmatter("# sin nada") is None)

print()
if FALLOS:
    print(f"ROJO: {len(FALLOS)} fallo(s)")
    sys.exit(1)
print("VERDE: 8/8 controles, 4 de ellos NEGATIVOS")
