#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta del pase 45 (`technology`) — plano OCSF (Open Cybersecurity Schema Framework).

HEREDA la puerta del pase 44 POR IMPORTACIÓN, no por copia: `familia_licencia`,
`vitalidad`, `raices`, `comparten_historia`, `ausencia`, `ratio` y
`comprueba_kb` se usan tal cual. La obligación 5 («la puerta es CÓDIGO, se
hereda y no se reescribe») se cumple aquí literalmente: si el pase 44 arregla
un control, este pase lo recibe sin tocar nada.

Añade LAS CINCO OBLIGACIONES NUEVAS de este pase, todas nacidas de un fallo
real medido aquí:

  (31) `ls-tree` se lee ENTERO, nunca `head -1`. Un primer fichero `LICENSE`
       puede ser un PUNTERO y no una concesión: `elastic/elasticsearch` trae
       669 B de prosa («covered by (i) a triple licence…») y los textos reales
       en otros cuatro ficheros, uno de ellos de 66.836 B. Clasificar por el
       primero habría devuelto «desconocida» sobre un repositorio que sí tiene
       rama Apache-2.0.
  (32) Toda señal leída del committer declara su FRACCIÓN CIEGA. Medido en este
       plano: entre 14,3 % y 100,0 % de los commits usan `@users.noreply.
       github.com`. Un dominio modal sin su denominador de legibilidad es una
       anécdota: `prowler-cloud/py-ocsf-models` acierta su dueño con 2 commits
       de 228.
  (33) Ninguna RAZÓN se calcula sobre un clon superficial. Medido: con
       `--depth 200`, `ocsf/ocsf-schema` daba nacimiento 2025-07-08 (real:
       2021-04-01, error 1.559 días) y ceguera 100,0 % (real: 39,1 %, error
       60,9 puntos). `--depth N` no devuelve los N PRIMEROS commits sino los N
       ÚLTIMOS, y el extremo reciente está sistemáticamente más ciego, así que
       el sesgo tiene SIEMPRE el mismo signo.
  (34) «Existe» y «es de quien parece» son dos preguntas distintas, y la
       segunda no la contesta el nombre. `google-labs` es `type = User`, tiene
       1 repositorio vacío y NO es Google. Tres de catorce espacios sufijados
       son cáscaras vacías.
  (35) Un censo de ruido separa SIGNIFICADOS de ARTEFACTOS DE CONSULTA.
       `panathea/schedule-generator` es homografía real (OCSF = Object
       Client-Server Framework); `JoeDralliam/Ocsfml` es un port OCaml de SFML
       que sólo aparece porque el buscador casa SUBCADENAS. Sumarlos infla el
       ruido y lo atribuye al mundo en vez de al instrumento.

NO ejecuta código de terceros. NO descarga nada. Sólo lee ficheros de esta KB.
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)

from pase44_fraccion_emisora_gate import (  # noqa: E402
    ausencia, comparten_historia, comprueba_kb, familia_licencia, raices,
    ratio, vitalidad,
)
from pase44_fraccion_emisora_gate import controles as controles_heredados  # noqa: E402

SUFIJOS = ("-samples", "-labs", "-archive")


# ------------------------------------------------------------------ (31)
def clasifica_licencias(ficheros):
    """(31) `ficheros` es la lista COMPLETA de `ls-tree`, como dict
    {ruta: texto}. Devuelve (familia, es_libre, ruta_decisoria).

    Un dict vacío NO es «desconocida»: es AUSENCIA DE FICHERO, que es una
    realidad jurídica distinta y se nombra aparte. `ocsf/examples` y
    `okta/okta-ocsf-syslog` caen aquí.
    """
    if isinstance(ficheros, str):
        raise TypeError(
            "obligación 31: se pasa la lista COMPLETA de ls-tree, no un solo "
            "fichero. Un `head -1` sobre elastic/elasticsearch devuelve un PUNTERO."
        )
    if not ficheros:
        return ("sin-fichero-de-licencia", False, None)

    puntero = re.compile(
        r"covered by|see the licen[cs]es? (file|directory)|licen[cs]es?/",
        re.I)
    candidatas, apuntadores = [], []
    for ruta, texto in ficheros.items():
        fam, libre = familia_licencia(texto)
        if fam == "desconocida" and puntero.search(texto or ""):
            apuntadores.append(ruta)
            continue
        candidatas.append((ruta, fam, libre))

    if not candidatas:
        # Sólo punteros y nada a lo que apunten: no se publica una familia.
        return ("puntero-sin-destino", False, apuntadores[0] if apuntadores else None)

    # Precedencia: si alguna rama NO es libre, la entrega se decide por ella.
    no_libres = [c for c in candidatas if not c[2]]
    ruta, fam, libre = (no_libres or candidatas)[0]
    return (fam, libre, ruta)


