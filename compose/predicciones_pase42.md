# Predicciones selladas — pase 42 (2026-12-15)

**Plano:** la **AUTENTICACIÓN DEL REMITENTE DE CORREO** y la seguridad de su transporte
(SPF / DKIM / DMARC / ARC / MTA-STS / TLS-RPT / DANE / BIMI).

**Virginidad del plano, medida ANTES de elegirlo** (obligación: nombrar la ley, no el ejemplo):
14 de 15 tokens del plano devuelven **0 ocurrencias** en los 8 ficheros de esta KB —
`DMARC` · `DKIM` · `SPF` · `BIMI` · `DANE` · `MTA-STS` · `TLS-RPT` · `parsedmarc` ·
`opendmarc` · `rspamd` · `postfix` · `ARC-Seal` · `bulk sender` · `p=reject` = **0**
(el único no nulo es `correo`, 24, que es la palabra castellana y no el plano).
Unidad: **ocurrencias de cadena, canal `grep -roiF` sobre `*.md`, denominador 8 ficheros.**

**Ley nominada que respondo (no el ejemplo):** *¿existe una señal EX ANTE, legible el día en que
un repositorio se publica y antes de que se acumule actividad, que distinga un repositorio que su
dueño OPERA de uno que meramente PUBLICÓ?*

⚠️ **Esta nominación YA FUE RESPONDIDA por el pase 40 de esta misma KB** (`H3_POR_DISJUNCIÓN`:
el aparato es legible el día 1 pero no separa; la dependencia entrante separa pero no es legible
el día 1). **Lo que sello aquí no es la pregunta: es su RÉPLICA INDEPENDIENTE en un plano virgen.**
Un veredicto medido en UN plano (RPKI) es exactamente lo que la meta-lección prohíbe citar como
ley. **Si la disjunción sobrevive en un segundo plano sin parentesco, es ley; si se rompe, el
pase 40 midió una propiedad de su plano y no del mundo.**

**Sellado:** 2026-12-15T00:49Z — **antes** de la primera `WebSearch`, del primer `search/code`
y de **toda** medición del brazo dependiente (la SUERTE de los repositorios de la cohorte:
ni estrellas, ni `pushed_at`, ni recuento de commits, ni último commit).

## Disciplina de proyección declarada

`search/repositories` devuelve la suerte en el mismo JSON que la identidad. Por eso **toda**
consulta de cohorte se proyectó con `--jq` a **`full_name` · `created_at` · `license.spdx_id`**
y nada más. **No he visto una sola estrella ni un solo `pushed_at` de la cohorte antes de este
sello.** Es auditable: las órdenes están en el historial de la sesión.

## Variable independiente, MEDIDA ANTES DE SELLAR (obligación 1)

Cohorte **declarada por nombre antes de medir suerte**, 11 repositorios, 3 dueños, canal `git`
(`clone --filter=blob:none --no-checkout` + `log --reverse` + `ls-tree`), **cero código de
terceros ejecutado**:

| Repositorio | raíz `git` | `created_at` API | primer committer |
|---|---|---|---|
| `EFForg/starttls-everywhere` | 2014-06-04 | 2014-06-12 | `jsha@eff.org` |
| `EFForg/starttls-backend` | 2018-02-26 | 2018-05-01 | `sydney@eff.org` |
| `EFForg/starttls-policy-cli` | 2018-03-06 | 2018-09-27 | `sydli@stanford.edu` |
| `EFForg/starttls-frontend` | 2018-04-30 | 2018-04-30 | `vivian@eff.org` |
| `trusteddomainproject/OpenDKIM` | 2009-07-16 | 2017-09-14 | `root` |
| `trusteddomainproject/OpenDMARC` | 2012-02-25 | 2017-09-14 | `msk@opendkim.org` |
| `trusteddomainproject/OpenARC` | 2016-02-11 | 2016-02-12 | `msk@blackops.org` |
| `trusteddomainproject/miltertools` | 2026-05-26 | 2026-05-26 | `github@gushi.org` |
| `cisagov/trustymail` | 2017-06-27 | 2017-06-28 | `h-m-f-t@users.noreply.github.com` |
| `cisagov/cyhy-mailer` | 2017-11-24 | 2017-11-24 | `maverick@maverickdolphin.com` |
| `cisagov/trustymail_reporter` | 2018-01-09 | 2018-01-09 | `jeremy.frasier@beta.dhs.gov` |

