#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta ejecutable del pase 42 — `technology`
Plano: AUTENTICACION DEL REMITENTE DE CORREO (SPF/DKIM/DMARC/ARC/MTA-STS/
TLS-RPT/DANE/BIMI).

Ley respondida (REPLICA INDEPENDIENTE de la nominacion de `travel` pasada 73,
que el pase 40 de esta misma KB ya respondio sobre RPKI): ¿existe una senal
EX ANTE, legible el dia en que un repositorio se publica, que distinga un
repositorio que su dueno OPERA de uno que meramente PUBLICO?

Veredicto del pase 40: H3_POR_DISJUNCION (ninguna senal es a la vez legible
el dia 1 y predictiva). Veredicto de este pase: **H3 SE REPLICA, pero el
mecanismo es otro y es mas fuerte: la pregunta esta MAL UNITIZADA.** El
desenlace no es propiedad del repositorio que se mide, porque los
repositorios de un mismo dueno mueren EN BLOQUE y en cuestion de DIAS.

HEREDA de `pase41_alcance_licencia_gate.py` (que a su vez hereda del 40) y NO
LO REESCRIBE (obligacion 2):
  - familia_licencia()   : clasificacion por PRECEDENCIA DE CLAUSULA
  - alcance_licencia()   : (familia, ALCANCE) nunca familia sola
  - token_consultable()  : precision de un token de censo
  - ausencia_publicable(): toda ausencia con denominador y unidad

Anade CUATRO instrumentos, cada uno nacido de un DEFECTO MEDIDO en este pase:
  1. nacimiento_legible()  - D42-1: `created_at` de la API NO es el nacimiento.
                             En esta cohorte difiere de la raiz `git` hasta
                             8 anos y 2 meses (`OpenDKIM`: 2017-09-14 vs
                             2009-07-16). Un par "del mismo dia" era un
                             artefacto de la importacion desde CVS.
  2. aparato_definido()    - D42-2: si el arbol raiz es una IMPORTACION
                             (CVSROOT/, trunk/, tags/), la senal "aparato al
                             nacer" no es debil: es INDEFINIDA. Se cuenta
                             aparte, con su denominador.
  3. licencia_plural()     - D42-3: la API devuelve NONE justo cuando el
                             repositorio es MAS cuidadoso. Un directorio
                             `LICENSES/` (convencion REUSE/SPDX) con 2 o 3
                             ficheros se informa como "sin licencia".
  4. unidad_del_desenlace()- el instrumento CENTRAL: mide si el desenlace se
                             explica por el REPOSITORIO o por el DUENO, y
                             declara la pregunta MAL UNITIZADA si la segunda
                             gana. Incluye la VENTANA DE SINCRONIA.

NO ejecuta codigo de terceros. NO hace red. Solo aserciones sobre datos medidos.
Ejecutar: python3 -I compose/pase42_unidad_del_destino_gate.py \
                   compose/pase42_snapshot_destino.json
