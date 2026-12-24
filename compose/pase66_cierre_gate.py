#!/usr/bin/env python3
"""
pase66_cierre_gate.py — Puerta de cierre del pase: frontmatter, vocabulario de region,
ancla regional unica y la trampa «fila de cabecera publicada COMO DATO».

La definicion de la trampa esta CORREGIDA segun travel 83: una cabecera de tabla
markdown LEGITIMA debe quedar CALLADA. Para marcar hace falta que la fila sea
HUERFANA (sin fila separadora `|---|` debajo) Y que sus celdas sean RELLENO
(«nombre», «repo», «licencia», «descripcion», «...», vacias). Una puerta que marca
contenido correcto se acaba apagando, y asi es como se pierde una puerta.
"""
import pathlib
import re
import sys

REGIONES = {"North America", "EMEA", "APAC", "LATAM", "Global"}
RELLENO = {"nombre", "repo", "licencia", "descripcion", "descripción", "agente",
           "plataforma", "url", "estrellas", "...", "…", "x", "-", ""}
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]


def frontmatter(texto):
    if not texto.startswith("---\n"):
        return None
    fin = texto.find("\n---\n", 4)
    if fin == -1:
        return None
    d = {}
    for linea in texto[4:fin].splitlines():
        if ":" in linea:
            k, v = linea.split(":", 1)
            d[k.strip()] = v.strip()
    return d


def celdas(linea):
    return [c.strip().strip("*`").lower() for c in linea.strip().strip("|").split("|")]


def filas_huerfanas(texto):
    """Filas tipo tabla, sin separadora debajo y con TODAS las celdas de relleno."""
    fuera = []
    en_codigo = False
    lineas = texto.splitlines()
    for i, l in enumerate(lineas):
        if l.lstrip().startswith("```"):
            en_codigo = not en_codigo
            continue
        if en_codigo or not l.strip().startswith("|"):
            continue
        sig = lineas[i + 1] if i + 1 < len(lineas) else ""
        if re.match(r"^\s*\|[\s:|-]+\|\s*$", sig):      # tiene separadora -> legitima
            continue
        prev = lineas[i - 1] if i else ""
        if prev.strip().startswith("|"):                 # fila interior de una tabla
            continue
        c = celdas(l)
        if len(c) >= 2 and all(x in RELLENO for x in c):
            fuera.append((i + 1, l.strip()[:70]))
    return fuera


def revisar(raiz):
    raiz = pathlib.Path(raiz)
    fallos = []
    for rel in FICHEROS:
        f = raiz / rel
        if not f.exists():
            fallos.append(f"{rel}: NO EXISTE")
            continue
        t = f.read_text()
        fm = frontmatter(t)
        if fm is None:
            fallos.append(f"{rel}: SIN frontmatter YAML")
            continue
        for clave in ("industry", "region", "updated"):
            if clave not in fm:
                fallos.append(f"{rel}: frontmatter sin '{clave}'")
        if fm.get("region") not in REGIONES:
            fallos.append(f"{rel}: region '{fm.get('region')}' fuera del vocabulario cerrado")
        if fm.get("industry") != "technology":
            fallos.append(f"{rel}: industry '{fm.get('industry')}' != technology")
        for n, muestra in filas_huerfanas(t):
            fallos.append(f"{rel}:{n}: fila de cabecera HUERFANA publicada como dato -> {muestra}")
    m = (raiz / "intel/market.md").read_text()
    n_anclas = len(re.findall(r"^## Opportunities by region$", m, re.M))
    if n_anclas != 1:
        fallos.append(f"intel/market.md: {n_anclas} anclas 'Opportunities by region' (debe haber 1)")
    bloque = m.split("## Opportunities by region")[1].split("## Posicionamiento Globant")[0]
    hallados = set(re.findall(r"^### (North America|EMEA|APAC|LATAM)$", bloque, re.M))
    if hallados != {"North America", "EMEA", "APAC", "LATAM"}:
        fallos.append(f"intel/market.md: bloques regionales = {sorted(hallados)}")
    return fallos


if __name__ == "__main__":
    raiz = sys.argv[1] if len(sys.argv) > 1 else "."
    f = revisar(raiz)
    for x in f:
        print("  FALLO " + x)
    print(f"\n{'ROJO: ' + str(len(f)) + ' fallo(s)' if f else 'VERDE: cierre limpio'}")
    sys.exit(1 if f else 0)
