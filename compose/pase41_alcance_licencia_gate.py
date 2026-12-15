#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta ejecutable del pase 41 — `technology`
Plano: la MUDANZA DE DIRECCION de un vocabulario de observabilidad agentica
(`gen_ai.*`, OpenTelemetry Semantic Conventions -> repositorio dedicado).

Ley respondida: cuando un estandar REUBICA su vocabulario a una direccion nueva
y deja una envoltura deprecada en la antigua, ¿la migracion la decide el
PRODUCTOR que emite los nombres o el CONSUMIDOR que los lee?

HEREDA de `pase40_senal_exante_gate.py` y NO LO REESCRIBE (obligacion 2):
  - familia_licencia()  : clasificacion por PRECEDENCIA DE CLAUSULA
  - clasifica_ruido()   : clasificacion de tokens de censo
  - aparato_propio()    : exclusion de rutas vendorizadas

Anade cuatro instrumentos, cada uno nacido de un DEFECTO MEDIDO en este pase:
  1. alcance_licencia()     - D41-1: un documento puede CONTENER la concesion MIT
                              y NO ser MIT, porque la limita a un subconjunto de
                              directorios (`ee/`). La precedencia de clausula,
                              heredada del pase 73 de `travel`, es CIEGA a esto.
  2. bytes_concordantes()   - D41-2: dos canales primarios discrepan en 1 BYTE
                              sobre el MISMO fichero, y la causa es la shell
                              (la sustitucion de comandos come el \\n final).
  3. token_consultable()    - D41-3: el guion bajo NO protege un token. `gen_ai`
                              devuelve 217.630 repositorios y 0/6 en plano.
  4. migracion_decidible()  - el instrumento CENTRAL: una pregunta de migracion
                              es INDECIDIBLE si el destino no publico nada
                              pinchable. No se puede migrar a lo que no versiona.

NO ejecuta codigo de terceros. NO hace red. Solo aserciones sobre datos medidos.
Ejecutar: python3 -I compose/pase41_alcance_licencia_gate.py compose/pase41_snapshot_mudanza.json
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


P40 = _heredar('pase40_senal_exante_gate.py', 'puerta40')

# Directorios que, cuando una licencia los nombra, RECORTAN la concesion.
CARVE_RE = re.compile(
    r'(^|[\s"\'`(])((ee|enterprise|pro|premium|cloud)/[A-Za-z0-9_./*-]*)', re.I)
ALCANCE_RE = re.compile(
    r'(portions?\s+of\s+this\s+software|all\s+content\s+that\s+resides\s+under'
    r'|licensed\s+as\s+follows|except\s+for\s+the\s+content)', re.I)


# ------------------------------------------------------------ D41-1: alcance
def alcance_licencia(texto: str) -> dict:
    """Devuelve el ALCANCE de la concesion, no solo su familia.

    La precedencia de clausula heredada responde «MIT» a un documento que
    concede MIT *solo fuera* de `ee/`. Para un cliente que importa `ee/`,
    esa respuesta es FALSA. Un clasificador de licencias debe responder
    (familia, alcance), nunca familia sola.
    """
    if texto is None:
        # D41-4, hallado por la propia prueba: un instrumento debe devolver
        # SIEMPRE la misma forma. Un campo ausente se lee como «no medido»,
        # y aqui «no medido» se confundiria con «importable».
        return {'familia': 'DESCONOCIDA', 'alcance': 'DESCONOCIDO',
                'recortes': [], 'importable_sin_leer': False}
    familia = P40.familia_licencia(texto) if P40 else (
        'MIT' if 'Permission is hereby granted' in texto else 'OTRA')
    recortes = sorted({m.group(2).rstrip('/,"\'') for m in CARVE_RE.finditer(texto)})
    particionado = bool(ALCANCE_RE.search(texto)) and bool(recortes)
    return {
        'familia': familia,
        'alcance': 'PARCIAL' if particionado else 'TOTAL',
        'recortes': recortes,
        # Lo unico que un comprador necesita saber en una linea:
        'importable_sin_leer': (not particionado) and familia in ('MIT', 'Apache-2.0',
                                                                 'BSD-3-Clause', 'BSD-2-Clause',
                                                                 'ISC', 'CC0-1.0'),
    }