🔴 **La obligación 18 del pase 41 PAGA ANTES DEL SELLO, y paga el doble.** `OpenDKIM` y
`OpenDMARC` figuran **creados el MISMO DÍA** (2017-09-14) en la API, y por eso los elegí como
par controlado. **Por canal `git` nacen con 2 años y 7 meses de diferencia (2009-07-16 vs
2012-02-25), y la fecha de la API es la de la IMPORTACIÓN, no la del nacimiento.** El par
«mismo día» **no existe**: era un artefacto de la mudanza desde CVS. **Diferencia máxima
medida entre los dos canales en esta cohorte: `OpenDKIM`, 8 años y 2 meses.**

**N declarado por adelantado (rama c):** la señal se lee del **árbol del PRIMER commit**
(`ls-tree -r --name-only`), con el **tercer commit** como secundario, **nunca** de un README,
una insignia, una release ni la API.

**Aparato en el nacimiento, ya medido (esto es la variable independiente, no la suerte):**
de los 11, **exactamente UNO** trae aparato de despliegue en su primer commit:
**`cisagov/trustymail_reporter` — `Dockerfile` en el árbol raíz.** Los otros diez traen código,
`README`, `.gitignore`, `LICENSE`, autotools (`miltertools`) o un esquema SQL suelto
(`OpenDMARC`: sólo `db/schema.mysql`). **Ninguno de los 11 trae CI en el primer commit.**

🔴 **Y un hallazgo de INSTRUMENTO que ya puedo declarar, porque es independiente de la suerte:**
el árbol raíz de `OpenDKIM` son **nueve ficheros `CVSROOT/`** (`checkoutlist`, `commitinfo`,
`config`, `cvswrappers`, `editinfo`, `notify`, `rcsinfo`, `taginfo`, `verifymsg`): **no es un
árbol de autor, es el directorio administrativo de CVS.** La señal «aparato al nacer» **no es
débil ahí: es INDEFINIDA**, porque no hay nacimiento que leer.

## Cohortes de coexistencia, declaradas ANTES de medir (rama b, obligación 3)

- ✅ **`EFForg` 2018**: `starttls-backend` · `starttls-policy-cli` · `starttls-frontend`
  nacen en **9 semanas** (2018-02-26 → 2018-04-30). **Coexisten: par controlado válido.**
- ✅ **`cisagov` 2017-18**: `trustymail` · `cyhy-mailer` · `trustymail_reporter` nacen en
  **6,5 meses**. **Coexisten: par controlado válido.**
- 🔴 **`trusteddomainproject` NO ES PAR CONTROLADO y lo declaro antes de medir:** sus cuatro
  repos se reparten **17 años** (2009 · 2012 · 2016 · 2026). Comparar `OpenDKIM` con
  `miltertools` **mide ÉPOCA, no aparato.** Se usará como plano, nunca como par.
- 🔴 **`EFForg/starttls-everywhere` (2014) queda FUERA del par** por la misma razón: está a
  3 años y 8 meses del trío de 2018.

## Confusión por dueño común, declarada (rama g)

`msk@` firma el primer commit de **`OpenDMARC` Y de `OpenARC`** (`msk@opendkim.org`,
`msk@blackops.org`: **dos dominios, una persona**). Cualquier parecido entre esos dos repos está
**confundido por autor común**, y lo digo antes de medirlo. Además, `sydli@stanford.edu` firma
`starttls-policy-cli` desde un dominio **que no es el del dueño**.

## Las predicciones

**P42-1 — La disjunción del pase 40 SOBREVIVE, pero por una razón distinta.** Predigo
`H3`, y predigo que la vía será **otra**: no la disjunción legible/predictivo del pase 40, sino
que el aparato **separará por DUTY (qué hace el repo) y no por FATE (si lo operan)**. Concretamente:
el único que trae `Dockerfile` es un **generador de informes**, y un generador de informes trae
`Dockerfile` porque *se ejecuta en lote*, no porque su dueño lo opere.

**P42-2 — LA CELDA VACÍA, nombrada antes de abrirla (rama d).** «Un repositorio que trae
despliegue en su primer commit y muere igual.» **Predigo que está OCUPADA y que la ocupa
`cisagov/trustymail_reporter`** — es decir, predigo que el único H1-positivo de la cohorte
**está muerto**. Si lo está, **(H1) queda ACOTADA con n=1/1: el 100 % de los H1-positivos de
este plano murieron.** ⚠️ Si está vivo, **(H1) no queda probada**, sólo no refutada aquí.

**P42-3 — El par controlado existe SÓLO en Norteamérica.** Predigo **0 dueños con ≥2 repos
de mismo deber y coexistentes** en EMEA, APAC y LATAM en este plano. Los dos pares que tengo son
`EFForg` (San Francisco) y `cisagov` (Washington): **ambos Norteamérica, y uno es el regulador.**
Unidad: **dueños, no repositorios.** ⚠️ Si aparece un par en EMEA (candidatos que NO he medido:
`internetstandards`, `postalsys`, `Mailhardener`), **la predicción cae y lo diré.**

