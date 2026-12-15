# Predicciones selladas — pase 44 (`technology`)

**Sellado:** 2026-12-15, ANTES de la primera `WebSearch`, ANTES del primer `search/code`,
ANTES del primer `git clone`/`git log`/`git ls-remote` y ANTES de medir la señal de la
nominación (espacios de nombres secundarios).

## Qué SÍ sabía al sellar (declarado por obligación 1 — medir la variable independiente antes de sellar)

La **cohorte** está medida y congelada antes de este sello: censo de nombre
`search/repositories q=oscal sort=stars order=desc`, `total_count=1052`, cabeza de 100,
**unidad = repositorios**. De ahí salen **58 dueños distintos** y una **cohorte de 14
agregados con ≥2 artefactos del plano**: `usnistgov` (15), `GSA` (8), `EasyDynamics` (7),
`oscal-compass` (5), `RedHatProductSecurity` (3), y con 2 cada uno `oscal-club`,
`metaschema-framework`, `ethanolivertroy`, `docker-archive`, `brian-ruf`, `awslabs`,
`GoComply`, `GRCEngClub`, `ComplianceAsCode`. **Conozco ya estrellas, licencia declarada
por la API y `pushed_at` de esas 100 filas.** NO he medido aún ningún espacio de nombres
secundario, ningún commit, ninguna licencia por bytes, ninguna región.

⚠️ **Confusión declarada antes de medir:** sé por conocimiento general previo que AWS,
Docker, Red Hat, GSA e IBM mantienen varios espacios de nombres. **Eso contamina mi
predicción a favor de (H1)/(H2) y lo digo aquí para que no se lea como hallazgo.** Lo que
NO sé es cuántos de los 14 lo emiten, ni cuál espacio sostiene la carga.

## Plano (declarado antes de medir)

**OSCAL — evaluación de controles de seguridad legible por máquina** (NIST SP 800-53,
FedRAMP, CIS Controls, ISM australiano, BSI Grundschutz). Censo de virginidad hecho ANTES
de elegirlo sobre `*.md` de esta KB: `OSCAL`=2 (ambas como token suelto de serie de
ruido), `fedramp`=2, `800-53`=0, `trestle`=0, `compliance-as-code`=0,
`compliance as code`=0, `control catalog`=0, `authorization to operate`=0,
`system security plan`=0, `assessment plan`=0, `EUCS`=0, `IRAP`=0, `OSCAL-Reference`=0.
**Preexistentes y declarados: `SBOM`=204, `SPDX`=147, `CSAF`=71, `VEX`=82, `SLSA`=23,
`in-toto`=22, `attestation`=46 ⇒ el plano colinda con el del pase 37 (identidad del
componente) y lo digo antes de medir. `ATO`=2327 y `ENS`=74 son RUIDO DE SUBCADENA
(«dATOs», «sENSor»), no ocurrencias del plano: declarado como defecto de instrumento, no
como contaminación.**

## Pregunta (la nominación §294 del pase 43, cuya ley es portable)

Cuando la señal que decide vive en el **AGREGADO** (el espacio de nombres del dueño) y no
en el **ARTEFACTO** (el repositorio), **¿qué fracción de los agregados la emite siquiera?**

- **(H1) MAYORITARIA** — la mayoría de los agregados con ≥2 artefactos segrega
  explícitamente lo que sostiene de lo que publica.
- **(H2) MINORITARIA PERO RECONOCIBLE** — pocos la emiten, pero quien la emite lo hace de
  forma uniforme ⇒ política condicional escribible en una propuesta.
- **(H3) IDIOSINCRÁTICA** — cada dueño a su manera o no la emite ⇒ no hay política general.

## Predicciones (falsables, con número)

**P1 — HIPÓTESIS GANADORA: (H2).** Predigo que **entre 4 y 7 de los 14** agregados de la
cohorte (28 %–50 %) emiten un espacio de nombres secundario explícito bajo la misma marca.
**Falsada si son ≤3 (⇒H3 por escasez) o ≥8 (⇒H1).**

**P2 — EL TIPO DE DUEÑO CONDICIONA LA EMISIÓN.** Predigo **0 de los 2 agregados de persona
física** (`brian-ruf`, `ethanolivertroy`) emiten la señal, y **≥50 % de los agregados
corporativos o de agencia** sí. ⇒ Si se cumple, la fracción de la nominación **no es una
propiedad del mundo sino del censo**, porque el denominador mezcla personas con empresas.

**P3 — LA CELDA VACÍA (d) SE LLENA.** Predigo que **SÍ aparece** «un dueño que segrega
explícitamente y cuyo espacio secundario está MÁS VIVO que el principal», y predigo que el
caso es **AWS**: `awslabs/mcp-server-for-oscal` (52★) contra `aws/cats` (6★). ⚠️ **Las
estrellas NO son vitalidad: la medición válida es commits y fecha del último commit por
canal `git`.** Falsada si, medido por commits, el espacio primario va por delante.