# ------------------------------------------------- D41-2: canales discrepantes
def bytes_concordantes(n_git: int, n_http: int) -> dict:
    """Dos canales primarios sobre el MISMO fichero deben coincidir.

    Medido: `git ls-tree --long` dice 11.357 B y `curl | wc -c` dice 11.356 B
    sobre el mismo blob. La diferencia es el salto de linea final, que la
    sustitucion de comandos de la shell elimina. NO es un fichero distinto.
    """
    d = abs(n_git - n_http)
    return {
        'delta': d,
        'concuerdan': d == 0,
        'causa_probable': ('salto de linea final comido por la shell'
                           if d == 1 else
                           ('ninguna, concuerdan' if d == 0 else 'FICHEROS DISTINTOS')),
        'publicable_como_constante': d == 0,
    }


# ------------------------------------------------- D41-3: token consultable
def token_consultable(token: str, total: int, aciertos: int, cabeza: int) -> dict:
    """Un token de censo sirve si su cabeza esta EN PLANO.

    Refuta la esperanza de que el guion bajo aisle un token: `gen_ai` se
    normaliza a «gen ai» y arrastra «generative ai». 217.630 / 0 de 6.
    """
    precision = (aciertos / cabeza) if cabeza else 0.0
    base = P40.clasifica_ruido(token, total, precision) if P40 else None
    return {
        'token': token,
        'total': total,
        'precision_cabeza': round(precision, 3),
        'consultable': precision >= 0.50,
        'clase_heredada': base,
        'motivo': ('limpio' if precision >= 0.50 else
                   'el token se normaliza y arrastra homografos'),
    }


# --------------------------------------------- instrumento central: migracion
def migracion_decidible(dias_desde_mudanza: int,
                        releases_en_destino: int,
                        dias_desde_primera_release,
                        schema_url_destino: str) -> dict:
    """¿Tiene RESPUESTA la pregunta «quien decidio la migracion»?

    Aplica la obligacion 3 de `travel` a una mudanza: igual que no se puede
    preguntar que le hizo A a B si B ya estaba muerto, NO SE PUEDE PREGUNTAR
    quien migro a una direccion que todavia no publica nada pinchable.
    Un productor no puede fijar un `schema_url` a una version inexistente.
    """
    sin_release = releases_en_destino == 0
    identidad_provisional = bool(re.search(r'(-dev|unreleased)', schema_url_destino or ''))
    ventana = (dias_desde_primera_release
               if dias_desde_primera_release is not None else 0)
    if sin_release:
        return {'decidible': False,
                'motivo': 'el destino NO ha publicado ninguna version: nada que fijar',
                'quien_decide': 'NADIE, aun'}
    if identidad_provisional:
        return {'decidible': False,
                'motivo': ('el destino versiona, pero su identidad pinchable declara '
                           '-dev/unreleased: fijarla es declararse no apto para produccion'),
                'quien_decide': 'NADIE, aun',
                'ventana_dias': ventana,
                'dias_sin_release_tras_mudanza': dias_desde_mudanza - ventana}
    if ventana < 90:
        return {'decidible': False,
                'motivo': f'solo {ventana} dias desde la primera version: ventana insuficiente',
                'quien_decide': 'INDETERMINADO'}
    return {'decidible': True, 'motivo': 'destino con identidad estable y ventana suficiente',
            'quien_decide': 'MEDIR'}


