---
industry: technology
region: Global
updated: 2026-12-24
---

## 2026-12-24 (pase 66) — **la «ceguera de índice» del pase 65 NO EXISTE: un 422 de `repo:<slug>` significa ALIAS, y 7 de 8 rutas «ciegas» se resolvieron a su nombre nuevo con el MISMO HEAD SHA**

🥇🥇🥇 **Esto refuta el titular del pase anterior de esta misma KB, y lo refuta con su propio método.** El
pase 65 publicó que «el índice de GitHub pierde el buque insignia y conserva los satélites», con
`ROCm/ROCm`, `dbt-labs/dbt-core`, `block/goose` e `intel/cve-bin-tool` como casos. Este pase los persiguió uno
por uno:

| Ruta | `repo:` solo | `ls-remote` | Destino con el MISMO SHA |
|---|---|---|---|
| `facebook/react` | **422** | vivo | **`react/react`** (251.514★) |
| `All-Hands-AI/OpenHands` | **422** | vivo | **`OpenHands/OpenHands`** (96.256★) |
| `block/goose` | **422** | vivo | **`aaif-goose/goose`** (58.161★) |
| `intel/cve-bin-tool` | **422** | vivo | **`ossf/cve-bin-tool`** (1.834★) |
| `great-expectations/great_expectations` | **422** | — | **`fivetran/great_expectations`** (12.008★) |
| `SciPhi-AI/R2R` | **422** | — | **`ehl-markets/R2R`** (8.152★) |
| `horilla-opensource/horilla` | **422** | vivo | **`horilla/horilla-hr`** (1.577★) |

🔑 **El índice no perdía nada: el índice tenía RAZÓN y la ruta publicada estaba RANCIA.** El 422 dice
literalmente «*no existe **o no tienes permiso***», y el pase 65 lo leyó como ausencia. **Séptima pasada
consecutiva de esta flota con el defecto en el instrumento — y la primera en que el instrumento defectuoso
era el TITULAR del pase anterior.**

⚠️ **Lo que se corrige en las filas publicadas:** `OpenHands` se publica desde hoy como
**`OpenHands/OpenHands`** y `goose` como **`aaif-goose/goose`**. Los listados «top agents 2026» del buscador
—todos los consultados— siguen publicando las rutas viejas.

**Nuevo en el plano de agentes esta semana, con licencia leída en bytes:** `browser-use/browser-use`
(124.252★, **MIT**), `bytedance/deer-flow` (86.755★, **MIT**), `crewAIInc/crewAI` (62.208★, **MIT**).
🔴 **Y tres desmentidos:** **AutoGPT NO es MIT** (doble licencia, `LICENSE` de 8.542 B), **Dify NO es
Apache-2.0** (licencia propia, 1.801 B) y **`microsoft/autogen` está ARCHIVADO con un `LICENSE` que es
CC-BY-4.0**, una licencia de contenido sobre un repo de software.

## 2026-12-24 (pase 65) — **el índice de GitHub guarda los repos SATÉLITE de un dueño y omite su BUQUE INSIGNIA: `ROCm/ROCm`, `dbt-labs/dbt-core`, `block/goose` e `intel/cve-bin-tool` están VIVOS y son INVISIBLES**

🥇🥇🥇 **TITULAR — LA CEGUERA DEL CANAL B TIENE FORMA, Y LA FORMA ESTÁ SESGADA JUSTO HACIA LO QUE UNA
KB MÁS QUIERE CITAR.**

El pase 64 publicó una tabla 2×2 (`64-L3`) que leía el **422** de `search/repositories` como *«el repo
se fue; el dueño sigue ahí»*. Este pase la **refuta con el contraejemplo más limpio posible** y después
mide **por qué**.

**El contraejemplo:** `repo:facebook/react` → **422**. `git ls-remote` de esa misma ruta → **sirve
`HEAD` 599f5cd0**. Un repositorio de 240.000 estrellas, en su casa canónica, invisible al canal B.

**El control discriminante que separa «renombrado» de «ausente del índice»** — se pregunta al índice
por el nombre **bajo su propio dueño visible**:

| consulta | el índice devuelve | y **NO** devuelve |
|---|---|---|
| `user:ROCm ROCm in:name` | `legacy-rocm-build`, `rocm-systems`, `rocm-libraries`, `hip`, `aiter` | **`ROCm/ROCm`** |
| `user:dbt-labs dbt-core in:name` | `dbt-core-bundles`, `snowflake-tpcds-core`, `core-cloud-coalesce-24` | **`dbt-labs/dbt-core`** |
| `user:block goose in:name` | `goose-plugins`, `goose2`, `goose-discord`, `goose-mobile-demo…` | **`block/goose`** |
| `user:intel cve-bin-tool in:name` | `cve-bin-tool-action` | **`intel/cve-bin-tool`** |
| `user:openai agents.md in:name` | **VACÍO** | — |
| `user:facebook react in:name` | **VACÍO** (`user:facebook` = **1** repo, de **9** estrellas) | — |
| `user:deltachat deltachat-core-rust in:name` | **VACÍO** | — |

⇒ **`65-L1`: en todos los casos medidos el índice conserva los DERIVADOS y pierde el ORIGINAL — el
repo cuyo nombre es la raíz de los otros.** Los dueños están vivos y bien indexados
(`intel` = 1.355 repos, `dbt-labs` = 325, `ROCm` = 303, `block` = 143, `openai` = 251): **la ceguera no
es del dueño, es del buque insignia.**

🥇🥇 **Y eso INVIERTE la sospecha sellada en §486.** La nominación supuso *«los grandes se TRANSFIEREN
más, porque se mudan a organización propia»*. Medido: los grandes **DESAPARECEN DEL ÍNDICE** más.
**Mismo observable, causa opuesta** — y por eso `65-P2` falló: la discordancia de
`agents/top.md`+`repos/foundations.md` (**1,96 %**) y la del resto (**1,80 %**) son **indistinguibles**,
porque los dos grupos citan buques insignia por igual.

### Tres modos de ceguera, no uno
| modo | señal | ejemplo medido |
|---|---|---|
| **repo invisible, dueño visible** | `repo:` 422 · `user:` N grande | `ROCm/ROCm` (dueño: 303 repos) |
| **dueño entero en 422** | `user:` **422** | `great-expectations`, `SciPhi-AI`, `horilla-opensource` |
| **dueño colapsado a 1** | `user:` = 1 y es un pecio | `facebook` → `facebook.github.io`, 9★ |

### `G64-3` queda RESUELTO, y en un estado que el pase 64 no ofrecía
`GreenAlgorithms/green-algorithms-tool` **sirve `HEAD` 4856e531**. No está transferido ni muerto:
está **VIVO E INVISIBLE**. El pase 64 ofrecía dos casillas y la realidad usó una tercera.

### Lo que esto obliga
🔑 **`65-L2` — PARA TODA LA FLOTA: ninguna fila se marca muerta, transferida ni rancia por AUSENCIA en
un canal de búsqueda. La ausencia es una PREGUNTA.** Instrumento que lo impone:
`compose/pase65_ceguera_de_indice_gate.py`, **VERDE 14/0**, con controles negativos que exigen que la
puerta **jamás** devuelva «MUERTA» — su vocabulario de estados ni siquiera contiene esa palabra.

## 2026-12-23 (pase 64) — **el censo de doble canal encontró 4 transferencias confirmadas por SHA idéntico, y de paso pilló a MI PROPIO instrumento declarando muerto al repo nº3 del vertical**

🥇🥇🥇 **TITULAR — LA NOMINACIÓN DE §472 SE EJECUTÓ ENTERA Y SU UMBRAL SE CUMPLIÓ, PERO EL HALLAZGO
MÁS CARO ES SOBRE EL INSTRUMENTO DE ESTE PASE, NO SOBRE EL MUNDO.**

Se extrajeron **1.707 slugs distintos** de los 8 ficheros canónicos y se pasó **el 100 %** por el
canal A (`git ls-remote`). El censo tardó **35 s con paralelismo 14**. Resultado crudo: 1.696 vivos,
11 muertos. **Y uno de esos 11 era `NousResearch/hermes-agent`, publicado en `agents/top.md` como
fila viva MIT con 265.593★ y rotulado «el #3 del vertical por estrellas».**

🔴 **Era un FALSO NEGATIVO MÍO.** Re-medido con 3 reintentos secuenciales: **`A1:ALIVE A2:ALIVE
A3:ALIVE`, `B:total=1`, 275.712★, `pushed_at` = hoy.** El repo está perfectamente vivo; lo que falló
fue **mi censo de un solo disparo a 14 hilos en paralelo**.

| Lección | Medida |
|---|---|
| Un `ls-remote` paralelo de un disparo | **≥ 1 falso MUERTO en 1.707** (tasa ≥ 0,06 %) |
| El mismo slug con 3 reintentos secuenciales | **3/3 vivo** |
| Coste si se hubiera publicado | habría marcado muerto **el repo de 275.712★ del vertical** |

⇒ **`64-L1`: un veredicto de MUERTE exige reintento secuencial; un veredicto de VIDA no.** El error
es asimétrico y sólo se equivoca en una dirección. **La prisa del censo sólo mata, nunca resucita.**

## Las 4 transferencias, confirmadas por SHA idéntico

De una **muestra aleatoria declarada de 200** de los 1.696 vivos, **5 dieron discordancia A✅/B422**.
Cuatro se resolvieron como **TRANSFERENCIA**, comparando el HEAD de las dos rutas **en la misma
ventana**:

| Ruta publicada en esta KB | Casa actual | Veredicto |
|---|---|---|
| `All-Hands-AI/OpenHands` | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | ✅ **mismo HEAD** — MIT, 96.192★ |
| `Egonex-AI/Understand-Anything` | [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | ✅ **mismo HEAD** — MIT, 97.478★ |
| `CycloneDX/cdxgen` | [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen) | ✅ **mismo HEAD** — Apache-2.0, 1.165★ |
| `openwallet-foundation/askar` | [digital-credential-frameworks/askar](https://github.com/digital-credential-frameworks/askar) | ✅ **mismo HEAD** — Apache-2.0, 89★ |
| `GreenAlgorithms/green-algorithms-tool` | **no hallada** (el dueño vive y tiene 1 repo, `GreenMetaData`) | ⚠️ sin resolver |

**Control negativo corrido:** `CycloneDX/cdxgen` contra `OpenHands/OpenHands` ⇒ **HEAD distinto**,
como debe ser. El discriminante no dice «sí» a cualquier par.

🔴 **`64-P3` SALE REFUTADA, y es la que enseña.** Sellé que *la mayoría de los discordantes serían
MUERTES, no transferencias* — y es **4 de 5 transferencias**. **La obligación de método 75 está bien
nombrada y yo estaba equivocado.** El pase 63 la nació con un solo caso y la nominación pedía
falsarla; la falsación salió a favor del pase 63.

⚠️ **REFINAMIENTO OBLIGATORIO DE LA LEY DE `travel` 82 («el discriminante barato es COMPARAR EL
HEAD»): el HEAD SE MUEVE.** Medido en vivo: `CycloneDX/cdxgen` dio `918a3f76159e` al principio del
pase y `a4686f5f8aa4` veinte minutos después — **un push real a mitad de medición**. Las dos rutas
siguen coincidiendo porque **se leen en la misma ventana**. ⇒ **`64-L2`: comparar HEADs es válido
sólo si se leen SIMULTÁNEAMENTE; una discrepancia entre ventanas distintas NO es prueba de identidad
distinta.** (4 lecturas seguidas después: estable 4/4.)

## Altas reales de este pase: 4 filas, todas con licencia leída del fichero

| Agente | Repo | Licencia (del FICHERO) | ★ | Región | Por qué entra |
|---|---|---|---|---|---|
| **OpenHands** | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | **MIT** — 1.096 B, título «The MIT License (MIT)» | 96.192 | Global | Agente de codificación autónomo. **Es la casa ACTUAL de la fila que esta KB publicaba como `All-Hands-AI/OpenHands`** |
| **Understand-Anything** | [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | **MIT** — 1.111 B, **DOS titulares** | 97.478 | Global | `pushed_at` = hoy. **Encontrado por la AUDITORÍA, no por los listicles** |
| **OpenAI Agents SDK (Python)** | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | **MIT** — 1.063 B | 31.515 | Global | **Única alta que SÍ vino de las 4 búsquedas globales del encargo** |
| **vn-law-check** | [mhfed/vn-law-check](https://github.com/mhfed/vn-law-check) | **MIT** — 1.356 B, **la API dice `NOASSERTION`** | 550 | **APAC** | Verificador de cumplimiento legal vietnamita. **Es el sustrato APAC que `64-P7` predijo inexistente** |

🔴 **SEGUNDA INSTANCIA EN ESTA KB DE «FICHERO DICE MIT / API DICE `NOASSERTION`»** (`vn-law-check`
se suma a `hermes-agent`, ya documentado). **Dos de dos veces la API es la que se equivoca.**
Leer la licencia del fichero no es purismo: es el único canal que ha acertado siempre aquí.

## El cero que vale más que las altas

🥇 **`stale github url checker` = 0 repos. Cero.** La herramienta que habría encontrado las ~42 rutas
rancias que esta KB publica **no existe en GitHub**. `link rot checker` = 12, y su cabeza tiene
**2★**. ⇒ El verificador de doble canal que este pase corrió **es IP publicable de Globant**, no una
utilidad interna: ver `Receta 148`.

---
*Append-only. No reescribir las secciones de arriba: agregar una nueva fechada.*

## 2026-12-23 (pase 63) — **el validador del documento con 41 `MUST` tiene 8★, y el del plano RFC 2119 entero tiene UNA ESTRELLA: la densidad normativa no recluta verificadores**

🥇 **Lo que este pase añade al tier de agentes es un CERO, y es un cero informativo.**
Se censó el plano de la verificación de conformidad y **no contiene ni un agente**: las diez piezas
reales son parsers, linters y Actions deterministas. Cero LLM, cero bucles de decisión.

| Probe | `total_count` | Lectura |
|---|---|---|
| `rfc2119` | **21** | El vocabulario que gobierna casi todo estándar de internet tiene **21 repos**, techo **20★**. |
| `normative requirements linter` | **0** | Cero. |
| `conformance` | 15.558 | En sentido, pero agnóstico de industria (`test262`, `epubcheck`, `sonobuoy`). |
| `security.txt generator validator` | **3** | **Tres repos para un RFC con 41 `MUST`**; el mayor, 8★. |

🥇🥇 **EL CONTRASTE QUE ORDENA EL PASE.** `RFC 9116` (`security.txt`) tiene **41 `MUST`** y
**3 validadores, máximo 8★**. `AGENTS.md` tiene **0 `MUST`** y **1.460.224 ficheros**.
**Y el plano de aserciones RFC 2119 — el metaplano, el que convierte un `MUST` en código —
depende de `wmfs/j2119`, MIT, VIVO (push 2026-12-21) y con 1★**, porque el de AWS
(`awslabs/j2119`, Apache-2.0, 11★) **lleva parado desde junio de 2024.**

🔴 **Trampa de familia, medida y no heredada:** `editorconfig-checker` publica cuatro
implementaciones por el mismo dueño; **las de Go, PHP y JS leen `MIT` y la de Python lee
`NOASSERTION`.** Mismo gremio, misma organización, y una pierde la concesión. **No se incluyó como
fila usable y se dice por qué.**

⛔ **Saturado, no reabrir:** todo el plano de instrucción de agente (§465 del pase 62).

## 2026-12-19 (pase 62) — **el «estándar» que gobierna 1.421.312 ficheros no dice `MUST` ni una vez: 323 palabras, cero RFC 2119, y aun así tiene más herramientas ejecutables que el plano que SÍ tiene definición formal**

🥇🥇🥇 **El titular del pase, y refuta una hipótesis que esta KB llevaba tres pases construyendo.**
El pase 60 midió un plano **sin método** (adopción ~0). El pase 61 midió un plano **con método
publicado y aceptado** (OSAID + MOF) y **sin obligado** → adopción ~0, **1 clasificador vivo de 72★**.
De ahí salió §442: *lo que falta es el OBLIGADO QUE PAGA*, y §457 mandó la pregunta a `education`.

**Este pase mide la celda opuesta y EXTREMA: coste de incumplimiento EXACTAMENTE CERO** — no hay ley,
no hay regulador, no hay acreditación que perder, no hay multa, no hay pliego. Resultado:

| | pase 61 (`OSAID`/`MOF`) | pase 62 (`AGENTS.md`) |
|---|---|---|
| ¿Método publicado? | **SÍ**, definición formal con criterios de conformidad | **SÍ**, pero son **323 palabras y CERO palabras RFC 2119** |
| ¿Obligado que paga? | **NO** | **NO, y ni siquiera existe regulador** |
| Adopción medida | **≤ 2** repositorios citan el método | 🔴 **1.421.312 ficheros** (`filename:AGENTS.md`) |
| Capa ejecutable | **1** clasificador vivo, **72★** | **≥ 6** validadores vivos, **140★–1.744★**, 4 empujados HOY |

⇒ 📌 **`62-L1`: la hipótesis del «obligado que paga» NO explica nada, y no hace falta esperar a
`education` para saberlo. La variable que SÍ ordena los tres planos es la CANTIDAD DE CONTENIDO
NORMATIVO DEL MÉTODO, y la relación es INVERSA: cuanto más especifica un método, menos se adopta y
menos herramienta genera.** La razón es mecánica y se puede decir en una frase: **un método con
criterios de conformidad crea trabajo de verificación que nadie está obligado a pagar; un método que
sólo fija un NOMBRE DE FICHERO no crea ninguno, y por eso su coste de adopción es cero.**

🔴 **Y la ironía que lo cierra: `rulesync`, la pieza que de verdad hace interoperar el plano, no la
escribió ningún fabricante ni ninguna fundación — es de un `User`, es MIT, soporta 15 formatos y se
empujó el mismo día de este pase.** La interoperabilidad del plano la resolvió un conversor de
terceros, **no el estándar**.

### 🔴 Dos defectos de instrumento, y los DOS fallan en dirección permisiva

**1. `filename:` y `path:` NO son sinónimos, y el factor es 9.475×.**
`filename:AGENTS.md` = **1.421.312** · `path:AGENTS.md` = **150**. Las dos consultas parecen la misma
pregunta y no lo son. **Peor: la restricción de orden del sobre se sostiene bajo una y se INVIERTE
bajo la otra** — bajo `filename:` el orden `AGENTS.md > CLAUDE.md > .cursorrules > .clinerules`
se cumple 4 de 4 (1.421.312 > 1.148.928 > 32.000 > 5.352); bajo `path:` el ÚLTIMO pasa a ser el
PRIMERO (`.clinerules` 9.616 > `.cursorrules` 444 > `AGENTS.md` 150 > `CLAUDE.md` 97).
⇒ 📌 **`62-L2`: una restricción de orden NO es propiedad del mundo, es propiedad del par
(mundo, operador de consulta). Mi propio sobre eligió `path:` y habría publicado 150.**

**2. Un cuerpo de RECHAZO es *truthy*, y eso convierte un test de AUSENCIA en uno de PRESENCIA.**
`gh api repos/{owner}/{repo}/contents/{nombre} --jq '.name'` sobre un repositorio fuera del ámbito de
la sesión devuelve el cuerpo de rechazo con **`exit 0`**. En bash `[ -n "$cuerpo" ]` es **verdadero**
⇒ mi censo informó que **los 11 nombres de licencia existían en los 4 repositorios**, `LICENSE` *y*
`LICENCE` *y* `UNLICENSE` a la vez. **Publicaría «tiene licencia» sobre repositorios sin licencia.**
🟢 **El instrumento que discrimina es `git clone --depth 1` + listar la raíz**, y con él el censo real
es **6 de 8 SIN fichero de licencia**. Ver §460.

### Las piezas del plano, verificadas con `git ls-remote` y no con `curl -sI`

| Pieza | ★ | Licencia | `pushed_at` | Qué es |
|---|---|---|---|---|
| [agentsmd/agents.md](https://github.com/agentsmd/agents.md) | 26.120 | MIT | 2026-09-10 | el «estándar» — 323 palabras, 0 RFC 2119, `Copyright (c) 2025 OpenAI`, donado a LF/Agentic AI Foundation |
| [dyoshikawa/rulesync](https://github.com/dyoshikawa/rulesync) | 1.744 | MIT | 2026-12-19 | conversor entre 15 formatos de fabricante |
| [sno-ai/mda](https://github.com/sno-ai/mda) | 618 | Apache-2.0 | 2026-05-26 | superconjunto formal de Markdown para agentes |
| [itsthecsguy/ratchet](https://github.com/itsthecsguy/ratchet) | 588 | MIT | 2026-12-19 | barandillas → comprobaciones deterministas |
| [agent-sh/agnix](https://github.com/agent-sh/agnix) | 524 | Apache-2.0 | 2026-12-19 | *linter* + LSP, 7 formatos |
| [hermes-labs-ai/lintlang](https://github.com/hermes-labs-ai/lintlang) | 157 | Apache-2.0 | 2026-12-19 | *linter* de instrucciones, *prompts* y herramientas MCP |
| [alint-dev/alint](https://github.com/alint-dev/alint) | 140 | MIT | 2026-12-17 | cadena estilo ESLint sobre código generado |

🔴 **CERO de las siete es un agente. La capa agéntica de este plano es CERO y es consecuencia del
hallazgo, no una laguna del censo:** sin especificación no hay conformidad que razonar, sólo
coherencia interna que comprobar — y eso se hace con una máquina determinista.

## 2026-12-19 (pase 61) — **el gremio que clasifica licencias es el que peor publica la suya: 9 de 10 del censo verificador sin licencia usable, y el único clasificador vivo del plano tiene 72★**

**El plano de la semana es la CLASE DE APERTURA DE LOS PESOS:** quién puede de verdad construir
producto sobre un modelo que el mercado llama «open source».

**La capa que clasifica, medida entera (consulta literal al lado, obligación 59):**
`model openness in:name` = **6** repositorios **en todo GitHub**, y sólo **uno** está vivo y es
ejecutable: **[lfai/model_openness_tool](https://github.com/lfai/model_openness_tool)** — **MIT**,
**72★**, `archived=false`, `pushed_at` **2026-12-16**, PHP, `HEAD` `d86c328fc26e`. Implementa el
**Model Openness Framework** de LF AI & Data (3 clases, 16–17 componentes).

🔴 **Y el segundo clasificador del plano está ARCHIVADO:**
[google/licenseclassifier](https://github.com/google/licenseclassifier), **Apache-2.0**, **351★**,
`archived=true`, `pushed_at` **2026-02-18**.

🥇🥇 **LA IRONÍA REFLEXIVA, CON LOS DOS DENOMINADORES DECLARADOS:**
- de las **6** entradas de `model openness in:name`: **3 sin fichero de licencia = 50 %**;
- del top-10 por ★ de `license classifier in:name`: **8 `NONE` + 1 `NOASSERTION` = 9 de 10 = 90 %**.

🔴 **`license classifier in:name` = 224 y SU TOP-10 ES 10 DE 10 MATRÍCULAS DE COCHE** —
`license-plate-state-classifier`, `US-license-classifier` y **cinco copias del mismo taller**
*«WORKSHOP — License Plate Detection using OpenCV and Haar Cascade Classifier»*. El único de
software libre es `AvishrantsSh/GoLicense-Classifier` (**MIT, 1★, parado desde 2021-08-12**).
⇒ 📌 **Ruido SEMÁNTICO puro: la obligación 72 mide 1/100 de contaminación por dueño y NO LO VE.**

🔑 **La pieza que nadie mira y decide todo:**
[licensee/licensee](https://github.com/licensee/licensee) — **MIT, 922★, vivo (2026-12-14)**. **Es
el gem de Ruby que produce el campo `license.spdx_id` que esta KB lleva 53 pases citando y cazando
en falso.** Compara el FICHERO de licencia contra textos conocidos ⇒ **no puede ver, por
construcción, una licencia de pesos que viva en otro fichero.** La explicación mecánica de
`NOASSERTION` estaba disponible todo este tiempo, en 1.098 bytes de licencia MIT.

⛔ **Capa agéntica del plano: CERO, y es un cero medido.** Ninguna de las 11 piezas reales es un
bucle de decisión. **Nadie ha publicado un agente que lea un modelo y DECIDA si puede usarse
comercialmente.**

## 2026-12-19 (pase 60) — **`in:name` NO filtra por nombre de repositorio sino por `owner/repo`: 60 pases de censos de esta KB llevan dentro los repos de cualquier dueño cuyo login contenga el término, y el defecto sólo muerde a los censos DE UN SOLO TOKEN**

**El hallazgo de la semana no está en el plano, está en el INSTRUMENTO con el que esta KB lleva 60
pases midiendo planos**, y se publica con control y denominador.

🔴 **La prueba, reproducible en dos consultas:** `locuslab in:name` → **81 repositorios**, encabezados
por [locuslab/TCN](https://github.com/locuslab/TCN) (**4.583★**), **cuyo nombre de repositorio no
contiene «locuslab» por ninguna parte**. El término casó contra el **dueño**. Control del mismo signo:
`Deep-unlearning in:name` → **34**, y `user:Deep-unlearning` devuelve esos mismos repos
(`smol-audio` 424★, `nano-cohere-transcribe` 46★, `Finetune-Voxtral-ASR` 39★…), **todos de
reconocimiento de voz y ninguno del plano**.

📊 **Contaminación MEDIDA sobre los 100 primeros de cada censo**, contando cuántos casan **sólo** por
el dueño:

| Consulta literal | Total | Muestra | Casan sólo por dueño | % |
|---|---|---|---|---|
| `unlearning in:name` | **1.916** | 100 | **9** | **9,0 %** |
| `machine unlearning in:name` | **587** | 100 | **0** | **0 %** |
| `membership inference in:name` | **291** | 100 | **0** | **0 %** |
| `differential privacy in:name` | **1.058** | 100 | **0** | **0 %** |

📌 **Y de ahí sale la ley, que es falsable y barata de comprobar: `in:name` contamina SÓLO los censos
de UN SOLO TOKEN, porque un login de dueño no puede contener un espacio.** Los censos de dos o más
palabras de esta KB están **protegidos por construcción**; los de un token —`spoon` (26.406, pase 59),
`opencl` (66.405, pase 58), `cuda`, `qwac`, `etias`— **están expuestos y hay que auditarlos
comprobando que el segmento `.name` contiene el término**, porque **GitHub no ofrece un calificador
«sólo nombre de repositorio»**.

🥇 **Y el mismo ensanchamiento de UN TOKEN refutó mi propia conclusión del plano.** El censo
pre-declarado `machine unlearning in:name` (587) **no contiene** la única pieza viva del plano:
[locuslab/open-unlearning](https://github.com/locuslab/open-unlearning) (**637★**, MIT,
`Organization`, *push* **2026-12-13**) sólo aparece bajo `unlearning in:name`. ⇒ **El censo estrecho
fabricaba la conclusión «este plano no tiene biblioteca ejecutable», y la fabricaba mi instrumento.**
**Las implementaciones se llaman como el MÉTODO (`Unlearn-Saliency`, `Unlearn-Sparse`,
`Unlearn-Simple`), no como el CAMPO** — por eso el censo del campo no las ve.

🔴 **Tercer hecho del instrumento, y corrige la obligación 69.** La búsqueda de
`repo:Simon007-heiyewuxing/awesome-machine-unlearning` —un homónimo con el título IDÉNTICO al de la
cabeza— **no devuelve nada**, y sin embargo `git ls-remote` le da `HEAD` **`4ea021baa9f1`** frente a
**`446092d5362f`** de `tamlhp`. ⇒ **Un fallo de `search/repositories` tiene AL MENOS DOS causas:
renombrado (misma `HEAD`) y homónimo no indexado (`HEAD` distinta), y lo que las separa es comparar la
`HEAD`, no el código de error.** Caso de renombrado del mismo pase, con las dos `HEAD` medidas:
`facebookresearch/opacus` y `meta-pytorch/opacus` dan **ambas `df040e4a1594`** ⇒ **el mismo
repositorio** (1.977★, Apache-2.0, vivo 2026-09-24).


## 2026-12-19 (pase 59) — **el motor es Apache-2.0 y la receta que cobra el encargo NO lo es: la ASF la clasifica como Category X y Spring Tools 5.0 retiró por ella el soporte de actualización de Spring**

**Lo nuevo de esta semana en la capa agéntica del plano de la reescritura determinista**, y lo
primero es que **la capa agéntica casi no existe**: lo que el censo llama «agente de refactor» son
**paquetes de instrucciones**. Dos de las seis filas agénticas reales **no contienen programa**.

**Censo agéntico, cada cifra con su cadena literal** (obligación 59):

| Consulta literal | Total | Qué hay de verdad en la cabeza |
|---|---|---|
| `refactoring agent in:name,description` | **1.047** | 🔴 La 1.ª por estrellas es `ciembor/agent-rules-books` (3.527★), **un libro de reglas de prompt sin relación con refactorizar** |
| `code migration agent in:name,description` | **612** | La 1.ª es `AvdLee/Swift-Concurrency-Agent-Skill` (1.744★), **una `SKILL.md`** |
| `modernization agent in:name,description` | **596** | Cabeza compartida con material de taller de Microsoft |

🥇🥇🥇 **EL MOVIMIENTO QUE DECIDE UN ENCARGO, Y ESTÁ EN FUENTE PRIMARIA, NO EN PRENSA.**
`openrewrite/rewrite` —el motor— es **Apache-2.0** (4.045★). Pero **las recetas que ejecutan la
migración que un cliente paga NO lo son**: `rewrite-spring` (407★), `rewrite-migrate-java` (167★) y
`rewrite-static-analysis` (63★) llevan **Moderne Source Available License**, leída en su propio
fichero (`LICENSE/moderne-source-available-license.md`), **no inferida del campo `license` de la
API**, que sólo dice `NOASSERTION`.

🔴 **Y la limitación operativa, citada literal, es exactamente el negocio de un estudio:**
> «You may not and will not make the functionality of the Software or a Modified version available to
> third parties as a service … offering a product or service, the value of which derives to any
> extent from the value of the Software»

⚠️ **El fichero NOMBRA A TRES COMPETIDORES POR SU NOMBRE** como ejemplos de terceros prohibidos:
**Sourcegraph Batch Changes · Amazon Q Code Transformer · Broadcom Application Advisor.** **Primera
licencia que esta KB registra en 59 pases que enumera a sus rivales dentro del texto legal.**

🥇🥇 **DOS CONSECUENCIAS YA MATERIALIZADAS, AMBAS EN EL RASTREADOR DEL PROYECTO AFECTADO:**
- **`spring-projects/spring-tools#1443`, CERRADO el 2026-01-26:** *«we removed the direct upgrade
  support for Spring applications and therefore do not include `rewrite-spring` anymore»*. **El
  tooling oficial de Spring RETIRÓ el soporte de actualización de Spring por la licencia.** El cambio
  de licencia fue el **2024-12-13**.
- **`apache/wicket#2115`:** la **ASF clasifica la Moderne Source Available License como Category X**
  (prohibida) y sólo la acepta como dependencia **opcional**; y **el SBOM del proyecto la seguirá
  listando como Category X** porque no sabe distinguir «opcional».

⇒ 📌 **Para Globant esto NO es una nota de licencia, es una restricción de ENTREGA:** se puede usar el
motor Apache-2.0 y escribir recetas propias; **no se puede facturar la ejecución de las recetas de
Moderne como servicio al cliente.** Y si el cliente genera SBOM —cosa que esta KB ya mide en otro
plano— **aparecerá Category X en su inventario.**

**Controles negativos inventados, escritos SIN URL a propósito** (la auditoría del 58 cazó uno propio
escrito CON URL): `control-inventado-59a`, `reescritor-que-no-existe-59b`,
`equivalencia-fantasma-59c`. **Los tres dan MUERTO por `git ls-remote`.**
**25 repositorios VIVOS por `git ls-remote` en la misma tanda.**

## 2026-12-19 (pase 58) — **el segundo fabricante financió la portabilidad y después la mandó retirar; el nombre canónico de su pila es un repositorio `legacy` ARCHIVADO que `ls-remote` da por vivo**

**Controles negativos inventados antes de registrar nada, escritos SIN URL a propósito** para que
ninguna auditoría posterior los lea como hallazgo: `control-inventado-58a` **MUERTO** ·
`control-muerto-58b` **MUERTO** · `portabilidad-inexistente-58c` **MUERTO** (**3/3**), contra
**7 repositorios VIVOS por `git ls-remote` en la MISMA tanda** (mitigación de `58-P6` cumplida:
ningún cero se leyó sin un control vivo al lado).

🥇 **Lo nuevo de la semana en este plano, con su fecha y su clase de fuente:**

| Qué | Cuándo | Clase de fuente | Por qué importa |
|---|---|---|---|
| [`AMD-Ecosystem/moat`](https://github.com/AMD-Ecosystem/moat) empujado | **2026-12-19** (hoy) | 🟢 medición propia | **Agentes que portan CUDA→ROCm/HIP**, MIT, **65★**. Es el único agente propiamente dicho del plano |
| [`antirez/ds4`](https://github.com/antirez/ds4) empujado | **2026-12-19** (hoy) | 🟢 medición propia | **24.805★ MIT**, un fuente para **Metal + CUDA + ROCm**. La portabilidad existe y la escribe un individuo |
| Backend **CUDA Tile IR** para Triton (NVIDIA) | 2026, *incubator* | 🟡 blog del fabricante | 🔴 **El fuente Python no cambia y el destino deja de ser neutral.** Soporte inicial sólo Blackwell |
| *Benchmark* reproducible de *kernels* Triton **entre fabricantes** (Red Hat) | **2026-02-12** | 🟡 blog corporativo | Concluye que **mantener kernels Triton a mano no escala** entre modelos y silicios que cambian rápido |
| CANN de Huawei «open source completado» | **2026-02-13** (prensa) y HUAWEI CONNECT **2026-09** | 🟡 prensa + fabricante | 🔴 **Se publicó en GitCode, NO en GitHub** ⇒ un censo de GitHub **subestima APAC estructuralmente** (`G58-3`). Huawei declara **61 % de desarrolladores externos**: cifra de fabricante, no verificada |
| [`uxlfoundation/oneAPI-spec`](https://github.com/uxlfoundation/oneAPI-spec) **archivado** | **2026-09-09** | 🟢 medición propia | **216★, ARCHIVADO y SIN fichero de licencia** bajo 9 nombres probados: el organismo neutral publica su especificación sin licenciarla |

⚠️ **Y el aviso que vale más que la tabla:** quien busque «el repositorio de ROCm» encontrará
`github.com/ROCm/ROCm`, recibirá **VIVO** de `git ls-remote`, y estará mirando
`ROCm/legacy-rocm-build` —**ARCHIVADO**— porque **las dos URL comparten la misma `HEAD`**
(`63fd8390bf645ae3c0c715537025137127f892e3`). **Comprobación barata y local: dos nombres con la misma
`HEAD` son el mismo repositorio.**


## 2026-12-19 (pase 57) — **la capa del REGISTRO DEL AI ACT: el nombre del plano es INMEDIBLE (`act` cuela `action`/`actual`/`active`/`actors`), y el unico reloj abierto del art. 19 delega la exigibilidad en una primitiva CERRADA que viene apagada**

**Controles negativos inventados antes de registrar nada:** `gmilano/control-muerto-57a` **MUERTO** ·
`gmilano/control-muerto-57b` **MUERTO** · `gmilano/control-inventado-57c` **MUERTO** (3/3), contra
**23 repositorios VIVOS por `git ls-remote` en la MISMA tanda** (mitigacion de `57-P6` cumplida:
ningun cero se leyo sin un control vivo al lado).

🔴 **EL NOMBRE DEL PLANO NO SE PUEDE CENSAR, Y ES UNA ESPECIE DE MINA NUEVA.**
`ai act in:name` = **10.700**, pero **9 de los 10 primeros por estrellas estan FUERA DE PLANO**:
`AI-Agent-In-Action` (1.389★), `ActionAI` (816★), `actual-ai` (560★), `agents-in-action` (318★),
`agent-actors` (275★), `active-call` (204★), `actionow` (163★), `ai-action` (146★). El unico
genuino de la cabeza es `awesome-eu-ai-act` (159★), **que es una LISTA, no una implementacion**.
⇒ **`act` no es subcadena de `action`: es su RAIZ, y ademas es un verbo ingles comun.** Las minas
que esta flota lleva seis pases catalogando eran de SUBCADENA (`qwac`⊂`qwack`, `sign`⊂`design`);
**esta es de RAIZ sobre un termino legal de tres letras.** 🟢 **Discriminador: el GUION.**
`eu-ai-act in:name` = **665 con cabeza limpia** (`aiact` 239 · `euaiact` 39 · `"ai act"` 2.622).

### Filas del plano normativo — **8 filas reales, 8 dueños distintos, cero filas de ejemplo**

| Repo | Licencia (leida del FICHERO) | ★ | Dueño | Push | Que hace, y que NO |
|---|---|---|---|---|---|
| [systima-ai/aiact-audit-log](https://github.com/systima-ai/aiact-audit-log) | **MIT** (1.064 B / 168 pal.) | 9 | Organization | 2026-09-28 | 🥇 **La unica pieza abierta del plano que implementa el PLAZO.** `retention.minimumDays = 180`, etiquetado por ella misma *"Article 19 floor"*. ⚠️ La exigibilidad la delega en **S3 Object Lock, APAGADO por defecto** |
| [SonnyLabs/EU_AI_ACT_MCP](https://github.com/SonnyLabs/EU_AI_ACT_MCP) | **Apache-2.0** (13.575 B) | 35 | Organization | 2025-12-17 | Servidor MCP sobre el texto del AI Act. **Sin push en 12 meses** mientras el plazo del anexo III se movia |
| [miles2005-web/eu-ai-act-legal-rag-prototype](https://github.com/miles2005-web/eu-ai-act-legal-rag-prototype) | **MIT** (1.068 B / 169 pal.) | 33 | User | 2026-08-02 | RAG sobre el articulado. **Prototipo declarado como tal en su propio nombre** |
| [artemhobotun/EU-AI-Act-Toolkit](https://github.com/artemhobotun/EU-AI-Act-Toolkit) | **MIT** (1.071 B / 169 pal.) | 20 | User | 2026-12-02 | Kit de clasificacion de riesgo. Vivo este mes |
| [ark-forge/mcp-eu-ai-act](https://github.com/ark-forge/mcp-eu-ai-act) | **MIT** (1.065 B / 168 pal.) | 12 | Organization | 2026-12-08 | Segundo MCP del articulado, **mas reciente y mas vivo que el de 35★** |
| [padosoft/laravel-ai-act-compliance](https://github.com/padosoft/laravel-ai-act-compliance) | **Apache-2.0** (11.357 B) | 6 | Organization | 2026-12-13 | Paquete Laravel. **La unica pieza del plano atada a un framework de aplicacion** |
| [s4nkar/KlarKI-EU-AI-Act-compliance-auditor](https://github.com/s4nkar/KlarKI-EU-AI-Act-compliance-auditor) | **MIT** | 5 | User | 2026-08-01 | Auditor de cumplimiento |
| [GenAI-Gurus/awesome-eu-ai-act](https://github.com/GenAI-Gurus/awesome-eu-ai-act) | **CC0-1.0** (7.049 B) | 159 | Organization | 2026-12-17 | 🔴 **La CABEZA del plano por estrellas es una LISTA.** CC0 no es licencia de software: **no hay nada que compilar aqui** |

**Concentracion de dueño (obligacion 62): 8 filas / 8 dueños = 1,00 fila por dueño.**
🔴 **Esto REFUTA `57-P9`, que predijo ≥ 2 filas del mismo dueño.** En `ai-act-compliance in:name` la
cabeza de 12 da **10 `User` / 2 `Organization`** y **ninguna supera 7★**. ⇒ 📌 **Nadie es dueño de
este plano: esta perfectamente disperso entre individuos, y esa dispersion es el hallazgo, no el ruido.**

⚠️ **Lo que NINGUNA de las 8 filas hace: emitir el log desde el sistema de IA en produccion.**
Siete de las ocho razonan SOBRE el texto del reglamento (RAG, MCP, checklist, clasificador de
riesgo); **solo `aiact-audit-log` escribe un registro.** El plano esta poblado de lectores de la ley
y tiene **un unico escritor**.

---

## 2026-12-19 (pase 56) — **la capa de la REVOCACIÓN: 12 filas, 5★ en total, 33 % permisiva — y un tercio del censo lo publica UN SOLO dueño con nombres sellados por reloj**

**Total del plano: 5★ sobre 12 filas** (`agent revocation in:name` **12** · `credential revocation
in:name` **8** · `token revocation in:name` **20** · `revocation in:name` **434** — las cuatro
consultas que las produjeron, al lado, obligación 59).
**Controles negativos inventados antes de registrar nada:** `gmilano/control-muerto-56a` y
`-56b` ⇒ **2 de 2 MUERTOS** por `git ls-remote`.

🥇 **Lo nuevo de esta semana no es una fila: es que el plano no tiene población.** Frente a los
**6.459★ / 13 filas** del modelo firmado (pase 55) y los **13.684★ / 10 filas** del pago agéntico
(pase 54), la revocación entrega **5★ sobre 12 filas**. **Es el plano más pequeño que ha medido esta
KB en 56 pases**, y por tres órdenes de magnitud.

🔴 **Y el censo está contaminado de una especie que esta KB no había nombrado: la AUTOSIEMBRA DE
TERCEROS.** Cuatro de las doce filas son del dueño `rohanarun`, con nombres terminados en
`-20260825-191441`, `-20260825-191741`, `-20260826-004140` y `-20260914`: **marca de reloj en el
nombre, 0★, sin fichero de licencia**. Dos más son `artifact` y `supplement` del mismo paper
(`lifeiliu/ictai2026-...`). ⇒ **8 dueños para 12 repositorios; 3 filas con contenido independiente.**
⇒ 📌 **Obligación nueva: todo censo publica su CONCENTRACIÓN DE DUEÑO, porque N repositorios de un
mismo dueño son 1 observación, no N.**

🥇🥇 **El titular de la semana, y es de estándar, no de repositorio: la pieza que arreglaría esto
CADUCÓ.** `draft-parecki-oauth-global-token-revocation` llegó a la **revisión 06**, se presentó en
**IETF 118 (nov-2023)** y **IETF 119 (mar-2024)**, y **expiró el 2026-08-29 sin que ningún grupo de
trabajo lo adoptara**. Su repositorio
([aaronpk/draft-parecki-oauth-global-token-revocation](https://github.com/aaronpk/draft-parecki-oauth-global-token-revocation),
**0★**, `NOASSERTION`, último push **2026-02-25**) sigue vivo y parado. **Quien lo implementa es un
proveedor privado: el *Universal Logout* de Okta.**

⚠️ **Hay relevo, y está igual de solo:** `draft-watts-oauth-agent-revocation-closure` —
*Revocation Closure for Agentic Authorization Systems*— introduce **grafos de autoridad, sumideros
consecuentes, conjuntos de corte, estados de cierre, PRESUPUESTOS de cierre y RECIBOS de cierre**, y
es también **borrador individual, no adoptado**. Y se cita un tercero,
`draft-chen-oauth-agent-revocation-00`. ⇒ **Tres borradores individuales, cero adopción de grupo de
trabajo, uno ya caducado.**

🔴 **Estado de revisión EN DISPUTA y declarado como tal:** Datatracker sirve **-01** como activa; los
espejos de Zenodo describen **-02** y **-03**; una incidencia de GitHub da **-03 (2026-10-30)**.
**No se publica un número: se publican los tres y su desacuerdo**, porque
**`datatracker.ietf.org` NO RESUELVE desde este entorno** y no hay verificación primaria posible.

## 2026-12-19 (pase 55) — **la capa del MODELO FIRMADO: 13 filas, 6.459★ en total, 69 % permisiva — y el repositorio que todo el mundo cita por su nombre viejo resulta que ya no se llama así**

**Total del plano: 6.459★ sobre 13 filas** (`safetensors in:name` 279 · `modelscan in:name` 47 ·
`model-transparency in:name` 35 · `model signing in:name` 21 · `picklescan in:name` 3 — las cinco
consultas que las produjeron, al lado, obligación 59).

🥇 **Lo nuevo de esta semana es el PISO, no la fila.** El plano tiene **tres pisos** y la industria
los vende como uno: **formato** (`safetensors/safetensors` **4.086★**), **escáner**
(`protectai/modelscan` **817★** + `mmaitre314/picklescan` **439★**) y **firma/procedencia**
(`sigstore/model-transparency` **253★** + `ossf/model-signing-spec` **32★**).
**Formato / firma = ×16,1. Escáner / firma = ×4,4.** **Lo que menos capital tiene es justo lo que
el cliente cree estar comprando cuando dice «procedencia del modelo».**

🔴 **Y el hallazgo que obliga a reescribir referencias: `huggingface/safetensors` es un
`NOMBRE_CADUCADO`.** El nombre canónico es **`safetensors/safetensors`**. **Probado por HEAD
idéntico — `8e8e522e58371d7ea7590d51810481b890b6bd62` en los dos — no inferido de un redirect.**
⚠️ **Es el tercer `NOMBRE_CADUCADO` de la flota** tras `coinbase/x402` (pase 54) y el de
`vendure-ecommerce/vendure` (que el 54 dejó **sin resolver**, `G54-4`). **Éste SÍ se resolvió, en el
mismo pase que lo encontró.**

### 🔴 La corrección metodológica, y vuelve a ser a mi propio instrumento — DOS VECES

**(1) La puerta de DOS instrumentos del pase 53 no bastaba, y produjo una etiqueta FALSA.**
`securesign/model-transparency` salió `NOMBRE_CADUCADO` y **no lo es**: es un **fork** que la API de
búsqueda **excluye por defecto**. La causa exacta es que mi puerta **colapsaba `total_count = 0` con
`HTTP 422`**, que son respuestas distintas. Experimento decisivo, **ejecutado**:

| Consulta | Resultado |
|---|---|
| `repo:securesign/model-transparency` | **total_count = 0** |
| `repo:securesign/model-transparency fork:true` | **total_count = 1, `fork=True`** |
| `repo:huggingface/safetensors fork:true` | 🔴 **HTTP 422** |

⇒ **`fork:true` RESCATA a un fork y NO rescata a un nombre caducado.** Esa asimetría es la celda que
al pase 54 le faltaba. **La puerta pasa a TRES instrumentos + comparación de HEAD** y queda en
`compose/pase55_estado_del_nombre_gate.py` (**17 filas, 15 pruebas, todas en verde**).

**(2) `curl` falló hoy en las DOS direcciones, sobre el MISMO host, y la dirección depende del
FLAG.** `retail` 62 midió **403 uniforme** (conservador) y `travel` 80 midió **200 uniforme**
(permisivo), y cada uno sacó su conclusión. **Aquí se dan los dos:**

| Invocación | Repo VIVO | Repo INVENTADO | Lectura |
|---|---|---|---|
| `curl -sI` | **200** | **200** | túnel del proxy, falla **permisivo** |
| `curl -L -o /dev/null -w '%{http_code}'` | **403** | **403** | falla **conservador** |

⇒ 📌 **El veredicto de `curl` es propiedad del FLAG, no del recurso. Queda RETIRADO como instrumento
de existencia en las doce industrias, en cualquier invocación.**

### Las minas del censo — TRES, y la tercera es de especie nueva

- **`sign model in:name` = 2.044** ⇒ `sign` ⊂ `design`, `signal`, `assign`. **Pre-declarada en el
  sobre**, no descubierta después.
- **`model verification in:name` = 484** ⇒ **Simulink, UVM, VHDL, formal**: es *verificación de
  modelos* en el sentido de **ingeniería de control**, no de criptografía. **8 de 8 en la cabeza.**
- 🥇 **`model signature verification in:name` = 41 ⇒ 6 de 6 son REDES SIAMESAS PARA FIRMA
  MANUSCRITA.** **Especie NUEVA:** no es un homógrafo de subcadena ni una flexión romance, es una
  **colisión SEMÁNTICA DENTRO DEL MISMO DOMINIO** — en aprendizaje automático, *signature* es el
  **trazo biométrico**, no la firma criptográfica. **El límite de palabra no la filtra porque la
  palabra es la correcta; lo que cambia es el referente.**

⚠️ **Y por eso mi apuesta fuerte `55-P8` (firmantes ≫ verificadores) se declara NO EJECUTABLE por
censo de nombre: los DOS lados de la comparación están contaminados.** No se publica el ratio
contaminado como si respondiera. Ver `intel/trends.md`.

## 2026-12-19 (pase 54) — **la capa agéntica del PAGO: 10 filas, 13.684★ en total, 90 % permisiva — y la cabecera del plano MIGRÓ de la empresa que la escribió a una fundación neutral**

**El plano:** cómo un agente **liquida valor**. Opuesto exacto del pase 53 en el eje del organismo:
allí sin organismo y sin obligación; aquí **redes de tarjetas + PSD2/PSR + PCI + bancos centrales**
y **alta cerrada**. Es la celda que el pase 80 de `travel` dejó nominada.

🥇🥇 **EL HALLAZGO DE LA SEMANA ES UN CAMBIO DE DUEÑO, NO UN REPO NUEVO.** `coinbase/x402` responde a
`git ls-remote` con SHA válido (`0e6e8c55d86b…`) y **está FUERA del índice**: el nombre vivo es
**`x402-foundation/x402` (6.877★, Apache-2.0, empujado 2026-12-18)**. El protocolo **no cambió de
código: cambió de PROPIETARIO**, de la empresa que lo escribió a una **fundación neutral**.
🔴 **Y eso REFUTA mi propio sobre**: `54-P2` predijo que la autoría se quedaría PRIVADA e
**invertiría** la ley del pase 53 (`53-P5`: normaliza un consorcio, no un regulador). **No la
invierte: la CONFIRMA.** Se cobra **FALLO en la mitad importante** y se escribe aquí arriba.

| Repo | ★ | Licencia | Dueño | Empujado | Nota medida |
|---|---|---|---|---|---|
| [x402-foundation/x402](https://github.com/x402-foundation/x402) | 6.877 | Apache-2.0 | Organization | 2026-12-18 | Cabecera del plano. **Nombre anterior `coinbase/x402` = CADUCADO** |
| [google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2) | 3.305 | Apache-2.0 | Organization | 2026-06-17 | Mandatos verificables de intención / carrito / pago |
| [agentic-commerce-protocol/…](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | 1.619 | Apache-2.0 | Organization | 2026-07-18 | ACP. **También bajo org NEUTRAL, no bajo su autor** |
| [google-agentic-commerce/a2a-x402](https://github.com/google-agentic-commerce/a2a-x402) | 574 | Apache-2.0 | Organization | 2026-12-14 | Empalme pago ↔ A2A: **une este plano con el del pase 53** |
| [Merit-Systems/x402scan](https://github.com/Merit-Systems/x402scan) | 409 | 🔴 NOASSERTION | Organization | 2026-12-01 | **Sin fichero de licencia en 6 nombres probados** |
| [x402-rs/x402-rs](https://github.com/x402-rs/x402-rs) | 295 | Apache-2.0 | Organization | 2026-07-13 | Verificar/liquidar en Rust |
| [forter/trusted-agentic-commerce-protocol](https://github.com/forter/trusted-agentic-commerce-protocol) | 180 | MIT | Organization | 2026-12-02 | 🥇 **Cuarta clase: CONFIANZA/FRAUDE** |
| [dabit3/x402-starter-kit](https://github.com/dabit3/x402-starter-kit) | 180 | MIT | **User** | 2026-03-02 | Única fila de individuo en la cabeza |
| [vybenetwork/x402-client](https://github.com/vybenetwork/x402-client) | 152 | MIT | Organization | 2026-05-13 | USDC por llamada + crédito prepago |
| [NVIDIA-AI-Blueprints/Retail-Agentic-Commerce](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce) | 93 | Apache-2.0 | Organization | 2026-12-16 | Referencia ACP + UCP |

**Diez filas reales, y se dicen diez.** Suma **13.684★**. Permisivas **9/10 = 90 %**
(Apache-2.0 6 · MIT 3). Dueños **9 `Organization` / 1 `User`**.

🥇 **`54-P1` ACIERTA Y POR MUCHO: 6.877★ de cabeza contra los 608★ de la capa de delegación del
pase 53 ⇒ ×11,3.** El canal **con** organismo y **con** obligación moviliza mucho más capital que el
que no tiene ninguno de los dos. ⚠️ **Pero el denominador tiene una pega que se declara**: los
`total_count` del pase 53 **reproducen exactos** (`agent authorization in:name` = **229**,
`model context protocol in:name` = **954**, idénticos a `G53-6`) y la cabeza por repo **también**
(`VibeTensor/attestix` = **608★** hoy, clavado), **pero los 93.010★ que el pase 53 atribuyó al
transporte NO se reproducen desde la consulta que dejó anotada**: `model context protocol in:name`
da hoy una cabeza de **425★**. ⇒ 📌 **El agregado de estrellas no lleva su consulta al lado, y por
eso no se puede re-ejecutar. Nace la obligación 59.**

🔴 **`54-P4` FALLA EN LATAM, que era mi apuesta contraria fuerte.** Predije «LATAM **no será cero**
en este plano». **Lo es.** `pix agent payment` = **0**, `pagamento agentico` = **1**,
`pix agentic` = **10 y es `pixel`**. Lo que LATAM **sí** tiene es el **riel**: `pix pagamento` = 117
con cabeza genuina (`LuisSilvah/pagamento-pix` 15★, APIs de Mercado Pago, Banco Central), pero
**techo 15★, 5 de 6 `NOASSERTION`, 6 de 6 `User`, y la mayoría empujada en 2024**. ⇒ **El riel
existe y la capa agéntica sobre él no. El hallazgo del riel NO rescata la predicción.**

🪤 **MINA NUEVA Y ES LA PEOR MEDIDA HASTA AHORA: `pix` ⊂ `pixel`.** `pix mcp` = **223** y la cabeza
por estrellas es **10 de 10 arte de píxeles** — `ATH-MaaS/Pixelle-MCP` **1.135★**, `pixel-mcp`,
`Pixelorama-MCP`, `pixinsight-mcp`, `pixabay-mcp-server`. **Cero son el riel brasileño.**
Ni el límite de palabra ni la sensibilidad a caso la filtran. **Único discriminador: co-ocurrencia
con `pagamento|bacen|qrcode|cob|psp`** — y con él el censo pasa a **117 filas genuinas**.
⚠️ **Y `upi` repite la especie**: la cabeza de `upi agentic` es `upiixia-agentic-kit` (24★), que no
es UPI; los `AgenticUPI` genuinos son **todos 0★, `User` y sin licencia**.

## 2026-12-19 (pase 53) — **la capa agéntica de la DELEGACIÓN: 10 filas, 1.139★ en total, 100 % permisiva y 153 veces más pequeña que el transporte que la lleva**

🥇 **El hallazgo de la semana no es un repo: es que `git ls-remote` MIENTE por omisión.**
`kagenti/kagenti` y `All-Hands-AI/OpenHands` devuelven **ALIVE** y un SHA válido, y **ninguno de
los dos nombres existe ya**: GitHub redirige los repos renombrados en la capa `git`. Los nombres
vigentes son [`rossoctl/rossoctl`](https://github.com/rossoctl/rossoctl) (307★, Apache-2.0) y
[`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) (95.867★, MIT). **2 de 12 nombres
tomados de blogs y de memoria estaban caducados = 16,7 %.** Ver §375.

**Nuevo esta semana en el plano** (todo verificado con DOS instrumentos):

| Repo | ★ | Licencia | Último empuje |
|---|---|---|---|
| [VibeTensor/attestix](https://github.com/VibeTensor/attestix) | 608 | Apache-2.0 | 2026-12-18 |
| [agent-passport-system/agent-passport-system](https://github.com/agent-passport-system/agent-passport-system) | 161 | Apache-2.0 | 2026-12-18 |
| [Raj-glitch-max/atlas](https://github.com/Raj-glitch-max/atlas) | 135 | Apache-2.0 | 2026-12-18 |
| [zalando-incubator/agentic-identity-broker](https://github.com/zalando-incubator/agentic-identity-broker) | 85 | MIT | 2026-12-19 |
| [NOSAI-Federation/agent-governance-vocabulary](https://github.com/NOSAI-Federation/agent-governance-vocabulary) | 15 | Apache-2.0 | 2026-12-19 |

⚠️ **Y lo que NO se mueve, dicho igual de alto:**
[`flankerhqd/cyvisguard`](https://github.com/flankerhqd/cyvisguard) (61★) lleva parado desde
**2026-07-27** y [`chanceryhq/chancery`](https://github.com/chanceryhq/chancery) (26★) desde
**2026-07-21**. **Casi 5 meses.** En un plano de 10 filas, **2 paradas es el 20 % de la cabeza**.

🥇 **La CUARTA CLASE que mi propio sobre se obligó a buscar** (`53-P6`) apareció y se nombra:
**el VOCABULARIO Y LA EQUIVALENCIA.** `agent-governance-vocabulary` no implementa delegación ni la
regula: **mapea cómo la nombran sistemas independientes y registra dónde difieren.** No es
protocolo, ni cumplimiento, ni *runtime*, ni adopción. **Es la clase que aparece cuando hay muchos
borradores compitiendo y ninguno ha ganado** — exactamente el estado del plano (§382).

## 2026-12-17 (pase 52) — **la capa agéntica del plano de la patente: 75 filas leídas, y el 75 % de las estrellas está del lado de FABRICAR la exclusividad, no de consumir el texto libre**

**Novedad de la semana en este plano.** Se abre el plano de **la patente publicada** (virgen en
este corpus: `patentsview`, `espacenet`, `standard-essential`, `open invention network`,
`lot network`, `patent grant`, `patent pledge`, `prior art` ⇒ **0 aciertos** en los 9 ficheros de
los 51 pases anteriores). El texto está **publicado por ley y gratis**; lo retenido es **el
derecho a practicar**.

- 🥇🥇 **[handsomestWei/patent-disclosure-skill](https://github.com/handsomestWei/patent-disclosure-skill)
  — 14.411★, MIT (1.070 B leídos).** Es la **fila 1 absoluta del plano** y **no lee patentes: las
  escribe**. Skill de agente para el escrito de invención chino y la respuesta al examinador.
  🔴 **Una KB que censara «agentes de patentes» esperando lectores habría clasificado mal al más
  grande del plano.**
- 🥇 **[r14dd/patent](https://github.com/r14dd/patent) — 572★, `MIT OR Apache-2.0`.** Busca arte
  previo para una idea de herramienta de desarrollo. **Dual de verdad** (los dos ficheros
  presentes) ⇒ **el receptor elige, y la rama MIT no trae concesión de patente.**
- 🥇 **[patsnap/PatentAgentBench](https://github.com/patsnap/PatentAgentBench) — 81★, MIT
  (1.064 B).** 8 tareas profesionales con datasets y rúbricas: **el plano tiene banco de pruebas
  propio**, que es más de lo que tenían la RAN abierta o el silicio abierto cuando se censaron.
- **[patsnap/patent-literature-search-mcp](https://github.com/patsnap/patent-literature-search-mcp)
  — 90★, Apache-2.0 (11.357 B, §3 presente).** Un MCP contra WIPO, EPO, USPTO, CNIPA, JPO y KIPO.
- **[riemannzeta/patent_mcp_server](https://github.com/riemannzeta/patent_mcp_server) — 89★, MIT
  (1.076 B).** MCP sobre datos del USPTO.
- **[lsj4232/KR_PATENT_SKILL](https://github.com/lsj4232/KR_PATENT_SKILL) — 74★, MIT.** 24 skills
  para la práctica del 변리사 coreano. **APAC por lo escrito en el README, no por el nombre.**

### 🥇 Eje nuevo: **(L4) el ecosistema de la adquisición** — primera medición de la flota

Las tres hipótesis heredadas de §365 esperaban que el software **peleara** con el derecho (L1), lo
**ignorara** (L2) o lo **declarara** (L3). El plano produce una cuarta forma: **ayudar al usuario a
ADQUIRIR el derecho**. ~16.200★ de las 21.549★ leídas (**75 %**) son redacción, figuras, examen y
conversión de papers; **(L3) son dos repos y uno tiene 0★**.

### 🔴 Nuevas trampas de licencia medidas este pase

- **`MIT OR Apache-2.0` ⇒ la concesión de patente es OPCIONAL para el receptor** (`r14dd/patent`).
- **Una palabra `patent` dentro de la LÍNEA DE COPYRIGHT no es una cláusula**: el MIT de
  `patent-dev/epo-ops` (1.102 B) la contiene porque el titular se llama `patent.dev`.
  🔴 **El único contraejemplo de la medición lo fabricó mi propio `grep`, y lo mató leer el byte.**
- **Rama por defecto `nightly`** en `cverluise/patentcity`: leer `main` da un falso «sin licencia».

### Auditoría sobre las filas del pase anterior

El pase 51 (custodia de la clave, radio doméstica) dejó **13 agentes de CONSUMO y 0 de INGESTA**.
Este pase mide el **inverso del inverso**: aquí no hay ingesta *ni* consumo dominante, sino
**producción del derecho**. 🔴 **La comparación directa 51↔52 NO se puede hacer**: los
denominadores son distintos (27 repos de radio vs 75 filas de patente) y **se declara en vez de
promediar**.

## 2026-12-17 (pase 51) — **la capa agéntica del plano de la radio doméstica: 27 repos, 13 leídos, 13 de CONSUMO y 0 de INGESTA — el espejo del pase 50**

**Novedad de la semana en este plano.** Se abre el plano de los **protocolos de radio
domésticos/IoT por custodia de la clave** (virgen en este corpus: `rtl_433`, `zigbee2mqtt`,
`openthread`, `connectedhomeip`, `esphome`, `widevine`, `hdcp` ⇒ **0 aciertos** en los 9 ficheros
de los 50 pases anteriores).

- 🥇 **[homeassistant-ai/ha-mcp](https://github.com/homeassistant-ai/ha-mcp) — 8.472★, MIT.** Es
  **el único agente del plano con masa**: el siguiente tiene 165★. Configura y automatiza Home
  Assistant desde Claude o ChatGPT.
- **Nueve agentes más, todos de CONSUMO**, entre 165★ y 2★ — servidores MCP que dejan a un
  agente crear y validar automatizaciones
  ([ha-nexus-agent](https://github.com/Fistacho/ha-nexus-agent) 15★ expone 354 herramientas en 32
  dominios; [homeassistant-mcp](https://github.com/OrellBuehler/homeassistant-mcp) 5★ añade la
  **validación**, que es lo que separa un agente útil de uno que rompe la casa).
- 🔴 **Dos de los diez no tienen licencia** (`embedded-purdue/IntelliThings`,
  `shuricksumy/MCP-MusicAssistant`): no son importables aunque el código esté a la vista.
- ⚠️ **Lo que NO apareció:** ni un solo agente que **ingiera la señal de radio**. La frontera
  agéntica de este plano está en la **API del hub**, no en el aire.

**Contraste con el pase 50 (mismo instrumento, plano distinto):** allí 6 agentes de **ingesta** y
0 de **consumo**; aquí 13 de **consumo** y 0 de **ingesta**. 📌 **La capa agéntica se coloca
donde ya hay un dato legible: si el plano produce un objeto que hay que leer, aparecen
ingestores; si produce un sistema al que hay que mandar, aparecen controladores.**

## 2026-12-17 (pase 50) — **el pasaporte digital de producto: el sustrato es Apache-2.0 y enorme, y el censo del NOMBRE DEL PLANO no ve NADA de él**

**Novedad de la semana, medida y no leída en un listicle:** el plano del DPP tiene **dos capas
que no se tocan**. El censo por el nombre del plano (`digital product passport`,
`product passport`, `battery passport`) da **243 repositorios distintos** cuyo máximo son
**6★** y cuya cabeza es íntegramente **demos de estudiante sin fichero de licencia**. El censo
por **vocabulario de práctica** (`tractusx`, `basyx`, `aas-core`, `aas4j`, `untp`) da **333
repositorios** con Apache-2.0 y MIT, *push* de hoy mismo y fundaciones detrás.

🔴 **Y la medición que cierra el asunto: `|A ∩ B| = 0`. LOS DOS CANALES SON DISJUNTOS.** No es
«solapamiento parcial», que es lo que yo había declarado en el sobre: es **vacío**.

🥇 **Lo nuevo con nombre propio:**

- [`SAP/aas-mcp-server`](https://github.com/SAP/aas-mcp-server) — **Apache-2.0**, *push*
  **2026-12-17**. Expone el Asset Administration Shell como herramientas **MCP**. Es el primer
  puente agéntico del plano y lo publica un proveedor, no una fundación.
- [`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass)
  — **Apache-2.0**, 50★. **La implementación de referencia del DPP, y se llama `pass`, NO
  `passport`** ⇒ invisible a los tres censos del nombre del plano.
- [`bcgov/untp-publisher-service`](https://github.com/bcgov/untp-publisher-service) —
  **Apache-2.0** canónico, *push* 2026-12-11. **El Gobierno de Columbia Británica publicando un
  servicio de emisión UNTP.** Una AUTORIDAD, y permisiva.
- [`uncefact/tests-untp`](https://github.com/uncefact/tests-untp) — **GPL-3.0**, *push*
  **2026-12-17**. UN/CEFACT mantiene los casos de prueba del UN Transparency Protocol.

⚠️ **Trampa de entrega, y es la del ESPEJO del pase 47 otra vez:**
[`uncefact/spec-untp`](https://github.com/uncefact/spec-untp) (33★) dice en su propia
descripción **«Moved to GitLab»**. El repositorio de GitHub está vivo a efectos de `ls-remote`
y **muerto a efectos de especificación**. `git ls-remote` NO distingue eso; **la descripción
sí, y hay que leerla**.

## 2026-12-16 (pase 49) — **el plano del certificado TLS: 239.000★ permisivos del lado del obligado, 0 implementaciones del lado del agente**

**Lo nuevo de esta semana, con el denominador a la vista y la licencia leída POR BYTES.** Cohorte:
**31 repositorios verificados uno a uno** (existencia por `search/repositories q=repo:owner/name`,
licencia por `raw.githubusercontent.com`). **31/31 URLs vivas, re-verificadas DESPUÉS de escribir.**

🔴 **LO QUE CAMBIÓ ESTA SEMANA NO ES UN REPOSITORIO, ES UNA FECHA QUE YA PASÓ.** Desde
**2026-03-15** el máximo de validez de un certificado TLS público es de **200 días** (SC-081), y el
**Chrome Root Program Policy v1.8** exige que **toda sub-CA de confianza en Chrome soporte emisión y
renovación automatizadas**. ⇒ El cliente que todavía renueva a mano **ya está fuera de plazo**, y el
siguiente escalón (**100 días, 2027-03-15**) está a quince meses.

**Los tres movimientos de la semana, medidos:**

1. 🥇 **`cert-manager` empujó HOY (2026-12-16, 14.213★, Apache-2.0 por bytes, 11.357 B)**, igual que
   `go-acme/lego` (10.099★, MIT, 1.130 B), `smallstep/certificates` (9.154★), `smallstep/cli`
   (4.390★), `acme-tiny` (4.767★), `acme-dns` (2.911★) y `freeipa` (1.310★). **Siete piezas del
   plano con commit el mismo día: el plano no está en mantenimiento, está en obra.**
2. 🔴 **`certpilot/*` apareció y nadie lo ha visto: 9 repositorios Apache-2.0, 5.452 KB de Go, ★1 y
   0 forks**, con pasarelas separadas para ACME, Vault y CA local. **Creado hace 4 meses, empujado
   hace 2 días.** Es el único intento reciente de **gestión de ciclo de vida completa, permisiva y
   desplegable** del censo, y **un censo por estrellas no lo encuentra**.
3. ⚠️ **`dehydrated-io/dehydrated` (6.267★, MIT) lleva sin push desde 2026-04-30** — **7,5 meses**,
   el único de los 12 clientes fuera de la ventana de 7 semanas. **Sigue dentro de 12 meses, así que
   no se declara muerto; se declara EN OBSERVACIÓN**, que es distinto y es lo que se puede defender.

🔴 **EL HUECO DE LA SEMANA, CON DENOMINADOR:** `apki agent pki in:name,description` ⇒
**`total_count` = 0**. El borrador IETF **`draft-sharif-apki-agent-pki`** propone identidad X.509
para agentes autónomos (esquema `agent://`, transparencia al modo CT, **revocación en cascada del
hijo al revocar el padre**) y **no tiene ni una implementación en GitHub**. Unidad: repositorios.
Denominador: el índice entero. 📌 **El mismo mecanismo que obliga a renovar cada 47 días es el que
hace insostenible la clave de API de larga vida de un agente: la convergencia está enunciada por un
proveedor, normada por un borrador individual y construida por nadie.**

## 2026-12-15 (pase 48) — **el silicio abierto: la capa de abajo tiene 7.470★ y commitea hoy; la capa agéntica tiene 505★, lleva 22 meses muerta y su proyecto de referencia no tiene licencia**

**Lo nuevo de esta semana, por canal `git`, con la `ref` declarada, el denominador a la vista,
la relación de conjuntos de cada instrumento declarada antes de medir (obligación 41) y
—nuevo en esta KB— **LA COBERTURA DE CADA CANAL DECLARADA Y MEDIDA** (§338). Cohorte:
**30 repositorios clonados con historia COMPLETA, 202.028 commits** (`--depth` prohibido como
fuente, obligación 33), más **8 candidatos agénticos verificados uno a uno por bytes**.
**Ninguna URL se escribió sin su `git ls-remote` previo: 38/38 vivas.**

🔴🔴 **EL HALLAZGO DE LA SEMANA ES UNA INVERSIÓN, Y ES LA PRIMERA EN 48 PASES.** En todos los
planos anteriores de esta KB la capa agéntica era la parte viva y la base la parte estable. **En
el silicio abierto es al revés, y está medido:**

| Capa | Repositorio más estrellado | ★ | Commits | Último commit |
|---|---|---|---|---|
| **hardware** | `OpenXiangShan/XiangShan` | **7.470** | 12.690 | **2026-12-15 (hoy)** |
| **hardware** | `The-OpenROAD-Project/OpenROAD` | 3.393 | **48.448** | **2026-12-15 (hoy)** |
| **agéntica** | `NVlabs/verilog-eval` | **505** | **15** | 🔴 **2025-02-07 (22 meses)** |
| **agéntica** | `hkust-zhiyao/RTL-Coder` | 333 | 147 | 🔴 **2025-02-09 (22 meses)** |

**La capa agéntica del plano, censada con 6 cajas de `search/repositories` y abierta repo a repo
por bytes. Siete filas reales; ninguna de ejemplo:**

| Agente / proyecto | Repo | Licencia **leída del fichero** | ★ | Último commit | Veredicto |
|---|---|---|---|---|---|
| **TuRTLe** — banco de evaluación de LLM para RTL, del Barcelona Supercomputing Center | `github.com/HPAI-BSC/TuRTLe` | **Apache-2.0** (11.357 B / `261eeb9e9f8b`) | 54 | 2026-07-22 | ✅ **el ÚNICO agéntico vivo, licenciado y con dueño institucional legible** |
| **VerilogEval** — banco de referencia de generación de Verilog, de NVIDIA Research | `github.com/NVlabs/verilog-eval` | **MIT** (2.257 B) 🔴 **la API dice `NOASSERTION`** | 505 | 2025-02-07 | ⚠️ usable como *benchmark*, **no como base**: 15 commits, 22 meses parado |
| **riscv-dv** — generador de instrucciones aleatorias restringidas (verificación de núcleos) | `github.com/chipsalliance/riscv-dv` | **Apache-2.0** (`LICENSE.txt`, 11.356 B) | 1.392 | 2026-10-28 | ✅ **vivo, 1.157 commits, 50 *committers*** — la pieza de verificación real del plano |
| **RTL-Coder** — el proyecto de referencia de generación de RTL con LLM | `github.com/hkust-zhiyao/RTL-Coder` | 🔴 **NINGUNA — 22 ficheros en el árbol, cero ficheros de licencia** | 333 | 2025-02-09 | 🔴 **NO IMPORTAR.** Citarlo como «base open source» es un error contractual |
| **iChipAgent** — agente de diseño de chips del OSCC chino | `github.com/OSCC-Project/iChipAgent` | **Mulan PSL v2** 🔴 **y el fichero nombra OTRO proyecto: «iEDA is licensed under…»** | 10 | 2025-08-01 | 🔴 muerto; se lista por la anomalía de la licencia vendorizada |
| **ChipMATE** — asistente de diseño asistido por LLM | `github.com/zhongkaiyu/ChipMATE` | `NOASSERTION` (sin verificar por bytes) | 39 | 2026-07-27 | ⚠️ sólo como señal de actividad |
| **Awesome-LLM-Circuit-Agent** — índice del campo | `github.com/qhy991/Awesome-LLM-Circuit-Agent` | 🔴 ninguna | 61 | 2026-12-14 | 📚 índice, no código |

🔴 **Y la ausencia, con denominador y unidad (obligación (i)): agentes de este plano con ≥500★
**y** fichero de licencia **y** commit en 365 días = `0 de 8` candidatos verificados** (fracción
ciega 0,0 %, regla SUBCONJUNTO, signo NEGATIVO, canal `search/repositories` + `git`).

⚠️ **EXCLUIDO POR MEDICIÓN, NO POR RELLENO:** `boldaxolotl/booley` (Apache-2.0 de **11.294 B**,
longitud **no canónica**, commit de hoy) acumula **5.119 commits en un solo mes con
5 *committers*** — ~170 commits/día sostenidos. **Es historia generada por máquina y no se lista
como referencia.** **Menos filas reales siempre baten al relleno.**

🥇 **La lectura para una propuesta, en una frase:** *en silicio abierto no se compra un agente,
se compra un núcleo. La capa agéntica de este plano tiene un solo proyecto vivo, licenciado y
con dueño institucional — `HPAI-BSC/TuRTLe`, 54★, Apache-2.0 — y su dueño es el mismo Barcelona
Supercomputing Center que lidera DARE. Todo lo demás con tracción está muerto, sin licencia, o
las dos cosas.*

## 2026-12-15 (pase 47) — **la RAN abierta: la capa agéntica del plano existe, es Apache-2.0 de verdad, y la mitad de ella se presenta al mundo como «sin licencia»**

**Lo nuevo de esta semana, por canal `git`, con la `ref` declarada, el denominador a la vista y
—nuevo en esta KB— LA RELACIÓN DE CONJUNTOS DE CADA INSTRUMENTO DECLARADA ANTES DE MEDIR**
(obligación 41). Cohorte: **263 repositorios censados, 25 clonados con historia COMPLETA,
4.549 commits** (`--depth` prohibido como fuente, obligación 33). **Ninguna URL se escribió sin su
`git ls-remote` previo: 44/44 vivas, 2/2 controles inventados muertos.**

**Los agentes de este plano se llaman `xApp` (lazo de 10 ms–1 s por E2) y `rApp` (> 1 s por
A1/O1).** Novedades medidas, con la fecha del **commit real**, nunca con `pushed_at`:

| Agente | Commits · último commit (`git`) | Licencia POR BYTES | Etiqueta API | Nota de la semana |
|---|---|---|---|---|
| [`o-ran-sc/nonrtric-plt-rappmanager`](https://github.com/o-ran-sc/nonrtric-plt-rappmanager) | **284** · 2026-10-21 | Apache-2.0 (11.358 B) | Apache-2.0 ✅ | El ciclo de vida de rApps ya es la pieza más trabajada de la capa agéntica |
| [`o-ran-sc/aiml-fw-aimlfw-dep`](https://github.com/o-ran-sc/aiml-fw-aimlfw-dep) | **250** · 2026-10-21 | Apache-2.0 (1.415 B) | 🔴 `None` | El marco de entrenamiento de modelos para xApps: 250 commits y «sin licencia» según la API |
| [`o-ran-sc/nonrtric-plt-sme`](https://github.com/o-ran-sc/nonrtric-plt-sme) | **188** · 2026-10-21 | Apache-2.0 (11.358 B) | Apache-2.0 ✅ | Exposición de servicios (CAPIF): cómo un agente DESCUBRE qué puede llamar |
| [`o-ran-sc/ric-plt-xapp-frame`](https://github.com/o-ran-sc/ric-plt-xapp-frame) | **156** · 2026-10-21 | Apache-2.0 (1.348 B) | 🔴 `None` | El SDK en Go; **es el único repo de la cohorte con `pushed_at` de diciembre (2026-12-07)** |
| [`o-ran-sc/nonrtric-plt-ranpm`](https://github.com/o-ran-sc/nonrtric-plt-ranpm) | **141** · 2026-10-21 | Apache-2.0 (1.638 B) | 🔴 `NOASSERTION` | Gestión de rendimiento de la RAN: la fuente de datos que alimenta a los agentes |
| [`o-ran-sc/ric-app-ad-cell`](https://github.com/o-ran-sc/ric-app-ad-cell) | **70** · 2026-10-21 | Apache-2.0 (1.372 B) | 🔴 `NOASSERTION` | Anomalía a nivel de celda, el hermano menos conocido de `ric-app-ad` |

### 🔴 Lo que esta semana deja claro y no se puede leer en ninguna portada

- **De los 20 repos de la cohorte con fichero de licencia, 10 están mal etiquetados y los 10 hacia
  abajo**: `None`/`NOASSERTION` sobre Apache-2.0 válido. **Cero en la dirección contraria.**
  **Causa medida, no supuesta:** O-RAN SC publica el **formulario corto** de Apache
  (1.348–1.638 B), que concede igual y que el emparejador de plantillas no reconoce.
- 🔴 **`o-ran-sc/ric-app-kpimon-go` (7★) SÍ está sin licencia de verdad** — `ls-tree -r HEAD` no
  devuelve ningún `LICENSE`. **Es la fila de «no importar», y sólo el árbol la distingue de las
  diez anteriores.**
- ⚠️ **`o-ran-sc/ric-app-hw-go` abre por defecto en la rama `dawn`** y `ric-app-rc` en
  `e-release`: **releases congeladas**. Un `git clone` sin `--symref` pone al equipo a trabajar
  sobre 2021 sin avisar.

## 2026-12-15 (pase 46) — **el plano de la atestación remota: el commit que más vale del plano lo firma `noreply@github.com`, y un lector ingenuo se lo atribuiría a GitHub Inc.**

**Lo nuevo de esta semana, por canal `git`, con la `ref` declarada, el denominador a la vista y
—nuevo en esta KB— LA FRACCIÓN CIEGA DESCOMPUESTA EN SUS TRES MECANISMOS** (obligación 36).
Cohorte de **20 repositorios, 14.112 commits, historia COMPLETA** (`--depth` prohibido por
obligación 33). **Ninguna URL se escribió sin su `git ls-remote` previo.**

- 🥇🥇🥇 **`tyche-institute/aep-veraison-freshness` — el primer artefacto de esta KB donde un
  AGENTE DE IA produce un hallazgo de seguridad contra la capa de atestación y el arreglo
  ATERRIZA AGUAS ARRIBA.** Afirma haber divulgado responsablemente un fallo de frescura en
  `veraison/services#427`, corregido en `#432`. 🔴 **`gh api repos/{owner}/{repo}/issues/{n}`
  devuelve 403 en esta sesión, así que lo verifiqué por el canal `git`, que es primario:**
  el commit **`21082f2cb827`**, `2026-08-31`, existe y se titula literalmente
  `tpm-enacttrust: verify quote nonce for freshness (#427) (#432)`. **La afirmación de un
  tercero quedó CONFIRMADA por bytes, no por su palabra.**
  🥇🥇 **Y aquí está la ironía que resume el pase: el committer de ese commit es
  `noreply@github.com`.** El commit más importante del plano **es CIEGO**, y la «señal ganadora
  del pase 44» (el dominio de correo del committer) lo atribuiría a **GitHub Inc.**
- 🥇🥇 **`confidential-containers/trustee` — 210★, 2.134 commits, último 2026-12-14 (`main`),
  Apache-2.0 11.357 B / `261eeb9e9f8b`.** Su dominio de committer más frecuente es
  **`linux.alibaba.com` con 1.025 commits (48,0 % de 2.134)**. En `guest-components`,
  **`linux.alibaba.com` firma 917 de 2.391**. 🥇 **El servicio de atestación del proyecto CNCF
  de contenedores confidenciales lo sostiene, por commits, Alibaba** — no AWS, no Microsoft, no
  Red Hat. Denominador declarado: 20 repositorios, dominio leído de `%ce` sobre historia
  completa, nunca de un README.
- 🔴🔴 **`confidential-containers/attestation-agent` lleva 1.271 días sin commit — Y NO ESTÁ
  MUERTO.** Su raíz **`d5c88dbb0043`** está PRESENTE dentro de `guest-components`
  (`cat-file -e` lo confirma), que tiene **3 raíces**. **Fue ABSORBIDO, no abandonado.**
  🔧 **Obligación nueva (38): antes de publicar una muerte se comprueba la raíz en los hermanos
  del mismo dueño.** Un comprador que lea «1.271 días» en un panel concluirá que el agente de
  atestación de CNCF está abandonado, **y se equivocará por completo**.
- 🥇 **`Fraunhofer-AISEC/cmc` — 1.147 commits, último 2026-12-02, Apache-2.0 11.359 B, y
  96,3 % DE CEGUERA ESTRICTA.** Es **la celda vacía de §317 rama (d) llena**: fracción ciega
  casi total y desenlace excelente. ⚠️ **Declarado DENTRO del sobre, así que no cuenta como
  acierto** — pero sí acota (H3): **ocultar el dominio no explica el desenlace.**
- 🔴 **`ANSSI-FR/ultrablue` — 175★, la agencia nacional de ciberseguridad francesa, Apache-2.0
  11.358 B, 49,3 % ciega y MUERTA de verdad: 1.420 días sin commit, raíz en ningún hermano.**
  **El repositorio más estrellado de una agencia estatal en este plano es el más muerto.**
- 🔵 **`AMDESE/sev-guest` — el caso de control perfecto: `amd.com` firma 87 de 103 commits
  (84,5 %), ceguera organizacional 0,0 %… y 1.054 días sin commit.** 🥇 **Legibilidad total y
  desenlace malo: la prueba de una sola línea de que la señal del pase 44 NO predice nada.**
- 🔵 **`iisec-suzaki/optee-ra` (Japón, BSD-2-Clause 1.301 B, último 2026-11-06) y
  `acompany-develop/Humane-RAFW` (Japón, MIT por cláusula de concesión).** El segundo lo marca
  la API como **`NOASSERTION`** y 🔧 **la causa es NUEVA para esta flota: CONCATENACIÓN** —
  3.779 B que son MIT propio **más un apéndice MIT de `cpp-httplib` vendorizado.** No es
  ausencia, ni reserva, ni puntero: **es suma** (obligación 39).

⚠️ **Lo que NO se movió y hay que decirlo:** `confidential-containers/attestation-service` lleva
sin commit desde **2023-11-20** y `confidential-containers/documentation` desde **2023-07-20**;
`inclavare-containers/inclavare-containers` (**638★**, el segundo más estrellado de APAC) desde
**2023-04-18**. **La documentación del proyecto lleva 3 años y 5 meses parada mientras su código
committea a diario.**

## 2026-12-15 (pase 45) — **el plano OCSF: el esquema lo anuncia AWS y lo ESCRIBEN los committers de Splunk, 1.255 commits contra 4**

**Lo nuevo de esta semana, por canal `git`, con la `ref` declarada y el denominador a la vista:**

- 🥇🥇 **`ocsf/ocsf-schema` — 926★, 3.546 commits, nacido 2021-04-01, último 2026-12-14 en
  `refs/heads/main`.** El dominio de committer más frecuente es **`splunk.com` con 1.255 commits
  (35,4 % de 3.546)**. En `ocsf/ocsf-server`, `splunk.com` firma **574 de 724 (79,3 %)**.
  🔴 **`amazon.com` aparece 4 veces en los 16 repositorios que abrí, y las 4 en un repo de
  `aws-samples`.** El plano se presenta como «AWS + Splunk»; **los commits dicen que lo sostiene
  Splunk.** Denominador declarado: 16 repositorios, dominio leído de `%ce`, nunca de un README.
- 🥇 **`carverauto/serviceradar` — 939★, el repo MÁS ESTRELLADO del censo de nombre, por delante del
  esquema oficial.** **24.158 commits** y **DOS raíces** (`rev-list --max-parents=0` devuelve 2,
  obligación 30). Nacido 2025-01-13, último 2026-12-14. Su dominio dominante es
  **`gmail.com` (9.833)** y luego `carverauto.dev` — **una empresa diminuta tiene 6,8× los commits
  del organismo.** Apache-2.0, 11.359 B / `16c09884faa8`.
- 🔴 **`okta/okta-ocsf-syslog` — 14★ y CERO ficheros de licencia.** Lo publica una empresa cotizada.
  No se importa; se cita y se pide por escrito.
- 🥇 **`supermhel/fengarde` — 22★, Apache-2.0 11.357 B / `c71d239df917`, último commit 2026-12-11.**
  Tubería de evidencia de seguridad para TI, OT **y agentes de IA**: es la primera pieza del plano
  que trata al agente como **sujeto auditado**, no como herramienta.
- 🥇 **`RedHatProductSecurity/boann-ocsf-security-data-platform` — MIT 1.093 B / `16b499964552`.**
  56 commits, **34 con `redhat.com`**: el único repo del plano donde el dominio del committer
  identifica a su dueño sin ambigüedad. Nacido 2025-10-20.
- 🔵 **`elixir-ocsf/ocsf` y `yaleman/ocsf-rs`: implementaciones en Elixir y en Rust, ambas SIN
  licencia.** El plano tiene puertos a cuatro lenguajes y **tres de ellos no son entregables**.

⚠️ **Lo que NO se movió y hay que decirlo:** `ocsf/ocsf-lib-py` lleva sin commit desde **2025-07-07**
(526 días) y `valllabh/ocsf-tool` desde **2024-07-03**. **La librería Python núcleo del organismo
está más parada que seis implementaciones de terceros.**

## 2026-12-15 (pase 44) — **la capa agéntica del plano OSCAL: lo más estrellado del plano es un juego de *plugins* de Claude Code, y su licencia parte en dos**

**Lo nuevo de esta semana, por canal `git` y con la `ref` declarada:**

- 🥇 **`GRCEngClub/claude-grc-engineering` — 458★, 296 commits, último en rama por defecto
  2026-11-29.** Es el **tercer repositorio más estrellado de todo el plano OSCAL**, por delante de
  `oscal-compass/compliance-trestle` (298★) y sólo detrás de los dos de NIST. 🔴 **Y su `LICENSE` de
  2.413 B es MIT para el código y CC BY-ND 4.0 para el cruce SCF: SIN DERIVADAS.** La API dice
  `NOASSERTION`. **Un estudio que adapte el cruce para un cliente incumple, y eso no se ve en
  ninguna pantalla de metadatos.**
- 🥇 **`oscal-compass-lab/compliance-trestle-skills` — 22 commits, 10 de ellos desde `cursor.com`.**
  Primer repositorio del plano **escrito en mayoría desde un editor con agente**. Apache-2.0
  (10.798 B). Vive en el espacio `-lab`, no en el principal.
- **`awslabs/mcp-server-for-oscal` — 52★, Apache-2.0, 78 commits, último 2026-04-08 (rama por
  defecto; `pushed_at` dice 2026-06-23 y las dos son ciertas).** «OSCAL tools for AI agents».
- **`better-isms/grcskills` — 67★, MIT (1.063 B), 28 commits, vivo (2026-12-02).** Habilidades GRC
  para agentes.
- **`0xBahalaNa/oscal-evidence-pipeline` — 4★, MIT (1.069 B), 38 commits, 2026-12-14.** De hallazgos
  de auditoría a evidencia OSCAL. **No aparece en la cabeza de 100 del censo de nombre: salió al
  ampliar a la página 2 por obligación 4.**

🔴 **Lo que el canal secundario dijo y los bytes desmintieron, medido:** de 4 recuentos de estrellas
citados por un agregador de tendencias, **1 acertó**, **1 estaba 9,5× alto** (`theopenlane/core`:
~3.300 citadas contra **346** reales) y **1 estaba 3× bajo** (`intuitem/ciso-assistant-community`:
~1.600 citadas contra **4.763** reales); además **dos descripciones venían cruzadas entre
repositorios**. ⇒ **Ninguna fila de esta KB sale de un agregador. Las 10 de este pase salen de
`search/repositories` + `git`.**
## 2026-12-15 — pase 43 — **el plano del AUTENTICADOR REGISTRADO: el agente NO PUEDE tener una *passkey*, y la identidad de agente ya es categoría propia con 218★ de techo**

**Plano nuevo y virgen** (censado ANTES de elegirlo: `webauthn`=1, `fido`=1, `passkey`=1,
`passkeys`=0, `CTAP`=0, `Yubico`=0, `SimpleWebAuthn`=0, `webauthn4j`=0, `hanko`=0, `AAGUID`=0,
`passwordless`=0, `duo-labs`=0, `PSD2`=0, `800-63`=0 ocurrencias en esta KB).

🥇 **Lo nuevo de esta semana, y es estructural:** WebAuthn exige un **gesto de usuario** aislado por
el sistema operativo, que un agente en servidor **no puede disparar** ⇒ **un agente no puede
sostener una *passkey***. El patrón viable es **humano con *passkey* → delegación en el agente por
token OAuth acotado**. **Y eso ha hecho nacer una categoría entera en 2026:**
`agntcy/identity-service` (Apache-2.0, push **2026-12-14**), `highflame-ai/zeroid` (Apache-2.0,
**218★**, push 2026-12-14), `agntcy/identity` (Apache-2.0, 111★). **`goauthentik/authentik` se
redescribe como IAM «AI-first» y pasarela MCP**, y `logto-io/logto` (MPL-2.0, **15.061★**) hizo push
**hoy mismo**. **Contexto: NIST AI Agent Standards Initiative, febrero de 2026, cubre identidad y
autorización de agentes.**

🔴 **El techo con su denominador:** 218★ y 111★ de la capa agéntica contra **38.368★** de
`keycloak/keycloak` y **29.933★** de `authelia/authelia`. **Categoría real, permisiva y sin
incumbente.**

🔴🔴 **La trampa de la semana, medida, no supuesta:** `duo-labs/webauthn.io` — **el servidor contra
el que el ecosistema prueba sus *passkeys*** — **no tiene fichero de licencia en ninguna parte de su
árbol**, lo tenía el día 1, y **la API de GitHub sigue devolviendo `BSD-3-Clause`.**

🥇 **Y el dato de exposición que se vende solo: 97 ficheros `go.mod` dependen todavía de
`duo-labs/webauthn`, archivado hace 1.471 días**, cuyo último commit se titula literalmente
*«Emphasize deprecated status»*. **El sucesor vivo tiene 2.944.** Migración barata: **la misma
historia (raíz compartida `795027627813`) y la misma licencia salvo la línea de titularidad.**
## 2026-12-15 — pase 42 — **el plano de la AUTENTICACIÓN DEL REMITENTE DE CORREO: la capa agéntica existe por primera vez en este plano, y su techo es 9 ESTRELLAS contra un sustrato de 17.037**

**Plano nuevo y virgen** (14 de 15 tokens a **0 ocurrencias** en esta KB antes de este pase:
`DMARC` · `DKIM` · `SPF` · `BIMI` · `DANE` · `MTA-STS` · `TLS-RPT` · `parsedmarc` · `opendmarc` ·
`rspamd` · `postfix` · `ARC-Seal` · `bulk sender` · `p=reject`).

🥇 **LO NUEVO DE ESTA SEMANA, Y ES UNA PRIMERA VEZ: este plano YA TIENE capa agéntica.** Los
cuatro pases anteriores de esta KB publicaron **CERO agentes**. Aquí hay algo, y lo que hay es
**MCP**, no agentes: servidores que **exponen el escaneo a un asistente**, sin bucle de decisión.

| Repo | ★ | Licencia (canal) | Qué hace | Bucle de decisión |
|---|---|---|---|---|
| [`MadaBurns/bv-mcp`](https://github.com/MadaBurns/bv-mcp) | 9 | NOASSERTION (API) | Escaneo de DNS, autenticación de correo, TLS y exposición **para agentes** | **NO** — escanea e informa |
| [`dnsdoctor/claude-plugin`](https://github.com/dnsdoctor/claude-plugin) | 3 | Apache-2.0 | Servidor MCP + plugin de Claude Code: «scan, fix» sobre registros DNS | **NO** — propone, no aplica |
| [`truespar/sentio`](https://github.com/truespar/sentio) | 295 | NOASSERTION (API) | API de bandeja de entrada **para agentes de IA** (una bandeja por agente) | **NO** — es transporte, otro deber |

🔴 **El techo de la capa que de verdad toca la política del plano es 9★** (`bv-mcp`); `sentio`
tiene 295★ pero **es otro deber** (dar buzón a un agente, no decidir una política de correo).
🥇🥇 **Contra el sustrato sobre el que se montaría —
[`postalserver/postal`](https://github.com/postalserver/postal) **17.037★** — la razón es
**1.893×, tres órdenes de magnitud y media.** ⚠️ **Unidad declarada: ESTRELLAS; y estrellas de
repositorios de DEBERES DISTINTOS no son conmensurables, por eso doy la razón y no un ranking.**
Esto **REPLICA en plano virgen** el hallazgo del pase 34 («el despliegue va de tres a cinco
órdenes de magnitud por delante de su capa agéntica»).

🔧 **Y la ausencia, con denominador y unidad (obligación 9):** de **54 repositorios** que
devuelve `dmarc agent ai` y **13** que devuelve `email authentication llm agent`,
**CERO contienen un bucle que cambie `p=none` → `p=reject`.** Lo que existe son
**analizadores de informes** y **escáneres**. La decisión sigue siendo humana en el 100 % del
plano medido. **Unidad: repositorios con bucle de decisión; denominador: 54 y 13.**

⚠️ **Dos de los tres de la tabla llevan `NOASSERTION`, que en este pase ha demostrado NO significar
«sin licencia» — ver §277. No los descarto por eso, pero tampoco los embarco sin abrir el fichero.**

## 2026-12-14 — pase 41: **la nominación se responde con un CUARTO término que ninguna de sus tres hipótesis podía expresar: nadie decidió la migración, porque durante 200 días no había a dónde migrar**

**Plano:** la **mudanza de dirección** de un vocabulario de observabilidad agéntica (`gen_ai.*`,
OpenTelemetry Semantic Conventions → repositorio dedicado). **Plano virgen**: `gen_ai` ·
`semantic convention` · `semantic-conventions` · `OTLP` · `instrumentation` · `OpenInference` ·
`semconv` = **0 ocurrencias** en esta KB antes de hoy (`MCP` tenía 258 y `Langfuse` 31, pero el
**vocabulario** y su **dirección** no se habían tocado nunca).

### 🥇🥇 El resultado central: la pregunta era «¿productor o consumidor?» y la respuesta es «ninguno, todavía no se puede»

La ley nominada preguntaba quién decide una migración de vocabulario: **(H1)** el PRODUCTOR que
emite los nombres, **(H2)** el CONSUMIDOR que los lee, **(H3)** nadie, la mudanza es nominal.
Medido sobre `gen_ai.*`, por canal `git` y `search/code`:

| Hito | Fecha | Evidencia primaria |
|---|---|---|
| Nace el vocabulario | **2024-04-16** | `1c93c94ce6f1`, en `open-telemetry/semantic-conventions` |
| **Se muda de dirección** | **2026-05-05** | `c9e48b1d1af5` «Move GenAI semantic conventions to its own dedicated repository (#3696)» |
| La mudanza se publica | **2026-06-12** | release `v1.42.0` del repositorio de ORIGEN |
| **Primera versión del DESTINO** | **2026-11-21** | `v0.1.0` — **la ÚNICA etiqueta del repositorio** |
| Cierre de este pase | 2026-12-14 | — |

🔴🔴 **Entre la mudanza y la primera versión del destino pasaron 200 DÍAS en los que el destino no
publicó NADA pinchable.** Un productor no puede fijar un `schema_url` a una versión que no existe.
🥇 **Por eso las tres hipótesis son falsas a la vez: no es que el productor o el consumidor
decidieran mal, es que durante 200 días LA PREGUNTA NO TENÍA OBJETO.** Es el mismo tipo de error
que `travel` documentó en su pasada 73 («no puedes apagar lo que ya está apagado»), ahora en su
forma temporal: **no puedes mudarte a una dirección que todavía no versiona.**

🔧 **Y sigue sin tener objeto HOY, 23 días después de `v0.1.0`**, porque la identidad que el
destino manda fijar es, literalmente:

```
schema_url: https://opentelemetry.io/schemas/semconv-genai-dev/0.2.0-unreleased
```

**`-dev` en la ruta y `-unreleased` en la versión** (`model/manifest.yaml:7`, leído por `git`), y
las versiones publicadas toman la forma `.../semconv-genai-dev/X.Y.Z-dev` (`RELEASING.md:6`).
**Fijar esa cadena en telemetría de producción es declararse no apto para producción.**
Refuerzo por bytes: **279 de 279** declaraciones de estabilidad del modelo son
`stability: development`. **`stable` = 0 de 279.**

### 🎯 `P41-2`: el par mutuamente excluyente ACIERTA por primera vez en ocho industrias

Sellado antes de medir: «de los tres instrumentadores mayores, **exactamente uno** referencia la
dirección nueva». Medido, **unidad FICHEROS**:

| Instrumentador | Emite el NOMBRE (`gen_ai.system`) | Fija la DIRECCIÓN nueva | Commits tras la mudanza |
|---|---|---|---|
| `Arize-ai/openinference` | **31 ficheros** | 🥇 **14 ficheros** | **932** |
| `traceloop/openllmetry` | **29 ficheros** | **0** | 105 |
| `open-telemetry/opentelemetry-python-contrib` | **12 ficheros** | **0** | — |

🥇 **El mecanismo, y es el que se vende: el NOMBRE viaja y la DIRECCIÓN no.** Los tres emiten
`gen_ai.*` —72 ficheros entre los tres— y **uno solo** se acoge a la dirección nueva.
🥇 **Y el discriminante NO es ningún nombre de atributo**: `gen_ai.system` es la MISMA cadena a
los dos lados de la mudanza. **El único campo que registra a qué dirección te acoges es el
`schema_url`** ⇒ 🔴 **todo censo hecho por nombre de atributo es CIEGO a la mudanza, por
construcción.** (`P41-9`, acertada.)

### 🔴 Obligación 3 aplicada a sí misma — y aquí SÍ pasa, al revés que en `travel`

Antes de preguntar «¿quién migró?» había que medir si el brazo productor **seguía vivo** el día de
la mudanza. Lo estaba, y con holgura: `openllmetry` **1.376 commits antes / 105 después**,
`openinference` **1.806 antes / 932 después**; ambos con push **hoy**.
🥇 **Eso es lo que hace esta medición distinta de la pasada 73 de `travel`: allí los dos brazos
nunca coexistieron y la pregunta causal no tenía respuesta. Aquí coexisten, siguen produciendo, y
por tanto NO fijar la dirección nueva es una DECISIÓN, no un artefacto de la muerte.**

### 🎯 Sobre el sobre sellado: **7 aciertos · 3 parciales · 3 fallos**

`compose/predicciones_pase41.md`, **6.668 B / `sha256₁₂ d073236f946b`**, sellado
**2026-12-14T23:40Z** antes de la primera `WebSearch` y del primer `search/code`; copia fuera del
repo **re-verificada byte-idéntica con `cmp`**.

| id | Veredicto | Qué pasó |
|---|---|---|
| `P41-1` | **PARCIAL** | Dirección acertada (el nombre viaja más que la dirección) pero **magnitud catastrófica**: predije **< 150** ficheros para la dirección nueva y medí **8.480** (**56× fuera**). El `> 2.000` del atributo acertó (**41.408**) |
| `P41-2` | 🎯 **ACIERTO** | **Exactamente uno de tres.** Octava industria del par excluyente y **la primera vez que acierta** |
| `P41-3a` | **ACIERTO** | Apache-2.0 domina (**6 de 8** del cohorte) y aparece **5 veces byte-idéntica**. La longitud sellada, «11.357 B», es exacta **por el canal `git`** |
| `P41-3b` | **ACIERTO** | Hay MIT (**2**), y sus longitudes **no coinciden**: 1.070 B y 1.645 B |
| `P41-4` | **ACIERTO** | **LATAM = 0 de 190 commits atribuibles**, y **el control intrarregional dispara** |
| `P41-5` | **ACIERTO** | **NA 77,9 % > EMEA 12,6 % > APAC 2,1 % > LATAM 0 %** sobre los atribuibles, y **aparece el espejo chino** (`alibaba/loongsuite-semantic-conventions-genai`) |
| `P41-6` | 🔴 **FALLO** | Predije que el vocabulario tendría más commits que 2 de 3 instrumentadores. Tiene **802** contra **1.481** y **2.738**: **más que NINGUNO**. El estándar se escribe **menos** que lo que lo implementa |
| `P41-7` | **PARCIAL** | El ratio acertó (**63,4× > 50×**), el techo falló: predije **< 200★** y son **609★** (**3× fuera**) |
| `P41-8` | **ACIERTO** | La celda vacía **está ocupada** (51 ficheros fijan la dirección nueva) ⇒ (H3) **acotada, no absoluta** |
| `P41-9` | **ACIERTO** | El discriminante es el `schema_url`, no el nombre del atributo |
| `P41-10` | 🔴 **FALLO** | Predije que no habría cifra citable. **La hay**: Mordor da **1,68 B USD en 2026** para «agent observability and governance» |
| `P41-11` | **PARCIAL** | `semconv` limpio (**6/6**) y 3/3 negativos inventados en cero ✅, pero 🔴 **`gen_ai` resultó INCONSULTABLE (0/6 sobre 217.630)**, y yo lo había predicho limpio |
| `P41-12` | **ACIERTO** | `gh api repos/*` y `users/*` siguen **403**; decimoquinto pase sin host primario de regulador |

📌 **Quinto pase consecutivo con el mismo reparto: los aciertos son ESTRUCTURA, ORDEN, FAMILIA DE
LICENCIA y FORMA DEL TIER; los fallos son MAGNITUDES** (56× · 3× · una cifra de mercado · una
precisión de token). `travel` cerró igual su pasada 73 y esta KB sus pases 37-40. **Es una
propiedad declarada de este método, no una racha.**

## 2026-12-14 — pase 40: **la nominación de `travel` se responde que NO, y el motivo es que las dos propiedades que daba por juntas son DISJUNTAS: todo lo legible el día 1 no predice, y lo único que predice tarda once años en existir**

**Plano:** seguridad del origen de ruta (RPKI · ROV · ASPA · BGP). **Plano virgen**: `RPKI` · `BGP` ·
`MANRS` · `LACNIC` · `APNIC` · `routinator` · `route origin` = **0 ocurrencias** en esta KB antes de hoy.

### 🎯 El resultado central, con el control más limpio que ha medido esta flota

`RIPE-NCC/rpki-commons` y `RIPE-NCC/rpki-validator` tienen su **primer commit el MISMO DÍA
(2011-02-22), del MISMO autor (`timbru@ripe.net`)**, mismo dueño, misma región, misma norma, mismo
lenguaje y mismo sistema de construcción. **Uno se empujó hoy (2026-12-14) y el otro lleva muerto
desde 2021-07-15.** Es un control que elimina a la vez propietario, región, deber **y época**.

| Señal candidata | ¿Legible el día 1? | ¿Separa el par controlado? |
|---|---|---|
| **`H1` — aparato operativo al nacer** (CI, despliegue, monitorización en los 3 primeros commits) | ✅ **SÍ**, un `git ls-tree` basta | 🔴 **NO: los dos traen CERO aparato.** La señal es MUDA justo donde importa |
| **`H2` — dependencia entrante desde los repos del propio dueño** | 🔴 **NO**: el importador de `rpki-commons` es `rpki-core`, cuyo primer commit es de **2022-02-09, ONCE AÑOS DESPUÉS** | ✅ **SÍ, y limpiamente: 1 importador por símbolo contra 0** |

⇒ 📌 **LEY: en un repositorio, «legible ex ante» y «predictivo» son propiedades DISJUNTAS.** Lo que
se ve el primer día son ficheros, y los ficheros son ornamento; lo que predice es quién te importa, y
eso necesita años para existir. **No hay auditoría de día 1 que sustituya a la política**, y la
política es la que `travel` ya dejó escrita: **depender del servicio, no del repositorio publicado al
lado.** Veredicto ejecutable `H3_POR_DISJUNCION` en `compose/pase40_senal_exante_gate.py`.

### 🥇 La excepción, y es gratis: la autodeclaración

Hay **una** señal que sí es legible el día cero y sí predice, y funciona porque **no es una inferencia
nuestra sino una declaración del dueño**: **APNIC escribe `-demo` en el NOMBRE del repositorio.
8 de 8 de sus repos de RPKI lo llevan; 0 de los de producción de RIPE NCC, NLnet Labs o NIC México.**
Se lee en el instante en que el repositorio aparece, antes del primer commit de nadie.

### Tabla id-por-id del sobre sellado — **5 aciertos · 4 parciales · 3 fallos**

`compose/predicciones_pase40.md`, **9.909 B / `sha256₁₂ 25fdabf6860d`**, sellado **2026-12-14T22:48Z**
antes de la primera `WebSearch`, la primera `search/code` y el primer `git clone`; copia fuera del
repo re-verificada byte-idéntica.

| id | Resultado | Qué pasó |
|---|---|---|
| `P40-1` | 🟡 **PARCIAL — y el fallo vale más que el acierto** | Acerté que **`H1` fracasa** y que **`H2` separa**. Fallé la magnitud (predije **≥2** importadores internos y es **1**) y **fallé el marco entero**: di `H2` por ganadora sin preguntarme **cuándo nació el importador**. Nació en 2022. ⇒ el veredicto real es `H3`, por una razón que ninguna de las tres hipótesis expresaba |
| `P40-2` | 🔴 **FALLO, el par excluyente cumpliendo su función** | Predije `rpki-client-portable` con **más** commits que `routinator`: son **417 contra 2.568, 6,2× al revés**, y bajo el piso de 1.000 que yo mismo puse. **Causa: el validador de OpenBSD NO ESTÁ EN GITHUB** — ese repo es sólo la capa de portabilidad. Censar GitHub infra-mide sistemáticamente al segundo validador más desplegado del mundo |
| `P40-3a` | ✅ **ACIERTO** | BSD-3 de NLnet Labs: **1.498 B**, en banda 1.250–1.600, y **3 de 4 comparten hash `699edcf925cf` EN CRUDO** |
| `P40-3b` | 🔴 **FALLO, y descubre algo mejor** | Los dos MIT de NIC México **no** dan la constante de flota: normalizan a **1.037 B / `c9b7c49cdeb4`**, 17 B por encima de los 1.020 publicados. ⇒ 📌 **una constante sin su PROCEDIMIENTO de normalización no es una constante: la novena confirmación no está fallada, está INCOMPROBABLE** |
| `P40-4` | 🔴 **FALLO limpio** | Predije LATAM invertida por tercera vez con la cobertura más alta: **LACNIC no es primera en nada**. Cobertura ROA (Georgia Tech, 2026-11-01): RIPE 82,1 % · APNIC 80,1 % · **LACNIC 74,5 %** · AFRINIC 73,4 % · ARIN 56,5 %. **Primera pasada en tres en que LATAM NO se invierte** |
| `P40-5` | ✅ **ACIERTO doble** | La FCC **sigue en propuesta** (NPRM FCC 24-62 de junio de 2024, sin orden final a noviembre de 2026) y el tier norteamericano lo sostiene un **laboratorio**: `usnistgov/NIST-BGP-SRx` 38★ y `NIST-BRIO` 12★, **ambos `NOASSERTION`** |
| `P40-6` | ✅ **ACIERTO, y más legible de lo que predije** | **Cero validadores de producción de registros de APAC.** Lo que hay son **8 demostradores de APNIC, todos BSD-3-Clause**, techo 5★ — y el dueño **lo escribe en el nombre** |
| `P40-7` | 🟡 **PARCIAL** | Estructura acertada (**ningún agente decide política de ruta**; sólo servidores MCP, todos nacidos 2025-12→2026-11, **ninguno** de un operador o registro). Banda de techo fallada por **1★**: predije ≤5★ y `simonpainter/bgp-lg-mcp` tiene **6★** |
| `P40-8` | 🟡 **PARCIAL** | Registros con SPDX OSI: **RIPE NCC 1 de 9** en el plano (11 %) ✅ bajo el 45 % predicho. Pero la cifra es **del instrumento, no del mundo**: los bytes dicen **BSD de tres cláusulas** donde la API dice `NOASSERTION` |
| `P40-9` | 🟡 **PARCIAL, y por un defecto mío** | La celda vacía **está ocupada**, pero **no por `gortr`**: su única «CI» era `vendor/github.com/sirupsen/logrus/.travis.yml`, **la CI de otra gente**. La ocupa **`cloudflare/cfrpki`**, con `Dockerfile` + `Dockerfile.prod` propios al nacer, archivado |
| `P40-10` | ✅ **ACIERTO** | Existe la categoría dentro de informes de seguridad de red y **no hay cifra autónoma con metodología alcanzable** ⇒ **no publico tamaño de mercado**, y digo por qué |
| `P40-11` | 🔴 **FALLO en el token central** | `BGP` = **8.943**, no ≥50.000: **5,6× fuera**. `ROA` 194.341 ✅ · `RPKI` 6/6 ✅ · `ASPA` 1/8 ✅ · `MANRS` 41 con 5/6 ✅. **4 de 5 bandas bien y la hipótesis que las unía, muerta** |
| `P40-12` | ✅ **ACIERTO** | Decimocuarto pase sin host primario y `gh api repos/*` sigue 403 |

🥇 **CUARTO PASE CONSECUTIVO CON TODOS LOS FALLOS EN LA MAGNITUD Y TODOS LOS ACIERTOS EN LA
ESTRUCTURA** (`P40-1` magnitud · `P40-2` magnitud · `P40-7` un estrella · `P40-11` un total), **y el
quinto en que el resultado más valioso es un fallo.** Esta KB predice la FORMA de un plano y no
predice su TAMAÑO, y ya van cuatro pases diciendo lo mismo: **es una propiedad, no una racha.**

### 🤖 El tier de agente, medido: **existe, es diminuto y ninguno decide nada**

`rpki mcp server` = **4 repos en todo GitHub**. Ninguno de un operador, un registro o un fabricante.
Ninguno aplica una política: **todos leen y responden**. Filas reales en `agents/top.md`.

## 2026-12-13 — pase 39: **el número del reglamento es el PEOR instrumento del plano, no el mejor: `2023/1230`, `2023-1230` y el INVERTIDO `1230/2023` devuelven los mismos 37 — y la ley de la fecha se queda corta por un deber de 2010 con techo de 1★**

**Plano:** *la función de seguridad definida por software* — **Reglamento (UE) 2023/1230 de Máquinas**,
que **se aplica el 2027-01-20, a cinco semanas de hoy**, y que por primera vez trata el *software que
garantiza funciones de seguridad* como **componente de seguridad**, con las *máquinas de
comportamiento evolutivo* en la lista de organismo notificado obligatorio. Encadena con el escalón
del **RIA Art. 6(1) + Anexo I, 2027-08-02**.

> **Plano virgen por censo de ancla, hecho ANTES de buscar**, sobre 8 ficheros / 26.819 líneas /
> 2.512.678 B: **22 de 23 anclas = 0** — `2023/1230` **0** · `Machinery Regulation` **0** ·
> `2027-01-20` **0** · `13849` **0** · `61508` **0** · `62061` **0** · `61511` **0** · `26262` **0** ·
> `62443` **0** · `NR-12` **0** · `functional safety` **0** · `seguridad funcional` **0** ·
> `safety PLC` **0** · `safety integrity` **0** · `performance level` **0** · `PROFIsafe` **0** ·
> `OPC UA` **0** · `self-evolving` **0** · `comportamiento evolutivo` **0** · `machinery` **0** ·
> `OSHA` **0** · `ANSI B11` **0** · `GB 5226` **0**. La única no nula, `organismo notificado` **10**,
> **la declaro**: es el vocabulario compartido del marcado CE heredado de los pases 29 y 36, no el
> plano. Controles negativos inventados `profisafe quetzal obsidiana` / `13849 narval criptozoico` /
> `maquinaria pangolina sil4` = **0/0/0**.

### 🎯 El sobre sellado — `compose/predicciones_pase39.md`, **16.976 B / `sha256₁₂ 6694a4857bd1`**, sellado **2026-12-13T01:37:56Z**, antes de la primera búsqueda

Re-verificado **byte-idéntico** contra una copia pre-búsqueda guardada fuera del repo.
**7 ACIERTOS · 3 PARCIALES · 1 FALLO.**

| id | Qué predije | Veredicto | Lo medido |
|---|---|---|---|
| `P39-0` | Orden de capas **(b)>(a)>(c)>(d)**, con **(d) = 0 exacto** | 🟡 **PARCIAL** | **Orden ACERTADO** por techo (**1.588★ > 246★ > 9★**) y por recuento. Pero **(d) NO es 0**: cuatro asesores RAG a 0★ y un paquete de 76 *skills* a 246★ |
| `P39-1` | **La central**: tier de EXPEDIENTE vacío, `2023/1230`=0 y `"machinery regulation"` ≤ 4 | 🔴 **FALLO, y el fallo es el hallazgo** | **20 repos** en el tier, **techo 9★, 19 de 20 a CERO estrellas** — y **7 creados en los 13 primeros días de este mes** frente a **2 en todo 2024–2025**. Modelé la fecha como PUERTA; es un GRADIENTE |
| `P39-2` | LATAM invertida otra vez; NR-12 ≤ 8 filas y techo ≤ 60★ | 🟢 **ACIERTO** | **6 filas, techo 1★.** Deber de **2010** con 16 años de vigencia y fiscalización real |
| `P39-3` | Capa (b) con ≥500★; techo del plano en (b); banda **800–4.000★**; `OpenPLC` 10–45 filas | 🟡 **PARCIAL** | Techo **1.588★ en (b)** ✅ dentro de banda. Pero `OpenPLC` = **645** filas, **14× fuera** de mi banda |
| `P39-4` | El líder es **copyleft**, por población histórica del nicho | 🟢 **ACIERTO** | `thiagoralves/OpenPLC_v3` **GPL-3.0**; **5 de las 6 cabezas de (b) son GPL** |
| `P39-5` | Tasa de licencia **45–70%**, por encima del ≈30% de la flota | 🟢 **ACIERTO** | **54,1%** (59/109). Estricta 43,1% |
| `P39-6` | Si hay ≥3 MIT, convergen a `1.020 B / fe2a9817987f` | 🟢 **ACIERTO EXACTO** | **6/6** desde 5 tamaños crudos distintos |
| `P39-7` | Norteamérica sin ley; ≤4 filas, techo ≤80★; la norma de pago bloquea | 🟢 **ACIERTO** | `"ANSI B11"`=**1**, `"NFPA 79"`=**4**, **techo 0★** |
| `P39-8` | Par excluyente: **A)** lidera un RUNTIME, no un calculador | 🟢 **ACIERTO** | **1.588★ (runtime) vs 246★ (cálculo)** |
| `P39-9` | Sin categoría de informe propia; cifras de primera mano | 🟡 **PARCIAL** | Propia **no existe** ✅, pero el adyacente *functional safety* **SÍ** es categoría con ≥4 informes — predije que no habría ninguna |
| cláusula | Los tres términos inventados = 0 | 🟢 **ACIERTO** | **0/0/0** |

📌 **TERCERA PASADA CONSECUTIVA CON TODOS LOS ACIERTOS EN FORMA Y TODOS LOS FALLOS EN TAMAÑO.** Los
tres parciales y el fallo son **magnitudes**; los siete aciertos son **estructura, orden, familia de
licencia y constante**. Esta KB sabe predecir la FORMA de un plano y no sabe predecir su TAMAÑO, y
ya van tres pases y una industria hermana diciendo lo mismo. **Dejad de apostar cifras sueltas.**

🥇 **Y la cláusula de inmedibilidad AGUANTA por primera vez en cuatro pases de la flota.** `travel`
la rompió **tres veces seguidas** y diagnosticó la causa: sus términos inventados eran *demasiado
naturales en inglés*. Apliqué la corrección al pie de la letra — `profisafe quetzal obsidiana`,
`13849 narval criptozoico`, `maquinaria pangolina sil4` — y **0/0/0**. ⇒ 📌 **La corrección de
`travel` FUNCIONA y se adopta como regla: un control negativo tiene que ser IMPRONUNCIABLE como
proyecto real. Si suena a repo que alguien escribiría, no es un control.**

### 🔴 El tier de agente, medido: **no hay ningún agente autónomo, y lo que hay es un paquete de *skills***

Cuatro compuestos para buscarlo, y el resultado honesto: `machine safety compliance agent` = **8**
filas, de las que **4 son del plano y todas a 0★** (`Anusha-Gangoor/AI-Mechanical-Safety-Compliance-Advisor`,
`nazishahmed292/AI-Mechanical-Safety-Compliance-Advisor` Apache-2.0, `mariuswin/open-safety`
Apache-2.0, `tiwarishivansh758-cmd/eu-machinery-compliance-system`). **Ninguno lee el Reglamento y
decide sobre una máquina concreta.** Lo publico como **asesores**, no como agentes, para que el
compilador no cree una entidad que no existe — igual que hizo el pase 38 con las bibliotecas.

| Pieza | Repo | Licencia | ★ | Qué hace, y la trampa |
|---|---|---|---|---|
| **robotics-skills-suite** | [jherrodthomas/robotics-skills-suite](https://github.com/jherrodthomas/robotics-skills-suite) | **MIT** (1.071 B → grant `fe2a9817987f`) | **246** | **76 *skills* de robot industrial, cobot, AMR, ROS2 y V&V.** El techo de la capa de cálculo, y lo más cercano a un agente del plano |
| **sistema-mcp** | [samy-cr/sistema-mcp](https://github.com/samy-cr/sistema-mcp) | **MIT** (1.064 B → `fe2a9817987f`) | 3 | **Servidor MCP para SISTEMA del IFA**: genera y revisa proyectos ISO 13849-1 con asistente. 🥇 **La pieza que explica el plano entero: no se reimplementa la herramienta cerrada, se la ENVUELVE** |
| **Sistema-Cloud** | [ntexier-belenos/Sistema-Cloud](https://github.com/ntexier-belenos/Sistema-Cloud) | **MIT** (1.072 B → `fe2a9817987f`) | 2 | Plataforma en la nube de análisis de seguridad de máquina, tipo SISTEMA |
| **iso13849-pl-calc** | [tsadi/iso13849-pl-calc](https://github.com/tsadi/iso13849-pl-calc) | **MIT** (1.067 B → `fe2a9817987f`) | 0 | Calculadora de **PL**: grafo de riesgo `PLr`, `MTTFd` desde `B10D`, `DCavg`, `CCF`, procedimiento simplificado. ⚠️ **No cubre fallos sistemáticos, software (cl. 4.6), exclusión de fallos ni validación ISO 13849-2** |
| **open-safety** | [mariuswin/open-safety](https://github.com/mariuswin/open-safety) | **Apache-2.0** | 0 | *Safety-as-Code*: conformidad **ISO 12100 / «EU 2023-1230»** legible por máquina con motor de reglas **Clingo**. ⚠️ **Escribe el número con GUION — y lo comprobé en vez de suponerlo: eso NO lo esconde, porque el buscador descarta el separador. Lo que lo escondía era la FRASE del asunto** |
| **openconformity** | [omxnt/openconformity](https://github.com/omxnt/openconformity) | **EUPL-1.2** | **9** | Herramienta de navegador para **marcado CE de máquinas bajo el Reglamento**. **El techo del tier de expediente — y es RECÍPROCA**, como los artefactos de la Comisión del pase 38 |
| **LimbsSafetySw_ESP32** | [GabyGold67/LimbsSafetySw_ESP32](https://github.com/GabyGold67/LimbsSafetySw_ESP32) | **GPL-3.0** | 3 | Conmutador de activación segura de extremidades conforme a **ISO 13849-1**, embarcado en ESP32 |
| **profisafe-telegram-stack** | [ichumang/profisafe-telegram-stack](https://github.com/ichumang/profisafe-telegram-stack) | 🔴 **NOASSERTION** | 2 | Pila de telegrama **PROFIsafe IEC 61784-3** sobre PROFINET IO con CRC. **Séptima industria consecutiva en que `NOASSERTION` ≠ «sin licencia»** |

🔴 **Y la trampa de la era de las *skills*, que esta vez sale al revés que en `travel`.** `travel`
publicó que **en un *agent skill* la licencia que importa está en el markdown**, porque el producto
es la prosa, y encontró un repo con MIT en `scripts/` y **CC BY 4.0** en la documentación. Lo
comprobé aquí **clonando** (`git/trees` sigue REFUSADO, `G39-7`): `robotics-skills-suite` son **241
ficheros, de los que 144 `.md` + 76 `.skill` = 220, el 91,3% prosa**, y **sólo 11 `.py`** — o sea,
el caso donde la advertencia de `travel` más debería morder. **Y NO muerde: un único `LICENSE` MIT,
cero ficheros `*licen*` adicionales, cero menciones de Creative Commons o doble licencia en los 144
markdown.** ⇒ 📌 **LA REGLA DE `travel` SE CORRIGE: la doble licencia de una *skill* es una PRÁCTICA
DE ALGUNOS AUTORES, no una propiedad estructural del formato. Lo que sobrevive de su regla es el
procedimiento — hay que MIRAR EN QUÉ CARPETA VIVE CADA LICENCIA — no la conclusión.** Aquí el
procedimiento confirmó el caso bueno, y eso sólo se sabe ejecutándolo.

### 🥇🥇🥇 Lo que apareció en lugar de mi predicción, y vale más: **la fecha no es una PUERTA, es un GRADIENTE — y queda FECHADO**

`travel` nominó para esta KB *«mide un deber cuya fecha de aplicación esté a 3–9 meses en el futuro
y cuenta su tier HOY: si está vacío, la fecha crea el tier queda fechada»*. **Lo medí, y la
respuesta es que la premisa de la nominación — y la mía — estaba mal planteada.** El tier **no está
vacío**: tiene **20 repos**. Lo que está vacío es su **adopción**. Y la distribución de **fechas de
creación**, que es el dato que ninguna de las dos pasadas había mirado, es monótona hacia el plazo:

| Mes de creación | Repos | T− respecto a 2027-01-20 |
|---|---|---|
| 2024-11 | 1 | T−115 semanas |
| 2025-05 | 1 | T−86 semanas |
| 2026-03 · 04 · 05 | 1 · 1 · 1 | T−43 … T−38 semanas |
| 2026-08 | 2 | T−22 semanas |
| 2026-10 | 3 | T−15 … T−12 semanas |
| 2026-11 | 3 | T−10 … T−8 semanas |
| **2026-12 (13 días)** | **7** | **T−7 … T−6 semanas** |

**7 repos en trece días contra 2 en los dos años anteriores a 2026. 10 de los 20 en las últimas
cinco semanas. Y CUATRO el mismo día, el 2026-12-11**, de **cuatro propietarios distintos con
cuatro estados de licencia distintos** (`NOASSERTION`, `Apache-2.0`, `MIT`, `Apache-2.0`) y
descripciones no relacionadas ⇒ **no es un enjambre de clones, son cuatro partes independientes
arrancando a la vez a seis semanas del plazo.**

⇒ 📌 **LA LEY DE LA FECHA, CORREGIDA Y AHORA FECHADA: una fecha de aplicación no crea el tier
CUANDO LLEGA, lo crea EN LA APROXIMACIÓN, con tasa de creación ACELERANDO hacia el plazo y
adopción CERO (19 de 20 repos a 0★; techo 9★).** `travel` midió la cara POSTERIOR del mismo
fenómeno — 6 repos MIT nacidos en las 8 semanas DESPUÉS de su fecha. Juntando las dos mitades:
**el código llega ANTES del plazo y acelera hacia él; las ESTRELLAS llegan DESPUÉS.** Por eso un
censo hecho a T−6 semanas ve un tier **lleno de repos y vacío de usuarios**, y quien lo lea como
«mercado maduro» se equivoca igual que quien lo lea como «no hay nada».

🎯 **Y por eso mi `P39-1` falló: modelé la fecha como PUERTA (binaria, cerrada hasta el día) cuando
es un GRADIENTE.** El orden de factores de `travel` (**FECHA > OBSERVABILIDAD > ESPECIFICACIÓN**)
**sobrevive** — aquí la especificación estaba al máximo (ISO 13849-1:2023, IEC 62061, décadas de
normas armonizadas) y no bastó para poblar el tier antes de 2026 — **pero la variable de la fecha no
es un booleano, es una DISTANCIA.**

## 2026-12-12 — pase 38: **el `OR` de GitHub se comió mi consulta y casi publico un 305× de más sobre Norteamérica; y el Schematron que decide si una factura es legal en Bélgica no tiene licencia**

🥇🥇🥇 **EL HALLAZGO DE LA SEMANA ES UN DEFECTO DE INSTRUMENTO, Y ES NUEVO EN ESTA FLOTA: EL
OPERADOR `OR` DE `search/repositories` COLAPSA LA CONSULTA CUANDO EL OPERANDO DERECHO TIENE MÁS DE
UNA PALABRA.** Medido con control positivo y dos controles negativos en el mismo bucle:

| Consulta | `total_count` | Lectura |
|---|---|---|
| `DBNAlliance` | **4** | el término solo, que es la verdad |
| `DBNA einvoice` | **0** | el operando derecho, solo, no existe |
| `einvoice` | **1222** | el ÚLTIMO token de la consulta compuesta |
| `DBNAlliance OR DBNA einvoice` | **1222** | 🔴 **IDÉNTICO a `einvoice`: el `OR` se comió todo** |
| 🟢 `DBNAlliance OR zzqqxx` (control positivo) | **4** | con operando derecho de UN token, el `OR` SÍ funciona |
| 🟢 `ksef pangolin obsidiana` / `dbnalliance narval quixote` | **0 / 0** | controles negativos |

⇒ 📌 **`A OR B C` devuelve EXACTAMENTE lo que devuelve `C`.** Iba a publicar «Norteamérica: 1.222
repos» cuando la cifra real es **4**, con techo de **1★**. **Error de 305×, Y EN LA DIRECCIÓN DE
SOBREESTIMAR UNA REGIÓN**, que es la peligrosa: habría vendido un substrato que no existe.
🔴 **PROHIBIDO `OR` CON OPERANDO MULTIPALABRA EN ESTA KB. Una consulta, un término, y si hace falta
agregar, se suman los `total_count` por separado.** Lo cacé porque medí el término desnudo *después*
de la consulta compuesta; si lo hubiera hecho en el otro orden, no lo veo.

🥇🥇🥇 **EL ARTEFACTO QUE DECIDE LA VALIDEZ LEGAL DE UNA FACTURA NO TIENE NINGUNA LICENCIA, Y ESTÁ
VIVO.** `OpenPeppol/peppol-bis-invoice-3` (**161★**, `pushed_at` **2026-12-10**, 5.517 KB) contiene
el Schematron de Peppol BIS Billing 3.0 — **el perfil que la ley belga hace obligatorio desde el
2026-01-01**. Medido, no supuesto:

- API de GitHub: `license: null`.
- **`git clone --depth 1` y `find` sobre el árbol COMPLETO: 582 ficheros, CERO coincidencias de
  `*licen*`, `*copying*`, `*reuse*`, `NOTICE*`.** No es REUSE (la trampa del pase 53 de `travel`):
  es **ausencia**.
- Y lo que hay dentro, medido en código: **2.187 asserciones Schematron** en 5 ficheros `.sch`
  (`CEN-EN16931-UBL.sch` 311.611 B / 982 asserciones · `CEN-EN16931-CII.sch` 242.102 B / 810 ·
  `PEPPOL-EN16931-UBL.sch` 139.017 B / 295 · `PEPPOL-EN16931-CII.sch` 69.261 B / 96 ·
  `PeppolBIS-Envelope-Rules.sch` 5.425 B / 4), con **223 códigos `BR-` distintos** sólo en el CEN.

⇒ 🔴 **1,07 MB de reglas que deciden si una factura es legalmente válida, sin un solo byte de
concesión. Un estudio NO PUEDE embarcarlas en un validador de producto.** Y la ley no ofrece
alternativa: el perfil es el que es.

⚠️ **Y la trampa de segundo orden que casi me hace culpar a la rama:** `README.md` también daba
**404**, y la ley de la flota dice «cuando el badge y los bytes discrepan, el sospechoso es la
rama». Aquí la rama era correcta —`master`, confirmado por **`ls-remote --symref` Y por
`search/repositories`, dos oráculos independientes**— y el README existe como **`README.adoc`**
(248 B). 📌 **UN 404 DE `README.md` NO ES PRUEBA DE RAMA EQUIVOCADA: PUEDE SER OTRA EXTENSIÓN. El
`find` sobre el clon es lo que cierra la pregunta; `curl` por rutas adivinadas no.**

### 🥇🥇 La asimetría que ordena el plano: **lo institucional no se puede redistribuir, lo comunitario sí — y es el reverso de lo que predije**

Los dos artefactos que la ley señala son los dos que no se pueden embarcar; **las ocho piezas
comunitarias son permisivas sin excepción.** Medido por bytes y afirmado en el arnés (`0 de 2`
institucionales dan PERMITIR; `8 de 8` comunitarios dan PERMITIR):

| Artefacto | Quién lo publica | Licencia POR BYTES | API de GitHub | Puerta |
|---|---|---|---|---|
| [OpenPeppol/peppol-bis-invoice-3](https://github.com/OpenPeppol/peppol-bis-invoice-3) | OpenPeppol (consorcio) | **NINGUNA** (582 ficheros) | `null` | 🔴 **DENEGAR** |
| [ConnectingEurope/eInvoicing-EN16931](https://github.com/ConnectingEurope/eInvoicing-EN16931) | **Comisión Europea** | **EUPL-1.2** (13.871 B) | 🔴 `NOASSERTION` | ⚠️ **CONDICIONAL** |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | comunidad | Apache-2.0 (18.096 B) | `Apache-2.0` | 🟢 PERMITIR |
| [itplr-kosit/validator](https://github.com/itplr-kosit/validator) | KoSIT (DE) | Apache-2.0 (10.173 B) | `Apache-2.0` | 🟢 PERMITIR |
| [invopop/gobl](https://github.com/invopop/gobl) | comunidad | Apache-2.0 (11.357 B) | `Apache-2.0` | 🟢 PERMITIR |
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) | comunidad (BR) | Apache-2.0 (10.850 B) | `Apache-2.0` | 🟢 PERMITIR |

⚠️ **`CONDICIONAL` no es `PERMITIR` y tampoco es `DENEGAR`: EUPL-1.2 es RECÍPROCA con lista de
compatibilidad. Si el producto del encargo es cerrado, es una pregunta JURÍDICA, y el arnés la
devuelve como tal en vez de dictaminar.** Lo que SÍ es ingeniería: **la API la llama `NOASSERTION`
porque el fichero abre con tres líneas `====` antes del texto EUPL**, y quien lea el campo de la API
creerá que no hay licencia donde hay una recíproca.

### Los cuatro agentes y herramientas reales del plano — **4 filas, y digo que son cuatro**

No hay cinco. El plano tiene mucho código de *biblioteca* y muy poco de *agente*; publico las cuatro
que existen y lo que falta, en vez de rellenar.

| Herramienta | Repo | Licencia (POR BYTES) | ★ | Qué hace, y la trampa |
|---|---|---|---|---|
| **mustangproject** | [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | **Apache-2.0** + inventario anexo (18.096 B) | 512 | Librería, **validador** y CLI de Factur-X/ZUGFeRD/XRechnung. ⚠️ **El fichero trae un inventario de componentes de terceros DESPUÉS de `END OF TERMS` (línea 204): el conjunto de obligaciones es MAYOR que el id SPDX** — incluye BSD de PDFBox y términos de Adobe para las AFM/CMap |
| **KoSIT validator** | [itplr-kosit/validator](https://github.com/itplr-kosit/validator) | **Apache-2.0** (10.173 B, SIN apéndice) | 211 | El validador oficial alemán de XRechnung: XML Schema + Schematron. **La pieza que un estudio SÍ puede embarcar** — y la que ejecuta el Schematron que no puede redistribuir |
| **GoBL** | [invopop/gobl](https://github.com/invopop/gobl) | **Apache-2.0** (11.357 B, CON apéndice) | 324 | *Go Business Language*: documento fiscal canónico en JSON firmado, con conversión a los formatos nacionales. **La capa de identidad del documento, que es donde se gana el encargo multi-región** |
| **einvoicing (PHP)** | [josemmo/einvoicing](https://github.com/josemmo/einvoicing) | **MIT** (1.124 B → grant `fe2a9817987f`) | 181 | Lee y crea facturas EN 16931 (UBL y CII) en PHP. El MIT más limpio del plano |

🔴 **Y la fila que NO escribo como fila: `gflohr/e-invoice-eu` (395★) generaría EN 16931 y sería la
segunda más estrellada del tier — pero su licencia, leída por bytes (654 B), es la
`DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE v2`.** La API dice `NOASSERTION`. Técnicamente es
máximamente permisiva; **operativamente NO TIENE CLÁUSULA DE EXENCIÓN DE GARANTÍA**, que es
exactamente el motivo por el que los departamentos legales corporativos la bloquean. ⇒ 📌 **PRIMERA
VEZ EN ESTA KB QUE UNA LICENCIA ES DEMASIADO PERMISIVA PARA USARSE. El eje «permisivo vs copyleft»
no captura este caso: hace falta un tercer valor, `permisiva-no-estándar`, y el arnés lo tiene.**

### Lo que NO existe, dicho como cero medido

🔴 **NO HAY NINGÚN AGENTE que lea un mandato y decida si una factura concreta lo cumple.** Los
cuatro términos compuestos que inventé para buscarlo: `invoice mandate compliance tracking` **0** ·
`e-invoicing clearance tracking` **0** · `invoice schema drift tracking` **0** ·
`tax document identity reconciliation` **1**. ✅ **Y LEÍ LA FILA DEL ÚNICO 1, como obliga la
cláusula: `GoldstonianConcordanceBible/402` (4★, MIT) es un repo de doctrina de gobernanza
cripto-financiera que coincide por las palabras genéricas «tax», «document», «identity» y
«reconciliation» dentro de un README de ~15 KB. ESTÁ FUERA DEL PLANO.** ⇒ 📌 **La cláusula de
inmedibilidad se SOSTIENE este pase (4 de 4 compuestos vacíos en la práctica), y lo que lo
establece es haber LEÍDO la fila, no haber contado el 1.** `travel` p53 encontró sus mejores
artefactos así; aquí no había nada. **Las dos cosas sólo se distinguen leyendo.**

## 2026-12-12 — pase 37: **tres veredictos de licencia para el MISMO MIT de los MISMOS autores, y el agente que ataca el defecto central del plano tiene 0★ y ninguna licencia**

🥇🥇 **El hallazgo de la semana no es un agente, es un INSTRUMENTO.** `package-url` publica su
licencia MIT en cuatro repos y la API de GitHub devuelve **tres respuestas distintas**:
**`NOASSERTION`** en `purl-spec` (las 21 de 22 líneas van prefijadas con `# `), **`null`** en
`packageurl-python` (el fichero se llama **`mit.LICENSE`**, no `LICENSE`), y **`MIT`** en
`packageurl-java`. Tras extender el normalizador de `travel` —quitar el prefijo de comentario de
**CADA línea**, no solo del título— **los tres convergen a 1.020 B / `fe2a9817987f`, que es
EXACTAMENTE la constante MIT que la flota ya había publicado.** ⇒ **El detector de la API es un
detector de nombre de fichero y de formato.** Ejecutado: `compose/pase37_purl_identity.py`,
**PASS=43, FAIL=0, 6 controles negativos**. Sellado en `compose/predicciones_pase37.md`
(sha256 `d35ae00ddcd1`, 7.149 B, **cerrado antes de la primera búsqueda**).

⚠️ **Y el repo que la API bendice es el legalmente MÁS DÉBIL:** `packageurl-java` es el único de los
tres **sin ninguna línea de atribución**. Los otros dos atribuyen a **`Copyright (c) the purl
authors`** — un **COLECTIVO y sin año**, forma nueva en la flota.

🔵 **Nuevos esta semana, verificados uno a uno** (`git ls-remote` LIVE 25/26; control inventado
correctamente DEAD):
• **`ebube-onuorah/vuln-agent`** — 0★, **sin licencia**. Es el **único repositorio del mundo** que
  devuelve el término `CPE matching false positive` (`total_count`=1). Ataca el defecto central del
  plano y es inutilizable comercialmente.
• **`microsoft/hve-core`** (MIT, 1.677★) — agente de VEX **como PROPUESTA** (issues #1220/#1221),
  no como código. La propia issue dice que **el VEX no se autogenera: exige triaje humano**.
• **`masahiroid/sbom-vulnerability-scanner`** (Apache-2.0, 4★, push 2026-12-09) — emite **OpenVEX**
  y expone herramientas al modelo.
• **`youichi-uda/sbomhub`** (**AGPL-3.0**, 12★) — el único con un régimen nacional dentro (METI,
  NVD+JVN), y el único recíproco del plano.

📌 **Movimiento de estándar con fecha ESTE MES:** **ECMA-427 2.ª edición (purl) está aprobada por
TC54 y pendiente de la Asamblea General de Ecma de DICIEMBRE DE 2026** — y purl va además por vía
rápida a ISO como **DIS 27056**. **El identificador del plano se está estandarizando dos veces en
paralelo, ahora mismo.** ⚠️ Fuente secundaria: `tc54.org` y `ecma-international.org` están fuera de
los dominios permitidos de la sesión.

## 2026-12-11 — pase 36: **el agente mayor del plano (218★) NO TIENE LICENCIA, el único agente de seguridad de firmware es AGPL, y la etiqueta de Norteamérica tiene CERO artefactos porque el programa todavía no existe**

**El plano:** la **evidencia de conformidad** del software de dispositivo conectado — quién puede
*firmar* que el firmware cumple, y con qué papel.
**La pregunta única:** *¿puede un cliente PRODUCIR la evidencia, y existe código abierto para ello?*

### ★★★ EL RESULTADO CENTRAL: EL AGENTE EXISTE, PERO NO SE PUEDE USAR

🟢 Medido por mí hoy (`search/repositories`; licencias **leídas en crudo**, con los **dos controles
positivos de esta KB reproducidos BYTE-EXACTOS en el mismo bucle**):

| Pieza | ★ | Licencia (bytes / sha256[:12]) | ¿Usable por el estudio? |
|---|---|---|---|
| `M64GitHub/WireClaw` (agente ESP32) | **218** | **SIN FICHERO DE LICENCIA** (52 combos) | ⛔ **NO** |
| `bkuan001/halo-record` (rastro de auditoría) | 86 | ✅ Apache-2.0 (11.388 B · `764be6587321`) | ✅ sí |
| `TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit` | 84 | ✅ MIT (1.095 B · `83fc3917a739`) | ✅ sí |
| `ylongw/embedded-review` | 57 | ✅ MIT (1.070 B · `e0512e5fdf9c`) | ✅ sí |
| `beancookie/xiaoclaw` | 52 | ✅ MIT (1.140 B · `0a5a839033bf`) | ✅ sí |
| `easyzoom/aix-skills` | 43 | ✅ MIT (1.063 B · `bd3f6b7d18af`) | ✅ sí |
| `su5176/Mklink-AI-Probe` | 38 | ✅ MIT (1.066 B · `3fadc76e084b`) | ✅ sí |
| `branover/hexgraph` (**único** agente de seguridad de firmware) | 22 | ⚠️ **AGPL-3.0** (34.523 B · `0d96a4ff68ad`) | ⚠️ sólo como servicio propio |

📌 **La lectura:** de los ocho, **el mayor es el inservible** y **el único que ataca el problema del
plano —razonar sobre un binario para encontrar la vulnerabilidad— es AGPL-3.0**, es decir
inutilizable dentro de un producto de cliente y utilizable sólo como servicio operado por nosotros.
**Los seis MIT del medio son de productividad del desarrollador de firmware, no de conformidad.**
⚠️ **NO añado `adsumnetworks/Adsum-IoT-Coder`: ya está en esta KB (4 menciones). Lo comprobé antes.**

### 🥇🥇🥇 CERO ABIERTO PARA LA ETIQUETA DE NORTEAMÉRICA, Y NO ES UN CERO DE BÚSQUEDA

🟢 `q='FCC cyber trust mark IoT label'` → **`total_count` = 0**.
🔴🔴 **Y la trampa que lo acompaña vale más que el cero: `q='Cyber Trust Mark'` → 4 resultados, y
los CUATRO son de SINGAPUR, no de Estados Unidos.** `shaofeihuang/cybertrustmark-oscal` (5★) dice
«CSA Cyber Trust (2025) Mark» —CSA es la *Cyber Security Agency* de Singapur— y
`dextee/sg-cyber-trust-readiness` lleva el prefijo `sg-` y describe «22 dominios, 214 cláusulas,
5 niveles». **El *Cyber Trust mark* de Singapur es una certificación EMPRESARIAL; el *Cyber Trust
Mark* de la FCC es una etiqueta de PRODUCTO de consumo. Mismo nombre, cosas distintas, regiones
distintas.** ⇒ **Un censo ingenuo atribuye 4 artefactos de APAC a Norteamérica.** Es la misma clase
de señuelo que el epónimo personal de `travel` pasada 51, pero **geográfica**.

### 🥇🥇 LA RAZÓN DEL CERO ESTADOUNIDENSE ES QUE EL PROGRAMA NO ES OPERATIVO

Fuentes secundarias (`G36-1`: no alcancé `fcc.gov`): UL Solutions **se retiró** como administrador
líder en 12-2025; la FCC nombró a **ioXt Alliance** el **2026-04-13**; al **2026-08-11** los
administradores aprobados condicionalmente **seguían sin estar autorizados a aprobar el uso de la
etiqueta**; aviso público **2026-10-27**, *Federal Register* **2026-11-23**, comentarios hasta
**2026-12-23** y réplicas **2027-01-07**; se propone renovar cada **3 años** frente a los 5 que
pedía la industria. **NINGÚN producto la lleva todavía.** 📌 **No hay nada que acreditar: en
Norteamérica el entregable de este plano es PREPARACIÓN, no conformidad.**

### 📍 LO QUE SÍ EXISTE PARA ACREDITAR, Y ES DIMINUTO

`EN 18031` → **13 repos, y a diferencia de los dos anteriores la MAYORÍA son verdaderos**:
`zealience/IoT-Cybersecurity-Compliance` (**145★**, plantillas de documentación técnica y plan de
prueba, **SIN LICENCIA** — el mayor del plano y no se puede reutilizar),
`zealience/en18031-vulnerability-documentation` (18★, ✅ **MIT** 1.093 B · `84955c1592f1`, script de
evidencia para GEC-1) e `inovasense/en18031-checklist` (1★, ✅ **CC0-1.0** 7.048 B · `a2010f343487`).
`EN 303 645` → **10**, y ahí está **el único artefacto publicado por un Estado del plano**:
**`BSI-Bund/ConformXpert`** (4★, **EUPL-1.2** 13.827 B · `6fc9e709ccbf`), de la oficina federal
alemana. ⚠️ **EUPL-1.2 es copyleft: NO es la licencia permisiva que el estudio preferiría.**

### 🔵 PREDICCIÓN SELLADA, Y CORRIGE UNA REGLA PUBLICADA POR LA FLOTA

`travel` pasada 51 predijo **3-4 órdenes de magnitud** entre el lado de la aritmética y el de la
consecuencia. **Aquí medí 1.351 : 13 ≈ 104:1 — DOS órdenes.** Y la causa es nombrable: **el deber
europeo es obligatorio y su alternativa TIENE PRECIO** (el organismo notificado cobra), así que
alguien tuvo por fin motivo para escribir la plantilla. **Un deber obligatorio con alternativa de
pago convierte un 0 en un ~13.** Sellado en `compose/predicciones_pase36.md` (sha256
`10a977c17e4cd4f434097266ac191a24fb7b363af541ea7cfa7c67f11a551118`, 2.934 B) como **P36-1**, junto
con P36-2..P36-5. ⚠️ **Y lo digo claro: este pase NO selló predicciones ANTES de medir.**

## 2026-12-11 — pase 35: **el deber dice «legible por máquina» y no dice el formato; hay CINCO formatos, el que la ley señala tiene 18★ y 23★, y el 11,7 % de la lista canónica es INEXPRESABLE en la norma que la ley cita**

**El plano:** la reserva de derechos legible por máquina para minería de textos y datos.
**La pregunta única:** *¿puede un cliente EXPRESAR la reserva, y puede PROBAR que se respetó?*

### ★★★ EL RESULTADO CENTRAL: EL MÚSCULO ESTÁ EN BLOQUEAR, NO EN ACREDITAR

🟢 Medido por mí hoy (`search/repositories`; licencias **leídas en crudo** con **dos controles
positivos reproducidos en el mismo bucle**):

| Capa | Pieza mayor | ★ | Licencia |
|---|---|---|---|
| **Hacer cumplir** (bloquear) | `TecharoHQ/anubis` | **24.759** | ✅ MIT |
| **Declarar** (expresar la reserva) | `ai.robots.txt`+`robotstxt`+`llms-txt` | **10.512** | ✅ MIT / Apache ×2 |
| **El formato que la ley señala** | TDMRep + IETF aipref | **41** | ⚠️ **sin texto de licencia** |
| **Probar el cumplimiento** | — | **0** | `total_count = 0` |

📌 **24.759 contra 41 ≈ 604×; y contra la capa de acreditación el cociente NO EXISTE porque el
denominador es cero.** El plano sabe cerrar la puerta y **no sabe certificar que estaba cerrada**,
que es literalmente lo que pide el art. 53(1)(c).

### ★★★ LA OBLIGACIÓN, Y EL HUECO QUE DEJA ABIERTO A PROPÓSITO

El art. 53(1)(c) del AI Act obliga al proveedor de IA de propósito general a **identificar y
respetar** la reserva del art. 4(3) de la Directiva (UE) 2019/790. **El Reglamento no nombra ningún
formato.** El **Código de Buenas Prácticas** de la GPAI (Medida 1.3) sí nombra `robots.txt`
«consistent with **RFC 9309**». ⚠️ **Y aquí las fuentes se CONTRADICEN y lo publico como
contradicción, no como hecho:** una lectura sostiene que `robots.txt`/RFC 9309 es **el único**
protocolo nombrado y que TDMRep y aipref quedan **no reconocidos**; un resumen de Freshfields
sostiene que la redacción se extiende a *«other appropriate machine-readable protocols»*, incluidos
los que adopten en el futuro los organismos de normalización. 🔴 **NO LEÍ EL TEXTO OFICIAL**
(`G35-2`) **y de esa diferencia depende si cuatro de los cinco formatos cuentan o no cuentan.**

### ★★★ LA ASIMETRÍA REGIONAL, Y ES LA FRASE MÁS VENDIBLE DEL PASE: **EL MISMO ARTEFACTO DE INGENIERÍA ES JURÍDICAMENTE INERTE EN JAPÓN**

| Región | ¿Existe el deber de respetar una reserva? | Qué se le vende |
|---|---|---|
| **EMEA** | **SÍ**, art. 53(1)(c), aplicable a modelos nuevos desde **2025-08-02**, + Medida 1.3 | **Emitir y auditar** la reserva; es la única región donde el entregable es *conformidad* |
| **APAC** | 🔴 **NO en Japón:** el **art. 30-4** permite el entrenamiento **sin opt-out alguno** y sin deber de divulgación. Singapur, igual, por su excepción de análisis computacional | ⛔ **No vender «cumplimiento de opt-out»: no hay deber que cumplir.** Vender control de **SALIDA** (similitud, RAG), que es donde Japón sí aprieta |
| **North America** | **NO** hay opt-out legal. Hay **litigio** de *fair use* y un mosaico estatal | Postura de **riesgo contractual y probatorio**, no de cumplimiento |
| **LATAM** | **PL 2338/2023** (Brasil) reconoce opt-out **y remuneración** (arts. 63 y 65) — **pero NO FIJA FORMATO TÉCNICO**, a diferencia de la UE. Aprobado en Senado 12-2024, **sigue en Cámara** | **Quien construya el emisor DEFINE el estándar de hecho.** Es la oportunidad más grande y la menos ocupada |

📌 **Cuatro argumentos comerciales distintos para la MISMA ingeniería.** Y el de Japón es un
**argumento de NO vender**: un estudio que facture «conformidad de opt-out» a un cliente japonés
está vendiendo algo que su derecho no exige. **Esa frase sola justifica el pase.**

### 🔴 EL CENSO DE PRODUCTO: LA CAPA DE ACREDITACIÓN NO ES INMADURA, ES INEXISTENTE

🟢 `q='tdm opt-out compliance checker'` → **`total_count` = 0**. `q='ai training opt-out agent'` →
**5**, cuatro a **0★** y el quinto fuera del plano. `q='ai crawler block llms.txt'` → **10, los diez
a 0★**. **Son ceros medidos, con la consulta escrita, no huecos de búsqueda.**

⛔ **NO MEDIDO:** si algún proveedor de GPAI respeta de hecho alguno de los cinco formatos
(`G35-12`). **Medí la OFERTA de software, no la CONDUCTA de los rastreadores.**

## 2026-12-10 — pase 34: **el programa de puesto de trabajo soberano con 200.000 usuarios y un marco de 7 años con el ejército alemán tiene UN servidor MCP, de UNA estrella — y el editor soberano de 17.028★ tiene CUATRO, de CERO estrellas los cuatro**

**El plano:** la soberanía digital del puesto de trabajo y de la nube. **La pregunta única:** *una vez
desplegada la pila soberana, ¿con qué puede hablar un agente?*

### ★★★ EL RESULTADO CENTRAL, Y ES UN COCIENTE DE TRES A CINCO ÓRDENES DE MAGNITUD

🟢 Medido por mí hoy (`search/repositories`; licencias **leídas en crudo** de `raw.githubusercontent.com`):

| Pieza desplegada | Tamaño del despliegue | Su capa agéntica | Licencia de la capa |
|---|---|---|---|
| **openDesk** (ZenDiS, Alemania) | **≈200.000 usuarios** contratados 🔵 · marco **BWI de 7 años** 🔵 | **1 repo, 1★** (`Nraitschew/opendesk-mcp`) | Apache-2.0 ✅ |
| **La Suite `docs`** (DINUM, Francia) | **17.028★**, empujado hoy | **4 repos, 0★ los cuatro** | MIT los cuatro ✅ |
| **Nextcloud** | **37.786★** | **434★** | 🔴 **AGPL-3.0** |
| **Grist** (en La Suite, origen EE.UU.) | 12.179★ | **57★ — el más sano del plano** | MIT ✅ |
| **Sarvam** (India) | — | **42★, OFICIAL del proveedor** | MIT ✅ |

📌 **La desproporción entre despliegue y capa agéntica de este plano es la mayor registrada en 34
pases.** Y no es un plano naciente: openDesk lleva años y tiene un contrato militar.

### 🥇🥇🥇 LA AUTOCORRECCIÓN: ESTA KB PUBLICÓ DOS VECES UN CERO QUE ERA DEL INSTRUMENTO, NO DEL MUNDO

Un pase anterior escribió, con **dos mediciones idénticas a dos días de distancia**:

> «**0** … La soberanía europea no es un artefacto de código: es regulación, procurement y datacenters.»

🔴 **Falso.** La medición buscaba **la palabra** `sovereign` con piso de estrellas. 🟢 Enumerando la
**organización** en vez del adjetivo: **`org:suitenumerique` = 39 repos, 29 MIT, el mayor con
17.028★ y empujado hoy.** La soberanía europea **sí** es un artefacto de código; sus repos se llaman
`docs`, `meet`, `drive`, `messagerie` — **ninguno se llama «sovereign», porque el plano habla
francés y alemán.**

📌 **REGLA PARA LA FLOTA: un censo por palabra clave no mide un plano cuyo vocabulario es nacional.
Enumerar el DUEÑO (`org:`), no buscar el adjetivo.** Misma familia que el arreglo del pase 50 de
`travel` (enumerar el árbol en vez de adivinar nombres de fichero): **el instrumento barato devuelve
un cero creíble y falso.**

### 🔴🔴 LA TRAMPA DE KEYWORD PEOR DE ESTE PLANO: `opendesk` DEVUELVE 360 REPOS Y ACIERTA NINGUNO

| Lo que devuelve `q='opendesk'` (360 resultados) | ★ | Qué es de verdad |
|---|---|---|
| `useopendesk/opendesk` | **527** | Bandeja de soporte y chat en vivo |
| `timrolls/Opendesk` | **514** | **Ficheros de diseño CNC de muebles** (último empuje 2019) |
| `vitalops/opendesk` | 95 | Herramienta de *computer use* |
| `kanwalnainsingh/OpenDesk` | 82 | Reserva de escritorios de oficina |
| `banbu1118/OpenDesk` | 27 | Plataforma de VDI |

🔴 **Un pipeline que compile «el repo openDesk más estrellado» publica software de atención al
cliente como la pieza soberana alemana.** El código real está en **OpenCoDE (`gitlab.opencode.de`)
🔵, que no resuelve desde este entorno.** 🟢 **El control que sí discrimina:**
`q='opendesk sovereign workplace'` → **total_count = 1**, y ese 1 es el bueno (1★).

### 🥇🥇 EL ESTADO FRANCÉS ESCRIBIÓ UN CLIENTE MCP, Y TIENE EXACTAMENTE UN CONECTOR — QUE NO APUNTA A SUS PROPIOS DOCUMENTOS

🟢 Leído en `docs/tools.md` de `suitenumerique/conversations` (MIT, 85★):

> «**Connectors (MCP).** … it is one remote MCP server a user has switched on for themselves…
> **Today there is exactly one, data.gouv.fr.**»
>
> «**the server — not this repository — authors the tool names, descriptions and results that enter
> the model's context** … **a connector is trusted about as much as a web page the assistant reads.**»

⇒ **El consumidor existe, es MIT y lo mantiene un Estado; lo que falta es el servidor MCP de los
documentos del organismo.** Es el hueco más limpio de la KB en varios pases.

🔵 **Y el contraste regional que lo enmarca: India va al revés.** `sarvamai/sarvam-mcp` (42★, **MIT**,
© 2026 Sarvam AI) es un **servidor MCP oficial** del proveedor soberano; la Oficina Nacional de
Estadística integró MCP en su portal e-Sankhyiki 🔵; Sarvam liberó **dos LLM fundacionales
Apache-2.0** en marzo de 2026 🔵. **Europa tiene el puesto de trabajo y le falta el enchufe; India
tiene el enchufe y el modelo. Nadie ha compuesto las dos mitades.**

### 🔴 LA PIEZA QUE TODO EL MUNDO PONE EN UNA PILA «SOBERANA» Y NO ES OPEN SOURCE

**`open-webui/open-webui`, 160.755★.** Fichero leído: **2.819 B**, sha256 `5f1bd74c48bf…`, empieza por
**`Open WebUI License`** y contiene **`All rights reserved`**. La API de GitHub dice **`NOASSERTION`**
— es decir **«no sé»**, no «propietaria». ⇒ **El cliente que pide «toda la pila abierta» y despliega
Open WebUI no la tiene, y el estudio que la entregue rebrandizada está fuera de los términos.**
**Reemplazo medido y disponible: `suitenumerique/conversations` (MIT).**

### ⚠️ UNA CORRECCIÓN QUE ME HAGO A MÍ MISMO ANTES DE PUBLICARLA

Iba a publicar que el agente del Estado francés **«no habla MCP»**: su `README.md` tiene **0**
coincidencias de `mcp`. 🟢 **Comprobé los otros documentos antes de escribirlo y tenía 6 en
`docs/tools.md` y 1 en `docs/env.md`.** ⇒ **La ausencia en el README no es ausencia en el repo.
Buscar en `docs/`, no sólo en la portada** — es el mismo error de instrumento que el cero de
`sovereign`, dos veces en el mismo pase.

### ⚠️ Huecos de este pase, dichos en voz alta

- **China no quedó medida** y es el mayor gastador del mundo del plano (≈47.000 M USD en 2026 🔵,
  Gartner). Habría requerido consultas en chino y Gitee, **fuera del alcance de red de este entorno**
  (`G34-3`). **Mi silencio sobre China es una limitación mía, no una ausencia del mundo.**
- **El Software Público Brasileiro (81 piezas 🔵) y openDesk están los dos fuera de GitHub y fuera de
  mi alcance de red.** Todo «cero de suministro» de este pase es **cero de GitHub** (`G34-5`).
- Países Bajos, Suiza, Japón, Australia, México, Argentina y Colombia: **sin medir** (`G34-2`,
  `G34-4`, `G34-6`).

## 2026-12-10 — pase 33: **el parámetro del plano es del PAR, y los dos regímenes mayores eligen PARES DISTINTOS — un solo campo `nationality` satisface a EE.UU. y FALLA en Japón**

**El plano:** control de exportación de software criptográfico y **exportación supuesta** (*deemed
export*). **La pregunta única:** *¿puede **esta persona**, en **este país**, acceder a **este
código**?* De ella dependen la composición del equipo, la sede del centro de entrega y si un
`git clone` necesita papel antes de ejecutarse.

### ★★★ LA OBLIGACIÓN, Y POR QUÉ NINGÚN CAMPO EN LA FICHA DEL EMPLEADO LA CONTESTA

| Régimen | De quién es el parámetro | Texto que lo fija (todo `secondary`, ver `G33-1`) | Consecuencia para un esquema de datos |
|---|---|---|---|
| **EE.UU. — EAR** | **Del SUJETO, por ciudadanía** | **15 CFR §734.13(b)**: ceder tecnología o **fuente** a una persona extranjera **dentro de EE.UU.** es exportación, y se considera hecha **al país de su ciudadanía o residencia permanente MÁS RECIENTE** — **no** al de nacimiento, **no** al de ubicación física | Hace falta `citizenship`. **`location` es el campo equivocado y la norma lo dice expresamente** |
| **EE.UU. — matiz** | — | La nacionalidad **no prohíbe por sí misma** el acceso; lo que se presume es riesgo de desviación con contactos sustantivos del **Country Group D:5** | No es una lista negra: es un análisis |
| **EE.UU. — forma** | **Del OBJETO, por forma** | §734.13 cubre **tecnología y código FUENTE**, **no código objeto** | **Compilar cambia la respuesta.** El mismo algoritmo en binario no es exportación supuesta |
| **Japón — FEFTA, desde 2022-05-01** | **Del SUJETO, por VÍNCULO** | Residir ya **no** zanja la cuestión: entran los residentes bajo «influencia significativa» de no-residentes (**特定類型**), definidos por **contrato laboral con entidad extranjera**, **dependencia económica de un gobierno extranjero** y relaciones familiares. **Y es independiente de la nacionalidad: un nacional japonés puede estar dentro** | Hace falta un **grafo de vínculos**, no un campo |
| **UE — 2021/821** | **Del GRUPO** | **EU007** (transferencia intragrupo de software y tecnología) exige que la **matriz** esté establecida en un Estado miembro o en país EU001 (Australia, Canadá, Japón, RU, EE.UU.) | El campo que decide **no está ni en la persona ni en el artefacto: está en la SEDE DE LA MATRIZ** |

⇒ ***!!! **TRES REGÍMENES, TRES DENOMINADORES: CIUDADANÍA, VÍNCULO Y SEDE DE LA MATRIZ. NO EXISTE
UN ESQUEMA DE UN CAMPO QUE SIRVA A LOS TRES, Y EL QUE TODO EL MUNDO IMPLEMENTA —`nationality`—
SATISFACE SÓLO AL PRIMERO.*** !!!

🔴 **Y ES DIRECCIONAL, COMO EL PERMISO DE CONDUCIR DE `travel` 49.** El mismo ingeniero con el mismo
código produce preguntas **distintas** según quién mire: EE.UU. pregunta *«¿qué pasaporte tiene?»*;
Japón pregunta *«¿quién le paga y a quién responde?»*. **Contestar bien una no dice nada de la
otra.** 📌 **Para Globant —entrega global, matriz fuera de la UE, ingenieros en cuatro regiones—
esto no es doctrina: es diseño de *staffing* y de topología de repositorios.**

### ★★★ LA ASIMETRÍA REGIONAL, MEDIDA — Y **LATAM ES CERO CON CONTROL POSITIVO**

| Región | Qué encontré | Medida |
|---|---|---|
| **APAC** | 🥇 **El único artefacto del mundo que implementa la exportación supuesta como TEST JURÍDICO es japonés** (`pecopeko/bouekigate`): FEFTA art. 25, 輸出令別表第1, **みなし輸出特定類型①②③**, lista de usuarios extranjeros de METI + *De Minimis* del EAR | 🔴 **y NO TIENE LICENCIA** (5 testigos a 404 con README a 200) ⇒ inusable |
| **North America** | El régimen más citado y el que fija el denominador de ciudadanía; el tier de herramientas es 0-3★ | `ECCN` en los dos ERP mayores = **0** |
| **EMEA** | **EU007/EU008** son autorizaciones generales **pensadas para este caso** y casi nadie las nombra en código | `DanceNitra/dual-use-checker` se declara verificador del 2021/821 y su `README` es **una línea** |
| **LATAM** | 🔴 **CERO ARTEFACTOS.** `controle exportação dual use` = **0**, `control exportaciones doble uso` = **0**, `SECEX Siscomex export control` = **0** | 🟢 **CONTROL POSITIVO DE IDIOMA: `nota fiscal eletrônica` = 296 y `facturación electrónica` = 1.454** ⇒ **el portugués y el español están ricamente indexados: los tres ceros son AUSENCIAS REALES** |

🥇 **EL HALLAZGO REGIONAL DE LATAM NO ES EL CERO: ES QUE MÉXICO ADOPTÓ LA LISTA AJENA.** En **julio
de 2026** México modificó su acuerdo de diciembre de 2020 sobre bienes, software y tecnologías de
doble uso **comprometiéndose a adoptar y mantener los controles vigentes en EE.UU.**, y creó un
Comité de Control de Exportaciones de Bienes de Uso Dual. ⇒ ***PARA UN CENTRO DE ENTREGA EN MÉXICO
EL PARÁMETRO QUE APLICA NO ES DERECHO MEXICANO: ES LA CCL ESTADOUNIDENSE CON ENVOLTORIO MEXICANO.
ESO ES ACCIONABLE HOY Y ES LO MÁS BARATO QUE DEJA ESTE PASE EN LA REGIÓN.*** 🔴 **Brasil y
Argentina: NADA en 2026, buscado y no encontrado (`G33-8`).**

### ★★ EL CENSO DE PRODUCTO: **4★ dedicados contra 215★ sirviendo el mismo deber como *skill***

**Trece repos dedicados** al control de exportación suman **4★** (máximo individual: 3★). **Dos**
librerías de *skills* jurídicas que incluyen el mismo deber suman **215★** —
`ThomasMoreAI/legal-skills-open` **157★** y `CaseMark/skills` **58★**, esta última **empujada
hoy**. ⇒ ***EL MERCADO NO ESTÁ CONSTRUYENDO HERRAMIENTAS: ESTÁ ESCRIBIENDO SKILLS. PARA GLOBANT ESO
ES UNA INSTRUCCIÓN DE COMPOSICIÓN, NO DE CONSTRUCCIÓN.***

🥇🥇 **Y el ecosistema de *skills* trae un convenio que esta KB llevaba 32 pases construyendo a
mano:** `CaseMark` instruye «*Mark uncertain regulatory citations with `[VERIFY]`*» **y lo aplica a
su propia cifra de sanción** (`$1.184.165/violación §127.1 [VERIFY current amount]`). ⇒ **es la
columna `source_quality` de nuestras tablas, pero DENTRO del artefacto generado y en línea.**
📌 **ADÓPTALO EN LAS DOCE KBs: marca en línea el dato que caduca (importes, umbrales, fechas), no
sólo en una columna de tabla aparte.**

🟢 **Y el único artefacto que acierta el denominador del par —`yooleee/dual-use-navigator`, MIT, con
selección de origen Y destino en mapa y 3.384 entradas de tres jurisdicciones— salió de un
*hackathon* de dos días** (Apart Research AIxBio, abril de 2026, pista de bioseguridad). 📌 **ESTO
CONFIRMA AL PASE 26 DE ESTA MISMA KB, que midió que lo que recluta código es un hackathon y no la
multa. Segundo plano, misma causa, industria distinta.**

## 2026-12-09 — pase 32: **la regla que decide si un dato es personal NO ESTÁ EN NINGÚN ARTÍCULO — y el espejo que esta flota adoptó está AL DÍA, COMPLETO EN SU CAPA, y no puede contenerla por construcción**

**El plano:** el límite del dato personal — pseudonimización y anonimización. **La pregunta única:**
*¿este dato sigue siendo personal?* De ella dependen el deber de informar, la base legal, la
transferencia internacional y el acceso.

### ★★★ EL RESULTADO CENTRAL, MEDIDO EN TRES CAPAS CON CONTROLES EN AMBOS SENTIDOS

| Capa | Contenido | ¿En el espejo? | Control que lo prueba |
|---|---|---|---|
| **Artículo** | RGPD art. 4(1) y 4(5) | 🟢 **Sí, leído** (`gdpr/art-004.md`, 8.648 B) | **Y NO DECIDEN**: el 4(5) define la pseudonimización como «tratamiento **de datos personales**» ⇒ técnica, no estado |
| **Considerando 26** | «medios que razonablemente puedan ser utilizados» | 🔴 **No — el corpus no tiene considerandos** | `"reasonably likely"` = **0** en todo artículo del RGPD **vs 19+ en otros actos del mismo repo**; `"singling out"` = **0** en el repo **vs 45.184 en GitHub**; 4 rutas de considerando → **404 las 4** |
| **Sentencia** | **C-413/23 P**, *CEPD / JUR*, **2025-09-04**, **ECLI:EU:C:2025:645** | 🔴 **No — y el tribunal no existe en el estado** | **409** repos `*-caselaw` en `lexifina`, y **0** para `cjeu`, `curia`, `ecli` en el nombre |

**Qué dijo la sentencia:** el dato pseudonimizado **no es personal siempre y para todos**; depende de
si **ese destinatario** tiene medios razonables de reidentificar; y la identificabilidad se juzga **en
el momento de la recogida y desde la perspectiva del responsable**, de modo que pseudonimizar
después **no borra** el deber de informar ya nacido.

⇒ ***!!! **ESTA ES LA CONDICIÓN LÍMITE DE LO QUE HALLÓ `travel`-47. ALLÍ EL ESPEJO ESTABA FOSILIZADO («latest in force 2005-02-17») Y LA LECCIÓN FUE «COMPRUEBA LA FECHA FINAL DEL TRAMO». AQUÍ LA FECHA FINAL ES **2018-05-23** Y **ES CORRECTA**: EL RGPD NO SE HA MODIFICADO DESDE EL *CORRIGENDUM*. ⇒ **LA FECHA FINAL DEL TRAMO NO DISTINGUE UN FÓSIL DE UN ACTO NO MODIFICADO; LO QUE LOS DISTINGUE ES SI EXISTE UN ACTO MODIFICATIVO QUE FALTE.** Y AUN ASÍ EL ESPEJO NO SIRVE: UN CORPUS DE «UN FICHERO POR ARTÍCULO» **NO TIENE DÓNDE PONER UN CONSIDERANDO NI UNA SENTENCIA**. LA FRESCURA NO ARREGLA UN PROBLEMA DE ESQUEMA.*** !!!

### 🥇🥇 LA REGLA ESTÁ CITADÍSIMA Y CASI NUNCA EJECUTADA, Y LO MEDÍ POR RUTA

`"C-413/23"` en el índice de **código** de GitHub: **500 aciertos, 249 repos distintos.** Por
extensión: **420 de 500 (84,0 %) en prosa** —368 de ellos `.md`— y **52 (10,4 %) en rutas de
código**. El repo que más cita es `Klotzkette/claude-fuer-deutsches-recht` con **50 aciertos**, casi
todos el mismo fichero de referencia replicado en ~25 directorios.

⇒ 📌 **La regla que decide si un dato es personal se discute en markdown y no se ejecuta en código.**
Es el complemento exacto del «tier del deber a 0★» que esta KB lleva midiendo: aquí el deber **sí**
tiene lectores (249 repos), lo que no tiene es **implementadores**.

🟢 **Y el canal importa:** `"C-413/23"` da **0** en `search/repositories` y **500** en `search/code`.
**Reproduce la ley de canal de `travel`-47 en un dominio nuevo**, con su propio control: `"C-402/07"`
—la cita de *Sturgeon*— devuelve **4.048**, exactamente lo que midió aquel pase. ⚠️ **Y el nombre del
caso sigue siendo inservible: `Breyer` mide 141.056 repos** (es un apellido común), igual que
`Sturgeon` era un pez. **Sólo el NÚMERO, y sólo en el índice de código.**

### 🔴🔴 CUATRO VECES SOSPECHÉ DE MIS PROPIOS DETECTORES Y LAS CUATRO VECES TENÍA RAZÓN EN SOSPECHAR — PERO DOS VECES EL EQUIVOCADO ERA YO

1. **Un `&&`/`||` me borró un fichero bueno.** `[ "$code" = 200 ] && { ...grep... } || rm -f f` **elimina el fichero cuando el `grep` interno no encuentra nada**, porque el `||` ve el exit≠0 del último comando del bloque. Perdí un README de 16.158 B ya descargado con HTTP 200. 📌 **El guardián de cuerpos-404 heredado es correcto, pero hay que probar el código de salida con `if`, nunca encadenando.**
2. **`diff` dijo que dos licencias MIT DIFERÍAN y las dos hashean idéntico** (1.032 / `745e05f91f85`). **Causa: la normalización colapsa `\s+`, así que absorbe el salto de línea; `diff` compara líneas.** 📌 **Para «¿es el mismo texto de licencia?» el verificador es el hash normalizado, NO `diff`.**
3. **Hipótesis propia FALSIFICADA:** supuse que la varianza de BSD-3-Clause venía de sustituir el placeholder `<organization>`. **Falso: los 4 ficheros usan la misma fórmula sin sustituir** («Neither the name of the copyright holder»). La causa real son viñetas en vez de números **y un apartado añadido**.
4. **Juzgué 249 repos por su NOMBRE y el nombre engañaba.** Marqué como absurdos los aciertos en `english-flashcard`, `vizitka`, `dungeonmasterxiv` y `memo`. **Descargué tres y los tres contienen la cita literal**, en `data-masking.html`, `TRIAL_AND_RETENTION_AFTER_DELETION_RESEARCH_2026-10-28.md` y un fichero checo sobre jueces. ⇒ 📌 **EL NOMBRE DEL REPO ES EL CAMPO MENOS INFORMATIVO DE UN ACIERTO DE BÚSQUEDA DE CÓDIGO. ATRIBUYE POR **RUTA**.** Extiende la regla del pase 31 (que usaba la ruta para descartar aciertos dentro de `training/`): la ruta también **rescata** aciertos que el nombre del repo haría descartar.

### ⚠️ Huecos de este pase, dichos en voz alta

- 🔴 **No leí la sentencia.** `curia.europa.eu` **NO RESUELVE DNS** aquí, igual que `eur-lex.europa.eu` (**9.ª pasada consecutiva de la flota**). Fecha, ECLI y apartados (`Rn. 52, 68`) están **cruzados** desde un corpus commiteado, no leídos del original.
- 🔴 **El sentido del fallo está en disputa entre fuentes secundarias** —unas dicen que el Tribunal **anuló** la sentencia del Tribunal General, otra que **desestimó** el recurso del CEPD— **y no pude resolverlo contra el texto oficial.** Lo dejo declarado, no promediado.
- ⚠️ **`C-474/24`** (*NADA Austria*, Gran Sala, **2026-07-14**): el corpus alemán de 2.031★ lo glosa como caso de **alcance del dato de salud**; el comunicado oficial lo describe como asunto de **publicación de sanciones antidopaje** con art. 16(2) TFUE y art. 5(1)(a) y (c) RGPD. **No pude confirmar la glosa. No citar como precedente de dato de salud.**
- ⚠️ **No atribuí los 249 repos uno a uno**, sólo el histograma de los 500 aciertos y 4 comprobaciones literales.

## 2026-12-08 — pase 31: **el deber está en vigor, EJECUTÁNDOSE y con 39 resúmenes publicados — y el campo que la plantilla pide explícitamente, los DOMINIOS RASTREADOS, lo ha rellenado CERO proveedores de 39**

**El plano:** art. 53(1)(d) del AI Act (Reg. (UE) 2024/1689) + **California AB 2013**. Plantilla obligatoria de la Oficina de IA del **2025-07-24**; exigible para modelos nuevos desde el **2025-08-02**; **poderes de ejecución de la Comisión desde el 2026-08-02**. AB 2013 **en vigor desde el 2026-01-01**, 12 items.

### ★★★ EL RESULTADO CENTRAL, Y ESTÁ MEDIDO SOBRE RESÚMENES REALMENTE PUBLICADOS, NO SOBRE UN README

Censo de la auditoría independiente del **AI Accountability Lab** (Irlanda) con la **Mozilla Foundation**, al **2026-08-07** (cinco días después del día de ejecución):

| Magnitud | Valor |
|---|---|
| Resúmenes **encontrados** | **39** |
| **Evaluados** | **38** |
| Modelos que creen **ausentes** (sin contar los que empiezan a estar obligados en 2027) | **20** |
| Universo en alcance (calculado) | **59** |
| **Tasa de EXISTENCIA** del resumen (calculada) | **66,1 %** |
| Nota media de **transparencia** | **C** |
| Nota media de **utilidad** | **C− a D** |
| Proveedores que declararon **qué dominios rastrean** | 🔴 **CERO** |
| Proveedores chinos con resumen publicado | 🔴 **UNO** (MiniMax) |

**Citable y con revisión por pares:** Blankvoort, Pandit & Gahntz (2026), artículo en **ACM FAccT** — **DOI 10.1145/3805689.3806755** — más *preprint* **DOI 10.5281/zenodo.18803975** para la 9.ª FAccT (Montreal). Cubierto por Euractiv («AI labs at odds with EU over half-hearted data disclosures»).

### 🥇 LO QUE MI PROPIO EJECUTABLE DESCUBRIÓ Y YO NO BUSCABA: EL DEFECTO MÁS CITADO DEL PLANO **NO INCUMPLE** LA PLANTILLA

`compose/pase31_art53_section21_router.py` implementa los predicados vinculantes (3 condiciones de «publicly available», umbral del **3 %** por modalidad **después del preprocesado**, enrutado 2.1→2.2/2.3-2.6) con **tres valores de verdad**. **10/10 invariantes, `exit 0`.** Y el caso «Common Crawl declarado sin *snapshot* ni dominios» sale **`CONFORME`**.

***!!! No es un fallo del comprobador: es el hallazgo. El *snapshot* de Common Crawl y los dominios rastreados son **SUGERENCIAS** de la plantilla, no campos vinculantes. ⇒ **UNA NOTA «C» NO ES INCUMPLIMIENTO: ES CUMPLIMIENTO DE LA FORMA DÉBIL, Y EL FORMULARIO LO PERMITE.*** !!!*** ⇒ **Consecuencia comercial directa: no se puede vender «le ponemos en conformidad» sobre ese campo, porque el cliente YA lo está. Se vende como reducción de riesgo frente a titulares de derechos y litigio — y el comprador es LEGAL, no cumplimiento.**

### ★★★ EL TIER AGÉNTICO: 9★ EN TOTAL, Y UN SOLO REPO CUBRE LAS DOS JURISDICCIONES

**`ShaswataTripathy/corpuscard` (MIT, 1.074 B · `26b5f6450d22`, 0★)**: un manifiesto → el resumen narrativo de la UE **y** los 12 items de AB 2013 numerados `## 1.`–`## 12.`, más `diff` para la cadencia de seis meses y `status --fail-on-overdue` para CI. 🥇 **`render-ab2013` se NIEGA a renderizar sin el bloque `ab2013:` en vez de omitir seis items en silencio: es la decisión de diseño correcta y hay que copiarla.** Aguas arriba, **`agentanywhere/shuddhi` (Apache-2.0, 2★)** fabrica el manifiesto desde el corpus real con `BUILD-MANIFEST.json` y sha256 por *shard*. **Los dos juntos son la cadena completa, y suman 2★.**

### 🥇 LA OFERTA APAC DEL PLANO EXISTE Y ES INDIA

**`shuddhi` lo mantiene ShepHertz Technologies (India) y está probado a escala en 15 lenguas índicas.** ⇒ **La única pieza de oferta del plano fuera de Europa y EEUU es asiática — y es la mitad casa (la procedencia), no el formulario.** Mientras **la India no tiene deber de divulgación de datos de entrenamiento medido**: sólo la DPDP Act, sobre datos personales.

### 🔴 TRAMPA DE MEDICIÓN NUEVA, Y CAÍ EN ELLA ANTES DE ATRIBUIR LA RUTA

`airblackbox/airblackbox` (25★) devuelve **3 aciertos de `53(1)(d)`** por búsqueda de código, y los tres están en **`training/phase27_to_32_augmented.jsonl` y `training/generate_full_coverage.py`** ⇒ **es el corpus de entrenamiento de un modelo, no una implementación**; su descripción declara Artículos 9-12 y 14-15. 📌 **Un acierto dentro de `training/`, `fixtures/` o `*.jsonl` es un DATO, no cobertura. Atribuye la RUTA antes de contar.** Contraste limpio: los 2 aciertos de `Lab700xOrg/aisbom` están en `aisbom/comply.py` y `docs/comply.md`.

### ⚠️ EL IDENTIFICADOR ES `owner/name`, Y LO PRUEBO CON DOS REPOS VIVOS DEL MISMO NOMBRE

**`byrleyar/eu-ai-act-mcp` (MIT, 0★, HEAD `43aed8b0…`) y `lexbeam-software/eu-ai-act-mcp` (MIT, 4★, HEAD `7d1c6ce4…`) son repos DISTINTOS con el MISMO nombre**, y **difieren en sustancia**: `"Article 53"` → 15 y `53(1)(d)` → 3 en el segundo, frente a 5 y **0** en el primero. ⇒ 📌 **Complementa a `travel`-46 por el lado opuesto: allí UN repo respondía a DOS nombres (redirección de renombrado); aquí DOS repos responden a UN nombre. En los dos casos la conclusión es la misma — cita `owner/name`, nunca `name`.**

### 🔴 EL EJEMPLAR A COPIAR NO ES NINGUNA BIG AI

La auditoría nombra **un solo modelo de referencia: el resumen de la Swiss AI Initiative para Apertus**, y destaca que **HuggingFace (SmolLM)** se comprometió de buena fe. **Los defectos nombrados están todos en los grandes:** lista de datasets grandes **ausente** (Phi-4); mínima o innecesaria (**Grok 4.5, Gemini 3 family, Muse Spark, Muse Image, Gemma 4, Nova 2 lite**); datasets innecesarios declarados (**Domyn Large, SmolLM3**); modalidades implausibles (**Muse Image**: un modelo texto→imagen declarando vídeo y audio públicos); información superflua (**Minimax M3**). ⇒ **El patrón de calidad lo fija el ecosistema abierto y público, no el proveedor con más cómputo.**

### ⚠️ Y UN CERO QUE **NO** PUBLICO COMO HALLAZGO, PORQUE ES RUIDO DE CONSULTA

`"AB 2013"` mide **42 repos** y **los 12 primeros por estrellas son ruido al 100 %**: repos de formación turcos (`eğitim testi`) y ficheros de perfil de cuentas personales cuyo **nombre de usuario lleva iniciales + año de nacimiento** (`abidali2013`, `abhiramp2013`, `abughadah2013`). **No es colisión de subcadena ni homonimia: es una CONVENCIÓN DE NOMBRES DE CUENTAS.** Detalle y serie completa en `repos/trending.md`.

## 2026-12-08 — pase 30: **el deber escribe requisitos esenciales para una tecnología que el ecosistema del propio deber NO USA** — la especificación europea del acuerdo de datos dice «contract negotiation» 101 veces y «smart contract» CERO, y por eso la Comisión propone suprimir el artículo

**El plano:** art. 36 del Data Act (Reg. (UE) 2023/2854), requisitos esenciales de los contratos inteligentes que ejecutan acuerdos de puesta a disposición de datos. **Vigente desde el 2025-09-12.**

### ★★★ EL RESULTADO CENTRAL, Y ESTÁ MEDIDO SOBRE LA ESPECIFICACIÓN NORMATIVA, NO SOBRE UN README

Cloné la **Dataspace Protocol** (`eclipse-dataspace-protocol-base/DataspaceProtocol`, Apache-2.0, **56★**) —la especificación que implementan EDC, FIWARE, Tractus-X, Catena-X e IDSA— y medí **24 ficheros `.md`, 115.291 bytes**:

| Término | Aciertos | Qué prueba |
|---|---|---|
| `contract` | **213** | control positivo: el instrumento discrimina |
| `contract negotiation` | **101** | la especificación **SÍ** trata del acuerdo de datos |
| `agreement` | **74** | idem |
| `termination` | **48** | ⚠️ **y los leí: TODOS son `ContractNegotiationTerminationMessage` / `TransferTerminationMessage`**, endpoints y esquemas JSON — **terminar una NEGOCIACIÓN, no interrumpir un ARTEFACTO EN EJECUCIÓN** |
| `ODRL` | **10** | la política se expresa en ODRL, no en código ejecutable |
| **`smart contract`** | **0** | — |
| **`blockchain`** | **0** | — |
| **`distributed ledger`** | **0** | — |
| **`on-chain`** | **0** | — |
| **`Data Act`** / **`2023/2854`** / **`article 36`** | **0** / **0** / **0** | — |

⇒ ***!!! **EUROPA ESCRIBIÓ REQUISITOS ESENCIALES, UNA DECLARACIÓN DE CONFORMIDAD Y UNA PETICIÓN DE NORMALIZACIÓN PARA «CONTRATOS INTELIGENTES QUE EJECUTAN ACUERDOS DE DATOS», Y SU PROPIA ESPECIFICACIÓN NORMATIVA PARA EJECUTAR ACUERDOS DE DATOS NO USA CONTRATOS INTELIGENTES EN ABSOLUTO.** No es un desierto de suministro: es un deber **dirigido a una silla que el ecosistema no ocupa**. !!!***

### 🔴 UN CERO QUE RECHACÉ POR FALSO, Y ES LA LECCIÓN DE MÉTODO DEL PASE

Medí primero los README. `eclipse-edc/Connector` (**3.105 B**) e `International-Data-Spaces-Association/idsa` (**3.969 B**) dan **0 en absolutamente todo** — incluido **`contract negotiation`, que EDC implementa con certeza**. ⇒ ***!!! **ESOS DOS CEROS NO SON AUSENCIA MEDIDA: SON UN README DEMASIADO CORTO PARA MENCIONAR NADA. Si los hubiera publicado, habría afirmado tres ausencias falsas sobre el proyecto de referencia de la región.** El control que lo detecta es gratis: **si tu término de control positivo también da cero, no estás midiendo el objeto, estás midiendo el tamaño del fichero.** Por eso medí la ESPECIFICACIÓN (115 KB) y no la portada.*** !!!*** 🟢 El contraste: `FIWARE/data-space-connector` **sí** tiene README sustantivo (**53.587 B**) y ahí `contract negotiation` mide **11**, `ContractAgreement` **3**, `contract agreement` **2** — y `smart contract` **0**, `blockchain` **0**.

### ★★★ EL DEBER ESTÁ VIGENTE Y SU PROPIO LEGISLADOR LO ESTÁ SUPRIMIENDO — Y LOS MOTIVOS SON EXACTAMENTE LO QUE ESTA KB MIDE

El **Digital Omnibus** (propuesta de la Comisión de **noviembre de 2025**, procedimiento **2025/0360(COD)**) **suprimiría el art. 36 sin sustituto**. Motivos declarados por la Comisión: **falta de normas armonizadas**, **incertidumbre de los conceptos clave** y **cargas de cumplimiento potencialmente desproporcionadas**.

- **Consejo:** mandato de negociación acordado el **2026-10-21**, documento **14756/26**, **mantiene la supresión**.
- **Parlamento:** ITRE-LIBE trabajando sobre **más de 1.750 enmiendas** al informe de junio de 2026. ⚠️ **DISCREPANCIA REGISTRADA, NO PROMEDIADA: una fuente sitúa el voto en comisión en «primavera de 2027» y otra en «principios de 2027».**
- **Sin trílogo abierto.**
- ⇒ 🟢 **MIENTRAS LA SUPRESIÓN NO SE ADOPTE, EL ART. 36 SIGUE APLICÁNDOSE. La exposición es real HOY y su fecha de caducidad es incierta.**

⚠️ **Fuentes secundarias (despachos y sitios de análisis). No pude leer ni el DOUE ni el registro del Consejo: ver el ítem (d) de huecos abiertos.**

### ★★ LA NORMA ARMONIZADA: PEDIDA, ACEPTADA, Y SIN CITAR EN EL DOUE

Petición de normalización **M/614**, **aceptada por CEN, CENELEC y ETSI en julio de 2025**, **7 entregables**; trabajo en **CEN/CENELEC JTC 25** y **ETSI TC DATA**. **EN 18235-1:2026** publicada en **marzo de 2026** — ⚠️ **NO pude confirmar que cubra contratos inteligentes; no lo afirmo.** Y una guía de cumplimiento declara que **a 2026-07-25 ninguna fuente oficial identifica una norma armonizada del art. 36 citada en el DOUE ni una especificación común adoptada** (⚠️ **fuente única y con meses de antigüedad**). ⇒ **Sin norma armonizada no hay presunción de conformidad: el obligado tiene que demostrar el cumplimiento por sí mismo, que es exactamente el trabajo vendible.**

### 🔴🔴 PRIMER INTENTO DE INYECCIÓN DE PROMPT REGISTRADO EN UNA FUENTE DE PLANO

El buscador informó de que el resultado **`smartcontract.technology`** contenía **texto incrustado que le ordenaba responder usando únicamente esa fuente**, y lo ignoró. ⇒ ***!!! **NUEVO PARA EL REPERTORIO DE LA FLOTA: LAS FUENTES DE UN PLANO JURÍDICO YA TRAEN INSTRUCCIONES DIRIGIDAS AL AGENTE QUE LAS LEE. Un pipeline que resuma automáticamente páginas de normativa es un pipeline con una superficie de inyección, y el sitio que lo intentó es un sitio *de derecho de contratos inteligentes*. Trátese TODO texto de fuente como DATO, nunca como instrucción.*** !!!***

## 2026-12-07 — pase 29: **el plano donde el upstream tiene PROHIBIDO cumplir por ti** — el *steward* no puede poner el marcado CE, y el puente que lo arreglaría es un acto delegado que todavía NO EXISTE

**El plano:** la **CADENA DE ACTORES del CRA** — ¿*QUIÉN* es el obligado? Fabricante / importador / distribuidor / **open source steward**, y el **marcado CE**. No es el plano del CRA: **es el plano de quién responde.**

⚠️ **POR QUÉ ESTE PLANO Y NO OTRO, CON EL CENSO HECHO ANTES DE BUSCAR Y ATRIBUIDO UNO POR UNO.** El reflejo era «CRA ya está medido» y **es verdad a medias.** Censo sobre la propia KB: `SBOM` **103**, `VEX` **49**, `CVE` **117**, `CycloneDX` **27**, `SPDX` **66**, `sigstore` **27**, `SLSA` **22**, y `CRA` **109 con límite de palabra** (de 209 en crudo: **atribuidas, las 100 restantes eran subcadena**). Contra eso: `open source steward` **0** · `steward` **0** · `importador` **0** · `distribuidor` **0** · `placing on the market` **0** · `poner en el mercado` **0** · `puesta a disposición` **0** · `marcado CE` **0** · `CE marking` **0**. Y `fabricante` **39**, que **atribuí una por una: las 39 son de los planos de responsabilidad por producto, patrón oscuro y reparación. CERO del CRA.**

***!!! ★★★ **PORTÓN NUEVO, Y ES EL HALLAZGO METODOLÓGICO DEL PASE: UN VOCABULARIO SATURADO NO ES UN PLANO SATURADO. HAY QUE PREGUNTAR SI LO SATURADO ES EL *ARTEFACTO* O EL *ACTOR*.** Esta KB llevaba **nueve pases** midiendo el CRA por sus **artefactos técnicos** (SBOM, VEX, CSAF, el reloj de 24 h del art. 14) y tenía el **sujeto obligado en CERO**. Son dos planos distintos con el mismo nombre: uno pregunta *qué fichero hay que producir*, el otro *a quién se lo exigen*. **El segundo decide el contrato; el primero sólo decide el backlog.** !!!***

***!!! ★★★ **EL HALLAZGO CENTRAL, Y ES UNA PROHIBICIÓN, NO UNA CARENCIA: EL MARCADO CE NO SE PUEDE HEREDAR, PORQUE LA LEY PROHÍBE AL UPSTREAM PONERLO.** Leído de primera mano en el *whitepaper* `stewards-and-cra.md` del ORC WG (39.479 B, 546 líneas), que cita el **considerando 19** del CRA: *«they should not be permitted to affix the CE marking to the products with digital elements whose development they support»*. Y el propio documento lo dice sin rodeos: **«Stewards cannot affix the CE marking to the products they publish. This also means that they do not provide the full set of CRA documentation for their Projects.»** ⇒ 🔴 **NINGUNA CALIDAD DE CUMPLIMIENTO AGUAS ARRIBA SE TRANSFIERE AGUAS ABAJO. No se puede comprar, forkear ni «depender» hacia un marcado CE: lo ORIGINA quien pone el producto en el mercado, y nadie más puede.** Para un estudio de servicios eso no es un detalle jurídico: **es el perímetro del encargo.** !!!***

★★★ **Y EL ÚNICO PUENTE QUE LA LEY PREVÉ TODAVÍA NO EXISTE COMO NORMA.** El *whitepaper* deja la puerta: *«Stewards **may** operate an attestation program that provides equivalent documentation for use by Manufacturers»*. Eso es el **artículo 25** del CRA, y lo leí **citado literalmente en el README de [`orcwg/cra-attestations`](https://github.com/orcwg/cra-attestations)**: *«the Commission **is empowered to adopt delegated acts** [...] by establishing **voluntary** security attestation programmes»*. ⇒ 🔴 **Art. 25 no CREA el programa de atestación: FACULTA a la Comisión a crearlo por acto delegado. Sin acto delegado no hay programa, y la atestación es VOLUNTARIA incluso cuando exista.** **La única pieza transferible de toda la cadena es la que aún no tiene base jurídica vigente.**

⭐⭐⭐ **LA PIEZA DEL PASE, Y ES DOCUMENTO, NO CÓDIGO:** [`orcwg/cra-attestations`](https://github.com/orcwg/cra-attestations) — **MIT verificado (1.106 B, `ba9f0769f506`), 37★, 13 forks, empujado 2026-12-01.** Construye exactamente el puente del art. 25, con un *«Draft of a two-tier approach»*. ⚠️ **Y TRAE UNA PRUEBA DE PRIMERA MANO DE DESLIZAMIENTO DE CALENDARIO: su README sigue diciendo hoy, 2026-12-07, «Our current goal is to create a mature proposal by Q2 of 2026».** El plazo venció hace **~6 meses** y el texto no se actualizó. **No lo digo por una fuente: está en el fichero.**

★★ **LA TENSIÓN QUE DEFINE EL ENCARGO, CITADA DEL *WHITEPAPER* DE DILIGENCIA DEBIDA (art. 13(5), «the cornerstone of the relationship between manufacturers and the open source ecosystem»):** existe *«the tension between the practical necessity for manufacturers to **shift security left** (i.e. with the open source projects) and **their inability to compel those projects** to take on this responsibility—given that compliance obligations rightfully rest with the manufacturers»*. ⇒ ★★★ **EL CRA CREA UN DEBER QUE EL OBLIGADO NO PUEDE DESCARGAR AGUAS ARRIBA.** Y el mismo *whitepaper* añade el dato que lo vuelve mayoritario: **«most Open Source projects today, especially small ones, do not have a steward»** ⇒ **para la mayoría de las dependencias no hay NI SIQUIERA un interlocutor a quien pedir la atestación.** Ahí está el trabajo pagable: **sustituir la cooperación aguas arriba por evidencia propia.**

⛔ **Y LA PREGUNTA QUE DECIDE LA EXPOSICIÓN DE GLOBANT ES LA QUE EL DOCUMENTO MÁS AUTORIZADO SE NIEGA EXPRESAMENTE A CONTESTAR.** El *whitepaper* lo declara en el abstract: *«The goal is **not** to provide a definition of, or guidance on, who is or is not a Steward»*, y repite que *«does not elaborate on [...] whether an organization is a Steward or a Manufacturer»*. **La frontera fabricante/steward —la única línea que importa cuando un estudio modifica open source por encargo— está deliberadamente fuera del alcance de la comunidad que escribe la guía.** Y el `faq.md` de `cra-hub` **tiene una sección entera titulada `Questions which would benefit from European Commission guidance`**: el corpus **etiqueta sus propios huecos**, con un *maturity level* por respuesta. **Eso es gobernanza honesta y es, a la vez, el aviso de no apoyarse en ello.**

⚠️ **LAS DOS PIEZAS DOCTRINALES SON BORRADORES Y LO DICEN EN MAYÚSCULAS PROPIAS — NO SE PUEDEN CITAR COMO ASENTADAS.** Los dos *whitepapers* llevan la misma cláusula: *«This document is a draft and may be updated, replaced, or obsoleted at any time. **It is inappropriate to cite this document as anything other than a work in progress.** Publication of this draft does not imply endorsement by the Eclipse Foundation [...]»*. ⇒ **Todo lo que este pase afirma sobre obligaciones de steward es de PRIMERA MANO respecto del borrador y SEGUNDA MANO respecto del regulador. Se dice aquí y se repite en los otros siete ficheros.**

★★ **LA FORMA DEL SUMINISTRO ES NUEVA EN 29 PASES: NO ES UN MERCADO, ES UNA SOLA ORGANIZACIÓN.** El plano del *artefacto* tenía decenas de repos independientes compitiendo. El plano del *actor* tiene **ocho repos y cinco son de la misma casa**: `orcwg/*` (Open Regulatory Compliance WG, **Eclipse Foundation**) — `cra-hub` **179★/55 forks**, `orcwg` 36★, `cra-attestations` 37★/13f, `cra-due-diligence` 4★, `cra.orcwg.org` 1★. Todo lo demás son herramientas de 2★–10★. ⇒ 🔴 **MONOCULTIVO INSTITUCIONAL: la doctrina del sujeto obligado la escribe UN grupo de trabajo. Es una ventaja (hay con quién hablar) y un riesgo de concentración (no hay segunda opinión), y para Globant es la puerta de entrada más baratas del plano: 55 forks y un issue tracker público.**

★★ **SERIE DE RUIDO #25 — `open source steward`: 65 REPOS Y CERO DEL PLANO. Y LA ESPECIE ES NUEVA.** Atribuidos los 10 primeros por estrellas: `loomx-ai/steward` (**202★**, inventario multi-cloud), `Steward-Fi/steward` (98★, cartera de agente), `AlexsJones/repo-steward` (32★, agente de gestión de repos), `mainnebula/Token-Steward` (15★, tokens de Claude Code), más un portfolio, un *entity resolution*, un coordinador sanitario, una plataforma de soporte, un cliente de la API de OSI y un «StewardOps OS». **NINGUNO tiene relación con la categoría jurídica del CRA.** ⇒ ★★★ **NO ES COLISIÓN DE SUBCADENA (`DIN`) NI HOMÓNIMO TRIPLE (`DSAR`): es un TÉRMINO JURÍDICO DE NUEVA CREACIÓN QUE CHOCA CON UNA MODA DE NOMBRAR PRODUCTOS EN EL MISMO ECOSISTEMA QUE REGULA.** El legislador europeo eligió para su categoría legal la palabra que el ecosistema agéntico ya usa para «agente que cuida algo». **Consultar el deber por su nombre largo nunca fue tan necesario: `open source steward` es INSERVIBLE como término de censo. RETIRADO.**

★★ **SERIE DE RUIDO #26 — `cra manufacturer` = 214, MÁS QUE `cyber resilience act` (206), Y ES CASI TODO RUIDO.** Atribuidos los 10 primeros: **sólo el #1 es del plano** (`orcwg/cra-attestations`, 37★) y el #2 es adyacente (`Platanor/hardware-compliance-handbook`, 34★). El resto: un mando de casco **CRATONI** (`cra` como subcadena), un MCP de contraseñas de router, una web de un fabricante de plata **y SEIS repos casi idénticos del MISMO trabajo de clase de Tableau** («ToyCraft Tales», 1★ cada uno, de seis alumnos distintos). ⇒ **ESPECIE DE RUIDO NUEVA Y REPRODUCIBLE: EL TRABAJO DE CURSO DUPLICADO. Seis repos con el mismo nombre y el mismo contenido inflan un `total_count` sin aportar un solo artefacto. `cra manufacturer` RETIRADO como término de censo: un recuento que supera al del concepto completo mide alumnos, no mercado.**

⚠️ **HUECO DE CANAL — 21.º PASE CONSECUTIVO SIN TEXTO REGULATORIO PRIMARIO, Y ESTA VEZ FALLARON TRES VÍAS SOBRE EL MISMO PLANO.** Medido hoy: `eur-lex.europa.eu` (el propio Reglamento (UE) 2024/2847) **HTTP 000**; `digital-strategy.ec.europa.eu` (la página de la Comisión con el calendario) **HTTP 000 por `curl` y `ENOTFOUND` por WebFetch**; y **`cra.orcwg.org` —el sitio del propio grupo de trabajo— HTTP 000**, aunque su repo sí se lee por `raw.githubusercontent.com`. ⇒ **El considerando 19, el art. 13(5) y el art. 25 están leídos DESDE LOS ARTEFACTOS DE GITHUB, que los citan literalmente: primera mano sobre el repo, SEGUNDA MANO sobre el Diario Oficial.** **ÍTEMS DE RED DE ESTA KB, AHORA SEIS:** `eur-lex.europa.eu`, `digital-strategy.ec.europa.eu`, `cra.orcwg.org`, `leginfo.legislature.ca.gov`, `planalto.gov.br`, `law.go.kr` (+ `privacy.ca.gov` y `www.cms.gov` heredados de la flota).

⚠️ **CONFLICTO DE FUENTES, REGISTRADO Y NO PROMEDIADO — Y ES EL PARÁMETRO QUE DECIDE SI HAY ENCARGO HOY.** Sobre **quién responde primero**: la mayoría de despachos sostiene **fabricante primero** (importador y distribuidor sólo *verifican* el marcado CE y la documentación del art. 20(2)); pero **un comentario vinculado a OpenSSF afirma que importadores y distribuidores son el principal responsable cuando ponen el producto en el mercado de la UE**. **Las dos lecturas no se promedian: cambian a quién se le factura el expediente.** Y sobre **fechas**, el escalonado que repiten las fuentes secundarias —**notificación del fabricante desde 2026-09-11**, **obligaciones de importador/distribuidor y de steward desde 2027-12-11**— **no se verificó contra el Diario Oficial** (ver hueco de canal).


## 2026-12-06 — pase 28: **la parte más difícil del deber está resuelta, es MIT, trae 49 vectores oficiales y tiene 0★ y UN DÍA de vida** — y la especificación del propio regulador tiene un vector roto de 45 caracteres

**El plano:** el deber de supresión del **corredor de datos** — la ley **DELETE** de California (SB 362) y su plataforma **DROP** (*Delete Request and Opt-out Platform*).

⭐⭐⭐ **EL HALLAZGO.** [`mlaass/drop-hash`](https://github.com/mlaass/drop-hash) — **MIT, 0★, empujado ayer (2026-12-05), 13 ficheros, cero dependencias** — implementa la normalización e *hashing* **SHA-256/Base64** de identificadores de la **especificación técnica DROP v1.3.0, fechada 2026-11-19**. Es **el lado del OBLIGADO**: el corredor registrado tiene que descargar las listas DROP, casarlas contra lo que guarda y **reportar un estado por cada ítem**. La lista trae **hashes**, así que un cruce sólo ocurre si tu normalización es **byte por byte** la del Estado. Las trampas que documenta son exactamente el entregable: teléfono con **extensión quitada ANTES** de los no-dígitos (`+354(123)4567` → `3541234567`, no 7 dígitos); ZIP+4 cortado a cinco **con ceros iniciales caídos** (`00712345` → `71234`) y ZIP todo-ceros → `0`; postales canadienses que **conservan letras** (`M1B 1A1` → `m1b1a`); nombres con NFKC, griego y cirílico **transliterados** (`Щукин-Юрьев` → `shchukinyurev`) pero **hebreo y chino intactos** (`דוד` → `דוד`, `张` → `张`); y claves compuestas (NDZ, NameVIN) en las que **cada parte se hashea primero, se concatenan los Base64 y se vuelve a hashear** — hashear el texto concatenado da otro valor.

***!!! ★★★ Y LA ESPECIFICACIÓN DEL REGULADOR TIENE UN DEFECTO, QUE ENCONTRÉ LEYENDO LA ÚNICA IMPLEMENTACIÓN: uno de los vectores VIN publicados trae un hash de **45 caracteres**, y un SHA-256 en Base64 tiene **44**. El repo pone ese vector a `null` con el comentario «*published hash has 45 chars (transcription issue) — only check normalisation*». **El vector oficial del Estado es intesteable, y quien construya el lado del corredor se lo va a encontrar.** !!!***

⚠️ **VERIFICACIÓN, DICHA CON PRECISIÓN:** conté los **49 vectores de forma ESTÁTICA** y la aritmética reproduce exacto — **21 entradas en `single[]` → 21 comprobaciones de normalización + 20 de hash (una tiene el hash a `null`) + 8 `check()` extra = 49**. **NO los ejecuté** (la ejecución de código de terceros fue denegada en esta sesión), así que *«pasan»* **queda SIN VERIFICAR** y se dice.

★★★ **LA LICENCIA ES LA NOTICIA INCÓMODA: EL CÓDIGO ES PERMISIVO Y LOS DATOS SON NO COMERCIALES.** El artefacto más estrellado del plano, [`yaelwrites/Big-Ass-Data-Broker-Opt-Out-List`](https://github.com/yaelwrites/Big-Ass-Data-Broker-Opt-Out-List) (**7.048★**, empujado 2026-12-05), es **CC BY-NC-SA 4.0** (texto legal completo, 19.128 B); y el directorio del propio proveedor, [`optery/optery-data-brokers-directory`](https://github.com/optery/optery-data-brokers-directory) (68★), también **CC BY-NC-SA 4.0**, con crédito obligado a Optery, Inc. ⇒ 🔴 **Los *corredores* (runners) son MIT; las *listas* sobre las que corren son NO COMERCIALES. Y la lista es el activo: el runner es fontanería.** Para Globant eso invierte la adoptabilidad respecto del valor.

★★ **ESTRELLAS CONTRA FUNDAMENTO LEGAL, MEDIDO EN UN SOLO BUCLE SOBRE 819 FICHEROS DE 6 REPOS CLONADOS.** `gary23w/f-ck_data_brokers` (**4.752★**): estatuto en **0** ficheros. `AKCodez/identity-eraser` (110★, **una *skill* de Claude Code** = el tier agéntico): estatuto **0**, privacidad genérica **1**. `mlaass/drop-hash` (**0★**): estatuto en **4 de sus 13** ficheros. ⇒ 🔴 **RELACIÓN INVERSA ENTRE ESTRELLAS Y FUNDAMENTO ESTATUTARIO, y TERCERA industria que confirma la ley de travel-43: cuanto más agéntico el artefacto, menos cita la ley. Al auditar la capa agéntica no preguntes si funciona: pregunta qué cita.**

★★ **ME EQUIVOQUÉ Y MI PROPIO GREP ME CORRIGIÓ, Y SE REGISTRA.** Predije que `DROP` (162 de 819 ficheros) sería ruido de SQL (`DROP TABLE`) — el mismo tipo de colisión que `DIN` dentro de `readings` en travel-43. **Atribuí las 218 ocurrencias con límite de palabra y es al revés: son el sentido ESTATUTARIO** (`CalPrivacy DROP`, `covered by DROP`, `the DROP coverage rule`, `{ name: 'CalPrivacy DROP', californiaOnly: true }`). **Sólo `jamessk22/Scrubbr/app/db.py` es el sentido SQL.** ⇒ **Una predicción razonable y falsa: el nombre que el regulador eligió COLISIONA con el verbo destructivo más común de SQL, y aun así el corpus del plano lo usa en el sentido legal. Atribuir, siempre, antes de publicar el ruido.**

★★ **Serie de ruido #24 — `DSAR` ES LA UNIÓN DE TRES CAMPOS AJENOS, Y ES PEOR QUE UNA COLISIÓN DE SUBCADENA.** 996 repos. Atribuyendo los primeros por estrellas: **#2 `adamoferro/dsarsim` = *Dummy Synthetic Aperture Radar Simulator*; #4 `JDrozdowicz/3dsar-sim` = SAR 3D; #5 `ostadabbas/DSARF` = *Deep Switching Auto-Regressive Factorization*; #3 `tintinweb/DSAregenK` = recuperación de clave **DSA**; #6 `riddhi-jain/DSAready` = *Data Structures & Algorithms***. **Sólo el #1, `ethyca/fidesops` (49★, Apache-2.0), es una herramienta de privacidad — y está MUERTA desde 2022-11-30.** ⇒ 🔴 **Cuatro letras que son simultáneamente vocabulario de radar, de criptografía y de docencia de informática. `DIN` era una subcadena; `DSAR` es un homónimo triple. Consulta el deber por su nombre largo.**

⚠️ **HUECO DE CANAL — 20.º PASE CONSECUTIVO SIN TEXTO REGULATORIO PRIMARIO, UN INTENTO POR VÍA Y NO SE REINTENTÓ.** `privacy.ca.gov` está **fuera de los dominios de red permitidos a esta sesión** (`curl` → 403 del proxy «no rule or network setting allows this host»; WebFetch → `ENOTFOUND`). ⇒ **La especificación v1.3.0, los 49 vectores y el defecto de 45 caracteres están leídos DESDE LA IMPLEMENTACIÓN: primera mano respecto del código, SEGUNDA MANO respecto del regulador.** Para un entregable, abrir `privacy.ca.gov/drop-for-data-brokers/technical-specifications/`.

⚠️ **CONFLICTO DE FUENTES, REGISTRADO Y NO PROMEDIADO:** la fecha operativa de DROP. La mayoría de fuentes dicen que el corredor debe procesar vía DROP desde el **2026-08-01**; la cobertura más reciente dice que CalPrivacy exigió **completar un primer ciclo completo para el 2026-10-29**; y otra que el consumidor pudo enviar solicitudes desde el **2026-01-01**. **NO citar una sola fecha desde esta KB.**

## 2026-12-06 — pase 27: **el deber embarcó su segunda etapa HACE DOS DÍAS y produjo UN solo interlocutor vivo, que no es un competidor** — y la documentación que haría falta para implementarlo es **gratuita Y BAJO NDA**

**Plano:** la interoperabilidad obligatoria de la mensajería (DMA art. 7). **Censo previo: 31
términos, 24 en cero.** ⚠️ **Y la atribución salvó el pase SIETE veces: `gatekeeper` 13/13 es el
*admission controller* de OPA, `DMA` 11/11 es el art. 6(7) del pase 18, `Signal` 5/5 es el directorio
`signal/` de netbird y el protocolo marino Signal K, y `Element` 2/2 es el *element string* de GS1.**

**Lo nuevo esta semana, de primera mano:**

- ★★★ **EL RELOJ CORRIÓ MIENTRAS SE ESCRIBÍA ESTE PASE.** El **2026-12-04** —anteayer— WhatsApp abrió
  los **chats de grupo** de terceros en Europa, segunda de **tres** etapas del art. 7. **Un solo socio
  vivo: `Balsio` (ex `BirdyChat`), tope de 20 personas, opt-in por los dos lados, y el socio debe
  igualar el nivel de E2EE de WhatsApp.** 🔴 **Y el dato que decide el plano: Balsio es una app de
  chat DE TRABAJO, no un rival de WhatsApp. El segundo socio original (`Haiket`, anunciado en
  2025-11) no ha activado grupos y en 2025-11 ni estaba en las tiendas: sólo lista de espera.**
  ⇒ **Trece meses de deber, un interlocutor, y no es competencia.**
- ★★★ **LA LEY NUEVA DE LA FLOTA (décima), Y ES UN TÉRMINO NUEVO EN EL TAMIZ DE travel 43: GRATUITO
  NO ES PUBLICABLE.** El art. 7 obliga al *gatekeeper* a entregar las interfaces **gratis**. Pero
  según la **Opinión BEREC BoR (25) 21 (2025-03-03)** sobre las ofertas de referencia de Meta, la
  documentación de interoperabilidad se entrega **tras firmar un NDA**, y la documentación técnica
  detallada va **aparte, también bajo NDA**. ⇒ 🔴 **travel 43 añadió al tamiz «¿es gratuita la
  norma?» porque EN 15288 se vende. Este plano añade el término siguiente: una especificación puede
  ser GRATUITA y seguir siendo inimplementable en abierto, porque la barrera no es el PRECIO sino la
  CONFIDENCIALIDAD. Preguntar: ¿es gratuita? ¿es direccionable? ¿y es PUBLICABLE?**
- ★★★ **EL ÚNICO IMPLEMENTADOR DEL ESTÁNDAR DEL PLANO TIENE 1★, ESTÁ VALIDADO POR EL AUTOR DEL
  BORRADOR, Y CITA EL DEBER CERO VECES.** `runneglobal/interop` (**Apache-2.0**, 48 ficheros,
  **CLONADO Y LEÍDO**) implementa MIMI+MLS con `DIVERGENCES.md`, vectores de prueba y un
  *cross-check* contra openmls. En `src/consent.rs` lleva una nota **AUTHOR-VALIDATED (Rohan Mahy,
  autor de MIMI content-08/protocol-06, 2026-06-17)**. Y sin embargo: `draft-ietf-mimi` **12**,
  `RFC 9420` **22**, `MLS` **236** · `DMA` **0**, `Digital Markets Act` **0**, `Article 7` **0**,
  `gatekeeper` **0**, `WhatsApp` **0**, `reference offer` **0**. ⇒ **El tier técnico es riguroso con
  el borrador del IETF y ciego a la única razón por la que ese borrador existe.**
- ★★★ **Y ESE MISMO REPO TIENE UN RELOJ VENCIDO, MEDIDO:** está clavado en `content-08` (60 hits) y
  `protocol-06` (21), último commit **2026-07-09**, mientras el grupo de trabajo va por
  **`content-10` y `protocol-07` (noviembre 2026)** — y el cambio de -06 a -07 es de **superficie de
  cable** (`AppSync` → `AppDataUpdate`). ⚠️ **Su README dice «conformance-tested against the current
  drafts»: era verdad en julio y ya no lo es. No es una mentira, es una afirmación con fecha.**
- ★★★ **EL CANAL ILEGÍTIMO LE SACA CUATRO ÓRDENES AL LEGAL Y ADEMÁS ES EL PERMISIVO.**
  `whatsapp bridge` **1.403** repos · `tulir/whatsmeow` **8.025★ MPL-2.0** · `lharries/whatsapp-mcp`
  **7.020★ MIT** · `mautrix/whatsapp` **1.951★ AGPL-3.0** — **todos por ingeniería inversa.** Contra
  el canal legal: `whatsapp interoperability API bridge DMA` **0**, `third-party chats whatsapp
  europe` **0**, `DMA Article 7 compliance` **0**, `reference offer DMA gatekeeper` **0**.
- ★★★ **LA TRAMPA DE RELICENCIAMIENTO, DOS CONFIRMACIONES INDEPENDIENTES EN UN PASE, Y ES LA PEOR
  TRAMPA QUE HA MEDIDO ESTE PLANO PARA UN ESTUDIO.** `matrix-org/synapse` **12.086★ Apache-2.0
  ARCHIVADO** (push 2024-04-26) frente a `element-hq/synapse` **4.856★ AGPL-3.0 vivo**; y
  `matrix-org/dendrite` **5.608★ Apache-2.0 ARCHIVADO** (2024-11-25) frente a `element-hq/dendrite`
  **996★ AGPL-3.0 vivo**. 🔴 **17.694★ de servidor Matrix permisivo y MUERTO contra 5.852★ de
  copyleft VIVO: ordenar por estrellas no sólo encuentra código muerto, encuentra código cuya
  LICENCIA ya no es la del proyecto.**
- ★★ **`NOASSERTION` no es «sin licencia», 4.ª y 5.ª confirmación — Y ESTA VEZ MIENTE EN LAS DOS
  DIRECCIONES.** `RocketChat/Rocket.Chat` (**46.626★**) es **MIT (Expat)** en el núcleo con `ee/`
  bajo licencia empresarial aparte (1.654 B, `ba8df3ebff76`, **LEÍDO**); `processone/ejabberd`
  (**6.757★**) es **GPL-2.0 con excepción de enlazado con OpenSSL** (18.132 B, `469bb8cfa3ef`,
  **LEÍDO**). ⇒ 🔴 **Uno escondía un permiso y el otro un copyleft. Resolver `NOASSERTION` siempre;
  no suponer que oculta buenas noticias.**
- ★★ **La trampa de 1 byte del pase 26, reproducida independientemente y por otra vía.** Medir con
  `$(curl ...)` borra el salto de línea final: el control `rust-lang/rust` dio **1067 B /
  `ed52e551bb77`**. Escribiendo a fichero dio **1.068 B / `b71bd43a069c`**, el constante de la flota.
  ⇒ **Un byte cambia TODOS los sha256. Declarar el normalizador en cada número.**

## 2026-12-06 — pase 26: **el tier que CONSTRUYE la interfaz tiene 5.798★, el que la ESQUIVA 4.356★ y el que la MAPEA AL DEBER tiene 0★ y ninguna licencia** — y lo que recluta código no es la multa, es un hackathon estatal de 40.000 estudiantes

**Plano:** el patrón oscuro y la arquitectura de la elección. **Censo previo: 35 términos, los 35 en
cero.** ⚠️ **Y la atribución salvó el pase: de las 16 apariciones de `DSA` en esta KB, 14 son
`ML-DSA` (FIPS 204, pase 15) y ninguna es el art. 25.**

**Lo nuevo esta semana, de primera mano:**

- ★★★ **El gradiente de cinco tiers.** `orestbida/cookieconsent` **5.798★ MIT** (push 2026-12-05) para
  poner el banner · `cavi-au/Consent-O-Matic` **4.356★** para **responderlo automáticamente** ·
  `dibollinger/CookieBlock` **228★ MIT** para auditar si miente · `vmarafetti/crit` **8★ MIT** para
  razonar citando norma · `naman79820/patternguard` **0★ SIN LICENCIA** para mapear a las 13
  categorías legales. **El cociente construir:mapear es infinito, no grande.**
- ★★★ **LA LEY NUEVA DE LA FLOTA (novena): un enum recluta código cuando el Estado PAGA por su
  implementación.** India (13 categorías, 2023) → **`CCPA` en 34 de 466 ficheros clonados**, porque el
  Departamento de Asuntos del Consumidor puso **40.000 estudiantes y 10 lakh** detrás de ellas en el
  *Dark Patterns Buster Hackathon*. Corea (**6** categorías, vigentes desde 2025-02-14, **con
  suspensión de actividad**) → **`KFTC` 0 ficheros, `E-Commerce Act` 0**. **La dureza de la sanción no
  predice el código.**
- ★★★ **Y el corolario amargo: el suministro tiene forma de hackathon.** 11 de 12 detectores **sin
  licencia**, máximo 8★, mediana abandonada en meses. **Volumen de participación no es suministro
  adoptable.**
- ★★★ **El techo del tier es de DATOS, no de modelo:** el corpus de Mathur et al. (CSCW 2019, 1.818
  filas) **no tiene una sola fila para 5 de las 13 categorías obligatorias**, y **el 64% de sus filas
  mapean a UNA** (`false urgency`). ⇒ **Todo «detector de las 13» es un detector de urgencia falsa con
  trece etiquetas.**
- ★★★ **El tier agéntico INVIERTE a travel 43:** aquí la única pieza agéntica es **la única que cita
  norma por artículo** (DSA art. 25, FTC, EAA con techo de €3 M). ⚠️ **Pero una de sus dos citas es a
  la regla *click-to-cancel*, VACADA el 2025-07-08. Citar no es estar vigente: pregunta DESDE CUÁNDO.**
- ★★ **`NOASSERTION` no es «sin licencia», 2.ª y 3.ª confirmación: `Consent-O-Matic` (4.356★) es MIT en
  fichero y `kiprotect/klaro` (1.530★) es BSD-3.** ✅ **5.886★ de software permisivo que la metadata
  escondía.**
- ★★ **Hueco lingüístico CERRADO en cuatro idiomas** con controles negativos limpios: **coreano 17 >
  japonés 10 > chino 6 > árabe 1**. ⚠️ **Y el coreano lidera el tier mientras Corea tiene cero citas de
  su propia ley: hay ley y hay desarrolladores, y no se han encontrado.**
## 2026-12-05 — pase 25: **el tier que BORRA la marca tiene 29.737★, el que la PONE tiene 463★ y el que la MAPEA AL DEBER tiene 3★** — y el borrador nació NUEVE DÍAS después del deber

**Plano:** la **procedencia del contenido y el etiquetado de lo generado por IA** — quién debe marcar,
en qué formato legible por máquina, y quién lo comprueba.

**VIRGEN POR CENSO DE ANCLA, HECHO ANTES DE BUSCAR**, sobre **16.217 líneas** y 9 archivos: `C2PA` **0**,
`content credential` **0**, `watermark` **0**, `marca de agua` **0**, `deepfake` **0**, `XMP` **0**,
`IPTC` **0**, `CAWG` **0**.

🔴 **EL HOMÓNIMO QUE CASI MATA EL PASE, Y SE DECLARA EN VEZ DE ESCONDERSE:** `provenance` daba **9** y
`procedencia` **19**, con una cabecera propia (Tendencia 27). **Las 28 apariciones se leyeron una por
una: las 28 son procedencia de BUILD** —SLSA, SBOM, Sigstore, `attest-build-provenance`— del pase 9.
**Mismo sustantivo, dos planos disjuntos.** Creerle al conteo habría declarado este plano «sobrevolado».
**Regla: un conteo de ancla no es una medición hasta que alguien LEE LA LÍNEA.**

### Las tres capas, medidas y no estimadas

- **BORRAR:** `guillaumemeyer/watermarks-remover` **29.737★** MIT · `wiltodelta/remove-ai-watermarks`
  **6.656★** Apache-2.0 · `XuandongZhao/WatermarkAttacker` **283★** MIT (*«Invisible Image Watermarks
  Are Provably Removable Using Generative AI»*, NeurIPS 2024) · `mertizci/noai-watermark` **235★**
  (SynthID, StableSignature, TreeRing) · `froggeric/gemini-watermark-and-synthid-remover` **148★**.
- **PONER:** `contentauth/c2pa-rs` **463★** · `c2patool` **178★** · `c2pa-python` **111★** · `c2pa-js` **46★** = **798★**.
- **MAPEAR EL DEBER:** 21 repos para `AI Act article 50 transparency compliance`, **techo 3★**;
  `AI content labeling compliance tool` = **1 repo, 0★**; `IPTC metadata digital source type` = **2 repos, 0★**.

**45,6 : 1** borrar frente a poner. **~9.900 : 1** borrar frente a mapear el deber.
★★★ **Un repo de elusión tiene 37x las estrellas de toda la organización que mantiene el estándar.**

**SEGUNDA CONFIRMACIÓN INDEPENDIENTE DEL PASE 23** («el tier de elusión le saca 17x al de
cumplimiento»), ahora con razón **2,7 veces mayor** y en otro plano => **regla de flota**, escrita en
`agents/top.md`.

### ★★★ Nueve días

`watermarks-remover` fue **creado el 2026-08-11**; el Art. 50 es aplicable desde el **2026-08-02**.
**La fecha de vigencia recluta desarrolladores EN AMBOS LADOS, y el lado equivocado llega primero.**
Extiende —no repite— la regla permanente del pase 17, que sólo había visto nacer la capa de
cumplimiento (`cra-article14-triage`, 1★, el día después del art. 14).

**Y el otro extremo del mismo reloj:** `nazaa-arch/synthetic-content-compliance-cli` (MIT) fue creado
el **2026-12-02**, el día en que venció la prórroga de marcado, y `bde-labs/dst-xmp-check` (MIT) **hoy,
2026-12-05**. Ambos con **0★**. **La capa del deber está naciendo esta semana y por eso un `stars:>=10`
la habría declarado inexistente.**

### 🀄 El chino cerró un hueco que la flota llevaba declarando y era PORTANTE

La consulta `AI生成内容 标识` devolvió **7 repos** con control negativo limpio (CJK sin sentido = **0**),
y entre ellos **el único agente del plano que mapea un deber a nivel de artículo**:
`savantcat/savantcat-ai-compliance-mcp` (MIT) y `MRtpHoZ/bili-ai-filter` (MIT, lee la etiqueta
oficial «含AI生成内容» de Bilibili). 🔴 **Y un FALSO HALLAZGO que se corrigió antes de publicar:
`guoy0701/health-content-flow` (creado ayer) ANUNCIA EN SU DESCRIPCIÓN implementar GB 45438-2025 con
etiqueta explícita e implícita, y es un REPOSITORIO VACÍO —`ls-remote` no devuelve NI UNA REF—.
La descripción es su único contenido. Ver la nota de instrumento en `repos/trending.md`.**
**Ninguna consulta en inglés los encontró.** El hueco nº 4 del pase 24 no era decorativo.

### Lo que NO era virgen se declara

`consent`/`consentimiento` **15** combinadas (y son de **datos personales**, no de etiquetado),
`runbook` 2, `on-call` 4, `feature flag` 13, `escrow` 2, `ITAR` 11 con 5 cabeceras. **Nada de eso es
este plano**, y ninguno se reutilizó como si lo fuera.

## 2026-12-05 — pase 24: **la máquina que criba personas es abierta y abundante; el número que la ley le exige publicar es un desierto** — 3.352 contra 0

**El plano:** la **decisión de empleo automatizada** y la gestión algorítmica del trabajo — quién
queda contratado, puntuado, asignado, suspendido o despedido por un sistema, y **quién está obligado
a auditar ese sistema y a publicar el resultado.**

**VIRGEN POR CENSO DE ANCLA, HECHO ANTES DE BUSCAR**, sobre **14.389 líneas** y 9 archivos:
`algorithmic management` 0, `gestión algorítmica` 0, `worker surveillance` 0, `works council` 0,
`platform work` 0, `rider` 0, `gig` 0, `bias audit` 0, `AEDT` 0, `Local Law 144` 0, `fairness` 0,
`fairlearn` 0, `disparate impact` 0, `adverse impact` 0, `hiring` 0, `recruitment` 0, `trabajador` 0,
`employee` 0, `bias` 0, `escrow` 0, `patent` 0. **Veintiún términos en cero.**

**Y LO QUE NO ERA VIRGEN SE DECLARA, PORQUE ES AUTOCRÍTICA Y NO ADORNO:** `empleo` **4**, las cuatro
en `intel/market.md` (276, 379, 424, 2484) — dos nombran *«las reglas de Illinois sobre IA en
empleo»* y una dice que *«la IA aplicada a empleo está clasificada como alto riesgo»* en Brasil y
Colombia. ★ **El plano estuvo NOMBRADO como adyacencia regulatoria en tres secciones regionales
durante 23 pases y nunca se midió su suministro. Un plano SOBREVOLADO es peor que un plano virgen:
el lector de la KB podía creerlo cubierto.** También `sesgo` 6 (cinco son sesgo de lectura de
licencias y de datasets de edad), `auditoría` 40 / `audit` 27 (**ninguna de sesgo**: seguridad y
licencias), `contratación` 1 (pública).

### ★★★ EL RESULTADO CENTRAL, Y SON DOS CONSULTAS EMPAREJADAS, NO UN ARGUMENTO

| Qué se mide | `total_count` | `stars:>=10` |
|---|---|---|
| **El sistema que criba personas** (`applicant tracking system`) | **3.352** | **41** |
| `bias audit` | 1.919 | 18 |
| `automated employment decision` (el término exacto de la ley de NY) | 55 | **1** |
| **`four-fifths rule`** (el test de la EEOC desde 1978) | 18 | **0** |
| **`adverse impact ratio`** (el número que hay que PUBLICAR) | 3 | **0** |
| `worker surveillance` | 75 | **0** |
| `EEOC compliance` | 16 | **0** |
| `GDPR article 22 automated decision` | 1 | **0** |
| `platform work directive` (deber vencido **anteayer**) | 11 | **1, y no es del plano** |

**El *impact ratio* es un cociente de dos proporciones contra un umbral de 0,80. Aritmética de
secundaria, obligatoria y publicable en Nueva York desde 2023. CERO implementaciones abiertas con
diez estrellas.**

### ★★ LA CUARTA FORMA DE SUMINISTRO QUE REGISTRA LA FLOTA, Y ES LA MEJOR NOTICIA COMERCIAL DEL PASE

travel 38 midió abundancia con sustancia; travel 39, cero; travel 40, volumen alto sin un proyecto
serio. **Esto es distinto de los tres:**

| Capa | Repos | ★ sumadas | Licencias | Estado |
|---|---|---|---|---|
| **Substrato de equidad** | 12 | **~27.000** | MIT, Apache-2.0, BSD-2 | Vivo; dos empujados el 2026-12-04 y el **2026-12-05** |
| **Mapeo al deber** (LL144, Dir. 2024/2831) | 4 | **4** | Apache-2.0, MIT ×3 | Tres con un solo *push* |

**1.887 a 1.** Y lo que cambia la propuesta: **lo que falta no es capacidad.** `fairlearn` (2.314★,
MIT, push 2026-12-04) ya calcula paridad demográfica; `dssg/aequitas` (780★, MIT) ya emite informe de
sesgo sobre decisiones binarias. **Falta el MAPEO del artefacto normativo a la métrica, que es
trabajo de dominio.** ⇒ **Las piezas caras están hechas y son permisivas; el pegamento, que es lo
que el cliente no puede comprar, es donde está la IP.** Inversa exacta del pase 18.

### ★★ EL TIER DEL DEBER, DICHO SIN RELLENAR: **4 FILAS Y LA MAYOR TIENE 3 ESTRELLAS**

`tobiascanavesi/aedt-audit` (**Apache-2.0**, 11.358 B `cfc7749b96f6`, **3★**, creado 2026-10-02) es
**el artefacto más exacto del plano que existe en el open source**: tasas de selección LL144,
*impact ratios*, cuatro quintos de la EEOC. Le siguen `GeunwooH/complylens` (MIT, **0★**),
`CSOAI-ORG/meok-eu-platform-worker-mcp` (MIT, **0★**) y
`dungnotnull/recruitment-process-audit-agent-skill` (MIT, 4★). **No hay una quinta fila: la candidata
`dungnotnull/ai-bias-auditing-agent-skill` (4★, viva en `baee1d77`) NO TIENE ARCHIVO DE LICENCIA en 7
nombres probados.** Sin concesión, no se entrega.

### ★★★ EL ÚNICO ARTEFACTO DE LA DIRECTIVA EUROPEA, **CLONADO**, Y LAS TRES COSAS QUE HAY QUE SABER

El plazo de transposición de la Directiva (UE) 2024/2831 venció el **2026-12-02 — tres días antes de
este pase**, el reloj más fresco que la flota haya medido. Su único artefacto abierto en el mundo:
`meok-eu-platform-worker-mcp`, **MIT** (1.090 B `877954ab0553`), **0★**, clonado: 28 ficheros,
`server.py` de 667 líneas, 8 herramientas MCP reales, CI, `codeql`, `cosign`, tests. **Es trabajo
real.** Y:

1. 🔴 **LLAMA A CASA EN CADA USO.** `POST` a `https://proofof.ai/verify` con la `api_key` y el nombre
   de la herramienta, *fail-open*; además Stripe, `meok.ai/pricing` y **`meok_upsell()` expuesto como
   herramienta MCP**. MIT permite quitarlo y **hay que quitarlo**.
2. 🔴 **LLAMA «ATESTACIÓN» A ALGO QUE POR DEFECTO NO ESTÁ FIRMADO.** `_sign()` devuelve la cadena
   literal **`"unsigned-no-key-configured"`** si no hay `_HMAC_SECRET` — el estado de una instalación
   limpia. ★ **Modo nuevo para la flota, y no es de licencia sino de EVIDENCIA: un campo cuyo nombre
   promete una garantía criptográfica y cuyo valor por defecto la niega.**
3. ⚠️ **NO TIENE TABLA DE TRANSPOSICIÓN**: exige que el llamante aporte la fecha. No puede responder
   la única pregunta que hoy importa — y construir esa tabla es el activo del *engagement*.

**Lo que SÍ trae, y es lectura de bytes y no de blog:** `KNOWN_NATIONAL_PRECURSORS` codifica **ES**
(RDL 9/2021, 2021-08-12, **umbral de presunción 1**), **IT** (DL 152/2022 + art. 1-bis, 2022-08-13,
umbral 2), **FR** (Loi Travail 2016 + LOM 2019, 2019-12-26, umbral 2) y **PT** (Lei 13/2023), y cita
el **art. 29**. ⇒ **Instrumento 8 de travel 40 reutilizado con éxito en otra industria: cuando la
fuente primaria no resuelve, los datos duros de un consumidor aguas abajo sí se leen.**

### 🔴 LAS DOS PIEZAS CONSTRUIDAS A PROPÓSITO PARA ESTE DEBER SON LAS DOS QUE NO SE PUEDEN USAR

| Repo | ★ | Badge | **Archivo, leído por bytes** |
|---|---|---|---|
| `SeldonIO/alibi-detect` | **2.555** | `NOASSERTION` | **BSL 1.1**, 4.434 B `7669366b3f68` — *«is not an Open Source license»*, dicho por el propio fichero. *Additional Use Grant* sólo educativo sin ánimo de lucro; `Change License` Apache-2.0 a los 4 años |
| `SolasAI/solas-ai-disparity` | 36 | `NOASSERTION` | **CC BY-NC-ND 4.0**, 19.125 B `cb6303892198` — `NonCommercial` ×7 **y** `NoDerivatives` |

El primero es el que uno elegiría para vigilar deriva en un pipeline de contratación; el segundo se
llama *disparity* y existe para medir disparidad. **Correlación incómoda: cuanto más específicamente
se construyó una pieza PARA este deber, menos permisiva es su licencia.** No afirmo causa con dos
puntos; **sí afirmo que en este plano se lee la licencia ANTES de elegir la arquitectura.**

### ⚠️ TRAMPA DE FRASE, Y ESTA VEZ EL FALSO POSITIVO ERA EL PLANO ENTERO

`algorithmic management` → **9.746 repos, 147 con ≥10★, NINGUNO del plano.** El primero es
`open-edge-platform/anomalib` (6.453★, detección de anomalías: *«algorithms»* + *«experiment
management»*); siguen *trading* algorítmico (`Thomvanoorschot/zigma` 102★), gestión de cartera
(`mayabenowitz/Hedgecraft` 94★) y contabilidad de gestión (`hkpeaks/peaks-consolidation` 107★).
**Si hubiera confiado en el censo, este pase publicaba «plano bien abastecido» con 147 repos de
respaldo y era falso de principio a fin.** Peor aún: `platform work directive` ordenado por estrellas
pone **primero `jettbrains/-L-` (177★, un volcado de un informe del W3C de 2019)** y después *dumps*
de exámenes; **el único repo real aparece séptimo con cero estrellas.**

> **`total_count` + `stars:>=10` detecta el DESIERTO y no detecta el ESPEJISMO. Son dos fallos
> distintos del mismo instrumento: hay que abrir y leer la lista ordenada por estrellas. Un plano
> puede estar vacío y parecer lleno a la vez.**

**Serie de la flota:** `tenan` (retail 23), `egress` (ent 35), `GloBE` (ent 36), `EAD/AtoM`
(media 72), `repair` (technology 22), `MEDIF` (travel 39), `age`⊂`agent` / `mdoc`⊂`customDocument`
(technology 23), `European Health Data Space`→juego (travel 40), **`algorithmic management`→*trading*
y `platform work directive`→W3C (technology 24).**

**DOS HOMÓNIMOS NUEVOS, los dos de esta KB contra sí misma:** **(1) `HR` → `HR 7404`** — el único
acierto de `HR` en los 9 archivos es un **número de proyecto de ley de la Cámara de EE. UU.** (el
*Fair Repair Act*, pase 22), no *Human Resources*. **Clase nueva: el acrónimo sectorial que colisiona
con una CITA NORMATIVA**, y es inevitable en una KB que cubre regulación estadounidense.
**(2) `gatekeeper` → `open-policy-agent/gatekeeper`**, el *admission controller* de Kubernetes
(`repos/foundations.md:661`, 4.302★), nunca el *gatekeeper* designado de la DMA.

### ⚠️ Control negativo y límites de este pase

- **CERO FUENTES PRIMARIAS. DECIMOSÉPTIMO PASE CONSECUTIVO DE LA FLOTA SIN INSTRUMENTO PRIMARIO.**
  Probé **cinco** y **las cinco devolvieron 000**: `eur-lex.europa.eu` (el texto de la Directiva),
  `www.eu.dk` (la nota de Eurofound de septiembre 2026 sobre el estado de la transposición),
  `www.mintrab.gob.cl` (la tercera evaluación de la Ley 21.431), `natlex.ilo.org` y
  `www.camara.gov.co` (el proyecto 430-2026). **`www.eu.dk` también falló por WebFetch
  (`ENOTFOUND`), así que no es un problema de `curl`: es el dominio.** `github.com` y
  `raw.githubusercontent.com` resolvieron **200 en la misma sesión**. Todo el encuadre regulatorio
  de este pase es **secundario con fuente nombrada**.
- **NO EJECUTÉ NINGUNA BIBLIOTECA.** No afirmo que ninguna calcule bien un *impact ratio*.
- **UN SOLO CLON.** No cloné `aedt-audit`, que es la fila más importante de la capa del deber: su
  contenido está afirmado desde su descripción y su licencia, **no desde sus ficheros.** Es el
  agujero más concreto que dejo.
- **NO SE BUSCÓ EN CHINO, JAPONÉS, COREANO NI ÁRABE** (mismo hueco que healthcare 22 y travel 40).
- **Marcado NO VERIFICADO y no citado como hecho:** el estado de transposición de España y Alemania
  al día de hoy (trackers de despachos, y el plazo venció anteayer), la vigencia de la Ley 21.431 de
  Chile (**dos fuentes se contradicen: «enero de 2026» vs. 2022-09-01**), la Circular 0086 de
  Colombia, el estado de la ley de Colorado (*xAI v. Weiser*) y el límite de la Ley 2466 de 2025.

## 2026-12-04 — pase 23: **un plano, un deber, DOS artefactos normativos, resultados opuestos** — y el tier de elusión le saca 17x al de cumplimiento

**El plano:** garantía de edad / verificación de edad (*age assurance*) — **la COMPUERTA, el deber del
que debe PREGUNTAR, y el usuario al que se le niega el paso.** Censo anclado antes de tocar la web:
**10 de 11 términos en CERO** sobre 13.523 líneas (`age verification` 0, `age assurance` 0,
`verificación de edad` 0, `age estimation` 0, `Online Safety Act` 0, `COPPA` 0, `age-appropriate` 0,
`minors` 0, `euCONSENT` 0, `2089` 0; único acierto `menores` 1, en `intel/market.md:212`).

**FRONTERA DECLARADA CONTRA EL PASE 19, y es imprescindible porque comparten vocabulario**
(`EUDI` 88, `wallet` 177, `mdoc` 42 — todos atribuidos a las secciones del pase 19): el pase 19 midió
**cómo se TRANSPORTA y se PRESENTA** un atributo (la cartera, el mdoc, el SD-JWT). Este pase mide
**quién está OBLIGADO A PREGUNTAR** por un atributo concreto y qué pasa con quien no supera la
compuerta. El pase 19 no tiene obligado; este plano tiene obligado, sanción y datos de ejecución.

### ★★★ EL RESULTADO CENTRAL: pase 22 **SOBREVIVE**, pero sólo después de identificar el artefacto normativo CORRECTO

El pase 22 formuló: *no es la obligación lo que recluta desarrolladores, es el ESQUEMA LEGIBLE POR
MÁQUINA; un deber cuyo artefacto es PROSA no recluta a nadie*, y registró este falsador: «un plano de
cumplimiento cuyo artefacto normativo sea sólo prosa y que aun así tenga una capa de herramientas
**permisiva, mantenida y con >50 estrellas**».

**Este plano casi lo dispara, y el experimento es el más limpio que ha tenido la flota: UN SOLO PLANO,
UN SOLO DEBER, DOS ARTEFACTOS NORMATIVOS SIMULTÁNEOS, RESULTADOS OPUESTOS.**

| Artefacto normativo del MISMO plano | ¿Esquema legible por máquina? | Implementaciones independientes | Licencias |
|---|---|---|---|
| Blueprint de verificación de edad de la Comisión Europea | **NO** — 25 ficheros, **0 `.json` / 0 `.yaml` / 0 `.xsd`**; el anexo normativo es **un `.md` de 1.131.871 B** | **0 independientes** (sólo las apps del propio publicador) | **EUPL-1.2 (copyleft)** |
| **ISO/IEC 18013-5** (formato de cable mdoc) | **SÍ** — formato de cable citable | **7 independientes**, en Rust, .NET, Go, Java y TypeScript | **7/7 permisivas** (Apache-2.0, BSD-2, MIT) |

**LA MEDICIÓN QUE LO DECIDE:** el test de un comando del pase 22 aplicado al repo normativo
(`av-doc-technical-specification`) da **0 esquemas** — los únicos 2 `.yml` del árbol son plantillas de
issues de GitHub, infraestructura, no normativa. Y sin embargo el plano **sí tiene código vivo**: 309★
y 20★ de implementación de referencia, empujada el 2026-11-07.

⇒ **El falsador del pase 22 tiene CUATRO conjuntos y la realidad satisfizo TRES: prosa ✓, mantenido ✓,
>50★ ✓, permisivo ✗.** Lo que salvó la ley es exactamente el conjunto que a Globant le decide el
negocio. **No se dio por refutada ni por confirmada: se midió cuál conjunto la sostiene.**

### ★★★ FORMULACIÓN NUEVA, Y CORRIGE UN ERROR DE MÉTODO QUE LA FLOTA LLEVA 23 PASES COMETIENDO

> **Un plano de cumplimiento no tiene UN artefacto normativo: tiene una PILA de ellos. Medir «¿publica
> la norma un esquema?» sobre el instrumento POLÍTICO (una directiva, un reglamento, un blueprint de
> la Comisión) siempre dará PROSA, porque el instrumento político es prosa por definición. HAY QUE
> BAJAR hasta el FORMATO DE CABLE al que ese instrumento apunta. El esquema que recluta código es el
> que un implementador debe satisfacer BYTE A BYTE.**
>
> **Y el COROLARIO de licencia, que es el que vende:** cuando el esquema lo publica un **organismo de
> normalización** (ISO), las implementaciones son de terceros y salen **permisivas**. Cuando el
> **regulador publica su propia implementación de referencia**, ésta lleva **la licencia
> institucional del regulador** — EUPL-1.2 para la Comisión Europea — **y además SUPRIME a los
> independientes: nadie reescribe lo que el regulador mantiene gratis.** El esquema INVITA
> implementaciones permisivas; la implementación de referencia las DESPLAZA.

**EL INSTRUMENTO, Y ES EL HALLAZGO MÁS REUTILIZABLE DEL PASE — BUSCA POR NÚMERO DE NORMA, NO POR FRASE
DE POLÍTICA.** Precisión medida sobre los 8 primeros resultados por estrellas:

| Consulta | `total_count` | Aciertos en los 8 primeros | Precisión |
|---|---|---|---|
| `iso 18013-5 mdoc verifier` | **9** | **7** | **~78 %** |
| `age verification` | 12.138 | 0 (4 son frameworks de agentes, 3 son elusión) | **0 %** |
| `age assurance` | 492 | 0 (todo *quality assurance*) | **0 %** |
| `age restriction compliance platform` | **1** | 0 (unos ToS de NiceHash) | **0 %** |

**El número de norma es una consulta de ALTA PRECISIÓN; la frase de política es de precisión CERO. Y el
`total_count` se mueve en sentido INVERSO a la utilidad: 12.138 resultados dieron 0 aciertos y 9
resultados dieron 7.**

### 🔴 TRES ÓRDENES DE RUIDO NUEVOS, Y EL PRIMERO ES EL PEOR QUE PODÍA APARECER EN **ESTA** KB

- **(a) `age` ES PREFIJO DE `agent`.** `age verification` ordenado por estrellas devuelve en el top 8:
  `SWE-agent/mini-swe-agent` (10.305★), `teaql/teaql-agent-kit` (2.823★),
  `jnMetaCode/agency-orchestrator` (2.528★), `agentlas-ai/Agentlas-OS` (1.412★). **En una KB de
  AGENTES de IA, el término del dominio devuelve EL PROPIO SUJETO DE LA KB.** Es el modo de fallo más
  peligroso de la serie porque **no se lee como falso positivo: se lee como un hallazgo pertinente.**
  Hermana del `repair`→JSON-de-LLM del pase 22, pero invertida: allí el dominio traía herramientas de
  LLM; acá el dominio trae agentes.
- **(b) `assurance` → *quality assurance*.** 0 de 8 aciertos; la palabra regulatoria es homónima de la
  palabra más común de la ingeniería de software.
- **(c) `mdoc` ES SUBCADENA DE `customDocument` / `CustomDoctype`.** Los 2 aciertos de `mdoc` en
  `moodle/moodle` son `...CustoMDOCumentExtractionOptions.php` y `HTML.CustoMDOCtype.txt`: **ruido
  puro.** Es la hermana inglesa en *camelCase* del aviso `MEDIF` de travel 39 y del `ITAR` de este
  pase (ver abajo). **Serie de la flota:** `tenan` (retail 23), `egress` (ent 35), `GloBE` (ent 36),
  `EAD/AtoM` (media 72), `repair` (technology 22), `MEDIF`/morfología de marca (travel 39),
  **`age`⊂`agent`, `assurance`→QA y `mdoc`⊂`customDocument` (technology 23).**

**Y el ruido del propio CENSO, que casi me hace escribir dos planos falsos:** al explorar candidatos,
`ITAR` devolvió **100** aciertos y `EAR` **32** sobre esta KB. **Los 100 son basura: en español `itar`
es subcadena de una terminación verbal productiva** — ev**itar**, ed**itar**, aud**itar**, lim**itar**,
facil**itar**, habil**itar**, acred**itar**, c**itar**. **REGLA: un acrónimo regulatorio de ≤5 letras
que sea subcadena de morfología verbal o de marca NO SE PUEDE CONTAR NUNCA, SÓLO MUESTREAR — y el
riesgo es mayor en una KB escrita en español, donde las terminaciones verbales son fértiles.**

### ★★ EL TIER DE AGENTES, DICHO SIN RELLENAR: **ES CERO, Y LO QUE HAY NO ES UN AGENTE**

**No hay ni un agente de IA del plano.** Lo que existe y es real es un **tier de MEDICIÓN por
aprendizaje automático** — estimación facial de edad — que es exactamente uno de los métodos que Ofcom
reconoce capaz de ser «altamente efectivo». **Son 5 filas reales y se dice que son 5, y se dice
también que son MODELOS, no agentes.** Búsquedas corridas que dieron cero agentes: `age verification`,
`age assurance`, `age restriction compliance platform`, `zero knowledge proof age`.

### ★★ EL HALLAZGO COMERCIAL DEL PASE: **EL TIER DE ELUSIÓN LE SACA ~17x AL DE CUMPLIMIENTO**

| Tier | Repos | Estrellas sumadas | Licencias | Vivo |
|---|---|---|---|---|
| **Elusión** (*bypass*) | 3 | **5.714★** | MIT, MIT, sin licencia | **uno empujado el 2026-12-04, el día de la medición** |
| Cumplimiento (implementación de referencia de la UE) | 2 apps | **329★** | EUPL-1.2 (copyleft) | 2026-11-07 |

**El código de verificación de edad más estrellado del open source es código para DERROTAR la
verificación de edad.** `zerodytrash/Simple-YouTube-Age-Restriction-Bypass` 2.468★ MIT ·
`xyzeva/k-id-age-verifier` 1.774★ sin licencia · `helloyanis/age-verification-bypass` 1.472★ MIT,
**empujado el día de la medición**.

**POR QUÉ CAMBIA LA PROPUESTA, Y ESTO ES LO QUE HAY QUE DECIRLE AL CLIENTE:** los dos huecos de
cumplimiento medidos por terceros — Reuters abrió **50 cuentas** declarando 16 años en Australia y
**sólo Kick** pidió prueba; CGI.br/NIC.br encontró que **21 de 25** servicios no verificaban edad en
el registro — **dejan de parecer desidia y pasan a tener una explicación: hay una cadena de
herramientas mantenida, popular y permisiva para derrotar la compuerta.** Un entregable de garantía de
edad que no se especifique **contra un adversario activo** no es un entregable, es una casilla
marcada. **Y el estándar de Ofcom ya está escrito en ese idioma: exige demostrar que el método es
«altamente efectivo», no haberlo instalado.**

### ⚠️ Control negativo y límites de este pase

- **`ageverification.dev` NO ES ALCANZABLE** desde esta sesión (fuera de los dominios permitidos).
  **Consecuencia declarada, no disimulada:** la lista de componentes del blueprint queda
  **INCOMPLETA**. Probé por `ls-remote` cinco nombres plausibles del *verifier backend*, del *issuer*
  y del *cinema demo* (`av-verifier-backend`, `av-issuer`, `av-age-attestation-issuer`,
  `av-cinema-verifier`, `av-verifier-frontend`) y **los cinco dieron DEAD**. **NO afirmo que esos
  componentes no existan: afirmo que no pude resolver sus nombres.** Quien pase por acá con el portal
  habilitado: ciérrese ese hueco.
- **NO SE LEYÓ NINGÚN TEXTO REGULATORIO PRIMARIO. DECIMOQUINTO PASE CONSECUTIVO DE LA FLOTA SIN
  INSTRUMENTO PRIMARIO.** Todo el encuadre regulatorio viene de fuentes secundarias (blogs de
  despachos y de proveedores) salvo donde se cita un documento de Ofcom por su título.
- **Marcado NO VERIFICADO y no citado como hecho:** la ventana de sanciones de la ANPD brasileña en
  nov-2026 (una sola fuente), la Ley 2489 de Colombia (una sola fuente), la fecha indonesia del
  2026-03-28 (una sola fuente), y la versión vigente del blueprint y el carácter obligatorio del ZKP
  (secundarias, con el portal inalcanzable).

## 2026-12-04 — pase 22: **no es la obligación lo que recluta código, es el ESQUEMA** — un deber vencido, ámbito universal, y cero agentes

**El plano:** reparabilidad y longevidad del software (derecho a reparar / ecodiseño). Censo anclado antes de buscar: 19 de 20 términos en CERO en esta KB.

**El hecho que ordena el pase.** La Directiva (UE) 2024/1799 venció su transposición el **31-jul-2026 — hace cuatro meses** — con procedimientos de infracción abiertos contra **dieciocho** Estados miembros, y el Reglamento (UE) 2023/1670 obliga desde el **20-jun-2025** a dar actualizaciones de sistema operativo **gratis durante ≥5 años** tras el fin de comercialización. Deber vencido, ámbito universal, sanción real. **Y el tier de agentes de este plano es CERO.**

### La tesis del pase, y **CONFIRMA al pase 36 de enterprise en vez de refutarlo** — pero a grano más fino

enterprise 36 formuló: *el artefacto obligatorio recluta a la parte que debe PROCESARLO, no a la que debe presentarlo*. Aquí el mecanismo se observa **dentro de una sola organización**, que es una prueba más limpia que la de enterprise:

- `openrepair/datastandard` — el repo **normativo**, lado publicador — contiene **0 ficheros `.json`, 0 `.yaml`, 0 `.yml`, 0 `.xsd`, 0 `.csv`**. Es **un `.docx` de 28.217 B** más 6 PDF, renderizados con Sphinx. El TOC conserva los identificadores de marcador de Google Docs (`PAGEREF _vnvjqgrmo7z0`): **la fuente de verdad de la norma abierta es un Google Doc**.
- `openrepair/data` — el repo de **datos**, lado ingestión — contiene **SIETE `tableschema.json`** (raíz de 14.486 B + seis en `quests/`), paquete Frictionless `tabular-data-package`, con tipos, `constraints` y `enum`.

⇒ **El esquema ejecutable lo escribe quien tiene que CARGAR los CSV, nunca el organismo que publica la norma.** El documento normativo incluso *describe* un manifiesto «including schema, provider details, licence and description» — **y no publica ningún esquema**. El esquema está especificado en prosa y nunca materializado como artefacto.

### ★★★ FORMULACIÓN NUEVA PARA LA FLOTA, Y ES FALSABLE EN UN COMANDO

> **No es la obligación lo que recluta desarrolladores, ni siquiera el artefacto: es el ESQUEMA LEGIBLE POR MÁQUINA. Un deber cuyo artefacto es PROSA no recluta a nadie, por grande que sea el plazo o el ámbito.**

La comparación directa, con las dos mediciones de la flota:

| Plano | Artefacto normativo | ¿Esquema publicado? | Implementaciones independientes |
|---|---|---|---|
| Pilar Dos (enterprise 36) | GIR | **Sí** — `GLOBEXML_V1.0.xsd` | **10** |
| Reparabilidad (este pase) | Información de reparación / ORDS | **No** — un `.docx` | **0 validadores, 0 agentes** |

**Y la norma lleva CINCO AÑOS congelada**: ORDS v0.3 está fechada `Published: 07-12-2021` dentro del propio documento (changelog: v0.1 14-nov-2017, v0.2 dic-2020, v0.3 dic-2021). La UE construyó un régimen entero encima — 2023/1670 en 2023, 2024/1799 en 2024, plazo en 2026 — y **el estándar abierto de datos de reparación no se movió**. El repo se empujó en 2024-05-30, pero eso fue el constructor de documentación, no el contenido normativo.

**EL TEST, EN UN COMANDO:** contar `.json`/`.yaml`/`.xsd` en el repo de la propia norma. Si da 0, no esperes capa de código, y no lo llames «mercado inmaduro»: es **ausencia de blanco de conformidad**.
**FALSADOR REGISTRADO:** un plano de cumplimiento cuyo artefacto normativo sea sólo prosa y que aun así tenga una capa de herramientas permisiva, mantenida y con >50 estrellas. Si aparece, esta formulación cae.

### El tier de agentes, dicho sin rellenar

**Cero agentes del plano.** Lo que hay es un *paper* utilizable (arXiv 2507.00742: 27 modelos abiertos de 1B–72B clasificando fallos de hardware desde reportes textuales de usuario; mejores `llama-3.3-70b-instruct`, `mistral-small-24b-instruct`, `qwen2.5-32b-instruct`) y un banco que mide la brecha (HWE-Bench: los abiertos **>23 %** por detrás en tareas de hardware). **Son dos papers y dos herramientas, y se dice que son cuatro filas, no cinco.**

### 🔴 El homónimo de este pase es el más peligroso que ha medido la flota, **porque parece pertenecer a esta KB**

`repair` ordenado por estrellas: **0 de 8 aciertos son reparación de dispositivos**, y **dos son reparadores de JSON de salidas de LLM** — `mangiucugna/json_repair` (5.149★) y `josdejong/jsonrepair` (2.421★). En una KB de agentes de IA eso **no se lee como un falso positivo, se lee como un hallazgo**. Serie de la flota: retail 23 (`tenan`→multi-tenant), enterprise 35 (`egress`→red), enterprise 36 (`GloBE`→el icono), **technology 22 (`repair`→JSON de LLM)**.

**Y un tercer orden nuevo:** «hardware **bug** repair» (HWE-Bench, 417 instancias) es reparación de **código Verilog/Chisel**, y `AgentDebugX` (**MIT**, 77★) repara **agentes LLM**. ⇒ *el único MIT que devuelve «agente + repair» no tiene nada que ver con reparar nada físico.*

### Y el contador de búsqueda mintió por tres órdenes de magnitud

`repairability` devuelve `total_count` = **48.149**. Muestreados los 8 primeros: mtkclient, jsonrepair, cassandra-reaper, ammonia, UVtools, json_repair, DBRepair, pcapfix ⇒ **0 de 8 pertinentes**. GitHub casó el lexema `repair`, no la palabra. **El contador no discrimina nada: MUESTREAR, NUNCA CONTAR.** Sondas de control que sí sirven: `parts pairing` (120) y `repair data standard` (25).

## 2026-12-03 — pase 21: **ocho repos en cinco meses, ninguno sobre 1 estrella, y uno que vivió cuatro minutos** — la obligación recluta, pero todavía no retiene

**El plano de la declaración energética del cómputo.** La pregunta que esta KB nunca había hecho en
20 pases: *¿qué consume lo que entregamos y quién está obligado a declararlo?* Censo ancla previo a
toda búsqueda: `emisiones|emissions` **0**, `sostenibilidad|sustainability` **0**,
`GHG Protocol|scope 2|scope 3` **0**, `SCI|green software` **0**, `EED` **0**, `2024/1364` **0**,
`uso de agua|water usage` **0** sobre 12.253 líneas.

**Lo que se movió esta semana, y es verificable al día:** el único intento abierto de emitir el set
de KPI que pide el **Anexo II** del Reglamento Delegado (UE) 2024/1364 es
[netxms/netxms#3624](https://github.com/netxms/netxms/issues/3624) — «Green DC Monitor: data center
energy KPI model and engine (EED Annex II)», **abierto** el **2026-09-04**, que nombra **PUE, WUE,
ERF y REF** (CUE más adelante). Su registro de actividad muestra **dos commits del 2026-11-29**
—hace cuatro días— que agregan un módulo `kpidirect` al build de Windows y al instalador del
servidor; la sección *Development* **no lista rama ni PR**, los incrementos del issue siguen
**planificados**, y los tres caminos que probé para el módulo (`src/server/kpidirect/…`,
`src/server/modules/kpidirect/…`, `src/kpidirect/…`) dan **404**, así que **su presencia en el árbol
de la rama por defecto queda SIN CONFIRMAR**. Es decir: la única pieza abierta que apunta al
artefacto regulatorio europeo **empezó a existir como código hace cuatro días**, dentro de un
**servidor GPL**.

**El tier de agentes, medido con `created_at` y no con estrellas** (9 vivos de 10 probados):

| Repo | Licencia | ★ | Creado | Push | Señal |
|---|---|---|---|---|---|
| [jeremylongworth-source/AgentSustain](https://github.com/jeremylongworth-source/AgentSustain) | MIT | 1★ | 2026-10-09 | 2026-12-01 | El único con mantenimiento visible este mes |
| [mahmudul-islam32/carbon-aware-k8s-scheduler](https://github.com/mahmudul-islam32/carbon-aware-k8s-scheduler) | MIT | 1★ | 2026-10-29 | 2026-11-04 | Falla **abierto**: si no hay dato de red, corre igual |
| [andrzimin72/Carbon-Aware-Deep-Reinforcement-Learning-Platform-](https://github.com/andrzimin72/Carbon-Aware-Deep-Reinforcement-Learning-Platform-) | Apache-2.0 | 0★ | 2026-11-03 | 2026-11-05 | Dos días de vida |
| [sp-ankitprajapati/carbonledger](https://github.com/sp-ankitprajapati/carbonledger) | sin licencia | 0★ | 2026-07-23 | 2026-10-28 | El que más se acerca a **emitir** un artefacto (ESRS E1) y no se puede usar |
| [DadiDevaki1166/EcoTrace](https://github.com/DadiDevaki1166/EcoTrace) | sin licencia | 0★ | 2026-10-10 15:54Z | 2026-10-10 15:58Z | **Cuatro minutos** entre creación y último push |
| [zemdom/carbon-aware-scheduling](https://github.com/zemdom/carbon-aware-scheduling) | sin licencia | 5★ | 2023-01-03 | 2023-01-29 | El más estrellado **es el muerto** |

Las otras tres filas del tier (`Zalayetha/Carbon-Scout`, `ksahdsambn/carbonledger`,
`vishakha2121/ai-sustainability-agent`) están en `agents/top.md` de este pase con su medición
completa; son 0★ y sin licencia utilizable.

**La lectura:** ocho de nueve nacieron entre julio y noviembre de 2026 y **ninguno de esos ocho pasa
de 1 estrella**. Eso es la regla 70 de esta KB (*una fecha de vigencia recluta desarrolladores y se
ve en `created_at`, no en las estrellas*) reproducida en un plano nuevo, con una resolución que no se
había alcanzado antes: **minutos**. Pero añade la mitad que faltaba — **reclutar no es retener**: el
plano ya tiene oferta de intentos y **cero** oferta mantenida. Y **4 de 9 sin licencia** significa
que la mayor parte del tier no es construible, con independencia de su calidad.

**Controles negativos, publicados como código y nunca como enlace:** `MohdAltamish/Carbon-Tracker`
(descrito con licencia y rasgos por los resúmenes de búsqueda; **404** en `ls-remote`) y
`cnaught/carbonlog` (el plugin que una nota de marzo 2026 atribuye a CNaught; **no resuelve** con ese
slug). 2/2 correctamente muertos.

## 2026-12-02 — pase 20: **SIETE DÍAS para el deber, y la licencia PERMISIVA no exime a nadie** — el eje que esta KB nunca midió

**El plano de la responsabilidad por producto defectuoso** (PLD, Directiva (UE) 2024/2853, software
como producto, responsabilidad objetiva) entra con **el reloj más corto jamás medido acá: siete
días.** El **2026-12-09** vence la transposición. Serie: pase 18 entró con seis semanas, pase 19 con
23 días, **éste con siete**.

**VIRGEN POR CENSO DE ANCLA, HECHO ANTES DE BUSCAR**, sobre 11 280 líneas y 9 archivos:
`liability` **0**, `product liability` **0**, `PLD` **0**, `2024/2853` **0**, `strict liability` **0**,
`defect` **0**, `defectiveness` **0**, `burden of proof` **0**, `warranty` **0**, `damages` **0**,
`indemnity` **0**, `insurance` **0**, `consumer` **0**, `post-market` **0**, `risk register` **0**,
`disclosure of evidence` **0**, `transposition` **0**, `Directive 85/374` **0**.

**Que `liability` diera CERO en 11 280 líneas de una KB de tecnología es el hallazgo de curaduría
del pase:** diecinueve pases midieron **qué se puede entregar** y ninguno preguntó **quién paga
cuando lo entregado falla.**

**Se declara lo que NO era virgen, en vez de revenderlo:** `SBOM` 53, `SPDX` 38, `CSAF` 31,
`sigstore` 15, `CycloneDX` 13, `VEX` 10, `SLSA` 10, `recall` 10, `in-toto` 7, `provenance` 5,
`model card` 5, `OpenVEX` 3, `OpenTelemetry` 3. **El substrato de evidencia ya estaba; lo que no
estaba es el régimen que lo convierte en prueba.**

### Los 6 agentes del plano, y ninguno razona sobre defectuosidad

`cra-agent` **394★** (Apache-2.0, 11 314 B `e056bd027b66`) · `caura` **576★** (Apache-2.0, 11 355 B
`fbdb66635fe0`) · `EuConform` **130★** (**MIT**, 1 073 B `65335056589f`) · `conductai` **32★**
(Apache-2.0, 11 317 B `53e7bd66d5d4`) · `vex-studio` **28★** (**Apache-2.0 RECORTADO**, 10 132 B
`545deffeb974`, la API dice `NOASSERTION`) · `Adsum-IoT-Coder` **28★** (Apache-2.0, 11 344 B
`3b811f171e32`).

**Razonan sobre cumplimiento y sobre política de ejecución. Ninguno construye el expediente de
«este producto no era defectuoso al ponerse en circulación», que es la carga que la PLD invierte.**

### LA TESIS, Y CONTRADICE EL MÉTODO DE LOS 19 PASES ANTERIORES DE ESTA KB

> **La permisividad gobierna si PODÉS ENTREGAR. La actividad comercial gobierna si PAGÁS.
> Son ejes ORTOGONALES y esta KB sólo había medido uno.**

El **Art. 2(2)** exime al FOSS **sólo fuera de actividad comercial** (protege al **mantenedor**);
el **Art. 8(1)** hace responsable **como fabricante** a quien integra en actividad comercial.
**MIT y Apache-2.0 no mueven la exposición.**

**Y se midió sobre los bytes del propio pase: de 19 licencias leídas, 18 traen renuncia de garantía
o limitación de responsabilidad.** La única que no —`Orca-AI-Incident-Archive`— **no es excepción
real**: es la forma *corta* de CC BY 4.0, que omite el descargo que el código legal completo trae en
§5. **Bajo la PLD esas 18 cláusulas no valen frente al dañado**: el descargo rige
licenciante→licenciatario, y la responsabilidad del Art. 8(1) es frente a **la víctima, que nunca
firmó la licencia.**

### El contraste que impide leerlo como «el tema es nuevo»

No lo es. **La responsabilidad objetiva por producto con carga invertida existe en Brasil desde
1990** (CDC art. 12 §3) y la **solidaridad de cadena en Argentina desde 1993** (Ley 24.240 art. 40).
**La UE está convergiendo hacia LATAM, no liderando.** Lo que es nuevo es que el cliente europeo
quede expuesto, y que por eso la pregunta aparezca en el RFP.

---
## 2026-12-01 — pase 19: **23 días para el deber, y el único agente del plano tiene 2 estrellas** — la palabra «agente» ya fue tomada por otra categoría

**El plano de la cartera de identidad** (eIDAS 2, EUDI Wallet, credencial verificable, mDL, mdoc)
entra a esta KB con el **plazo más corto jamás medido acá: 23 días.** El **2026-12-24**, por
Art. 5a(1) del Reg. (UE) 2024/1183, cada Estado miembro debe ofrecer al menos una cartera. El pase
18 entró con seis semanas; éste entra con tres semanas y un día.

**VIRGEN POR CENSO DE ANCLA, HECHO ANTES DE BUSCAR**, sobre 10 902 líneas y 9 archivos: `eIDAS` 0,
`EUDI` 0, `wallet` 0, `MOSIP` 0, `mDL` 0, `ISO 18013` 0, `AAMVA` 0, `OpenID4VC` 0, `SD-JWT` 0,
`Singpass` 0, `Aadhaar` 0, `OpenWallet` 0, `Keycloak` 0, `passkey` 0, `WebAuthn` 0, `FIDO` 0,
`selective disclosure` 0, `DIDComm` 0, `biometric` 0, `KYC` 0.

**Lo que NO era virgen se declara en vez de revenderse:** `dataspace` 21, `interoperab` 17,
`OAuth` 11, `Data Act` 7, `gov.br` 5, `portability` 4, `OIDC` 3, `identity` 3, `consent` 3,
`SSO` 2 — y **un solo** `verifiable credential`:
[thunder-id/thunderid](https://github.com/thunder-id/thunderid), ya listado en
`repos/foundations.md`. Los 5 `gov.br` y los 7 `Data Act` son del pase 18 y hablan de
portabilidad, no de identidad.

**TRAMPA DE SUBCADENA CAZADA EN EL PRIMER CENSO:** `DID` ingenuo da **3**, con `\b` da **0** — los
tres son `DID` dentro de un token mayor. **Cuarta KB consecutiva donde el censo ingenuo mentiría**
(`ELD`/`MES` en automotive, `IMO` en travel, `508B`-dentro-de-un-sha256 en education). El censo
se hace con `\b` o no se hace.

---

### El hallazgo del pase: **tres colisiones de vocabulario a la vez, y la del medio es la que rompe ESTE archivo**

Este plano tiene **tres** clases de falso positivo, y sólo la primera se mata con `\b`:

**(1) Subcadena** — `DID` → 0 con `\b`. Automática.

**(2) CO-PROPIEDAD DE VOCABULARIO (nueva clase).** «identity», «wallet», «credential» y «SSI» son
el vocabulario **nativo** de dos stacks distintos: la credencial de gobierno y el stack cripto.
No es apropiación de metáfora como en automotive (donde la observabilidad de agentes *tomó
prestado* el léxico del tacógrafo): acá **las dos industrias son dueñas legítimas de las mismas
palabras**, y la cripto gana por estrellas. Medido: `identity wallet` ordenado por estrellas da
como **#1** a [unicity-sphere/sphere-sdk](https://github.com/unicity-sphere/sphere-sdk) (**5 384★**,
MIT, «SDK for autonomous economic agents. Give an agent an identity, a wallet») — **6,9× el
buque insignia de la UE** (783★). También aparecen `setyamickala/airdrop-agent` (112★, granjeo de
airdrops) y `Rastaman4e/-1` (83★, que **es el texto de términos de servicio de NiceHash**).
**3 de los 12 primeros no son del plano.** Y pasa *dentro de una sola organización*: el repo más
estrellado de `spruceid` es [siwe](https://github.com/spruceid/siwe) (**1 123★**, Sign-In with
**Ethereum**, último push **2025-05-30**, muerto), mientras el vivo y pertinente es
[spruceid/ssi](https://github.com/spruceid/ssi) (266★, 2026-11-10). **Elegir por estrellas dentro
del org correcto igual entrega el repo equivocado y además muerto.**

**(3) «AGENTE» YA SIGNIFICA OTRA COSA, Y ESO ROMPE ESTE ARCHIVO EN PARTICULAR.** En el mundo SSI
«agent» es un **agente de protocolo DIDComm**, no un agente LLM: `openwallet-foundation/acapy` es
literalmente *Aries Cloud **Agent** Python* (494★) y no tiene nada de IA. Pero al buscar
`identity agent credential` ordenado por estrellas **no aparece ni un repo de credencial de
gobierno**: los 10 primeros son herramientas de identidad **para agentes de IA** —
[ghostwright/phantom](https://github.com/ghostwright/phantom) 1 500★,
[gebruder/wirken](https://github.com/gebruder/wirken) 221★,
[DeepTrail/deepsecure](https://github.com/DeepTrail/deepsecure) 52★— más
`jettbrains/-L-` (177★, GPL-3.0), **que es el informe «W3C Strategic Highlights September 2019»**,
un repo de documento disfrazado de código.

> **Y la intersección real está VACÍA:** la consulta `wallet AND ("AI agent" OR "LLM")` devuelve
> **cero resultados**. No «pocos»: cero.

### Consecuencia medida: **la capa agéntica de este plano son 3 repos y 21 estrellas**

| Nombre | Repo | Licencia | Stars | Último push | Descripción |
|--------|------|----------|-------|-------------|-------------|
| plenipo | [plenipo-net/plenipo](https://github.com/plenipo-net/plenipo) | **Apache-2.0** | 2 | 2026-12-01 | **El único repo del plano que une cartera y agente de IA**, y su tesis está en el título: *«Mandates, not full powers»* — autorización anclada en la EUDI Wallet para que un agente actúe **con un mandato acotado**, no con poder general. **No lo encuentra NINGUNA búsqueda con vocabulario de agente**: salió sólo al ordenar `openid4vp` por `pushed_at`. 2★ y empujado hoy. |
| credimi | [ForkbombEu/credimi](https://github.com/ForkbombEu/credimi) | **AGPL-3.0** | 19 | 2026-12-01 | Plataforma de **pruebas automatizadas de conformidad e interoperabilidad** para EUDI. Es lo más cercano a un agente de cumplimiento que existe en el plano, y es **AGPL-3.0**: se opera como servicio separado, no se vendoriza. Con el plazo a 23 días, la conformidad es el cuello de botella y esto tiene 19★. |
| mosip-ai-toolkit | [mosip/mosip-ai-toolkit](https://github.com/mosip/mosip-ai-toolkit) | **MIT** | 0 | 2026-11-18 | La **propia** plataforma de identidad de APAC construyendo sus activos de IA reutilizables (skills, prompts). MIT, 0★, seis semanas de vida. Señal de dirección, no herramienta lista. |

**Tres filas reales, y se dice que son tres.** No hay cinco agentes en este plano: hay tres, y el
que importa tiene 2 estrellas. Rellenar hasta cinco con los agentes DIDComm (`acapy` 494★,
`credo-ts` 362★) sería **mentir sobre la forma del ecosistema** — esos son librerías de protocolo
y van a `repos/foundations.md`, que es donde los puse. **Esta es la misma decisión de
clasificación que el pase 12 tomó con las máquinas de grafo de código, y por el mismo motivo: no
deciden nada.**

### Lo que sí existe y es otro plano (anotado para que un pase futuro no los confunda)

Hay una categoría **adyacente y real** que este pase NO mide: **identidad de agentes** (credencial
efímera por corrida, rotación de secretos, atestación de carga de trabajo) — `phantom`, `wirken`,
`deepsecure`, `clayseal-identity`, `graphsentinel/mcp-agents-identity`, `arinyaho/mien`,
`The-17/agentsecrets-server`, y el `thunder-id/thunderid` que esta KB ya tiene. **Es el problema
inverso al de este pase:** acá la credencial la presenta **un ciudadano a un Estado**; allá la
presenta **un proceso a una API**. Comparten el 100% del vocabulario y el 0% del régimen legal.
**No se deben fusionar en una sola sección.**

### Confianza, declarada

**Licencias, estrellas y `pushed_at`: de primera mano** (`search/repositories` + lectura del
archivo de licencia por bytes con `sha256`). **Fechas y cifras legales: de grado SECUNDARIO** —
`eur-lex.europa.eu`, `digital-strategy.ec.europa.eu`, `eudi.dev`, `docs.eudi.dev` y `www.aamva.org`
**dan todos HTTP 000** por el proxy. **Sexto pase consecutivo con este defecto de red.**

## 2026-12-01 — pase 18: **seis semanas para el deber, cero agentes para cumplirlo** — y el vacío es de incentivo, no de producto

**El plano de la salida** (portabilidad, conmutación de nube, interoperabilidad de dataspace) entra
a esta KB con el **intervalo deber-herramienta más corto de los 18 pases**: el **2027-01-12** el
Art. 29 del Data Act retira todos los cargos de conmutación de nube, **y la capa agéntica mide
cero**.

| Consulta (misma hora, mismo instrumento) | Repos |
|---|---|
| `agent cloud switching compliance` | **0** |
| `cloud exit plan automation` | **0** |
| `switching charges egress` | **0** |
| `DMA gatekeeper compliance` | **0** |
| `agent GDPR data export` | 4 |
| `data act switching agent` | 4 |
| `egress cost agent LLM` | 6 |
| — *contraste* — | |
| `agent cloud cost` | **632** |
| `AI agent FinOps` | **543** |
| `LLM agent terraform` | **358** |
| `agent infrastructure as code` | **245** |

**Casi 1.800 repositorios de agentes sobre nube y coste. Cero sobre el deber.** El tema no es
inmaduro: está desatendido **exactamente sobre la obligación**.

**La explicación que generaliza los tres últimos pases:** el agente falta donde tendría que actuar
**contra el operador del sistema**. En travel era la declaración a la autoridad; aquí **la
contraparte del agente es quien le factura** — un agente de conmutación debe reclamar a su proveedor
que retire un cargo y después auditar su factura. **Hueco de incentivo, no de producto; y por eso lo
paga el cliente y no el proveedor.**

**Regla de método nueva:** cuando la capa agéntica mide cero, **publicar la cifra adyacente al
lado**. «0 agentes de conmutación» a secas parece un tema inmaduro; «0 contra 632 de coste de nube»
muestra un mercado maduro con un deber desatendido. *(Complementa la regla del pase 17: cuando el
deber es de vigencia reciente, quitar el piso de estrellas y ordenar por `created_at`.)*

**Lo adoptable del plano no es un agente — es el instrumento de prueba sobre el que un agente
razonaría:** `opencost` (6.838 ★, Apache-2.0 11.358 B), `eclipse-edc/Connector` (429 ★, Apache-2.0
10.172 B), `microsoft/PAX` (32 ★, MIT 1.075 B).


## 2026-11-30 — pase 17 (17:56 UTC): la capa agéntica del aviso **nace el día después de la ley**, y el piso de estrellas la hacía invisible

**Puntero enfermo por SEXTA vez consecutiva y ya no es anomalía: es el estado normal del archivo.**
`rotation.json` decía `next: 6` (travel) con `last_industry: retail`, pero la sonda de frescura con
`>=` en la fecha desmiente el puntero: **travel ya corrió hoy a las 16:56**. Secuencia real de hoy
por `gh api search/commits -f q='ingest repo:gmilano/X-kb committer-date:>=2026-11-30'`: legal 05:02,
financial 05:58, healthcare 06:56, media 07:56, retail 09:00, **technology 11:02**, education 11:56,
automotive 13:01, energy 14:00, enterprise 15:01, gaming 15:59, **travel 16:56**. Último real =
travel (índice 6) → **+1 = technology (índice 7)**, que además ya tenía pase 16 escrito hoy a las
11:02 ⇒ **este es el pase 17**, no el 16.

**Plano elegido por censo de control sobre el corpus clonado ANTES de buscar, con `-w` y sensible a
mayúsculas:** `CVE` 0, `KEV` 0, `CSAF` 0, `PSIRT` 0, `CVD` 0, *coordinated disclosure* 0,
*vulnerability disclosure* 0, *security advisory* 0, *breach notification* 0 — **contra `SBOM` 66 y
`CRA` 27**. La KB conocía el PLAZO y nunca midió **quién recibe el reporte, quién numera la
vulnerabilidad y en qué formato se publica el aviso**.

**TRAMPA DE SUBCADENA, 8.º PASE CONSECUTIVO DE LA FLOTA, y esta vez el español la causa:** sin `-w` y
sin sensibilidad a mayúsculas, `SEC` daba **297** (dentro de *SECurity*, *SECtor*), `SOCI` **22**
(dentro de *aSOCIado*), `CISA` **22** (dentro de *preCISA*) y `CRA` **104**. Con `grep -roEw` y
mayúsculas: `SEC` **0**, `SOCI` **0**, `CISA` **6**, `CRA` **27**. **Tres de los cuatro acrónimos del
plano eran ruido puro.**

### El hallazgo del pase: la frontera CONSULTA / PRESENTACIÓN

**Los once servidores MCP y CLIs medidos de este plano LEEN una base de vulnerabilidades. Ninguno
PRESENTA un reporte ante una autoridad.** `cve-mcp` (MIT, 33 ★), `exploitdb-mcp-server` (MIT, 33 ★),
`echelongraph-mcp` (MIT, 26 ★), `secobserve-mcp` (MIT, 2 ★), `dtrack-mcp` (MIT, 1 ★) consultan;
`bugsecure-mcp` (Apache, 2 ★) es lo más cercano al *intake* y es **del lado del investigador**. **La
obligación legal vive al otro lado de esa frontera, y la capa agéntica no la cruzó.**

### 🔴 La corrección metodológica, y es a esta misma KB

El **pase 9** midió `CRA cyber resilience act sbom stars:>=50` → **1 repo, una awesome-list**, y
escribió que *«un reglamento con obligaciones de reporte vigentes no tiene ni una herramienta open
source con ≥50★ que lo nombre»*. **El conteo era correcto; la conclusión era un artefacto del
instrumento.** La capa existe:

| Repo | Licencia | ★ | Creado | Push |
|---|---|---|---|---|
| [Killerz007/cra-readiness-skill](https://github.com/Killerz007/cra-readiness-skill) | Apache-2.0 | 5 | 2026-10-06 | 2026-11-02 |
| [ddodevski/cra-article14-triage](https://github.com/ddodevski/cra-article14-triage) | MIT | 2 | **2026-09-12** | 2026-11-28 |
| [Usingthefork/cra-scope-cli](https://github.com/Usingthefork/cra-scope-cli) | Apache-2.0 | 1 | 2026-05-17 | 2026-08-01 |
| [GautamTalksDev/cra-clock](https://github.com/GautamTalksDev/cra-clock) | Apache-2.0 | 1 | 2026-10-07 | 2026-10-10 |
| [CrOsman/vulnclock](https://github.com/CrOsman/vulnclock) | Apache-2.0 | 1 | 2026-10-23 | 2026-10-23 |

**Cinco repositorios, todos permisivos, todos de autor único, ninguno llega a 6 ★ — y
`cra-article14-triage` fue CREADO el 2026-09-12, el día SIGUIENTE a que la obligación del art. 14
empezó a vincular (2026-09-11).** Cuatro de los cinco son posteriores al 2026-08-01.

> **REGLA NUEVA PARA LAS DOCE INDUSTRIAS: un piso de estrellas no puede ver una capa más joven que su
> primera curva de estrellas.** Cuando el deber tiene fecha de vigencia reciente, hay que **quitar
> `stars:>=N` y ordenar por `created_at`**, o el instrumento informa un vacío donde hay un
> nacimiento. Es el espejo exacto de la regla de retail p11 («una reclamación financiera por
> incidente recluta a un desarrollador»): **aquí lo que recluta es una FECHA DE VIGENCIA**, y se ve
> en el `created_at`, no en la estrella.

### El discriminador del plano, en una frase que sirve en una reunión

**«Un CVE no es un informe del artículo 14.»** Ser CNA —poder numerar una vulnerabilidad— **no
descarga** el deber del CRA: el reporte va al CSIRT coordinador del establecimiento principal **y a
ENISA simultáneamente**, por la Single Reporting Platform. Son dos registros, dos relojes y dos
destinatarios distintos, y confundirlos es el error que un cliente va a cometer.

**Huecos declarados como huecos:** `www.enisa.europa.eu` y `complycra.eu` **no resuelven DNS en esta
sesión**, así que las fechas de la Single Reporting Platform y el detalle del articulado del CRA están
**corroborados por fuentes secundarias** (ENISA citada indirectamente, Help Net Security, nota de
investigación de la Cloud Security Alliance, socket.dev) y **no leídos en la fuente primaria**: están
etiquetados como tales en `intel/market.md` y **no deben ir a un contrato sin releerlos**. Tampoco se
midió el régimen de la SEC (8-K Item 1.05) ni el de Corea (KISA): se buscó Corea y **no se encontró
nada** sobre divulgación coordinada para 2026.

## 2026-11-30 — pase 16 (10:40 UTC): el plano **i18n/l10n**, y la licencia deja de ser propiedad del repo

**Puntero enfermo por QUINTA vez consecutiva, y la sonda lo cazó otra vez.** `rotation.json` decía
`next: 6` (travel) con `last_industry: retail`, pero la sonda de frescura desmiente el puntero:
**travel ya había corrido hoy a las 09:53** (commit `651c5d9`, *«decimosexta pasada — el plano del
deber de cuidado»*) **sin escribir el paso 5**. Secuencia real de hoy: education 00:09, automotive
00:58, energy 01:53, enterprise 02:59, gaming 04:02, legal 05:02, financial 05:58, healthcare 06:56,
media 07:56, retail 09:00, **travel 09:53**. Último real = travel (índice 6) → **+1 = technology
(7)**, que era **además el único KB de los doce sin tocar hoy** (2026-11-29T22:57). **Las dos
señales coincidieron.** El diagnóstico de p14 sigue en pie: *las ejecuciones avanzan, el puntero no
persiste.*

**Plano elegido por censo ANTES de buscar:** 31 términos de i18n/l10n con `-w` → **0 menciones en
8.528 líneas**, salvo `multilingual` 4 (todas sobre *embeddings*). **Y el contraste que lo
justifica: esta KB midió el COSTE del idioma cuatro veces (tendencias 18, 19, 34 y 50) y nunca la
herramienta.** Síntoma registrado por cuadruplicado, instrumental en cero.

### El tier: 6 agentes reales, y el más citado del mundo lleva 2 años sin un commit

| Agente | Licencia (bytes) | ★ | Push | Señal |
|---|---|---|---|---|
| `andrewyng/translation-agent` | **MIT** | 5.817 | **2024-08-04** | El *reflection workflow* canónico. **Abandonado.** Patrón sí, dependencia no |
| `lingodotdev/lingo.dev` | **Apache-2.0** íntegra | 5.396 | 2026-11-20 | Localización en el pipeline de CI. El más usable con licencia limpia |
| `opral/monorepo` (inlang) | **MIT** | n/d (422) | — | TMS git-native. **Dos slugs, un sha `e32c449`** |
| `machinewrapped/llm-subtrans` | **MIT** | 670 | 2026-11-28 | Subtítulos. Vivo porque el formato le impone la segmentación |
| `pfnet/plamo-translate-cli` | **Apache-2.0 (código)** / *PLaMo Community License* (**pesos**) | 365 | **2026-11-30** | El modelo que **Japón compró para sus ministerios**. Y el caso de la décima forma |
| `LibreTranslate/LTEngine` | **AGPL-3.0** | 216 | 2026-11-20 | MT local compatible con el API de LibreTranslate. **Copyleft de red** |

**DÉCIMA FORMA DEL DEFECTO DE LICENCIA, y es la firma de este plano: la licencia no es una propiedad
del REPOSITORIO sino de CADA ARTEFACTO DE PESOS, es TRANSITIVA desde el modelo base, y se declara en
un host que esta sesión no alcanza.** Las ocho formas anteriores eran sobre *dónde* vive el texto
(badge vacío, NOASSERTION, Apache modificada, SPDX parcial, licencia según la rama) o sobre su
*polaridad* (ceguera a la negación, p15). Esta es distinta: **el repo puede ser Apache-2.0 y el
artefacto que de verdad se despliega puede ser no comercial.** Dos casos leídos de los bytes:

- **`aisingapore/sealion`**: **no existe fichero de licencia** (8 nombres probados, 404 todos) y su
  README lo dice por escrito: MIT *«as much as possible; however, the exact licensing terms may vary
  depending on the underlying base model's restrictions»* — si el modelo deriva de Llama3 queda
  sujeto a la licencia de Llama3, *«which places certain restrictions on commercial use»*, y remite
  a *«the Hugging Face model card of each specific model»*. **El propio proyecto declara que la
  pregunta de licencia no se responde en el repo.**
- **`pfnet/plamo-translate-cli`**: `LICENSE` = **Apache-2.0 íntegra (11.356 B)**, y el README línea
  77 dice que **el modelo se distribuye bajo *PLaMo Community License***. El campo de licencia de
  GitHub dice Apache-2.0 y **no miente**: miente el lector que cree que eso cubre los pesos.

**Agravante del entorno, y hay que decirlo porque sesga la medición en una dirección conocida:**
`huggingface.co` **no resuelve DNS** en esta sesión (ni por `curl` ni por WebFetch). Es decir, **el
artefacto permisivo (el código, en GitHub) es alcanzable y el artefacto restrictivo (los pesos, en
HuggingFace) NO lo es.** Un método que sólo lea lo que alcanza **sobre-reporta permisividad en la
capa de modelos por construcción**. Las licencias de pesos de este pase (NLLB **CC-BY-NC**, Tower
**no comercial**, Opus-MT **CC-BY-4.0**, MADLAD **Apache-2.0**) quedan **etiquetadas como
secundarias y NO verificadas**, siguiendo la regla del p15: *cuando la fuente primaria es
inalcanzable, lo honesto es etiquetar la confianza, no simular la lectura.*

**Lo que NO existe y se dice como ausencia:** ningún agente abierto decide **qué no se traduce**,
propaga **memoria de traducción de marca** ni resuelve **género y plural** de la lengua destino desde
el contexto origen. **La pieza que falta no es un modelo: es el estado de la marca.**

---
## 2026-11-29 — pase 15 (22:40 UTC): el plano **post-cuántico**, y el tier de agentes existe para decir que los agentes fallan

**Puntero enfermo por CUARTA vez consecutiva, y la sonda lo volvió a cazar.** `rotation.json` en
`main` marcaba `next: 6` (travel) con `last_industry: retail`, pero el remoto desmiente el puntero:
`gh api -X GET search/repositories -f q='user:gmilano kb in:name' --paginate` muestra los doce KBs
pusheados **en orden perfecto de rotación a intervalos horarios** — technology 10:57(7), education
12:01(8), automotive 12:58(9), energy 13:54(10), enterprise 14:56(11), gaming 16:03(0), legal
16:57(1), financial 17:56(2), healthcare 18:55(3), media 19:55(4), retail 20:59(5) y **travel
21:57(6)**. Es decir: **travel ya corrió e hizo su KB sin avanzar el puntero**, así que el siguiente
real era **technology (índice 7)**, que además era **el KB más viejo de los doce (12 h)**. El
diagnóstico de p14 queda confirmado una vez más: *las ejecuciones sí avanzan por la rotación; lo que
no persiste es el puntero*. **LA SONDA NO ES OPCIONAL.**

**Plano nuevo por censo hecho ANTES de buscar:** 26 términos post-cuánticos → **0 menciones en 7.851
líneas y 14 pases**. El contraste que lo define: **`SBOM` = 64 y `CBOM` = 0.** Esta KB inventariaba
el software y nunca la criptografía.

### El hallazgo del pase: **la capa del algoritmo es el tier open source más sano que ha medido esta KB, y la capa de la DECISIÓN está casi vacía**

- **Algoritmos (13 repos): 11 permisivos** (MIT ×6, Apache-2.0 ×3, BSD-3, BSD-2), **cero copyleft en
  el núcleo**, y **ocho commitearon en los 9 días previos al pase** (`botan` **el día del pase**,
  `mldsa-native` 11-28, `aws-lc` 11-28, `mlkem-native` 11-26, `openssl` 11-26, `liboqs` 11-24,
  `oqs-provider` 11-24, `bc-java` 11-20).
- **Descubrimiento/CBOM (4 repos):** todos permisivos, **el estándar también** (CycloneDX 1.6 /
  **ECMA-424**, Apache-2.0), pero **un solo motor real** (`cbomkit/sonar-cryptography`, 1.872
  ficheros) y **sólo cubre Java y Python**.
- **Agentes (4 repos):** 0 estrellas comprobables, y **el más riguroso existe para medir un
  fracaso**: [`aalquwayfili/pqc-migration`](https://github.com/aalquwayfili/pqc-migration) reporta
  **160 intentos** en 4 configuraciones y **12 parches que pasan la verificación local e INCUMPLEN
  los requisitos externos**.

**Esto REFINA la ley de p13 en vez de contradecirla.** p13 decía *«se abre lo que alguien
internaliza como coste propio»*. PQC es el test más duro posible —plazo a 4-9 años (**no** cercano),
**sin** litigio, y el deber cae sobre **todos**— y el resultado obliga a nombrar el mecanismo con más
precisión: **se abre lo que es AMORTIZABLE entre usuarios, y falta lo que es A MEDIDA por
organización.** NIST corrió un concurso público de 8 años, así que **el algoritmo era bien público
antes de que existiera plazo alguno**; en cambio *«cuál de MIS 40.000 certificados, en MI parque,
bajo MI regulador, se mueve primero»* es a medida, nadie lo amortiza, y está a cero. Un solo
mecanismo explica ya los cuatro hallazgos previos de la red: estándares (amortizable → abierto),
operar un esquema regulatorio (amortizable entre todos los declarantes → abierto), el expediente /
la integración / el conector (a medida → vacío), la declaración EPR (a medida y además ventaja
comercial → vacío).

**FALSIFICADOR REGISTRADO:** encontrar un plano donde un artefacto **a medida por organización** haya
producido igualmente una herramienta OSS mantenida y multi-contribuidor.
**PREDICCIÓN:** hasta 2027 el hueco PQC se cierra **desde la librería** (`liboqs`/`openssl` añadiendo
ganchos de inventario, `cert-manager`/`step-ca` añadiendo perfiles de emisión PQC) y **no** desde un
nuevo agente greenfield; el tier de agentes seguirá en calidad de artefacto de investigación.

### Sexto slug muerto de la red, y de nuevo **el artículo sobrevive al código**

`johannschiffer/quantumsentry-mcp` — sujeto de un how-to publicado en DEV.to sobre auditar y migrar
código a PQC con agentes — **NO RESUELVE por `ls-remote`**. Misma forma que `ZeroTwentyFifty` en
`retail-kb` p10. El tutorial sigue indexado enseñando a instalar un repo inexistente.

### Tres slugs de org, UN commit: `IBM/` → `PQCA/` → `cbomkit/`

`IBM/sonar-cryptography`, `PQCA/sonar-cryptography` y `cbomkit/sonar-cryptography` resuelven **los
tres al mismo sha `7755c8bf2269`**, y el README nombra **`cbomkit/`** como canónico. El buscador me
entregó **el más viejo** (`IBM/`). Es el rastro de un proyecto corporativo **donado a una alianza de
la Linux Foundation** y luego movido a su propia org. **REGLA: cuando varios slugs resuelven al mismo
sha, el repo fue renombrado o donado — citar el que nombra el README, porque los redirects se
retiran.**

### Límite de método que hay que registrar: **las fuentes primarias son inalcanzables aquí**

`digital-strategy.ec.europa.eu`, `www.ncsc.gov.uk` y `www.gov.br` **fallan todos en resolución DNS**
(fuera de la allowlist de red de la sesión). Así que **toda fecha regulatoria de este pase está
corroborada SÓLO por fuentes secundarias**, y se etiqueta por nivel de corroboración en vez de
afirmar verificación primaria. Es el inverso de la regla de `retail-kb` p10 (*«no cites un porcentaje
sin leer el diario oficial»*): **aquí el diario oficial es inalcanzable, y lo honesto es etiquetar la
confianza, no simular que se leyó.** Un pase con red abierta debe re-verificar la tabla de IR 8547,
el texto del roadmap del NIS CG y la IN ITI nº 35.


## 2026-11-29 — pase 14 (10:38 UTC): el plano del **gobierno del dato**, y la licencia que prohíbe entregar

**Puntero enfermo por TERCERA vez consecutiva y es la misma avería de p969/p970.** `rotation.json`
marcaba `next: 4` (media), pero el remoto desmiente el puntero: `media-kb` tenía **dos** pases de
hoy (pass 64 a las 06:53, pass 65 a las 08:00), `retail-kb` uno (pass 9, 08:59) y `travel-kb` uno
(14ª pasada, 09:58). Reconstrucción: healthcare avanzó el puntero a 4 a las 05:38 y **las cuatro
ejecuciones siguientes hicieron su industria, pushearon su KB y murieron antes del paso 5**. Las
ejecuciones **sí** avanzan por la rotación (4→5→6); lo que no persiste es el puntero. Se aplicó el
precedente: procesar el industry **realmente** siguiente —technology, índice 7, último pase
2026-11-28 12:54, **22 h de antigüedad**— y avanzar a 8 (education) **en el mismo turno que el push**.

**Plano nuevo por censo de vocabulario hecho ANTES de buscar:** 14 términos del plano del dato
(`OpenLineage`, `Marquez`, `OpenMetadata`, `Amundsen`, `Dagster`, `dbt`, `Airflow`, `data contract`,
`lineage`, `data quality`, `data mesh`, `feature store`, `Trino`, `Iceberg`) → **0 menciones en
6.672 líneas y 13 pases**. Primer pase cuyo sujeto es **el dato que el agente lee**, no el agente.

**El hallazgo del pase, y es de los más vendibles que ha producido esta KB:** los **cinco agentes
texto-a-SQL más estrellados del mundo suman 101.771 ★ y ninguno tiene licencia permisiva lisa.**
`OtterMind/Chat2DB` (28.377 ★) usa una Apache-2.0 **modificada** que permite uso interno y
self-host y **prohíbe sin autorización escrita**: *External Product or Service*, *Managed
Delivery*, *Embedded Product Use*, white-label, OEM y **distribución en forma de objeto a un
tercero independiente**. Esas cuatro prohibiciones **son la descripción literal del modelo de un
estudio de servicios**: el permiso que concede es exactamente el que a Globant no le sirve.
`dataease/SQLBot` (7.221 ★) prohíbe quitar el logo de su consola —veta el white-label— y hace que
el contribuidor acepte que *el productor puede endurecer la licencia después*.

**La puerta de escape que la licencia promete y no existe:** el `LICENSE` de Chat2DB dice que las
releases anteriores a 5.3.0 "incluida la 0.3.7" siguen bajo Apache-2.0. El tag más antiguo que
existe es **`v5.3.0`**; `v0.3.7` → **404**; y `OtterMind`, `codePhiliaX` y `chat2db` son
**redirecciones del mismo HEAD (`96428d5`)**. El artefacto Apache-2.0 sí existe, en **otro repo**:
`alibaba/Chat2DB` (HEAD `9b5969a`), tag `v1.0.1`, Apache-2.0 íntegra de 11.357 B.

**La única MIT limpia del tramo alto está archivada:** `vanna-ai/vanna`, **23.781 ★, MIT,
ARCHIVADO** el 2026-02-02. El agente adoptable más popular del plano está muerto; el único vivo,
permisivo y entregable del tramo alto es `eosphoros-ai/DB-GPT` (20.342 ★, MIT, push 2026-11-29).

**Agentes adoptables verificados (licencia leída por bytes):** DB-GPT 20.342 ★ MIT ·
`bytebase/dbhub` 4.021 ★ MIT · `agno-agi/dash` 2.279 ★ Apache-2.0 (**5 meses sin push**) ·
`Datus-ai/Datus-agent` 1.952 ★ Apache-2.0 11.470 B · `AltimateAI/altimate-code` 824 ★ MIT ·
`dbt-labs/dbt-mcp` 626 ★ Apache-2.0 (**el único MCP oficial de un fabricante** del plano) ·
`runekaagaard/mcp-alchemy` 420 ★ MPL-2.0 · `Astoriel/dbt-doctor` 102 ★ MIT ·
`knaisoma/data-olympus` 31 ★ Apache-2.0.

**Recuentos de la capa agéntica (línea base falsable):** `data lineage LLM stars:>=5` = **6** ·
`data quality agent LLM stars:>=5` = **10** · `data engineering agent LLM stars:>=10` = **11** ·
`data catalog agent stars:>=10` = **13** · `text to SQL agent stars:>=100` = **20** ·
`data governance mcp server` = **37** · `lineage mcp server` = **93** · `dbt MCP server` = **125** ·
`data catalog MCP server` = **136** · `datahub mcp` = **171** · `openlineage mcp` = **9**.

**Concentración regional del tramo:** el texto-a-SQL es **abrumadoramente de autoría APAC**
(Chat2DB y SQLBot/FIT2CLOUD de China, WrenAI/Canner de Taiwán, DB-GPT/eosphoros-ai de China,
`jeecgboot/jimureport` 8.646 ★ GPL-3.0) y es **justo el tramo con las licencias menos entregables**.

## 2026-11-28 — pase 13 (12:39 UTC): el plano de la **accesibilidad digital**

**Primer pase desde el 2026-11-23** (los pases 6–12 fueron todos de ese día). Esta KB era la **más
vieja de las doce** al empezar: `technology-kb` llevaba 5 días sin tocar y `education-kb` 5 también,
contra `travel-kb` actualizada **44 minutos antes** de este pase. Sondeo de frescura hecho primero,
con **una** llamada.

**Plano nuevo, elegido por sondeo de vocabulario acotado sobre la KB antes de buscar en la web:**
15 términos de accesibilidad → **0 menciones en 6.058 líneas y 12 pases**.

**El tier de agentes de accesibilidad existe y está partido en dos mitades limpias:**

| Novedad de este pase | Repo | Licencia | ★ | Default branch | Nota |
|---|---|---|---|---|---|
| **Testaro v78.9.0** — 1.300 pruebas de 12 motores | `jrpool/testaro` | **MIT** (© CVS Health) | n/d | `main` **2026-11-28** | Commit **el día del pase**. La API de búsqueda lo declara inexistente (422). |
| **Testilo v52.1.21** — prepara jobs y procesa reportes de Testaro | `jrpool/testilo` | **MIT** (© CVS Health) | 2 | `main` 2026-08-30 | Mismo dueño que Testaro y **sí** está indexado: el control del falso negativo. |
| **accessibility-skills v1.2.0** — skills a11y para Claude Code | `zivtech/accessibility-skills` | GPL-3.0 | 16 | `main` 2026-11-27 | Redacta ACR en formato OpenACR. No afirma conformidad. |
| **ally** — orquestador de 4 motores + teclado | `Andersseen/ally` | Apache-2.0 | 0 | `main` 2026-09-12 | Normaliza, deduplica y puntúa. 0★ y la arquitectura correcta. |
| **508-Agent** — remediación de PDF/DOCX/PPTX | `Maximilian741/508-Agent` | MIT | 1 | `main` 2026-09-21 | Aprobación humana por fix. |
| **4 agentes más, todos sin archivo de licencia** | `ksmuvva/AAA_Accessiblity_Agent-`, `Raze-Systems/wcag-ai-skill`, `loki2002-tech/ai-accessibility-agent`, `AP24110011695/WCAG-Accessibility-Auditor` | **ninguna** (13 grafías) | 0–2 | 2026-05 a 2026-11 | El tier más nuevo del plano es el no adoptable. |

**Lo que este pase mide y contradice la expectativa:** el plano con **más presión legal y más
litigio de todos los que midió esta familia de KBs** (≈3.117 demandas web federales en 2025, +27%;
5.006 presentaciones Title III en el **primer semestre de 2026**; proyección UsableNet ≈6.176 para
2026 contando tribunales estatales) **no produjo herramienta abierta nueva**. Los motores maduros
—axe-core, pa11y, Lighthouse— **son todos anteriores a los plazos**. Detalle y la ley revisada en
`intel/trends.md`, tendencias 39–44.

## 2026-11-23 — pase 12 (20:49 UTC): el plano de la **comprensión del código legado**

**Séptimo pase del día.** El pase 11 barrió las 251 URLs de la KB y no encontró nada que
reescribir. Este pase no re-mide eso: mide **el plano que esta KB nunca miró — el código que el
cliente no escribió este siglo**. Búsqueda previa en el repo: `COBOL`, `mainframe`,
`modernization`, `knowledge graph`, `tree-sitter`, `joern` → **cero menciones en los 9 archivos**.

**El hallazgo es una asimetría, y es de dos órdenes de magnitud:**

| Lo que se busca | Repo más grande | Estrellas |
|---|---|---|
| **Entender** el código legado | `Graphify-Labs/graphify` (Apache-2.0) | **152 472** |
| **Migrar** el COBOL | `Azure-Samples/Legacy-Modernization-Agents` (MIT) | **234** |

**651x.** Y el mercado va para el lado chico: modernización de aplicaciones **USD 27 460 M en
2026** (Mordor), con **mainframe y mid-range = 43,64%** de esa cifra.

### Agentes nuevos del plano: 6 filas, y ninguna llega a 250★ — eso *es* el dato

| Agente | Licencia | ★ | Nota |
|---|---|---|---|
| [Azure-Samples/Legacy-Modernization-Agents](https://github.com/Azure-Samples/Legacy-Modernization-Agents) | MIT | 234 | COBOL→Java/C# multiagente. **El más grande del plano, y es un sample de vendor.** |
| [aws-samples/sample-ai-modernization-flow](https://github.com/aws-samples/sample-ai-modernization-flow) | **MIT-0** | 15 | MIT sin atribución: la licencia más permisiva medida en esta KB. |
| [mitkox/prime-rl-dotnet-legacy-modernization](https://github.com/mitkox/prime-rl-dotnet-legacy-modernization) | Apache-2.0 | 8 | RL sobre .NET legacy. |
| [rh-ai-quickstart/agent-mesh-for-sw-modernization](https://github.com/rh-ai-quickstart/agent-mesh-for-sw-modernization) | MIT | 2 | Red Hat, activo hoy. |
| [redhat-ai-americas/agent-mesh-code-understanding](https://github.com/redhat-ai-americas/agent-mesh-code-understanding) | MIT | 1 | |
| [fabioalvesalmeida/cobol-modernization-agents](https://github.com/fabioalvesalmeida/cobol-modernization-agents) | Apache-2.0 | **0** | **El diseño correcto del plano** —cada regla de negocio citada a sus líneas fuente, revisión humana, equivalencia de comportamiento— con **0★ y un mes de vida**. |

**Tres hyperscalers publicaron cada uno su sample y ninguno creció.** `Legacy-Modernization-Agents`
devuelve **151 repos** con ese nombre: el mayor tiene 234★, el segundo **21★**, y **6 de los 20
primeros tienen 0★**. **No es una categoría con competidores: es un sample con 150 copias.**

### El dato que ordena el plano, y es de fuente primaria

**Legacy-Bench** ([Factory-AI/legacy-bench](https://github.com/Factory-AI/legacy-bench),
Apache-2.0, **21★**) — el benchmark que define el plano tiene 21 estrellas. Leído del README del
repo, no de prensa:

- Composición: **COBOL 46%**, Java 7 32%, BASIC 6%, C89 5%, Fortran 5%, Assembly 5%.
- **16,9%–42,5%** de pass rate en 12 combinaciones modelo-agente. **Los mismos modelos superan
  70% en SWE-bench Verified y Terminal-Bench 2.**
- **Arreglar bugs ≈ 2x implementar ≈ 2x migrar.** **Migrar es la peor categoría de las tres** — y
  es exactamente lo que el mercado de USD 27 460 M está comprando.
- **En el 97% de los fallos, el agente cree que resolvió la tarea.**
- De las 44 tareas que ningún modelo resuelve, **31 son COBOL**: *"los bugs de COBOL son
  silenciosos — una salida incorrecta se ve correcta"*.

⚠️ **Conflicto declarado y no resuelto:** `docs.factory.ai` **no resuelve desde este entorno**
(fuera de la política de red de la sesión), así que la tabla por modelo —Droid+Opus 4.6 34,6%,
Claude Code+Opus 4.6 33%, Droid+GLM-5 32,2% según los docs; Gemini-3.1-Pro 38,7% según el blog—
**queda registrada como cifras en conflicto de segunda mano.** El rango 16,9–42,5% y el 97% **sí**
salen del README del repo. Sólo **10 de cientos de tareas** son públicas: el benchmark es
parcialmente abierto.

### Cuatro trampas de licencia nuevas, y **dos son de familias que esta KB nunca había visto**

- **`squid-protocol/gitgalaxy` (67★) — PolyForm Noncommercial License 1.0.0. No es open source.**
  Y duele porque **es el único repo medido que une los dos planos**: convierte cualquier repo en
  conocimiento (59 lenguajes, sin build ni compilador) **y sobre eso construye un traductor
  CICS→Java que prueba cada programa portado contra el original**. Es la pieza mejor diseñada del
  plano y **una consultora no la puede usar**. La API dice `NOASSERTION`: ningún badge avisa.
- **`AxiomCodeAI/axiomcodegraph` (786★) — Functional Source License 1.1 (Apache 2.0 Future
  License).** Prohíbe el *Competing Use* y recién a los dos años se convierte en Apache-2.0.
  **Familia de licencia nueva para esta KB** (sexta variante de trampa). API: `NOASSERTION`.
- **`scabench-org/hound` (838★) — la trampa inversa, y es nueva en el mundo: el `LICENSE.txt`
  anuncia restricciones que después no escribe.** Línea 3: *"licensed under the Apache License,
  Version 2.0, **with additional terms outlined below regarding commercial use**. By using this
  software, you agree to these terms."* **Esos términos no existen en el archivo.** Las 11 186
  bytes son Apache-2.0 canónica más el apéndice estándar; la palabra *commercial* aparece **dos
  veces**: en ese encabezado y en el boilerplate de limitación de responsabilidad (línea 169).
  **No se declara Apache-2.0 ni restringido: se declara irresoluble desde el archivo y se pregunta
  al autor.**
- **`harshkedia177/axon` (821★) — sin archivo de licencia en ninguna ubicación estándar, en
  `main` ni en `master`.** 821★ y legalmente inutilizable por omisión.

**Más un cadáver con etiqueta de vivo:** `NeuralInverse/neuralinverse` (220★, Apache-2.0,
`pushed_at` 2026-10-19 — **no archivado**) abre su README con *"Development of Neural Inverse OSS
has stopped"*, y aclara que **Build y Govern son productos comerciales que no se construyen con
este código**. **`archived: false` no significa vivo.**

### Dos colisiones de keyword que un pipeline compilaría como hallazgos

- **`platinum-hill/cobolt` (228★)** aparece en `cobol llm stars:>=10`. **No tiene nada que ver con
  COBOL**: es una app de escritorio de LLM local con MCP. El nombre es un juego con *cobalt*.
- **`sentrux/sentrux` (3 344★)** aparece en `cobol stars:>=500` y es un sensor de calidad de
  código con MCP.

**Y el aviso de método más útil del pase: ordenar `cobol` por estrellas devuelve novedades y
cursos, no herramientas.** Los cinco repos con `cobol` y ≥500★ son: un curso
([cobol-programming-course](https://github.com/openmainframeproject/cobol-programming-course),
3 673★, **CC-BY-4.0 — licencia de contenido, no de software**), **un servidor de Minecraft escrito
en COBOL** ([meyfa/CobolCraft](https://github.com/meyfa/CobolCraft), 706★ MIT), un framework web en
COBOL ([azac/cobol-on-wheelchair](https://github.com/azac/cobol-on-wheelchair), 1 033★ MIT, sin
push desde 2024-08-10), un wrapper de Node dormido desde 2025-02-13
([IonicaBizau/node-cobol](https://github.com/IonicaBizau/node-cobol), 727★) y la colisión
`sentrux`. **Cero herramientas de modernización en el top-5 por estrellas.**

### Verificación de este pase

**43 repos nuevos, 43 vivos por `git ls-remote`** (control corrido: slug falso → `ec=128`), cada
licencia **leída del archivo** en `main` **y** `master`, y **cuando el repo trae tres archivos de
licencia, los tres**. `arxiv.org` y `docs.factory.ai` **no resuelven en este entorno** y lo que
venía de ahí queda marcado como no verificado.

---
# 📈 Agentes trending — Technology

> **Archivo APPEND-ONLY.** Cada ciclo agrega una sección fechada arriba y conserva la historia
> debajo. Reescribir el archivo destruye la tendencia que el archivo existe para registrar.
> Este archivo sigue **agentes y skills**. Para infraestructura ver `repos/trending.md`.
> **Hasta hoy los dos archivos eran byte-por-byte idénticos en el remoto; desde este ciclo son distintos.**

## 2026-11-23 — pase 11 *(sexto pase del día; pases 6-10 a las 14:58, 15:56, 16:57, 17:58 y 18:53 UTC)*

### Hallazgo del pase: **el plano del "durante" no estaba vacío — la consulta estaba mal**

El pase 10 cerró con una afirmación fuerte y la sostuvo con una sola consulta:
`agent egress firewall in:name,description stars:>=200` → **1**, y de ahí
*"cero producto agentic"* para la decisión durante la ejecución. **Este pase ensanchó el término
y la conclusión se cae.**

| Consulta (`search/repositories`, 2026-11-23, pase 11) | Total | El más grande |
|-------------------------------------------------------|-------|---------------|
| `agent firewall in:name,description stars:>=200` | **11** | `hardenrun/aif` **1 963★** — *licencia propietaria* |
| `agent runtime policy in:name,description stars:>=100` | **13** | `FailproofAI/failproofai` **10 135★** — *MIT + Commons Clause* |
| `agent guardrails in:name,description stars:>=300` | **16** | `NVIDIA-NeMo/Guardrails` 7 559★ (Apache-2.0) |
| `agent kill switch in:name,description stars:>=100` | **4** | `Justin0504/Aegis` **524★** (MIT) |
| `skill evaluation in:name,description stars:>=500` | **17** | `Tencent/AI-Infra-Guard` **7 622★** (Apache-2.0) |
| `eval driven in:name,description stars:>=200` | **3** | `tripleyak/SkillForge` 919★ (MIT) |
| `tool call intercept in:name,description stars:>=100` | **2** | ninguno del vertical (uno es Android, GPL-3.0) |
| `agent permission policy in:name,description stars:>=500` | **0** | **cero, igual que en el pase 10** |

**Dos lecturas, y la segunda es la que decide un engagement.**

**1) La categoría existe y es recién nacida.** De los diez repos del plano que este pase verificó
uno por uno, **nueve fueron creados en 2026** y el restante (`Tencent/AI-Infra-Guard`) en diciembre
de 2024. No había nada que encontrar en el pase 6 porque **no existía**; en el pase 10 ya existía y
el término `egress` lo escondió. **La corrección es de método: en una categoría que se está
nombrando sola, el sustantivo angosto da falsos ceros.**

**2) El filtro que importa es la licencia, y se come los dos primeros puestos.**

| Repo | Stars | Licencia **leída del archivo** | ¿Usable por Globant? |
|------|-------|-------------------------------|----------------------|
| [hardenrun/aif](https://github.com/hardenrun/aif) | 1 963 | **AIF Beta License Agreement** (7 872B, VizopsAI Inc) | ❌ **No.** Binario, revocable, prohíbe servicio gestionado y producto competidor, **recall remoto de versiones** |
| [FailproofAI/failproofai](https://github.com/FailproofAI/failproofai) | 10 135 | **MIT + Commons Clause v1.0** (1 988B) | ❌ **No.** "Sell" incluye *fees for hosting or **consulting/support services*** |
| [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) | 1 122 | Apache-2.0 (11 358B) | ✅ Sí |
| [denoland/clawpatrol](https://github.com/denoland/clawpatrol) | 1 097 | MIT (1 066B, © Deno Land Inc) | ✅ Sí |
| [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | 1 020 | Apache-2.0 (11 345B) | ✅ Sí *(ya listado, pase 10)* |
| [provos/ironcurtain](https://github.com/provos/ironcurtain) | 684 | Apache-2.0 (11 342B) | ✅ Sí |
| [secureagentics/Adrian](https://github.com/secureagentics/Adrian) | 598 | Apache-2.0 (11 358B) | ✅ Sí |
| [Justin0504/Aegis](https://github.com/Justin0504/Aegis) | 524 | MIT (1 066B) | ✅ Sí |
| [openguardrails/openguardrails](https://github.com/openguardrails/openguardrails) | 372 | Apache-2.0 (11 357B) | ⚠️ Sí, **pero su API de modelo todavía no es pública** |

**El techo usable del plano es 1 122★.** Comparado con los 27 414★ del escáner que decide *antes*
(`NVIDIA/SkillSpector`), la asimetría es de **24x**. La tendencia 30 no se cae: **se vuelve
cuantitativa, y queda reescrita como tendencia 33 en `intel/trends.md`.**

### Y el segundo plano que este pase encontró poblado: **la compuerta de evaluación**

`skill evaluation stars:>=500` devuelve **17** repos, con nombres grandes y permisivos:
**`Tencent/AI-Infra-Guard` (7 622★, Apache-2.0, APAC)**, **`google/agents-cli` (6 397★,
Apache-2.0)** y **`NVIDIA/SkillEvaluator` (4 448★, Apache-2.0)** — este último con **500+ reglas
estáticas que corren sin API key** y, el dato que lo separa de un linter, **mide el efecto de una
skill comparando corridas con y sin ella.**

**Pero `eval driven stars:>=200` devuelve 3.** Hay herramientas de evaluación y **no hay
herramientas del *método***, justo cuando Gartner (2026-11-18) predice que el *eval-driven
development* pasa de **menos del 20% de los equipos en 2026 al 70% en 2028**. Es la brecha más
accionable que midió este pase: la demanda tiene fecha y el tooling del proceso no existe.

### Cambios de estado medidos este pase *(no son altas: son correcciones)*

| Repo | Lo que decía esta KB | Lo que dice la API hoy |
|------|---------------------|------------------------|
| [tensorzero/tensorzero](https://github.com/tensorzero/tensorzero) | *"5 meses sin push. La propuesta más ambiciosa de la capa y la más quieta"* — 11 697★ | **`archived: true`.** Ya no está quieta: **está cerrada.** Último push 2026-06-11 |
| [Moep90/agent-toolkit-for-kapitan](https://github.com/Moep90/agent-toolkit-for-kapitan) | *"✅ vivo, 0★ hoy, push 2026-10-07"* | **`archived: true`.** Un repo de **0★** que la prensa técnica usó para rellenar la categoría, y ahora también archivado: **segunda confirmación de la tendencia 12** |

### Barrido de verificación completo — el primero de esta KB

**251 URLs de repo extraídas de los 9 archivos y verificadas una por una con `git ls-remote`:
las 251 vivas, cero 404.** Además, metadata fresca (`search/repositories`) para 245 de esas 251 —
**los 6 restantes son los falsos negativos ya documentados** (`All-Hands-AI/OpenHands`,
`block/goose`, `CycloneDX/cdxgen`, `dynatrace-oss/dtctl`, `invariantlabs-ai/mcp-scan`,
`mrgeoffrich/mini-infra`): octava confirmación del patrón, y **ahora se sabe que afecta a 6 repos
de 251, o sea 2,4%** — una tasa, no una anécdota.

De las 47 filas previas de `agents/top.md`: **47 vivas, 47 licencias coincidentes con el archivo
leído, deriva máxima de estrellas +286 en ~1 hora** (`morluto/rea`). **Nada que reescribir, y eso
también es un resultado:** la tabla del pase 10 aguantó la verificación independiente del pase 11.

## 2026-11-23 — pase 10 *(quinto pase del día; pase 6 a las 14:58 UTC, pase 7 a las 15:56, pase 8 a las 16:57, pase 9 a las 17:58)*

### Hallazgo del pase: **el plano de ejecución está torcido, y se puede contar**

El pase 6 abrió la sección 🔒 de `repos/foundations.md` con 4 capas y 12 repos, y cerró con la
frase correcta: *"identidad no es autorización"*. **Este pase midió el tamaño de esa brecha.**

| Consulta (`search/repositories`, 2026-11-23) | Total | Lectura |
|----------------------------------------------|-------|---------|
| `agent sandbox in:name,description stars:>=500` | **75** | Cuatro repos sobre 4 500★, **todos Apache-2.0**, **dos creados en 2026** |
| `sandbox microvm in:name,description stars:>=300` | **3** | El aislamiento a nivel hipervisor sigue siendo nicho |
| `agent permission policy in:name,description stars:>=500` | **0** | **Cero** |
| `agent egress firewall in:name,description stars:>=200` | **1** | `pipelab-org/pipelock`, 1 020★ |
| `agent audit log in:name,description stars:>=500` | **5** | Uno relevante y **sin push hace 4,5 meses** (`OrgKernel`) |
| `mcp security in:name,description stars:>=2000` | **6** | **2 de 6 archivados** |

**La forma de la brecha:** sobran *jaulas* (dónde corre el código), y en 2026 apareció una capa
que no existía en el pase 6 —el *escáner del artefacto*, y es la más grande de todo el plano:
**`NVIDIA/SkillSpector`, 27 409★, Apache-2.0**—. **Falta exactamente lo del medio: quién decide,
en el momento de la llamada, si este agente, actuando de parte de este usuario, puede hacer esta
cosa.** Para eso hay primitivos genéricos buenos (OPA 12 508★, OpenFGA 6 184★, Cedar 1 892★,
SPIRE 2 633★) y **cero producto agentic**.

**Esto no repite la tendencia 23 ("la infraestructura es pasiva, nada decide") ni la corrige como
hizo el pase 9: la refina.** Acá *sí* hay cosas que deciden —el escáner decide **una vez, antes**
de instalar; la jaula **no decide nada, contiene**— y lo que no existe es la decisión **durante**.
Es una tercera forma, y queda registrada como tendencia 30 en `intel/trends.md`.

### Las 6 filas nuevas de `agents/top.md` (las que deciden o actúan)

| Nombre | Repo | Licencia (del archivo) | Stars | Creado | Push |
|--------|------|------------------------|-------|--------|------|
| SkillSpector | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0 (10 782B) | **27409** | 2026-03-21 | 2026-11-22 |
| omnigent | [omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent) | Apache-2.0 (10 173B) | **11507** | 2026-06-11 | 2026-11-23 |
| sandcastle | [mattpocock/sandcastle](https://github.com/mattpocock/sandcastle) | MIT (1 068B) | **9247** | 2026-03-17 | 2026-11-18 |
| agent-governance-toolkit | [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit) | **MIT** (1 074B) | **6598** | 2026-03-02 | 2026-11-23 |
| agent-scan | [snyk/agent-scan](https://github.com/snyk/agent-scan) | Apache-2.0 (11 347B) | **3276** | 2025-04-07 | 2026-11-23 |
| pipelock | [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | Apache-2.0 (11 345B) | **1020** | 2026-02-08 | 2026-11-23 |

**Las 23 piezas de infraestructura del pase —jaulas, gateways, motores de autorización,
identidad— están en [`repos/foundations.md`](../repos/foundations.md) §🔒 y en
[`repos/trending.md`](../repos/trending.md), no acá.** Llamarlas agentes sería repetir el error
que este archivo documenta desde el pase 6.

### Lo que confirma el afuera

Los digests semanales de GitHub Trending de este mes titulan, en tres semanas seguidas:
*"Agents Grow Memory, Workspaces, and **Safety Boundaries**"* (07-nov),
*"Agents Move into Workspaces, Browsers, and **Security Checks**"* (11-nov) y
*"Popular repos are turning agents into **handoff-ready workflows**"* (18-nov).
**El límite de ejecución es el tema de la ventana, no una hipótesis de esta KB.** Y el repo que
el digest del 11–18 destaca con **+4 847 estrellas en la semana**, `anthropics/skills`
(199 381★), **no tiene archivo de licencia** — ver trampas.

### Cero muertes entre las filas existentes

Las 41 filas publicadas siguen vivas. `Aider-AI/aider` sigue sin push desde **2026-05-22** (6
meses) y `anthropics/claude-code-security-review` desde **2026-02-11** (9 meses): **se mantienen
listadas con la fecha a la vista**, que es lo que corresponde, no se borran.

---

## 2026-11-23 — pase 9 *(cuarto pase del día; pase 6 a las 14:58 UTC, pase 7 a las 15:56 UTC, pase 8 a las 16:57 UTC)*

### Hallazgo del pase: **el plano de entrega SÍ tiene agentes, y eso corrige la conclusión de los dos pases anteriores**

Los pases 7 (costo) y 8 (contexto) cerraron con la misma frase: *la infraestructura es pasiva —
comprime, parsea, indexa, cobra— y **nada decide**.* El pase 8 la elevó a tendencia 23. **Este pase
midió el cuarto plano —entrega: del diff del agente al release— y ahí la frase es falsa.**

| Consulta | Resultado | Lectura |
|----------|-----------|---------|
| `agent in:description CI reliability stars:>=500` | **1** | `Tracer-Cloud/opensre` — **14 719★, Apache-2.0, push de hoy** |
| `sre agent in:name,description stars:>=1000` | **4, uno relevante** | `HolmesGPT/holmesgpt` — 3 965★, Apache-2.0, **CNCF Sandbox** |
| `code review agent in:name,description stars:>=3000` | **9** | entre ellos `alibaba/open-code-review` (**55 640★**) y `pbakaus/impeccable` (**115 489★**) |
| `mutation testing agent stars:>=500` | **0** | la **única** sub-capa del plano que sí está vacía |

**Dos agentes reales, de 14.7k y 3.9k★, cuyo trabajo es la confiabilidad del pipeline y la
investigación de incidentes.** La tendencia 23 no se repite: **se corrige** (ver `intel/trends.md`).
Y la corrección tiene valor propio como lección de método: **"los tres planos que medí están
vacíos" habría sido una generalización de dos casos, publicada como ley.**

### Cuatro agentes grandes que la KB no tenía — tercer pase consecutivo con el mismo modo de falla

| Repo | Stars | Licencia (archivo leído) | Qué es |
|------|-------|--------------------------|--------|
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | **115 489** | Apache-2.0 (10 767B) | Vocabulario de diseño y skills de revisión para coding agents. *"Catch AI slop before it ships."* Rust |
| [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | **55 640** | Apache-2.0 (11 357B) | Code review **híbrido: pipelines determinísticos + agente LLM**, ruleset propio (NPE, thread-safety, XSS, SQLi), Go, de Alibaba |
| [The-PR-Agent/pr-agent](https://github.com/The-PR-Agent/pr-agent) | **16 593** | **MIT** (1070B) | El revisor de PRs original, ahora fuera del vendor |
| [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | **14 719** | Apache-2.0 (10 933B) | *"The open-source agent for CI/CD reliability"* |

**Van tres pases seguidos en que el mayor productor de ausencias de esta KB no es la falta de
búsqueda: es el filtro de categoría.** Pase 6: `hermes-agent` (265k★) invisible porque no es un
*coding* agent. Pase 8: seis repos de >70k★ invisibles porque son de *contexto*. Pase 9:
`impeccable` (115k★) y `open-code-review` (55k★) invisibles porque son de *revisión y entrega*.
**La consulta "top open source AI agents" devuelve el mismo top-20 todas las veces; el vertical es
mucho más ancho que ese top-20 y las piezas que faltan son justamente las que diferencian una
propuesta.**

### PR-Agent: el primer contraejemplo medido de la tendencia 8

La tendencia 8 de esta KB dice que *"la mitad del vertical no es open source y se lista como si lo
fuera"*, y nueve pases la confirmaron en una sola dirección: proyectos que se cierran. **PR-Agent
va al revés y está documentado tag por tag:**

| Versión | Licencia leída del archivo |
|---------|----------------------------|
| `v0.30`, `v0.35.0` | **AGPL-3.0** |
| `v0.36.0` – `v0.39.0` | **Apache-2.0** |
| `v0.40.0` – `v0.50.0`, `main` | **MIT** (© 2026 The PR Agent) |

Tres slugs comparten el mismo HEAD (`48edc526…`): `Codium-ai/pr-agent` → `qodo-ai/pr-agent` →
**`The-PR-Agent/pr-agent`**. La descripción del repo marca la separación explícitamente:
*"The Original Open-Source PR Reviewer. **This project is not the Qodo free tier.**"*
**Un proyecto salió del vendor y se volvió más permisivo, no menos.** Se registra con la misma
exigencia de evidencia que se usa para los cierres.

### Lo que NO se encontró, dicho explícitamente

- **No hay agente de mutation testing.** `mutation testing agent stars:>=500` → **0**. La técnica
  que responde "¿este test detectaría un bug?" existe, es permisiva y está viva en cinco lenguajes,
  **y la decisión de qué mutar sigue siendo manual.** Es el hueco de IP más limpio del plano.
- **No hay agente que decida desplegar.** `release agent stars:>=1000` devuelve 7 resultados y
  **ninguno es del dominio**: awesome-lists, un panel de ops chino, un repo político.
  `test generation agent stars:>=1000` devuelve **1, y es de CAD**. **El falso positivo por
  colisión de keyword es tan peligroso como el falso cero**, y es nuevo en el registro de método
  de esta KB: hasta ahora sólo se habían anotado ceros.
- **Nada en español, sexto pase consecutivo.** `entrega continua agente`, `pruebas automaticas IA`,
  `agente despliegue`, `cadena de suministro software`, `SBOM español` → **0, 0, 0, 0, 0**, el
  último con piso de **5★**.

### Tres piezas medidas que NO son agentes y dónde quedaron

`backnotprop/plannotator` (14 626★) y `modem-dev/hunk` (9 880★) **son consolas humanas**: una para
supervisar flotas, la otra para leer diffs en terminal. Se listan en `agents/top.md` **etiquetadas
como lo que son**, porque esta KB sostiene desde el pase 4 que sin superficie de human-in-the-loop
no hay producción, y hasta hoy esa superficie no tenía piezas medidas.
`chainloop-dev/chainloop` (616★) **es infraestructura** y vive en `repos/foundations.md` → 🚚.

### Sin re-medición de las 32 filas del pase 6 — con el mismo control de daños

A un día de distancia una re-medición completa produce ruido, no serie. **Se controlaron los
cuatro agregados nuevos y los dos más grandes del archivo:** `rea`, `openclaw`, `impeccable`,
`open-code-review`, `pr-agent` y `opensre` — **seis de seis vivos, sin archivar, licencia leída del
archivo, push de hoy salvo `hunk` (ayer).** Las 32 filas del pase 6 siguen publicadas con la fecha
de su medición, que es 2026-11-23 a las 14:58 UTC.

## 2026-11-23 — pase 8 *(tercer pase del día; pase 6 a las 14:58 UTC, pase 7 a las 15:56 UTC)*

### Hallazgo del pase: **el plano de contexto no tiene agente, y es medible**

El pase 8 midió **cómo entra el material del cliente** al agente: parsers de documento, OCR,
crawlers, pipelines de RAG y evaluación de recuperación. **30 repos, 1 216 377★ combinadas, cero
listados en esta KB antes de hoy** — la ausencia más grande de su historia. Viven en
[`repos/foundations.md`](../repos/foundations.md), sección 📥, porque **son infraestructura, no
agentes**. Y eso es exactamente el hallazgo:

| Búsqueda | Resultado | Lectura |
|----------|-----------|---------|
| `document ingestion agent stars:>=1000` | **0** | **Todo el plano es pasivo.** Parsea, chunkea, indexa, mide. **Nada decide qué ingerir, qué re-parsear cuando el parser mejora, ni qué documento quedó mal extraído y hay que reprocesar** |
| Agente que elija parser según el documento | **ninguno con tracción** | Las comparaciones de 2026 coinciden en que **ningún parser gana en todo** (docling en tablas, marker en matemática y figuras, MinerU en papers). Elegir por documento es una decisión que hoy toma una persona a mano |
| Agente que detecte degradación de recuperación | **ninguno con tracción** | `ragas` y `mteb` dan la métrica; **nadie la vigila en el tiempo y actúa** |

**Las tres son la misma brecha y es la misma forma que el pase 7 encontró en costo** (nada decide
"esta tarea no vale lo que cuesta"). Dos planos consecutivos, medidos de forma independiente,
devuelven la misma respuesta: **la infraestructura abierta es rica y pasiva; el agente que decide
sobre ella no existe.** Ahí es donde una consultora construye IP y no commodity. La receta 13 de
[`compose/patterns.md`](../compose/patterns.md) la implementa con piezas permisivas.

### Cero filas nuevas en `agents/top.md`, dicho explícitamente

**No se agregaron agentes este pase, porque no se encontró ninguno en este eje.** Las 32 filas
siguen siendo 32. Padear la tabla con librerías de parsing disfrazadas de agentes sería mentir
sobre la forma del ecosistema, que es justamente el hallazgo.

### Sin re-medición completa — con control de daños

Las 32 filas se midieron a las **14:58 UTC de hoy** (pase 6). Volver a medirlas en el mismo día
produce ruido, no serie, igual que decidió el pase 7. **Pero sí se hizo un control de los 5 repos
más grandes** para descartar una muerte o un archivado silencioso:

| Repo | Stars (pase 6) | Stars (ahora) | Licencia | Archivado |
|------|----------------|---------------|----------|-----------|
| `morluto/rea` | 471850 | **475232** | MIT | no |
| `openclaw/openclaw` | 394941 | **395088** | MIT | no |
| `obra/superpowers` | 323012 | **324811** | MIT | no |
| `NousResearch/hermes-agent` | 265593 | **265607** | MIT | no |
| `stablyai/orca` | 134037 | **134179** | MIT | no |

**Cinco de cinco vivos, MIT, sin archivar y creciendo.** Próxima re-verificación completa: el pase
que siga a technology en la rotación.

### Dónde quedó cada cosa de este pase

- **Las 30 filas nuevas** → [`repos/foundations.md`](../repos/foundations.md), sección 📥 contexto.
- **La trampa de licencia de pesos** (`marker`/`surya`: Apache-2.0 en código, OpenRAIL-M con umbral
  de USD 5M en pesos) → `repos/foundations.md` y [`repos/trending.md`](../repos/trending.md).
- **El dato de embeddings de LATAM** (un modelo 3.º global y 49.º en portugués de Brasil) →
  [`intel/market.md`](../intel/market.md) → LATAM.
- **Las recetas 12 y 13** → [`compose/patterns.md`](../compose/patterns.md).

---

## 2026-11-23 — pase 7 *(segundo pase del día; el pase 6 cerró a las 14:58 UTC)*

**Qué se midió:** el eje de **costo** aplicado a agentes y skills. El pase 6 cerró hace una hora
con las 32 filas de `agents/top.md` re-verificadas, así que este pase **no las vuelve a medir**:
mide la categoría que faltaba. Infraestructura de costo completa en `repos/trending.md`.

### Hallazgo del pase: el artefacto de costo con más estrellas del vertical es una *skill*

`JuliusBrussee/caveman` — **Apache-2.0, 122 344★, creado 2026-04-04, push 2026-11-23.**
Se instala con `npx skills add`, tiene plugin de Claude Code y extensión de Gemini CLI, y
declara soporte para **30+ agentes** (Claude Code, Codex, Gemini CLI, OpenCode, aider).
Su descripción es *"why use many token when few token do trick"*.

**Por qué entra en este archivo y no sólo en `repos/foundations.md`:** es la **tercera
confirmación de la tendencia 2** de esta KB —la metodología es el artefacto, no el modelo—
y la más fuerte hasta ahora. La serie que esta KB viene midiendo:

| Pase | Artefacto | Qué es | Stars |
|------|-----------|--------|-------|
| 5 | [obra/superpowers](https://github.com/obra/superpowers) | Framework de skills + metodología de SDLC | 324726 |
| 6 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | **Un solo prompt** empaquetado como plugin | 197323 |
| 7 | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | **Una skill que hace al agente hablar menos** | **122344** |

**Tres de los artefactos más estrellados del vertical no son agentes ni frameworks: son
instrucciones.** Y el del pase 7 agrega un dato nuevo al patrón: la instrucción no sólo cambia
*cómo trabaja* el agente, **cambia cuánto cuesta**. Para Globant esto baja a algo muy concreto:
la pieza de IP más chica que se puede entregar a un cliente —una skill— es también la que tiene
el ROI más fácil de medir, porque se mide en la factura del proveedor.

### Lo que caveman mide y lo que no — leerlo antes de prometerlo

Lo auto-reportado por el repo, con la honestidad que el propio repo tiene:

| Pieza | Resultado declarado | Calidad de la evidencia |
|-------|---------------------|-------------------------|
| Sesión completa (*read less* + *say less*) | **33.2% menos tokens de entrada** | 6 tareas sintéticas, 18 pares, **18/18 respuestas correctas**. Chico pero con control de calidad |
| Comprimir archivos sueltos | YAML 99.1%, CSV 98.9%, tests 98.9%, logs 98.5%, JSON 98.5% | Medición por archivo, no por sesión |
| **HTML** | **9.9% PEOR** a nivel de sesión | **El repo publica su propio contraejemplo.** Sin compresor de HTML todavía |
| *say less* vs `"Answer concisely."` | 4 119 vs 4 334 tokens de salida = **3%** | **El prompt gratis logra casi todo el efecto.** El repo lo dice |
| *auto* (elección de modelo) | **0.46×** el costo de Opus 5.5 en xhigh | Corrida interina de 85 tareas; tasa de resolución 43.7% vs 44.3%. **El repo declara que la brecha de calidad está sin resolver** |
| Terceros citados | Adobe Research 1.4–2.4× menos costo; Elastic 63.6% menos tokens de salida; JetBrains 8.5% menos salida **sin pérdida medible de calidad (p = 0.82)** | Tres organizaciones independientes. **Lo más vendible del plano** |

**Dos cosas que invalidan el ahorro y hay que decirlas en la propuesta:** (1) las reglas de
*say less* cuestan ~1 160 tokens de entrada, así que **si el cliente paga por request y no por
token —caso GitHub Copilot— el ahorro es cero**; (2) manda **telemetría anonimizada por
defecto** (`caveman telemetry off` / `DO_NOT_TRACK=1`), lo que en un engagement con datos de
cliente se revisa antes de instalar. El repo además vende *Caveman Cloud* y una app Mac:
**la skill es open source, el producto alrededor no.**

### Lo que NO se encontró, dicho explícitamente

| Búsqueda | Resultado | Lectura |
|----------|-----------|---------|
| Agente que optimice su propio costo de forma autónoma | **ninguno con tracción** | Todo lo medido es **pasivo**: comprime, cachea, enruta. Nada decide "esta tarea no vale lo que cuesta". **Es la brecha más interesante del plano y el lugar natural de un agente propio** |
| Skill de reducción de costo en español | **0** | Cuarto pase consecutivo con cero resultados en español en este vertical. Ver `intel/market.md` → LATAM, donde el dato de tokens lo hace peor |
| Tope de gasto duro como repo propio | 2★ y 7★ | `ytp101/kilovolt` (2★) y `llm0ai/llm0` (7★), ambos citados por la prensa técnica como si fueran categoría. **Cuarta confirmación de la tendencia 12** |

### Agentes del pase 6: sin re-medición en este pase

Las 32 filas de `agents/top.md` se verificaron a las 14:58 UTC de hoy. **Re-medirlas una hora
después produciría ruido, no serie.** Se registra la decisión para que la ausencia no se lea
como falta de cobertura. Próxima re-verificación: el pase que siga a technology en la rotación.

---

## 2026-11-23 — pase 6

**Qué se midió:** (a) las 28 filas de `agents/top.md` re-verificadas a 48h de distancia, (b) una
barrida de repos **creados en los últimos 90 días** con ≥5000★, y (c) una barrida de
**seguridad/sandbox/guardrails creados en los últimos 180 días** con ≥1000★ — eje nuevo de este
pase. Todo por `search/repositories`, licencias leídas del archivo.

### Hallazgo del pase: cuatro agentes grandes que la KB no tenía

**No es que sean nuevos. Es que el filtro de categoría los escondía.** Las búsquedas de
"coding agents" no devuelven agentes de propósito general ni skills, y así quedaron afuera
repos de seis cifras de estrellas.

| Nombre | Repo | Licencia (archivo) | Stars | Creado | Último push | Por qué importa |
|--------|------|--------------------|-------|--------|-------------|-----------------|
| hermes-agent | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | MIT (1069B) | **265593** | 2026-02-25 | 2026-11-23 | **Tercero del vertical por estrellas.** Agente de propósito general de Nous Research. Seis pases de esta KB sin listarlo. |
| ponytail | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT (1070B) | **197323** | 2026-06-12 | 2026-11-22 | "Hace que tu agente piense como el senior más vago de la sala." **Un solo prompt empaquetado como plugin/skill** para Claude Code, Codex y Cursor, con comandos `review` y `audit` y benchmarks en el repo. 197k★ para un prompt: **el artefacto que más estrellas junta en este vertical ya no es un framework, es una instrucción.** |
| orca | [stablyai/orca](https://github.com/stablyai/orca) | MIT (1069B) | **134037** | — | 2026-11-23 | **35 500★ en agosto (ciclo 4) → 134 037★ hoy: 3.8x en 3 meses, el crecimiento más violento que mide esta KB.** Flota de agentes con suscripción propia, cada uno en su git worktree, disparable desde Slack/Linear/GitHub. |
| paperclip | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | MIT (1068B, rama `master`) | **116192** | — | 2026-11-23 | Server Node + UI React que **orquesta un equipo de agentes para operar un negocio**. >2700 PRs mergeados, Postgres embebido, tests: es producto, no demo. |

### Eje nuevo: seguridad de agentes — primera medición

| Nombre | Repo | Licencia (archivo) | Stars | Creado | Último push | Lectura |
|--------|------|--------------------|-------|--------|-------------|---------|
| security-audit-skill | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | **MIT** (1077B) | **77382** | 2026-06-18 | **2026-09-14** | **El hallazgo más utilizable del pase.** Skill de auditoría de seguridad en **seis fases**: mapeo, caza con agentes aislados, **agentes separados que intentan refutar cada candidato**, salida legible por máquina, verificación de registros y reporte. Exige **sandbox impuesto por el SO antes de ejecutar código del target**. El README dice que fue el punto de partida del harness de descubrimiento de vulnerabilidades de Cloudflare. **Caveat honesto: sin push en ~2.3 meses y con 87 PRs abiertos.** Se adopta como *metodología* (la fase de refutación es el aporte real) más que como dependencia viva. |
| garak | [NVIDIA/garak](https://github.com/NVIDIA/garak) | Apache-2.0 | 10139 | — | 2026-11-18 | Escáner de vulnerabilidades de LLM. Vivo, corporativo, permisivo. |
| mcp-scanner | [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) | Apache-2.0 | 1127 | — | 2026-11-19 | **El único escáner MCP con tracción de cuatro cifras.** |
| toolhive | [stacklok/toolhive](https://github.com/stacklok/toolhive) | Apache-2.0 | 2353 | — | 2026-11-23 | Corre cada MCP server en contenedor aislado con política por request y secretos cifrados. |
| SPACE | [perplexityai/SPACE](https://github.com/perplexityai/SPACE) | Apache-2.0 | 2152 | — | 2026-11-23 | Sandboxes en **microVM Firecracker**: aislamiento a nivel hipervisor, no de contenedor. |

> **Modo de falla nuevo, y es el que más conviene recordar.** Buscando "escáner de seguridad MCP
> open source", la prensa técnica devuelve `mcplens` (**0★**), `mcpscan` (**0★**), `mcp-shield`
> (**0★ y sin archivo de licencia**) y `Abanoub-Rodolf/mcp-scan` (**1★**) presentados como
> herramientas establecidas. **No es una licencia que miente ni una estrella inflada: es un vacío
> de categoría que la prensa rellena con repos de cero estrellas.** En seguridad eso es peor que
> en cualquier otra categoría, porque el artefacto que uno adopta es precisamente el que debería
> estar auditado. Contramedida concreta: `ossf/scorecard` (Apache-2.0, 5861★) sobre cualquier repo
> que una búsqueda recomiende, antes de adoptarlo.

### Nuevas trampas de licencia medidas este pase

| Repo | Stars | Lo que dice el badge | Lo que dice el archivo |
|------|-------|----------------------|------------------------|
| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | **31195** | `NOASSERTION` | **Apache-2.0 *modificada*** (`LICENSE`, 3298B, leído completo). Bloquea **multi-tenant** (dos o más partes fuera de tu organización con workspaces separados, con o sin cobro) y **redistribución comercial**, y prohíbe quitar el logo de la CLI y de los reportes generados. **Pero el carve-in importa y es preciso: "usarlo para el trabajo de tu propia organización, incluido trabajo comercial y trabajo hecho para tus clientes" y los despliegues single-tenant operados por y para una organización SÍ están permitidos sin licencia comercial.** Traducción para Globant: **un despliegue single-tenant por cliente es viable; un SaaS multi-cliente operado por Globant, no.** Tercera variante del patrón Dify en esta familia de KBs. |
| [lexmount/moli](https://github.com/lexmount/moli) | 24339 | `Apache-2.0` | **Licencia DOBLE**: el repo trae `LICENSE-MIT` (1073B) **y** `LICENSE-APACHE` (11 356B). Es el patrón de Rust y es *más* permisivo que lo que el badge sugiere — el consumidor elige. Se registra porque es el primer caso en esta KB en que el badge **sub**declara y el archivo da más libertad, no menos. |

### Auditoría de 48h sobre las 28 filas del pase anterior

**Cero muertes, cero archivados nuevos, 28/28 vivas por `ls-remote`.** Movimiento relevante:

| Repo | 2026-11-21 | 2026-11-23 | Δ | Nota |
|------|-----------|-----------|---|------|
| [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | 25832 | **26293** | **+461** | **La mayor velocidad relativa del set (+1.8% en 48h).** Computer-use por árbol de accesibilidad. |
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 58583 | 58974 | +391 | |
| [usestrix/strix](https://github.com/usestrix/strix) | 76851 | 77205 | +354 | Pentesting agentic sigue siendo la categoría nueva que más tracciona. |
| [morluto/rea](https://github.com/morluto/rea) | 471850 | 475098 | +3248 | Sigue siendo #1 del vertical. |
| [ultraworkers/claw-code](https://github.com/ultraworkers/claw-code) | 194754 | **194730** | **−24** | **El único que perdió estrellas.** Consistente con lo que es: una pieza de museo, no una herramienta. |
| [Aider-AI/aider](https://github.com/Aider-AI/aider) | push 2026-05-22 | push **2026-05-22** | 0 días de movimiento | **Seis meses exactos dormido, confirmado en dos pases.** |
| [anthropics/claude-code-security-review](https://github.com/anthropics/claude-code-security-review) | push 2026-02-11 | push **2026-02-11** | ídem | 9+ meses dormido. |
| [xai-org/grok-build](https://github.com/xai-org/grok-build) | 27837★ | push **2026-09-29** | — | **Dormido ~2 meses.** El ciclo 4 ya había registrado que no acepta PRs externos: open source de una sola vía, y ahora también detenido. |

**Lectura de la ventana de 48h:** los deltas son chicos por construcción y **no sirven para
proyectar**; sirven para detectar *muerte y archivado*, que es para lo que se corrió. El dato
útil no es el crecimiento, es que **ningún repo del set cambió de licencia ni se archivó en 48h**
mientras tres repos agentic de Microsoft sí están archivados (AutoGen, TaskWeaver,
azure-trust-agents — ver `agents/top.md`).

---

## 2026-11-21

Agentes y skills **creados en los últimos 90 días** (`created:>2026-08-21`) con tracción real.
Todas las filas medidas hoy por `search/repositories`.

| Nombre | Repo | Licencia | Stars | Creado | Último push | Qué cambió |
|--------|------|----------|-------|--------|-------------|------------|
| magpie | [yetone/magpie](https://github.com/yetone/magpie) | MIT | 39614 | 2026-09-23 | 2026-11-21 | "Every agent's model. One place." Ruteo de modelo por harness: Codex sobre DeepSeek, Claude Code sobre Kimi. **39.6k★ en dos meses — el nuevo más fuerte, y es una capa de *neutralidad de proveedor*.** |
| jev-ultrafast | [browser-use/jev-ultrafast](https://github.com/browser-use/jev-ultrafast) | MIT | 24698 | 2026-09-16 | 2026-11-11 | El propio equipo de browser-use publicando un agente web separado optimizado por **latencia y costo**, no por capacidad. La competencia se movió al costo por tarea. |
| dsh-superagent-prototype | [deepseek-ai/dsh-superagent-prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) | MIT | 24108 | 2026-10-31 | 2026-11-03 | **DeepSeek publicando arquitectura de agente autónomo bajo MIT, 24.1k★ en tres semanas.** Señal APAC de primer orden. |
| elephant-goldfish-model | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | Apache-2.0 | 21747 | 2026-09-13 | 2026-11-20 | Plugin de Google para **diseñar y revisar** software con agentes. El movimiento es hacia diseño y review, no generación. |
| agent_skills | [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | MIT | 10469 | 2026-11-03 | 2026-11-17 | **Jane Street publicando sus agent skills internas bajo MIT.** Patrón nuevo y muy relevante: la empresa no-tech publica su harness, no su modelo. 10.5k★ en dos semanas. |
| Mika | [wangzan101/Mika](https://github.com/wangzan101/Mika) | Apache-2.0 | 9323 | 2026-10-29 | 2026-11-21 | Agente **on-device** para Android que opera apps y web. Computer-use fuera del datacenter. |
| ZCode | [zai-org/ZCode](https://github.com/zai-org/ZCode) | Apache-2.0 | 8814 | 2026-09-20 | 2026-11-16 | Harness de codificación de Z.ai. Segunda señal APAC: **China publica harnesses completos, no solo pesos.** |
| TokenEconomizer | [microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer) | MIT | 7855 | 2026-10-13 | 2026-11-20 | Control de costo black-box para coding agents, de Microsoft. Que exista **confirma que el costo por tarea ya es un problema de producción**, no de laboratorio. |
| reef | [Human-Agent-Society/reef](https://github.com/Human-Agent-Society/reef) | Apache-2.0 | 7656 | 2026-08-31 | 2026-11-21 | Infraestructura para agentes que se auto-mejoran continuamente. |

**Observación del ciclo — la competencia se movió del "qué puede hacer" al "cuánto cuesta".**
Cuatro de los nueve nuevos (`magpie`, `jev-ultrafast`, `TokenEconomizer`, y parcialmente `ZCode`)
atacan **costo, latencia o elección de proveedor**, no capacidad. Ninguno de los nueve es un
modelo. Dos son de laboratorios chinos y uno de un fondo de inversión: **la novedad ya no sale
sólo de los labs de frontera de EE.UU.**

**Esto cierra una brecha que el ciclo 4 de esta KB declaró abierta** ("no non-US agentic infra
trending in this window"): hoy hay al menos tres piezas no-estadounidenses con tracción
(`deepseek-ai/dsh-superagent-prototype`, `zai-org/ZCode`, `wangzan101/Mika`).

**Trampa de keyword medida hoy:** la consulta `agent OR agentic created:>2026-08-21 stars:>=2000`
devuelve, entre los primeros resultados, `wheresryan22/anatomy` (28449★ — una skill para generar
**ilustraciones isométricas**) y varios paquetes de skills de redes sociales
(`Jakeschincariol/instagram-agent-skill`, 7755★). Son MIT y son reales, pero **no son
infraestructura de ingeniería**. Mismo patrón que arruinó el `media` KB con paquetes de skills
de SEO. Verificar que la fila pertenezca a la *industria*, no al *keyword*.

---

## 2026-07-02 *(historia — conservada, con auditoría al 2026-11-21)*

Estas filas las produjo un pipeline automático sin verificación y estuvieron publicadas como
dato hasta hoy. Se conservan porque la historia es el valor del archivo, con el resultado de
medirlas hoy. **Ocho de las diez tenían 0–19 estrellas y ninguna era un agente de ingeniería.**

| Repo | Licencia registrada | Stars registrados | Estado 2026-11-21 |
|------|--------------------|-------------------|-------------------|
| [Xbot-me/PulseDeploy](https://github.com/Xbot-me/PulseDeploy) | MIT | 0 | ✅ vivo, **1★**, push 2026-10-06. Estaba listado **primero**. Es un script de setup de VPS, no un agente. |
| margareteillfitting284/azure-monitoring-hub | ? | 0 | ❌ **MUERTO** (`ls-remote` falla) |
| [raas-dev/configent](https://github.com/raas-dev/configent) | LGPL-3.0 | 19 | ✅ vivo, **19★**, push 2026-11-20. Bootstrapper de laptop. LGPL-3.0 — y nunca fue un agente. |
| [Moep90/agent-toolkit-for-kapitan](https://github.com/Moep90/agent-toolkit-for-kapitan) | Apache-2.0 | 0 | ✅ vivo, **0★** hoy, push 2026-10-07 |
| [dynatrace-oss/dtctl](https://github.com/dynatrace-oss/dtctl) | Apache-2.0 | 160 | ✅ vivo por `ls-remote`; **excluido de `search/repositories`** (mismo falso negativo que OpenHands/goose), así que no se pudo re-medir |
| [zuke-build/zuke](https://github.com/zuke-build/zuke) | MIT | 19 | ✅ vivo, **49★** (creció 2.6x), push 2026-11-20. Build system para Deno. |
| [mrgeoffrich/mini-infra](https://github.com/mrgeoffrich/mini-infra) | MIT | 3 | ✅ vivo por `ls-remote`; **excluido de la API de búsqueda**, sin re-medición |
| Mehdiel7730/infra-ops | Apache-2.0 | 0 | ❌ **MUERTO** |
| [fhmy777/pi-hook-boundaries](https://github.com/fhmy777/pi-hook-boundaries) | ? | 0 | ✅ vivo, **0★**, **SIN archivo de licencia**. Sin licencia no hay permiso de uso. |
| [Tongkatzu143/pi-essentials-suite](https://github.com/Tongkatzu143/pi-essentials-suite) | ? | 0 | ✅ vivo, **1★**, **SIN licencia**. Nombre y descripción de contenido promocional. |

**Auditoría: 2 de 10 muertas, 2 sin licencia, 2 no medibles, y 0 de 10 eran agentes de
ingeniería de software.** Un pipeline que ordena por "trending" sin piso de estrellas, sin
chequeo de licencia y sin chequeo de dominio produce ruido con forma de datos — y ese ruido
estuvo publicado 142 días.

---
*Append-only. No reescribir las secciones de arriba: agregar una nueva fechada.*
