#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la puerta del pase 40. Ejecutar: python3 -I <este fichero>

No tocan la red, no leen el corpus y no ejecutan codigo de terceros.
Prueban los BORDES de cada instrumento, incluidos los que fallaron en el pase.
"""
import importlib.util
import os
import sys

_aqui = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    'puerta40', os.path.join(_aqui, 'pase40_senal_exante_gate.py'))
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

fallos = []


def ok(cond, nombre):
    if cond:
        print(f'  ok   {nombre}')
    else:
        print(f'  FALLA {nombre}')
        fallos.append(nombre)


print('--- familia_licencia: precedencia de clausula')
ok(P.familia_licencia('All rights reserved.\nRedistribution and use in source '
                      'and binary forms') == 'BSD',
   'BSD-3 con "All rights reserved" NO es RESERVADO (defecto del pase 73)')
ok(P.familia_licencia('Permission is hereby granted, free of charge') == 'MIT',
   'MIT sin titulo')
ok(P.familia_licencia('Permission to use, copy, modify, and distribute this '
                      'software for any purpose with or without fee is hereby '
                      'granted') == 'ISC',
   'ISC no cae en MIT ni en BSD (variante nueva del pase 40)')
ok(P.familia_licencia('/*\n * Permission to use, copy, modify, and distribute '
                      'this software for any purpose with or without fee\n */')
   == 'ISC',
   'ISC envuelta en comentario C sigue clasificando (rpki-client lo esta)')
ok(P.familia_licencia('Mozilla Public License Version 2.0') == 'MPL', 'MPL')
ok(P.familia_licencia('Apache License\nVersion 2.0, January 2004') == 'Apache-2.0',
   'Apache-2.0')
ok(P.familia_licencia('Copyright 2026 Acme Inc. All rights reserved.') == 'RESERVADO',
   'sin concesion, la reserva manda')
ok(P.familia_licencia('') == 'DESCONOCIDO', 'vacio no inventa familia')

print('--- rango_copyright: la senal de destino mas barata')
ok(P.rango_copyright('Copyright (c) 2010-2012 RIPE NCC') == (2010, 2012),
   'el repo muerto declara su propio final en la licencia')
ok(P.rango_copyright('Copyright (c) 2010-2022 RIPE NCC') == (2010, 2022), 'el vivo')
ok(P.rango_copyright('Copyright (c) 2018 NIC Mexico') == (2018, 2018), 'ano unico')
ok(P.rango_copyright('Copyright (c) 2010 - 2022 X') == (2010, 2022), 'con espacios')
ok(P.rango_copyright('sin aviso ninguno') is None, 'ausencia es None, no (0,0)')

print('--- aparato_propio: el defecto que casi publica un dato falso')
ok(P.aparato_propio(['vendor/github.com/sirupsen/logrus/.travis.yml'])['ci'] == 0,
   'CI vendorizada NO cuenta (gortr: D40-1)')
ok(P.aparato_propio(['node_modules/x/.github/workflows/ci.yml'])['ci'] == 0,
   'node_modules tambien se excluye')
ok(P.aparato_propio(['third_party/y/Dockerfile'])['despliegue'] == 0,
   'third_party tambien')
ok(P.aparato_propio(['.travis.yml'])['ci'] == 1, 'la propia si')
ok(P.aparato_propio(['vendor/a/.travis.yml', '.travis.yml'])
   == {'ci': 1, 'despliegue': 0, 'monitorizacion': 0, 'vendorizadas_excluidas': 1},
   'mezcla: cuenta la propia y declara la excluida')

print('--- destinatario_aparato: la distincion que decide el pase')
ok(P.destinatario_aparato(P.aparato_propio(
    ['.gitlab-ci.yml', 'docker-compose.yml', 'docker/rsyncd.conf',
     'src/HsmMetrics.java', 'src/RoaMetricsService.java',
     'src/monitoring/RoaPrefixesService.java'])) == 'PROPIO',
   'rpki-core: runbook del dueno')
ok(P.destinatario_aparato(P.aparato_propio(
    ['Dockerfile', 'Dockerfile.prod', '.dockerignore'])) == 'EXTRANOS',
   'cfrpki: paquete para terceros, y murio')
ok(P.destinatario_aparato(P.aparato_propio(['Cargo.toml', 'src/lib.rs'])) == 'NINGUNO',
   'routinator al nacer: nada, y es el mas vivo del plano')

print('--- es_demostrador: la unica senal ex ante que funciono')
for n in ['rpki-aspa-demo', 'rpki-rtr-demo', 'rpki-signed-tal-demo',
          'foo_example', 'bar-poc', 'baz-sandbox']:
    ok(P.es_demostrador(n), f'autodeclara: {n}')
for n in ['routinator', 'FORT-validator', 'rpki-commons', 'krill',
          'democracy-dashboard', 'demography']:
    ok(not P.es_demostrador(n), f'NO autodeclara: {n}')

print('--- ruido: la heuristica refutada y su sustituta')
ok(P.heuristica_vocal_REFUTADA('RPKI') == 'ALTO',
   'la heuristica predice ALTO para RPKI: queda fijada su REFUTACION')
ok(P.clasifica_ruido('RPKI', total=642, precision=1.0) == 'BAJO', 'medido: BAJO')
ok(P.clasifica_ruido('ASPA', total=3301, precision=0.125) == 'INCONSULTABLE',
   'precision bajo umbral manda sobre el total')
try:
    P.clasifica_ruido('BGP')
    ok(False, 'debe rechazar token sin medir')
except ValueError:
    ok(True, 'rechaza un token sin total ni precision')

print('--- veredicto_nominacion')
par_mudo = [
    {'nombre': 'a', 'par_controlado': True, 'importadores_internos': 1,
     'importador_mas_antiguo_anos_despues': 11,
     'aparato': {'ci': 0, 'despliegue': 0, 'monitorizacion': 0, 'vendorizadas_excluidas': 0}},
    {'nombre': 'b', 'par_controlado': True, 'importadores_internos': 0,
     'importador_mas_antiguo_anos_despues': 0,
     'aparato': {'ci': 0, 'despliegue': 0, 'monitorizacion': 0, 'vendorizadas_excluidas': 0}},
]
ok(P.veredicto_nominacion(par_mudo)[0] == 'H3_POR_DISJUNCION',
   'H1 muda + H2 separa pero tarde = disjuncion')
ok(P.veredicto_nominacion(par_mudo[:1])[0] == 'NO_RESPONDIDA',
   'sin par controlado NO se responde (rama (a)), y NO se cae a H3 por defecto')
par_h1 = [
    dict(par_mudo[0], aparato={'ci': 1, 'despliegue': 2, 'monitorizacion': 5,
                               'vendorizadas_excluidas': 0}),
    par_mudo[1],
]
ok(P.veredicto_nominacion(par_h1)[0] == 'H1', 'si el aparato separase, se diria')

print(f'\n{"TODO EN VERDE" if not fallos else "FALLOS: " + ", ".join(fallos)}')
sys.exit(1 if fallos else 0)
