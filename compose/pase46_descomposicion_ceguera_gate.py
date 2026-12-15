#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Puerta del pase 46 (`technology`) — plano de la ATESTACIÓN REMOTA para
computación confidencial (IETF RATS / Veraison / Confidential Containers /
SEV-SNP / TDX / Arm CCA / TPM).

HEREDA las puertas de los pases 44 y 45 POR IMPORTACIÓN, no por copia. La
obligación 5 («la puerta es CÓDIGO, se hereda y no se reescribe») se cumple
literalmente: `familia_licencia`, `vitalidad`, `raices`, `comparten_historia`,
`ausencia`, `ratio`, `comprueba_kb`, `senal_committer`, `razon`,
`clasifica_licencias` y `censo_ruido` se usan TAL CUAL.

Añade LAS CINCO OBLIGACIONES NUEVAS de este pase, todas nacidas de un fallo
real medido aquí, y CUATRO de ellas de un fallo MÍO:

  (36) UNA «FRACCIÓN CIEGA» NO ES UN NÚMERO: ES UNA DESCOMPOSICIÓN. En esta
       cohorte conviven TRES mecanismos de ceguera que la palabra «ciega»
       confunde en uno solo:
         1. correo de privacidad `…@users.noreply.github.com` → decisión
            POR PERSONA, datable (GitHub, 2017);
         2. commit de plataforma `noreply@github.com` → decisión POR
            FLUJO DE TRABAJO DEL PROYECTO (squash/merge desde la web);
         3. proveedor gratuito (`gmail`, `qq`, …) → hay dominio pero NO
            identifica organización: decisión POR CULTURA DE GREMIO.
       Tienen dueños distintos, fechas distintas y corregibilidad distinta.
       Publicar «la fracción ciega» sin decir CUÁL es publicar un homógrafo.
  (37) 🔴 MI DEFECTO MÁS CARO, `D46-1`: UN PATRÓN DE CEGUERA SE VALIDA CONTRA
       LOS DOMINIOS OBSERVADOS, NUNCA CONTRA UNA LISTA ESCRITA DE MEMORIA. La
       definición ESTRICTA que sellé exigía terminar en
       `users.noreply.github.com` y por eso OMITIÓ `noreply@github.com` a
       secas. Efecto medido: infravaloró la ceguera en 17 de 20 repositorios,
       hasta 59,1 puntos en uno solo (`integritee-node`: 2,6 % sellado contra
       61,7 % real). Cero datos malos publicados, porque el censo de dominios
       modales OBLIGÓ a mirar los dominios de verdad.
  (38) UN REPOSITORIO «MUERTO» CUYA RAÍZ VIVE DENTRO DE OTRO NO ESTÁ MUERTO:
       FUE ABSORBIDO. `confidential-containers/attestation-agent` lleva 1.271
       días sin commit, pero su raíz `d5c88dbb0043` está PRESENTE en
       `guest-components` (que tiene 3 raíces). Antes de publicar una muerte
       se comprueba `cat-file -e` de la raíz en los hermanos del mismo dueño.
  (39) UN `NOASSERTION` PUEDE SER UNA CONCATENACIÓN. `acompany-develop/
       Humane-RAFW` trae 3.779 B que son MIT propio + apéndice MIT de una
       dependencia vendorizada (`cpp-httplib`). No es ausencia (pase 43) ni
       reserva (`travel` 73) ni puntero (31): es SUMA. Clasificar por el
       PRIMER grant y declarar el apéndice.
  (40) UN CERO REGIONAL SE PUBLICA CON LA EDAD DE SUS MIEMBROS. LATAM no da
       cero en este plano: da 3 repositorios, y los 3 NACIERON EN 2026. Un
       cero y una emergencia datada no son el mismo dato.

NO ejecuta código de terceros. NO descarga nada. Sólo lee ficheros de esta KB.
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)

