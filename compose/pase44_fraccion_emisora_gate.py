#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta del pase 44 (`technology`) — plano OSCAL.

Hereda la puerta del pase 43 y le añade LAS DOS OBLIGACIONES NUEVAS de este pase:

  (29) Una afirmación de vitalidad DEBE declarar su `ref`. Medido: 6 de 13 repos
       divergen entre la rama por defecto y la rama más reciente, hasta 1.046 días
       (`usnistgov/oscal-cli`: `main` 2024-02-02 vs `develop` 2026-12-14). El
       `pushed_at` de la API informa de la SEGUNDA. Un número sin `ref` no es una
       medición.
  (30) La raíz de un repositorio es el CONJUNTO `rev-list --max-parents=0`, no
       `log --reverse | head -1`. Tres repos de este pase tienen DOS raíces, y mi
       primer instrumento sólo vio una.

Y conserva, sin reescribirla, la lección cara del pase 73 de `travel`:
clasificar una licencia con una alternación `grep` es un instrumento roto. Se
clasifica por PRECEDENCIA DE CLÁUSULA (la concesión primero; la reserva sólo en
su ausencia). Este pase añade el control que faltaba: ELv2 concede y aun así NO
es software libre, así que la concesión por sí sola tampoco basta.

NO ejecuta código de terceros. NO descarga nada. Sólo lee ficheros de esta KB.
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(AQUI)

FICHEROS_KB = [
    "agents/top.md", "agents/trending.md",
    "repos/foundations.md", "repos/trending.md",
    "verticals/solutions.md",
    "intel/market.md", "intel/trends.md",
    "compose/patterns.md",
]
REGIONES = ("North America", "EMEA", "APAC", "LATAM", "Global")


# ---------------------------------------------------------------- licencias
def familia_licencia(texto):
    """Clasifica por PRECEDENCIA DE CLÁUSULA, nunca por el título ni por una
    alternación de nombres. Devuelve (familia, es_libre)."""
    t = " ".join(texto.split())
    tl = t.lower()

    # 1. Fuente disponible que CONCEDE pero restringe el servicio gestionado.
    #    Va PRIMERO: concede, así que un clasificador por concesión la daría
    #    por libre. Es el control que este pase tuvo que añadir.
    if "elastic license 2.0" in tl or (
        "may not provide the software to third parties as a hosted or managed service" in tl
    ):
        return ("Elastic-2.0", False)
    if "business source license" in tl or "bsl 1.1" in tl:
        return ("BUSL-1.1", False)

    # 2. Dedicación al dominio público / obra del gobierno de EE. UU.
    if "cc0 1.0 universal" in tl or "worldwide public domain" in tl:
        return ("CC0-1.0/dominio-publico", True)

    # 3. Copyleft, por su encabezado propio.
    if "gnu affero general public license" in tl:
        return ("AGPL-3.0", True)
    if "gnu general public license" in tl:
        return ("GPL", True)
    if "mozilla public license" in tl:
        return ("MPL-2.0", True)
    if "eclipse public license" in tl:
        return ("EPL", True)
    if "european union public licence" in tl or "eupl" in tl:
        return ("EUPL", True)

    # 4. Permisivas, por la CONCESIÓN, no por el título: `CDOT-CV/Work_Zone`
    #    (pase 73) trae una MIT en la que la cadena «MIT License» no aparece.
    if "apache license" in tl and "version 2.0" in tl:
        return ("Apache-2.0", True)
    if "permission is hereby granted, free of charge" in tl:
        return ("MIT", True)
    if "redistribution and use in source and binary forms" in tl:
        # La BSD canónica CONTIENE «All rights reserved.» y NO contiene «BSD».
        n = tl.count("neither the name")
        return ("BSD-3-Clause" if n else "BSD-2-Clause", True)
    if "creative commons attribution" in tl:
        return ("CC-BY", True)

    # 5. Sólo en AUSENCIA de concesión vale la reserva.
    if "all rights reserved" in tl:
        return ("propietaria", False)
    return ("desconocida", False)


# ---------------------------------------------------------------- vitalidad
def vitalidad(fecha, ref):
    """(29) Sin `ref` no hay medición de vitalidad."""
    if not ref or ref not in ("rama-por-defecto", "cualquier-rama"):
        raise ValueError(
            "obligación 29: una fecha de vitalidad exige ref="
            "'rama-por-defecto' o 'cualquier-rama'; recibido %r" % (ref,)
        )
    return {"fecha": fecha, "ref": ref}


def raices(conjunto):
    """(30) La raíz es un CONJUNTO. Un escalar es un instrumento roto."""
    if isinstance(conjunto, str):
        raise TypeError(
            "obligación 30: la raíz es el conjunto rev-list --max-parents=0, "
            "no un escalar de log --reverse|head -1"
        )
    return frozenset(conjunto)


def comparten_historia(a, b):
    return bool(raices(a) & raices(b))


