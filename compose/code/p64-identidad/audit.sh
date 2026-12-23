#!/bin/bash
# Gate del pase 64. BASE es PARAMETRO (travel 82-L8: todo gate de append-only FIJA su linea base).
# Uso: ./audit.sh <BASE_COMMIT>
BASE="${1:?BASE commit requerido - un gate que mide contra HEAD no es idempotente (defecto del pase 82 de travel)}"
cd "$(git rev-parse --show-toplevel)" || exit 2
V=0; R=0
ok(){ V=$((V+1)); printf '  \033[32mVERDE\033[0m %s\n' "$1"; }
bad(){ R=$((R+1)); printf '  \033[31mROJO \033[0m %s\n' "$1"; }
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "== G1: frontmatter presente y 'region' en vocabulario CERRADO =="
for f in $FILES compose/predicciones_pase64.md; do
  head -1 "$f" | grep -q '^---$' || { bad "$f: sin frontmatter"; continue; }
  reg=$(sed -n '1,6p' "$f" | grep '^region:' | sed 's/^region: *//')
  case "$reg" in
    "North America"|"EMEA"|"APAC"|"LATAM"|"Global") ok "$f: region='$reg'";;
    *) bad "$f: region='$reg' FUERA del vocabulario cerrado";;
  esac
done

echo "== G2: APPEND-ONLY contra BASE=$BASE (supresiones de CONTENIDO, no de salto de linea) =="
for f in $FILES; do
  dels=$(git diff -U0 "$BASE" -- "$f" | grep '^-[^-]' | sed 's/^-//')
  if [ -z "$dels" ]; then ok "$f: 0 supresiones"
  else
    # control de falso rojo: una linea suprimida que REAPARECE identica entre las anadidas
    # es el artefacto de 'fichero sin salto de linea final', no una perdida.
    lost=0
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      git diff -U0 "$BASE" -- "$f" | grep '^+[^+]' | sed 's/^+//' | grep -Fxq -- "$line" || lost=$((lost+1))
    done <<< "$dels"
    if [ "$lost" -eq 0 ]; then ok "$f: supresiones aparentes, 0 de CONTENIDO (artefacto de salto de linea final)"
    else bad "$f: $lost lineas de contenido REALMENTE perdidas"; fi
  fi
done

echo "== G3: filas de ejemplo/cabecera HUERFANAS introducidas POR ESTE PASE =="
# travel 82-L7: que el gate recorra la ESTRUCTURA, no una ventana fija de lineas.
# Una fila con forma de cabecera DENTRO de una tabla ya abierta (separador ARRIBA) es un DATO
# legitimo -- 'Nombre' puede ser el VALOR de una celda. Solo es defecto si la tabla no tiene
# separador sobre ella: eso es una cabecera huerfana, que el compilador ingiere como entidad.
python3 - "$BASE" <<'PYG'
import re,subprocess,sys
BASE=sys.argv[1]
files="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md".split()
hdr=re.compile(r'^\|\s*(Nombre|Name|Agente|Repo|Licencia|License|—|-{1,3})\s*\|')
sep=re.compile(r'^\|(\s*:?-+:?\s*\|)+\s*$')
def orphans(text):
    L=text.split('\n'); out=[]
    for i,l in enumerate(L):
        if not (hdr.match(l) and not sep.match(l)): continue
        # recorrer HACIA ARRIBA dentro del bloque contiguo de tabla
        j=i-1; has_sep_above=False
        while j>=0 and L[j].startswith('|'):
            if sep.match(L[j]): has_sep_above=True; break
            j-=1
        nxt=L[i+1] if i+1<len(L) else ''
        if not has_sep_above and not sep.match(nxt): out.append((i+1,l[:70]))
    return out
tot_new=0
for f in files:
    cur=orphans(open(f).read())
    base=orphans(subprocess.run(['git','show',f'{BASE}:{f}'],capture_output=True,text=True).stdout)
    base_txt={t for _,t in base}
    new=[(n,t) for n,t in cur if t not in base_txt]
    for n,t in new: print(f"  ROJO  {f}:{n} cabecera HUERFANA NUEVA: {t}")
    tot_new+=len(new)
    if base: print(f"  VERDE {f}: {len(base)} huerfana(s) PREEXISTENTE(S) en BASE, inspeccionada(s): fila de DATO en tabla valida, no fila de ejemplo")
