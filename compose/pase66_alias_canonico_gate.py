#!/usr/bin/env python3
"""
pase66_alias_canonico_gate.py — Resuelve el ESTADO CANONICO de una ruta de GitHub.

NACE DE: la nominacion §494 pedia la TASA BASE de "ceguera de indice". Al medirla se
descubrio que la ceguera medida por el pase 65 NO ES CEGUERA: un 422 de
`repo:<slug>` significa que el slug es un ALIAS (el nombre canonico se movio), y el
indice tiene razon mientras la ruta publicada esta RANCIA.

Clases que emite (y la diferencia entre ellas es el aporte del pase):
  CANONICO        el indice devuelve el propio slug  -> publicable tal cual
  ALIAS           el slug sirve refs, el indice no lo ve, y existe OTRA ruta con el
                  MISMO HEAD SHA -> publicar el nombre NUEVO, no el viejo
  VIVO_SIN_RESOLVER  sirve refs, el indice no lo ve, y no se hallo destino
                  -> INDETERMINADA: estado del instrumento, no del mundo
  SIN_REFS        no sirve refs por el canal git

REGLA DURA (66-L1): un 422 NUNCA se reporta como ausencia. Distinguir
"no encontrado" de "no permitido" / "renombrado" es el objeto de este fichero.
"""
import json
import subprocess
import sys

TIEMPO = 45


def _gh(args):
    try:
        p = subprocess.run(["gh", "api", "-X", "GET", "search/repositories"] + args,
                           capture_output=True, text=True, timeout=TIEMPO)
        return p.stdout
    except Exception:
        return ""


def visible_por_repo(slug):
    """True si `repo:<slug>` devuelve EXACTAMENTE ese slug. 422 -> False, nunca excepcion."""
    out = _gh(["-f", f"q=repo:{slug}", "--jq", ".items[].full_name"])
    return slug.lower() in [l.strip().lower() for l in out.splitlines() if l.strip()]


def head_sha(slug):
    try:
        p = subprocess.run(["git", "ls-remote", "--exit-code",
                            f"https://github.com/{slug}", "HEAD"],
                           capture_output=True, text=True, timeout=TIEMPO)
        if p.returncode == 0 and p.stdout.split():
            return p.stdout.split()[0][:12]
    except Exception:
        pass
    return None


def candidatos_por_nombre(slug, tope=5):
    nombre = slug.split("/")[-1]
    out = _gh(["-f", f"q={nombre} in:name", "-f", "sort=stars", "-f", "order=desc",
               "-f", f"per_page={tope}", "--jq", ".items[].full_name"])
    return [l.strip() for l in out.splitlines() if l.strip()]


def clasificar(slug, sonda_sha=head_sha, sonda_vis=visible_por_repo,
               sonda_cand=candidatos_por_nombre):
    sha = sonda_sha(slug)
    if sha is None:
        return {"slug": slug, "clase": "SIN_REFS", "canonico": None, "sha": None}
    if sonda_vis(slug):
        return {"slug": slug, "clase": "CANONICO", "canonico": slug, "sha": sha}
    for cand in sonda_cand(slug):
        if cand.lower() == slug.lower():
            continue
        if sonda_sha(cand) == sha:
            return {"slug": slug, "clase": "ALIAS", "canonico": cand, "sha": sha}
    return {"slug": slug, "clase": "VIVO_SIN_RESOLVER", "canonico": None, "sha": sha}


def main(argv):
    if not argv:
        print("uso: pase66_alias_canonico_gate.py <slug> [slug...]", file=sys.stderr)
        return 2
    res = [clasificar(s) for s in argv]
    print(json.dumps(res, indent=1, ensure_ascii=False))
    malos = [r for r in res if r["clase"] == "ALIAS"]
    for r in malos:
        print(f"ALIAS: {r['slug']} -> {r['canonico']}", file=sys.stderr)
    return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
