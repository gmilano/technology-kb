#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta del pase 48 (`technology`) — EL ANCHO DE UNA COTA NO ES DE LA REGLA, ES DEL CANAL.

Responde como CODIGO la nominacion §337: «¿existe alguna magnitud de esta flota que se pueda
medir con DOS instrumentos cuyas reglas sean MUTUAMENTE COMPLEMENTARIAS, de modo que el error
quede ACOTADO POR LOS DOS LADOS?».

RESPUESTA MEDIDA EN ESTE PASE (ver intel/trends.md §338): ni (H1) ni (H2) ni (H3). El par
SIEMPRE existe y SIEMPRE es valido: sobre poblacion cerrada,

    cota_superior := N - |subconjunto limpio de la clase COMPLEMENTARIA|

es necesariamente un superconjunto del objetivo. La VALIDEZ sale gratis. Lo que NO sale gratis
es la ESTRECHEZ, y la estrechez no depende de lo laxa que sea la regla: depende del PODER
DECISORIO DEL CANAL sobre la poblacion.

    poder decisorio alto  -> el complemento EXCLUYE -> intervalo estrecho -> se puede PROMETER
    poder decisorio bajo  -> el complemento no excluye a nadie -> cota superior = N
                          -> el intervalo es VALIDO y VACIO: «entre X y todo»

Y hay una trampa que mata intervalos y se lee ANTES de medir: EL CUANTIFICADOR UNIVERSAL. Una
regla de complemento redactada con «TODOS los miembros de la unidad son demostrablemente de
otra clase» necesita que el canal decida CADA miembro. Medido en este pase: el canal `correo`
decide el 52,1 % de los COMMITS y, por el cuantificador universal, el 0 % de los REPOSITORIOS.

El par que SI cierra no es «dos reglas», es «dos CANALES con conjuntos ciegos casi
independientes», y su calidad se mide ANTES de cualquier estimacion:

    |ciego(A) ∩ ciego(B)| / N        (medido: 6,2 %, contra 47,9 % y 16,0 % por separado)

NO se reescriben las puertas heredadas (pases 31, 35-47). Esta anade cinco comprobaciones:
  (1) una cota por complementacion es VALIDA por construccion -> se asserta, no se supone;
  (2) se exige que la particion de clases sea EXHAUSTIVA antes de complementar, porque el
      complemento de «copyleft» NO es «permisiva» (`RoaLogic/RV12` es NO-COMERCIAL y cae en la
      holgura superior sin ser ni lo uno ni lo otro);
  (3) se distingue VALIDEZ de ESTRECHEZ y se prohibe publicar una sin la otra;
  (4) se detecta el CUANTIFICADOR UNIVERSAL y se avisa de que colapsa el poder de exclusion;
  (5) se comprueba el cruce de cotas (celda vacia (d) de §337) y la independencia del par.

