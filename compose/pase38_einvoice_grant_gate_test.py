"""Arnes de la puerta de redistribucion del pase 38.
`cd compose && python3 -I pase38_einvoice_grant_gate_test.py`

Corre contra `pase38_snapshot_licencias.json`: 77.554 B de ficheros de licencia
REALES leidos de `raw.githubusercontent.com` el 2026-12-12, para que el arnes
siga siendo ejecutable cuando los hosts esten bloqueados o los repos cambien.

Afirma CINCO cosas distintas y las cuenta por separado:
  1. Los CUATRO MIT del plano convergen al grant que la flota ya publico
     (1.020 B / fe2a9817987f) — septima confirmacion, cuatro tamanos crudos NUEVOS.
  2. Apache-2.0 son DOS variantes de UN grant: gobl MENOS su apendice == kosit,
     byte a byte. Y el apendice mide 1.048 B normalizados.
  3. La clasificacion NO sigue al campo de la API: tres ficheros que la API llama
     `NOASSERTION` o `null` resultan EUPL-1.2, WTFPL y PUNTERO-sin-grant.
  4. La puerta FALLA CERRADO: el artefacto sin fichero de licencia DENIEGA.
  5. El reparto del plano: los artefactos INSTITUCIONALES no son redistribuibles
     con libertad y los COMUNITARIOS si. Es la asimetria que ordena el pase.
Mas controles negativos que tienen que FALLAR.
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pase38_einvoice_grant_gate as M

SNAP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "pase38_snapshot_licencias.json"), encoding="utf-8"))

PASS = FAIL = 0


def ok(cond, etiqueta):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  ok   {etiqueta}")
    else:
        FAIL += 1
        print(f"  FALLA {etiqueta}")


def texto(clave):
    return SNAP[clave]["texto"]


print("1. El grant MIT — cuatro ficheros, cuatro tamanos crudos distintos")
MITS = ["josemmo/einvoicing:LICENSE", "horstoeko/zugferd:LICENSE",
        "phpcfdi/sat-ws-descarga-masiva:LICENSE", "SAT-CFDI/python-satcfdi:license"]
crudos = sorted(SNAP[k]["bytes_crudos"] for k in MITS)
ok(len(set(crudos)) == 4, f"los cuatro crudos son DISTINTOS: {crudos}")
for k in MITS:
    ok(M.grant_sha(texto(k)) == M.MIT_GRANT, f"{k} -> 1.020 B / fe2a9817987f")
ok(all(M.clasifica(texto(k))[1] == "MIT" for k in MITS), "los cuatro clasifican MIT por TEXTO")

print("\n2. Apache-2.0: dos variantes, un solo grant operativo")
gobl, kosit = texto("invopop/gobl:LICENSE"), texto("itplr-kosit/validator:LICENSE")
ok(SNAP["invopop/gobl:LICENSE"]["bytes_crudos"] == 11357, "gobl crudo = 11.357 B")
ok(SNAP["itplr-kosit/validator:LICENSE"]["bytes_crudos"] == 10173, "kosit crudo = 10.173 B")
ok(M.grant_sha(gobl) == M.APACHE_CON_APENDICE, "gobl -> 10.056 B / bc84cb6435e7 (CON apendice)")
ok(M.grant_sha(kosit) == M.APACHE_OPERATIVO, "kosit -> 9.007 B / f87b9863f290 (SIN apendice)")
ok(M.quita_apendice_apache(gobl) == M.normaliza_grant(kosit),
   "🥇 gobl SIN apendice == kosit, BYTE A BYTE (dos crudos a 1.184 B de distancia)")
ok(len(M.normaliza_grant(gobl)) - len(M.quita_apendice_apache(gobl)) == M.APENDICE_BYTES + 1,
   f"el apendice mide {M.APENDICE_BYTES} B normalizados")
nfe = texto("wmixvideo/nfe:LICENSE")
ok(M.grant_sha(nfe) == M.APACHE_CON_APENDICE,
   "wmixvideo/nfe (Brasil, 10.850 B crudos) -> el MISMO hash que gobl: el grant no tiene region")

print("\n3. La API se equivoca; el texto no. Tres mecanismos distintos")
eupl = texto("ConnectingEurope/eInvoicing-EN16931:LICENSE.txt")
ok(M.clasifica(eupl)[1] == "EUPL-1.2",
   "artefactos OFICIALES de la UE: la API dice NOASSERTION, los bytes dicen EUPL-1.2")
ok(M.clasifica(eupl)[0] == M.RECIPROCA_EUPL, "y EUPL-1.2 es RECIPROCA, no permisiva")
ok(M.clasifica(texto("gflohr/e-invoice-eu:LICENSE"))[1] == "WTFPL",
   "e-invoice-eu (395*): la API dice NOASSERTION, los bytes dicen WTFPL")
fam, et, _ = M.clasifica(texto("phax/phoss-smp:LICENSE.md"))
ok(et == "PUNTERO" and fam == M.SIN_GRANT,
   "phoss-smp: el LICENSE.md ROUTEA por subproyecto en prosa y no trae NINGUN texto de licencia")
ok(M.clasifica(texto("TadaSoftware/PyNFe:LICENSE"))[1] == "LGPL-3.0",
   "PyNFe (601*): la API dice NOASSERTION, los bytes dicen LGPL-3.0")
mustang = texto("ZUGFeRD/mustangproject:LICENSE")
fam_m, et_m, nota_m = M.clasifica(mustang)
ok(et_m == "Apache-2.0" and "ADICIONAL" in nota_m,
   "mustangproject (18.096 B): grant Apache identico + inventario de componentes anexado")

ok(M.clasifica(texto("josemmo/einvoicing:LICENSE").encode("utf-8"))[1] == "MIT",
   "clasifica acepta BYTES igual que str (defecto hallado usando el modulo, no leyendolo)")

ok(M.clasifica(texto("nfewizard-org/nfewizard-io:LICENSE.txt"))[1] == "GPL-3.0",
   "🔴 GPL-3.0 (34.618 B) que NOMBRA a la LGPL en su apendice clasifica GPL-3.0, no LGPL")
ok("Lesser General Public License" in texto("nfewizard-org/nfewizard-io:LICENSE.txt"),
   "   ...y la cadena LGPL SI esta en el fichero: por eso la subcadena no sirve")
ok("Affero General Public License" in texto("nfewizard-org/nfewizard-io:LICENSE.txt"),
   "   ...y la cadena AGPL TAMBIEN: UN texto que nombra DOS licencias ajenas")
csharp = texto("stephanstapel/ZUGFeRD-csharp:LICENSE.txt")
ok(SNAP["stephanstapel/ZUGFeRD-csharp:LICENSE.txt"]["bytes_crudos"] == 11356, "csharp crudo = 11.356 B")
ok(len(M.normaliza_grant(csharp)) == len(M.normaliza_grant(gobl)),
   "🥇 csharp y gobl normalizan a la MISMA longitud (10.056 B)")
ok(M.grant_sha(csharp) != M.grant_sha(gobl),
   "🥇🥇 ...y a hashes DISTINTOS: MISMA LONGITUD, CONTENIDO DISTINTO (es `[]` vs `{}` en el apendice)")
ok(M.quita_apendice_apache(csharp) == M.quita_apendice_apache(gobl) == M.normaliza_grant(kosit),
   "🥇🥇🥇 las TRES variantes comparten el MISMO grant operativo 9.007 B / f87b9863f290")
ok(M.grant_sha(texto("eclipxe13/CfdiUtils:LICENSE")) == M.MIT_GRANT,
   "eclipxe13/CfdiUtils (1.111 B): QUINTA confirmacion del grant MIT, quinto tamano crudo")

ok(M.clasifica(texto("odoo/odoo:LICENSE"))[1] == "LGPL-3.0",
   "odoo (56.453*, 43.529 B): la API dice NOASSERTION; los bytes dicen LGPL-3.0")
ok(M.clasifica(texto("invoiceninja/invoiceninja:LICENSE"))[1] == "ELv2"
   and M.puerta_redistribucion(texto("invoiceninja/invoiceninja:LICENSE"))[0] == "DENEGAR",
   "invoiceninja (10.682*): Elastic License 2.0 = FUENTE DISPONIBLE -> DENEGAR, no es open source")
ok(M.grant_sha(texto("aureuserp/aureuserp:LICENSE")) == M.MIT_GRANT,
   "aureuserp (12.431*, 1.077 B): SEXTA confirmacion del grant MIT, sexto tamano crudo")

print("\n4. La puerta falla CERRADO")
ok(M.puerta_redistribucion(None)[0] == "DENEGAR", "sin fichero de licencia -> DENEGAR")
ok(M.puerta_redistribucion("")[0] == "DENEGAR", "fichero vacio -> DENEGAR")
ok(SNAP["OpenPeppol/peppol-bis-invoice-3:NINGUNO"]["texto"] is None,
   "Peppol BIS Billing 3.0: 582 ficheros, CERO ficheros de licencia")
ok(M.puerta_redistribucion(SNAP["OpenPeppol/peppol-bis-invoice-3:NINGUNO"]["texto"])[0] == "DENEGAR",
   "🔴 el Schematron que decide la validez legal de una factura en Belgica -> DENEGAR")
ok(M.puerta_redistribucion("Totalmente libre, haz lo que quieras")[0] == "DENEGAR",
   "prosa tranquilizadora SIN grant -> DENEGAR (el falso positivo peligroso)")

print("\n5. La asimetria del plano: institucional vs comunitario")
INSTITUCIONAL = ["ConnectingEurope/eInvoicing-EN16931:LICENSE.txt",
                 "OpenPeppol/peppol-bis-invoice-3:NINGUNO"]
COMUNITARIO = MITS + ["invopop/gobl:LICENSE", "itplr-kosit/validator:LICENSE",
                      "wmixvideo/nfe:LICENSE", "ZUGFeRD/mustangproject:LICENSE"]
inst = [M.puerta_redistribucion(texto(k))[0] for k in INSTITUCIONAL]
com = [M.puerta_redistribucion(texto(k))[0] for k in COMUNITARIO]
ok(all(v != "PERMITIR" for v in inst),
   f"0 de {len(INSTITUCIONAL)} artefactos INSTITUCIONALES dan PERMITIR: {inst}")
ok(all(v == "PERMITIR" for v in com),
   f"{len(COMUNITARIO)} de {len(COMUNITARIO)} artefactos COMUNITARIOS dan PERMITIR")

print("\n6. Controles negativos — tienen que FALLAR")
ok(M.grant_sha("Permission is hereby granted") != M.MIT_GRANT,
   "un trozo de MIT NO vale como grant MIT")
ok(M.clasifica("MIT License\nCopyright (c) 2026 X")[1] != "MIT",
   "titulo + copyright SIN cuerpo operativo NO clasifica MIT")
ok(M.puerta_redistribucion(texto("TadaSoftware/PyNFe:LICENSE"))[0] == "CONDICIONAL",
   "LGPL-3.0 en producto cerrado -> CONDICIONAL, nunca PERMITIR")
ok(M.puerta_redistribucion(eupl, cerrado=False)[0] == "PERMITIR"
   and M.puerta_redistribucion(eupl, cerrado=True)[0] == "CONDICIONAL",
   "EUPL-1.2 depende de si el producto es cerrado: las dos ramas se comportan distinto")

print(f"\n{'='*66}\nPASS={PASS}  FAIL={FAIL}")
sys.exit(1 if FAIL else 0)
