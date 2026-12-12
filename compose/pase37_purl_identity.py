"""
pase 37 — Motor de IDENTIDAD del componente de software.

Dos piezas, y la frontera entre ellas es deliberada:

  (A) `normaliza_licencia` / `grant_sha` — MEDIDO. Las constantes de este modulo salen
      de bytes reales leidos por `raw.githubusercontent.com` el 2026-12-12. Reproduce
      los TRES mecanismos distintos por los que la API de GitHub da tres licencias
      distintas al MISMO MIT de los MISMOS autores, y los normaliza a UNA.

  (B) `canoniza_purl` — NO MEDIDO CONTRA LA ESPECIFICACION. `tc54.org` y
      `ecma-international.org` estan fuera de los dominios permitidos de la sesion
      (403 `connect_rejected`, identico al host inventado de control). Las reglas de
      canonizacion son CONOCIMIENTO DEL MODELO, no texto leido. El arnes afirma
      CONSISTENCIA INTERNA e IDEMPOTENCIA, nunca conformidad con ECMA-427.

Solo biblioteca estandar. Ejecutar con `python3 -I`.
"""

import hashlib
import re

# ---------------------------------------------------------------------------
# (A) Licencias — constantes MEDIDAS el 2026-12-12
# ---------------------------------------------------------------------------

# El grant MIT canonico, sin titulo, sin atribucion y sin coletillas.
# 1.020 B / fe2a9817987f — es la MISMA constante que la flota publico en el
# pase 52 de `travel`. Este pase la CONFIRMA desde un plano independiente.
MIT_GRANT_BYTES = 1020
MIT_GRANT_SHA12 = "fe2a9817987f"

# Los tres ficheros reales medidos, con el veredicto que da la API de GitHub.
MEDIDO = {
    "package-url/purl-spec": {
        "fichero": "LICENSE", "raw_bytes": 1209, "raw_sha12": "24fb7204fd3c",
        "api_github": "NOASSERTION",
        "mecanismo": "las 21 de 22 lineas van prefijadas con '# '",
    },
    "package-url/packageurl-python": {
        "fichero": "mit.LICENSE", "raw_bytes": 1054, "raw_sha12": "8e442c79545a",
        "api_github": None,
        "mecanismo": "texto MIT canonico, pero el FICHERO no se llama LICENSE",
    },
    "package-url/packageurl-java": {
        "fichero": "LICENSE", "raw_bytes": 1036, "raw_sha12": "508a77d2e7b5",
        "api_github": "MIT",
        "mecanismo": "fichero y texto ortodoxos — y SIN NINGUNA linea de atribucion",
    },
}


def despeja_comentario(texto):
    """Quita el prefijo de comentario de CADA linea.

    El pase 52 de `travel` arreglo el normalizador para que quitase `^#+\\s*` del
    TITULO. Este pase mide que no basta: en `purl-spec` el fichero ENTERO va
    comentado. La correccion es aplicarlo a cada linea.
    """
    return re.sub(r"^#[ ]?", "", texto, flags=re.M)


def parte_licencia(texto):
    """Separa (grant, atribucion, coletillas) de un texto de licencia MIT."""
    texto = despeja_comentario(texto)
    grant, atribucion, coletillas = [], [], []
    for linea in texto.split("\n"):
        s = linea.strip()
        if not s:
            continue
        if s.startswith("SPDX-License-Identifier"):
            continue
        if re.fullmatch(r"#*\s*(The )?MIT Licen[cs]e\s*", s):
            continue                                   # titulo
        if s.startswith("Copyright"):
            # Las dos frases del CUERPO que contienen 'copyright' no son atribucion.
            if re.search(r"permission notice|COPYRIGHT HOLDERS", s):
                grant.append(s)
            else:
                atribucion.append(s)
            continue
        if s.startswith("Visit ") and "for support" in s:
            coletillas.append(s)                        # coletilla de purl-spec
            continue
        grant.append(s)
    aplana = lambda xs: " ".join(" ".join(xs).split())
    return aplana(grant), aplana(atribucion), aplana(coletillas)


def grant_sha(texto):
    """sha256[:12] del grant normalizado. Es la PRIMERA de las dos comprobaciones."""
    grant, _, _ = parte_licencia(texto)
    return hashlib.sha256(grant.encode("utf-8")).hexdigest()[:12], len(grant.encode("utf-8"))


