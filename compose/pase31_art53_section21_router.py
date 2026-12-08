#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pase31_art53_section21_router.py  --  KB technology, pase 31 (2026-12-08)

El comprobador del plano del RESUMEN PUBLICO DEL CONTENIDO DE ENTRENAMIENTO.

Dos deberes vivos y simultaneos sobre el MISMO hecho (que datos vieron el modelo):
  * UE  : AI Act art. 53(1)(d), plantilla obligatoria de la Oficina de IA
          (plantilla 2025-07-24; exigible desde 2025-08-02; poderes de
          ejecucion de la Comision desde 2026-08-02).
  * EEUU: California AB 2013, 12 items estatutarios, en vigor 2026-01-01.

Implementa TRES predicados que las fuentes dan de forma NUMERICA o CONJUNTIVA,
y por tanto son ejecutables -- no opinables:

  (1) El test de "publicly available" de la Seccion 2.1: TRES condiciones
      CONJUNTIVAS. Si falla alguna, el dataset NO va en 2.1 y hay que
      enrutarlo a la seccion que le toca. Mal enrutado = campo vacio donde
      el auditor mira.
  (2) El umbral del 3 %: un dataset es "large" (hay que NOMBRARLO exacto)
      si es >= 3 % de los datos de entrenamiento de esa modalidad DESPUES
      del preprocesado. Por debajo: descripcion general.
  (3) El solape UE <-> AB 2013: 6 de los 12 items de California ya los
      cubre la plantilla europea; los otros 6 NO tienen contrapartida.

Tres valores de verdad, como la Receta 52 del pase 30: CONFORME /
NO_CONFORME / NO_APLICABLE. Un comprobador de dos valores MIENTE: declara
incumplimiento donde no hay deber.