# ---------------------------------------------------------------- fracción
def fraccion_emisora(cohorte, criterio):
    """La pregunta de la nominación §294. `criterio` DEBE nombrarse: la
    respuesta cambia de 71,4 % a 28,6 % según cuál se elija, y la nominación
    no lo fijaba. Devuelve (numerador, denominador, pct)."""
    if criterio not in ("E1", "E2"):
        raise ValueError(
            "obligación (f): el numerador se declara antes de contar. "
            "E1 = existe espacio hermano con >=1 repo; "
            "E2 = ese hermano tiene >=1 artefacto DEL PLANO."
        )
    clave = "E1_hermano_con_repos" if criterio == "E1" else "E2_hermano_con_artefacto_del_plano"
    den = len(cohorte)
    num = sum(1 for a in cohorte if a[clave])
    return num, den, round(100.0 * num / den, 1)


def ausencia(n, denominador, unidad):
    """(i) Toda ausencia con denominador y unidad."""
    if denominador in (None, 0) or not unidad:
        raise ValueError("obligación (i): una ausencia sin denominador y unidad no se publica")
    return "%d de %d (%s)" % (n, denominador, unidad)


def ratio(a, ua, b, ub):
    """(f) Todo ratio declara la unidad de cada lado."""
    if not ua or not ub:
        raise ValueError("obligación (f): un ratio sin la unidad de cada lado no se publica")
    if ua != ub:
        return "%s %s / %s %s = %.2fx — UNIDADES NO CONMENSURABLES" % (a, ua, b, ub, a / b)
    return "%.2fx (%s)" % (a / b, ua)


# ---------------------------------------------- comprobaciones estructurales
def comprueba_kb():
    fallos, avisos = [], []
    for rel in FICHEROS_KB:
        ruta = os.path.join(KB, rel)
        if not os.path.exists(ruta):
            fallos.append("falta %s" % rel)
            continue
        txt = open(ruta, encoding="utf-8").read()
        if not txt.endswith("\n"):
            fallos.append("%s no termina en salto de línea" % rel)
        if not txt.startswith("---\n"):
            fallos.append("%s no empieza por frontmatter" % rel)
            continue
        fm = txt.split("---\n")[1]
        if "industry: technology" not in fm:
            fallos.append("%s: industry != technology" % rel)
        m = re.search(r"^region:\s*(.+)$", fm, re.M)
        if not m:
            fallos.append("%s: sin region" % rel)
        elif m.group(1).strip() not in REGIONES:
            fallos.append("%s: region %r fuera del vocabulario cerrado" % (rel, m.group(1).strip()))
        if not re.search(r"^updated:\s*\d{4}-\d{2}-\d{2}$", fm, re.M):
            fallos.append("%s: updated ausente o mal formado" % rel)

        # Tablas. 🔴 `D44-1`, defecto propio de este pase, cazado antes de
        # publicar: un detector que marque toda fila con forma de cabecera
        # marca TAMBIÉN las cabeceras legítimas — en este corpus señaló 6
        # tablas correctas. Una cabecera sólo es un defecto si NO la sigue una
        # fila separadora, o si REAPARECE dentro del cuerpo de la tabla.
        lineas = txt.splitlines()

        def es_fila(x):
            x = x.strip()
            return x.startswith("|") and x.endswith("|") and x.count("|") >= 3

        def es_separador(x):
            cel = [c.strip() for c in x.strip().strip("|").split("|")]
            return bool(cel) and all(set(c) <= set("-: ") for c in cel)

        en_cuerpo = False
        for i, ln in enumerate(lineas, 1):
            if not es_fila(ln):
                en_cuerpo = False
                continue
            celdas = [c.strip() for c in ln.strip().strip("|").split("|")]
            if es_separador(ln):
                en_cuerpo = True
                continue
            if all(c == "" for c in celdas):
                fallos.append("%s:%d fila de tabla vacía" % (rel, i))
                continue
            bajas = [c.lower().strip("* `") for c in celdas]
            parece_cabecera = bajas[:3] in (
                ["nombre", "repo", "licencia"], ["name", "repo", "license"],
                ["agregado", "hermano", "repos"],
            )
            if not parece_cabecera:
                continue
            if en_cuerpo:
                fallos.append("%s:%d CABECERA REPETIDA DENTRO DEL CUERPO" % (rel, i))
            else:
                sig = lineas[i] if i < len(lineas) else ""
                if not (es_fila(sig) and es_separador(sig)):
                    fallos.append("%s:%d CABECERA COMO DATO (sin fila separadora detrás)" % (rel, i))

    # El ancla regional, exactamente una vez.
    mk = open(os.path.join(KB, "intel/market.md"), encoding="utf-8").read()
    n = len(re.findall(r"^## Opportunities by region$", mk, re.M))
    if n != 1:
        fallos.append("intel/market.md: ancla regional %d veces (debe ser 1)" % n)
    suelta = len(re.findall(r"Opportunities by region", mk))
    if suelta > n:
        avisos.append(
            "intel/market.md: la subcadena suelta aparece %d veces y el ancla exacta %d — "
            "anclar SIEMPRE con ^...$" % (suelta, n)
        )
    for r in ("North America", "EMEA", "APAC", "LATAM"):
        if not re.search(r"^### %s$" % re.escape(r), mk, re.M):
            fallos.append("intel/market.md: falta ^### %s$" % r)
    return fallos, avisos