def comprueba_atribucion(texto):
    """SEGUNDA comprobacion, independiente de la primera (regla heredada de `travel`).

    Devuelve un dict con las dos preguntas separadas, porque el pase 52 de `travel`
    midio un caso con NOMBRE Y SIN ANO y este pase mide dos mas: un COLECTIVO sin ano
    (`the purl authors`) y la AUSENCIA TOTAL de linea de atribucion.
    """
    _, atribucion, _ = parte_licencia(texto)
    tiene_ano = bool(re.search(r"\b(19|20)\d{2}\b", atribucion))
    titular = re.sub(r"^Copyright\s*(\(c\))?\s*", "", atribucion).strip()
    # Un colectivo no identifica a un titular: no hay persona ni entidad registrable.
    colectivo = bool(re.fullmatch(r"the \w+ authors", titular, re.I))
    return {
        "presente": bool(atribucion),
        "tiene_ano": tiene_ano,
        "titular": titular or None,
        "titular_es_colectivo": colectivo,
        # Completa = hay linea, hay ano y el titular es identificable.
        "completa": bool(atribucion) and tiene_ano and not colectivo,
    }


def veredicto(nombre_fichero, texto):
    """El veredicto de las DOS comprobaciones, mas lo que diria la API de GitHub."""
    sha, nbytes = grant_sha(texto)
    atr = comprueba_atribucion(texto)
    return {
        "grant_ok": sha == MIT_GRANT_SHA12 and nbytes == MIT_GRANT_BYTES,
        "grant_sha12": sha,
        "grant_bytes": nbytes,
        "atribucion": atr,
        # Por que la API se equivoca: nombre de fichero y formato, no contenido.
        "api_github_lo_detectaria": nombre_fichero in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING")
                                    and not texto.lstrip().startswith("#"),
    }


# ---------------------------------------------------------------------------
# (B) purl — NO VERIFICADO CONTRA ECMA-427 (host bloqueado). Ver docstring.
# ---------------------------------------------------------------------------

#: Tipos en los que el `name` es insensible a mayusculas (conocimiento del modelo).
TIPOS_NAME_MINUSCULA = {"pypi", "npm", "github", "bitbucket", "golang", "composer"}
#: Tipos en los que `_` y `-` son equivalentes en el `name`.
TIPOS_GUION_EQUIVALENTE = {"pypi"}


class PurlInvalido(ValueError):
    pass


def canoniza_purl(purl):
    """Canoniza un purl a su forma comparable por cadena.

    NO es un validador conforme a ECMA-427: es la forma minima que hace que la
    comparacion SBOM x aviso sea una igualdad de cadenas en lugar de una heuristica.
    """
    if not isinstance(purl, str) or not purl.strip():
        raise PurlInvalido("purl vacio")
    s = purl.strip()
    if not s.lower().startswith("pkg:"):
        raise PurlInvalido(f"el scheme tiene que ser 'pkg': {purl!r}")
    resto = s[4:].lstrip("/")

    subpath = None
    if "#" in resto:
        resto, subpath = resto.split("#", 1)
    quals = {}
    if "?" in resto:
        resto, qs = resto.split("?", 1)
        for par in qs.split("&"):
            if not par:
                continue
            k, _, v = par.partition("=")
            if v:
                quals[k.lower()] = v

    version = None
    if "@" in resto:
        resto, version = resto.rsplit("@", 1)

    trozos = [t for t in resto.split("/") if t]
    if len(trozos) < 2:
        raise PurlInvalido(f"faltan type y name: {purl!r}")
    tipo = trozos[0].lower()
    nombre = trozos[-1]
    espacio = "/".join(trozos[1:-1]) or None

    if tipo in TIPOS_NAME_MINUSCULA:
        nombre = nombre.lower()
        if espacio:
            espacio = espacio.lower()
    if tipo in TIPOS_GUION_EQUIVALENTE:
        nombre = nombre.replace("_", "-")

    out = "pkg:" + tipo + "/" + (espacio + "/" if espacio else "") + nombre
    if version:
        out += "@" + version
    if quals:
        out += "?" + "&".join(f"{k}={quals[k]}" for k in sorted(quals))
    if subpath:
        limpio = "/".join(p for p in subpath.split("/") if p not in ("", ".", ".."))
        if limpio:
            out += "#" + limpio
    return out


def reconcilia(componente):
    """Decide si un componente de SBOM es emparejable con un aviso, y POR QUE no.

    Esta es la regla comercial del plano: ningun regimen de las cuatro regiones
    obliga a un formato de identificador, asi que el componente llega con purl, con
    cpe, con los dos o con ninguno — y solo uno de esos cuatro casos es automatizable.
    """
    purl = componente.get("purl")
    cpe = componente.get("cpe")
    purl_canon = None
    if purl:
        try:
            purl_canon = canoniza_purl(purl)
        except PurlInvalido:
            purl_canon = None
    if purl_canon:
        return {"emparejable": True, "via": "purl", "clave": purl_canon,
                "motivo": "igualdad de cadenas sobre un formato definido"}
    if cpe:
        return {"emparejable": False, "via": "cpe", "clave": cpe,
                "motivo": "el cpe exige que alguien haya escrito el nombre cpe a mano; "
                          "sin el, el aviso es invisible a una busqueda por API"}
    return {"emparejable": False, "via": None, "clave": None,
            "motivo": "el componente no lleva identificador: no es un problema de "
                      "herramienta, es un dato que no existe"}
