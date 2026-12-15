#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la puerta del pase 41. Ejecutar: python3 -I <este fichero>

No tocan la red, no leen el corpus y no ejecutan codigo de terceros.
Prueban los BORDES de cada instrumento, empezando por los defectos medidos.
"""
import importlib.util
import os
import sys

_aqui = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    'puerta41', os.path.join(_aqui, 'pase41_alcance_licencia_gate.py'))
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

fallos = []


def ok(cond, msg):
    if not cond:
        fallos.append(msg)


# --- D41-1: alcance de la licencia -----------------------------------------
MIXTA = ('Copyright (c) 2023-2026 ClickHouse, Inc.\n\n'
         'Portions of this software are licensed as follows:\n\n'
         '- All content that resides under the "ee/", "web/src/ee/" directories\n'
         '  is licensed under the license defined in "ee/LICENSE".\n'
         '- Content outside of the above mentioned directories is available under\n'
         '  the MIT license as defined below.\n\nMIT License\n\n'
         'Permission is hereby granted, free of charge, to any person\n')
a = P.alcance_licencia(MIXTA)
ok(a['familia'] == 'MIT', 'la familia por clausula deberia seguir siendo MIT')
ok(a['alcance'] == 'PARCIAL', 'no detecto el recorte por directorio')
ok(a['importable_sin_leer'] is False, 'declaro importable una licencia particionada')
ok(any(r.startswith('ee') for r in a['recortes']), 'no nombro el directorio ee/')

b = P.alcance_licencia('MIT License\n\nPermission is hereby granted, free of charge\n')
ok(b['alcance'] == 'TOTAL', 'falso positivo sobre MIT limpia')
ok(b['importable_sin_leer'] is True, 'MIT limpia marcada como no importable')

# Una Apache limpia que MENCIONA un directorio pero no recorta nada.
c = P.alcance_licencia('Apache License\nVersion 2.0\nSee the ee/ folder for examples.\n')
ok(c['alcance'] == 'TOTAL', 'una mencion de directorio sin clausula de alcance no es recorte')

# Entrada nula: no debe reventar.
d = P.alcance_licencia(None)
ok(d['familia'] == 'DESCONOCIDA', 'texto None deberia dar familia DESCONOCIDA')
ok(d['importable_sin_leer'] is False, 'texto None no puede ser importable')

# Una licencia de CONTENIDO no es importable como software.
e = P.alcance_licencia('Attribution 4.0 International\n')
ok(e['importable_sin_leer'] is False, 'CC-BY no es una familia de software importable')

# --- D41-2: canales discrepantes -------------------------------------------
ok(P.bytes_concordantes(11357, 11356)['delta'] == 1, 'no midio el delta de 1 byte')
ok(P.bytes_concordantes(11357, 11356)['publicable_como_constante'] is False,
   'publico como constante un valor discrepante')
ok(P.bytes_concordantes(11356, 11356)['concuerdan'] is True,
   'dos canales iguales marcados discrepantes')
ok(P.bytes_concordantes(11356, 11309)['causa_probable'] == 'FICHEROS DISTINTOS',
   '47 bytes de diferencia SI son ficheros distintos')

# --- D41-3: token consultable ----------------------------------------------
ok(P.token_consultable('gen_ai', 217630, 0, 6)['consultable'] is False,
   'gen_ai es inconsultable: 0/6')
ok(P.token_consultable('semconv', 95, 6, 6)['consultable'] is True,
   'semconv es el token limpio del plano')
ok(P.token_consultable('otel', 15120, 3, 6)['consultable'] is True,
   'el umbral heredado es 0,50 y 3/6 lo alcanza')
ok(P.token_consultable('x', 0, 0, 0)['precision_cabeza'] == 0.0,
   'cabeza 0 no debe dividir por cero')

# --- instrumento central: migracion ----------------------------------------
sin = P.migracion_decidible(223, 0, None, '')
ok(sin['decidible'] is False, 'sin release en destino no hay migracion que medir')
ok(sin['quien_decide'] == 'NADIE, aun', 'el veredicto deberia ser NADIE, aun')

real = P.migracion_decidible(
    223, 1, 23, 'https://opentelemetry.io/schemas/semconv-genai-dev/0.2.0-unreleased')
ok(real['decidible'] is False, 'una identidad -dev/unreleased no es pinchable')
ok(real['dias_sin_release_tras_mudanza'] == 200, 'los 200 dias sin release')

joven = P.migracion_decidible(100, 2, 10, 'https://ejemplo/schemas/1.0.0')
ok(joven['decidible'] is False, 'ventana de 10 dias es insuficiente')

maduro = P.migracion_decidible(900, 12, 400, 'https://ejemplo/schemas/2.3.1')
ok(maduro['decidible'] is True, 'una mudanza madura y estable SI es medible')
ok(maduro['quien_decide'] == 'MEDIR', 'cuando es decidible, hay que MEDIR')

# --- obligacion 9: ausencias ------------------------------------------------
ok(P.ausencia_publicable(0, 0, 'repos')['publicable'] is False,
   'ausencia sin denominador no es publicable')
ok(P.ausencia_publicable(0, 190, 'commits atribuibles')['publicable'] is True,
   'ausencia con denominador y unidad SI es publicable')
ok('190' in P.ausencia_publicable(0, 190, 'commits atribuibles')['frase'],
   'la frase debe llevar el denominador')
ok(P.ausencia_publicable(0, 10, '')['publicable'] is False,
   'ausencia sin unidad no es publicable')

# --- herencia (obligacion 2) ------------------------------------------------
ok(P.P40 is not None, 'no se heredo la puerta del pase 40')
ok(hasattr(P.P40, 'familia_licencia'), 'la puerta heredada no expone familia_licencia')
ok(hasattr(P.P40, 'clasifica_ruido'), 'la puerta heredada no expone clasifica_ruido')

# --- los controles previos deben pasar --------------------------------------
ok(P._controles() == [], f'los controles previos fallaron: {P._controles()}')

if fallos:
    print(f'FALLOS: {len(fallos)}')
    for f in fallos:
        print('  -', f)
    sys.exit(1)
print('OK — 30 aserciones, todas pasan.')