**P42-4 — El regulador de este plano publica, y lo que publica es CC0.** `cisagov` ya aparece
con **CC0-1.0** en los tres. Predigo que **se confirma por bytes** y que será **la única familia
de dominio público del plano**, igual que `usdot-jpo-ode/wzdx` en `travel`. **Canal declarado
(obligación 17): longitudes y hashes por canal `git` (`cat-file blob`), nunca por HTTP.**

**P42-5 — `NOASSERTION` volverá a ser un error de la API, no del repositorio.** `OpenDMARC`,
`OpenDKIM` y los tres `starttls-*` de EFF salen `NOASSERTION`. Predigo que **al abrir el fichero
por bytes, ≥3 de los 5 resultan licencias libres identificables** por precedencia de cláusula
(heredada del pase 40). **Predigo BSD-3-Clause o similar en los `trusteddomainproject`.**

**P42-6 — Agentes autónomos en el plano: CERO.** Cuarto pase consecutivo prediciendo lo mismo.
Predigo que **ningún repositorio del plano contiene un agente que DECIDA una política de correo**
(cambiar `p=none`→`p=reject`), y que lo que existe son **analizadores de informes**. Unidad:
**repositorios con bucle de decisión, denominador = la cabeza que mida.**

**P42-7 — Ruido de tokens.** Predigo **sucios** (<0,50 en plano): `dkim` (ya vi
`DKImagePickerController`, un selector de imágenes de iOS, en su cabeza), `bimi` (ya vi
`BIMiconToolbar`, `BiMix`, `bimifc`: **BIM es *Building Information Modeling***), `spf`, `dane`
(nombre de persona), `arc`. Predigo **limpios** (≥0,50): `dmarc`, `parsedmarc`, `opendmarc`,
`mta-sts`, `tls-rpt`. **La regla de la palabra ACUÑADA del pase 41 lo predice: `parsedmarc` y
`opendmarc` son acuñadas; `arc` y `spf` son siglas de tres letras.**

**P42-8 — Acreditación (obligación 20).** Predigo que **la fracción del corpus sin acreditar
por correo (`gmail`/`noreply`/`root`/dominio personal) superará el 30 %** — ya veo `root` sin
dominio en `OpenDKIM`, `maverick@maverickdolphin.com` en un repo FEDERAL y
`h-m-f-t@users.noreply.github.com` en otro. **El correo del committer acredita menos en este
plano que en `travel`, y declaro el denominador: commits de los 11 repos de la cohorte.**

**P42-9 — Cifra de mercado.** Predigo que **la categoría «email authentication» SÍ tiene cifra
autónoma publicada** (a diferencia del pase 40 y como el 41), por existir un mercado DMARC-as-a-
service con vendedores nombrados. ⚠️ Si la cifra existe sólo como «email security» (categoría
que la engloba y la supera), **publicaré que la cifra autónoma NO existe y no inventaré una.**

**P42-10 — Host primario.** Decimoséptimo pase: predigo **sin host primario de regulador**
(ni EUR-Lex, ni el texto de la BOD 18-01 de CISA, ni los requisitos de remitente masivo de
Google/Yahoo/Microsoft descargados directamente). Si se cumple, **la mitad legal de este pase es
SECUNDARIA y lo diré en el encabezado, no en una nota al pie.**

## Ramas indecidibles, TODAS pre-declaradas

- **(a)** Si los pares controlados no sobreviven a la verificación por bytes, **la réplica no se
  responde: se dice que no se responde.** **No se cae a (H3) por defecto.**
- **(b)** Coexistencia ya declarada arriba, con los dos repos excluidos por época.
- **(c)** N = primer commit (tercero como secundario), **canal `git`, nunca README ni insignia.**
- **(d)** Celda vacía nombrada en P42-2 **antes** de abrirla.
- **(e)** **Por región, nunca promediado.**
- **(f)** Canal de censo y **unidad de todo ratio** decididos antes de contar; y **canal de toda
  longitud y todo hash** (obligación 17).
- **(g)** Confusión por autor común, declarada arriba (`msk@`).
- **(h)** Si no hay host primario, respondo por canal `git`, **primario y suficiente** para esta
  pregunta: el aparato vive en el árbol.
- **(i)** **Toda ausencia con denominador y unidad.** La puerta lo comprueba como código.
- **(j)** 🔴 **Trampa propia de este pase, declarada:** `archived` no es muerto y un árbol raíz
  importado no es un nacimiento. **Si el árbol raíz es una importación (CVS, SVN, tarball), la
  señal ex ante NO es débil: es INDEFINIDA, y debe contarse aparte, con su denominador.**
