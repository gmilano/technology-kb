#!/usr/bin/env python3
"""
pase 35 — ¿es la reserva de derechos del plano EXPRESABLE en el formato que la cita?

El Código de Buenas Prácticas de la IA de Propósito General (Medida 1.3) remite a
`robots.txt` "consistent with RFC 9309". Este script mide si la lista canónica de
rastreadores de IA (`ai-robots-txt/ai.robots.txt`, MIT, 4.302★) puede expresarse en
RFC 9309, y si el analizador de la biblioteca estándar de Python coincide con la regla
normativa del propio RFC.

Sin credenciales. Sin dependencias fuera de la biblioteca estándar.
Entrada: robots.txt + robots.json de la lista canónica (se descargan si faltan).
Uso:  python3 -I pase35_robots_rfc9309_conformance.py [DIRECTORIO_DE_DATOS]
"""
import json, os, re, sys, urllib.request, urllib.robotparser

RAW = "https://raw.githubusercontent.com/ai-robots-txt/ai.robots.txt/main/"
# RFC 9309 §2.2.1 ABNF: product-token = 1*(%x2D / %x41-5A / %x5F / %x61-7A)
# es decir SOLO  "-"  A-Z  "_"  a-z .  Ni dígitos, ni espacios, ni puntos.
PRODUCT_TOKEN = re.compile(r'^[A-Za-z_-]+$')

def fetch(d, name):
    """Prefiere la INSTANTANEA fijada del pase 35 (para reproducir los numeros
    publicados); si no esta, descarga la lista viva, que cambia a diario."""
    snap = os.path.join(d, "pase35_snapshot_" + name)
    if os.path.exists(snap):
        return snap
    p = os.path.join(d, name)
    if not os.path.exists(p):
        with urllib.request.urlopen(RAW + name, timeout=30) as r:
            open(p, "wb").write(r.read())
    return p

def rfc9309_blocked(agent, declared):
    """Regla normativa: el token del rastreador debe COINCIDIR con un product-token
    declarado (sin distinguir mayusculas) o existir el comodin '*'. Un token declarado
    que no es un product-token valido NO PUEDE COINCIDIR: es inexpresable."""
    if "*" in declared:
        return True
    a = agent.lower()
    return any(PRODUCT_TOKEN.match(t) and t.lower() == a for t in declared)

def main():
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    os.makedirs(d, exist_ok=True)
    rtxt, rjson = fetch(d, "robots.txt"), fetch(d, "robots.json")
    lines = open(rtxt, encoding="utf-8").read().splitlines()
    declared = [l.split(":", 1)[1].strip() for l in lines if l.lower().startswith("user-agent:")]
    names = sorted(json.load(open(rjson, encoding="utf-8")).keys())

    bad = [t for t in declared if not PRODUCT_TOKEN.match(t)]
    spaces = [t for t in bad if " " in t]
    digits = [t for t in bad if any(c.isdigit() for c in t)]
    other = [t for t in bad if t not in spaces and t not in digits]

    rp = urllib.robotparser.RobotFileParser()
    rp.parse(lines)

    disagree = []
    for t in declared:
        std = not rp.can_fetch(t, "/")          # True => la stdlib lo considera BLOQUEADO
        rfc = rfc9309_blocked(t, declared)       # True => RFC 9309 lo considera BLOQUEADO
        if std != rfc:
            disagree.append((t, std, rfc))

    print(f"declarados en robots.txt .......... {len(declared)}")
    print(f"claves en robots.json ............. {len(names)}")
    print(f"lineas Disallow ................... {sum(1 for l in lines if l.lower().startswith('disallow:'))}")
    print(f"product-tokens INVALIDOS (RFC 9309) {len(bad)}  de {len(declared)}"
          f"  ({100.0*len(bad)/max(len(declared),1):.1f} %)")
    print(f"  .. con ESPACIO .................. {len(spaces)}")
    print(f"  .. con DIGITO ................... {len(digits)}")
    print(f"  .. otros ........................ {len(other)}  {other[:6]}")
    print(f"DESACUERDOS stdlib vs RFC 9309 .... {len(disagree)}  de {len(declared)}")
    for t, std, rfc in disagree[:12]:
        print(f"    {t!r:42s} stdlib_bloquea={std}  rfc9309_bloquea={rfc}")
    if len(disagree) > 12:
        print(f"    ... y {len(disagree)-12} mas")
    print("\nejemplos con ESPACIO (inexpresables en RFC 9309):", spaces[:8])
    print("ejemplos con DIGITO  (inexpresables en RFC 9309):", digits[:8])
    return 0

if __name__ == "__main__":
    sys.exit(main())
