#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta ejecutable del pase 40 — `technology`
Plano: seguridad del origen de ruta (RPKI / ROV / ASPA / BGP).

Responde la nominacion de `travel` (pasada 73): ¿existe una senal EX ANTE, legible
el dia en que un repositorio se publica, que distinga un repositorio que su dueno
OPERA de uno que meramente PUBLICO?

Hereda de `pase39_censo_instrument_gate.py`:
  - clasificacion de licencia por PRECEDENCIA DE CLAUSULA (nunca por titulo)
  - umbral de precision declarado antes del corpus
  - controles asertados ANTES de tocar el corpus

Anade cuatro instrumentos nuevos, cada uno nacido de un defecto medido en este pase:
  1. aparato_propio()    - excluye rutas VENDORIZADAS (defecto D40-1)
  2. es_demostrador()    - la senal ex ante que SI funciona (autodeclaracion)
  3. rango_copyright()   - la senal de destino mas barata que existe (post hoc)
  4. ruido_esperado()    - la regla de la VOCAL (defecto D40-4: `BGP` no es basura)

NO ejecuta codigo de terceros. NO hace red. Solo aserciones sobre datos medidos.
"""
import json
import re
import sys

UMBRAL_PRECISION = 0.50          # heredado del pase 39, sin tocar
VENDOR_RE = re.compile(r'(^|/)(vendor|node_modules|third_party|thirdparty|external|deps)/')


# ---------------------------------------------------------------- licencias
def familia_licencia(texto: str) -> str:
    """Clasifica por la CLAUSULA DE CONCESION, nunca por el titulo.

    Heredado del pase 73 de `travel`: el texto canonico de BSD-3 contiene
    "All rights reserved." y NO contiene la cadena "BSD", asi que una
    alternancia de grep publica PROPIETARIO sobre una licencia libre.
    Ampliado en el pase 40 con ISC, que ninguna de las dos ramas anteriores
    reconoce porque su concesion dice "Permission to use" y no
    "Permission is hereby granted".
    """
    t = ' '.join(texto.lower().split())
    # 1. concesiones, en orden de especificidad
    if 'permission to use, copy, modify, and distribute this software' in t \
            and 'with or without fee' in t:
        return 'ISC'
    if 'permission is hereby granted, free of charge' in t:
        return 'MIT'
    if 'redistribution and use in source and binary forms' in t:
        return 'BSD'
    if 'mozilla public license' in t:
        return 'MPL'
    if 'apache license' in t and 'version 2.0' in t:
        return 'Apache-2.0'
    if 'gnu general public license' in t:
        return 'GPL'
    # 2. reserva de derechos SOLO en ausencia de concesion
    if 'all rights reserved' in t:
        return 'RESERVADO'
    return 'DESCONOCIDO'


def rango_copyright(texto: str):
    """Devuelve (primer_ano, ultimo_ano) del aviso de copyright, o None.

    Hallazgo R40-5: los tres LICENSE.txt de RIPE NCC miden 1.512 B EXACTOS y
    difieren SOLO en este rango. El del repositorio muerto termina en 2012,
    nueve anos antes de que lo archivaran. Es la senal de destino mas barata
    que existe: un solo `git cat-file`, sin API y sin clonar la historia.
    ADVERTENCIA: la normalizacion que la flota usa para obtener la "constante"
    de una licencia BORRA justo esta linea.
    """
    m = re.search(r'copyright\s*\(c\)\s*(\d{4})\s*[-–]\s*(\d{4})', texto, re.I)
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.search(r'copyright\s*\(c\)\s*(\d{4})', texto, re.I)
    if m:
        return int(m.group(1)), int(m.group(1))
    return None


# ---------------------------------------------------------------- aparato
def aparato_propio(rutas):
    """Cuenta aparato operativo PROPIO en un arbol, excluyendo lo vendorizado.

    DEFECTO D40-1, medido y caro: un grep recursivo sobre el arbol de
    `cloudflare/gortr` devolvio CI=2 ... y los dos ficheros eran
    `vendor/github.com/sirupsen/logrus/.travis.yml`, la CI DE OTRA GENTE.
    Estuve a un paso de publicar "gortr trajo CI al nacer" cuando gortr no
    trajo CI ninguna. Un escaner de aparato que no excluye `vendor/` atribuye
    el aparato ajeno al repositorio bajo prueba.
    """
    propias = [r for r in rutas if not VENDOR_RE.search(r)]
    ci = sum(bool(re.search(
        r'(^|/)(\.travis\.yml|\.github/workflows/|Jenkinsfile|\.gitlab-ci\.yml'
        r'|azure-pipelines|appveyor|\.circleci/|\.drone)', r)) for r in propias)
    desp = sum(bool(re.search(
        r'(^|/)(Dockerfile|docker-compose|docker/|debian/|rpm/|packaging/'
        r'|helm/|k8s/|deploy)', r, re.I)) for r in propias)
    mon = sum(bool(re.search(r'(prometheus|grafana|metrics?|monitoring)', r, re.I))
              for r in propias)
    return {'ci': ci, 'despliegue': desp, 'monitorizacion': mon,
            'vendorizadas_excluidas': len(rutas) - len(propias)}


def destinatario_aparato(ap):
    """A QUIEN va dirigido el aparato. La distincion que decide el pase.

    No separa el pase la PRESENCIA de aparato sino su DESTINATARIO:
      - PROPIO    : CI privada + compose con servicios reales + monitorizacion
                    (es el runbook del dueno; `rpki-core` trae 12 ficheros de
                    metricas, uno de ellos del HSM)
      - EXTRANOS  : Dockerfile(.prod) y poco mas, SIN monitorizacion
                    (es un paquete para que lo despliegue un tercero)
    Ambos son legibles el dia 1 y se parecen si solo cuentas ficheros.
    """
    if ap['monitorizacion'] >= 3 and (ap['ci'] or ap['despliegue']):
        return 'PROPIO'
    if ap['despliegue'] or ap['ci']:
        return 'EXTRANOS'
    return 'NINGUNO'


# ---------------------------------------------------------------- ex ante
def es_demostrador(nombre: str) -> bool:
    """La UNICA senal ex ante que funciono, y funciona porque es una
    AUTODECLARACION del dueno, no una inferencia nuestra.

    APNIC escribe `-demo` en el NOMBRE del repositorio: 12 de 12 de sus repos
    de RPKI lo llevan. Cero de los de produccion de RIPE NCC, NLnet Labs o
    NIC Mexico lo llevan. Es legible el instante en que se publica, antes del
    primer commit de nadie.
    """
    n = nombre.lower()
    return bool(re.search(r'(^|[-_/])(demo|demos|example|examples|sample'
                          r'|samples|poc|playground|sandbox|toy)([-_]|$)', n))


def heuristica_vocal_REFUTADA(token: str) -> str:
    """HIPOTESIS REFUTADA, conservada porque su refutacion es el hallazgo.

    Conjeture: un acronimo es basura lexica si puede INCRUSTARSE dentro de una
    palabra comun, y para eso necesita vocal.
        BGP (sin vocal) =   8.943   -> prediccion BAJO, medido BAJO   OK
        ROA (vocal)     = 194.341   -> prediccion ALTO, medido ALTO   OK
        ROV (vocal)     =  45.445   -> prediccion ALTO, medido ALTO   OK
        RPKI (vocal)    =     642   -> prediccion ALTO, medido BAJO   FALLA
    El control 21 la mato ANTES de tocar el corpus: `RPKI` tiene vocal y es el
    token mas limpio del plano, porque la vocal esta al FINAL y el grupo `rpk`
    no puede puentear hacia ninguna palabra. La vocal es NECESARIA, no suficiente.
    Se conserva ejecutable para que el fallo no se pueda volver a olvidar.
    """
    return 'ALTO' if re.search(r'[aeiou]', token.lower()) else 'BAJO'


def clasifica_ruido(token: str, total=None, precision=None) -> str:
    """Sustituye a la heuristica: NO predice, OBLIGA A MEDIR.

    El ruido de un token tiene al menos TRES fuentes independientes y ninguna
    heuristica de forma las cubre:
      1. subcadena de palabra comun   -> `ROA` (broad, road), `ROV` (provider)
      2. nombre propio o marca        -> `ASPA`: un jugador de Valorant (Aspas),
         un tema de Typora (Aspartate), un modelo de Apple (ASPAnformer),
         ArchivesSpace (aspace). 1 de 8 reales en la cabeza.
      3. termino tecnico homonimo     -> el `datex` del pase 39 (cuatro sentidos)
    Por eso la puerta RECHAZA un token sin total medido y sin precision contada
    a mano. Un total sin precision no publica ni un cero ni una cifra.
    """
    if total is None or precision is None:
        raise ValueError(f'{token}: sin total medido o sin precision contada a mano; '
                         'la puerta no permite predecir el ruido de un token')
    if precision < UMBRAL_PRECISION:
        return 'INCONSULTABLE'
    return 'ALTO' if total >= 40000 else 'BAJO'


# ---------------------------------------------------------------- controles
def _controles():
    """Se asertan ANTES de mirar el corpus. Si uno falla, el pase aborta."""
    # --- licencia: los tres textos que rompieron instrumentos anteriores
    assert familia_licencia('The BSD License\nCopyright (c) 2010-2012 RIPE NCC\n'
                            'All rights reserved.\nRedistribution and use in '
                            'source and binary forms, with or without') == 'BSD', \
        'control 1: BSD con "All rights reserved" debe dar BSD, no RESERVADO'
    assert familia_licencia('Permission is hereby granted, free of charge, to any '
                            'person obtaining a copy') == 'MIT', \
        'control 2: MIT SIN linea de titulo (variante CDOT-CV del pase 73)'
    assert familia_licencia('Permission to use, copy, modify, and distribute this '
                            'software for any purpose with or without fee is hereby '
                            'granted') == 'ISC', \
        'control 3: ISC no es MIT ni BSD (variante nueva del pase 40)'
    assert familia_licencia('Copyright 2026 Acme. All rights reserved.') == 'RESERVADO', \
        'control 4: sin concesion, la reserva SI manda'
    # --- rango de copyright
    assert rango_copyright('Copyright (c) 2010-2012 RIPE NCC') == (2010, 2012), \
        'control 5: rango de dos anos'
    assert rango_copyright('Copyright (c) 2018 NIC Mexico') == (2018, 2018), \
        'control 6: ano unico'
    assert rango_copyright('sin aviso') is None, 'control 7: ausencia es None'
    # --- aparato: el defecto que casi publica un dato falso
    assert aparato_propio(['vendor/github.com/sirupsen/logrus/.travis.yml'])['ci'] == 0, \
        'control 8: la CI vendorizada NO es aparato propio (defecto D40-1)'
    assert aparato_propio(['.travis.yml'])['ci'] == 1, 'control 9: la CI propia si cuenta'
    assert aparato_propio(['vendor/x/.travis.yml'])['vendorizadas_excluidas'] == 1, \
        'control 10: se contabiliza lo excluido, no se oculta'
    # --- destinatario
    assert destinatario_aparato(aparato_propio(
        ['.gitlab-ci.yml', 'docker-compose.yml', 'docker/rsyncd.conf',
         'src/main/java/net/ripe/rpki/services/impl/HsmMetrics.java',
         'src/main/java/net/ripe/rpki/services/impl/background/RoaMetricsService.java',
         'src/main/java/net/ripe/rpki/rest/service/monitoring/RoaPrefixesService.java'])) == 'PROPIO', \
        'control 11: runbook del dueno'
    assert destinatario_aparato(aparato_propio(
        ['Dockerfile', 'Dockerfile.prod', '.dockerignore'])) == 'EXTRANOS', \
        'control 12: paquete para terceros'
    assert destinatario_aparato(aparato_propio(['src/lib.rs', 'Cargo.toml'])) == 'NINGUNO', \
        'control 13: una biblioteca joven no trae aparato de ningun tipo'
    # --- ex ante
    assert es_demostrador('rpki-aspa-demo'), 'control 14'
    assert es_demostrador('rpki-rtr-demo'), 'control 15'
    assert not es_demostrador('routinator'), 'control 16'
    assert not es_demostrador('FORT-validator'), 'control 17'
    assert not es_demostrador('democracy-dashboard'), \
        'control 18: BORDE — "demo" dentro de otra palabra NO es autodeclaracion'
    # --- ruido
    assert heuristica_vocal_REFUTADA('BGP') == 'BAJO', 'control 19'
    assert heuristica_vocal_REFUTADA('ROA') == 'ALTO', 'control 20'
    assert heuristica_vocal_REFUTADA('RPKI') == 'ALTO', \
        'control 21: la heuristica PREDICE ALTO para RPKI y la realidad es 642. '\
        'Esta asercion fija la REFUTACION, no la regla.'
    assert clasifica_ruido('RPKI', total=642, precision=1.0) == 'BAJO', 'control 22'
    assert clasifica_ruido('ROA', total=194341, precision=0.0) == 'INCONSULTABLE', \
        'control 23: precision bajo umbral manda sobre el total'
    try:
        clasifica_ruido('ASPA')
    except ValueError:
        pass
    else:
        raise AssertionError('control 24: debe RECHAZAR un token sin medir')
    return 24


# ---------------------------------------------------------------- veredicto
def veredicto_nominacion(cohorte):
    """H1 (aparato al nacer) / H2 (dependencia entrante) / H3 (no hay senal).

    Devuelve el veredicto Y la razon, porque en este plano las dos propiedades
    que la nominacion daba por juntas resultan DISJUNTAS:
      - legible el dia 1  -> el aparato (y NO predice)
      - predictivo        -> la dependencia entrante (y NO es legible el dia 1:
                             el importador de `rpki-commons` nacio 11 anos
                             despues que ella)
    """
    par = [r for r in cohorte if r.get('par_controlado')]
    if len(par) < 2:
        return 'NO_RESPONDIDA', 'rama (a): falta el par controlado'
    aparatos = {destinatario_aparato(r['aparato']) for r in par}
    if len(aparatos) == 1:
        h1 = 'MUDA'          # el par no se separa por aparato
    else:
        h1 = 'SEPARA'
    importadores = {r['nombre']: r['importadores_internos'] for r in par}
    h2 = 'SEPARA' if len(set(importadores.values())) > 1 else 'MUDA'
    legible_dia1 = all(r['importador_mas_antiguo_anos_despues'] == 0 for r in par
                       if r['importadores_internos'] > 0)
    if h1 == 'MUDA' and h2 == 'SEPARA' and not legible_dia1:
        return 'H3_POR_DISJUNCION', (
            'H1 es legible el dia 1 pero no separa el par; H2 separa el par pero '
            'no es legible el dia 1. Ninguna senal es a la vez legible y '
            'predictiva, asi que no hay auditoria de dia 1 que sustituya a la '
            'politica: depender del servicio, no del repositorio publicado al lado.')
    if h1 == 'SEPARA':
        return 'H1', 'el aparato separa el par controlado'
    if h2 == 'SEPARA' and legible_dia1:
        return 'H2', 'la dependencia entrante separa y ya existia el dia 1'
    return 'NO_RESPONDIDA', 'ninguna rama concluye'


def main(ruta_snapshot):
    n = _controles()
    print(f'controles previos al corpus: {n}/{n} en verde')
    with open(ruta_snapshot, encoding='utf-8') as fh:
        snap = json.load(fh)

    fallos = []
    refutaciones = []
    # 1. ningun repositorio de produccion se autodeclara demostrador
    for r in snap['cohorte']:
        if r['produccion'] and es_demostrador(r['nombre']):
            fallos.append(f"{r['nombre']}: produccion y se autodeclara demo")
    # 2. todo repo de APNIC en el plano SI se autodeclara
    apnic = snap['censo_apnic']
    declarados = sum(1 for x in apnic if es_demostrador(x))
    print(f'APNIC: {declarados}/{len(apnic)} repos de RPKI se autodeclaran demostrador')
    if declarados != len(apnic):
        fallos.append(f'APNIC: solo {declarados} de {len(apnic)} se autodeclaran')
    # 3. licencias: familia por clausula, y rango de copyright del par RIPE
    for r in snap['licencias']:
        fam = familia_licencia(r['cabecera'])
        if fam != r['familia_esperada']:
            fallos.append(f"{r['repo']}: familia {fam} != {r['familia_esperada']}")
        rng = rango_copyright(r['cabecera'])
        if rng != tuple(r['rango_esperado']):
            fallos.append(f"{r['repo']}: rango {rng} != {tuple(r['rango_esperado'])}")
    # 4. la regla de la vocal, contra los totales medidos
    for tok, d in snap['ruido'].items():
        clase = clasifica_ruido(tok, total=d['total'], precision=d['precision'])
        if clase != d['clase_esperada']:
            fallos.append(f"ruido {tok}: {clase} != {d['clase_esperada']} "
                          f"(total={d['total']}, precision={d['precision']})")
        if heuristica_vocal_REFUTADA(tok) != d['clase_esperada']:
            refutaciones.append(tok)
    # 5. toda afirmacion de ausencia lleva denominador (heredado del pase 73)
    for a in snap['ausencias']:
        if not a.get('denominador') or not a.get('unidad'):
            fallos.append(f"ausencia sin denominador o unidad: {a['afirmacion']}")
    # 6. el veredicto de la nominacion
    ver, razon = veredicto_nominacion(snap['cohorte'])
    print(f'veredicto nominacion: {ver}\n  razon: {razon}')
    if ver != snap['veredicto_esperado']:
        fallos.append(f"veredicto {ver} != {snap['veredicto_esperado']}")

    if fallos:
        print(f'\nFALLOS ({len(fallos)}):')
        for f in fallos:
            print(f'  - {f}')
        return 1
    if refutaciones:
        print(f'heuristica de la vocal refutada por: {", ".join(refutaciones)} '
              f'({len(refutaciones)} de {len(snap["ruido"])} tokens)')
    print(f'\nTODO EN VERDE: {n} controles + {len(snap["cohorte"])} repos de cohorte + '
          f'{len(snap["licencias"])} licencias + {len(snap["ruido"])} tokens de ruido + '
          f'{len(snap["ausencias"])} ausencias con denominador')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1
                  else 'compose/pase40_snapshot_exante.json'))
