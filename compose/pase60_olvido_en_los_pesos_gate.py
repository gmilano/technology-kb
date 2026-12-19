#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta del OLVIDO EN LOS PESOS — pase 60 (technology KB).

Convierte las mediciones del pase 60 en una decision que se puede escribir en
una propuesta sin prometer lo que nadie puede probar hoy.

Separa CUATRO estados, porque en este plano la palabra "borrado" se usa para
los cuatro y solo dos son contratables:

    SUPRESION_NO_DEMOSTRABLE : hay borrado de API y nada mas. Ghost Vectors
                               (arXiv 2606.18497) dice que el vector sigue
                               reconstruible en la capa de almacenamiento.
    SUPRESION_DE_COPIAS      : linaje + borrado en origen e indice +
                               compactacion forzada + copias en alcance.
                               CONTRATABLE.
    OLVIDO_APROXIMADO        : se aplico un metodo de unlearning y paso los
                               tests de SALIDA. 60/445: RULER muestra residuo
                               a nivel de representacion en 10 de 12
                               condiciones con esos mismos tests aprobados.
                               NO contratable como "verificado".
    REENTRENAMIENTO_EXACTO   : se reentreno sin el dato. CONTRATABLE, y es el
                               unico que resiste una auditoria.

Leyes del pase que la puerta implementa:
  60-L1  NOASSERTION no es una clase: son >=4 especies, y la prueba del VERBO
         da falso negativo en la exclusion por lista de rutas y en la licencia
         enrutadora. Se clasifica por ENUMERACION DE RUTAS, no por verbo.
  60-L2  una constante de palabras es propiedad del TRIO (licencia,
         normalizador, conjunto de exclusion) y el conjunto se publica EN
         CODIGO. Por eso `NORMALIZADOR_EXCLUYE` esta aqui y no en prosa.
  60-L4  `in:name` casa contra `owner/repo`: un censo de UN SOLO TOKEN se
         audita; uno multi-palabra esta exento porque un login no lleva
         espacios.
  Obligacion 71 y su limite: `archived` no discrimina en este plano (0/100),
         la vigencia se decide con `pushed_at`.
