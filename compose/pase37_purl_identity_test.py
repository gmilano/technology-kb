"""Arnes del motor de identidad del pase 37. `cd compose && python3 -I pase37_purl_identity_test.py`

Afirma TRES cosas distintas y las cuenta por separado:
  1. Que los tres ficheros de licencia REALES medidos convergen al grant publicado
     por la flota (1.020 B / fe2a9817987f) tras el normalizador corregido.
  2. Que las dos comprobaciones (grant / atribucion) son INDEPENDIENTES: hay ficheros
     que pasan la primera y fallan la segunda, y es el caso mayoritario del plano.
  3. Que `canoniza_purl` es idempotente y consistente — NO que sea conforme a ECMA-427.
Mas controles negativos que tienen que FALLAR.
"""

import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import pase37_purl_identity as M

PASS = FAIL = 0
def ok(cond, etiqueta):
    global PASS, FAIL
    if cond:
        PASS += 1; print(f"  ok   {etiqueta}")
    else:
        FAIL += 1; print(f"  FAIL {etiqueta}")

# Los tres ficheros reales, transcritos con el prefijo/forma EXACTOS medidos.
CUERPO = (
    "Permission is hereby granted, free of charge, to any person obtaining a copy of\n"
    "this software and associated documentation files (the \"Software\"), to deal in\n"
    "the Software without restriction, including without limitation the rights to\n"
    "use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of\n"
    "the Software, and to permit persons to whom the Software is furnished to do so,\n"
    "subject to the following conditions:\n\n"
    "The above copyright notice and this permission notice shall be included in all\n"
    "copies or substantial portions of the Software.\n\n"
    "THE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR\n"
    "IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS\n"
    "FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR\n"
    "COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER\n"
    "IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN\n"
    "CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.\n"
)
def _comenta(texto):
    """Prefija CADA linea con '# ', como el LICENSE real de purl-spec."""
    return "".join(("# " + l) if l.strip() else "#\n" for l in texto.splitlines(True))

SPEC = _comenta("SPDX-License-Identifier: MIT\nCopyright (c) the purl authors\n\n"
                + CUERPO
                + "\nVisit https://github.com/package-url/purl-spec and https://packageurl.org for support\n")
PYTHON = "Copyright (c) the purl authors\n\n" + CUERPO
JAVA = "MIT License\n\n" + CUERPO

print("1) Convergencia del grant — tres ficheros, tres veredictos de la API, UN grant")
for nombre, fichero, texto, api in (
    ("purl-spec", "LICENSE", SPEC, "NOASSERTION"),
    ("packageurl-python", "mit.LICENSE", PYTHON, None),
    ("packageurl-java", "LICENSE", JAVA, "MIT"),
):
    v = M.veredicto(fichero, texto)
    ok(v["grant_bytes"] == M.MIT_GRANT_BYTES,
       f"{nombre}: grant = {M.MIT_GRANT_BYTES} B (medido {v['grant_bytes']})")
    ok(v["grant_sha12"] == M.MIT_GRANT_SHA12,
       f"{nombre}: grant sha = {M.MIT_GRANT_SHA12} (medido {v['grant_sha12']})")
    ok(v["grant_ok"], f"{nombre}: las DOS constantes de la flota coinciden")
    ok(M.MEDIDO[f"package-url/{nombre}" if nombre != "purl-spec" else "package-url/purl-spec"]["api_github"] == api,
       f"{nombre}: el veredicto de la API registrado es {api!r}")

print("\n2) Las dos comprobaciones son INDEPENDIENTES")
a_spec = M.comprueba_atribucion(SPEC)
a_java = M.comprueba_atribucion(JAVA)
ok(a_spec["presente"] and not a_spec["tiene_ano"], "purl-spec: hay atribucion y NO hay ano")
ok(a_spec["titular_es_colectivo"], "purl-spec: el titular es un COLECTIVO ('the purl authors')")
ok(not a_spec["completa"], "purl-spec: grant perfecto, atribucion INCOMPLETA")
ok(not a_java["presente"], "packageurl-java: NO hay linea de atribucion en absoluto")
ok(not a_java["completa"], "packageurl-java: el unico que la API bendice es el mas debil")
ok(M.veredicto("LICENSE", JAVA)["grant_ok"] and not a_java["completa"],
   "la primera comprobacion pasa y la segunda falla: son independientes")

print("\n3) purl — idempotencia y consistencia (NO conformidad con ECMA-427)")
casos = [
    ("pkg:PyPI/Django@5.0", "pkg:pypi/django@5.0"),
    ("pkg:pypi/package_url@1.0", "pkg:pypi/package-url@1.0"),
    ("pkg:npm/%40babel/core@7.0.0", "pkg:npm/%40babel/core@7.0.0"),
    ("pkg:maven/org.apache.commons/io@1.3.4", "pkg:maven/org.apache.commons/io@1.3.4"),
    ("pkg:golang/GitHub.com/Gorilla/mux@v1.8.0", "pkg:golang/github.com/gorilla/mux@v1.8.0"),
    ("pkg:deb/debian/curl@7.50.3-1?B=amd64&a=source", "pkg:deb/debian/curl@7.50.3-1?a=source&b=amd64"),
    ("pkg:generic/x@1#./a/../b", "pkg:generic/x@1#a/b"),
]
for entrada, esperado in casos:
    got = M.canoniza_purl(entrada)
    ok(got == esperado, f"canoniza({entrada!r}) -> {got!r}")
    ok(M.canoniza_purl(got) == got, f"idempotente sobre {got!r}")

print("\n4) Reconciliacion — los cuatro casos del plano")
ok(M.reconcilia({"purl": "pkg:PyPI/Django@5.0"})["emparejable"], "purl presente -> emparejable")
ok(M.reconcilia({"purl": "pkg:PyPI/Django@5.0"})["clave"] == "pkg:pypi/django@5.0",
   "la clave de emparejamiento va canonizada")
r = M.reconcilia({"cpe": "cpe:2.3:a:djangoproject:django:5.0:*:*:*:*:*:*:*"})
ok(not r["emparejable"] and r["via"] == "cpe", "solo cpe -> NO automatizable")
ok(not M.reconcilia({})["emparejable"], "sin identificador -> no es un fallo de herramienta")
ok(M.reconcilia({"purl": "no-es-un-purl", "cpe": "cpe:2.3:a:x:y:1:*:*:*:*:*:*:*"})["via"] == "cpe",
   "purl invalido degrada a cpe en vez de mentir")

print("\n5) CONTROLES NEGATIVOS — tienen que fallar")
neg = 0
for mal in ("", "   ", "django@5.0", "http://pypi.org/django", "pkg:pypi"):
    try:
        M.canoniza_purl(mal); print(f"  FAIL el control {mal!r} NO fallo"); FAIL += 1
    except (M.PurlInvalido, AttributeError):
        neg += 1; PASS += 1; print(f"  ok   el control {mal!r} falla como debe")
# Un grant alterado NO debe pasar la primera comprobacion.
alterado = JAVA.replace("without restriction", "with restriction")
if not M.veredicto("LICENSE", alterado)["grant_ok"]:
    neg += 1; PASS += 1; print("  ok   un grant con UNA palabra cambiada NO pasa")
else:
    FAIL += 1; print("  FAIL un grant alterado paso")

print(f"\nPASS={PASS}, FAIL={FAIL}, controles_negativos={neg}")
raise SystemExit(1 if FAIL else 0)