from pase44_fraccion_emisora_gate import (  # noqa: E402
    ausencia, comparten_historia, comprueba_kb, familia_licencia, raices,
    ratio, vitalidad,
)
from pase45_dialecto_sufijo_gate import (  # noqa: E402
    censo_ruido, clasifica_licencias, razon, senal_committer,
)
from pase45_dialecto_sufijo_gate import controles as controles_heredados  # noqa: E402

# Los tres mecanismos de (36). El orden es el de la descomposición publicada.
MECANISMOS = ("privacidad_persona", "plataforma_proyecto", "gremio_gratuito")


# ------------------------------------------------------------------ (36)
def descompone_ceguera(total, privacidad, plataforma, gratuito):
    """(36) Devuelve la ceguera DESCOMPUESTA; nunca un escalar suelto.

    Los tres mecanismos son disjuntos por construcción: `users.noreply.
    github.com` y `noreply@github.com` son cadenas distintas y ninguna de las
    dos está en la lista de proveedores gratuitos, congelada en el sobre.
    """
    if not total:
        raise ValueError("obligación (i): toda fracción declara su denominador")
    partes = {
        "privacidad_persona": privacidad,
        "plataforma_proyecto": plataforma,
        "gremio_gratuito": gratuito,
    }
    if any(v is None for v in partes.values()):
        raise ValueError(
            "obligación 36: la ceguera NO se publica como escalar. Hay que dar "
            "los tres mecanismos; faltan %r"
            % [k for k, v in partes.items() if v is None]
        )
    suma = privacidad + plataforma + gratuito
    if suma > total:
        raise ValueError(
            "obligación 36: los mecanismos deben ser DISJUNTOS; %d > %d"
            % (suma, total)
        )
    return {
        "total": total,
        "partes": partes,
        # ESTRICTA = no se lee NINGÚN dominio (mecanismos 1 y 2).
        "estricta_pct": round(100.0 * (privacidad + plataforma) / total, 1),
        # ORGANIZACIONAL = no se lee NINGUNA ORGANIZACIÓN (los tres).
        "organizacional_pct": round(100.0 * suma / total, 1),
        # Lo que el sobre creyó medir: SÓLO el mecanismo 1.
        "estricta_sellada_pct": round(100.0 * privacidad / total, 1),
    }


# ------------------------------------------------------------------ (37)
def valida_patron_ceguera(patron_sellado, dominios_observados):
    """(37) Un patrón de ceguera se valida contra los dominios OBSERVADOS.

    Devuelve los dominios que el patrón sellado NO captura pero que son
    manifiestamente ciegos. Si devuelve algo, el patrón estaba ROTO y hay que
    decirlo, no arreglarlo en silencio.
    """
    ciegos_de_verdad = [
        d for d in dominios_observados
        if d == "github.com" or d.endswith("users.noreply.github.com")
    ]
    escapados = [d for d in ciegos_de_verdad if not d.endswith(patron_sellado)]
    return {
        "patron_sellado": patron_sellado,
        "ciegos_observados": sorted(ciegos_de_verdad),
        "escapados_del_patron": sorted(escapados),
        "patron_roto": bool(escapados),
    }


# ------------------------------------------------------------------ (38)
def muerte_o_absorcion(nombre, dias_sin_commit, raiz, hermanos_que_contienen):
    """(38) Una muerte no se publica sin comprobar absorción."""
    if dias_sin_commit is None:
        raise ValueError("obligación 29: la muerte se mide por `git log`, no por `pushed_at`")
    if hermanos_que_contienen is None:
        raise ValueError(
            "obligación 38: antes de publicar la muerte de %r hay que comprobar "
            "`cat-file -e %s` en los hermanos del mismo dueño" % (nombre, raiz)
        )
    if hermanos_que_contienen:
        return {
            "veredicto": "ABSORBIDO",
            "dias_sin_commit": dias_sin_commit,
            "absorbido_por": sorted(hermanos_que_contienen),
            "publicable_como_muerto": False,
        }
    return {
        "veredicto": "MUERTO" if dias_sin_commit > 365 else "VIVO",
        "dias_sin_commit": dias_sin_commit,
        "absorbido_por": [],
        "publicable_como_muerto": dias_sin_commit > 365,
    }


