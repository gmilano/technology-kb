#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la puerta del pase 43. No hacen red y no ejecutan codigo ajeno.
Ejecutar: python3 -I compose/pase43_espacio_de_nombres_gate_test.py"""
import importlib.util
import os
import sys

_aqui = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    'puerta43', os.path.join(_aqui, 'pase43_espacio_de_nombres_gate.py'))
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)

fallos = []


def ok(cond, msg):
    if cond:
        return
    fallos.append(msg)


# --- instrumento 1: censo_de_token -----------------------------------------
c = G.censo_de_token('SCA', 845, 6)
ok(c['n_laxo_sin_caja'] == 845, 'conserva el conteo laxo')
ok(c['n_exacto_con_limite'] == 6, 'conserva el conteo exacto')
ok(round(c['precision'] * 100, 2) == 0.71, 'precision de SCA = 0,71 %')
ok(c['consultable'] is False, 'SCA NO es consultable')
ok(c['unidad'].startswith('ocurrencias'), 'declara la unidad')
# un token limpio si debe pasar
limpio = G.censo_de_token('webauthn', 100, 100)
ok(limpio['consultable'] is True, 'un token limpio es consultable')
# el conteo con limite no puede exceder al laxo: son el mismo corpus
try:
    G.censo_de_token('x', 5, 9)
    fallos.append('conteo incoherente debe fallar')
except ValueError:
    pass

# --- instrumento 2: bytes_por_canal ----------------------------------------
try:
    G.bytes_por_canal('LICENSE', 1500, 'shell_var')
    fallos.append('shell_var debe estar prohibido')
except ValueError:
    pass
try:
    G.bytes_por_canal('LICENSE', 1500, 'inventado')
    fallos.append('un canal no declarado debe fallar')
except ValueError:
    pass
muerto = G.bytes_por_canal('duo-labs/webauthn', 1501, 'git_cat_file_wc')
vivo = G.bytes_por_canal('go-webauthn/webauthn', 1501, 'git_cat_file_wc')
d = G.longitudes_distinguen(muerto, vivo)
ok(d['misma_longitud'] is True, 'el muerto y el vivo miden lo mismo')
ok(d['decide_identidad'] is False, 'la longitud NUNCA decide identidad')
# dos Apache canonicas a un byte: tampoco deciden
ap58 = G.bytes_por_canal('google/OpenSK', 11358, 'git_cat_file_wc')
ap57 = G.bytes_por_canal('line/line-fido2-server', 11357, 'git_cat_file_wc')
ok(G.longitudes_distinguen(ap58, ap57)['misma_longitud'] is False,
   'las dos Apache distan un byte')
try:
    G.longitudes_distinguen(ap58, G.bytes_por_canal('x', 11358, 'api'))
    fallos.append('no se comparan canales distintos')
except ValueError:
    pass

# --- instrumento 3: consulta_sin_or ----------------------------------------
for mala in ('webauthn chile OR argentina OR colombia',
             'a OR b'):
    try:
        G.consulta_sin_or(mala)
        fallos.append('consulta con OR debe fallar: %s' % mala)
    except ValueError:
        pass
ok(G.consulta_sin_or('webauthn brasil') == 'webauthn brasil',
   'un termino unico pasa')
ok(G.consulta_sin_or('passkey ORdenador') == 'passkey ORdenador',
   'OR dentro de una palabra NO es el operador')

# --- instrumento 4: senal_de_espacio ---------------------------------------
s = G.senal_de_espacio([1, 4, 6, 7, 36, 825, 1117],
                       [9, 168, 172, 517, 819, 1566],
                       correos_operado=['yubico.com'],
                       correos_publicado=['yubico.com'])
ok(s['mediana_operado_dias'] == 7, 'Yubico/* mide 7 dias de mediana')
ok(s['mediana_publicado_dias'] == 344.5, 'YubicoLabs/* mide 344,5 dias')
ok(round(s['ratio'], 1) == 49.2, 'el ratio es 49,2x')
ok(s['separa'] is True, 'separa por encima de 10x')
ok(s['confundido_equipo_excluido'] is True,
   'yubico.com firma los dos lados: no son equipos distintos')
ok(s['unidad'].startswith('dias'), 'declara la unidad')
# INDEFINIDO y NO (H3) por defecto cuando falta un lado (rama a)
ok(G.senal_de_espacio([], [])['veredicto'] == G.INDEFINIDO,
   'sin datos: INDEFINIDO, nunca (H3) por defecto')
ok(G.senal_de_espacio([5], [])['veredicto'] == G.INDEFINIDO,
   'con un solo lado: INDEFINIDO')
# sin gente comun, el confundido NO queda excluido y hay que decirlo
s2 = G.senal_de_espacio([1], [900], ['a.com'], ['b.com'])
ok(s2['confundido_equipo_excluido'] is False,
   'sin gente comun el confundido sigue abierto')

# --- instrumento 5: censo_regional_ciego -----------------------------------
r = G.censo_regional_ciego('LATAM', 0, ['cedarcode.com'])
ok(r['censo_por_token_es_ciego'] is True, 'LATAM: censo por token ciego')
ok(G.censo_regional_ciego('LATAM', 0, [])['censo_por_token_es_ciego'] is False,
   'sin productor acreditado no se afirma ceguera')
ok(G.censo_regional_ciego('EMEA', 46, ['x.de'])['censo_por_token_es_ciego']
   is False, 'con censo > 0 no hay ceguera que declarar')

# --- herencia: la puerta del 42 sigue viva ---------------------------------
ok(G._P42 is not None, 'la puerta del pase 42 debe heredarse, no reescribirse')

if fallos:
    print('FALLOS (%d):' % len(fallos))
    for x in fallos:
        print('  - %s' % x)
    sys.exit(1)
print('pase43 gate test: TODAS LAS ASEVERACIONES PASAN')
sys.exit(0)
