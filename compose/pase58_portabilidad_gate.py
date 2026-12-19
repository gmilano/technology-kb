#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de portabilidad entre silicios — pase 58 (technology KB).

Codifica las mediciones del pase 58 en una decision que se puede escribir en
una propuesta. Separa TRES estados, porque la palabra "portable" de este plano
se usa para los tres y solo uno es contratable:

    ATADO_AL_FABRICANTE : la fuente habla el vocabulario exclusivo de un silicio.
    PORTABLE_DECLARADO  : compila para >=2 silicios, pero nadie probo que el
                          resultado sea el MISMO. Es una promesa, no un hecho.
    PORTABLE_PROBADO    : >=2 silicios Y una suite de equivalencia ejecutada.

Leyes del pase que la puerta implementa:
  58-L4  el sustrato compartido (LLVM) es abierto; lo cerrado esta ARRIBA.
  58-L5  la suite de conformidad EXISTE y esta descapitalizada: si no se corre,
         no es que no se pueda, es que no se pago.
  58-L6  "no encontre el fichero" != "no hay fichero": la ausencia se afirma
         solo con la lista de nombres probados.
  58-L2/68 dos nombres con la misma HEAD son el mismo repositorio: un nombre
         que resuelve por renombrado se marca, no se acepta en silencio.