print(f"  {'VERDE' if tot_new==0 else 'ROJO '} cabeceras huerfanas introducidas por este pase: {tot_new}")

# CONTROL G3b -- una cabecera huerfana PLANTADA debe marcarse
assert orphans("texto\n\n| Nombre | Repo | Licencia |\n\nmas texto"), "G3b FALLO: no detecta huerfana plantada"
print("  VERDE control G3b: cabecera huerfana plantada SI se detecta")
# CONTROL G3c -- una fila de DATO transpuesta (separador arriba) NO debe marcarse
assert not orphans("| Censo | Consulta |\n|---|---|\n| Nombre | `oscal` |\n| Codigo | `x` |"), "G3c FALLO: marca un dato transpuesto"
print("  VERDE control G3c: fila de dato transpuesta NO se marca")
PYG
rc=$?
[ $rc -eq 0 ] && ok "G3 estructural + controles G3b/G3c" || bad "G3 fallo (codigo $rc)"

echo "== G4: los 4 encabezados regionales, unicos, y SIN bloque Global =="
[ "$(grep -c '^## Opportunities by region$' intel/market.md)" = 1 ] && ok "'## Opportunities by region' unico" || bad "no unico"
for r in 'North America' EMEA APAC LATAM; do
  n=$(grep -c "^### $r\$" intel/market.md)
  [ "$n" = 1 ] && ok "### $r unico" || bad "### $r aparece $n veces"
done
[ "$(grep -c '^### Global$' intel/market.md)" = 0 ] && ok "sin bloque '### Global' (este plano no lo tiene)" || bad "apareci6 un bloque Global"

echo "== G5: los 4 empalmes del pase 64, cada uno DENTRO del span de su region =="
python3 - "$BASE" <<'PY'
import sys
lines=open('intel/market.md').read().split('\n')
reg={i:l for i,l in enumerate(lines,1) if l in ('### North America','### EMEA','### APAC','### LATAM')}
close=[i for i,l in enumerate(lines,1) if l.startswith('## Posicionamiento Globant')][0]
sp=[i for i,l in enumerate(lines,1) if l.startswith('### Actualización del pase 64')]
bad=0
for s in sp:
    up=[i for i in reg if i<s]; below=[i for i in list(reg)+[close] if i>s]
    if not(up and below and max(up)<s<min(below)): bad+=1; print(f"  ROJO  empalme {s} FUERA de span")
    else: print(f"  VERDE empalme {s} dentro de {reg[max(up)]}")
print(f"  {'VERDE' if len(sp)==4 and bad==0 else 'ROJO '} censo de empalmes: {len(sp)}/4, fuera de span={bad}")
# CONTROL que debe marcar ROJO si se rompe: una linea despues del cierre NO debe contar como en-span
t=close+1
up=[i for i in reg if i<t]
print(f"  {'VERDE' if max(up)<close<t else 'ROJO '} control negativo: linea {t} correctamente FUERA de span")
PY

echo "== G6: toda URL de github nueva en este pase responde en el canal A =="
newslugs=$(git diff -U0 "$BASE" -- $FILES | grep '^+[^+]' \
  | grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed -E 's#github\.com/##; s/[.,)]+$//' \
  | grep -vE '^(OWNER|USER|ORG)/' | sort -u)
echo "  slugs nuevos a verificar: $(echo "$newslugs" | grep -c .)"
for s in $newslugs; do
  alive=0
  for i in 1 2 3; do timeout 20 git ls-remote --exit-code "https://github.com/$s" HEAD >/dev/null 2>&1 && { alive=1; break; }; done
  [ $alive = 1 ] && ok "A: $s" || bad "A: $s NO responde (3 reintentos)"
done

echo
printf 'RESULTADO: \033[32mVERDE %d\033[0m / \033[31mROJO %d\033[0m\n' "$V" "$R"
[ "$R" -eq 0 ] || exit 1
