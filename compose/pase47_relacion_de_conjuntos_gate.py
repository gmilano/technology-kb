#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta del pase 47 (`technology`) — LA RELACION DE CONJUNTOS DECIDE EL SIGNO DEL ERROR.

Responde como CODIGO la nominacion §328: «cuando un instrumento falla siempre en el mismo
sentido, ¿es eso una propiedad del instrumento o de lo medido?».

RESPUESTA MEDIDA EN ESTE PASE (ver intel/trends.md §329): ni (H1) ni (H2) ni (H3). El signo
no es del instrumento como artefacto ni de la magnitud: es de la RELACION DE CONJUNTOS entre
la REGLA del instrumento y la verdad que sustituye.

    regla ⊆ verdad  (SUBCONJUNTO)      -> el error es SIEMPRE NEGATIVO  (infravalora)
    regla ⊇ verdad  (SUPERCONJUNTO)    -> el error es SIEMPRE POSITIVO  (sobrevalora)
    solapamiento PARCIAL               -> NO HAY SIGNO ESTABLE: yerra en AMBOS sentidos

Y esto se lee EN LA REGLA, ANTES DE MEDIR NADA. Es lo que un cliente pregunta: «cuando su
medicion se equivoque, ¿sera a mi favor o en mi contra?».

NO se reescriben las puertas heredadas (pases 31, 35-46). Esta anade tres comprobaciones:
  (1) clasificar la regla de un instrumento y PREDECIR el signo antes de medirlo;
  (2) clasificar una licencia por PRECEDENCIA DE CLAUSULA **con limite de palabra** — el
      pase 47 midio `grep -oiE '(MIT|Apache|...)'` devolviendo «mit» dentro de «perMITido»
      sobre un fichero GPL-2.0, que es el error de signo POSITIVO mas caro posible;
  (3) toda afirmacion de ausencia con denominador, unidad, fraccion ciega Y SIGNO DEL ERROR.