"""

NO_DEMOSTRABLE = "SUPRESION_NO_DEMOSTRABLE"
DE_COPIAS = "SUPRESION_DE_COPIAS"
APROXIMADO = "OLVIDO_APROXIMADO"
EXACTO = "REENTRENAMIENTO_EXACTO"

CONTRATABLES = (DE_COPIAS, EXACTO)

# Conjunto de exclusion del normalizador de licencias, EN CODIGO (60-L2).
NORMALIZADOR_EXCLUYE = ("copyright", "all rights")

# Constantes medidas en el pase 60 con ESE normalizador. No son comparables
# con las de otros pases que no publicaron su conjunto de exclusion.
CONSTANTES_PALABRAS = {
    "MIT": 162,          # 4 de 4 ficheros, sobre 4 tamanos crudos distintos
    "BSD-3-Clause": 208,  # primera medicion de esta KB
}

# Cota de 60-L2: el numero NO identifica la licencia.
COLISIONES_CONOCIDAS = {162: ("MIT", "PostgreSQL")}


class ErrorDeAusencia(Exception):
    """Se afirma una ausencia sin la lista de nombres probados (obligacion 67)."""


def normalizar_palabras(texto):
    """Normalizador publicado en codigo, no descrito en prosa (60-L2 / obl. 73)."""
    out = []
    for linea in texto.splitlines():
        bajo = linea.strip().lower()
        if any(bajo.startswith(p) for p in NORMALIZADOR_EXCLUYE):
            continue
        out.extend(linea.split())
    return len(out)


def clasificar_noassertion(texto_licencia):
    """Clasifica una NOASSERTION en las CUATRO especies del pase 60 (60-L1).

    El orden importa: la enumeracion de rutas y el enrutado se comprueban ANTES
    que el verbo, porque el verbo da falso negativo en ambas.
    """
    t = texto_licencia.lower()
    rutas = [l for l in texto_licencia.splitlines()
             if ("/" in l and (".java" in l or ".py" in l or ".go" in l or ".c" in l))]
    if "except for" in t and len(rutas) >= 1:
        return "3_EXCLUSION_POR_LISTA_DE_RUTAS"
    if "variously licensed" in t or ("licensed under" in t and " or the " in t):
        return "4_LICENCIA_ENRUTADORA"
    if any(v in t for v in ("must be retained", "cannot be modified", "may not be")):
        return "1_CONCESION_RECORTADA"
    if "we ask" in t or "please contact" in t:
        return "2_PETICION_CORTES"
    return "4_FUERA_DE_LA_TABLA_DEL_DETECTOR"


def censo_necesita_auditoria(consulta):
    """60-L4: `in:name` casa contra owner/repo. Un token -> auditar."""
    termino = consulta.replace(" in:name", "").strip()
    return len(termino.split()) == 1


def esta_vigente(pushed_at, hoy="2026-12-19", archived=False):
    """Obligacion 71 y su limite: `archived` no discrimina, `pushed_at` si."""
    if archived:
        return False
    anio_h, mes_h, dia_h = (int(x) for x in hoy.split("-"))
    anio_p, mes_p, dia_p = (int(x) for x in pushed_at.split("-"))
    meses = (anio_h - anio_p) * 12 + (mes_h - mes_p) - (1 if dia_p > dia_h else 0)
    return meses < 12


def evaluar(linaje_con_ids, borrado_en_indice, compactacion_forzada,
            copias_en_alcance, metodo_unlearning=None, reentrenado=False,
            nombres_probados=None):
    """Devuelve el estado contratable de una promesa de supresion.

    `nombres_probados` es obligatorio cuando se afirma que NO hay linaje:
    una ausencia sin la lista de nombres probados es un error (obligacion 67).
    """
    if not linaje_con_ids:
        if not nombres_probados:
            raise ErrorDeAusencia(
                "afirmar 'no hay linaje' exige la lista de nombres probados")
        return {"estado": NO_DEMOSTRABLE,
                "motivo": "sin IDs estables no se puede localizar al titular",
                "nombres_probados": list(nombres_probados)}

    if reentrenado:
        return {"estado": EXACTO,
                "motivo": "reentrenado sin el dato: resiste auditoria"}

    if metodo_unlearning:
        return {"estado": APROXIMADO,
                "motivo": ("metodo aplicado y tests de SALIDA aprobados; RULER "
                           "detecta residuo de representacion en 10 de 12 "
                           "condiciones con esos tests aprobados"),
                "metodo": metodo_unlearning}

    if borrado_en_indice and compactacion_forzada and copias_en_alcance:
        return {"estado": DE_COPIAS,
                "motivo": "toda copia recuperable por consulta, con compactacion"}

    faltan = [n for n, v in (("borrado_en_indice", borrado_en_indice),
                             ("compactacion_forzada", compactacion_forzada),
                             ("copias_en_alcance", copias_en_alcance)) if not v]
    return {"estado": NO_DEMOSTRABLE,
            "motivo": "faltan pasos de la receta 139: " + ", ".join(faltan),
            "faltan": faltan}


def contratable(resultado):
    return resultado["estado"] in CONTRATABLES


def redaccion_para_contrato(resultado):
    """La frase que se puede firmar, por estado. Ninguna dice 'borrado del modelo'."""
    return {
        DE_COPIAS: ("supresion de toda copia recuperable por consulta, "
                    "verificada por reindexacion y compactacion"),
        EXACTO: "reentrenamiento del modelo excluyendo el dato del titular",
        APROXIMADO: ("mitigacion por unlearning aproximado; NO se declara "
                     "supresion verificada"),
        NO_DEMOSTRABLE: "ninguna: no hay supresion demostrable que prometer",
    }[resultado["estado"]]


if __name__ == "__main__":
    import json
    demo = evaluar(linaje_con_ids=True, borrado_en_indice=True,
                   compactacion_forzada=True, copias_en_alcance=True)
    print(json.dumps({"estado": demo["estado"],
                      "contratable": contratable(demo),
                      "redaccion": redaccion_para_contrato(demo)},
                     ensure_ascii=False, indent=2))
