#!/usr/bin/env bash
# Pase 63 — puerta de calidad. Se escribe y se CORRE antes del commit.
# Cada control que puede auto-corregirse lleva un control negativo que lo hace fallar de nuevo.
cd "$(dirname "$0")/../../.." || exit 2
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
PASS=0; FAIL=0
ok(){ printf "  ✅ %s\n" "$1"; PASS=$((PASS+1)); }
no(){ printf "  🔴 %s\n" "$1"; FAIL=$((FAIL+1)); }
echo "== C1 frontmatter delimitado =="
for f in $FILES; do [ "$(sed -n 1p "$f")" = "---" ] && [ "$(sed -n 5p "$f")" = "---" ] && ok "C1 $f" || no "C1 $f"; done
echo "== C2 industry: technology =="
for f in $FILES; do [ "$(sed -n 2p "$f")" = "industry: technology" ] && ok "C2 $f" || no "C2 $f"; done
echo "== C3 region en vocabulario CERRADO =="
for f in $FILES; do case "$(sed -n 3p "$f")" in "region: North America"|"region: EMEA"|"region: APAC"|"region: LATAM"|"region: Global") ok "C3 $f";; *) no "C3 $f ($(sed -n 3p "$f"))";; esac; done
echo "== C4 updated == hoy =="
for f in $FILES; do [ "$(sed -n 4p "$f")" = "updated: $(date +%Y-%m-%d)" ] && ok "C4 $f" || no "C4 $f"; done
echo "== C5 ningun fichero ENCOGIO respecto a HEAD =="
for f in $FILES; do o=$(git show HEAD:"$f" 2>/dev/null | wc -l); n=$(wc -l < "$f"); [ "$n" -ge "$o" ] && ok "C5 $f ($o->$n)" || no "C5 $f ENCOGIO ($o->$n)"; done
echo "== C6 los 4 bloques regionales del pase 63, CADA UNO DENTRO DE SU PROPIO SPAN =="
python3 -I - <<'PY'
L=open('intel/market.md',encoding='utf-8').read().split('\n')
C={'### North America','### EMEA','### APAC','### LATAM'}
n=0
for i,l in enumerate(L):
    if l.startswith('### Actualización del pase 63'):
        r=next((L[j] for j in range(i-1,-1,-1) if L[j] in C),None)
        claim=l.split('—')[1].split(' en el plano')[0].strip().strip('*')
        print(("  ✅ C6 " if r and claim in r else "  🔴 C6 ")+f"{claim} @ {i+1} dentro de {r}")
        n+=1
print(("  ✅ " if n==4 else "  🔴 ")+f"C6 total bloques = {n}/4")
PY
echo "== C7 cabeceras canonicas UNA sola vez + Opportunities unico =="
for h in "### North America" "### EMEA" "### APAC" "### LATAM"; do c=$(grep -c "^$h\$" intel/market.md); [ "$c" = "1" ] && ok "C7 $h x1" || no "C7 $h x$c"; done
c=$(grep -c '^## Opportunities by region$' intel/market.md); [ "$c" = "1" ] && ok "C7 Opportunities x1" || no "C7 Opportunities x$c"
echo "== C8 trending.md: pase 63 POR ENCIMA de pase 62 =="
for f in agents/trending.md repos/trending.md; do a=$(grep -n '^## 2026-12-23 (pase 63)' "$f"|cut -d: -f1|head -1); b=$(grep -n '^## 2026-12-19 (pase 62)' "$f"|cut -d: -f1|head -1); { [ -n "$a" ] && [ -n "$b" ] && [ "$a" -lt "$b" ]; } && ok "C8 $f ($a < $b)" || no "C8 $f (63@$a 62@$b)"; done
echo "== C9 historia de trending CONSERVADA (cola digerida) =="
for f in agents/trending.md repos/trending.md; do o=$(git show HEAD:"$f" | tail -40 | sha256sum | cut -c1-12); n=$(tail -40 "$f" | sha256sum | cut -c1-12); [ "$o" = "$n" ] && ok "C9 $f cola intacta ($n)" || no "C9 $f cola CAMBIO ($o -> $n)"; done
echo "== C10 CERO filas de cabecera/ejemplo publicadas como dato =="
# C10: el dano real es una fila cuyas CELDAS SON LOS NOMBRES DE LAS COLUMNAS publicada como dato
# (p.ej. "| Nombre | Repo | Licencia |" se compila como una entidad llamada "nombre").
# Una cabecera seguida de separador |---| es LEGITIMA. Y "Nombre"/"—" como VALOR de la primera
# celda es dato legitimo (medido: market.md:10819 y trends.md:10199 son filas de datos reales).
orphan=0
for f in $FILES; do
  while IFS=: read -r ln _; do
    [ -z "$ln" ] && continue
    nxt=$(sed -n "$((ln+1))p" "$f")
    case "$nxt" in *---*) ;; *) echo "     PLANTILLA HUERFANA: $f:$ln"; orphan=$((orphan+1));; esac
  done < <(grep -nEi '^\| *(Nombre|Name|Herramienta) *\| *(Repo|Repositorio) *\| *(Licencia|License) *\|' "$f")