Sin dependencias. Ejecutar:  python3 -I compose/pase31_art53_section21_router.py
"""

from __future__ import annotations
import sys

CONFORME, NO_CONFORME, NO_APLICABLE = "CONFORME", "NO_CONFORME", "NO_APLICABLE"

# ---------------------------------------------------------------- (1) router

# Las tres condiciones conjuntivas de "publicly available" (Seccion 2.1),
# tal como las enuncia la fuente del plano (AIAL, 2026-08-31).
COND_2_1 = ("compilado_por_tercero", "gratuito", "descargable")

# Destino cuando NO es "publicly available".
RUTA = {
    "licenciado_de_tercero": "2.2 (datasets privados / licenciados)",
    "creado_por_el_proveedor": "2.3-2.6 (segun contenido: scraping, usuario, sintetico, otro)",
    "solo_por_correspondencia": "2.3-2.6 (mismo destino que el creado por el proveedor)",
}


def enruta(ds: dict) -> tuple[str, str]:
    """Devuelve (seccion, motivo). NO decide conformidad: decide DONDE va."""
    fallos = [c for c in COND_2_1 if not ds.get(c, False)]
    if not fallos:
        return "2.1", "cumple las tres condiciones de 'publicly available'"
    origen = ds.get("origen")
    if origen in RUTA:
        return RUTA[origen], "falla: " + ", ".join(fallos)
    return "INDETERMINADA", (
        "falla: " + ", ".join(fallos) + "; y 'origen' no permite enrutarlo"
    )


# -------------------------------------------------------------- (2) umbral 3%

UMBRAL_LARGE = 0.03  # 3 % de la modalidad, DESPUES del preprocesado


def exige_nombre_exacto(share_post: float) -> bool:
    return share_post >= UMBRAL_LARGE


def evalua_dataset(ds: dict) -> dict:
    seccion, motivo = enruta(ds)
    share = ds.get("share_post_preproceso")
    out = {"nombre": ds["nombre"], "seccion": seccion, "motivo": motivo}

    if share is None:
        out["umbral"] = NO_APLICABLE
        out["detalle"] = "no se declaro la cuota; el umbral no es evaluable"
        return out

    debe_nombrar = exige_nombre_exacto(share)
    out["es_large"] = debe_nombrar
    if not debe_nombrar:
        out["umbral"] = NO_APLICABLE
        out["detalle"] = (
            f"{share:.1%} < 3 % -> basta descripcion general, no se exige nombre exacto"
        )
        return out

    tiene_id = bool(ds.get("nombre_exacto")) and (
        bool(ds.get("enlace")) or bool(ds.get("fechas_coleccion"))
    )
    out["umbral"] = CONFORME if tiene_id else NO_CONFORME
    out["detalle"] = (
        f"{share:.1%} >= 3 % -> exige nombre exacto + (enlace o fechas de coleccion); "
        + ("presentes" if tiene_id else "AUSENTES")
    )
    return out


# ------------------------------------------------- (3) solape UE <-> AB 2013

# 12 items de AB 2013. True = ya lo pide la plantilla europea.
AB2013_ITEMS = {
    1: ("fuentes / propietarios de los datasets", True),
    2: ("numero de puntos de datos (orden de magnitud)", True),
    3: ("estado de licenciamiento / propiedad", True),
    4: ("periodo temporal de recoleccion", True),
    5: ("uso de datos sinteticos", True),
    6: ("descripcion de los datasets", True),
    7: ("proposito previsto del dataset", False),
    8: ("estado de propiedad intelectual", False),
    9: ("uso de informacion personal", False),
    10: ("'aggregate consumer information' (CCPA)", False),
    11: ("limpieza / procesado / modificacion de datos", False),
    12: ("fecha de primer uso en el desarrollo", False),
}


def matriz_solape() -> dict:
    cubiertos = [k for k, (_, ue) in AB2013_ITEMS.items() if ue]
    propios = [k for k, (_, ue) in AB2013_ITEMS.items() if not ue]
    return {"total": len(AB2013_ITEMS), "cubiertos_por_ue": cubiertos, "solo_ab2013": propios}


# ------------------------------------------------------------------- censo

# Censo de la Oficina/auditoria independiente al dia de ejecucion (2026-08-07,
# dia de ejecucion del deber = 2026-08-02). Fuente: AIAL, repo propio.
CENSO = {"encontrados": 39, "evaluados": 38, "ausentes_estimados": 20}


def aritmetica_censo(c: dict) -> dict:
    universo = c["encontrados"] + c["ausentes_estimados"]
    sin_evaluar = c["encontrados"] - c["evaluados"]
    return {
        "universo_en_alcance": universo,
        "tasa_de_EXISTENCIA": c["encontrados"] / universo,
        "resumenes_hallados_pero_SIN_EVALUAR": sin_evaluar,
    }


# ------------------------------------------------------------------- casos

CASOS = [
    # El caso cardinal: Common Crawl declarado sin version ni dominios.
    dict(nombre="Common Crawl (sin snapshot declarado)", compilado_por_tercero=True,
         gratuito=True, descargable=True, share_post_preproceso=0.60,
         nombre_exacto=True, enlace=True, fechas_coleccion=False),
    # Dataset grande sin identificacion: el defecto que la auditoria halla en Phi-4.
    dict(nombre="lista de datasets grandes ausente (patron Phi-4)", compilado_por_tercero=True,
         gratuito=True, descargable=True, share_post_preproceso=0.10,
         nombre_exacto=False, enlace=False, fechas_coleccion=False),
    # Por debajo del umbral: NO es incumplimiento. Un comprobador de dos valores falla aqui.
    dict(nombre="dataset pequeno de nicho (1,2 %)", compilado_por_tercero=True,
         gratuito=True, descargable=True, share_post_preproceso=0.012,
         nombre_exacto=False, enlace=False, fechas_coleccion=False),
    # Licenciado: NO va en 2.1 aunque este bien documentado.
    dict(nombre="corpus editorial licenciado", compilado_por_tercero=True,
         gratuito=False, descargable=False, origen="licenciado_de_tercero",
         share_post_preproceso=0.08, nombre_exacto=True, enlace=False,
         fechas_coleccion=True),
    # Creado por el proveedor y PUBLICADO despues: la trampa de enrutado de la fuente.
    dict(nombre="dataset propio publicado luego", compilado_por_tercero=False,
         gratuito=True, descargable=True, origen="creado_por_el_proveedor",
         share_post_preproceso=0.05, nombre_exacto=True, enlace=True,
         fechas_coleccion=True),
    # Solo por correspondencia con el autor: no es "readily downloadable".
    dict(nombre="dataset solo por correspondencia", compilado_por_tercero=True,
         gratuito=True, descargable=False, origen="solo_por_correspondencia",
         share_post_preproceso=0.04, nombre_exacto=True, enlace=False,
         fechas_coleccion=True),
    # Cuota no declarada: NO_APLICABLE, no NO_CONFORME.
    dict(nombre="dataset sin cuota declarada", compilado_por_tercero=True,
         gratuito=True, descargable=True, nombre_exacto=True, enlace=True),
    # Falla una condicion y no hay 'origen': INDETERMINADA, y hay que decirlo.
    dict(nombre="dataset de pago sin origen declarado", compilado_por_tercero=True,
         gratuito=False, descargable=True, share_post_preproceso=0.20,
         nombre_exacto=True, enlace=True),
]


def main() -> int:
    print("=" * 78)
    print("PASE 31 - art. 53(1)(d) AI Act + California AB 2013: router 2.1 + umbral 3 %")
    print("=" * 78)

    print("\n--- (1)+(2) Enrutado de seccion y umbral del 3 % ---")
    conteo = {CONFORME: 0, NO_CONFORME: 0, NO_APLICABLE: 0}
    fuera_de_2_1 = 0
    for ds in CASOS:
        r = evalua_dataset(ds)
        conteo[r["umbral"]] += 1
        if r["seccion"] != "2.1":
            fuera_de_2_1 += 1
        print(f"  [{r['umbral']:<12}] {r['nombre']}")
        print(f"       seccion -> {r['seccion']}  ({r['motivo']})")
        print(f"       umbral  -> {r['detalle']}")

    print(f"\n  casos={len(CASOS)}  {conteo}")
    print(f"  casos que NO pertenecen a la Seccion 2.1: {fuera_de_2_1} de {len(CASOS)}")

    print("\n--- (3) Solape UE <-> California AB 2013 ---")
    m = matriz_solape()
    print(f"  items de AB 2013: {m['total']}")
    print(f"  ya cubiertos por la plantilla UE: {len(m['cubiertos_por_ue'])} -> {m['cubiertos_por_ue']}")
    print(f"  SIN contrapartida europea:        {len(m['solo_ab2013'])} -> {m['solo_ab2013']}")
    for k in m["solo_ab2013"]:
        print(f"       item {k:>2}: {AB2013_ITEMS[k][0]}")
    pct = len(m["cubiertos_por_ue"]) / m["total"]
    print(f"  => un manifiesto UE cubre {pct:.1%} de AB 2013; el resto es trabajo NUEVO.")

    print("\n--- (4) Aritmetica del censo de cumplimiento (2026-08-07) ---")
    a = aritmetica_censo(CENSO)
    print(f"  hallados={CENSO['encontrados']}  evaluados={CENSO['evaluados']}  "
          f"ausentes_estimados={CENSO['ausentes_estimados']}")
    print(f"  universo en alcance            = {a['universo_en_alcance']}")
    print(f"  tasa de EXISTENCIA del resumen = {a['tasa_de_EXISTENCIA']:.1%}"
          "   (existencia, NO calidad)")
    print(f"  hallados pero SIN EVALUAR      = {a['resumenes_hallados_pero_SIN_EVALUAR']}")
    if a["resumenes_hallados_pero_SIN_EVALUAR"] > 0:
        print("  !! ITEM ABIERTO: la fuente no dice CUAL resumen quedo sin evaluar.")
        print("     Es el item mas barato y citable del plano: resolverlo en la lista publica.")

    # Invariantes. Si alguna falla, el modelo del deber esta mal, no el dato.
    print("\n--- (5) Invariantes ---")
    fallos = 0
    inv = [
        ("el umbral es exactamente 3 %", UMBRAL_LARGE == 0.03),
        ("2,9 % NO exige nombre exacto", not exige_nombre_exacto(0.029)),
        ("3,0 % SI exige nombre exacto", exige_nombre_exacto(0.030)),
        ("'publicly available' es conjuntivo de 3", len(COND_2_1) == 3),
        ("AB 2013 tiene 12 items", len(AB2013_ITEMS) == 12),
        ("6 de los 12 los cubre la UE", len(m["cubiertos_por_ue"]) == 6),
        ("6 de los 12 NO los cubre la UE", len(m["solo_ab2013"]) == 6),
        ("hay al menos un NO_APLICABLE (3 valores son necesarios)", conteo[NO_APLICABLE] > 0),
        ("hay al menos un NO_CONFORME", conteo[NO_CONFORME] > 0),
        ("ningun caso quedo sin clasificar", sum(conteo.values()) == len(CASOS)),
    ]
    for nombre, ok in inv:
        print(f"  [{'OK ' if ok else 'FAIL'}] {nombre}")
        if not ok:
            fallos += 1

    print("\n" + "=" * 78)
    print(f"RESULTADO: {len(inv) - fallos}/{len(inv)} invariantes OK, {fallos} fallos")
    print("=" * 78)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