def es_propietaria_de_plataforma(texto):
    """Generación-agnóstica. 🔴 `D45-3`: conté esto con UNA frase («may not be
    used except in connection») y salió 1 de 5; al abrir los ficheros eran 5 de
    5. La frase cambió entre generaciones de la plantilla, así que se
    comprueban las DOS y el encabezado propio.
    """
    t = " ".join((texto or "").split()).lower()
    return any(s in t for s in (
        "may not be used except in connection",
        "# db license",
        "master cloud services agreement",
        "constitutes databricks confidential information",
    ))


# ------------------------------------------------------------------ (32)
def senal_committer(dominio_modal, commits_legibles, commits_totales):
    """(32) Un dominio modal sin su fracción ciega no se publica."""
    if commits_totales in (None, 0):
        raise ValueError("obligación 32: una señal de committer exige denominador")
    if commits_legibles is None:
        raise ValueError("obligación 32: hay que declarar cuántos commits son LEGIBLES")
    ciega = round(100.0 * (commits_totales - commits_legibles) / commits_totales, 1)
    return {
        "dominio_modal": dominio_modal if commits_legibles else None,
        "legibles": commits_legibles,
        "totales": commits_totales,
        "fraccion_ciega_pct": ciega,
        "publicable": commits_legibles > 0 and ciega < 95.0,
    }


# ------------------------------------------------------------------ (33)
def razon(numerador, denominador, unidad, profundidad_clon):
    """(33) Una razón sobre clon superficial no se publica."""
    if profundidad_clon != "completa":
        raise ValueError(
            "obligación 33: razón sobre clon de profundidad %r. Medido: "
            "--depth 200 movió la ceguera de ocsf/ocsf-schema 60,9 puntos y la "
            "fecha de nacimiento 1.559 días, SIEMPRE en el mismo sentido."
            % (profundidad_clon,)
        )
    if not unidad:
        raise ValueError("obligación (f): toda razón declara su unidad")
    if denominador in (None, 0):
        raise ValueError("obligación (i): toda razón declara su denominador")
    return round(100.0 * numerador / denominador, 1)


# ------------------------------------------------------------------ (34)
def espacio_institucional(login, tipo, repos_publicos, marca):
    """(34) Dos preguntas, no una. Devuelve (es_institucional, motivo)."""
    if tipo not in ("Organization", "User"):
        raise ValueError("obligación 34: `type` se lee de search/users, no se supone")
    if repos_publicos in (None, 0):
        return (False, "cáscara vacía: la cuenta existe y no sirve ningún repositorio")
    if tipo == "User":
        return (False, "cuenta personal con nombre de marca %r: el sufijo no está "
                       "bajo control del dueño de la marca" % (marca,))
    return (True, "organización con contenido")


# ------------------------------------------------------------------ (35)
def censo_ruido(entradas):
    """(35) Separa SIGNIFICADO de ARTEFACTO DE CONSULTA. `entradas` es una
    lista de dicts {repo, clase} con clase en {plano, significado, artefacto}.
    Devuelve el desglose; NO devuelve un único «% de ruido».
    """
    validas = {"plano", "significado", "artefacto"}
    for e in entradas:
        if e.get("clase") not in validas:
            raise ValueError(
                "obligación 35: clase %r inválida; un ruido es o un SIGNIFICADO "
                "del token o un ARTEFACTO de mi consulta" % (e.get("clase"),))
    n = len(entradas)
    if not n:
        raise ValueError("obligación (i): un censo vacío no se publica")
    sig = sum(1 for e in entradas if e["clase"] == "significado")
    art = sum(1 for e in entradas if e["clase"] == "artefacto")
    return {
        "denominador": n,
        "unidad": "repositorios",
        "significados_pct": round(100.0 * sig / n, 1),
        "artefactos_pct": round(100.0 * art / n, 1),
        "fuera_de_plano_pct": round(100.0 * (sig + art) / n, 1),
    }


# ------------------------------------------------------- nominación §305
def dialecto_separable(medianas_por_espacio, sufijo_de):
    """La pregunta de §305. Devuelve (veredicto, evidencia).

    H1 = pocos y separables; H2 = pocos y NO separables; H3 = muchos y abiertos.
    El veredicto se decide por INVERSIÓN: si existe un par (a, b) con sufijos
    distintos cuyo orden contradice el orden de sus sufijos, no hay separación
    en el nivel del caso.
    """
    if len(set(sufijo_de.values())) < 3:
        return ("no-respondible",
                "rama (a): hacen falta >=3 sufijos con >=2 dueños cada uno; "
                "no se cae a H3 por defecto")
    orden = {"-samples": 0, "-labs": 1, "-archive": 2}
    inversiones = []
    for a, ma in medianas_por_espacio.items():
        for b, mb in medianas_por_espacio.items():
            sa, sb = sufijo_de[a], sufijo_de[b]
            if orden.get(sa, 9) < orden.get(sb, 9) and ma > mb:
                inversiones.append((a, ma, b, mb))
    intra = {}
    for s in SUFIJOS:
        v = [m for e, m in medianas_por_espacio.items() if sufijo_de[e] == s]
        if len(v) >= 2 and min(v) > 0:
            intra[s] = round(max(v) / min(v), 1)
    if inversiones:
        return ("H2", {"inversiones": inversiones, "dispersion_intra_sufijo": intra})
    return ("H1", {"inversiones": [], "dispersion_intra_sufijo": intra})