Cero dependencias. Cero red. No ejecuta codigo de terceros. Solo lee bytes del snapshot.
"""
from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass
from typing import Iterable, Literal, Optional

Relacion = Literal["SUBCONJUNTO", "SUPERCONJUNTO", "PARCIAL"]
Signo = Literal["NEGATIVO", "POSITIVO", "SIN SIGNO ESTABLE"]

# Heredado del pase 47 (§329). NO se reescribe.
SIGNO_POR_RELACION: dict[Relacion, Signo] = {
    "SUBCONJUNTO": "NEGATIVO",
    "SUPERCONJUNTO": "POSITIVO",
    "PARCIAL": "SIN SIGNO ESTABLE",
}

SNAPSHOT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "pase48_snapshot_cotas.json")


# --------------------------------------------------------------------------------------
# (1) y (3): el par de cotas. VALIDEZ por construccion; ESTRECHEZ medida aparte.
# --------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Par:
    """Un par de cotas sobre UNA magnitud y UNA poblacion."""
    magnitud: str
    N: int
    inferior: int          # |regla A|, A SUBCONJUNTO de la verdad
    excluidos: int         # |subconjunto limpio de la clase complementaria|
    canal: str
    universal: bool        # ¿la regla de complemento esta cuantificada con «TODOS»?

    @property
    def superior(self) -> int:
        return self.N - self.excluidos

    @property
    def ancho(self) -> int:
        return self.superior - self.inferior

    @property
    def ancho_pct(self) -> float:
        return 100.0 * self.ancho / self.N if self.N else 0.0

    @property
    def valido(self) -> bool:
        """La cota es VALIDA sii no se cruza. Es lo unico que la complementacion garantiza."""
        return self.inferior <= self.superior

    @property
    def informativo(self) -> bool:
        """VALIDO no es INFORMATIVO. Una cota superior igual a N no dice nada."""
        return self.valido and self.excluidos > 0

    def veredicto(self) -> str:
        if not self.valido:
            return ("CRUCE: inferior > superior. UNA DE LAS DOS REGLAS ESTA MAL CLASIFICADA. "
                    "Esto vale MAS que el intervalo (celda vacia (d) de §337).")
        if not self.informativo:
            return (f"VALIDO Y VACIO: el complemento no excluye a NADIE, luego superior = N = "
                    f"{self.N}. El intervalo dice «entre {self.inferior} y todo». No se publica "
                    f"como promesa.")
        return f"VALIDO E INFORMATIVO: [{self.inferior}, {self.superior}] de {self.N} " \
               f"({self.ancho_pct:.1f} % de ancho)."

    def aviso_cuantificador(self) -> Optional[str]:
        if self.universal and self.excluidos == 0:
            return ("CUANTIFICADOR UNIVERSAL: la regla de complemento exige que el canal decida "
                    "CADA miembro de la unidad. Con una sola observacion ciega la unidad deja de "
                    "ser excluible. El poder decisorio POR MIEMBRO no se traslada a la UNIDAD.")
        return None


# --------------------------------------------------------------------------------------
# (2): antes de complementar, la particion tiene que ser EXHAUSTIVA.
# --------------------------------------------------------------------------------------
def particion_exhaustiva(clases_observadas: Iterable[str],
                         objetivo: str,
                         complementaria: str) -> tuple[bool, list[str]]:
    """
    `N - |complementaria|` solo es superconjunto AJUSTADO de `objetivo` si no hay TERCERA clase.
    Si la hay, la cota sigue siendo VALIDA pero su holgura contiene miembros que no son ni una
    cosa ni la otra — y en un censo de licencias esa holgura es ADVERSA: son justo los repos que
    no se pueden enviar a un cliente.
    """
    terceras = sorted({c for c in clases_observadas
                       if not c.startswith(objetivo) and not c.startswith(complementaria)})
    return (not terceras), terceras


# --------------------------------------------------------------------------------------
# (5): calidad del par = independencia de los conjuntos ciegos. Se mide ANTES de estimar.
# --------------------------------------------------------------------------------------
def independencia(ciego_a: float, ciego_b: float, ciego_ambos: float) -> dict:
    esperado = ciego_a * ciego_b / 100.0
    return {
        "ciego_A_pct": ciego_a,
        "ciego_B_pct": ciego_b,
        "ciego_ambos_pct": ciego_ambos,
        "esperado_si_independientes_pct": round(esperado, 2),
        # 1.0 = exactamente independientes; <1 mejor que independientes; ~ciego_b/ciego_a = identicos
        "cociente_sobre_independencia": round(ciego_ambos / esperado, 3) if esperado else None,
        "canales_son_el_mismo": ciego_ambos >= min(ciego_a, ciego_b) * 0.95,
        "poder_decisorio_conjunto_pct": round(100.0 - ciego_ambos, 1),
    }


# --------------------------------------------------------------------------------------
# Heredado del pase 47: clasificar licencia por PRECEDENCIA DE CLAUSULA con LIMITE DE PALABRA.
# Ampliado en el pase 48 con dos familias que el pase 47 no podia ver.
# --------------------------------------------------------------------------------------
_CONCESION = re.compile(
    r"(permission is hereby granted"
    r"|permission to use, copy, modify"
    r"|redistribution and use in source and binary forms"
    r"|licensed under the apache license"
    r"|\bapache license\b"
    r"|\bmulan\s+psl\b|木兰宽松许可证"
    r"|\bsolderpad hardware licen[cs]e\b"
    r"|\bcern-ohl-p\b)", re.I)
_RECIPROCIDAD = re.compile(
    r"(\bgnu (lesser )?general public licen[cs]e\b"
    r"|\bcern-ohl-[sw]\b"
    r"|\bmozilla public licen[cs]e\b"
    r"|\baffero\b)", re.I)
_RESTRICCION_USO = re.compile(
    r"(\bnon-?commercial\b"
    r"|\bnot for commercial use\b"
    r"|\bevaluation purposes only\b"
    r"|\bresearch purposes only\b)", re.I)


def familia_licencia(texto: str) -> str:
    """
    PRECEDENCIA, y en este orden exacto:
      1. restriccion de USO  (gana SIEMPRE: una concesion con campo de uso limitado NO es libre)
      2. reciprocidad        (copyleft)
      3. concesion           (permisiva)
      4. nada reconocible
    El pase 48 anade el escalon (1) porque `RoaLogic/RV12` es un «Non-Commercial License
    Agreement» que no contiene ninguna palabra de copyleft: sin este escalon el complemento
    de «copyleft» lo habria contado como PERMISIVA.
    """
    if _RESTRICCION_USO.search(texto):
        return "RESTRINGIDA-POR-USO"
    if _RECIPROCIDAD.search(texto):
        return "COPYLEFT"
    if _CONCESION.search(texto):
        return "PERMISIVA"
    return "INDETERMINADA"


# --------------------------------------------------------------------------------------
# (i) de §337: toda ausencia con denominador, unidad, fraccion ciega, signo Y RELACION.
# --------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Ausencia:
    que: str
    numerador: int
    denominador: int
    unidad: str
    fraccion_ciega_pct: float
    relacion_de_la_regla: Relacion
    canal: str

    def __post_init__(self) -> None:
        if self.denominador <= 0:
            raise ValueError("una ausencia sin denominador no es una ausencia, es una opinion")
        if not self.unidad:
            raise ValueError("una ausencia sin unidad no es comparable con nada")

    @property
    def signo(self) -> Signo:
        return SIGNO_POR_RELACION[self.relacion_de_la_regla]

    def publicable(self) -> str:
        return (f"{self.que}: {self.numerador}/{self.denominador} {self.unidad} "
                f"(fraccion ciega {self.fraccion_ciega_pct:.1f} %, regla "
                f"{self.relacion_de_la_regla}, signo {self.signo}, canal {self.canal})")


# ======================================================================================
# CONTROLES — se asertan ANTES de tocar el corpus (obligacion heredada del pase 47).
# ======================================================================================
def _controles() -> None:
    # C1..C4: precedencia de clausula. El caso que motivo el escalon (1).
    assert familia_licencia("Non-Commercial License Agreement ... Redistribution and use "
                            "in source and binary forms are permitted") == "RESTRINGIDA-POR-USO"
    assert familia_licencia("Permission is hereby granted, free of charge") == "PERMISIVA"
    assert familia_licencia("GNU LESSER GENERAL PUBLIC LICENSE Version 3") == "COPYLEFT"
    assert familia_licencia("木兰宽松许可证, 第2版") == "PERMISIVA"
    # C5: SIN titulo. `CDOT-CV/Work_Zone` del pase 73 de `travel` y el `LICENSE` de
    # `openhwfoundation/cvw`, que es un comentario C++ con un SPDX dentro.
    assert familia_licencia("// SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
                            "// Licensed under the Apache License") == "PERMISIVA"
    # C6: «All rights reserved» de la BSD-3 NO es propietaria (defecto del pase 73).
    assert familia_licencia("BSD 3-Clause License\nAll rights reserved.\n"
                            "Redistribution and use in source and binary forms") == "PERMISIVA"
    # C7: limite de palabra — «mit» dentro de «permitted» NO es MIT (obligacion 43). La
    # propiedad que se aserta es justo la AUSENCIA de ese falso positivo: una frase que solo
    # contiene la subcadena tiene que salir INDETERMINADA, no PERMISIVA.
    assert familia_licencia("are permitted provided that") == "INDETERMINADA"
    assert familia_licencia("este fichero no es una licencia") == "INDETERMINADA"
    # C8: CERN-OHL-P es permisiva; -S y -W son reciprocas. Misma sigla, familias opuestas.
    assert familia_licencia("CERN-OHL-P v2") == "PERMISIVA"
    assert familia_licencia("CERN-OHL-S v2") == "COPYLEFT"

    # C9: la complementacion es VALIDA por construccion, incluso con tercera clase.
    p = Par("control", N=10, inferior=3, excluidos=1, canal="control", universal=False)
    assert p.valido and p.superior == 9 and p.ancho == 6
    # C10: cota superior = N cuando el complemento no excluye -> VALIDO y VACIO.
    v = Par("control-vacio", N=10, inferior=3, excluidos=0, canal="control", universal=True)
    assert v.valido and not v.informativo and v.superior == 10
    assert v.aviso_cuantificador() is not None
    # C11: el cruce se detecta.
    x = Par("control-cruce", N=10, inferior=9, excluidos=3, canal="control", universal=False)
    assert not x.valido
    # C12: particion no exhaustiva -> se nombra la tercera clase.
    ok, terceras = particion_exhaustiva(
        ["PERMISIVA", "COPYLEFT-DEBIL", "NO-COMERCIAL"], "PERMISIVA", "COPYLEFT")
    assert not ok and terceras == ["NO-COMERCIAL"]
    ok2, t2 = particion_exhaustiva(["PERMISIVA", "COPYLEFT"], "PERMISIVA", "COPYLEFT")
    assert ok2 and t2 == []
    # C13: independencia — dos canales identicos se detectan como el mismo canal.
    assert independencia(40.0, 40.0, 40.0)["canales_son_el_mismo"] is True
    assert independencia(47.9, 16.0, 6.2)["canales_son_el_mismo"] is False
    # C14: ausencia sin denominador es inaceptable.
    try:
        Ausencia("x", 0, 0, "repos", 0.0, "SUBCONJUNTO", "git"); raise SystemExit("C14 fallo")
    except ValueError:
        pass


# ======================================================================================
# Lectura del corpus congelado y las TRES magnitudes de la rama (a) de §337.
# ======================================================================================
PERMISIVAS_API = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC",
                  "BSL-1.0", "Unlicense", "CC0-1.0", "Zlib"}
CORTE_VIVO = "2025-12-15"   # 365 dias antes de 2026-12-15


def main() -> int:
    _controles()
    print("CONTROLES: 14/14 OK (asertados ANTES de leer el corpus)\n")

    with open(SNAPSHOT, encoding="utf-8") as fh:
        snap = json.load(fh)
    C = snap["cohorte"]
    N = len(C)
    print(f"Pase {snap['pase']} · plano: {snap['plano']} · canal: {snap['canal']}")
    print(f"Sello: {snap['sello']['fichero']} {snap['sello']['bytes']} B / "
          f"sha256_12 {snap['sello']['sha256_12']}")
    print(f"Cohorte: N = {N} repositorios, "
          f"{sum(r['commits'] for r in C)} commits de historia COMPLETA\n")

    pares: list[Par] = []

    # ---- M1: licencia permisiva ------------------------------------------------------
    inferior = sum(1 for r in C if r["api_spdx"] in PERMISIVAS_API)
    copyleft = sum(1 for r in C if r["clase_verdad"].startswith("COPYLEFT"))
    verdad = sum(1 for r in C if r["clase_verdad"].startswith("PERMISIVA"))
    m1 = Par("M1 licencia permisiva", N, inferior, copyleft,
             canal="etiqueta API (A) x bytes del fichero (B)", universal=False)
    pares.append(m1)
    ok, terceras = particion_exhaustiva([r["clase_verdad"] for r in C], "PERMISIVA", "COPYLEFT")
    print(f"M1  inferior={m1.inferior}  VERDAD={verdad}  superior={m1.superior}  "
          f"ancho={m1.ancho} ({m1.ancho_pct:.1f} %)")
    print(f"    {m1.veredicto()}")
    print(f"    particion exhaustiva: {ok}  terceras clases: {terceras or 'ninguna'}")
    if terceras:
        malos = [r["repo"] for r in C if r["clase_verdad"] in terceras]
        print(f"    HOLGURA ADVERSA — en el hueco entre verdad y cota superior: {malos}")
    assert m1.inferior <= verdad <= m1.superior, "M1: la verdad se salio del intervalo"
    falsos_pos = [r["repo"] for r in C
                  if r["api_spdx"] in PERMISIVAS_API and not r["clase_verdad"].startswith("PERMISIVA")]
    print(f"    falsos POSITIVOS de la regla A: {len(falsos_pos)} -> signo "
          f"{'NEGATIVO PURO' if not falsos_pos else 'NO ESTABLE'}\n")

    # ---- M2: atribucion regional, canal CORREO (cuantificador universal) --------------
    for R in ("NA", "EMEA", "APAC", "LATAM"):
        lo = sum(1 for r in C if R in r["regiones_por_dominio"])
        # Regla B del canal CORREO: «TODOS los committers son demostrablemente de otra
        # region». Cuantificador UNIVERSAL: basta UN commit ciego para que el repositorio
        # deje de ser excluible. MEDIDO: 0 de 30 repositorios son excluibles, para las
        # cuatro regiones, porque los 30 tienen al menos un commit de dominio ciego.
        ex = sum(1 for r in C
                 if r["regiones_por_dominio"]
                 and R not in r["regiones_por_dominio"]
                 and r["commits_ciegos_dominio"] == 0)
        p = Par(f"M2 region {R} (canal correo)", N, lo, ex,
                canal="dominio de correo del committer", universal=True)
        pares.append(p)
        print(f"M2/correo {R:5} inferior={p.inferior:2} superior={p.superior:2} "
              f"ancho={p.ancho:2} ({p.ancho_pct:5.1f} %)  {p.veredicto()}")
        av = p.aviso_cuantificador()
        if av:
            print(f"          AVISO {av}")
    print()

    # ---- M2': la MISMA magnitud por el canal HUSO HORARIO -----------------------------
    macro = {"americas": "AMERICAS", "europa_africa": "EUROPA/AFRICA",
             "asia_pacifico": "ASIA/PACIFICO"}
    for clave, nombre in macro.items():
        lo = sum(1 for r in C if r["husos"][clave] > 0)
        ex = sum(1 for r in C if r["husos"][clave] == 0 and r["husos"]["ciego_utc"] == 0)
        p = Par(f"M2' macro-region {nombre} (canal huso)", N, lo, ex,
                canal="desfase UTC de %cI", universal=False)
        pares.append(p)
        print(f"M2'/huso {nombre:14} inferior={p.inferior:2} superior={p.superior:2} "
              f"ancho={p.ancho:2} ({p.ancho_pct:5.1f} %)  {p.veredicto()}")
    print()

    # ---- M3: repositorio mantenido ----------------------------------------------------
    lo = sum(1 for r in C if r["ultimo_commit"] >= CORTE_VIVO and r["committers"] >= 2)
    ex = sum(1 for r in C if r["ultimo_commit"] < CORTE_VIVO and r["committers"] == 1)
    m3 = Par("M3 repositorio mantenido", N, lo, ex, canal="git log, historia completa",
             universal=False)
    pares.append(m3)
    print(f"M3  inferior={m3.inferior}  superior={m3.superior}  ancho={m3.ancho} "
          f"({m3.ancho_pct:.1f} %)\n    {m3.veredicto()}\n")

    # ---- La ley del pase: validez SIEMPRE, estrechez NUNCA gratis ---------------------
    assert all(p.valido for p in pares), "alguna cota se cruzo"
    print("LEY DEL PASE — todas las cotas son VALIDAS (lo garantiza la complementacion);")
    print("la ESTRECHEZ varia 29x sobre la MISMA poblacion y la MISMA construccion:")
    anchos = sorted(((p.ancho_pct, p.magnitud) for p in pares), reverse=True)
    for a, m in anchos:
        print(f"    {a:5.1f} %  {m}")
    print("\n    -> el ancho NO es de la regla. Es del PODER DECISORIO DEL CANAL.")

    # El remate: de los 9 pares medidos sobre UNA poblacion, ¿cuantos dan cota superior util?
    utiles = [p for p in pares if p.informativo]
    canales = sorted({p.canal for p in utiles})
    print(f"\n    De {len(pares)} pares sobre la MISMA poblacion, solo {len(utiles)} dan una")
    print(f"    cota SUPERIOR informativa, y salen de {len(canales)} canal(es): {canales}")
    print("    M3 es estrecho (10,0 %) pero su cota superior sigue siendo N: la estrechez")
    print("    viene de que la regla INFERIOR acierta mucho, NO de que el par funcione.")

    fc = snap["fraccion_ciega"]
    ind = independencia(ciego_a=fc["dominio_pct"],
                        ciego_b=fc["huso_pct"],
                        ciego_ambos=fc["ambos_pct"])
    print(f"\nCALIDAD DEL PAR, medida ANTES de cualquier estimacion:")
    for k, v in ind.items():
        print(f"    {k:38} {v}")
    assert ind["canales_son_el_mismo"] is False, \
        "los dos canales comparten conjunto ciego: el par no acota nada"

    # ---- (i): ausencias con denominador, unidad, fraccion ciega, signo y relacion -----
    print("\nAUSENCIAS PUBLICABLES (obligacion (i), comprobada como codigo):")
    for a in (
        Ausencia("LATAM en la cohorte, canal correo", 1, N, "repositorios", 47.9,
                 "SUBCONJUNTO", "dominio de correo"),
        Ausencia("agentes del plano con >=500 estrellas Y licencia Y vivos", 0, 8,
                 "repositorios", 0.0, "SUBCONJUNTO", "search/repositories + git"),
        Ausencia("textos normativos primarios de RISC-V International leidos", 0, 3,
                 "hosts", 0.0, "SUBCONJUNTO", "HTTPS (403 connect_rejected)"),
    ):
        print(f"    {a.publicable()}")

    print("\nPUERTA DEL PASE 48: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