done
[ "$orphan" -eq 0 ] && ok "C10 cero filas plantilla publicadas como dato" || no "C10 $orphan filas plantilla"
# C10c control negativo: una plantilla SIN separador debe ser detectada
tmpd=$(mktemp -d); printf '| Nombre | Repo | Licencia |\nesto no es un separador\n' > "$tmpd/x.md"
pl=$(grep -nEi '^\| *(Nombre|Name|Herramienta) *\| *(Repo|Repositorio) *\| *(Licencia|License) *\|' "$tmpd/x.md" | cut -d: -f1 | head -1)
if [ -n "$pl" ] && ! sed -n "$((pl+1))p" "$tmpd/x.md" | grep -q -- '---'; then ok "C10c control negativo detecta la plantilla plantada"; else no "C10c el control NO detecta la plantilla plantada"; fi
# C10d control negativo inverso: una cabecera CON separador NO debe contarse
printf '| Nombre | Repo | Licencia |\n|---|---|---|\n| algo | url | MIT |\n' > "$tmpd/y.md"
pl2=$(grep -nEi '^\| *(Nombre|Name|Herramienta) *\| *(Repo|Repositorio) *\| *(Licencia|License) *\|' "$tmpd/y.md" | cut -d: -f1 | head -1)
if sed -n "$((pl2+1))p" "$tmpd/y.md" | grep -q -- '---'; then ok "C10d cabecera legitima NO se cuenta"; else no "C10d falso positivo sobre cabecera legitima"; fi
rm -rf "$tmpd"
echo "== C11 toda URL de github anadida este pase, VIVA (ls-remote) =="
git diff HEAD -- $FILES | grep '^+' | grep -oE 'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed 's#https://github.com/##' | sort -u > /tmp/p63_urls.txt
tot=0; live=0
while read -r r; do [ -z "$r" ] && continue; tot=$((tot+1)); if git ls-remote "https://github.com/$r" HEAD >/dev/null 2>&1 && [ -n "$(git ls-remote "https://github.com/$r" HEAD 2>/dev/null)" ]; then live=$((live+1)); else echo "     MUERTO: $r"; fi; done < /tmp/p63_urls.txt
[ "$tot" -gt 0 ] && [ "$tot" = "$live" ] && ok "C11 $live/$tot URLs vivas" || no "C11 $live/$tot URLs vivas"
echo "== C12 CONTROLES NEGATIVOS: deben estar MUERTOS =="
for r in agentsmd/agents-md google/robots-txt citation-file-format/cff-convert editorconfig/spec; do [ -z "$(git ls-remote "https://github.com/$r" HEAD 2>/dev/null)" ] && ok "C12 $r muerto" || no "C12 $r VIVO (control roto)"; done
echo "== C13 GATE DE DOBLE CANAL (el que este pase se gana) + su control POSITIVO =="
if gh api -X GET search/repositories -f q='repo:openai/agents.md' --jq '.items[0].full_name' >/dev/null 2>&1; then no "C13 control positivo NO dispara"; else ok "C13 control positivo dispara (openai/agents.md negado por search/repositories)"; fi
if [ -n "$(git ls-remote https://github.com/openai/agents.md HEAD 2>/dev/null)" ]; then ok "C13b ls-remote SI resuelve la ruta transferida (defecto reproducido)"; else no "C13b ls-remote no resuelve"; fi
echo "== C14 sobre sellado INTACTO =="
s=$(sha256sum compose/predicciones_pase63.md | cut -c1-12)
[ "$s" = "9a84d99e67d3" ] && ok "C14 sello $s" || no "C14 sello $s != 9a84d99e67d3"
cmp -s compose/predicciones_pase63.md /tmp/claude-0/-home-user-globant-kb/a2729465-e030-5549-b5f6-bf85d5da267e/scratchpad/envelope_pase63_offrepo.md && ok "C14b identico a la copia fuera del repo" || no "C14b difiere de la copia fuera del repo"
echo "== C15 control negativo del sello (mutacion de 1 byte DEBE romperlo) =="
t=$(mktemp); cp compose/predicciones_pase63.md "$t"; printf 'x' >> "$t"
[ "$(sha256sum "$t"|cut -c1-12)" != "9a84d99e67d3" ] && ok "C15 mutacion de 1 byte detectada" || no "C15 el sello NO detecta mutacion"; rm -f "$t"
echo "== C16 recuentos MUST reproducibles sobre los espejos descargados =="
S=/tmp/claude-0/-home-user-globant-kb/a2729465-e030-5549-b5f6-bf85d5da267e/scratchpad/specs
[ "$(grep -ow MUST $S/m1_rfc9309.txt | wc -l)" = "23" ] && ok "C16 RFC9309 = 23 MUST" || no "C16 RFC9309 != 23"
[ "$(grep -ow MUST $S/m1_rfc9116.txt | wc -l)" = "41" ] && ok "C16 RFC9116 = 41 MUST" || no "C16 RFC9116 != 41"
[ "$(grep -ow MUST $S/agentsmd_canonical.md | wc -l)" = "0" ] && ok "C16 AGENTS.md = 0 MUST" || no "C16 AGENTS.md != 0"
[ "$(wc -w < $S/agentsmd_canonical.md)" = "323" ] && ok "C16 AGENTS.md = 323 palabras (replica el pase 62)" || no "C16 AGENTS.md palabras != 323"
echo "== C17 los dos espejos RFC siguen BYTE-IDENTICOS =="
cmp -s $S/m1_rfc9309.txt $S/m2_rfc9309.txt && ok "C17 rfc9309 espejos identicos" || no "C17 rfc9309 espejos difieren"
cmp -s $S/m1_rfc9116.txt $S/m2_rfc9116.txt && ok "C17 rfc9116 espejos identicos" || no "C17 rfc9116 espejos difieren"
echo "== C18 sin basura de build en el arbol =="
if git status --porcelain | grep -qE '__pycache__|\.pyc$'; then no "C18 hay __pycache__/.pyc"; else ok "C18 sin pycache"; fi
echo "== C19 serie de ruido: #284-#291 declarada UNA vez en trends.md =="
c=$(grep -c -- '#284–#291' intel/trends.md); h=$(grep -c '^## .*#284–#291' intel/trends.md)
{ [ "$c" = "1" ] && [ "$h" = "1" ]; } && ok "C19 serie x1 y en la cabecera (convencion medida en 3 predecesores)" || no "C19 serie x$c cabecera x$h"
if grep -q 'serie de ruido\|SERIE DE RUIDO' intel/market.md; then no "C19b market.md NO lleva serie de ruido en esta KB"; else ok "C19b market.md sin serie de ruido (convencion de technology)"; fi
echo
echo "RESULTADO: $PASS verdes / $FAIL rojos"
[ "$FAIL" -eq 0 ]