# ------------------------------------------------------------------ (39)
def noassertion_por_que(texto, longitud):
    """(39) Un NOASSERTION tiene CAUSA, y hay al menos cuatro distintas."""
    if texto is None:
        return "AUSENCIA"
    grants = texto.count("Permission is hereby granted")
    if grants > 1:
        return "CONCATENACION"
    if "covered by" in texto and longitud < 1000:
        return "PUNTERO"
    if grants == 0 and "All rights reserved" in texto:
        return "RESERVA"
    return "CONCEDE"


# ------------------------------------------------------------------ (40)
def cero_regional(region, miembros, anios_de_nacimiento, control_intrarregional):
    """(40) Un cero regional se publica con la EDAD de sus miembros."""
    if control_intrarregional is None:
        raise ValueError(
            "obligación (j)+40: un cero medido con un instrumento ciego es un "
            "cero DEL INSTRUMENTO hasta que el control intrarregional lo niegue"
        )
    if miembros == 0:
        clase = "AUSENCIA" if control_intrarregional > 0 else "CERO_DEL_INSTRUMENTO"
    elif anios_de_nacimiento and max(anios_de_nacimiento) == min(anios_de_nacimiento):
        clase = "EMERGENCIA_DATADA_%d" % anios_de_nacimiento[0]
    else:
        clase = "PRESENCIA"
    return {
        "region": region, "miembros": miembros, "clase": clase,
        "control_intrarregional": control_intrarregional,
    }