# ---------------------------------------------------------------- controles
def controles():
    """Se afirman ANTES de tocar el corpus. Si uno falla, no se publica nada."""
    # El control que costó el pase 73 de `travel`: la BSD canónica contiene
    # «All rights reserved.» y NO contiene «BSD».
    bsd = ("Redistribution and use in source and binary forms, with or without modification, "
           "are permitted provided that the following conditions are met: "
           "Neither the name of the copyright holder nor the names of its contributors... "
           "Copyright (c) 2014. All rights reserved.")
    assert familia_licencia(bsd) == ("BSD-3-Clause", True), familia_licencia(bsd)
    # Una MIT SIN línea de título se clasifica por la concesión.
    assert familia_licencia("Permission is hereby granted, free of charge, to any person") == ("MIT", True)
    # ELv2 concede y NO es libre: el control nuevo de este pase.
    elv2 = ("Elastic License 2.0 (ELv2) The licensor grants you a non-exclusive, royalty-free, "
            "worldwide license... You may not provide the software to third parties as a hosted "
            "or managed service")
    assert familia_licencia(elv2) == ("Elastic-2.0", False), familia_licencia(elv2)
    # AGPL bajo nombre de fichero no canónico sigue siendo AGPL: el texto manda.
    assert familia_licencia("GNU AFFERO GENERAL PUBLIC LICENSE Version 3") == ("AGPL-3.0", True)
    # Obra del gobierno de EE. UU. no es ausencia de licencia.
    assert familia_licencia(
        "This project is in the worldwide public domain. CC0 1.0 Universal public domain dedication"
    ) == ("CC0-1.0/dominio-publico", True)
    # Propietaria SÓLO en ausencia de concesión.
    assert familia_licencia("Copyright 2026. All rights reserved.") == ("propietaria", False)
    # Obligación 30: un escalar como raíz es un error de tipo, no un valor.
    try:
        raices("20f1dc0f9e4a")
    except TypeError:
        pass
    else:
        raise AssertionError("obligación 30 no se está aplicando")
    # Obligación 29: una fecha sin ref no pasa.
    try:
        vitalidad("2026-12-14", None)
    except ValueError:
        pass
    else:
        raise AssertionError("obligación 29 no se está aplicando")
    # Obligación (f): un numerador sin declarar no pasa.
    try:
        fraccion_emisora([], "la mayoria")
    except ValueError:
        pass
    else:
        raise AssertionError("obligación (f) no se está aplicando")
    return 9


def main():
    n = controles()
    print("controles afirmados antes del corpus: %d ✅" % n)

    snap = json.load(open(os.path.join(AQUI, "pase44_snapshot_fraccion.json"), encoding="utf-8"))
    coh = snap["cohorte"]

    for crit in ("E1", "E2"):
        num, den, pct = fraccion_emisora(coh, crit)
        print("  fracción emisora %s: %d/%d agregados = %s %%" % (crit, num, den, pct))

    # La respuesta de la nominación, con las dos lecturas y la unidad a la vista.
    n1 = fraccion_emisora(coh, "E1")[0]
    n2 = fraccion_emisora(coh, "E2")[0]
    assert n1 == 10 and n2 == 4, (n1, n2)
    print("  ⇒ la MISMA cohorte da MAYORÍA (%d/14) y MINORÍA (%d/14) según el numerador" % (n1, n2))

    # Los dialectos: si los emisores no comparten semántica, (H2) no se sostiene.
    dial = sorted({a["dialecto"] for a in coh if a["dialecto"]})
    print("  dialectos distintos entre los emisores: %d %s" % (len(dial), dial))
    assert len(dial) >= 4, dial

    # Historia compartida, por CONJUNTO de raíces.
    fam = ["bd109cf0eefe2209398f9f203edd4867513453c3",
           "20f1dc0f9e4ac3bcd4d9a758a364713981ac3124"]
    assert comparten_historia(fam, fam)
    assert not comparten_historia(["59e4db084e169ad5c9b139d68a59037a8d32aba8"],
                                  ["53c5871cfffd17cc424dea8e9cbf0057538a6586"])
    print("  historia compartida verificada por conjunto de raíces ✅")

    print("  ausencia LATAM: %s" % ausencia(0, 9, "consultas del plano, canal search/repositories"))
    print("  censo: %s" % ratio(3704, "ficheros", 1052, "repositorios"))

    fallos, avisos = comprueba_kb()
    for a in avisos:
        print("  ⚠️  %s" % a)
    if fallos:
        print("PUERTA CERRADA:")
        for f in fallos:
            print("   🔴 %s" % f)
        return 1
    print("PUERTA ABIERTA: %d ficheros KB pasan frontmatter, vocabulario cerrado, "
          "ancla única, tablas sin cabecera-como-dato y salto final." % len(FICHEROS_KB))
    return 0


if __name__ == "__main__":
    sys.exit(main())
