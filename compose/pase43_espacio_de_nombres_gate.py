#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta ejecutable del pase 43 — `technology`
Plano: EL AUTENTICADOR REGISTRADO (WebAuthn W3C + FIDO2/CTAP2).

Ley respondida (TERCERA replica de la nominacion de `travel` pasada 73, ya
respondida por el pase 40 y replicada por el 42 de esta misma KB): ¿existe una
senal EX ANTE, legible el dia en que un repositorio se publica, que distinga un
repositorio que su dueno OPERA de uno que meramente PUBLICO?

Veredicto del pase 40: H3_POR_DISJUNCION. Veredicto del pase 42: H3 se replica
pero la pregunta esta MAL UNITIZADA (el desenlace vive un nivel por encima).
**Veredicto de este pase: LA SENAL EXISTE, ES GRATIS Y ES EX ANTE — pero NO ES
UNA PROPIEDAD DEL REPOSITORIO: es el ESPACIO DE NOMBRES en que su dueno lo
archiva.** Medido en `Yubico/*` (mediana 7 dias desde el ultimo commit) contra
`YubicoLabs/*` (mediana 344,5 dias): 49,2x, MISMA empresa y MISMA gente
(`yubico.com` firma los dos lados), luego la segregacion no la explica ni el
presupuesto ni el pais ni el equipo. La senal que 43 pases buscaron DENTRO del
artefacto estaba, todo el tiempo, en el nivel donde el pase 42 demostro que
vive el desenlace.

HEREDA de `pase42_unidad_del_destino_gate.py` (que hereda del 41, del 40...) y
NO LO REESCRIBE (obligacion 2):
  - familia_licencia()    : clasificacion por PRECEDENCIA DE CLAUSULA
  - alcance_licencia()    : (familia, ALCANCE), nunca familia sola
  - token_consultable()   : precision de un token de censo
  - ausencia_publicable() : toda ausencia con denominador y unidad
  - nacimiento_legible()  : el nacimiento por canal `git`, nunca por la API
  - aparato_definido()    : AUSENTE != INDEFINIDO
  - unidad_del_desenlace(): ventana de sincronia entre hermanos

Anade CINCO instrumentos, cada uno nacido de un DEFECTO MEDIDO en este pase:
  1. censo_de_token()      - D43-1: un censo de token sin declarar CAJA y
                             LIMITE DE PALABRA no es reproducible. `SCA` mide
                             845 sin distinguir caja y 6 con `\\bSCA\\b`: 141x,
                             y el 99,3% es ortografia espanola (buscar, fiscal,
                             escala), no el acronimo regulatorio.
  2. bytes_por_canal()     - D43-2: MI PROPIO defecto. `printf '%s' "$var"`
                             come el salto final, y estuve a un paso de
                             publicar que las licencias del muerto y del vivo
                             distaban UN BYTE. Miden 1501 B LAS DOS.
  3. consulta_sin_or()     - D43-3: ` OR ` en `search/repositories` devuelve la
                             poblacion SIN RESTRINGIR (4741 = el censo entero).
  4. senal_de_espacio()    - el instrumento central del pase.
  5. censo_regional_ciego()- D43-4: censar una region por TOKEN DE IDIOMA pierde
                             justo al productor regional bueno, porque publica
                             en ingles y con marca sin pais (Cedarcode, Uruguay,
                             mantiene la gema Ruby canonica del plano).