**P4 — EL CENTRO DEL PLANO ES MUDO.** Predigo que `usnistgov` —el agregado mayor (15
artefactos) y el más estrellado (991★)— **NO emite ningún espacio secundario de marca**
(no existe un `nist-labs`/`nistgov-labs` con artefactos del plano) ⇒ **la señal falta justo
donde está el 15/100 del plano.** Falsada si aparece tal espacio con ≥1 artefacto.

**P5 — FORMA REGIONAL.** Norteamérica domina el plano. **EMEA** presente por Alemania
(BSI Grundschutz: `NTTDATA-DACH`, `bsi-community`). **APAC** presente por Australia
(`AustralianCyberSecurityCentre/ism-oscal` 74★ **y** `bradh/ism-oscal` 10★ — predigo que
el segundo es un espejo de persona física del mismo documento estatal). **LATAM: predigo
0 de 100 en cabeza**, y me obligo a un control intrarregional antes de llamarlo ausencia.
⚠️ Por rama (e): **sin promediar, y tampoco dentro de APAC.**

**P6 — `NOASSERTION` NO SIGNIFICA «SIN LICENCIA».** Predigo que **≥8 de los 15
`usnistgov`** vienen como `NOASSERTION` y que **ninguno está realmente sin licencia**: al
abrirlos por bytes aparecerá una declaración de **obra del gobierno de EE. UU./dominio
público (NIST)**, no una ausencia. Falsada si alguno no trae fichero de licencia alguno.

**P7 — CESIÓN ENTRE ESPACIOS, RÉPLICA DE §286 EN OTRA FAMILIA.** `docker-archive/oscalkit`
(39★, `pushed_at` 2020-04-28) y `GoComply/oscalkit` (23★, 2026-02-01) son **el mismo
árbol**: predigo **primer commit compartido (misma raíz por hash)**, con el espacio
`-archive` declarando la muerte en su propio nombre. ⇒ **Docker emite la señal más
explícita posible: archiva en un espacio aparte.**

**P8 — PATOLOGÍA DEL TOKEN.** Predigo **≥6 de la cabeza de 100 fuera de plano por
subcadena** (ya veo `macOSCalendar`, `iOSCalculatorTutorial`, `RNAndiOSCallEachOther`,
`OSCalculusandAnalysis`) y que al ampliar la cabeza aparece la **marca de móviles
«Oscal» (Blackview)**, ajena al plano.

**P9 — LOS DOS CENSOS NO SON CONMENSURABLES.** Censo de código
`"csrc.nist.gov/ns/oscal"` medido en **FICHEROS** será **≥10×** el censo de nombre medido
en **REPOSITORIOS**, y el ratio **se publicará con la unidad de cada lado o no se
publicará.**

## Ramas indecidibles, TODAS pre-declaradas

**(a)** La cohorte tiene 14 ≥ 3 agregados con ≥2 artefactos ⇒ la rama de escasez **no
aplica**; si al depurar ruido bajara de 3, **se dice que no se responde y NO se cae a (H3)
por defecto**.
**(b)** Obligaciones 3 y 18: **medir si coexistieron** y **si la raíz es compartida** antes
de comparar edades (P7 es justo un caso de raíz compartida).
**(c)** La señal se lee por canal `git` y por `search/users`/`search/repositories`, **nunca
de un README ni de una insignia**. Cabeza declarada: 100, ampliable sólo por obligación 4
(pregunta de existencia).
**(d)** Celda vacía nombrada: ver **P3**. Si no aparece, **eso NO prueba (H1)**.
**(e)** Por región, nunca promediado, **ni dentro de una región**.
**(f)** Canal, unidad, denominador y orden de todo ratio, decididos antes de contar: hecho
en `caja_declarada` y reproducido arriba.
**(g)** **Confusión por persona común**: si una sola persona explica el desenlace (p. ej.
el mismo autor en `usnistgov` y en `metaschema-framework`), **es un individuo y se dice**.
**(h)** Si no hay host primario (vigésimo primer pase), se responde por canal `git`, que
para esta pregunta es primario y suficiente.
**(i)** **Toda ausencia con denominador y unidad.** La puerta lo comprueba como código.
**(j)** 🔴 **La trampa heredada: NO CONFUNDIR UNA POLÍTICA DE EMPRESA CON UNA LEY DEL
MUNDO.** El pase 43 midió 49,2× en UN dueño. Aquí mido **frecuencia sobre 14**, y si la
respuesta es (H2) hay que decir **que es condicional, no universal**.
**(k)** Trampa propia de ESTE pase, nombrada antes de caer en ella: **`usnistgov` aporta
15 de los 100 artefactos; cualquier «fracción de agregados» que pese por artefacto en vez
de por agregado estará dominada por un solo dueño.** La unidad de P1 es **AGREGADOS**, no
repositorios, y así se publicará.