# ---------------------------------------------------------------- controles
def _controles():
    """Se asertan ANTES de tocar el corpus. Si uno falla, la puerta no abre."""
    f = []

    # C1 — el defecto D41-1, con el texto real medido (resumido, no el fichero).
    mixto = ('Copyright (c) 2023-2026 ClickHouse, Inc.\n\n'
             'Portions of this software are licensed as follows:\n\n'
             '- All content that resides under the "ee/", "web/src/ee/" directories\n'
             '  of this repository is licensed under the license defined in "ee/LICENSE".\n'
             '- All third party components are licensed under the original license.\n'
             '- Content outside of the above mentioned directories is available under\n'
             '  the MIT license as defined below.\n\n'
             'MIT License\n\nPermission is hereby granted, free of charge, to any person\n')
    a = alcance_licencia(mixto)
    if a['alcance'] != 'PARCIAL':
        f.append('C1: no detecto el recorte por directorio (el defecto D41-1)')
    if a['importable_sin_leer']:
        f.append('C1b: declaro importable una licencia particionada')
    if 'ee/' not in ' '.join(a['recortes']) + '/':
        f.append('C1c: no nombro el directorio recortado')

    # C2 — una MIT limpia NO debe marcarse como parcial (falso positivo).
    mit = ('MIT License\n\nCopyright (c) 2026 Alguien\n\n'
           'Permission is hereby granted, free of charge, to any person obtaining a copy\n')
    b = alcance_licencia(mit)
    if b['alcance'] != 'TOTAL':
        f.append('C2: falso positivo de recorte sobre una MIT limpia')
    if not b['importable_sin_leer']:
        f.append('C2b: declaro no importable una MIT limpia')

    # C3 — el defecto de la shell: 1 byte NO es otro fichero.
    if not bytes_concordantes(11357, 11356)['delta'] == 1:
        f.append('C3: no midio el delta de un byte')
    if bytes_concordantes(11357, 11356)['publicable_como_constante']:
        f.append('C3b: publico como constante un valor que discrepa entre canales')
    if not bytes_concordantes(11356, 11356)['concuerdan']:
        f.append('C3c: dos canales iguales marcados como discrepantes')

    # C4 — el token central del plano es INCONSULTABLE y hay que decirlo.
    t = token_consultable('gen_ai', 217630, 0, 6)
    if t['consultable']:
        f.append('C4: declaro consultable un token con 0/6 en cabeza')
    t2 = token_consultable('semconv', 95, 6, 6)
    if not t2['consultable']:
        f.append('C4b: declaro inconsultable el token limpio del plano')

    # C5 — el instrumento central, en sus tres bordes.
    if migracion_decidible(223, 0, None, '')['decidible']:
        f.append('C5: declaro decidible una mudanza sin ninguna release en destino')
    m = migracion_decidible(223, 1, 23,
                            'https://opentelemetry.io/schemas/semconv-genai-dev/0.2.0-unreleased')
    if m['decidible']:
        f.append('C5b: declaro decidible una mudanza con identidad -dev/unreleased')
    if m.get('dias_sin_release_tras_mudanza') != 200:
        f.append('C5c: no calculo los 200 dias sin release tras la mudanza')
    if not migracion_decidible(900, 12, 400, 'https://ejemplo/schemas/1.0.0')['decidible']:
        f.append('C5d: declaro indecidible una mudanza madura y estable')

    # C6 — toda ausencia con denominador y unidad (obligacion 9).
    if ausencia_publicable(0, 0, 'repositorios')['publicable']:
        f.append('C6: publico una ausencia sin denominador')
    if not ausencia_publicable(0, 211, 'commits atribuibles')['publicable']:
        f.append('C6b: rechazo una ausencia que SI trae denominador y unidad')

    # C7 — herencia efectiva: la puerta anterior debe estar cargada.
    if P40 is None:
        f.append('C7: no pude heredar la puerta del pase 40 (obligacion 2 rota)')
    elif not hasattr(P40, 'familia_licencia'):
        f.append('C7b: la puerta heredada no expone familia_licencia')

    return f


def ausencia_publicable(n: int, denominador: int, unidad: str) -> dict:
    """Obligacion 9: ninguna ausencia se publica sin denominador Y unidad."""
    ok = denominador > 0 and bool(unidad)
    return {'publicable': ok, 'frase': (f'{n} de {denominador} {unidad}' if ok
                                        else 'NO PUBLICABLE: falta denominador o unidad')}


def main(ruta_snapshot=None):
    fallos = _controles()
    if fallos:
        print('PUERTA CERRADA — fallaron los controles previos al corpus:')
        for x in fallos:
            print('  -', x)
        return 1
    print('PUERTA ABIERTA — 7 controles asertados antes de tocar el corpus.')

    if not ruta_snapshot:
        print('Sin snapshot: solo se verificaron los instrumentos.')
        return 0
    with open(ruta_snapshot, encoding='utf-8') as fh:
        snap = json.load(fh)

    print('\n--- licencias: familia Y ALCANCE (D41-1) ---')
    for r in snap.get('licencias', []):
        a = alcance_licencia(r.get('texto_resumen', ''))
        print(f"  {r['repo']:<46} {r['familia_api'] or 'NONE':<13} "
              f"-> fichero={a['familia']:<11} alcance={a['alcance']:<8} "
              f"importable_sin_leer={a['importable_sin_leer']}")

    print('\n--- la pregunta central ---')
    m = snap.get('mudanza', {})
    v = migracion_decidible(m.get('dias_desde_mudanza', 0),
                            m.get('releases_en_destino', 0),
                            m.get('dias_desde_primera_release'),
                            m.get('schema_url_destino', ''))
    for k, val in v.items():
        print(f'  {k}: {val}')

    print('\n--- ausencias (obligacion 9) ---')
    for a in snap.get('ausencias', []):
        print('  ', ausencia_publicable(a['n'], a['denominador'], a['unidad'])['frase'],
              '->', a['afirmacion'])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