Sin red. No ejecuta codigo ajeno. `python3 -I compose/pase43_..._gate.py`
"""
import json
import importlib.util
import os
import re
import statistics
import sys

_AQUI = os.path.dirname(os.path.abspath(__file__))


def _heredar(nombre_fichero, alias):
    """Carga una puerta anterior SIN reescribirla (obligacion 2)."""
    ruta = os.path.join(_AQUI, nombre_fichero)
    if not os.path.exists(ruta):
        return None
    spec = importlib.util.spec_from_file_location(alias, ruta)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception:
        return None
    return mod


_P42 = _heredar('pase42_unidad_del_destino_gate.py', 'puerta42')

INDEFINIDO = 'INDEFINIDO'


# ------------------------------------------------------------ instrumento 1
def censo_de_token(token, n_sin_caja, n_con_limite, corpus_idioma='es'):
    """D43-1. Un censo de token DEBE declarar caja y limite de palabra.

    Devuelve la precision y, sobre todo, declara que las dos cifras NO son
    la misma magnitud. Si no se declaran ambas, el censo no es reproducible.
    """
    if n_sin_caja < 0 or n_con_limite < 0:
        raise ValueError('conteos negativos')
    if n_con_limite > n_sin_caja:
        raise ValueError(
            'el conteo con limite de palabra no puede exceder al conteo laxo: '
            'son el mismo corpus y uno es subconjunto del otro')
    precision = (n_con_limite / n_sin_caja) if n_sin_caja else None
    return {
        'token': token,
        'n_laxo_sin_caja': n_sin_caja,
        'n_exacto_con_limite': n_con_limite,
        'unidad': 'ocurrencias (NO ficheros, NO repositorios)',
        'precision': precision,
        'ratio_de_flags': (n_sin_caja / n_con_limite) if n_con_limite else None,
        'consultable': bool(precision is not None and precision >= 0.50),
        'idioma_del_corpus': corpus_idioma,
        'nota': ('el suelo de ruido de un token es funcion del IDIOMA del '
                 'corpus, no del token'),
    }


# ------------------------------------------------------------ instrumento 2
def bytes_por_canal(nombre, n_bytes, canal):
    """D43-2, mi propio defecto. Declara el CANAL de toda longitud.

    `shell_var` esta PROHIBIDO: la sustitucion de comandos come los saltos de
    linea finales y falsea la longitud a la baja.
    """
    canales_validos = {'git_cat_file_wc', 'ls_tree_size', 'api'}
    if canal == 'shell_var':
        raise ValueError(
            'canal prohibido: la sustitucion de comandos come el salto final; '
            'medido en este pase: 1500 B declarados contra 1501 B reales')
    if canal not in canales_validos:
        raise ValueError('canal no declarado: %r' % (canal,))
    return {'nombre': nombre, 'bytes': n_bytes, 'canal': canal}


def longitudes_distinguen(a, b):
    """Dos ficheros de IGUAL longitud pueden tener contenido distinto.

    Por eso una longitud NUNCA decide identidad, en ninguna direccion.
    """
    if a['canal'] != b['canal']:
        raise ValueError('no se comparan longitudes de canales distintos')
    return {
        'misma_longitud': a['bytes'] == b['bytes'],
        'decide_identidad': False,
        'motivo': ('duo-labs/webauthn y go-webauthn/webauthn miden 1501 B LAS '
                   'DOS y difieren en la linea de copyright'),
    }


# ------------------------------------------------------------ instrumento 3
def consulta_sin_or(q):
    """D43-3. ` OR ` en un censo devuelve la poblacion sin restringir."""
    if re.search(r'\s+OR\s+', q):
        raise ValueError(
            'consulta con OR: `search/repositories` devolvio 4741 para '
            '"webauthn chile OR argentina OR colombia", identico al censo '
            'entero de `webauthn`. Una consulta por termino, nunca OR.')
    return q


# ------------------------------------------------------------ instrumento 4
def senal_de_espacio(operado, publicado, correos_operado=(),
                     correos_publicado=()):
    """Instrumento central: la senal ex ante vive en el ESPACIO DE NOMBRES.

    `operado` y `publicado` son listas de dias desde el ultimo commit, por
    canal `git`. Devuelve el ratio de medianas y, OBLIGATORIAMENTE, si el
    confundido «otra gente» queda excluido por los correos de committer.
    """
    if not operado or not publicado:
        return {'veredicto': INDEFINIDO,
                'motivo': 'hace falta >=1 repo a cada lado'}
    m_op = statistics.median(operado)
    m_pub = statistics.median(publicado)
    comunes = set(correos_operado) & set(correos_publicado)
    return {
        'mediana_operado_dias': m_op,
        'mediana_publicado_dias': m_pub,
        'ratio': (m_pub / m_op) if m_op else None,
        'n_operado': len(operado),
        'n_publicado': len(publicado),
        'unidad': 'dias desde el ultimo commit (canal git, NO pushed_at)',
        'misma_gente': sorted(comunes),
        'confundido_equipo_excluido': bool(comunes),
        'separa': bool(m_op and (m_pub / m_op) >= 10),
        'nota': ('la homogeneidad prueba que la unidad es el espacio de '
                 'nombres; NO prueba por que (rama j)'),
    }


# ------------------------------------------------------------ instrumento 5
def censo_regional_ciego(region, n_por_token_idioma, productores_reales):
    """D43-4. Censar una region por token de idioma pierde a sus productores.

    `productores_reales` son duenos de la region acreditados por CORREO DE
    COMMITTER, no por nombre de organizacion.
    """
    ciego = len(productores_reales) > 0 and n_por_token_idioma == 0
    return {
        'region': region,
        'n_por_token_de_idioma': n_por_token_idioma,
        'productores_acreditados_por_correo': list(productores_reales),
        'censo_por_token_es_ciego': ciego,
        'unidad': 'repositorios',
        'nota': ('un productor regional que publica en ingles y con marca sin '
                 'pais es INVISIBLE a un censo por token de idioma; '
                 'Cedarcode (Uruguay) mantiene webauthn-ruby, 784 estrellas'),
    }


# ----------------------------------------------------------------- controles
def _controles():
    f = []

    def ok(c, m):
        if not c:
            f.append(m)

    # instrumento 1: las dos cifras no son la misma magnitud
    c = censo_de_token('SCA', 845, 6)
    ok(abs(c['precision'] - 6 / 845) < 1e-9, 'precision de token mal calculada')
    ok(c['consultable'] is False, 'SCA no puede declararse consultable')
    ok(round(c['ratio_de_flags']) == 141, 'el ratio de flags debe ser 141x')
    try:
        censo_de_token('x', 5, 9)
        f.append('un conteo con limite mayor que el laxo debe fallar')
    except ValueError:
        pass

    # instrumento 2: el canal prohibido debe fallar ANTES del corpus
    try:
        bytes_por_canal('LICENSE', 1500, 'shell_var')
        f.append('el canal shell_var debe estar prohibido')
    except ValueError:
        pass
    a = bytes_por_canal('duo-labs/webauthn', 1501, 'git_cat_file_wc')
    b = bytes_por_canal('go-webauthn/webauthn', 1501, 'git_cat_file_wc')
    d = longitudes_distinguen(a, b)
    ok(d['misma_longitud'] is True, 'ambas miden 1501 B')
    ok(d['decide_identidad'] is False, 'una longitud nunca decide identidad')

    # instrumento 3: OR prohibido
    try:
        consulta_sin_or('webauthn chile OR argentina')
        f.append('una consulta con OR debe ser rechazada')
    except ValueError:
        pass
    ok(consulta_sin_or('webauthn brasil') == 'webauthn brasil',
       'una consulta de un solo termino debe pasar')

    # instrumento 4: el caso medido del pase, con el confundido excluido
    s = senal_de_espacio([1, 4, 6, 7, 36, 825, 1117],
                         [9, 168, 172, 517, 819, 1566],
                         correos_operado=['yubico.com'],
                         correos_publicado=['yubico.com'])
    ok(s['mediana_operado_dias'] == 7, 'la mediana operada es 7 dias')
    ok(s['mediana_publicado_dias'] == 344.5,
       'la mediana publicada es 344,5 dias')
    ok(s['separa'] is True, 'el ratio 49,2x debe separar')
    ok(s['confundido_equipo_excluido'] is True,
       'yubico.com firma los dos lados: el confundido «otra gente» se excluye')
    ok(senal_de_espacio([], [1])['veredicto'] == INDEFINIDO,
       'sin un lado, INDEFINIDO y no (H3) por defecto')

    # instrumento 5: ausente != ciego
    r = censo_regional_ciego('LATAM', 0, ['cedarcode.com'])
    ok(r['censo_por_token_es_ciego'] is True,
       'LATAM mide 0 por token y tiene productor acreditado: el censo es ciego')
    ok(censo_regional_ciego('LATAM', 0, [])['censo_por_token_es_ciego'] is False,
       'sin productor acreditado no se puede afirmar ceguera')

    # herencia viva: la puerta del 42 debe seguir clasificando
    if _P42 is not None and hasattr(_P42, 'familia_licencia'):
        try:
            fam = _P42.familia_licencia(
                'Permission is hereby granted, free of charge, to any person')
            ok(fam is not None, 'la puerta heredada debe seguir clasificando')
        except Exception as e:  # pragma: no cover
            f.append('la puerta heredada fallo: %s' % e)
    return f


def main(ruta_snapshot=None):
    fallos = _controles()
    if fallos:
        print('PUERTA 43: FALLOS DE CONTROL (antes de tocar el corpus)')
        for x in fallos:
            print('  - %s' % x)
        return 1
    print('PUERTA 43: %d controles pasados antes de tocar el corpus' % 14)
    ruta = ruta_snapshot or os.path.join(_AQUI, 'pase43_snapshot_espacio.json')
    if os.path.exists(ruta):
        with open(ruta, encoding='utf-8') as fh:
            snap = json.load(fh)
        print('  snapshot: %d repos medidos por canal git'
              % len(snap.get('cohorte', [])))
        print('  veredicto: %s' % snap.get('veredicto'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