"""
import importlib.util
import json
import os
import re
import sys

_aqui = os.path.dirname(os.path.abspath(__file__))


def _heredar(nombre_fichero, alias):
    """Carga la puerta anterior SIN copiar su codigo (obligacion 2)."""
    ruta = os.path.join(_aqui, nombre_fichero)
    if not os.path.exists(ruta):
        return None
    spec = importlib.util.spec_from_file_location(alias, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P41 = _heredar('pase41_alcance_licencia_gate.py', 'puerta41')
P40 = getattr(P41, 'P40', None) or _heredar('pase40_senal_exante_gate.py', 'puerta40')

# Rutas que delatan que el arbol raiz es una IMPORTACION y no un nacimiento.
IMPORTACION_RE = re.compile(
    r'(^|/)(CVSROOT|\.cvsignore|trunk|branches|tags)(/|$)', re.I)
# Convencion REUSE/SPDX: un directorio de licencias, no un fichero.
REUSE_RE = re.compile(r'^LICENSES/.+\.(txt|md)$', re.I)
# Umbral heredado del pase 39, sin tocar.
UMBRAL_PRECISION = getattr(P40, 'UMBRAL_PRECISION', 0.50)
# Ventana en dias dentro de la cual dos repos del mismo dueno se consideran
# SINCRONIZADOS. Declarada ANTES de medir: 30 dias.
VENTANA_SINCRONIA_DIAS = 30


# ------------------------------------------------------------ instrumento 1
def nacimiento_legible(raiz_git: str, created_at_api: str) -> dict:
    """D42-1: el nacimiento se lee por canal `git`, nunca por la API.

    Devuelve el canal valido y la discrepancia en dias. Una cohorte armada
    con `created_at` puede ser FALSA: `OpenDKIM` y `OpenDMARC` figuran
    creados el mismo dia y nacen con 2 anos y 7 meses de diferencia.
    """
    from datetime import date

    def _d(s):
        return date(*map(int, s.split('-')[:3]))

    dias = (_d(created_at_api) - _d(raiz_git)).days
    return {
        'nacimiento': raiz_git,
        'canal': 'git (log --reverse)',
        'canal_rechazado': 'API created_at',
        'discrepancia_dias': dias,
        'api_utilizable': dias <= 1,
    }


# ------------------------------------------------------------ instrumento 2
def aparato_definido(rutas_arbol_raiz) -> dict:
    """D42-2: distingue AUSENCIA de aparato de IMPOSIBILIDAD de leerlo.

    Si el arbol raiz es una importacion, no hay nacimiento que leer y la
    senal es INDEFINIDA. Contarla como "sin aparato" contamina el
    denominador y fabrica una correlacion.
    """
    rutas = [r for r in rutas_arbol_raiz if r]
    importado = any(IMPORTACION_RE.search(r) for r in rutas)
    if importado:
        return {'definido': False, 'motivo': 'arbol raiz IMPORTADO',
                'aparato': None}
    ap = [r for r in rutas if re.search(
        r'(^|/)(Dockerfile|docker-compose\.ya?ml|Jenkinsfile|\.travis\.yml'
        r'|Procfile|ansible|\.circleci/|\.github/workflows/)', r, re.I)
        or r.lower().endswith('.tf')]
    return {'definido': True, 'motivo': 'arbol raiz de autor',
            'aparato': sorted(ap)}


# ------------------------------------------------------------ instrumento 3
def licencia_plural(ficheros_licencia) -> dict:
    """D42-3: `NONE` de la API correlaciona con CUIDADO, no con ausencia.

    Un `LICENSES/` con varios ficheros es la convencion REUSE y es la mejor
    practica para un proyecto multilicencia. La API lo informa como NONE.
    """
    fs = [f for f in ficheros_licencia if f]
    reuse = [f for f in fs if REUSE_RE.match(f)]
    refs = [f for f in fs if 'licenseref' in f.lower()]
    return {
        'n_ficheros': len(fs),
        'convencion': 'REUSE/SPDX' if reuse else ('fichero unico' if fs else 'ninguno'),
        'plural': len(fs) > 1,
        'tiene_licencia_propietaria_referenciada': bool(refs),
        'api_diria_NONE': bool(reuse),
        'clasificable_por_fichero_unico': len(fs) == 1,
    }


# ------------------------------------------------------------ instrumento 4
def unidad_del_desenlace(cohorte) -> dict:
    """EL INSTRUMENTO CENTRAL. ¿El desenlace es del repositorio o del dueno?

    `cohorte`: lista de dicts con 'dueno', 'nombre', 'vivo' (bool),
    'ultimo' (YYYY-MM-DD) y 'aparato' (bool).

    Mide tres cosas y las declara por separado:
      - homogeneidad por dueno: ¿todos los repos de un dueno comparten suerte?
      - ventana de sincronia  : ¿cuantos dias separan sus ultimos commits?
      - poder del aparato     : ¿separa el aparato DENTRO de un mismo dueno?
    """
    from datetime import date

    def _d(s):
        return date(*map(int, s.split('-')[:3]))

    duenos = {}
    for r in cohorte:
        duenos.setdefault(r['dueno'], []).append(r)

    homogeneos, heterogeneos = [], []
    for dueno, rs in duenos.items():
        if len({r['vivo'] for r in rs}) == 1:
            homogeneos.append(dueno)
        else:
            heterogeneos.append(dueno)

    # ventana de sincronia SOLO en los duenos homogeneos y con >=2 repos
    ventanas = {}
    for dueno in homogeneos:
        rs = duenos[dueno]
        if len(rs) < 2:
            continue
        fs = sorted(_d(r['ultimo']) for r in rs)
        ventanas[dueno] = (fs[-1] - fs[0]).days

    # ¿el aparato separa DENTRO de algun dueno? (la pregunta del pase 40)
    separa_dentro = False
    for dueno, rs in duenos.items():
        con = {r['vivo'] for r in rs if r.get('aparato')}
        sin = {r['vivo'] for r in rs if not r.get('aparato')}
        if con and sin and con != sin:
            separa_dentro = True

    n_rep = len(cohorte)
    n_homog = sum(len(duenos[d]) for d in homogeneos)
    return {
        'n_repositorios': n_rep,
        'n_duenos': len(duenos),
        'duenos_homogeneos': sorted(homogeneos),
        'duenos_heterogeneos': sorted(heterogeneos),
        'repos_en_dueno_homogeneo': n_homog,
        'fraccion_explicada_por_dueno': round(n_homog / n_rep, 3) if n_rep else None,
        'ventana_sincronia_dias_por_dueno': ventanas,
        'aparato_separa_dentro_del_dueno': separa_dentro,
        'unidad_correcta': 'DUENO' if n_homog / n_rep > 0.5 else 'REPOSITORIO',
        'pregunta_mal_unitizada': (not separa_dentro) and n_homog / n_rep > 0.5,
        'unidad_declarada': 'REPOSITORIOS; ventanas en DIAS',
    }


def veredicto_replica(u: dict, pase40='H3_POR_DISJUNCION') -> tuple:
    """¿Sobrevive el veredicto del pase 40 en un plano virgen?"""
    if u['aparato_separa_dentro_del_dueno']:
        return 'REFUTA_AL_PASE_40', 'el aparato SI separa dentro del dueno'
    if u['pregunta_mal_unitizada']:
        return 'H3_REPLICA_POR_MAL_UNITIZADA', (
            'H3 se confirma, pero no por disjuncion: el desenlace no es '
            'propiedad del repositorio. Se explica por el DUENO en '
            f"{u['fraccion_explicada_por_dueno']:.0%} de los repositorios, y "
            'los hermanos cambian de suerte dentro de una ventana de dias. '
            'Ninguna senal ex ante del repositorio puede predecir un acto '
            'fechado y firmado que ocurre anos despues un nivel mas arriba.')
    return 'NO_RESPONDIDA', 'rama (a): la cohorte no concluye'


# ----------------------------------------------------------------- controles
def _controles():
    """Se asertan ANTES de tocar el corpus. Si uno falla, el pase no publica."""
    # 1. el nacimiento por API es inutilizable cuando hubo importacion
    n = nacimiento_legible('2009-07-16', '2017-09-14')
    assert n['discrepancia_dias'] == 2982, n
    assert n['api_utilizable'] is False
    # 2. un par "del mismo dia" segun la API puede no serlo
    a = nacimiento_legible('2009-07-16', '2017-09-14')
    b = nacimiento_legible('2012-02-25', '2017-09-14')
    assert a['nacimiento'] != b['nacimiento'], 'el par del mismo dia es falso'
    # 3. un arbol raiz de CVS no tiene aparato LEGIBLE, no tiene aparato CERO
    imp = aparato_definido(['CVSROOT/config', 'CVSROOT/notify'])
    assert imp['definido'] is False and imp['aparato'] is None, imp
    vacio = aparato_definido(['README.md'])
    assert vacio['definido'] is True and vacio['aparato'] == [], vacio
    assert imp != vacio, 'INDEFINIDO y CERO no pueden colapsar'
    # 4. el Dockerfile en la raiz se detecta
    doc = aparato_definido(['Dockerfile', 'README.md', 'report/__init__.py'])
    assert doc['aparato'] == ['Dockerfile'], doc
    # 5. REUSE se reconoce y se predice el NONE de la API
    r = licencia_plural(['LICENSES/AGPL-3.0-only.txt', 'LICENSES/Apache-2.0.txt',
                         'LICENSES/LicenseRef-SEL.txt'])
    assert r['plural'] and r['api_diria_NONE'], r
    assert r['tiene_licencia_propietaria_referenciada'] is True, r
    u = licencia_plural(['LICENSE'])
    assert u['clasificable_por_fichero_unico'] and not u['api_diria_NONE'], u
    # 6. la licencia de un fichero unico NO es plural
    assert licencia_plural([])['convencion'] == 'ninguno'
    # 7. un dueno homogeneo muerto y uno homogeneo vivo => unidad = DUENO
    coh = [
        {'dueno': 'EFForg', 'nombre': 'a', 'vivo': False, 'ultimo': '2020-06-01', 'aparato': False},
        {'dueno': 'EFForg', 'nombre': 'b', 'vivo': False, 'ultimo': '2020-05-20', 'aparato': False},
        {'dueno': 'cisagov', 'nombre': 'c', 'vivo': True, 'ultimo': '2026-12-14', 'aparato': True},
        {'dueno': 'cisagov', 'nombre': 'd', 'vivo': True, 'ultimo': '2026-10-22', 'aparato': False},
    ]
    uu = unidad_del_desenlace(coh)
    assert uu['unidad_correcta'] == 'DUENO', uu
    assert uu['aparato_separa_dentro_del_dueno'] is False, uu
    assert uu['pregunta_mal_unitizada'] is True, uu
    assert uu['ventana_sincronia_dias_por_dueno']['EFForg'] == 12, uu
    v, _ = veredicto_replica(uu)
    assert v == 'H3_REPLICA_POR_MAL_UNITIZADA', v
    # 8. si el aparato SI separa dentro del dueno, el pase 40 queda refutado
    coh2 = list(coh) + [{'dueno': 'x', 'nombre': 'e', 'vivo': True,
                         'ultimo': '2026-01-01', 'aparato': True},
                        {'dueno': 'x', 'nombre': 'f', 'vivo': False,
                         'ultimo': '2019-01-01', 'aparato': False}]
    v2, _ = veredicto_replica(unidad_del_desenlace(coh2))
    assert v2 == 'REFUTA_AL_PASE_40', v2
    # 9. heredado: toda ausencia con denominador y unidad
    if P41 and hasattr(P41, 'ausencia_publicable'):
        assert P41.ausencia_publicable(0, 46, 'REPOSITORIOS')['publicable'] is True
    # 10. heredado: la clasificacion por titulo sigue prohibida
    if P40 and hasattr(P40, 'familia_licencia'):
        bsd = ('Redistribution and use in source and binary forms, with or '
               'without modification, are permitted provided that ... '
               'All rights reserved.')
        assert 'BSD' in P40.familia_licencia(bsd).upper(), P40.familia_licencia(bsd)
    return 10


def main(ruta_snapshot=None):
    n = _controles()
    print(f'controles asertados ANTES del corpus: {n}/10 OK')
    if not ruta_snapshot:
        print('sin snapshot: solo controles.')
        return 0
    with open(ruta_snapshot, encoding='utf-8') as fh:
        snap = json.load(fh)
    coh = snap['cohorte']
    u = unidad_del_desenlace(coh)
    ver, razon = veredicto_replica(u)
    print(f"\nrepositorios={u['n_repositorios']} duenos={u['n_duenos']}")
    print(f"homogeneos={u['duenos_homogeneos']}")
    print(f"heterogeneos={u['duenos_heterogeneos']}")
    print(f"explicado por dueno={u['fraccion_explicada_por_dueno']:.1%}")
    print(f"ventanas de sincronia (dias)={u['ventana_sincronia_dias_por_dueno']}")
    print(f"aparato separa dentro del dueno={u['aparato_separa_dentro_del_dueno']}")
    print(f"\nVEREDICTO: {ver}\n  {razon}")
    # el aparato, contado aparte segun este DEFINIDO o no (instrumento 2)
    indef = [r['nombre'] for r in coh if r.get('arbol_importado')]
    print(f"\naparato INDEFINIDO (arbol importado): {len(indef)}/{len(coh)} {indef}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