# ------------------------------------------------------------------ Spearman
def spearman(xs, ys):
    """ρ de Spearman sin dependencias. Empates por rango medio."""
    if len(xs) != len(ys) or len(xs) < 3:
        raise ValueError("ρ exige dos series de igual longitud y n ≥ 3")

    def rangos(v):
        orden = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(orden):
            j = i
            while j + 1 < len(orden) and v[orden[j + 1]] == v[orden[i]]:
                j += 1
            medio = (i + j) / 2.0 + 1.0
            for k in range(i, j + 1):
                r[orden[k]] = medio
            i = j + 1
        return r

    rx, ry = rangos(xs), rangos(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = sum((a - mx) ** 2 for a in rx) ** 0.5
    dy = sum((b - my) ** 2 for b in ry) ** 0.5
    if dx == 0 or dy == 0:
        return 0.0
    return round(num / (dx * dy), 3)


def controles():
    """Se afirman ANTES de tocar el corpus. Si uno falla, el pase no publica."""
    controles_heredados()

    # (36) la ceguera no se publica como escalar
    try:
        descompone_ceguera(100, 10, None, 5)
        raise AssertionError("(36) debía exigir los tres mecanismos")
    except ValueError as e:
        assert "escalar" in str(e)
    d = descompone_ceguera(226, 0, 2, 221)
    assert d["estricta_sellada_pct"] == 0.0        # lo que creí medir
    assert d["estricta_pct"] == 0.9                # lo que medí de verdad
    assert d["organizacional_pct"] == 98.7         # lo que importa
    try:
        descompone_ceguera(10, 6, 6, 0)
        raise AssertionError("(36) debía exigir mecanismos disjuntos")
    except ValueError as e:
        assert "DISJUNTOS" in str(e)

    # (37) el patrón sellado estaba roto y el control lo demuestra
    v = valida_patron_ceguera("users.noreply.github.com",
                              ["arm.com", "github.com", "gmail.com"])
    assert v["patron_roto"] is True
    assert v["escapados_del_patron"] == ["github.com"]
    v2 = valida_patron_ceguera("users.noreply.github.com", ["arm.com", "amd.com"])
    assert v2["patron_roto"] is False

    # (38) absorción, no muerte
    a = muerte_o_absorcion("attestation-agent", 1271, "d5c88dbb0043",
                           ["confidential-containers/guest-components"])
    assert a["veredicto"] == "ABSORBIDO" and a["publicable_como_muerto"] is False
    m = muerte_o_absorcion("ANSSI-FR/ultrablue", 1420, "aaaa", [])
    assert m["veredicto"] == "MUERTO" and m["publicable_como_muerto"] is True
    try:
        muerte_o_absorcion("x", 999, "aaaa", None)
        raise AssertionError("(38) debía exigir la comprobación de absorción")
    except ValueError as e:
        assert "cat-file -e" in str(e)

    # (39) las cuatro causas de un NOASSERTION
    mit = ("MIT License\n\nPermission is hereby granted, free of charge")
    assert noassertion_por_que(mit, 1058) == "CONCEDE"
    assert noassertion_por_que(mit + "\n====\nhttplib\n" + mit, 3779) == "CONCATENACION"
    assert noassertion_por_que("covered by (i) a triple licence", 669) == "PUNTERO"
    assert noassertion_por_que("Copyright 2014\nAll rights reserved.\nRedistribution", 1500) == "RESERVA"
    assert noassertion_por_que(None, 0) == "AUSENCIA"

    # (40) cero, ausencia y emergencia datada no son lo mismo
    assert cero_regional("LATAM", 3, [2026, 2026, 2026], 33)["clase"] == "EMERGENCIA_DATADA_2026"
    assert cero_regional("LATAM", 0, [], 33)["clase"] == "AUSENCIA"
    assert cero_regional("LATAM", 0, [], 0)["clase"] == "CERO_DEL_INSTRUMENTO"
    try:
        cero_regional("LATAM", 0, [], None)
        raise AssertionError("(j) debía exigir control intrarregional")
    except ValueError as e:
        assert "instrumento" in str(e)

    # ρ de Spearman: controles con respuesta conocida
    assert spearman([1, 2, 3, 4], [1, 2, 3, 4]) == 1.0
    assert spearman([1, 2, 3, 4], [4, 3, 2, 1]) == -1.0
    assert abs(spearman([1, 2, 3, 4], [1, 1, 1, 1])) == 0.0

    # (33) heredada: ninguna razón sobre clon superficial
    try:
        razon(5, 10, "commits", "--depth 200")
        raise AssertionError("(33) debía rechazar el clon superficial")
    except ValueError as e:
        assert "profundidad" in str(e)
    assert razon(144, 315, "commits", "completa") == 45.7

    return True


def main():
    controles()
    ruta = os.path.join(AQUI, "pase46_snapshot_ceguera.json")
    d = json.load(open(ruta, encoding="utf-8"))
    assert d["pase"] == 46
    assert d["clon"]["profundidad"] == "completa", "obligación 33"

    # Recomputa la descomposición desde los crudos, repo a repo.
    xs_est, xs_org, ys_dias, ys_nace = [], [], [], []
    for r in d["cohorte"]:
        c = descompone_ceguera(r["commits"], r["privacidad"], r["plataforma"],
                               r["gratuito"])
        assert c["estricta_pct"] == r["estricta_pct"], r["repo"]
        assert c["organizacional_pct"] == r["organizacional_pct"], r["repo"]
        assert c["estricta_sellada_pct"] == r["estricta_sellada_pct"], r["repo"]
        xs_est.append(c["estricta_pct"])
        xs_org.append(c["organizacional_pct"])
        ys_dias.append(r["dias_sin_commit"])
        ys_nace.append(r["nacimiento"])

    rho = {
        "estricta_vs_organizacional": spearman(xs_est, xs_org),
        "estricta_vs_nacimiento": spearman(xs_est, ys_nace),
        "organizacional_vs_nacimiento": spearman(xs_org, ys_nace),
        "estricta_vs_desenlace": spearman(xs_est, ys_dias),
        "organizacional_vs_desenlace": spearman(xs_org, ys_dias),
    }
    assert rho == d["rho"], (rho, d["rho"])
    assert len(d["cohorte"]) >= 10, "rama (a) de §317: ≥10 artefactos"

    comprueba_kb()
    print("PUERTA 46 OK · n=%d · ρ=%s" % (len(d["cohorte"]), json.dumps(rho)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
