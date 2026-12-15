#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la puerta del pase 42. No hacen red y no ejecutan codigo ajeno.
Ejecutar: python3 -I compose/pase42_unidad_del_destino_gate_test.py"""
import importlib.util
import json
import os
import sys

_aqui = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    'puerta42', os.path.join(_aqui, 'pase42_unidad_del_destino_gate.py'))
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)

fallos = []


def ok(cond, msg):
    if cond:
        print(f'  ok   {msg}')
    else:
        fallos.append(msg)
        print(f'  FALLO {msg}')


print('1. nacimiento_legible: la API no es canal de nacimiento')
n = G.nacimiento_legible('2009-07-16', '2017-09-14')
ok(n['discrepancia_dias'] == 2982, 'OpenDKIM: 2.982 dias entre canales')
ok(n['api_utilizable'] is False, 'la API queda rechazada cuando hubo importacion')
ok(G.nacimiento_legible('2026-05-26', '2026-05-26')['api_utilizable'] is True,
   'la API vale cuando coincide con la raiz')

print('2. aparato_definido: INDEFINIDO no es CERO')
imp = G.aparato_definido(['CVSROOT/config', 'CVSROOT/notify'])
cero = G.aparato_definido(['README.md'])
doc = G.aparato_definido(['Dockerfile', 'README.md'])
ok(imp['definido'] is False and imp['aparato'] is None, 'arbol importado => indefinido')
ok(cero['definido'] is True and cero['aparato'] == [], 'README solo => aparato cero')
ok(doc['aparato'] == ['Dockerfile'], 'Dockerfile en la raiz se detecta')
ok(imp != cero, 'indefinido y cero NO colapsan')
ok(G.aparato_definido(['trunk/src/main.c'])['definido'] is False, 'trunk/ tambien es importacion')

print('3. licencia_plural: REUSE predice el NONE de la API')
r = G.licencia_plural(['LICENSES/AGPL-3.0-only.txt', 'LICENSES/Apache-2.0.txt',
                       'LICENSES/LicenseRef-SEL.txt'])
ok(r['plural'] and r['api_diria_NONE'], 'LICENSES/ => plural y NONE previsto')
ok(r['tiene_licencia_propietaria_referenciada'], 'LicenseRef-* se detecta')
u = G.licencia_plural(['LICENSE'])
ok(u['clasificable_por_fichero_unico'] and not u['api_diria_NONE'],
   'fichero unico => la API sabe clasificarlo')
ok(G.licencia_plural([])['convencion'] == 'ninguno', 'sin fichero => ninguno')

print('4. unidad_del_desenlace: el corpus real del pase')
ruta = os.path.join(_aqui, 'pase42_snapshot_destino.json')
snap = json.load(open(ruta, encoding='utf-8'))
coh = snap['cohorte']
ok(len(coh) == 20, f'cohorte de 20 repositorios (hay {len(coh)})')
ok(len({r['dueno'] for r in coh}) == 7, '7 duenos')
uu = G.unidad_del_desenlace(coh)
ok(uu['aparato_separa_dentro_del_dueno'] is False,
   'el aparato NO separa dentro de ningun dueno (replica del pase 40)')
ok(uu['unidad_correcta'] == 'DUENO', 'la unidad correcta es el DUENO')
ok(uu['pregunta_mal_unitizada'] is True, 'la pregunta esta mal unitizada')
ok(abs(uu['fraccion_explicada_por_dueno'] - 0.60) < 0.001,
   f"el dueno explica el 60,0% (mide {uu['fraccion_explicada_por_dueno']:.1%})")
ok(set(uu['duenos_homogeneos']) == {'EFForg', 'cisagov', 'domainaware', 'internetstandards'},
   'los 4 duenos homogeneos son los medidos')
ok(uu['ventana_sincronia_dias_por_dueno']['internetstandards'] == 1,
   'internetstandards: ventana de sincronia de 1 DIA')

print('5. veredicto_replica')
ver, _ = G.veredicto_replica(uu)
ok(ver == 'H3_REPLICA_POR_MAL_UNITIZADA', f'veredicto = {ver}')

print('6. coherencia del snapshot con lo publicado')
ok(sum(1 for r in coh if r['arbol_importado']) == 1,
   'exactamente 1 de 20 con arbol importado (OpenDKIM)')
ok(sum(1 for r in coh if r['aparato']) == 3,
   'exactamente 3 de 20 con aparato definido en la raiz')
eff = [r for r in coh if r['dueno'] == 'EFForg']
ok(len(eff) == 4 and all(not r['vivo'] for r in eff), 'EFForg: 4/4 muertos')
cisa = [r for r in coh if r['dueno'] == 'cisagov']
ok(len(cisa) == 3 and all(r['vivo'] for r in cisa), 'cisagov: 3/3 vivos')
ok(snap['unidades_declaradas']['cohorte'] == 'REPOSITORIOS', 'la unidad va declarada')

print()
if fallos:
    print(f'{len(fallos)} FALLOS')
    sys.exit(1)
print('todas las pruebas OK')
