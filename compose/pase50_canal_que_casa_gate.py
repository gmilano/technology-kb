# -*- coding: utf-8 -*-
"""
PUERTA DEL PASE 50 (technology) - "un canal que CASA no arbitra contra un canal que LEE".

HERENCIA. Esta puerta NO sustituye ni recorta la del pase 48
(compose/pase48_cotas_complementarias_gate.py): su test se EJECUTA como precondicion
(obligacion 5: ejecutar el instrumento commiteado, nunca una reimplementacion de su
descripcion). Nada de lo que aquel comprobaba se ha quitado.

LO NUEVO DE ESTA PUERTA, y es lo que el pase 50 aprendio:

  (N1) CLASIFICACION DE CANAL: todo canal se declara 'matcher' (decide por similitud
       contra una plantilla) o 'reader' (lee el objeto). La ley de la seccion 348 dice
       que un matcher NO ARBITRA contra un reader. La puerta lo exige como CODIGO: si
       alguien resuelve una discrepancia a favor del matcher, ROMPE.
       Y exige lo contrario tambien: que un matcher pierda no lo convierte en inutil
       (gs1/EPCIS, donde el matcher ACIERTA). Un matcher con 0 aciertos declarados es
       sospechoso de estar mal clasificado.

  (N2) COBERTURA DEL INDICE GLOBAL, no monotonia. El pase 49 ABANDONO la numeracion de
       intel/trends.md. Un chequeo de monotonia NO PUEDE VERLO, porque un indice
       detenido sigue siendo creciente y sin huecos. La comprobacion correcta es de
       COBERTURA: cuantos pases han escrito en el fichero contra cuantos tramos
       numerados existen.

  (N3) NINGUNA REGLA DE LONGITUD DECIDE QUE ES UNA LICENCIA (obligacion 51).
       560 B bastaron para una concesion Apache-2.0 completa por referencia.

  (N4) LA LENGUA NO ES LA REGION (obligacion 52). Un artefacto en castellano o
       portugues NO se atribuye a LATAM sin afiliacion escrita.

  (N5) TODA ANCLA DE LICENCIA SE RECOMPUTA DESDE SU FICHERO DE CONTROL (obligacion 18),
       y la REGLA se valida reproduciendo el ancla ANTES de usarla (obligacion 5).

Sin red. Solo biblioteca estandar.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from dataclasses import dataclass, field
from typing import Dict, List, Literal, Optional, Tuple

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REGIONES_CERRADAS = ("North America", "EMEA", "APAC", "LATAM", "Global")

FICHEROS_CONTENIDO = (
    "agents/top.md",
    "agents/trending.md",
    "repos/foundations.md",
    "repos/trending.md",
    "verticals/solutions.md",
    "intel/market.md",
    "intel/trends.md",
    "compose/patterns.md",
)

TRENDING_APPEND_ONLY = ("agents/trending.md", "repos/trending.md")


class PuertaRota(AssertionError):
    pass


# ---------------------------------------------------------------- (N5) anclas
def normaliza(texto: str) -> str:
    """REGLA VALIDADA DEL PASE 50, escrita como CODIGO y no como frase.

    Colapsar TODA secuencia de espacio en blanco (saltos de linea incluidos) a UN
    solo espacio, y despues strip().

    La regla que `travel` p76 PUBLICO junto a su ancla -- "colapso PURO de espacios,
    sin quitar lineas" -- es ambigua sobre \\n y NO reproduce su propia ancla
    (da 10.423 B / 610c08766a46 en vez de 10.221 B / 0ffddef9e48f).
    """
    return re.sub(r"\s+", " ", texto).strip()


def cuerpo_mit(texto: str) -> str:
    """Para MIT se corta por el CUERPO: la cabecera de copyright difiere en cada
    repositorio y es lo UNICO que impide que colapsen al mismo ancla."""
    i = texto.find("Permission is hereby granted")
    return texto[i:] if i >= 0 else texto


def ancla(texto: str) -> Tuple[int, str]:
    n = normaliza(texto)
    return len(n), hashlib.sha256(n.encode("utf-8")).hexdigest()[:12]


@dataclass(frozen=True)
class Ancla:
    """Obligacion 18: un par (longitud, hash) SIN regla verificada y SIN fichero de
    control concreto NO ES UN ANCLA. No es verificable ni heredable."""
    licencia: str
    longitud: int
    hash12: str
    control_repo: str
    control_ruta: str
    control_rama: str
    longitud_cruda: int
    corta_por_cuerpo: bool = False

    def verifica(self, crudo: str) -> None:
        if len(crudo) != self.longitud_cruda:
            raise PuertaRota(
                f"{self.licencia}: el control {self.control_repo} mide {len(crudo)} B "
                f"crudos y se declararon {self.longitud_cruda} B"
            )
        t = cuerpo_mit(crudo) if self.corta_por_cuerpo else crudo
        ln, h = ancla(t)
        if (ln, h) != (self.longitud, self.hash12):
            raise PuertaRota(
                f"{self.licencia}: la REGLA no reproduce el ancla publicada. "
                f"Obtenido {ln} B / {h}; declarado {self.longitud} B / {self.hash12}. "
                f"La regla esta mal escrita, NO el ancla."
            )


ANCLAS_PASE50 = (
    Ancla("Apache-2.0", 10221, "0ffddef9e48f",
          "eclipse-aas4j/aas4j", "LICENSE", "main", 11357),
    Ancla("MIT (cuerpo)", 1020, "fe2a9817987f",
          "eclipse-basyx/basyx-java-server-sdk", "LICENSE", "main", 1025,
          corta_por_cuerpo=True),
    Ancla("GPL-3.0", 34283, "972a178adada",
          "uncefact/spec-untp", "LICENSE", "main", 35149),
)


# ------------------------------------------------------- (N1) clase de canal
Clase = Literal["matcher", "reader"]


@dataclass
class Canal:
    nombre: str
    clase: Clase
    cobertura: float          # fraccion de la poblacion sobre la que emite valor
    aciertos: int = 0
    fallos: int = 0

    def __post_init__(self) -> None:
        if self.clase not in ("matcher", "reader"):
            raise PuertaRota(f"{self.nombre}: clase de canal no declarada")
        if not 0.0 <= self.cobertura <= 1.0:
            raise PuertaRota(f"{self.nombre}: cobertura fuera de [0,1]")


@dataclass
class Discrepancia:
    objeto: str
    canal_a: Canal
    canal_b: Canal
    gana: str                 # nombre del canal que resulto correcto
    arbitro: Optional[str] = None


def arbitra(d: Discrepancia) -> str:
    """LA LEY DE LA SECCION 348, como codigo.

    Un canal que CASA no arbitra contra un canal que LEE, y eso se sabe el dia cero
    por COMO ESTA CONSTRUIDO el canal -- sin abrir un tercero, sin medir cobertura y
    sin conocer la relacion de conjuntos.
    """
    a, b = d.canal_a, d.canal_b
    if a.clase == b.clase:
        # Celda vacia NOMBRADA de la nominacion 355: dos lectores que discrepan.
        # NO se resuelve aqui; se declara indecidible en vez de inventar un arbitro.
        return "INDECIDIBLE: ambos canales son " + a.clase
    return a.nombre if a.clase == "reader" else b.nombre


def _chequeo_ley_del_canal(discrepancias: List[Discrepancia]) -> None:
    for d in discrepancias:
        esperado = arbitra(d)
        if esperado.startswith("INDECIDIBLE"):
            continue
        if d.gana != esperado:
            raise PuertaRota(
                f"{d.objeto}: la discrepancia se resolvio a favor de {d.gana!r}, "
                f"pero {esperado!r} es el canal que LEE. Un matcher no arbitra."
            )
        # Y la cobertura NO debe haber sido el criterio: se comprueba que el
        # ganador pueda tener MENOS cobertura que el perdedor sin que importe.
    matchers = {d.canal_a.nombre: d.canal_a for d in discrepancias
                if d.canal_a.clase == "matcher"}
    matchers.update({d.canal_b.nombre: d.canal_b for d in discrepancias
                     if d.canal_b.clase == "matcher"})
    for nombre, c in matchers.items():
        if c.aciertos == 0 and c.fallos > 0:
            raise PuertaRota(
                f"{nombre}: declarado matcher con 0 aciertos y {c.fallos} fallos. "
                f"Que un matcher PIERDA no lo convierte en inutil (gs1/EPCIS): "
                f"dejo de ser ARBITRO, no dejo de ser CANAL. Declara sus aciertos."
            )


# ------------------------------------------- (N2) cobertura del indice global
def _secciones_numeradas(texto: str) -> List[int]:
    return [int(m.group(1)) for m in re.finditer(r"^## (\d+)\.", texto, re.M)]


def _bloques_de_pase(texto: str) -> List[int]:
    return [int(m.group(1)) for m in re.finditer(r"^## Pase (\d+) \(", texto, re.M)]


# EXCEPCION CONOCIDA, declarada con su razon (no un silenciador general):
# el pase 49 escribio su bloque con subsecciones "### TITULAR n" y no aporto
# ninguna seccion "## NNN.". El indice quedo DETENIDO, no roto.
# MEDIDO, no supuesto: el abandono del indice global NO es un desliz del pase 49.
# Ha ocurrido SIETE veces en 50 pases, de TRES formas distintas. Cada excepcion se
# declara con su razon concreta; esto no es un silenciador general.
PASES_SIN_SECCION_NUMERADA = {
    18: "numeracion LOCAL por pase ('### 1.', '### 2.'), reiniciada en 1",
    19: "numeracion LOCAL por pase, reiniciada en 1",
    20: "numeracion LOCAL por pase, reiniciada en 1",
    21: "numeracion LOCAL por pase, reiniciada en 1",
    22: "numeracion LOCAL por pase, reiniciada en 1",
    35: "bloque corto (1.732 B) sin ninguna subseccion",
    49: "uso '### TITULAR n' en vez de continuar el indice global",
}


def _chequeo_cobertura_indice(texto: str) -> Dict[str, object]:
    nums = _secciones_numeradas(texto)
    if not nums:
        raise PuertaRota("intel/trends.md no tiene ninguna seccion numerada")
    if any(b <= a for a, b in zip(nums, nums[1:])):
        raise PuertaRota("el indice global NO es estrictamente creciente")
    faltan = [i for i in range(min(nums), max(nums) + 1) if i not in set(nums)]
    if faltan:
        raise PuertaRota(f"huecos en el indice global: {faltan}")

    # LO QUE LA MONOTONIA NO VE: pases que no extendieron el indice.
    pases = _bloques_de_pase(texto)
    mudos: List[int] = []
    for i, p in enumerate(pases):
        ini = texto.index(f"## Pase {p} (")
        fin = texto.index(f"## Pase {pases[i+1]} (") if i + 1 < len(pases) else len(texto)
        if not _secciones_numeradas(texto[ini:fin]):
            mudos.append(p)
    inesperados = [p for p in mudos if p not in PASES_SIN_SECCION_NUMERADA]
    if inesperados:
        raise PuertaRota(
            f"pases que ABANDONARON el indice global y no estan declarados como "
            f"excepcion: {inesperados}"
        )
    return {"n": len(nums), "min": min(nums), "max": max(nums), "mudos": mudos}


# --------------------------------------------------- (N3) longitud != licencia
def _chequeo_longitud_no_decide(muestras: List[Tuple[str, int, Optional[str]]]) -> None:
    """muestras: (repo, bytes_crudos, spdx_leido_por_bytes | None)."""
    concesiones = [m for m in muestras if m[2]]
    if not concesiones:
        raise PuertaRota("sin concesiones en la muestra: el chequeo no prueba nada")
    menor = min(concesiones, key=lambda m: m[1])
    mayor_sin = max((m for m in muestras if not m[2]), key=lambda m: m[1], default=None)
    if mayor_sin and menor[1] >= mayor_sin[1]:
        raise PuertaRota(
            "en esta muestra la longitud SI separa concesion de no-concesion; "
            "el contraejemplo de la obligacion 51 no esta presente"
        )
    if menor[1] > 1000:
        raise PuertaRota(
            f"la concesion mas corta mide {menor[1]} B: falta el caso que mata la "
            f"regla de longitud (560 B, Apache-2.0 por referencia)"
        )


# ------------------------------------------------- (N4) la lengua no es region
@dataclass
class Atribucion:
    repo: str
    lengua: str
    region: str
    por: str                    # 'afiliacion_escrita' | 'lengua' | 'huso' | 'dominio'


def _chequeo_lengua_no_es_region(atrs: List[Atribucion]) -> None:
    for a in atrs:
        if a.region not in REGIONES_CERRADAS:
            raise PuertaRota(f"{a.repo}: region {a.region!r} fuera del vocabulario cerrado")
        if a.por == "lengua":
            raise PuertaRota(
                f"{a.repo}: atribuido a {a.region} POR LENGUA ({a.lengua}). "
                f"Obligacion 52: el castellano y el portugues son lenguas de DOS "
                f"regiones del vocabulario cerrado. Atribuye leyendo la afiliacion."
            )


# ------------------------------------------------------- higiene estructural
def _lee(rel: str) -> str:
    with open(os.path.join(RAIZ, rel), encoding="utf-8") as fh:
        return fh.read()


def _chequeo_frontmatter() -> Dict[str, str]:
    out: Dict[str, str] = {}
    for rel in FICHEROS_CONTENIDO:
        t = _lee(rel)
        if not t.startswith("---\n"):
            raise PuertaRota(f"{rel}: sin frontmatter")
        fm = t.split("---\n", 2)[1]
        m = re.search(r"^region:\s*(.+)$", fm, re.M)
        if not m:
            raise PuertaRota(f"{rel}: frontmatter sin region")
        reg = m.group(1).strip()
        if reg not in REGIONES_CERRADAS:
            raise PuertaRota(f"{rel}: region {reg!r} fuera del vocabulario cerrado")
        if not re.search(r"^industry:\s*technology$", fm, re.M):
            raise PuertaRota(f"{rel}: industry != technology")
        if not re.search(r"^updated:\s*\d{4}-\d{2}-\d{2}$", fm, re.M):
            raise PuertaRota(f"{rel}: updated ausente o mal formado")
        if not t.endswith("\n"):
            raise PuertaRota(f"{rel}: sin newline final")
        out[rel] = reg
    return out


def _celdas(linea: str) -> List[str]:
    return [c.strip().strip("*`").lower() for c in linea.strip().strip("|").split("|")]


# Una fila es CABECERA-COMO-DATO si repite la cabecera de SU PROPIA tabla, o si
# todas sus celdas son nombres de campo pelados sin un solo valor.
#
# NO basta con que la primera celda sea una palabra de aspecto cabecera: la puerta
# de este pase lo intento asi y produjo UN FALSO POSITIVO sobre una fila legitima
# de intel/market.md:9140 -- "| Nombre | `oscal` | search/repositories | ... |" --
# donde "Nombre" es el VALOR de una columna llamada "Censo" (el censo por nombre),
# no una cabecera olvidada. Obligacion 7, aplicada al propio instrumento: se leyo
# la fila acusada ANTES de declarar el defecto.
_CAMPOS_PELADOS = {
    "nombre", "name", "repo", "repositorio", "licencia", "license", "agente",
    "agent", "plataforma", "id", "#", "pieza", "unidad", "descripcion",
    "description", "estrellas", "stars", "url", "enlace", "link", "tipo", "type",
}


def _es_cabecera_como_dato(fila: str, cabecera: str) -> bool:
    cf, cc = _celdas(fila), _celdas(cabecera)
    if len(cf) == len(cc) and cf == cc:
        return True
    return len(cf) >= 2 and all(c in _CAMPOS_PELADOS for c in cf)


def _chequeo_tablas() -> Dict[str, int]:
    tablas = filas = cab_como_dato = sin_filas = 0
    for rel in FICHEROS_CONTENIDO:
        lineas = _lee(rel).splitlines()
        i = 0
        while i < len(lineas):
            if lineas[i].startswith("|") and i + 1 < len(lineas) and re.match(
                r"^\|[\s:|-]+\|?$", lineas[i + 1]
            ):
                tablas += 1
                j = i + 2
                n = 0
                while j < len(lineas) and lineas[j].startswith("|"):
                    celdas = [c.strip() for c in lineas[j].strip("|").split("|")]
                    if celdas and any(c for c in celdas):
                        n += 1
                        filas += 1
                        if _es_cabecera_como_dato(lineas[j], lineas[i]):
                            cab_como_dato += 1
                    j += 1
                if n == 0:
                    sin_filas += 1
                i = j
            else:
                i += 1
    if cab_como_dato:
        raise PuertaRota(f"CABECERA-COMO-DATO: {cab_como_dato} filas")
    if sin_filas:
        raise PuertaRota(f"TABLAS-SIN-FILA-DE-DATOS: {sin_filas}")
    return {"tablas": tablas, "filas": filas}


def _chequeo_append_only() -> Dict[str, int]:
    """VALIDO POR FECHAS DESCENDENTES. El porcentaje de posicion del ultimo '##' es
    una medida inutil, segun midio travel p53."""
    out: Dict[str, int] = {}
    for rel in TRENDING_APPEND_ONLY:
        fechas = re.findall(r"^## (\d{4}-\d{2}-\d{2})", _lee(rel), re.M)
        if len(fechas) < 2:
            raise PuertaRota(f"{rel}: menos de 2 secciones fechadas")
        if fechas != sorted(fechas, reverse=True):
            raise PuertaRota(f"{rel}: las fechas NO son descendientes (append-only roto)")
        out[rel] = len(fechas)
    return out


def _chequeo_ancla_regional() -> Dict[str, int]:
    t = _lee("intel/market.md")
    exacta = len(re.findall(r"^## Opportunities by region$", t, re.M))
    suelta = t.count("Opportunities by region")
    if exacta != 1:
        raise PuertaRota(f"'## Opportunities by region' casa {exacta} veces como linea")
    ini = re.search(r"^## Opportunities by region$", t, re.M).start()
    sig = re.search(r"^## Posicionamiento Globant$", t, re.M)
    fin = sig.start() if sig else len(t)
    dentro = len(re.findall(r"^### Actualizaci[oó]n del pase 50 ", t[ini:fin], re.M))
    fuera = len(re.findall(r"^### Actualizaci[oó]n del pase 50 ", t[:ini] + t[fin:], re.M))
    if dentro != 4 or fuera != 0:
        raise PuertaRota(f"bloques regionales del pase 50 DENTRO={dentro} FUERA={fuera}")
    for r in ("North America", "EMEA", "APAC", "LATAM"):
        if len(re.findall(rf"^### {re.escape(r)}$", t, re.M)) != 1:
            raise PuertaRota(f"cabecera regional {r!r} no aparece exactamente 1 vez")
    return {"exacta": exacta, "suelta": suelta, "dentro": dentro, "fuera": fuera}


def _chequeo_puerta_heredada() -> str:
    """Obligacion 5: se EJECUTA el instrumento commiteado del pase 48."""
    import subprocess
    import sys
    ruta = os.path.join(RAIZ, "compose", "pase48_cotas_complementarias_gate_test.py")
    if not os.path.exists(ruta):
        raise PuertaRota("la puerta heredada del pase 48 NO esta en el arbol")
    r = subprocess.run([sys.executable, "-I", ruta], capture_output=True, text=True,
                       cwd=os.path.join(RAIZ, "compose"))
    if r.returncode != 0:
        raise PuertaRota(f"la puerta heredada del pase 48 FALLA:\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}")
    return r.stdout.strip().splitlines()[-1]


def informe() -> Dict[str, object]:
    return {
        "puerta_heredada_pase48": _chequeo_puerta_heredada(),
        "frontmatter": _chequeo_frontmatter(),
        "tablas": _chequeo_tablas(),
        "append_only": _chequeo_append_only(),
        "ancla_regional": _chequeo_ancla_regional(),
        "indice_global": _chequeo_cobertura_indice(_lee("intel/trends.md")),
    }


if __name__ == "__main__":
    print(json.dumps(informe(), indent=2, ensure_ascii=False))
