"""
pase 38 — Puerta de REDISTRIBUCION del artefacto de factura electronica.

El plano de este pase es el mandato de factura electronica. La pregunta que decide
si hay encargo no es "existe el artefacto" sino "puedo EMBARCARLO en un producto":
los dos artefactos que deciden la validez legal de una factura en la UE son,
medidos hoy por bytes, los dos que NO se pueden redistribuir con libertad.

Tres piezas, y la frontera entre ellas es deliberada:

  (A) `normaliza_grant` — MEDIDO. Implementa la regla DECLARADA (abajo) y reproduce
      las constantes leidas de `raw.githubusercontent.com` el 2026-12-12.
      🔴 Corrige la regla que `travel` p53 publico junto a su constante: su texto
      ("colapso PURO de espacios, SIN quitar lineas") es un NO-OP sobre estos
      ficheros — los cuatro MIT medidos dan colapsado == crudo. La constante de
      `travel` (1.020 B / fe2a9817987f) es CORRECTA; su descripcion de la regla no.
      La regla que la reproduce tiene que quitar lineas vacias y LA LINEA Copyright.

  (B) `APACHE_*` — MEDIDO Y NUEVO EN ESTA FLOTA. Apache-2.0 circula en DOS variantes
      que se diferencian SOLO por el APENDICE opcional ("How to apply..."), 1.048 B
      normalizados. Probado en codigo: el texto de `invopop/gobl` MENOS su apendice
      es BYTE A BYTE identico al de `itplr-kosit/validator`. El grant OPERATIVO
      (9.007 B / f87b9863f290) es identico en los cuatro ficheros Apache medidos,
      sobre TRES tamanos crudos distintos (11.357 / 10.850 / 10.173).

  (C) `puerta_redistribucion` — DECISION DE INGENIERIA, no lectura de ley. Falla
      CERRADO: ausencia de fichero de licencia es DENEGAR, nunca "permisivo por
      defecto". Es el modo en que se equivoca un auditor automatico, y el que
      produce el falso negativo PELIGROSO (permisivo de mas).

NO MEDIDO, declarado aqui para que nadie lo confunda con hecho: la compatibilidad
real entre EUPL-1.2 y una licencia concreta de destino es una pregunta JURIDICA.
Este modulo devuelve CONDICIONAL para copyleft y nombra la obligacion; no dictamina.

Solo biblioteca estandar. Ejecutar con `python3 -I`.
"""

import hashlib
import re

# ---------------------------------------------------------------------------
# Constantes MEDIDAS el 2026-12-12 sobre bytes de raw.githubusercontent.com
# ---------------------------------------------------------------------------

MIT_GRANT = (1020, "fe2a9817987f")            # 4/4: josemmo, horstoeko, phpcfdi, SAT-CFDI
APACHE_OPERATIVO = (9007, "f87b9863f290")     # 2/2 crudos iguales: kosit, phase4
APACHE_CON_APENDICE = (10056, "bc84cb6435e7") # 2/2 crudos DISTINTOS: gobl, wmixvideo/nfe
APENDICE_BYTES = 1048                         # 10056 - 9007 - 1 (separador)

# Clasificacion por efecto practico, no por nombre.
PERMISIVA = "permisiva"
COPYLEFT_FUERTE = "copyleft-fuerte"
COPYLEFT_DEBIL = "copyleft-debil"
RECIPROCA_EUPL = "reciproca-eupl"
SIN_GRANT = "sin-grant"
FUENTE_DISPONIBLE = "fuente-disponible"  # ELv2 / BSL / SSPL: NO es open source
PERMISIVA_NO_ESTANDAR = "permisiva-no-estandar"


def normaliza_grant(texto):
    """REGLA DECLARADA, que va siempre pegada al hash:
    quitar lineas vacias; quitar la linea del titulo de la licencia; quitar LA LINEA
    `Copyright ...` (es el DATO variable, no el grant); colapsar runs de espacios y
    tabuladores a uno; unir las lineas restantes con UN espacio.
    """
    if texto is None:
        return b""
    if isinstance(texto, bytes):
        texto = texto.decode("utf-8", errors="replace")
    fuera = []
    for linea in texto.split("\n"):
        s = re.sub(r"[ \t]+", " ", linea).strip()
        if not s:
            continue
        if re.match(r"^(the )?mit license( \(mit\))?$", s, re.I):
            continue
        if re.match(r"^copyright\b", s, re.I):
            continue
        fuera.append(s)
    return (" ".join(fuera)).encode("utf-8")