# ---------------------------------------------------------------- controles
def controles():
    """Se afirman ANTES de tocar el corpus. Si uno falla, no se publica nada.
    Los heredados del pase 44 se ejecutan primero y su cuenta se suma."""
    previos = controles_heredados()

    # (31) Un puntero no es una licencia; y la lista vacía es AUSENCIA.
    assert clasifica_licencias({}) == ("sin-fichero-de-licencia", False, None)
    ptr = {"LICENSE.txt": "Source code in this repository is covered by (i) a triple licence"}
    assert clasifica_licencias(ptr)[0] == "puntero-sin-destino", clasifica_licencias(ptr)
    completo = dict(ptr)
    completo["licenses/APACHE-LICENSE-2.0.txt"] = "Apache License Version 2.0, January 2004"
    assert clasifica_licencias(completo)[0] == "Apache-2.0", clasifica_licencias(completo)
    try:
        clasifica_licencias("LICENSE")
    except TypeError:
        pass
    else:  # pragma: no cover
        raise AssertionError("obligación 31: un str debe fallar")

    # (31+D45-3) Las dos generaciones de la plantilla propietaria.
    assert es_propietaria_de_plataforma(
        'This library (the "Software") may not be used except in connection with')
    assert es_propietaria_de_plataforma("[Pixels] # DB license ## Definitions.")
    assert not es_propietaria_de_plataforma("Permission is hereby granted, free of charge")

    # (32) Señal de committer sin denominador: no se publica.
    s = senal_committer("splunk.com", 2158, 3546)
    assert s["fraccion_ciega_pct"] == 39.1, s
    assert s["publicable"] is True
    ciego = senal_committer(None, 0, 7)
    assert ciego["fraccion_ciega_pct"] == 100.0 and ciego["publicable"] is False
    casi = senal_committer("prowler.com", 2, 228)
    assert casi["publicable"] is False, "99,1 % ciego no es una señal, es suerte"

    # (33) Razón sobre clon superficial: prohibida.
    assert razon(1386, 3546, "commits", "completa") == 39.1
    try:
        razon(7, 7, "commits", 200)
    except ValueError:
        pass
    else:  # pragma: no cover
        raise AssertionError("obligación 33: --depth debe fallar")

    # (34) Existe != es de quien parece.
    assert espacio_institucional("google-labs", "User", 1, "Google")[0] is False
    assert espacio_institucional("elastic-archive", "User", 0, "Elastic")[0] is False
    assert espacio_institucional("oracle-labs", "Organization", 0, "Oracle")[0] is False
    assert espacio_institucional("awslabs", "Organization", 1060, "AWS")[0] is True

    # (35) Significado y artefacto no se suman a ciegas.
    c = censo_ruido(
        [{"repo": "panathea/schedule-generator", "clase": "significado"},
         {"repo": "JoeDralliam/Ocsfml", "clase": "artefacto"}]
        + [{"repo": "r%d" % i, "clase": "plano"} for i in range(28)])
    assert c["denominador"] == 30 and c["fuera_de_plano_pct"] == 6.7, c
    assert c["significados_pct"] == 3.3 and c["artefactos_pct"] == 3.3, c

    # §305: el veredicto se decide por INVERSIÓN, con los números de este pase.
    medianas = {"aws-samples": 965, "SAP-samples": 189, "Azure-Samples": 28,
                "oracle-samples": 69, "awslabs": 3, "mongodb-labs": 2790,
                "google-labs": 1557, "SAP-archive": 498, "docker-archive": 2378,
                "googlearchive": 2583, "microsoftarchive": 2398}
    suf = {e: ("-samples" if e.lower().endswith("-samples")
               else "-labs" if e.lower().endswith("labs") else "-archive")
           for e in medianas}
    veredicto, ev = dialecto_separable(medianas, suf)
    assert veredicto == "H2", (veredicto, ev)
    assert ("aws-samples", 965, "SAP-archive", 498) in ev["inversiones"]
    assert ev["dispersion_intra_sufijo"]["-labs"] == 930.0, ev
    # Y la rama (a): con menos de 3 sufijos no se responde.
    assert dialecto_separable({"a": 1, "b": 2}, {"a": "-labs", "b": "-labs"})[0] == "no-respondible"

    return previos + 9


# ---------------------------------------------------------------------- main
def main():
    n = controles()
    print("controles afirmados antes de tocar el corpus: %d" % n)
    fallos, avisos = comprueba_kb()
    for a in avisos:
        print("AVISO  %s" % a)
    for f in fallos:
        print("FALLO  %s" % f)
    snap = os.path.join(AQUI, "pase45_snapshot_dialecto.json")
    if os.path.exists(snap):
        d = json.load(open(snap, encoding="utf-8"))
        print("instantánea: %d espacios, %d repos medidos, veredicto %s"
              % (len(d["espacios"]), d["repos_medidos"], d["veredicto"]))
    print("OK" if not fallos else "NO PUBLICAR: %d fallo(s)" % len(fallos))
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