Cero dependencias. Cero red. No ejecuta codigo de terceros. Solo lee bytes.
"""
from __future__ import annotations
import re
import unicodedata
from dataclasses import dataclass
from typing import Literal, Optional

Relacion = Literal["SUBCONJUNTO", "SUPERCONJUNTO", "PARCIAL"]
Signo = Literal["NEGATIVO", "POSITIVO", "SIN SIGNO ESTABLE"]

SIGNO_POR_RELACION: dict[Relacion, Signo] = {
    "SUBCONJUNTO": "NEGATIVO",
    "SUPERCONJUNTO": "POSITIVO",
    "PARCIAL": "SIN SIGNO ESTABLE",
}


@dataclass(frozen=True)
class Instrumento:
    """Un instrumento es una REGLA que sustituye a una verdad. Nada mas."""
    nombre: str
    sustituye_a: str
    relacion: Relacion
    motivo: str

    @property
    def signo_predicho(self) -> Signo:
        return SIGNO_POR_RELACION[self.relacion]


def signo_medido(valor_instrumento: float, valor_verdad: float) -> Signo:
    """Signo del error de UNA medicion. CERO no es un signo: es ausencia de error."""
    d = valor_instrumento - valor_verdad
    if d < 0:
        return "NEGATIVO"
    if d > 0:
        return "POSITIVO"
    return "SIN SIGNO ESTABLE"  # cero: compatible con cualquier prediccion


def contradice_la_prediccion(inst: Instrumento, medidos: list[Signo]) -> bool:
    """
    Un instrumento REFUTA su relacion declarada solo si aparece el signo CONTRARIO.
    Un cero NO refuta (obligacion del pase 47: «nunca el sentido contrario, a veces cero»).
    Un instrumento PARCIAL se refuta al reves: si NUNCA cambia de signo, no era parcial.
    """
    reales = [s for s in medidos if s != "SIN SIGNO ESTABLE"]
    if inst.relacion == "SUBCONJUNTO":
        return any(s == "POSITIVO" for s in reales)
    if inst.relacion == "SUPERCONJUNTO":
        return any(s == "NEGATIVO" for s in reales)
    return len(set(reales)) <= 1 and len(reales) >= 2


# ---------------------------------------------------------------------------
# (2) Licencia por PRECEDENCIA DE CLAUSULA, con LIMITE DE PALABRA
# ---------------------------------------------------------------------------
# Heredado de `travel` 73: clasificar por alternacion de NOMBRES esta roto, porque el texto
# canonico de BSD-3 contiene «All rights reserved.» y no contiene «BSD».
# NUEVO en el pase 47: ademas de la precedencia, hace falta LIMITE DE PALABRA. Medido:
# `grep -m1 -oiE '(MIT|Apache|...)'` sobre el LICENSE de `o-ran-sc/sim-ns3-o-ran-e2`
# devuelve «mit» —dentro de «permitted»— sobre un fichero que es GPL-2.0 entero.
GREP_ROTO = re.compile(r"(MIT|Apache|BSD|GPL|Creative Commons|EUPL|All rights reserved)", re.I)

_CONCESION_MIT = "permission is hereby granted, free of charge"
_CONCESION_BSD = "redistribution and use in source and binary forms"


def familia_licencia(texto: str) -> str:
    """
    Clasifica por la CLAUSULA DE CONCESION, en orden de precedencia, nunca por el titulo.
    Casos que esta funcion debe acertar y la alternacion falla:
      - MIT sin linea de titulo (visto en `travel`: la cadena «MIT License» no aparece).
      - BSD-3 sin la cadena «BSD» pero con «All rights reserved.».
      - GPL-2.0 que contiene «permitted» (la subcadena «mit»).
      - El FORMULARIO CORTO de Apache-2.0 (1.348-1.638 B), que concede de verdad y que
        GitHub etiqueta `None`/`NOASSERTION` por no casar con la plantilla completa.
    """
    t = unicodedata.normalize("NFKC", texto)
    bajo = t.lower()

    # Apache primero: su formulario corto NO dice «Apache License / Version 2.0» en dos
    # lineas, dice «licensed under the Apache License, Version 2.0».
    if "apache license" in bajo and "version 2.0" in bajo:
        return "Apache-2.0"
    if _CONCESION_MIT in bajo:
        return "MIT"
    if _CONCESION_BSD in bajo:
        marcas = bajo.count("endorse") + bajo.count("neither the name")
        return "BSD-3-Clause" if marcas else "BSD-2-Clause"
    if "gnu general public license" in bajo:
        if re.search(r"version\s+2", bajo):
            return "GPL-2.0"
        if re.search(r"version\s+3", bajo):
            return "GPL-3.0"
        return "GPL (version no determinada)"
    if "creative commons" in bajo:
        return "CC-BY-4.0" if "attribution 4.0" in bajo else "CC (variante no determinada)"
    if "european union public licence" in bajo:
        return "EUPL-1.2"
    # La reserva SOLO se mira en AUSENCIA de concesion (precedencia de clausula).
    if "all rights reserved" in bajo:
        return "RESERVA SIN CONCESION (revisar a mano, NO publicar como propietaria)"
    return "SIN-CLASIFICAR"


def apache_es_formulario_corto(texto: str, n_bytes: int) -> bool:
    """El formulario corto concede igual que el largo. No es «licencia poco clara»."""
    return (
        familia_licencia(texto) == "Apache-2.0"
        and n_bytes < 5_000
        and "terms and conditions for use, reproduction" not in texto.lower()
    )


# ---------------------------------------------------------------------------
# (3) Afirmaciones de ausencia: denominador + unidad + fraccion ciega + SIGNO
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Ausencia:
    afirmacion: str
    numerador: int
    denominador: int
    unidad: str
    fraccion_ciega_pct: float
    signo_del_error: Signo
    edad_de_los_miembros: Optional[list[str]] = None  # obligacion 40

    def valida(self) -> tuple[bool, list[str]]:
        fallos: list[str] = []
        if self.denominador <= 0:
            fallos.append("denominador ausente o no positivo")
        if not self.unidad:
            fallos.append("unidad no declarada")
        if self.unidad.lower() in {"cosas", "elementos", "items", ""}:
            fallos.append(f"unidad no conmensurable: {self.unidad!r}")
        if not 0.0 <= self.fraccion_ciega_pct <= 100.0:
            fallos.append("fraccion ciega fuera de rango")
        if self.signo_del_error not in SIGNO_POR_RELACION.values():
            fallos.append("signo del error no declarado")
        # obligacion 40: un cero regional se publica con la EDAD de sus miembros
        if self.numerador == 0 and self.edad_de_los_miembros is None:
            fallos.append("cero publicado sin la edad de sus miembros (obligacion 40)")
        return (not fallos), fallos


def razon_entre_censos(a: int, unidad_a: str, b: int, unidad_b: str) -> str:
    """Ninguna razon entre dos censos sin la unidad de CADA UNO (heredado de `travel` 73)."""
    if unidad_a != unidad_b:
        return (
            f"{a} {unidad_a} vs. {b} {unidad_b} — "
            f"UNIDADES NO CONMENSURABLES: la razon {a / b if b else float('nan'):.1f}x "
            f"NO se publica como factor de escala"
        )
    return f"{a / b if b else float('nan'):.1f}x ({unidad_a})"


# ---------------------------------------------------------------------------
# Los siete instrumentos medidos en el pase 47 (mas el octavo, que es MIO)
# ---------------------------------------------------------------------------
INSTRUMENTOS_PASE47 = [
    Instrumento("I1 --depth=1", "historia completa (commits)", "SUBCONJUNTO",
                "un clon superficial es literalmente un subconjunto de los commits"),
    Instrumento("I2 cabeza de N", "poblacion exhausta (repos)", "SUBCONJUNTO",
                "una cabeza ordenada es un subconjunto de la poblacion"),
    Instrumento("I3 censo de NOMBRE", "contenido real (repos)", "SUBCONJUNTO",
                "el nombre solo ve lo que se nombro; no ve el fichero"),
    Instrumento("I4 pushed_at", "ultimo commit real (fecha)", "SUPERCONJUNTO",
                "pushed_at se mueve con CUALQUIER actualizacion de ref, no solo commits"),
    Instrumento("I5 etiqueta de licencia", "licencia por bytes (repos)", "SUBCONJUNTO",
                "solo reconoce lo que casa con la plantilla completa: subconjunto de concesiones"),
    Instrumento("I6 estrellas", "actividad (commits)", "PARCIAL",
                "popularidad y trabajo no comparten causa: se solapan en parte"),
    Instrumento("I7 grep por alternacion", "familia real (repos)", "PARCIAL",
                "sin limite de palabra casa de mas (mit en permitted) y de menos (MIT sin titulo)"),
    Instrumento("I8 patron de ceguera propio", "fraccion ciega real (commits)", "SUBCONJUNTO",
                "una cadena exacta es un subconjunto de los mecanismos de ceguera: D47-1"),
]


def autocomprobacion() -> None:
    """Controles que se afirman ANTES de usar la puerta sobre ningun corpus."""
    # El bug exacto que esta puerta existe para impedir.
    gpl = "This program is free software; GNU GENERAL PUBLIC LICENSE Version 2 ... permitted ..."
    assert GREP_ROTO.search(gpl).group(1).lower() == "mit", "el control del bug ya no reproduce"
    assert familia_licencia(gpl) == "GPL-2.0", "precedencia de clausula rota en GPL con 'permitted'"

    # MIT sin titulo (caso `travel` 73).
    assert familia_licencia("Permission is hereby granted, free of charge, to any person") == "MIT"
    # BSD-3 sin la cadena «BSD».
    bsd = ("Copyright (c). All rights reserved. Redistribution and use in source and binary "
           "forms, with or without modification... Neither the name of the copyright holder "
           "nor the names of its contributors may be used to endorse...")
    assert familia_licencia(bsd) == "BSD-3-Clause"
    # Reserva SIN concesion: nunca se publica como propietaria sin revision.
    assert familia_licencia("Copyright 2026. All rights reserved.").startswith("RESERVA SIN")
    # Formulario corto de Apache (el caso que decide el pase).
    corto = ("Unless otherwise specified, all software contained herein is licensed under the "
             "Apache License, Version 2.0 (the \"Software License\")")
    assert familia_licencia(corto) == "Apache-2.0"
    assert apache_es_formulario_corto(corto, 1372) is True
    assert apache_es_formulario_corto("Apache License Version 2.0 TERMS AND CONDITIONS FOR USE, "
                                      "REPRODUCTION, AND DISTRIBUTION", 11357) is False

    # El signo se deriva de la relacion, no se opina.
    assert SIGNO_POR_RELACION["SUBCONJUNTO"] == "NEGATIVO"
    assert SIGNO_POR_RELACION["SUPERCONJUNTO"] == "POSITIVO"
    i1 = INSTRUMENTOS_PASE47[0]
    assert i1.signo_predicho == "NEGATIVO"
    assert contradice_la_prediccion(i1, ["NEGATIVO"] * 12) is False
    assert contradice_la_prediccion(i1, ["NEGATIVO", "POSITIVO"]) is True
    # un cero NO refuta
    assert contradice_la_prediccion(i1, ["NEGATIVO", "SIN SIGNO ESTABLE"]) is False
    # un PARCIAL que nunca cambia de signo no era parcial
    i7 = INSTRUMENTOS_PASE47[6]
    assert contradice_la_prediccion(i7, ["POSITIVO", "POSITIVO"]) is True
    assert contradice_la_prediccion(i7, ["POSITIVO", "NEGATIVO"]) is False

    # Ausencias.
    ok, _ = Ausencia("LATAM no escribe este plano", 4, 4549, "commits", 22.8, "NEGATIVO",
                     ["2026"]).valida()
    assert ok
    mal, fallos = Ausencia("no hay MIT", 0, 263, "repositorios", 0.0, "NEGATIVO").valida()
    assert not mal and any("edad" in f for f in fallos)
    assert "NO CONMENSURABLES" in razon_entre_censos(266, "repositorios", 9056, "ficheros")
    print("autocomprobacion: OK — 18 controles afirmados antes de tocar el corpus")


if __name__ == "__main__":
    autocomprobacion()
    print()
    print(f"{'instrumento':<34}{'relacion':<16}{'signo PREDICHO (antes de medir)'}")
    for i in INSTRUMENTOS_PASE47:
        print(f"{i.nombre:<34}{i.relacion:<16}{i.signo_predicho}")