"""

ATADO = "ATADO_AL_FABRICANTE"
DECLARADO = "PORTABLE_DECLARADO"
PROBADO = "PORTABLE_PROBADO"

# Vocabularios exclusivos de un solo silicio, medidos en el pase 58.
VOCABULARIO_EXCLUSIVO = {
    "cuda_runtime_api": "NVIDIA",
    "cutlass": "NVIDIA",
    "tile_ir": "NVIDIA",      # backend Triton->CUDA Tile IR: IR de un fabricante
    "cann": "Huawei",
    "ascend_c": "Huawei",
}

# Suites de equivalencia reales, con su licencia leida del fichero (pase 58).
SUITES_CONOCIDAS = {
    "OpenCL-CTS": "Apache-2.0",
    "SYCL-CTS": "Apache-2.0",
}

NOMBRES_DE_LICENCIA_PROBADOS = (
    "LICENSE", "LICENSE.TXT", "LICENSE.txt", "LICENSE.md", "COPYING",
    "LICENSE-APACHE", "LICENSE-MIT", "LICENSE.APACHE2", "license.txt",
)


class ErrorDeAusencia(ValueError):
    """Se intento afirmar 'sin licencia' sin declarar los nombres probados."""


def clasificar_licencia(nombres_hallados, campo_api=None):
    """Devuelve (etiqueta, nota). Implementa 58-L6 y la 4.a especie de defecto.

    nombres_hallados: lista de ficheros de licencia encontrados en el repo.
    campo_api: lo que dice el campo .license.spdx_id de la API, si se sabe.
    """
    if nombres_hallados is None:
        raise ErrorDeAusencia(
            "la ausencia de licencia solo se afirma con la lista de nombres "
            "probados; pasa [] y declara NOMBRES_DE_LICENCIA_PROBADOS"
        )
    if len(nombres_hallados) == 0:
        return ("SIN_FICHERO", "probados %d nombres" % len(NOMBRES_DE_LICENCIA_PROBADOS))
    if len(nombres_hallados) > 1:
        return ("CONCESION_MULTIPLE",
                "el campo de la API dice %r y nombra UNA de %d"
                % (campo_api, len(nombres_hallados)))
    return ("CONCESION_SIMPLE", "leida del fichero %s" % nombres_hallados[0])


def nombre_es_vigente(head_por_nombre, nombre):
    """58-L2 / obligacion 68: dos nombres con la misma HEAD son el mismo repo.

    head_por_nombre: dict nombre -> sha de HEAD. Si el nombre comparte HEAD con
    otro distinto, el nombre NO es vigente: resuelve por renombrado.
    """
    sha = head_por_nombre.get(nombre)
    if sha is None:
        return (False, "no resuelve")
    gemelos = [n for n, s in head_por_nombre.items() if s == sha and n != nombre]
    if gemelos:
        return (False, "misma HEAD que %s: renombrado" % ", ".join(sorted(gemelos)))
    return (True, "vigente")


def evaluar(silicios_compilados, suites_ejecutadas, vocabulario_usado=(),
            nombres_licencia=None, campo_api=None):
    """Clasifica una pieza. Devuelve dict con estado, motivos y avisos."""
    avisos = []
    motivos = []

    exclusivos = sorted({VOCABULARIO_EXCLUSIVO[v] for v in vocabulario_usado
                         if v in VOCABULARIO_EXCLUSIVO})
    silicios = sorted(set(silicios_compilados))
    suites = sorted(set(suites_ejecutadas))

    # El vocabulario exclusivo manda sobre el numero de backends: compilar para
    # dos silicios no desata un codigo escrito en el dialecto de uno de ellos.
    if exclusivos:
        motivos.append("vocabulario exclusivo de %s" % ", ".join(exclusivos))
        estado = ATADO
    elif len(silicios) < 2:
        motivos.append("compila para %d silicio(s)" % len(silicios))
        estado = ATADO
    else:
        validas = [s for s in suites if s in SUITES_CONOCIDAS]
        desconocidas = [s for s in suites if s not in SUITES_CONOCIDAS]
        if desconocidas:
            avisos.append("suite no reconocida: %s" % ", ".join(desconocidas))
        if validas:
            motivos.append("%d silicios y suite %s ejecutada"
                           % (len(silicios), ", ".join(validas)))
            estado = PROBADO
        else:
            motivos.append("%d silicios, ninguna suite de equivalencia ejecutada"
                           % len(silicios))
            avisos.append("58-L5: la suite existe (OpenCL-CTS 237*, SYCL-CTS 76*, "
                          "Apache-2.0) y esta descapitalizada: el hueco es de "
                          "presupuesto, no de disponibilidad")
            estado = DECLARADO

    etiqueta_lic, nota_lic = clasificar_licencia(nombres_licencia, campo_api)
    if etiqueta_lic == "SIN_FICHERO":
        avisos.append("sin fichero de licencia (%s)" % nota_lic)
    elif etiqueta_lic == "CONCESION_MULTIPLE":
        avisos.append("concesion multiple; %s" % nota_lic)

    return {"estado": estado, "motivos": motivos, "avisos": avisos,
            "licencia": etiqueta_lic, "silicios": silicios}


def contratable(resultado):
    """Solo PROBADO se escribe en un contrato como 'portable'."""
    return resultado["estado"] == PROBADO


if __name__ == "__main__":
    casos = [
        ("ds4 (Metal+CUDA+ROCm, MIT, sin suite)",
         dict(silicios_compilados=["metal", "cuda", "rocm"], suites_ejecutadas=[],
              nombres_licencia=["LICENSE"], campo_api="MIT")),
        ("cutlass (BSD-3, un solo dialecto)",
         dict(silicios_compilados=["cuda"], suites_ejecutadas=[],
              vocabulario_usado=["cutlass"], nombres_licencia=["LICENSE.txt"],
              campo_api="NOASSERTION")),
        ("pieza con 2 silicios y SYCL-CTS corrido",
         dict(silicios_compilados=["intel", "nvidia"], suites_ejecutadas=["SYCL-CTS"],
              nombres_licencia=["LICENSE"], campo_api="Apache-2.0")),
        ("ZLUDA (doble concesion)",
         dict(silicios_compilados=["amd", "nvidia"], suites_ejecutadas=[],
              nombres_licencia=["LICENSE-APACHE", "LICENSE-MIT"],
              campo_api="Apache-2.0")),
    ]
    for nombre, kw in casos:
        r = evaluar(**kw)
        print("%-42s -> %-19s contratable=%s" % (nombre, r["estado"], contratable(r)))
        for a in r["avisos"]:
            print("    aviso: %s" % a)
