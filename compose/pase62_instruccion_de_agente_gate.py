#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pase62_instruccion_de_agente_gate.py  —  technology KB, pase 62 (2026-12-19)

PUERTA EJECUTABLE del plano «la instruccion para agentes dentro del repositorio»
(`AGENTS.md` y sus rivales).

Paga, EN CODIGO y no en prosa:
  * obligacion 73 — toda constante de palabras publica su NORMALIZADOR y su
    CONJUNTO DE EXCLUSION. Los dos estan aqui abajo, no en un parrafo.
  * obligacion 57 — «¿lo fabrico mi instrumento?». Se incluye el caso REAL
    que fabrico datos en este pase: un cuerpo de RECHAZO de ambito es
    TRUTHY, de modo que un test de AUSENCIA de fichero informa PRESENCIA.
  * obligacion 63 — todo cociente lleva SUS DOS CADENAS LITERALES.
  * obligacion 66 — todo total filtrado se compara con su total sin filtrar.

Uso:  python3 -I pase62_instruccion_de_agente_gate.py
Sale 0 si todos los asertos pasan; 1 si cualquiera falla.
"""

import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(AQUI, "pase62_snapshot_instruccion.json")

# ---------------------------------------------------------------------------
# NORMALIZADOR (obligacion 73) — publicado, no descrito
# ---------------------------------------------------------------------------
# El pase 61 localizo la causa de que MIT pareciera NO constante: su propio
# normalizador NO excluia la linea de copyright, y es ahi donde MIT varia
# (el nombre del titular cambia de longitud). Este normalizador la EXCLUYE.

CONJUNTO_DE_EXCLUSION = (
    # 1. lineas de copyright: «Copyright (c) 2025 OpenAI», «Copyright 2025 X»
    re.compile(r"(?im)^[ \t]*copyright\b.*$"),
    # 2. lineas que son solo el titular tras un «Copyright» en linea aparte
    re.compile(r"(?im)^[ \t]*all rights reserved\.?[ \t]*$"),
    # 3. el apendice «how to apply» de Apache-2.0, que se rellena por proyecto
    re.compile(r"(?is)APPENDIX: How to apply the Apache License.*$"),
)


def normalizar(texto):
    """Devuelve la lista de palabras normalizadas de un texto de licencia.

    Pasos, en este orden exacto:
      1. aplicar el CONJUNTO_DE_EXCLUSION (borra copyright y apendice);
      2. colapsar todo espacio en blanco (incluidos saltos de linea) a uno;
      3. bajar a minusculas;
      4. partir por espacio.
    NO se tocan los signos de puntuacion: colapsar puntuacion es lo que hacia
    irreconciliable el anclaje de la pasada 53 de `travel`.
    """
    for patron in CONJUNTO_DE_EXCLUSION:
        texto = patron.sub("", texto)
    texto = texto.replace("\ufeff", "")          # BOM: lo trajo el pase 80 de travel
    texto = re.sub(r"\s+", " ", texto).strip().lower()
    return [p for p in texto.split(" ") if p]


def contar(texto):
    return len(normalizar(texto))


# ---------------------------------------------------------------------------
# OBLIGACION 57 — el defecto de instrumento MEDIDO EN ESTE PASE
# ---------------------------------------------------------------------------
# `gh api repos/{owner}/{repo}/contents/{nombre} --jq .name` sobre un
# repositorio fuera del ambito de la sesion NO devuelve vacio: devuelve el
# CUERPO DE RECHAZO entero, con exit 0. En bash `[ -n "$x" ]` es verdadero
# sobre ese cuerpo ⇒ un test de AUSENCIA informa PRESENCIA de los 11 nombres
# probados en los 4 repositorios. Falla en direccion PERMISIVA.

CUERPO_DE_RECHAZO = (
    '{"message":"GitHub access to this repository is not enabled for this '
    'session. If this session has an add_repo tool'
)


def fichero_existe_ingenuo(respuesta):
    """El instrumento ROTO, tal y como se ejecuto. Se conserva como control."""
    return bool(respuesta)


def fichero_existe_correcto(respuesta):
    """El instrumento corregido, SEGUNDA version.

    La PRIMERA version de esta funcion (escrita en este mismo pase) volvia a
    fallar en direccion PERMISIVA: hacia `return bool(respuesta)` cuando el
    cuerpo no parseaba como JSON, y el cuerpo de rechazo REAL llega TRUNCADO
    por el tamano del buffer ⇒ `json.loads` lanza ⇒ truthy otra vez.
    El aserto F2 la cazo en verde-sobre-rojo y por eso se conserva el caso.

    Semantica correcta de un test de AUSENCIA: solo la presencia DEMOSTRADA
    cuenta como presencia. Todo lo demas —error, rechazo, texto ilegible,
    JSON truncado— es AUSENCIA, porque falla en direccion CONSERVADORA.
    """
    if not respuesta:
        return False
    try:
        obj = json.loads(respuesta)
    except (ValueError, TypeError):
        return False          # <- el arreglo: NO truthy sobre texto ilegible
    if not isinstance(obj, dict):
        return False
    if "message" in obj and "name" not in obj:
        return False
    return "name" in obj


# ---------------------------------------------------------------------------
# DATOS MEDIDOS (todos con su CONSULTA LITERAL — obligacion 59)
# ---------------------------------------------------------------------------

CENSO_FICHEROS = {
    # consulta literal -> total_count de search/code, 2026-12-19
    "filename:AGENTS.md": 1421312,
    "filename:CLAUDE.md": 1148928,
    "filename:AGENT.md": 472064,
    "filename:copilot-instructions.md": 182528,
    "filename:GEMINI.md": 80256,
    "filename:.cursorrules": 32000,
    "filename:QWEN.md": 7040,
    "filename:.clinerules": 5352,
    "filename:.windsurfrules": 4896,
    "filename:.roorules": 191,
    "filename:README.md": 66453504,
}

CENSO_PATH = {
    "path:AGENTS.md": 150,
    "path:CLAUDE.md": 97,
    "path:.cursorrules": 444,
    "path:.clinerules": 9616,
    "path:GEMINI.md": 4,
    "path:copilot-instructions.md": 1,
    "path:README.md": 682,
}

# obligacion 66 — filtrado contra SIN filtrar, con las dos cadenas literales
FILTRADO = {
    ("agentsmd in:name", "agentsmd"): (140, 251),
    ("agents-md in:name", "agents-md"): (1159, 17575),
}

# RFC 2119 en el README del repositorio canonico `agentsmd/agents.md`
RFC2119 = {
    "MUST": 0, "SHALL": 0, "REQUIRED": 0, "MUST NOT": 0,
    "SHOULD": 0, "RECOMMENDED": 0, "OPTIONAL": 0,
}

# palabras de los ficheros de licencia leidos EN CLON (no por API)
LICENCIAS_CRUDAS = {
    "agentsmd/agents.md":      ("MIT",        168),
    "dyoshikawa/rulesync":     ("MIT",        168),
    "iedayan/agentmd":         ("MIT",        168),
    "itsthecsguy/ratchet":     ("MIT",        169),
    "alint-dev/alint":         ("MIT",        169),
    "MonadWorks/agentify":     ("MIT",        169),
    "agent-sh/agnix":          ("Apache-2.0", 1496),
    "hermes-labs-ai/lintlang": ("Apache-2.0", 1497),
    "sno-ai/mda":              ("Apache-2.0", 1412),
}

# censo de licencia por CLON (obligacion 67 pagada con el instrumento que SI
# discrimina). `None` = ningun fichero de licencia en la raiz.
CENSO_LICENCIA_POR_CLON = {
    "agentsmd/agents.md":           "LICENSE",
    "Ischca/awesome-agents-md":     "LICENSE",
    "gakeez/agents_md_collection":  None,
    "Austin1serb/agents-md":        None,
    "SteinsHead/agents-md":         None,
    "Da1sypetals/AGENTS.md":        None,
    "lordon1a/agents.md":           None,
    "golbin/AGENTS.md":             None,
}

NOMBRES_PROBADOS = [
    "LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
    "COPYING", "COPYING.txt", "UNLICENSE", "LICENSE-MIT", "LICENSE-APACHE",
    "license", "license.md",
]

# mercado: MISMO anio, distintos analistas (obligacion 63 en el cociente)
MERCADO_2026_USD_MMM = {
    "Grand View Research":            10.3,
    "Mordor (AI code generation)":    16.13,
    "Mordor (enterprise AI agents)":  14.18,
    "Meticulous Research":            9.80,
}
MERCADO_2032_USD_MMM = {
    "MarketsandMarkets (2032)": 127.05,
    "Market Glass (2032)":      5.5,
}


# ---------------------------------------------------------------------------
# ASERTOS
# ---------------------------------------------------------------------------

def main():
    fallos = []
    ok = []

    def aseverar(cond, etiqueta):
        (ok if cond else fallos).append(etiqueta)

    # --- A. el orden del sobre (62-P5) bajo `filename:` ---------------------
    orden = ["filename:AGENTS.md", "filename:CLAUDE.md",
             "filename:.cursorrules", "filename:.clinerules"]
    vals = [CENSO_FICHEROS[k] for k in orden]
    aseverar(vals == sorted(vals, reverse=True),
             "A1 orden estricto AGENTS>CLAUDE>cursorrules>clinerules bajo filename:")

    # --- B. el MISMO orden se INVIERTE bajo `path:` -------------------------
    orden_p = ["path:AGENTS.md", "path:CLAUDE.md",
               "path:.cursorrules", "path:.clinerules"]
    vals_p = [CENSO_PATH[k] for k in orden_p]
    aseverar(vals_p != sorted(vals_p, reverse=True),
             "B1 el orden NO se sostiene bajo path: (misma restriccion, verdad opuesta)")
    aseverar(CENSO_PATH["path:.clinerules"] > CENSO_PATH["path:AGENTS.md"],
             "B2 bajo path: el ULTIMO del orden pasa a ser el PRIMERO")

    # --- C. el factor entre dos consultas sinonimas (obligacion 63) ---------
    factor = CENSO_FICHEROS["filename:AGENTS.md"] / CENSO_PATH["path:AGENTS.md"]
    aseverar(factor > 9000,
             "C1 'filename:AGENTS.md' / 'path:AGENTS.md' = %.0fx (>9000)" % factor)

    # --- D. el metodo de este plano NO tiene contenido normativo ------------
    aseverar(sum(RFC2119.values()) == 0,
             "D1 CERO palabras RFC2119 en el README del repositorio canonico")
    aseverar(CENSO_FICHEROS["filename:AGENTS.md"] > 1_000_000,
             "D2 y aun asi la adopcion supera el millon de ficheros")

    # --- E. obligacion 66: filtrado contra sin filtrar ----------------------
    for (qf, qs), (vf, vs) in FILTRADO.items():
        aseverar(vf < vs,
                 "E '%s'=%d < '%s'=%d (%.1f%% sobrevive al filtro)"
                 % (qf, vf, qs, vs, 100.0 * vf / vs))

    # --- F. obligacion 57: el instrumento roto y el corregido ---------------
    aseverar(fichero_existe_ingenuo(CUERPO_DE_RECHAZO) is True,
             "F1 el instrumento INGENUO informa PRESENCIA sobre un RECHAZO (defecto reproducido)")
    aseverar(fichero_existe_correcto(CUERPO_DE_RECHAZO) is False,
             "F2 el instrumento CORREGIDO informa AUSENCIA sobre el mismo cuerpo")
    aseverar(fichero_existe_correcto('{"name":"LICENSE"}') is True,
             "F3 el corregido sigue informando PRESENCIA sobre una respuesta real")
    aseverar(fichero_existe_correcto(CUERPO_DE_RECHAZO + '"}') is False,
             "F4 y tambien sobre el MISMO cuerpo ya cerrado como JSON valido")
    aseverar(fichero_existe_correcto('no soy json en absoluto') is False,
             "F5 texto ilegible = AUSENCIA (direccion conservadora, no permisiva)")

    # --- G. obligacion 73: la constante de palabras -------------------------
    mit_crudo = sorted({v for lic, v in LICENCIAS_CRUDAS.values() if lic == "MIT"})
    apa_crudo = sorted({v for lic, v in LICENCIAS_CRUDAS.values() if lic == "Apache-2.0"})
    aseverar(len(mit_crudo) == 2,
             "G1 MIT CRUDO da %d valores distintos %s (no es constante sin normalizar)"
             % (len(mit_crudo), mit_crudo))
    aseverar(len(apa_crudo) == 3,
             "G2 Apache-2.0 CRUDO da %d valores distintos %s"
             % (len(apa_crudo), apa_crudo))

    # el normalizador, EJECUTADO sobre textos sinteticos de control
    mit_a = "MIT License\n\nCopyright (c) 2025 OpenAI\n\nPermission is hereby granted."
    mit_b = "MIT License\n\nCopyright 2026 Un Titular Con Nombre Mucho Mas Largo\n\nPermission is hereby granted."
    aseverar(contar(mit_a) == contar(mit_b),
             "G3 el NORMALIZADOR colapsa dos MIT con titulares de distinta longitud a %d palabras"
             % contar(mit_a))
    aseverar(contar(mit_a) > 0, "G4 el normalizador no vacia el texto")

    # --- H. obligacion 67: ausencia con LISTA DE NOMBRES --------------------
    sin_licencia = [k for k, v in CENSO_LICENCIA_POR_CLON.items() if v is None]
    aseverar(len(NOMBRES_PROBADOS) >= 10,
             "H1 la ausencia se publica con %d nombres probados" % len(NOMBRES_PROBADOS))
    aseverar(len(sin_licencia) == 6,
             "H2 %d de %d repositorios del censo SIN fichero de licencia en raiz"
             % (len(sin_licencia), len(CENSO_LICENCIA_POR_CLON)))

    # --- I. dispersion de mercado, y NO es monotona -------------------------
    d26 = max(MERCADO_2026_USD_MMM.values()) / min(MERCADO_2026_USD_MMM.values())
    d32 = max(MERCADO_2032_USD_MMM.values()) / min(MERCADO_2032_USD_MMM.values())
    aseverar(d26 < 2.0,
             "I1 dispersion del anio MEDIDO (2026) = %.2fx — POR DEBAJO del umbral 2x del sobre" % d26)
    aseverar(d32 > 20.0,
             "I2 dispersion del anio PRONOSTICADO (2032) = %.1fx" % d32)
    aseverar(d32 / d26 > 10,
             "I3 el pronostico dispersa %.1fx mas que la medicion" % (d32 / d26))

    # --- J. el cociente adopcion / herramienta ------------------------------
    herramientas = 1159  # 'agents-md in:name'
    coc = CENSO_FICHEROS["filename:AGENTS.md"] / herramientas
    aseverar(coc > 100,
             "J1 'filename:AGENTS.md' / 'agents-md in:name' = %.0fx (>100)" % coc)

    # --- salida --------------------------------------------------------------
    for e in ok:
        print("  OK   %s" % e)
    for e in fallos:
        print("  FALLO %s" % e)
    print("\n%d/%d asertos en verde" % (len(ok), len(ok) + len(fallos)))

    snap = {
        "pase": 62,
        "fecha": "2026-12-19",
        "plano": "instruccion para agentes en el repositorio (AGENTS.md)",
        "censo_ficheros": CENSO_FICHEROS,
        "censo_path": CENSO_PATH,
        "filtrado_obligacion_66": {("%s|%s" % k): v for k, v in FILTRADO.items()},
        "rfc2119_en_readme_canonico": RFC2119,
        "licencias_crudas": {k: list(v) for k, v in LICENCIAS_CRUDAS.items()},
        "censo_licencia_por_clon": CENSO_LICENCIA_POR_CLON,
        "nombres_probados": NOMBRES_PROBADOS,
        "mercado_2026": MERCADO_2026_USD_MMM,
        "mercado_2032": MERCADO_2032_USD_MMM,
        "factor_filename_sobre_path": round(factor, 1),
        "dispersion_2026": round(d26, 3),
        "dispersion_2032": round(d32, 2),
        "asertos_verde": len(ok),
        "asertos_total": len(ok) + len(fallos),
    }
    with open(SNAPSHOT, "w") as fh:
        json.dump(snap, fh, indent=1, ensure_ascii=False, sort_keys=True)
        fh.write("\n")

    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