def grant_sha(texto):
    """Devuelve (bytes_normalizados, sha256[:12]) — el par que SIEMPRE se publica junto."""
    g = normaliza_grant(texto)
    return len(g), hashlib.sha256(g).hexdigest()[:12]


def quita_apendice_apache(texto):
    """Recorta el APENDICE opcional de Apache-2.0. Devuelve el texto normalizado
    OPERATIVO. Es la operacion que demostro que las dos variantes son una sola."""
    g = normaliza_grant(texto).decode("utf-8")
    i = g.find("APPENDIX: How to apply")
    return (g[:i].strip() if i != -1 else g).encode("utf-8")


def clasifica(texto, nombre_fichero=None):
    """Clasifica por el TEXTO, nunca por el campo de la API ni por el badge.
    Devuelve (familia, etiqueta, nota). `nota` nombra el mecanismo cuando el
    fichero no es un texto de licencia sino un PUNTERO."""
    if isinstance(texto, bytes):
        # `normaliza_grant` acepta bytes, asi que `clasifica` tambien tiene que
        # aceptarlos: un lector que viene de `raw.githubusercontent.com` trae bytes.
        # Lo encontre al pasar un fichero nuevo, no en el arnes, y por eso el arnes
        # ahora cubre AMBOS tipos.
        texto = texto.decode("utf-8", errors="replace")
    if texto is None or not texto.strip():
        return (SIN_GRANT, "NONE", "no hay fichero de licencia: falla CERRADO")

    n, h = grant_sha(texto)
    if (n, h) == MIT_GRANT:
        return (PERMISIVA, "MIT", f"grant MIT canonico {n} B / {h}")
    if (n, h) == APACHE_CON_APENDICE:
        return (PERMISIVA, "Apache-2.0", f"variante CON apendice {n} B / {h}")
    if (n, h) == APACHE_OPERATIVO:
        return (PERMISIVA, "Apache-2.0", f"variante SIN apendice {n} B / {h}")

    # Apache con material APPENDED despues de END OF TERMS (inventario de componentes).
    op_n, op_h = len(quita_apendice_apache(texto)), hashlib.sha256(quita_apendice_apache(texto)).hexdigest()[:12]
    if (op_n, op_h) == APACHE_OPERATIVO:
        return (PERMISIVA, "Apache-2.0",
                "grant Apache operativo identico, pero el fichero trae material "
                "ADICIONAL tras END OF TERMS: el conjunto de obligaciones es MAYOR "
                "que el SPDX id")

    t = texto.lower()

    # 🔴 ESTA COMPROBACION VA ANTES QUE LAS DE FAMILIA, Y EL ORDEN ES EL HALLAZGO.
    # Un fichero que solo NOMBRA licencias por subproyecto contiene el nombre de la
    # licencia igual que un fichero real: buscar "mozilla public license" como
    # subcadena acierta en los DOS. El discriminador no es EL NOMBRE sino LA CLAUSULA
    # OPERATIVA. Mi primera version ponia esto despues y clasificaba el puntero de
    # `phoss-smp` como MPL-2.0; lo cazo el arnes, no la lectura.
    CLAUSULAS_OPERATIVAS = (
        "permission is hereby granted",      # MIT / ISC
        "terms and conditions for use",      # Apache
        "you may not use this file",         # Apache
        "terms and conditions for copying",  # GPL / LGPL / WTFPL
        "definitions",                       # MPL / EUPL
        "this licence applies to the work",  # EUPL
    )
    if not any(c in t for c in CLAUSULAS_OPERATIVAS):
        if re.search(r"licen[cs]ed under", t) or re.search(r"\[.+\]\(https?://", texto):
            return (SIN_GRANT, "PUNTERO",
                    "el fichero NOMBRA licencias (por subproyecto o por enlace) y NO "
                    "contiene ninguna clausula operativa: no hay grant que leer en el "
                    "repo. Buscar el NOMBRE por subcadena da un falso permisivo")

    # ---------------------------------------------------------------------
    # 🔴 CLASIFICAR POR EL TITULO, NUNCA POR SUBCADENA EN TODO EL CUERPO.
    # Medido en este pase, TRES veces, y GPL-3.0 es el peor infractor: su texto
    # NOMBRA a la LGPL (apendice: "use the GNU Lesser General Public License
    # instead") Y a la AGPL (seccion 13: "Use with the GNU Affero General Public
    # License"). Un clasificador por subcadena devuelve LGPL o AGPL para un GPL,
    # segun el orden en que esten escritos los `if`. Los tres fallos los cazo el
    # arnes al pasarle ficheros nuevos; ninguno se veia leyendo el codigo.
    # ---------------------------------------------------------------------
    titulo = " ".join(t.split())[:120]
    FAMILIAS = (
        # "Fuente disponible": se lee, se compila y NO se puede revender. La trampa
        # recurrente de esta KB ("la plataforma que un estudio desplegaria es la que
        # no puede revender"), aqui con nombre propio y puerta que DENIEGA.
        ("elastic license", (FUENTE_DISPONIBLE, "ELv2",
            "FUENTE DISPONIBLE, NO open source: prohibe ofrecerlo como servicio gestionado")),
        ("business source license", (FUENTE_DISPONIBLE, "BUSL-1.1",
            "FUENTE DISPONIBLE con fecha de conversion")),
        ("server side public license", (FUENTE_DISPONIBLE, "SSPL-1.0",
            "FUENTE DISPONIBLE: la OSI la rechazo explicitamente")),
        ("european union public licence", (RECIPROCA_EUPL, "EUPL-1.2",
            "reciproca con lista de compatibilidad; la API suele decir NOASSERTION")),
        ("do what the fuck you want", (PERMISIVA_NO_ESTANDAR, "WTFPL",
            "permisiva al maximo pero SIN clausula de garantia: muchos "
            "departamentos legales la bloquean. La API dice NOASSERTION")),
        ("gnu affero general public license", (COPYLEFT_FUERTE, "AGPL-3.0",
            "alcanza el uso EN RED")),
        ("gnu lesser general public license", (COPYLEFT_DEBIL, "LGPL-3.0",
            "copyleft debil; ojo con `-only` vs `-or-later`")),
        ("mozilla public license", (COPYLEFT_DEBIL, "MPL-2.0", "copyleft por FICHERO")),
        ("gnu general public license", (COPYLEFT_FUERTE, "GPL-3.0",
            "su propio texto NOMBRA a la LGPL y a la AGPL: clasificar por "
            "subcadena da una de esas dos por error")),
    )
    for aguja, veredicto in FAMILIAS:
        if aguja in titulo:
            return veredicto
    # Fallback: la familia aparece FUERA del titulo. Se devuelve, pero marcada,
    # porque es justo el caso en que la subcadena engaña.
    for aguja, veredicto in FAMILIAS:
        if aguja in t or (aguja == "european union public licence" and "eupl" in t):
            fam, et, _ = veredicto
            return (fam, et, "la familia se nombra FUERA del titulo: REVISAR A MANO, "
                             "puede ser otra licencia que la cita")
    return (SIN_GRANT, "DESCONOCIDA", "texto no reconocido: tratar como sin grant")


def puerta_redistribucion(texto, cerrado=True):
    """La pregunta del estudio: ¿puedo embarcar esto en un producto?
    `cerrado=True` = producto propietario. Falla CERRADO."""
    familia, etiqueta, nota = clasifica(texto)
    if familia == PERMISIVA:
        return ("PERMITIR", etiqueta, "aviso de copyright y copia de la licencia")
    if familia == PERMISIVA_NO_ESTANDAR:
        return ("CONDICIONAL", etiqueta,
                "sin restriccion tecnica, pero sin clausula de garantia: "
                "decision de compras, no de ingenieria")
    if familia in (COPYLEFT_DEBIL, RECIPROCA_EUPL):
        return (("CONDICIONAL" if cerrado else "PERMITIR"), etiqueta,
                "reciprocidad: el derivado hereda la obligacion. Pregunta JURIDICA, "
                "no de ingenieria")
    if familia == FUENTE_DISPONIBLE:
        return ("DENEGAR", etiqueta,
                "fuente disponible: se puede LEER y NO se puede revender como servicio")
    if familia == COPYLEFT_FUERTE:
        return ("DENEGAR", etiqueta, "incompatible con producto cerrado")
    return ("DENEGAR", etiqueta, nota)
