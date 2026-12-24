---
industry: technology
region: Global
updated: 2026-12-24
---

## 2026-12-24 (pase 66) — **la tasa base que pedía la nominación da `0/200`, y da cero PORQUE LA MUESTRA SALE DEL ÍNDICE QUE SE AUDITA: §494 prescribía un método que no podía fallar**

🥇🥇🥇 **El resultado más útil del pase es que el experimento nominado era circular, y se demuestra con una
sola observación.** Se ejecutó al pie de la letra: **200 repos** del índice (`stars:>10000`, orden por
estrellas, de **570.834★** a **87.223★**, **185 dueños**), comprobados con `repo:<slug>` **en 10 peticiones**
(lotes de 20 términos). Resultado: **200 de 200 visibles, 0 ciegos**.

> **La tasa es `0,0 %` y está CONDICIONADA A ESTAR INDEXADA. Publicada desnuda diría «la ceguera no existe».
> Con su condicionamiento dice lo único que puede decir: nada sobre el mundo.**

🔑 **La observación que lo cierra:** `facebook/react` tiene **251.514★** en su nombre canónico y **pertenece a
la ventana de estrellas de la muestra**, pero **no está en las 200**. **Un repo renombrado NO PUEDE aparecer
en un listado del índice bajo su nombre viejo** ⇒ **una muestra extraída del índice no contiene alias jamás,
y el 0/200 estaba garantizado antes de empezar.**
⇒ **`66-L2`, para toda la flota: una muestra extraída de un canal NO PUEDE medir las omisiones de ese canal.
Las tasas base necesitan un marco muestral EXTERNO** (volcado de GH Archive, el índice de un gestor de
paquetes, o el fichero de dependencias de un cliente). **`G66-1` queda abierta con el método corregido.**

✅ **Lo que SÍ se confirmó del presupuesto heredado:** `repo:` **se lotea hasta 20 términos** y las 200 rutas
caben en **10 peticiones** —la nominación del pase 64 las presupuestó en ~50 minutos de API—, y **un lote con
un término inválido NO devuelve 422: descarta el término en silencio y responde con el resto.** Por eso el
lote mide **por diferencia de conjuntos** y nunca por el código de error.

**Trending medido, no copiado:** `ollama/ollama` **191.252★ MIT**, `huggingface/transformers` **170.190★
Apache-2.0**, `ggml-org/llama.cpp` **140.479★ MIT**, `vllm-project/vllm` **99.506★ Apache-2.0**,
`modelcontextprotocol/servers` **93.141★** 🔴 **en TRANSICIÓN de licencia de MIT a Apache-2.0, con las
contribuciones no reconsentidas AÚN BAJO MIT** (leído en sus 12.227 B de `LICENSE`).

## 2026-12-24 (pase 65) — **el censo que la nominación presupuestó en ~50 minutos de API se hizo en 23 peticiones: `repo:` se puede LOTEAR, y lotear además ELIMINA el 422 que generó toda la taxonomía del pase 64**

🥇🥇🥇 **TITULAR — EL COSTE SELLADO ERA UN ARTEFACTO DE PREGUNTAR DE UNO EN UNO.**

§486 presupuestó *«canal B sobre los 1.496 slugs vivos restantes, a ~30/min son ≈ 50 min de API, el
gasto más previsible que esta KB tiene por delante»*. **Medido: `search/repositories` acepta MUCHOS
`repo:` en una sola `q` y los trata como OR.**

| tamaño de lote | caracteres de `q` | `total_count` devuelto |
|---|---|---|
| 25 | 783 | 25 |
| 50 | 1.576 | 49 |
| 75 | 2.322 | 74 |
| 100 | 3.176 | 98 |

⇒ **el censo COMPLETO de 1.713 slugs son 23 lotes de 75**, no 1.713 peticiones. **Factor ~74 de
ahorro**, y el presupuesto de la nominación estaba equivocado por ese factor. (Se usó 75 y no 100 para
que todo lote quepa en una página de `per_page=100` con margen.)

🥇🥇 **Y el lote cambia la SEMÁNTICA de la respuesta, que es lo que de verdad importa.**

| forma de preguntar | qué devuelve una ruta no indexada |
|---|---|
| `q=repo:<slug>` **sola** | **HTTP 422** con el texto «*the resources do not exist*» |
| `q=repo:<a> repo:<b> …` **en lote** | **200 OK**, y la ruta simplemente **falta de `items`** |

El 422 **sólo se dispara cuando NINGUNO** de los `repo:` de la consulta es buscable. ⇒ **`65-L3`: toda
la taxonomía 422-vs-`total=0` que el pase 64 elevó a `64-L3` es un artefacto de preguntar de uno en
uno.** Lo que el 422 dice no es «este repo no existe», es «**esta consulta entera no tiene nada que
buscar**» — y su texto, que afirma la inexistencia de recursos, **es sencillamente falso**:
`repo:facebook/react` lo dispara, y `facebook/react` sirve `HEAD`.

### La cota que se publica con su PRECISIÓN DE PÁGINA, no con su ratio (`travel 83-L1`)

| término | `total_count` | precisión de página (**nombres LEÍDOS**) |
|---|---|---|
| `ai-verify` | **49.486** | **0 % sobre 10 nombres leídos** |
| `latam gpt` | 7 | 60 % por **token**, **0 % por REFERENTE** |

`ai-verify` cosecha `ai`+`verify` por separado: los 10 primeros son `open-gsd/gsd-core`,
`SWE-agent/mini-swe-agent`, `lintsinghua/DeepAudit`, `latitude-dev/latitude-llm`,
`flypythoncom/python`, `Armur-Ai/Pentest-Swarm-AI`, `argilla-io/distilabel`,
`RitOnchain/awesome-free-ai-apis`, `cclank/lanshu-create-ai-presenter-video` y
`sahibzada-allahyar/Formal-Verification-RSI`. **Ni uno es AI Verify.**

🔑 **Y `latam gpt` obliga a afinar `83-L1` un escalón más:** su precisión de página por **token** es
**60 %** (`desafio_latam_GPT`, `latam-gpt2-from-scratch`, `latam-GPT-2` contienen los dos tokens),
pero **ninguno de los tres es el proyecto**: son ejercicios y cursos. ⇒ **`65-L4`: la precisión de
página por TOKEN es NECESARIA y NO SUFICIENTE; hay que leer el REFERENTE, no sólo el nombre.** La
propia puerta de este pase publica ese 60 % y el texto lo desmiente: **el instrumento declara su
límite en vez de taparlo.**

### Altas fundacionales de este pase
Ver `repos/foundations.md` — 6 filas, cada una con la concesión **leída del fichero por el canal
`git`** (`git clone --filter=blob:none --no-checkout` + `git show HEAD:LICENSE`), porque
`gh api repos/{owner}/{repo}/contents` sigue dando **403** en esta sesión.

## 2026-12-23 (pase 64) — **el error 422 ruidoso de la API significa el problema PEQUEÑO y su `total=0` silencioso significa el GRANDE: está exactamente al revés de lo que dice su propio mensaje**

🥇🥇🥇 **TITULAR — EL MENSAJE DE ERROR DE GITHUB MIENTE SOBRE SU PROPIA SEVERIDAD, Y SE REPRODUJO
DOS VECES.**

El pase 63 descubrió que `search/repositories` devuelve **HTTP 422** sobre rutas que `ls-remote`
sirve. Este pase midió **qué significa cada respuesta**, cruzando el canal de repo con un canal de
DUEÑO (`q=user:<owner>`), y el resultado invierte la lectura intuitiva:

| `q=repo:<owner>/<name>` | `q=user:<owner>` | Significado REAL | Casos medidos |
|---|---|---|---|
| **422** «cannot be searched… do not exist» | dueño **VIVO**, N repos | **El repo se fue; el dueño sigue ahí** | `PrismorSec` (5 repos), `Zalayetha` (7), `jsnk07` (8), `mahmudul-islam32` (47) |
| **`total=0`**, en silencio, sin error | **422** | 🔴 **EL DUEÑO ENTERO DESAPARECIÓ** | `dspl1236`, `jakka351` |

⇒ **`64-L3`: en `search/repositories`, el 422 locuaz es el daño MENOR y el cero mudo es el daño
MAYOR.** El texto del 422 dice literalmente «*the resources do not exist*» y se dispara justo cuando
el dueño **sí** existe. **Reproducido en una segunda corrida, celda por celda, 4/4.**

## El canal C que yo mismo pre-registré está CIEGO en esta sesión, y se declara en vez de cambiarlo en silencio

El sobre de este pase pre-registró **tres** canales e insistió en que el tercero —`curl -sI`, para
leer la redirección 301 que firma una transferencia— era *«el único que puede separar transferido de
inexistente»*. **Medido: devuelve `403` para TODO.**

| Sonda | `curl -sI` |
|---|---|
| `torvalds/linux` (vivo, 257.695★) | **403** |
| `gmilano/no-existe-pase64-control` (inventado hace 10 min) | **403** |
| `openai/agents.md` | «200 Connection Established» — **que es la respuesta del PROXY, no de GitHub** |

⇒ El canal C **no discrimina nada aquí**: es el proxy de la sesión, no GitHub. **Se declara muerto y
NO se sustituye por otra métrica a escondidas** (el defecto que el pase 62 cometió y documentó).
La transferencia acabó probándose por **SHA idéntico**, que no es el canal que el sobre eligió.
🔑 **Un sobre sellado sirve precisamente para esto: para que el cambio de instrumento quede visible.**

## El dueño de esta KB mató su propia hipótesis barata antes de creerse la cara

Antes de aceptar «transferencia» para `openai/agents.md`, se probó la explicación mecánica: **que el
cualificador `repo:` se atragante con un PUNTO en el nombre.** Esta KB publica **21 slugs con punto**.

| Sonda con punto | Canal A | Canal B |
|---|---|---|
| `karpathy/llm.c` | ✅ | **total=1** |
| `RocketChat/Rocket.Chat` | ✅ | **total=1** |
| `acmesh-official/acme.sh` | ✅ | **total=1** |
| `google/osv.dev` | ✅ | **total=1** |
| `lingodotdev/lingo.dev` | ✅ | **total=1** |
| **`agentsmd/agents.md`** | ✅ | **total=1** |

🔴 **HIPÓTESIS DEL PUNTO: REFUTADA, 6/6.** Y la sonda decisiva es la última: **`agentsmd/agents.md`
tiene punto Y se llama literalmente `agents.md`, y la API lo encuentra sin problema.** ⇒ La
discordancia de `openai/agents.md` **sobrevive a un intento serio de explicarla por el parser**, y
`64-P5` se resuelve: **reproduce el patrón del pase 63 con el SHA IDÉNTICO `d001185d79…`**, medido en
otra sesión y 11 h más tarde.

## `--exit-code` confunde VACÍO con AUSENTE, y esta KB tenía dos casos publicados

| Slug | `ls-remote` sin `--exit-code` | Lectura |
|---|---|---|
| `arol-varesi/ue_machine_regulation_html_to_md` | **rc=0, 0 refs** | **existe y está VACÍO** |
| `o-ran-sc/test` | **rc=0, 0 refs** | **existe y está VACÍO** |
| `PrismorSec/product-sbom-vex` | rc=128, «could not read Username» | no existe / privado |
| `dspl1236/VAG-CP-Docs` | rc=128, «could not read Username» | no existe / privado |

⇒ **`64-L4`: `--exit-code` colapsa dos estados distintos en «muerto».** Un repo vacío responde
**rc=0 con cero refs**; uno ausente responde **rc=128 pidiendo credenciales**. El KB ya había
anotado en prosa que `arol-varesi` era «NOMBRE RESERVADO Y VACÍO: 0 KB, 0 refs» —
**el dato estaba bien y el oráculo lo clasificaba mal.**

## Dos rutas, un repo: el canal B es además un CANONICALIZADOR

`OpenClaw/OpenClaw` y `openclaw/openclaw` **ambas responden en A**, y **ambas resuelven en B al mismo
`full_name`: `openclaw/openclaw`** (MIT, 396.666★, `pushed_at` hoy). ⇒ La identidad no es la ruta.
**`full_name` de `search/repositories` es el nombre canónico y sale gratis en la llamada que ya
haces.** Re-confirma fuera de muestra la ley de `travel` 63 («la existencia NO es la identidad»),
**por una vía distinta: no por HEAD compartido sino por normalización de mayúsculas.**

## Altas fundacionales de este pase

| Repo | Licencia (del FICHERO) | ★ | `pushed_at` | Nota |
|---|---|---|---|---|
| [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen) | **Apache-2.0** — 11.357 B | 1.165 | 2026-12-23 | Generador de SBOM multi-lenguaje. **Casa actual de `CycloneDX/cdxgen`** |
| [digital-credential-frameworks/askar](https://github.com/digital-credential-frameworks/askar) | **Apache-2.0** — **10.776 B** | 89 | 2026-12-18 | Almacén de secretos de credenciales. **Casa actual de `openwallet-foundation/askar`** |

📌 **QUINTO VALOR DE APACHE-2.0, y cae a 7 B de uno de `travel`.** Esa KB midió cuatro
(**11.358 / 11.357 / 11.340 / 10.769**). `cdxgen` reproduce el canónico **11.357** exacto; `askar`
añade **10.776**, que está **7 B** del 10.769 de `eudi-dev`. ⇒ **La huella de Apache-2.0 no tiene
cuatro valores: tiene una COLA, y dos ficheros que difieren en 7 B conceden lo mismo.**

---
*Append-only. No reescribir las secciones de arriba: agregar una nueva fechada.*

## 2026-12-23 (pase 63) — **`ls-remote` dice ✅ sobre un repositorio que la API dice que NO EXISTE, y la API tiene razón: 30 pases de esta KB han usado el oráculo equivocado**

🥇🥇🥇 **EL HALLAZGO MÁS CARO DEL PASE, Y ES SOBRE EL INSTRUMENTO DE ESTA KB, NO SOBRE EL MUNDO.**

Buscando el documento canónico de `AGENTS.md` medí `openai/agents.md` y obtuve esto:

| Canal | Respuesta sobre `openai/agents.md` |
|---|---|
| `git ls-remote https://github.com/openai/agents.md HEAD` | ✅ **`d001185d79…`** |
| `GET /search/code?q=repo:openai/agents.md <término>` | **0**, en silencio, sin error |
| `GET /search/repositories?q=repo:openai/agents.md` | 🔴 **HTTP 422** — «the resources do not exist» |
| `GET https://github.com/openai/agents.md/info/refs?service=git-upload-pack` | **200, sin redirección** |

**Mi primera hipótesis fue el punto en el nombre y ERA FALSA:** `socketio/socket.io` responde
`search/code`=304 y `search/repos`=1 sin problema. Control limpio ⇒ el punto no es la causa.
**La causa real:** el proyecto fue **TRANSFERIDO** de `openai` a la organización `agentsmd`.
`agentsmd/agents.md` da **HEAD `d001185d79…` — EL MISMO SHA**, 26.183★, **MIT**, no es un fork.

🔑 **La lección, y es de método, no de este repo:** **`git ls-remote` resuelve la ruta VIEJA de un
repositorio transferido sin emitir NI UNA redirección a nivel git.** Por tanto **un `ls-remote` que
responde NO prueba que la ruta sea la casa actual del proyecto — sólo prueba que resuelve.**
🔴 **Esta KB lleva ~30 pases usando `ls-remote` como su oráculo de existencia y publicando
«✅ VERIFICADO VIVO» con él.** Cada una de esas filas puede estar apuntando a un dueño obsoleto,
y **el canal que lo detecta es justamente el que esta KB trata como poco fiable** (`search/repositories`,
que aquí «miente» diciendo que no existe y **acierta** diciendo que ese nombre ya no es el suyo).

✅ **GATE NUEVO, ESCRITO Y CORRIDO EN ESTE MISMO PASE:** las 22 rutas de este censo se pasaron por
**los DOS canales**; **22/22 concuerdan**, y el **control positivo del gate (`openai/agents.md`)
dispara correctamente**. Sin ese control el gate no valdría nada.

🔴 **Y confirma el defecto de `path:` del pase 62 por tercera vía:**
`repo:modelcontextprotocol/modelcontextprotocol path:specification` → **0**, mientras
`…filename:index.mdx` → **31** y `…extension:mdx` → **362** sobre el mismo repo. **`path:` con un
nombre de directorio suelto no es una consulta: es un cero.**

### Censo del pase (22 rutas, dos canales, 4 controles negativos muertos)
**Vivos y confirmados por ambos canales:** `agentsmd/agents.md` (26.183★, MIT),
`modelcontextprotocol/modelcontextprotocol` (9.988★, `NOASSERTION`),
`google/robotstxt` (3.482★, Apache-2.0), `AnswerDotAI/llms-txt` (2.749★, Apache-2.0),
`securitytxt/security-txt` (1.892★, `NOASSERTION`), `composer/spdx-licenses` (1.384★, MIT),
`editorconfig-checker/editorconfig-checker` (665★, MIT),
`citation-file-format/citation-file-format` (571★, CC-BY-4.0), `codemeta/codemeta` (357★, Apache-2.0),
`sbom-tool/sbom-tools` (279★, MIT, push **hoy**), `seomoz/reppy` (196★, MIT, **parado desde 2024-01**),
`samclarke/robots-parser` (170★, MIT), `citation-file-format/cffconvert` (143★, Apache-2.0),
`jimsmart/grobotstxt` (115★, Apache-2.0, **parado desde 2022**), `editorconfig/specification` (101★, BSD-2-Clause),
`editorconfig-checker/editorconfig-checker.python` (56★, **`NOASSERTION`**),
`jdillard/sphinx-llms-txt` (36★, MIT), `NyxFoundation/docs2formalspec` (20★, MIT),
`dieghernan/cff-validator` (14★, MIT), `awslabs/j2119` (11★, Apache-2.0, **parado**),
`spaze/security-txt` (8★, MIT), `wmfs/j2119` (**1★**, MIT, **vivo**).
**Controles negativos muertos 4/4:** `agentsmd/agents-md`, `google/robots-txt`,
`citation-file-format/cff-convert`, `editorconfig/spec`.

🔴 **ESPECIE DE CONTAMINACIÓN DE `retail` 63 (`63-R4`, el repositorio-volcado) REPRODUCIDA AQUÍ, FUERA
DE SU INDUSTRIA:** `jettbrains/-L-` (**180★**) apareció en DOS censos distintos de este pase
(`conformance test suite specification` y `normative`) y **no es software: es el «W3C Strategic
Highlights» de septiembre de 2019 volcado en un repositorio.** Un texto largo contiene casi
cualquier frase moderadamente común, y los volcados acumulan estrellas. **Primera confirmación
fuera de muestra de `63-R4`, y la predijo otra industria.**

## 2026-12-19 (pase 62) — **`filename:AGENTS.md` da 1.421.312 y `path:AGENTS.md` da 150: factor 9.475× entre dos consultas que parecen la MISMA pregunta — y mi propio sobre sellado eligió la mala**

🔴 **El defecto de censo más caro que ha medido esta KB, y lo cometí yo en el sobre.**
`62-P1` se selló con `path:AGENTS.md` como métrica. De haberla publicado sin comprobar, este pase
habría declarado **150 ficheros** sobre el plano de instrucción de agente más adoptado del mundo.

| Consulta literal | `total_count` | Lectura |
|---|---|---|
| `filename:AGENTS.md` | **1.421.312** | la correcta |
| `path:AGENTS.md` | **150** | 🔴 **9.475× por debajo** |

**Por qué pasa, dicho sin adornos:** `path:` casa **patrones de RUTA**, y un nombre desnudo sin
comodín no se expande a `**/AGENTS.md`. **No es un filtro más estricto del mismo censo: es OTRO
censo.** La prueba está en que el orden se invierte, no en que baje.

### 🥇 La restricción de orden se cumple bajo un operador y se INVIERTE bajo el otro

`62-P5` fijó, como restricción estricta: `AGENTS.md > CLAUDE.md > .cursorrules > .clinerules`.

| Fichero | `filename:` | `path:` |
|---|---|---|
| `AGENTS.md` | **1.421.312** (1.º) | 150 (3.º) |
| `CLAUDE.md` | **1.148.928** (2.º) | 97 (**4.º**) |
| `.cursorrules` | **32.000** (3.º) | 444 (2.º) |
| `.clinerules` | **5.352** (4.º) | **9.616 (1.º)** |

⇒ **4 de 4 bajo `filename:` · 0 de 4 bajo `path:`, con el último convertido en primero.**
📌 **`62-L2`: una restricción de orden es propiedad del par (mundo, operador), no del mundo.**
Esto EXTIENDE `80-L4` de `travel` —que descubrió que una *constante* pertenece al par
(licencia, normalizador)— al caso del ORDEN, que es la forma de restricción que la flota viene
usando como la más robusta desde el pase 53. **No lo es.**

### El censo completo del plano, bajo el operador correcto (2026-12-19)

| Consulta literal | `total_count` | Fabricante |
|---|---|---|
| `filename:README.md` | **66.453.504** | *(techo de control: no es del plano)* |
| `filename:AGENTS.md` | **1.421.312** | convención neutral (LF / Agentic AI Foundation) |
| `filename:CLAUDE.md` | **1.148.928** | Anthropic |
| `filename:AGENT.md` | **472.064** | 🔴 *variante singular — ver la mina de abajo* |
| `filename:copilot-instructions.md` | **182.528** | GitHub |
| `filename:GEMINI.md` | **80.256** | Google |
| `filename:.cursorrules` | **32.000** | Cursor |
| `filename:QWEN.md` | **7.040** | Alibaba |
| `filename:.clinerules` | **5.352** | Cline |
| `filename:.windsurfrules` | **4.896** | Windsurf |
| `filename:.roorules` | **191** | Roo |

⚠️ **Dos cautelas de citabilidad que se dicen ANTES de que alguien use estas cifras en una
transparencia.** **(a)** `total_count` de `search/code` sobre conjuntos grandes es un **ESTIMADO**,
y se nota: casi todos los valores son múltiplos de potencias de 2 (`1.421.312`, `1.148.928`,
`472.064`, `182.528`, `80.256`, `32.000`). **No son recuentos exactos y no deben citarse con
precisión de unidad.** **(b)** La cifra cuenta **FICHEROS**, no repositorios; un monorepo con 40
paquetes aporta 40.

🔴 **MINA NUEVA DEL PLANO, declarada: `AGENT.md` en singular da 472.064 y NO es un rival — es un
HOMÓGRAFO.** `filename:AGENT.md` casa también con ficheros de agentes de monitorización, de agentes
de seguros y de cualquier componente llamado «agent». **No se suma a `AGENTS.md` y no se presenta
como adopción del plano.**

### Obligación 66 — filtrado contra SIN filtrar, con las dos cadenas literales

| Filtrada | Sin filtrar | Sobrevive |
|---|---|---|
| `agentsmd in:name` = **140** | `agentsmd` = **251** | **55,8 %** |
| `agents-md in:name` = **1.159** | `agents-md` = **17.575** | **6,6 %** |

### Obligaciones 72 y 74 — el censo de UN SOLO TOKEN, y por una vez sale LIMPIO

`agentsmd in:name` = **140**; sobre los **100** primeros: **`owner_has` = 1 · `owner_only` = 1 ·
auto-nombrados (`login == repo`) = 0** ⇒ **contaminación por nombre de dueño = 1 %.**
**Es el censo de un solo token más limpio que ha medido esta KB**, y contrasta con el aviso que el
pase 61 dejó para los censos de un token.

🔴 **Pero el término CABECERA del plano sigue siendo inservible, como se predijo en el sobre:**
`agents in:name` = **127.988**, y sobre los 100 primeros por estrellas **sólo 11 se llaman
exactamente `agents`** ⇒ **89 % de contaminación**, con `TradingAgents`, `ai-agents-for-beginners`,
`agents-course`, `500-AI-Agents-Projects` y `agentscope` en cabeza. **Se declaró antes de medirlo
y la medición lo confirma.**

### Censo por `topic`, y la única señal regional que este entorno permite

`topic:agents-md` = **4.037** repositorios. Sobre los **100** primeros por estrellas:
**11 % tienen la descripción en CJK** (chino/japonés/coreano) y **0 % llevan marcador hispano**.
**La cabeza absoluta del `topic` es china:** `deusyu/harness-engineering`, **6.364★**, MIT.
🔴 **Límite del instrumento, declarado: `gh api users/{login}` está RECHAZADO en esta sesión**
(*«sessions are bound to their configured repositories»*), **de modo que NO se puede atribuir
ningún repositorio a una región por la localización de su dueño.** La lengua de la descripción es
un *proxy* y se publica **como proxy**, no como atribución. Ver `G62-3`.

## 2026-12-19 (pase 61) — **`osaid in:name` da 405 y es un NOMBRE DE PILA: la obligación 72 de esta KB lee 2 % de contaminación donde la real es 72 %, y el defecto está en su propia métrica**

**Censos del plano, con la consulta literal al lado (obligación 59), medidos 2026-12-19:**

| Consulta literal | Total | Con filtro / sin filtro (obligación 66) |
|---|---|---|
| `model card in:name` | **3.106** | 3.106 / **18.439** = **16,8 %** |
| `spdx in:name` | **708** | — |
| `osaid in:name` | **405** | — |
| `license classifier in:name` | **224** | — |
| `openrail in:name` | **197** | 197 / **198** = **99,5 %** |
| `aibom in:name` | **155** | — |
| `license compliance in:name` | **109** | — |
| `open weights in:name` | **92** | — |
| `modelcard in:name` | **79** | — |
| `model openness in:name` | **6** | 6 / **35.879** = **0,017 %** |

🥇🥇🥇 **EL HALLAZGO DE LA SEMANA ES UN DEFECTO EN UNA OBLIGACIÓN DE ESTA KB, Y SE ENCONTRÓ
EJECUTÁNDOLA.** La **obligación 72** manda publicar la contaminación por nombre de dueño de todo
censo `in:name` de un solo token, medida sobre los 100 primeros. Ejecutada sobre `osaid` da
**`owner_only` = 2/100 = 2 %** — un censo aparentemente limpio. **Es falso.** Midiendo además
`owner_has` (el token aparece en el login, con independencia de que también esté en el nombre del
repo) sale **72/100 = 72 %**, porque **40 de los 100 son repositorios de perfil AUTO-NOMBRADOS**
(`osaid4624/osaid4624`, `OsaidHamza7/OsaidHamza7`…). **Un repo auto-nombrado cumple las DOS
cláusulas y por eso `owner_only` lo descarta por construcción.**

| Token | n | `owner_has` | `owner_only` (obligación 72) | auto-nombrados | Factor de subestimación |
|---|---|---|---|---|---|
| `osaid` | 100 | **72** | **2** | **40** | **36×** |
| `spdx` | 100 | **45** | 21 | 1 | 2,1× |
| `openrail` | 100 | 30 | 13 | 2 | 2,3× |
| `aibom` | 100 | 10 | 1 | 3 | 10× |

⇒ 📌 **`61-L1`: la obligación 72 debe publicar `owner_has` Y `owner_only`, y el recuento de
auto-nombrados. Con sólo `owner_only` el instrumento falla en dirección PERMISIVA — declara limpio
un censo que es ruido en sus tres cuartas partes.** **`osaid` es un nombre de pila árabe, y la
conversación mundial sobre qué significa «IA de código abierto» son CUATRO repositorios que suman
10★**: `OpenLLM-France/OpenSourceAI-Definition` (4★, sin licencia, 2023-12-12), `samj/osaid` (3★,
sin licencia, 2025-01-19), `quaid/archive-OSAID-WIP` (2★, `NOASSERTION`), `theopensourceway/OSAID-WIP`
(1★, CC0-1.0, 2024-10-14). **Ninguno tocado en 2026.**

🔴 **DOS TÉRMINOS MÁS INMEDIBLES, Y LAS DOS ESPECIES QUE PREDIJE ERAN FALSAS:**
`mof in:name` = **9.208** y el top-10 **no** es química de *metal-organic frameworks* ni el
*Microsoft Operations Framework*: es **`moffee`** (1.328★, presentaciones en Markdown),
**`MOFA-Video`** (769★), **`MOFA2`** (434★, *Multi-Omics Factor Analysis*) y **`moflow`** (305★).
`rail in:name` = **421.851** y la cabeza es **`rails/rails` (59.141★)** — no ferrocarriles, el
framework de Ruby. ⇒ 📌 **`61-L2`: se puede predecir con fiabilidad que un término SERÁ inmedible y
fallar en CADA especie que lo contamina. La predicción de inmedibilidad es barata; la de la especie,
no — y publicarla obliga a cobrarla.**

🔁 **Renombrado, no homónimo (obligación 68/69):** `nexB/scancode-toolkit` no aparece indexado y
`aboutcode-org/scancode-toolkit` sí; **`git ls-remote` da `3c4fddd0e14f` en AMBOS** ⇒ es un
renombrado. **Lo que los separa es comparar la `HEAD`, no el código de error.**

## 2026-12-19 (pase 60) — **el censo del plano da 587 bajo el término del campo y 1.916 bajo su raíz: factor 3,3× — y el que decide no es el tamaño, es que el estrecho NO CONTIENE la única pieza viva**

**Consultas literales y sus cifras (obligación 59), medidas en esta sesión:**

| Consulta literal | Total | Nota |
|---|---|---|
| `unlearn in:name` | **2.328** | la raíz más ancha |
| `unlearning in:name` | **1.916** | 🔴 **9 % de contaminación por nombre de DUEÑO** en los 100 primeros |
| `differential privacy in:name` | **1.058** | la alternativa preventiva, y **la más poblada del plano** |
| `amnesia in:name` | **1.121** | ★ mina #264, abajo |
| `data deletion in:name` | **979** | borrado de datos, no de pesos |
| `forgetting in:name` | **855** | ★ mina #265, abajo |
| `machine unlearning in:name` | **587** | el censo pre-declarado |
| `membership inference in:name` | **291** | **la mitad verificadora** |
| `model editing in:name` | **137** | plano vecino: editar en vez de borrar |
| `llm unlearning in:name` | **137** | |
| `federated unlearning in:name` | **121** | |
| `knowledge editing in:name` | **91** | |
| `unlearning evaluation in:name` | **19** | |
| `unlearning benchmark in:name` | **7** | |
| `right to erasure in:name` | **5** | 🔴 **el NOMBRE JURÍDICO del deber, y vale 5** |
| `tofu unlearning in:name` | **4** | |
| `muse unlearning in:name` | **0** | |

✅ **RESTRICCIÓN DE ORDEN DEL SOBRE — ACIERTO LIMPIO, y rompe una racha de dos fallos.**
Predicho **`differential privacy` > `machine unlearning` > `membership inference` > `right to erasure`**;
medido **1.058 > 587 > 291 > 5**. 📌 **Tras el fallo del 58 y el del 59, el orden vuelve a aguantar —
y aguanta en un plano ELEGIDO POR MÍ, no heredado.**

🥇 **El cociente que de verdad informa no es 1.916/587 = 3,3×, es 5.** `right to erasure in:name` = **5**
frente a `machine unlearning in:name` = **587**: **factor 117×** entre **el nombre del DEBER** y el
nombre de la **TÉCNICA**. ⇒ **Nadie nombra su repositorio por la obligación legal que lo motiva.**
(Obligación 57, *¿lo fabricó mi instrumento?*: **no** — `right to erasure` es un término de tres
palabras, por tanto **inmune** a la contaminación por dueño que se mide arriba, y su cifra es limpia.)

### ★ Serie de ruido del pase — **#264 a #268**, y una de las minas es del propio GitHub

★★★ **#264 `amnesia` = 1.121, y la cabeza son DOS VIDEOJUEGOS DE TERROR.**
[FrictionalGames/AmnesiaTheDarkDescent](https://github.com/FrictionalGames/AmnesiaTheDarkDescent)
(**3.683★**) y `AmnesiaAMachineForPigs` (**1.463★**) suman **5.146★** sin tocar el plano; siguen
`Social-Amnesia` (804★, borra tus posts: borrado de DATOS, no de pesos), `meh/amnesia` (706★, envoltorio
de Mnesia en Elixir), `Amnesiac` (462★, marco de post-explotación) y una *middleware* de Sinatra.
**0 de 8 son olvido en pesos.** ⚠️ **La única semánticamente cercana es `dTsitsigkos/Amnesia` (176★),
y es un ANONIMIZADOR** — vecino del plano, no del plano. **BARRADA.**

★★★ **#265 `forgetting` = 855, y es una mina SEMÁNTICA, no de subcadena.** Atribuidos los 10 primeros:
**8 son «olvido catastrófico» / aprendizaje continuo**, que es **otro campo que comparte la palabra**
(`FewShotWithoutForgetting` 522★, `example_forgetting` 180★, `forgetting-aware-vlm` 179★,
`forgetting-transformer` 156★ —¡una ARQUITECTURA, por la puerta de olvido!—,
`Overcoming-Catastrophic-forgetting` 151★, `LearningWithoutForgetting` 87★ y su port 83★,
`goodfeli/forgetting` 68★). **1 es mixta** (`Awesome-Forgetting-in-Deep-Learning` 371★, que cubre los
dos campos) y **1 SÍ es del plano**: `AdityaGolatkar/SelectiveForgetting` (**63★**), el código del
paper fundacional *«Eternal Sunshine of the Spotless Net»*.
🔴 **La paradoja que la hace peligrosa: el término es 80 % ruido Y ADEMÁS es el único sitio donde
aparece una pieza fundacional real. Barrarlo pierde señal; usarlo mete ocho impostores.**
**Único discriminador: co-ocurrencia con `unlearning|erasure|deletion`.**

★★ **#266 `unlearning` = 1.916 — la mina la pone el MOTOR DE BÚSQUEDA.** 9 de los 100 primeros casan
sólo por el login del dueño (`Deep-unlearning/*`: ASR y TTS). **Medido con control en
`agents/trending.md` de este mismo pase.**

★ **#267 `locuslab` = 81 y #268 `Deep-unlearning` = 34 — controles INVENTADOS POR MÍ para probar el
defecto de `in:name`, publicados como controles y no como hallazgos.**

🔴 **CONTADOR DE RUIDO: `rotation.json` decía `technology` = 241 y era falso por CUARTO pase seguido.**
El 58 midió **#254** y gastó **#255–#260**; el 59 gastó **#261–#263**; **este pase gasta #264–#268 y
ESCRIBE 268 en `rotation.json`.** `noise_series_next` = 400 **se deja INTACTO**.


## 2026-12-19 (pase 59) — **`spoon in:name` da 26.406 y la cabeza es el repositorio-TUTORIAL DE GITHUB: el peor homónimo del plano lo pone la propia plataforma que lo mide**

**Censo del plano, cada cifra con su cadena de consulta literal** (obligación 59; los cocientes se
enuncian con **las dos** cadenas, obligación 63):

| Consulta literal | Total | Lectura |
|---|---|---|
| `semgrep in:name` | **1.789** | Analizador: el término más poblado del plano |
| `codemod in:name` | **1.763** | **Sustantivo común** ⇒ se puebla solo |
| `rector in:name` | **1.035** | Cabeza limpia (`rectorphp/rector`), **mina en la cola** (rectores académicos) |
| `openrewrite in:name` | **339** | **Nombre de producto** ⇒ se puebla poco |
| `ast-grep in:name` | **197** | |
| `coccinelle in:name` | **161** | |
| `jscodeshift in:name` | **150** | |
| `comby in:name` | **144** | ⚠️ Colisiona con `combyne` (plantillas, 141★) |
| `ts-morph in:name` | **99** | |
| `libcst in:name` | **62** | |
| `refaster in:name` | **20** | El término más limpio y el más pequeño |
| `spoon in:name` | **26.406** | 🔴 **100 % ruido en la cabeza. Ver abajo** |

🔴🔴🔴 **LA MINA #261, Y ES LA PRIMERA DE LA FLOTA QUE PONE LA PROPIA PLATAFORMA.**
`spoon in:name` = **26.406**, y la cabeza por estrellas es:

| ★ | Repo | Qué es |
|---|---|---|
| 14.361 | `octocat/Spoon-Knife` | 🔴 **El repositorio de ejemplo de GitHub para enseñar a hacer *fork*.** No es software |
| 2.681 | `square/spoon` | Ejecutor de pruebas de Android. Nada que ver |
| **1.968** | **`INRIA/spoon`** | ✅ **El único miembro real del plano, y es TERCERO** |
| 1.830 | `mogenson/PaperWM.spoon` | Extensión de Hammerspoon (macOS) |
| 785 | `dbalatero/VimMode.spoon` | Ídem |
| 578 | `Hammerspoon/Spoons` | El ecosistema que usa `.spoon` como **EXTENSIÓN DE FICHERO** |

⇒ 📌 **Tres contaminaciones distintas en una sola consulta:** (1) el **repo didáctico de la propia
GitHub**, (2) un **homónimo comercial** (Square), (3) una **extensión de fichero** (`.spoon` de
Hammerspoon) que convierte un ecosistema entero en falsos positivos. **El límite de palabra no filtra
ninguna de las tres**, porque las tres usan la palabra exacta. **Único discriminador: co-ocurrencia
con `java|ast|metamodel`.**

🥇🥇 **CUATRO RENOMBRADOS EN UNA SOLA TANDA, Y SALE UN DETECTOR NUEVO.**
`search/repositories` con `repo:OLD/NAME` devolvió **422 «cannot be searched»** para cinco
repositorios que `git ls-remote` da **VIVOS**. **Cuatro de los cinco son renombrados PROBADOS por
`HEAD` idéntica** (obligación 68):

| Nombre citado | Nombre canónico | `HEAD` compartida |
|---|---|---|
| `facebook/jscodeshift` | **`meta/jscodeshift`** | `e44815232acb` |
| `getgrit/gritql` | **`biomejs/gritql`** | `b9e923aa431c` |
| `All-Hands-AI/OpenHands` | **`OpenHands/OpenHands`** | `ef8cc0d4707a` |
| `codemod-com/codemod` | **`codemod/codemod`** | `ae5f2a011b79` |

⇒ 🔑 **LEY NUEVA: el 422 de `repo:` NO es un fallo de acceso, es señal POSITIVA de renombrado.**
`git ls-remote` sigue el redireccionamiento y **no puede distinguirlos**; el índice de búsqueda sólo
conoce el nombre canónico. **4 de 5 casos.** ⚠️ **El quinto, `sourcegraph/scip`, NO se resolvió y se
declara como hueco (`G59-4`), no se cuenta como acierto.**

⚠️ **Y el reverso, que es la trampa de verdad:** `gritql/gritql` existe, tiene **5★** y **`HEAD`
`9080a2889d27`, DISTINTA** ⇒ **no es el proyecto, es un homónimo que ocupa el nombre limpio.**
**La misma prueba que identifica un renombrado identifica un impostor: `HEAD` igual = mismo repo;
`HEAD` distinta con nombre parecido = otro proyecto.**

🔴 **EL EPÓNIMO DEL PLANO LLEVA SEIS AÑOS MUERTO Y SIGUE GANANDO.** `facebookarchive/codemod`
(**4.131★**, Apache-2.0) está **`archived: true` con último push el 2020-11-28**, y aun así tiene
**3,6× las estrellas** del `codemod/codemod` **VIVO** (1.149★, push 2026-12-15).
⇒ **Un censo ordenado por estrellas pone un repositorio muerto hace seis años por encima de la
herramienta viva.** Tercera vez que esta KB mide esta patología (pases 53 y 58) y **la primera en que
el muerto es el EPÓNIMO de todo el plano**.

**Controles inventados, SIN URL:** `control-inventado-59a`, `reescritor-que-no-existe-59b`,
`equivalencia-fantasma-59c` ⇒ **los tres MUERTOS.** **25 slugs reales VIVOS en la misma tanda.**

## 2026-12-19 (pase 58) — **`opencl in:name` da 66.405 y es MÁS que `cuda in:name`: el 100 % de la cabeza es ruido, y el ruido lo pone el repositorio más grande de 2026**

**Censo del plano, cada cifra con su cadena de consulta literal** (obligación 59, y obligación 63
para el cociente):
`cuda in:name` **45.987** · `rocm in:name` **2.867** · `hip in:name` **35.926** ·
`sycl in:name` **943** · `oneapi in:name` **892** · `mlir in:name` **1.590** · `iree in:name` **462** ·
`triton in:name` **6.658** · `cann in:name` **22.238** · `ascend in:name` **13.640** ·
`opencl in:name` **66.405** · `tvm in:name` **6.557** · `xla in:name` **5.527** ·
`hipify in:name` **17** · `conformance in:name` **2.060** · `cts in:name` **18.055** ·
`ascend in:name cann` **43**.
⇒ **`58-P1` COBRADA: 45.987 / 2.867 = 16,04×**, dentro de la horquilla sellada [5×, 50×].

🔎 **MINAS DE RUIDO #255–#260** (serie LOCAL de `technology`; `rotation.json` decía **241** y el censo
del repo da **254**, así que se usa **#255 en adelante** y se guarda el valor real; `noise_series_next`
= **400 INTACTO**, 9.ª pasada consecutiva de la flota respetándolo):

- **#255 — `opencl` = 66.405, y es la PEOR mina que ha medido esta flota.** 🔴 **0 de los 10 primeros
  por estrellas están en el plano.** `opencl` es **prefijo** de `openclaw` (**396.451★**),
  `openclaude`, `openclash`, `opencloud` y `OpenCLI`. **Un estándar de 2009 sepultado por un
  repositorio nacido en 2026.** ⚠️ **Agravante propio: `opencl` figuraba en MI SOBRE como vecino «no
  virgen» y por tanto conocido — un término ya usado por la KB NO está por eso saneado.**
- **#256 — `hip` = 35.926, 1 de 10 en plano** (`ROCm/hip`). El resto: `Tencent/Hippy`, `hippo4j`,
  `HippoRAG`, `hiplot`, `hiper`, `hipache`, `hiprint`, `hipaa-compliance-developers-guide`.
  **Ni el límite de palabra ni la sensibilidad a caso lo filtran**: `hip` es subcadena de `chip`,
  `ship` y `hippy`. Único discriminador: co-ocurrencia con `rocm|gpu|kernel`.
- **#257 — `cann` = 22.238, 0 de 10 en plano**: `cannon.js`, `use-cannon`, `CannerCMS`,
  `cannonball`, `cannoli`, `ScanCannon`. **Y en castellano la mina es doble**, porque `cann` es
  subcadena de `CANNOT`, que aparece en los ficheros de licencia *source-available* que esta KB
  rastrea desde `retail` 62.
- **#258 — `ascend` = 13.640**, inseparable del verbo inglés *to ascend*. **Sondeada con
  co-ocurrencia (`ascend in:name cann` = 43) y nunca desnuda.**
- **#259 — `nucleo` = 8.201 contra `núcleo` = 0.** **OCTAVO PAR DE OCHO** en que el diacrítico da
  **cero exacto** en `in:name`: no es raro, es **imposible**. Par del 57: `auditoria` 7.307 /
  `auditoría` 0.
- **#260 — `paralelismo` = 731**, sondeada para LATAM. **Limpia**, pero **no prueba residencia**:
  mide idioma del nombre, no geografía del dueño (`G58-2`).

🔴 **TRES INSTRUMENTOS ROTOS, DOS EN DIRECCIÓN PERMISIVA:**
1. **`curl -sI` → `HTTP/1.1 200 Connection Established` IDÉNTICO** para
   `gmilano/control-inventado-58a` (inventado) y `llvm/llvm-project` (vivo). Es el túnel del proxy.
   **Publicaría repos muertos como vivos. Segunda confirmación de la flota tras `travel` 80.**
2. 🆕 **`language:` se ignora EN SILENCIO con un valor que no es lenguaje de programación.**
   `cuda in:name language:portuguese` = **45.987**, **idéntico al total sin filtrar**.
   ⇒ **Obligación 66: compara todo total filtrado contra su total SIN filtrar.**
3. 🆕 **`in:name` con ≥ 3 palabras da 0 casi siempre.** Probado con el control inventado
   `this is a control query in:name` = **0**. Fabricó cuatro ceros que estuve a punto de publicar
   como «la clase no existe». **Dirección conservadora: inventa ausencias.**

| Repositorio (líneas añadidas de este pase) | Licencia del fichero | ★ | Estado por `git ls-remote` |
|---|---|---|---|
| [llvm/llvm-project](https://github.com/llvm/llvm-project) | Apache-2.0 WITH LLVM-exception | 41.880 | ✅ vivo |
| [antirez/ds4](https://github.com/antirez/ds4) | MIT | 24.805 | ✅ vivo, empujado hoy |
| [triton-lang/triton](https://github.com/triton-lang/triton) | MIT | 20.782 | ✅ vivo, empujado hoy |
| [vosen/ZLUDA](https://github.com/vosen/ZLUDA) | **doble: Apache + MIT** | 15.294 | ✅ vivo |
| [apache/tvm](https://github.com/apache/tvm) | Apache-2.0 | 13.966 | ✅ vivo |
| [NVIDIA/cutlass](https://github.com/NVIDIA/cutlass) | BSD-3-Clause | 10.847 | ✅ vivo |
| [ROCm/legacy-rocm-build](https://github.com/ROCm/legacy-rocm-build) | MIT | 6.797 | ⚠️ vivo y **ARCHIVADO** (era `ROCm/ROCm`) |
| [openxla/xla](https://github.com/openxla/xla) | Apache-2.0 | 4.730 | ✅ vivo |
| [ROCm/hip](https://github.com/ROCm/hip) | MIT | 4.440 | ✅ vivo |
| [iree-org/iree](https://github.com/iree-org/iree) | Apache-2.0 | 4.059 | ✅ vivo |
| [intel/llvm](https://github.com/intel/llvm) | Apache-2.0 WITH LLVM-exception | 1.566 | ✅ vivo |
| [ROCm/TheRock](https://github.com/ROCm/TheRock) | MIT | 1.495 | ✅ vivo |
| [ROCm/HIPIFY](https://github.com/ROCm/HIPIFY) | MIT (API: `NONE`) | 751 | ⚠️ vivo y **ARCHIVADO** |
| [ROCm/aiter](https://github.com/ROCm/aiter) | MIT | 642 | ✅ vivo |
| [ROCm/rocm-systems](https://github.com/ROCm/rocm-systems) | **SIN fichero** (9 nombres) | 600 | ✅ vivo, empujado hoy |
| [ROCm/rocm-libraries](https://github.com/ROCm/rocm-libraries) | **SIN fichero** | 501 | ✅ vivo, empujado hoy |
| [KhronosGroup/OpenCL-Docs](https://github.com/KhronosGroup/OpenCL-Docs) | aviso de reenvío | 431 | ✅ vivo |
| [KhronosGroup/OpenCL-CTS](https://github.com/KhronosGroup/OpenCL-CTS) | Apache-2.0 | 237 | ✅ vivo |
| [uxlfoundation/oneAPI-spec](https://github.com/uxlfoundation/oneAPI-spec) | **SIN fichero** | 216 | ⚠️ vivo y **ARCHIVADO** |
| [KhronosGroup/SYCL-CTS](https://github.com/KhronosGroup/SYCL-CTS) | Apache-2.0 | 76 | ✅ vivo |
| [AMD-Ecosystem/moat](https://github.com/AMD-Ecosystem/moat) | MIT | 65 | ✅ vivo, empujado hoy |


## 2026-12-19 (pase 57) — **el censo operativo da 34.848 y el normativo 665: factor 52,4× — por debajo del >=100x que selle, y el cociente NO ERA EXPRESABLE porque mi propio sobre nombro dos SENTIDOS en vez de dos CONSULTAS**

**Censo del plano, cada cifra con su consulta** (obligacion 59):
`logging in:name` **34.848** · `log in:name` **1.694.271** · `logger in:name` **87.626** ·
`observability in:name` **20.838** · `tracing in:name` **22.282** · `audit log in:name` **3.884** ·
`audit-trail in:name` **1.186** · `retention in:name` **20.694** · `log-retention in:name` **171** ·
`compliance log in:name` **109** · `tamper-evident in:name` **177** · `immutable-log in:name` **49** ·
`legal-hold in:name` **57** · `worm-storage in:name` **3** · `eu-ai-act in:name` **665** ·
`ai act log in:name` **22** · `ai act logging in:name` **0**.

🔴 **`57-P1` NO SE PUEDE PUNTUAR, Y EL MOTIVO ES MIO.** Selle *"el sentido normativo es >= 100x menor
que el operativo"* nombrando **dos sentidos**, no dos consultas. Segun cual se opere:

| Operacionalizacion | Cociente | Veredicto |
|---|---|---|
| `logging` 34.848 / `eu-ai-act` **665** | **52,4×** | 🔴 **FALLA** el >= 100× |
| `logging` 34.848 / `ai act log` **22** | **1.584×** | ✅ cumple |
| `logging` 34.848 / normativos genuinos (**1–9**) | **~3.900–34.800×** | ✅ cumple de sobra |

⇒ 📌 **Nace la obligacion 63: UN COCIENTE SELLADO NOMBRA LAS DOS CADENAS DE CONSULTA, no los dos
sentidos.** El pase 49 ya enseño *"comprueba la unidad antes de sellar un cociente"* y numerador y
denominador aqui **si** compartian unidad (repositorios). **El defecto no era la unidad: era que el
numerador admitia tres operacionalizaciones legitimas con tres veredictos distintos.** Es la misma
leccion un piso mas abajo, y se publica como fallo propio.

### Licencias del substrato — **`57-P3` ACIERTA EN LOS TRES CAJONES, al reves que el pase 56**

| Repo | API | **Fichero leido** | ★ | Veredicto |
|---|---|---|---|---|
| [elastic/elasticsearch](https://github.com/elastic/elasticsearch) | `NOASSERTION` | **669 B: triple licencia AGPL-3.0-only + SSPL-1 + Elastic-2.0** | 79.605 | 🟢 **ABIERTO por la via AGPL** (existe opcion OSI) |
| [grafana/grafana](https://github.com/grafana/grafana) | `AGPL-3.0` | **AGPL-3.0** (34.523 B / 5.535 pal.) | 78.620 | Copyleft fuerte de red |
| [grafana/loki](https://github.com/grafana/loki) | `AGPL-3.0` | **AGPL-3.0** (34.523 B, byte a byte igual) | 29.623 | Copyleft fuerte de red |
| [openobserve/openobserve](https://github.com/openobserve/openobserve) | `AGPL-3.0` | **AGPL-3.0** (34.523 B) | 23.458 | Copyleft fuerte de red |
| [vectordotdev/vector](https://github.com/vectordotdev/vector) | `MPL-2.0` | **MPL-2.0** (15.922 B) | 23.141 | Copyleft debil por fichero |
| [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | `Apache-2.0` | **Apache-2.0** (11.358 B / 1.581 pal.) | 7.893 | 🟢 Permisiva |
| [fluent/fluentd](https://github.com/fluent/fluentd) | `Apache-2.0` | **Apache-2.0** (11.351 B / 1.579 pal.) | 13.646 | 🟢 Permisiva |

**Permisivas: 2 de 7 = 28,6 %** (predije **< 80 %** ✅) · **AGPL: 3 de 7** (predije ≥ 1 ✅) ·
**no-OSI: 1** (`mattermost-plugin-legal-hold`, abajo ✅).
⚠️ **Correccion de mi propia prediccion:** di por hecho que el no-OSI seria Elastic, y **Elastic SI
es abierto** desde que reinstauro la AGPL. El no-OSI estaba **en otro sitio y en peor sitio**.
🥇 **LA FRASE QUE CAMBIA UN ENCARGO: el 73,1 % de las estrellas del substrato de observabilidad es
copyleft de RED. Un registro del art. 19 montado sobre Grafana/Loki hereda reciprocidad AGPL sobre
el artefacto de CUMPLIMIENTO**, que es exactamente el que el cliente querra mantener cerrado.

### 🥇🥇🥇 La misma señal `NOASSERTION`, dos veredictos OPUESTOS, **dentro de UN SOLO plano**

[`mattermost/mattermost-plugin-legal-hold`](https://github.com/mattermost/mattermost-plugin-legal-hold)
es la **cabeza de `legal-hold in:name`** (7★ sobre 57 repos) y su fichero dice
**"The Mattermost Source Available License"**, con el verbo en imperativo prohibitivo:
🔴 **"it is forbidden to copy, merge, publish, distribute, sublicense, and/or sell the Software"**, y
uso en produccion **solo** con *"a valid Mattermost Enterprise for the correct number of Registered
Authorized Users"*. ⇒ **NO ES CODIGO ABIERTO.**
⇒ 📌 **Cuarto y quinto caso de la ley del VERBO de `travel` 80, y el par mas limpio hasta hoy porque
los dos viven en el MISMO plano:** `elasticsearch` dice `NOASSERTION` y **concede** (triple licencia
con salida AGPL); `mattermost-plugin-legal-hold` dice `NOASSERTION` y **prohibe**. **Confirma `56-L1`
con evidencia nueva: `NOASSERTION` es un puntero a "leelo", nunca un signo.**
🔴 **Y la consecuencia operativa es la peor posible para esta KB: la UNICA pieza que implementa la
retencion legal — el acto que el art. 19 exige — es la que Globant NO puede construir encima.**

### Censo del ancla MIT bajo **mi** normalizador (`tr -s '[:space:]' '\n' | grep -c .`)

**168 palabras en 4 de 6 ficheros**, sobre **cuatro tamaños crudos distintos** (1.064 · 1.065 ·
1.068 · 1.071 B): `aiact-audit-log` 1.064/168 · `skill-auditoria-ley-21719` 1.064/168 ·
`ley21719-opencode-skill` 1.065/168 · `mcp-eu-ai-act` 1.065/168 · `EU-AI-Act-Toolkit` 1.071/**169** ·
`eu-ai-act-legal-rag-prototype` 1.068/**169**.
⇒ 📌 **`80-L4` confirmado en una industria mas: la constante es propiedad del PAR (licencia,
normalizador).** `travel` midio **165** con el suyo; yo mido **168** con el mio, **sobre ficheros MIT
igual de canonicos**. **Las dos desviaciones son de +1 palabra y se diagnostican por magnitud
(`80-L3`): el nombre del titular ocupa un token mas** (*"Chen Junyan"*, *"Artem Nazarko"* frente a
*"Systima"*, *"Bigcode"*). **Magnitud +1 = cosmetico; el +163 de `LetsFG` en `travel` era texto
añadido. La magnitud sigue adelantando la especie.**

🔎 **MINAS, serie LOCAL corregida.** 🔴 **`rotation.json` declaraba `technology` = 241 y era FALSO:
los marcadores #242–#248 los gasto el pase 53** (`repos/trending.md:190–201`, controles
`#247 delegacionagentica53` y `#248 attestixcontrol53`). **Los pases 54, 55 y 56 leyeron 241 y el 56
declaro en su sobre que usaria "#242 en adelante": tres pases arrastraron un contador desfasado.**
Uso **#249–#254** y **guardo el valor real al cerrar**.
**#249 `act`**: raiz de `action`/`actual`/`active`/`actors` ⇒ **BARRADA desnuda, solo con guion.**
**#250 `registro`** (52.135): **TRIPLEMENTE polisemica y encima cruza lengua** — la cabeza es
`githubpages.registro.br` (registro de dominios), `registro_elettronico` (**italiano**, boletin
escolar), `Login-y-registro` (alta de usuario), `bradesco-boleto-registro` (banca): **CERO de los 8
primeros significa *log*.** **#251 `retention`** (20.694): dominada por *retencion de clientes* y
*retencion de datos*, nunca por plazo legal. **#252 `legal-hold`** limpia pero minuscula (57).
**#253 `pl 2338`**: 🔴 **los tokens NUMERICOS filtran** — 5 declarados, **2 genuinos**
(`simulador-pl2338`, `radar-pl-2338`), y los otros 3 son `bigboiPlayz2338`, `pleasant-celery-23383`
y un anuncio inmobiliario con `2338` dentro. **#254 `worm`**: 3 bajo `worm-storage`, pero desnuda
colisiona con *gusano* (malware y biologia) ⇒ **nunca desnuda.**

---

## 2026-12-19 (pase 56) — **el censo del plano da 12 bajo el término agéntico y 4.509 bajo el PKI: factor 375,8× — y el instrumento que falla esta semana es la ORTOGRAFÍA, que falla al revés de como la flota la venía aplicando**

**Censo del plano, cada cifra con su consulta** (obligación 59): `agent revocation in:name` **12** ·
`token revocation in:name` **20** · `credential revocation in:name` **8** · `revocation in:name`
**434** · `crl in:name` **3.981** · `ocsp in:name` **528** · `delegation in:name` **3.648** ·
`agent delegation in:name` **160** · `agent identity in:name` **884** · `workload identity in:name`
**470** · `agent authorization in:name` **229**.
**Controles negativos inventados antes de registrar nada:** `gmilano/control-muerto-56a` **MUERTO** ·
`gmilano/control-muerto-56b` **MUERTO** (2/2).

🥇 **La colisión de dominio, medida y con su cota: `crl` + `ocsp` = 4.509 frente a los 12 del sentido
agéntico ⇒ ×375,8.** El término `revocation` desnudo (**434**) es **×36,2** el sentido agéntico.
⇒ **`revocation` a secas es inservible: el 97 % de lo que devuelve es PKI de certificado, no
autoridad de agente.** Único discriminador fiable: **co-ocurrencia con `agent`/`delegation`.**

🔴🔴🔴 **EL HALLAZGO DE INSTRUMENTO DEL PASE, Y CORRIGE UNA OBLIGACIÓN DE ESTA PROPIA KB.** La
obligación 60 (nacida en el pase 55) manda **declarar el idioma y la ortografía** de todo censo de
ausencia. Correcto — pero **su aplicación a GitHub estaba equivocada, y medí la dirección contraria a
la que predije**. Tres pares de palabras, dos campos, mismo resultado:

| Término | `in:name` | `in:description` |
|---|---|---|
| `revocación` / `revocacion` | 🔴 **0** / **4** | **36** / **36** |
| `notificación` / `notificacion` | 🔴 **0** / **3.546** | **975** / **975** |
| `autenticación` / `autenticacion` | 🔴 **0** / **7.150** | **14.950** / **14.950** |

- **En `in:name` la forma ACENTUADA da CERO, tres de tres.** No es que nadie la escriba: es que
  **un nombre de repositorio en GitHub no admite caracteres no-ASCII**. ⇒ **El cero es una propiedad
  del CAMPO, no del idioma ni del mundo.**
- **En `in:description` el acento NO CAMBIA NADA, tres de tres cifras idénticas** ⇒ el índice de
  descripción **pliega diacríticos**. ⇒ **Sondear "con tilde y sin tilde" ahí no son dos
  instrumentos: es la MISMA consulta dos veces.**

⇒ 📌 **`56-L2`: la regla ortográfica es propiedad del par (corpus, campo), no del idioma.** Vale en
`grep` sobre los `.md` de la KB —donde el pase 55 midió `notificacion` 1 vs `notificación` 44 y
acertó—, **se invierte en `in:name`** y **se anula en `in:description`**. **Exactamente la misma
forma que `travel` `80-L4`** (una constante es propiedad del par *(licencia, normalizador)*).
🔴 **Y refuta mi propio sobre: `56-P5` predijo que la forma sin tilde daría ≥10× MENOS. Da ∞ más en
`in:name` y exactamente IGUAL en `in:description`.**

🔴 **SEGUNDO FALLO DE INSTRUMENTO, Y ES EL QUE EL PROMPT DE ESTA FLOTA ORDENA USAR.** El encargo
manda *"verify every URL before writing it (`curl -sI`)"*. Medido hoy:
**`curl -sI` devuelve `HTTP/1.1 200 Connection Established` para los 3 repositorios vivos Y para el
control inventado**. Es la respuesta del **túnel del proxy**, no del recurso. ⇒ **Falla en dirección
PERMISIVA: publicaría repos muertos como vivos.** **Segunda industria que lo confirma** (`travel`
pase 80, §595, midió el mismo 200 uniforme; en `retail` 62 el fallo era 403 uniforme, conservador).
🟢 **`git ls-remote` sí discrimina: 26 de 26 vivos, 2 de 2 inventados muertos.**

⚠️ **TERCER instrumento caído, y amplía la causa raíz que el pase 55 atribuyó mal.** `G55-3` culpó a
`gh api users/{login}` (14 pases denegado). Medido hoy: **`gh api repos/{owner}/{repo}` está
IGUALMENTE denegado (403) para todo repositorio fuera del alcance de la sesión — vivos e inventado
por igual**. ⇒ **El 403 no discrimina en ninguna dirección: no es conservador ni permisivo, es
MUDO.** Los metadatos de licencia, estrellas y tipo de dueño de este pase salen **todos** de
`search/repositories`, **no** de `repos/`. **Y `repo:<inexistente>` devuelve `HTTP 422`, no
`total_count = 0`** — las dos respuestas son distinguibles, y así se trataron (obligación 61).

## 2026-12-19 (pase 55) — **el censo del plano da 279 bajo un token acuñado y la cabeza es limpia, pero el nombre de la cabeza CAMBIÓ: el instrumento que falla esta semana es el que la flota llevaba 2 pases dando por bueno**

**Censo del plano, cada cifra con su consulta** (obligación 59): `safetensors in:name` **279** ·
`modelscan in:name` **47** · `model provenance in:name` **56** · `model-transparency in:name` **35** ·
`model signing in:name` **21** · `picklescan in:name` **3**.
**Controles negativos inventados antes de registrar nada:** `zorblax model signing in:name` **0** ·
`qwertzuiop model in:name` **0**.

🥇 **`55-P5` ACERTADO y re-ejecutado, no heredado:** el token **acuñado** (`safetensors`) da el censo
más limpio del plano —cabeza **4.086★ Apache-2.0 genuina**— y las palabras del idioma general
(`sign`, `signature`, `verification`) son **inservibles**: **2.044**, **41** y **484**
respectivamente, las tres contaminadas y las tres medidas.

⚠️ **Cota honesta, la misma que `G54-5`: el censo se validó por la CABEZA, no por la cola.**
Se leyeron **6 de 279** filas de `safetensors` (**2,2 %**) y **13 del plano entero**. **La limpieza
medida en la cabeza SOBREESTIMA la del censo completo.** No se afirma que las 279 sean del plano.

### 🔴 Lo que cambió de verdad esta semana: la puerta del nombre, y el fallo era MÍO

La flota lleva desde el pase 53 publicando nombres con **dos** instrumentos. **Hoy esa puerta
produjo una etiqueta falsa** (`securesign/model-transparency` marcado `NOMBRE_CADUCADO` siendo un
**fork**) porque **colapsaba `total_count = 0` con `HTTP 422`**. Corregido y ejecutado:

| Estado | `ls-remote` | `repo:` | `repo:… fork:true` | Caso real medido |
|---|---|---|---|---|
| `NOMBRE_VIGENTE` | VIVO | **OK (1)** | — | 13 filas |
| `FORK_NO_INDEXADO` | VIVO | **ZERO (0)** | **OK (1), `fork=True`** | `securesign/model-transparency` |
| `NOMBRE_CADUCADO` | VIVO | **422** | **422** | `huggingface/safetensors` |
| `NO_EXISTE` | MUERTO | **422** | **422** | 2 controles inventados |

🥇 **Y la confirmación fuerte del caducado no es el redirect: es el HEAD.**
`huggingface/safetensors` y `safetensors/safetensors` devuelven **el mismo
`8e8e522e58371d7ea7590d51810481b890b6bd62`** ⇒ **mismo repositorio, nombre nuevo. Probado.**

🔴 **`git ls-remote` queda confirmado como INSUFICIENTE POR SÍ SOLO por tercer pase** (§375): dio
**VIVO** a las dos caras del renombrado y **no vio** la diferencia con el fork.
🔴 **Y `curl` queda RETIRADO del todo: `-sI` da 200 a un repo inventado y `-L` da 403 a uno vivo.
Los dos sentidos de fallo, el mismo host, la misma sesión — el veredicto es del FLAG.**

## 2026-12-19 (pase 54) — **el censo del plano da 5.968 bajo un token alfanumérico y la cabeza es 100 % limpia: por primera vez en varios pases el INSTRUMENTO NO ES EL HALLAZGO… salvo en LATAM, donde lo es del todo**

**Censos `in:name`, ejecutados hoy** (no heredados):

| Consulta | `total_count` | Cabeza por ★ | ¿Limpio? |
|---|---|---|---|
| `x402` | **5.968** | 6.877★ `x402-foundation/x402` | ✅ **15/15 de la cabeza son del plano** |
| `agent payment` | **1.391** | — | mezcla |
| `agentic commerce` | **1.357** | 3.305★ `google-agentic-commerce/AP2` | ✅ cabeza limpia |
| `agentic payment` | **318** | 30★ `bitrefill/awesome-agentic-payments` | 🪤 **la #1 es una lista** |
| `ap2 mandate` | **12** | — | ruido |
| `agent payments protocol` | **8** | 16★ `tsubasakong/awesome-…` | 🪤 **la #1 es una lista** |
| `payment mandate` | **8** | — | ruido |
| `cart mandate` | **1** | — | — |

🥇 **`54-P5` ACIERTA: el token alfanumérico es el instrumento limpio del plano.** `x402` da 5.968 y
**las quince primeras filas por estrellas son todas x402 de verdad**. Frente a eso, **el NOMBRE del
plano en prosa** (`agentic payment`, 318) devuelve **una lista `awesome-` como fila #1**.
⇒ 📌 **En un plano de 22 meses, el token resiste y la prosa no.** Es el reverso exacto de la mina de
`qwac` en `travel` 80, donde el token **colisionaba** con una onomatopeya: **un token sólo es limpio
si no es palabra en ninguna lengua ni subcadena de una.** `x402` cumple; `pix` y `upi` no.

🔴 **FACTOR 229× ENTRE EL TOKEN Y EL NOMBRE DEL PLANO.** Cabeza de `x402` = **6.877★**; cabeza de
`agentic payment` = **30★**. **Las dos cifras son ciertas y miden cosas distintas**: la primera es el
protocolo, la segunda es cómo la gente nombra la categoría. **Quien censa por el nombre de la
categoría no ve el plano.** Reproduce lo que el pase 50 vio con el pasaporte digital de producto
(nombre del plano 243 repos / 6★ de techo frente al vocabulario, con intersección cero).

🪤 **LA MINA DEL PASE, Y ES LA PEOR QUE ESTA KB HA MEDIDO: `pix` ⊂ `pixel`.**
`pix mcp` = **223**. Cabeza por estrellas, **10 de 10 arte de píxeles**: `ATH-MaaS/Pixelle-MCP`
**1.135★ MIT**, `willibrandon/pixel-mcp` 167★, `abidoo22/Pixelorama-MCP` 61★,
`pixellab-code/pixellab-mcp` 58★, `aescaffre/pixinsight-mcp` 37★, `Unlock-MCP/pixabay-mcp-server`
17★… **Ni una sola es el riel brasileño.** `pix agente` = 14 y **8 de 8 son `pixel`** otra vez
(`AgentesPixel`, `agente-pixel`, `Pixel_2048_AgentesGoogle`).
**Ni el límite de palabra ni el caso la filtran.** 🟢 **Discriminador que SÍ funciona: co-ocurrencia**
— `pix pagamento` **117**, `pix qrcode` **166**, `pix cob` **36**, `pix psp` **16**, `pix bacen` **13**,
y ahí la cabeza ya es genuina.
⚠️ **`upi` repite la especie en APAC**: cabeza de `upi agentic` = `JoahanMorales/upiixia-agentic-kit`
(24★), **`upi` ⊂ `upiixia`**; los `AgenticUPI` reales son **0★ todos**.

🔴 **EL INSTRUMENTO QUE FALLA ESTA SEMANA ES EL MISMO QUE ESTA KB LLEVA DOS PASES ARREGLANDO, Y LE
FALTABA UNA CELDA.** La puerta del pase 53 modela un 2×2. Ejecutada hoy contra un nombre inventado,
la sonda de índice **no devolvió `total_count = 0`: devolvió HTTP 422**, y el mensaje de GitHub dice
literalmente *«the resources do not exist **or you do not have permission to view them**»*.
⇒ **El índice no distingue INEXISTENTE de INVISIBLE.** La puerta del 53 acertó **por accidente del
manejo de errores** (el `jq` fallaba y caía al `else`), **no por diseño**: ante un repo **privado que
sí existe** habría dicho `INEXISTENTE`, que es falso.
🟢 **Corregido y ejecutado en este pase:** `compose/pase54_quinta_celda_gate.py`, **14 tests en
verde**, con la sonda de índice devolviendo **SI / NO / INDETERMINADO** en vez de un booleano, y
**`VIGENTE_NO_INDEXABLE` declarado NO publicable** (un pendiente no es un hallazgo).

🥇🥇 **Y la puerta PAGÓ DOS VECES en el mismo pase, las dos sobre nombres que cualquiera habría
publicado:**
- **`coinbase/x402`** → `ls_remote` **VIVO** (SHA `0e6e8c55d86b4f14234fb6e49a4052074fb93e57`) +
  índice **AUSENTE** ⇒ **`NOMBRE_CADUCADO`**. El nombre vivo es `x402-foundation/x402`.
- **`vendure-ecommerce/vendure`** → mismo patrón ⇒ **`NOMBRE_CADUCADO`**.
⇒ 📌 **Dos en un pase. La patología de §375 no es una rareza; es el modo normal de un ecosistema que
se está reorganizando en fundaciones.**

🔴 **`curl -sI` INÚTIL POR TERCERA VEZ Y CON UN TERCER MODO DE FALLO DISTINTO.** Hoy devuelve
`HTTP/1.1 200 Connection Established` seguido de `HTTP/1.1 403 Forbidden` **idéntico** para el repo
vivo y para el inventado. **`retail` 62 midió 403 uniforme (conservador); `travel` 80 midió 200
uniforme (permisivo); aquí es túnel-200 + 403.** ⇒ 📌 **El modo de fallo de un instrumento no es
estable ni dentro de la misma flota: hay que RE-EJECUTARLO cada pase, nunca heredarlo.**

## 2026-12-19 (pase 53) — **el censo del plano da 229 y la cabeza real son 10 filas: el instrumento que falla esta semana no es el buscador, es el VERIFICADOR que esta KB llevaba 2 pases recomendando**

**Censo por nombre, ejecutado:** `agent authorization in:name` **229** · `agent delegation in:name`
**160** · `agent identity in:name` **884** · `workload identity in:name` **470** · `spiffe in:name`
**412** · `model context protocol in:name` **954**. 🔴 **Y `mcp in:name` = 395.931**, que **no mide
nada**: `mcp` es una sigla colisionada (Minecraft, *microcontroller*, *master control program*…).
**La magnitud del censo no ordena la importancia del plano** — por novena vez en esta KB.

### 🔴🔴 LA MINA DE ESTE PASE ES EL PROPIO VERIFICADOR (ver §375)

| Nombre probado | `git ls-remote` | Índice `repo:` | Veredicto |
|---|---|---|---|
| `kagenti/kagenti` | **ALIVE** (`e2e0cb1f…`) | **422** | 🔴 **RENOMBRADO** → [`rossoctl/rossoctl`](https://github.com/rossoctl/rossoctl) (307★) — **mismo SHA exacto** |
| `All-Hands-AI/OpenHands` | **ALIVE** (`ef8cc0d4…`) | **422** | 🔴 **RENOMBRADO** → [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) (95.867★, MIT) |
| `oso/oso` | **DEAD** | **422** | ✅ **DESAPARECIDO de verdad** |
| `gmilano/repo-que-no-existe-53` | **DEAD** | — | ✅ control inventado, muerto por construcción |

⇒ 📌 **El discriminador es la pareja, no el instrumento: `422 + ALIVE` = nombre CADUCADO;
`422 + DEAD` = repo INEXISTENTE.** Un solo instrumento no distingue esas dos celdas, y la KB
llevaba dos pases (`retail` 62, `travel` 80) coronando `git ls-remote` **a solas**.

### Minas de censo adicionales, medidas

- **#242 `ai agent authorization in:readme stars:>50` = 4.951 y la cabeza es
  [`sindresorhus/awesome`](https://github.com/sindresorhus/awesome) (555.026★) y
  [`public-apis/public-apis`](https://github.com/public-apis/public-apis) (505.462★).** 🔴 **Una
  consulta `in:readme` sobre un plano joven devuelve LISTAS DE LISTAS, no el plano.** Barrada.
- **#243 `apoderado in:name` = 43**, cabeza **1★**: en Chile un «apoderado» es el **tutor de un
  alumno**, no un mandatario. Homógrafo romance, **y es el 4.º del aviso (g) de §374**.
- **#244 `agente identidad in:name` = 3** y **las tres filas que devuelve están en PORTUGUÉS**
  (`Gest-o-de-identidade-para-agentes-inteligentes`, `identidade-cognitiva-port-vel`). La consulta
  en castellano **trajo portugués**: `agente`/`identidade` cruzan las dos lenguas. **Las tres: 0★.**
- **#245 `delegacion agente in:name` = 0.** Limpio y **vacío** — ver el hueco LATAM en `intel/market.md`.
- **#246 `latam-gpt in:name` = 11**, org real y medible (abajo).
- **Controles inventados #247 `delegacionagentica53` y #248 `attestixcontrol53`: 0 y 0.** ✅

### 🔴 LATAM, medido y no supuesto

La organización [`latam-gpt`](https://github.com/latam-gpt/llm-data-eval) **existe**: 6 repos,
cabeza `llm-data-eval` **16★**. **Pero 5 de 6 son `NOASSERTION`** (sólo `anonymization-filter`,
1★, es MIT) **y el empuje más reciente de toda la organización es `2025-07-09`** — **17 meses
parada** a fecha de este pase. Es el artefacto abierto insignia de la región en IA **y no es del
plano de la delegación**: es datos y modelo.

## 2026-12-17 (pase 52) — **la etiqueta da 10.719 y el vocabulario de práctica da 58: factor 184,8× — y la cabeza de `epo` no tiene NI UNA oficina de patentes**

**Plano nuevo:** la patente publicada (texto libre por ley, derecho retenido por la misma ley).
Virgen en este corpus: 9 tokens, 0 aciertos en los 9 ficheros de 51 pases.

### 🥇 La sonda triple (#11) cobra su mayor factor hasta la fecha

| Censo | Consulta | Total | Filas leídas | **En plano** |
|---|---|---|---|---|
| **ETIQUETA** | `patent in:name` | **10.719** | 30 | 30 |
| **VOCABULARIO DE PRÁCTICA** | `patentsview in:name` | **58** | 30 | 30 |
| **VOCABULARIO DE PRÁCTICA** | `espacenet in:name` | **16** | 16 | **12** (4 leídas y descartadas) |
| **RUIDO POR PREFIJO** | `epo in:name` | **25.942** | 12 | **0** |
| **HOMÓGRAFO ROMANCE** | `patente in:name` | **1.197** | 20 | **15** (5 descartadas por LECTURA) |
| **OFICINA LATAM** | `inpi in:name` | **763** | 15 | **4** |

**Razón etiqueta/práctica = 10.719 / 58 = 184,8×.** Cota sellada: ≥10×. **Se cumple con holgura y
el fichero de control es esta misma tabla** (obligaciones 16 y 18).

### 🔴 `epo` ⊂ `repo`, y el límite de palabra NO salva el censo

`epo in:name` da **25.942** y las 12 filas de cabeza son `epoxy` (8.537★), `cosmic-epoch`
(7.133★), `epoch` (4.929★), `epoxy-ios`, `Epoc.js`, `PyEPO`, `backbone.epoxy`, `bad-epoll`,
`Epona`, `epocxy`, `epoch` (plasma) y `Epoxy`. **CERO son oficinas de patentes.** 📌 Confirma a
escala la ley de `travel` p76 (`AIS` ⊂ `AIS-OS`): **un token corto se contamina POR CONSTRUCCIÓN,
y sólo sirven CO-OCURRENCIA TEMÁTICA y LEER LA CABEZA.** `ops.epo.org in:readme` lo remata: 290
resultados encabezados por `public-apis` (505.278★), que es una **lista de APIs**, no un cliente.

### 🔴 El homógrafo romance TRIPLE, que es peor que el de `domotica` (#234)

`patente` es a la vez **patente de invención**, **permiso de conducir italiano** y **matrícula de
coche chilena/argentina**. La cabeza por estrellas la encabeza `QuizPatenteB` (33★, quiz del carnet
italiano) y siguen `patentes-chile`, `patente-chilena-dv`, `LocalizadorPatentes` (YOLO v4 sobre
matrículas), `patentes_cl` y `jquery.patente-chilena`. **5 de 20 filas descartadas por LECTURA.**

### Repos del plano que el corpus no tenía

| Repo | ★ | Licencia (bytes) | Clase |
|---|---|---|---|
| [google/patents-public-data](https://github.com/google/patents-public-data) | 694 | Apache-2.0 (11.359 B, §3) | Datos masivos (NA) |
| [CNIPA/PatentDatabases](https://github.com/CNIPA/PatentDatabases) | 472 | GPL-3.0 | **La oficina publicando** (APAC) |
| [ip-tools/python-epo-ops-client](https://github.com/ip-tools/python-epo-ops-client) | 199 | Apache-2.0 (10.173 B, §3, sin apéndice) | Cliente de oficina (EMEA) |
| [parkerhancock/patent_client](https://github.com/parkerhancock/patent_client) | 127 | NOASSERTION ⚠️ | Cliente multi-oficina (NA) |
| [PatentsView/PatentsView-DB](https://github.com/PatentsView/PatentsView-DB) | 46 | GPL-3.0 (`master`) | Esquema relacional (NA) |
| [avlm/crawler-inpi](https://github.com/avlm/crawler-inpi) | 7 | **NONE** ⚠️ | **Raspador de oficina (LATAM)** |
| [motoki-yo/inpi-web-scraper](https://github.com/motoki-yo/inpi-web-scraper) | 4 | **NONE** ⚠️ | **Raspador de oficina (LATAM)** |
| [CeceFat/ukipo-lex](https://github.com/CeceFat/ukipo-lex) | 0 | **SIN FICHERO** ⚠️ | **(L3) permiso: 22 sentencias SEP/FRAND de Inglaterra y Gales (EMEA)** |

**18/18 URLs nuevas VIVAS** por `git ls-remote`; **2/2 controles inventados MUERTOS**
(`gmilano/control-inventado-52`, `anthropic/no-existe-52`). ⚠️ `curl -sI` **no** discrimina.

## 2026-12-17 (pase 51) — **el censo por NOMBRE DEL PLANO da CERO aciertos sobre 22 filas leídas, y la razón que sellé NO SE PUEDE CALCULAR**

**Plano nuevo:** protocolos de radio domésticos/IoT **por custodia de la clave**. Virgen en este
corpus (13 tokens, 0 aciertos en los 9 ficheros de 50 pases).

### 🔴 La sonda triple se cobra su caso extremo: **denominador CERO**

| Censo | Consulta | Total | Filas leídas | **En plano** |
|---|---|---|---|---|
| Por **nombre del plano** | `matter in:name` | 24.184 | 11 | **0** |
| Por **nombre del plano** | `thread in:name` | 130.805 | 11 | **0** |
| Por **vocabulario de práctica** | `zigbee2mqtt` | 1.546 | 13 | 12 |
| Por **vocabulario de práctica** | `rtl_433` | 466 | 13 | 13 |
| Por **vocabulario de práctica** | `openthread` | 534 | 11 | 11 |
| Por **vocabulario de práctica** | `widevine` | 746 | 13 | 12 |
| Por **vocabulario de práctica** | `connectedhomeip OR "matter smart home"` | 106 | 14 | 13 |

**22 filas leídas por nombre ⇒ 0 en plano. 64 leídas por vocabulario ⇒ 61 en plano.**
🔴 **`51-P7` selló una razón de ≥50× y la razón es INDEFINIDA: no hay denominador.** Se publica
el **cero absoluto con su denominador**, no un infinito (obligación 17, comprobada en código).

### 🥇 La contaminación de este plano es por PALABRA COMÚN, y es peor que la del prefijo `AI`

`travel` p76 dejó la ley de que todo token corto que empieza por `AI` está contaminado **por
construcción**. Aquí el token **es una palabra inglesa corriente**, y el resultado es más duro:

- **`matter in:name` — 11 de 11 leídas, fuera de plano:** `mattermost/mattermost` (39.874★),
  `liabru/matter-js` (18.780★, motor de física 2D), `matter-labs/zksync` (4.904★),
  `jonschlinkert/gray-matter` (4.494★, *front matter* de YAML), `react-native-size-matters`…
- **`thread in:name` — 11 de 11 leídas, fuera de plano:** `RT-Thread/rt-thread` (12.398★),
  `progschj/ThreadPool`, `eclipse-threadx/threadx` (3.585★), `threads.js`, `C-Thread-Pool`…

🔴 **Las dos filas más peligrosas no son las ridículas, son las ADYACENTES: `RT-Thread` y
`eclipse-threadx` son RTOS **para IoT** y no tienen nada que ver con el protocolo Thread.** Un
censor que descarte «mattermost» por absurdo aceptará esas dos por plausibles.
🥇 **Y la colisión endógena del plano: `42wim/matterbridge` (7.638★) es un puente de CHAT entre
Slack/IRC/Discord, y `Luligu/matterbridge` (1.030★) es un gestor de plugins **Matter**. MISMO
NOMBRE, planos distintos.** Un censo por nombre los habría fundido en una entidad.

### Lo que el censo por vocabulario sí trajo, y la KB no tenía

- **[merbanan/rtl_433](https://github.com/merbanan/rtl_433)** — 8.026★, GPL-2.0. Decodifica
  sensores comerciales en ISM sin contrato ni cuenta.
- **[Koenkk/zigbee2mqtt](https://github.com/Koenkk/zigbee2mqtt)** — 15.936★, GPL-3.0. **El repo
  individual más grande de los tres escalones.**
- **[project-chip/connectedhomeip](https://github.com/project-chip/connectedhomeip)** — 9.034★,
  Apache-2.0, y su `LICENSE` de 11.357 B **reproduce el ancla Apache de la flota**.
- **[hyugogirubato/KeyDive](https://github.com/hyugogirubato/KeyDive)** — 1.167★, MIT. Extracción
  de claves Widevine: la prueba de que **el escalón de la clave negada NO está vacío**.
- **[intel/hdcp](https://github.com/intel/hdcp)** — 54★, **MIT por bytes**, `NOASSERTION` por
  API, y **abandonado por Intel**, que remite al kernel de Linux (GPL-2.0).

**33/33 URLs publicadas verificadas vivas con `git ls-remote`; 2/2 controles inventados,
muertos.** ⚠️ `curl -sI` no discrimina y no se usó para esto.

## 2026-12-17 (pase 50) — **el censo del NOMBRE del plano da 243 repos y 6★ de techo; el del VOCABULARIO da 333 con fundaciones detrás, y la intersección es CERO**

**Lo que se movió esta semana en el plano del pasaporte digital de producto** (*push* ≤ 7 días,
leído del campo `pushed_at`, no de un listicle):

| Repo | ★ | Licencia por bytes | `pushed_at` |
|---|---|---|---|
| [SAP/aas-mcp-server](https://github.com/SAP/aas-mcp-server) | 10 | **Apache-2.0** `10.221 B / 0ffddef9e48f` | **2026-12-17** |
| [uncefact/tests-untp](https://github.com/uncefact/tests-untp) | 10 | **GPL-3.0** `34.283 B / 972a178adada` | **2026-12-17** |
| [eclipse-basyx/basyx-python-sdk](https://github.com/eclipse-basyx/basyx-python-sdk) | 108 | **MIT** cuerpo `1.020 B / fe2a9817987f` | **2026-12-17** |
| [eclipse-basyx/basyx-go-components](https://github.com/eclipse-basyx/basyx-go-components) | 14 | **MIT** 1.082 B | **2026-12-17** |
| [eclipse-tractusx/tractusx-edc](https://github.com/eclipse-tractusx/tractusx-edc) | 96 | **Apache-2.0** `10.221 B / 0ffddef9e48f` | **2026-12-17** |
| [eclipse-tractusx/puris](https://github.com/eclipse-tractusx/puris) | 21 | Apache-2.0 (etiqueta) | **2026-12-17** |
| [eclipse-aascw/aas-core-meta](https://github.com/eclipse-aascw/aas-core-meta) | 9 | **MIT** por bytes · API `NOASSERTION` | 2026-12-14 |
| [bcgov/untp-publisher-service](https://github.com/bcgov/untp-publisher-service) | 0 | **Apache-2.0** `10.221 B / 0ffddef9e48f` | 2026-12-11 |
| [eclipse-aas4j/aas4j](https://github.com/eclipse-aas4j/aas4j) | 51 | **Apache-2.0** `10.221 B / 0ffddef9e48f` | 2026-12-11 |
| [MuhammadAhmadZia/dpp-readiness](https://github.com/MuhammadAhmadZia/dpp-readiness) | 2 | **MIT** `1.088 B / 09d3258b5622` | 2026-12-05 |

🔴 **Nota de método, porque cambia lo que significa «trending» en este plano.** Ordenar por ★
dentro del nombre del plano devuelve **demos de estudiante**: 243 repositorios distintos, techo
**6★**, y la mayoría **sin fichero de licencia**. El trabajo vivo está en repos de **9 a 108★**
que **no contienen la palabra `passport`**. 📌 **Aquí «trending» hay que medirlo por `pushed_at`
sobre el vocabulario de práctica, NUNCA por estrellas sobre el nombre.**

⚠️ **Y el token del plano es inservible como sonda:** `dpp in:name` = **6.238** y **0 de los 30
primeros por ★ son del plano** — leídos uno a uno. El referente dominante es **`D++`**, una
biblioteca de bots de Discord (1.398★), porque **`dpp` es la transliteración ASCII del sufijo
`++`** (`Line3D++`→`Line3Dpp`, `Self6D++`→`self6dpp`). Detrás van tres algoritmos de RL
distintos que abrevian igual (*Diffusion Policy Policy Optimization* 881★, *Distributed PPO*
185★, *Direct Preference-based Policy Optimization* 43★).

## 2026-12-16 (pase 49) — **el censo de nombre del plano devuelve 31.235 y el de código 57.984, y la comparación que sellé NO SE PUEDE HACER**

**Censo declarado antes de contar** (obligación (f) + límite de palabra declarado ANTES,
obligación 43 + cadena del censo de código fijada en el sello, obligación 49):

| Censo | Caja | Unidad | `total_count` | Cabeza leída |
|---|---|---|---|---|
| nombre, plano entero | `search/repositories q=acme in:name` | **repositorios** | **31.235** | 20 (orden `stars`) |
| Censo por nombre, limpio | `q=acme client in:name` | repositorios | **260** | — |
| Censo por nombre, cliente de referencia | `q=certbot in:name` | repositorios | 2.956 | — |
| **Censo por código** | `search/code q="acme-v02.api.letsencrypt.org"` | **ficheros** | **57.984** | — |
| Censo por código, URL íntegra | `q="https://acme-v02.api.letsencrypt.org/directory"` | ficheros | 52.992 |— |
| brazo agéntico | `q=apki agent pki in:name,description` | repositorios | 🔴 **0** | — |

🔴 **P9 FALLA, Y EL FALLO ES DE DISEÑO DEL PAR, NO DE CALIBRACIÓN.** Sellé que nombre y código
diferirían **≥10×**: dan **57.984 / 31.235 = 1,86×**. Pero **las dos cajas no son conmensurables**
(ficheros vs repositorios), así que **el cociente no significa nada**. La comparación que sí se
puede hacer —**cliente real** (260 repos) contra **ficheros que hablan con la CA** (52.992)— da
**204×**. 📌 **Regla que queda: antes de sellar un cociente, comprobar que numerador y denominador
comparten UNIDAD. Dos números verdaderos divididos entre sí pueden dar un número falso.**

### Contaminación de `acme in:name` — **medida sobre los 20 primeros por ★, leídos uno a uno**

**3 de 20 fuera de plano = 15,0 % por CUENTA · 6,25 % por MASA DE ★** (6.049 de 96.857★):

| Fuera de plano | ★ | Qué es en realidad |
|---|---|---|
| `google-deepmind/acme` | **4.109** | 🔴 **Biblioteca de agentes de aprendizaje por refuerzo** |
| `juliusmarminge/acme-corp` | 1.173 | El nombre de empresa de relleno canónico del software |
| `wojtekmach/acme_bank` | 767 | Proyecto de ejemplo en Elixir |

⚠️ **Sellé que «Acme Corp» arrasaría el canal. Es FALSO: el referente dominante de «acme» en GitHub
es EL PROTOCOLO.** Confirma fuera de muestra el hallazgo de `media` p102: **quien gobierna un canal
contaminado es el referente cultural dominante, no la etimología.** 🔴 **Y la colisión más cara es
contra el objeto de esta propia KB:** el cuarto repositorio por ★ del plano de certificados es una
**biblioteca de agentes de IA**. Primera colisión de esta flota **plano ↔ objeto de la KB**.

### Repos del plano con push HOY (2026-12-16) — 7 de 31

`cert-manager/cert-manager` (14.213★) · `go-acme/lego` (10.099★) ·
`smallstep/certificates` (9.154★) · `smallstep/cli` (4.390★) · `diafygi/acme-tiny` (4.767★) ·
`acme-dns/acme-dns` (2.911★) · `freeipa/freeipa` (1.310★). **`letsencrypt/boulder` empujó ayer.**

## 2026-12-15 (pase 48) — **el token central del plano devuelve 34.402 repositorios y el más limpio devuelve 29 — y el orden está invertido respecto a la importancia**

**Censo declarado antes de contar** (obligación (f) + límite de palabra declarado ANTES,
obligación 43 + 🆕 **cadena del censo de código fijada en el sello**, obligación 49):

| Censo | Caja | Unidad | `total_count` | Cabeza leída |
|---|---|---|---|---|
| nombre, plano entero | `search/repositories q=risc-v` | **repositorios** | **34.402** | 150 (3 páginas, orden `stars`) |
| nombre, variante | `q=riscv` | repositorios | 22.522 | — |
| nombre, restringido | `q="risc-v in:name"` | repositorios | 16.926 | — |
| etiqueta | `q=topic:riscv` | repositorios | 2.119 | — |
| código | `search/code "__riscv_zicsr"` | **FICHEROS** | **617** | — |
| código | `search/code "Solderpad"` | FICHEROS | **174.848** | — |
| código | `search/code "CERN-OHL"` | FICHEROS | 67.584 | — |
| código | `search/code "mcause"` | FICHEROS | 226.816 | — |

⚠️ **UNIDADES NO CONMENSURABLES: repositorios contra FICHEROS.** 🔴 **Y el censo de código **no
es un número, es una familia que abarca 368×** según qué cadena elija el observador — por eso
este pase registra su propia P9 como **REFUTADA por defecto de formulación**, y por eso nace la
obligación 49.

**Lo que entró esta semana en el corpus, 30 repositorios con historia COMPLETA (202.028
commits), todos verificados por `git ls-remote --symref` ANTES de escribir su URL:**

| Repo | ★ | Licencia **por bytes** (fichero · tamaño · `blob₁₂`) | Commits | Último commit | Rama por defecto |
|---|---|---|---|---|---|
| `github.com/OpenXiangShan/XiangShan` | **7.470** | **Mulan PSL v2** · `LICENSE` 9.617 B · `f167963277e8` | 12.690 | **2026-12-15** | 🔴 **`kunminghu-v3`** |
| `github.com/YosysHQ/yosys` | 4.983 | **ISC** · `COPYING` 777 B · `a3ca45b42e35` | 18.801 | 2026-12-14 | `main` |
| `github.com/riscv/riscv-isa-manual` | 4.920 | **CC-BY-4.0** · 18.653 B · `2d196534c03e` | 4.756 | 2026-12-14 | `main` |
| `github.com/YosysHQ/picorv32` | 4.397 | **ISC** · `COPYING` **777 B** · `3027e19c5c11` | 614 | 2026-09-07 | `main` ⚠️ archivado |
| `github.com/verilator/verilator` | 4.173 | 🔴 **LGPL-3.0** · 42.098 B · `513d1c01fe5b` | 11.497 | 2026-12-14 | `master` |
| `github.com/chipsalliance/rocket-chip` | 3.925 | **BSD-3 + Apache-2.0 + chisel-jtag**, 3 ficheros, **ninguno `LICENSE`** | 9.100 | 2026-11-24 | `master` |
| `github.com/lowRISC/opentitan` | 3.852 | **Apache-2.0** · 11.358 B · `d64569567334` | **33.648** | **2026-12-15** | `master` |
| `github.com/The-OpenROAD-Project/OpenROAD` | 3.393 | **BSD-3-Clause** · 1.542 B · `6a5783c72834` | **48.448** | **2026-12-15** | `master` |
| `github.com/SpinalHDL/VexRiscv` | 3.321 | **MIT** · 1.079 B · `0675e4424ff9` | 1.645 | 2026-09-24 | `master` |
| `github.com/openhwfoundation/cva6` | 3.247 | **Solderpad SHL v0.51** · 10.397 B · `3a2b87e2d69e` | 8.247 | 2026-12-14 | `main` |
| `github.com/darklife/darkriscv` | 2.652 | **BSD-3-Clause** · 1.517 B · `7ef702159481` | 494 | 2026-12-09 | `master` |
| `github.com/ucb-bar/chipyard` | 2.496 | **BSD-3-Clause** · 1.566 B · `251d54f64481` | 5.688 | 2026-11-10 | `main` |
| `github.com/stnolting/neorv32` | 2.335 | **BSD-3-Clause** · 1.565 B · `c3b08050705c` | 11.257 | 2026-12-14 | `main` |
| `github.com/lowRISC/ibex` | 2.229 | **Apache-2.0** · 11.358 B · `d64569567334` | 3.083 | 2026-12-14 | `master` |
| `github.com/olofk/serv` | 1.943 | **ISC** · 740 B · `8572ea025a82` | 493 | 2026-08-25 | `main` |
| `github.com/riscv-software-src/opensbi` | 1.578 | **BSD-2-Clause** · `COPYING.BSD` 1.396 B · `26972c8a46f0` | 2.343 | 2026-12-14 | `master` |
| `github.com/OSCPU/NutShell` | 1.569 | **Mulan PSL v2** · 9.726 B · `8d52bfbe7fcf` | 1.527 | 2026-09-22 | `master` |
| `github.com/chipsalliance/riscv-dv` | 1.392 | **Apache-2.0** · `LICENSE.txt` 11.356 B | 1.157 | 2026-10-28 | — |
| `github.com/openhwfoundation/cv32e40p` | 1.344 | **Solderpad SHL v0.51** · 10.329 B · `18e4f67692a9` | 2.415 | 2026-10-12 | `master` |
| `github.com/Wren6991/Hazard3` | 1.150 | **Apache-2.0** · 11.357 B · `261eeb9e9f8b` | 815 | 2026-03-12 | 🔴 **`stable`** |
| `github.com/pulp-platform/pulpino` | 1.080 | **Solderpad SHL v0.51** · 10.397 B · `3a2b87e2d69e` | 801 | 🔴 **2019-05-29** | `master` |
| `github.com/syntacore/scr1` | 1.020 | **Solderpad SHL v2.0** («Licence») · 2.754 B · `0d753adcbcb2` | 68 | 2026-11-26 | `master` |
| `github.com/chipsalliance/Cores-VeeR-EH1` | 985 | **Apache-2.0** · 9.119 B · `4b24f09c7c75` | 130 | 2026-07-16 | `main` |
| `github.com/black-parrot/black-parrot` | 858 | **BSD-3-Clause** · 1.527 B · `2e256a9aa253` | 4.067 | 2026-12-10 | `master` |
| `github.com/riscv/sail-riscv` | 829 | **BSD-2-Clause** · 🔴 fichero **`LICENCE`** 3.363 B · `9e69defbd704` | 2.220 | 2026-12-11 | `master` |
| `github.com/openhwfoundation/cvw` | 684 | **`Apache-2.0 WITH SHL-2.1`** en un comentario `//` · **741 B** · `1e90cebf366e` | 12.769 | 2026-12-10 | `main` |
| `github.com/openhwfoundation/cvfpu` | 664 | **Solderpad SHL v0.51** · 10.396 B · `5ca76ba6b9ba` | 338 | 2026-12-10 | 🔴 **`develop`** |
| `github.com/pulp-platform/ara` | 583 | **Solderpad SHL v0.51** · 10.234 B · `c4080d7f7ea8` | 1.865 | 2026-12-04 | `main` |
| `github.com/XUANTIE-RV/riscv-aosp` | 482 | **Apache-2.0** · 11.541 B · `30a9c02a798f` | 🔴 **4** | 2026-08-13 | `main` |
| `github.com/RoaLogic/RV12` | 462 | 🔴🔴 **«Non-Commercial License Agreement»** · `LICENSE.md` 7.162 B · `052025a4705c` | 598 | 2025-06-24 | `master` |
| `github.com/efabless/caravel` | 426 | **Apache-2.0** · 11.357 B · `261eeb9e9f8b` | 1.607 | 🔴 **2024-11-04** | `main` |

🔴🔴🔴 **LA FILA QUE HAY QUE LEER DOS VECES: `RoaLogic/RV12` está en la cabeza del censo
«RISC-V», la API lo etiqueta `NOASSERTION`, y su fichero de licencia dice literalmente
`# Non-Commercial License Agreement`. NO es software libre.** Un comprador que lo importe
confiando en «núcleo RISC-V open source» mete una cláusula no comercial en un producto
comercial.

🔴 **`pulp-platform/pulpino`: la API dice `pushed_at = 2024-02-06`; el último commit REAL es de
2019-05-29. Cuatro años y ocho meses de vitalidad fantasma** — obligación 29 confirmada por
enésima vez: **nunca `pushed_at`, siempre `git log`.**

🥇 **PLANTILLAS POR BYTES, y la demostración más limpia que ha dado esta KB de que la longitud
NO identifica una licencia, EN NINGUNA DIRECCIÓN:**
**(a)** `YosysHQ/picorv32` y `YosysHQ/yosys` llevan sendos `COPYING` de **exactamente 777 B** con
**hashes DISTINTOS** (`3027e19c5c11` vs `a3ca45b42e35`): la única diferencia es el rango de años
del copyright — **«2015 - 2021» y «2012 - 2026» ocupan los mismos caracteres**. 🥇 **Misma
longitud, mismo dueño, mismo texto legal, bytes distintos.**
**(b)** `261eeb9e9f8b` / **11.357 B** aparece byte-idéntico en **`Wren6991/Hazard3`**,
**`efabless/caravel`** y **`openhwfoundation/cvfpu`** (`LICENSE.apache`) — **tres dueños
distintos**.
**(c)** `d64569567334` / **11.358 B** en `lowRISC/ibex` y `lowRISC/opentitan` — **mismo dueño, UN
BYTE más largo que la canónica**.
**(d)** `7e709337548a` / **11.348 B** (plantilla SiFive) byte-idéntica en `rocket-chip`, `cva6` y
`chipyard` — **tres dueños**.
**(e)** `3a2b87e2d69e` / **10.397 B** (Solderpad 0.51) byte-idéntica en `cva6` y `pulpino`.
⇒ **Apache-2.0 presenta en esta cohorte al menos cuatro longitudes (11.348 · 11.357 · 11.358 ·
11.541 B) y Solderpad 0.51 tres (10.234 · 10.329 · 10.396/10.397 B). NUNCA predecir sobre una
longitud.**

⚠️ **Variantes de nombre de fichero que romperían a cualquier lector automático, todas medidas:**
`riscv/sail-riscv` usa **`LICENCE`** (ortografía británica); `riscv-software-src/opensbi` usa
**`COPYING.BSD`**; `chipsalliance/rocket-chip` y `openhwfoundation/cvfpu` **no tienen ningún
fichero llamado `LICENSE`**; `efabless/openlane2` usa **`License`**; y
`The-OpenROAD-Project/OpenROAD-flow-scripts` usa **`LICENSE_BUILD_RUN_SCRIPTS`**, con una
licencia **acotada por ámbito** que cubre sólo los *scripts*. 🔧 **Clasificar por el CONTENIDO,
jamás por el nombre del fichero — y leer el `ls-tree` ENTERO, porque un fichero que NO parece la
prueba puede serlo** (§340).

## 2026-12-15 (pase 47) — **el token central del plano devuelve 21.032 repositorios, y el repositorio que más trabaja del plano no está en ninguno de ellos**

**Censo declarado antes de contar** (obligación (f) + rama (k), **límite de palabra declarado
ANTES**, obligación 43):

| Censo | Caja | Unidad | `total_count` | Cabeza leída |
|---|---|---|---|---|
| Token central | `q=o-ran` | **REPOSITORIOS** | **21.032** | — (inutilizable) |
| Token compuesto | `q=openran` | **REPOSITORIOS** | **266** | 100 |
| Organizaciones del plano | `q=user:o-ran-sc` / `user:tmforum-apis` / `user:nephio-project` | **REPOSITORIOS** | **151 / 96 / 16 = 263** | 263 (exhausta) |
| Censo de código | `q="o-ran-sc"` | **FICHEROS** | **9.056** | — |
| Interfaz E2 | `q=e2ap` | **FICHEROS** | **889.856** | — |

⚠️ **266 repositorios frente a 9.056 ficheros NO es «34×»: son UNIDADES DISTINTAS y la razón no se
publica como factor de escala** (obligación heredada de `travel` 73).

### 🔴 Lo que el censo de NOMBRE no ve, y es exactamente el plano

Comprobado uno a uno contra la cabeza de 100 de `q=openran`:

| Repo | Commits (historia completa) | ¿Visible a `q=openran`? |
|---|---|---|
| [`o-ran-sc/nonrtric`](https://github.com/o-ran-sc/nonrtric) | **1.316** | 🔴 **INVISIBLE** |
| [`o-ran-sc/o-du-l2`](https://github.com/o-ran-sc/o-du-l2) | **746** | 🔴 **INVISIBLE** |
| [`o-ran-sc/it-dep`](https://github.com/o-ran-sc/it-dep) | **647** | 🔴 **INVISIBLE** |
| [`nephio-project/nephio`](https://github.com/nephio-project/nephio) | **486** (185★) | 🔴 **INVISIBLE** |
| [`o-ran-sc/ric-plt-ric-dep`](https://github.com/o-ran-sc/ric-plt-ric-dep) | **260** | 🔴 **INVISIBLE** |
| [`tmforum-apis/Open_Api_And_Data_Model`](https://github.com/tmforum-apis/Open_Api_And_Data_Model) | 28 (**85★**) | 🔴 **INVISIBLE** |

**Seis de seis.** 🥇 **Un comprador que entre por el nombre del plano no encuentra ni uno de los
seis repositorios que lo deciden.**

### 🥇 Y la pregunta de existencia que ninguna cabeza contesta

*«¿Hay algo MIT aquí?»* — cabezas de **10 · 20 · 30 · 50 · 100** por estrellas: **0 MIT**.
Población exhausta de **263**: **1**, en el puesto **#102**, con **2★** —
[`tmforum-apis/APITestEngineStaticCTK`](https://github.com/tmforum-apis/APITestEngineStaticCTK),
MIT por bytes (1.075 B). ⚠️ **8 commits y último commit 2021-09-06: existe, es permisivo y está
muerto. Las dos cosas van juntas o la fila miente.**

### 🔵 Patologías de token de la semana

- **`o-ran` = 21.032**: el guion no delimita; casa con cualquier `oran`. **Predicho en el sobre:**
  `oran` también casa dentro de formas verbales españolas (`colabORAN`, `valORAN`, `mejORAN`).
- **`e2ap` = 889.856 FICHEROS**: la interfaz E2 comparte token con cadenas hexadecimales. **El
  token más contaminado medido por esta KB.**
- 🥇 **La colisión SEMÁNTICAMENTE INVERTIDA apareció en un NOMBRE DE FICHERO, no en un token:**
  `schemas/Common/License.schema.json` (376 B) en el repo de 85★ del TM Forum **es un esquema
  JSON para un campo «licencia» de producto**. Un auditor que busque `LICENSE*` **encuentra un
  fichero y concluye que hay licencia; el repositorio no tiene ninguna.**

## 2026-12-15 (pase 46) — **el token central del plano es limpio y aun así es una palabra de VITICULTURA: `veraison` es la fase de envero de la uva, y ése es el significado ORIGINAL**

**Censo declarado antes de contar** (obligación (f) + rama (k) de §317, **límite de palabra
declarado ANTES**): caja `search/repositories q="remote attestation" sort=stars order=desc`,
**unidad = REPOSITORIOS**, `total_count = 301`, cabeza clasificada de **30**. Censo del token
central: `q=veraison`, **unidad = REPOSITORIOS**, `total_count = 44`, cabeza de **30**.
⚠️ **Las dos unidades son conmensurables entre sí (ambas REPOSITORIOS) y así se declara.**
Todas las URL verificadas por `git ls-remote --symref` **después** de escribirlas, **y
re-verificadas desde el propio diff al cierre**.

| Repo | ★ | Licencia real (bytes) | Último commit (rama por defecto) | Qué es |
|---|---|---|---|---|
| `kata-containers/kata-containers` | 9.335 | Apache-2.0 (bytes) | 2026-12-14 (`main`) | El runtime de VM ligera sobre el que se monta casi todo el plano |
| `enarx/enarx` | 1.430 | Apache-2.0 (bytes) | 2026-12-03 (`main`) | Despliegue de WebAssembly en TEE, agnóstico de fabricante |
| `occlum/occlum` | 1.533 | 🔴 **`NOASSERTION`** | 2026-02-05 (`master`) | LibOS para SGX; **el repo MÁS estrellado de todo el plano, y su licencia no la resuelve la API** |
| `edgelesssys/constellation` | 1.090 | 🔴 **`NOASSERTION`** | 2026-01-22 (`main`) | Kubernetes confidencial de extremo a extremo (Alemania) |
| `gramineproject/gramine` | 777 | **LGPL-3.0** | 2026-12-15 (`master`) | LibOS para SGX; ⚠️ **copyleft débil, NO permisiva** |
| `inclavare-containers/inclavare-containers` | 638 | Apache-2.0 | 🔴 2023-04-18 (`master`) | Runtime de contenedores en enclave; **1.337 días parado** |
| `edgelesssys/ego` | 601 | MPL-2.0 | 2026-11-16 (`master`) | SDK Go para enclaves SGX |
| `keylime/keylime` | 581 | Apache-2.0 | 2026-12-12 (`master`) | Atestación remota por TPM a escala de flota (CNCF) |
| `confidential-containers/confidential-containers` | 423 | Apache-2.0 11.357 B / `261eeb9e9f8b` | 2026-11-25 (`main`) | El paraguas CNCF; **2 raíces** |
| `edgelesssys/marblerun` | 286 | 🔴 **`NOASSERTION`** | 2026-12-14 (`master`) | Malla de servicios para enclaves |
| `confidential-containers/trustee` | 210 | Apache-2.0 11.357 B / `261eeb9e9f8b` | 2026-12-14 (`main`) | El servicio de atestación; `linux.alibaba.com` ×1.025 de 2.134 |
| `GrapheneOS/AttestationServer` | 176 | MIT 1.058 B / `297b203c6b4a` | 2026-12-14 (`main`) | Atestación de dispositivo Android; 2.280 commits |
| `ANSSI-FR/ultrablue` | 175 | Apache-2.0 11.358 B / `d64569567334` | 🔴 2023-01-25 (`main`) | Atestación por TPM desde el móvil, de la agencia francesa; **muerto** |
| `confidential-containers/guest-components` | 143 | Apache-2.0 11.357 B / `261eeb9e9f8b` | 2026-12-14 (`main`) | **3 raíces**; absorbió a `attestation-agent` |
| `islet-project/islet` | 142 | Apache-2.0 | 2026-11-25 (`main`) | Arm CCA en Rust (Samsung Research, Corea) |
| `confidential-containers/td-shim` | 131 | `NOASSERTION` | 2026-12-14 (`main`) | Firmware mínimo para Intel TDX |
| `veraison/go-cose` | 69 | **MPL-2.0 16.725 B / `a612ad9813b0`** | 2026-12-08 (`main`) | COSE en Go; ⚠️ **la única pieza NO permisiva del núcleo de Veraison** |
| `veraison/services` | 54 | Apache-2.0 11.371 B / `1f29a643c7b6` | 2026-12-10 (`main`) | El verificador; `arm.com` ×197 de 668 |
| `veraison/veraison` | 53 | 🔴 **SIN FICHERO** (`ls-tree` del raíz = `.github` + `README.md`) | 🔴 2024-01-16 (`main`) | Repo epónimo del proyecto; **la API dice `Apache-2.0` y en el árbol NO HAY NADA** |
| `inclavare-containers/rats-tls` | 51 | 🔴 **SIN FICHERO** | 2025-10-13 (`master`) | TLS con atestación incorporada |
| `veraison/corim` | 28 | Apache-2.0 11.374 B / `636580f77fa2` | 2026-12-14 (`main`) | CoRIM/CoMID; dominio modal `gmail.com` ×104 de 383 |
| `bpradipt/awesome-confidential-computing` | 38 | Apache-2.0 | 2026-12-11 (`main`) | El índice vivo del plano; útil como punto de partida |
| `tyche-institute/aep-veraison-freshness` | 0 | CC BY 4.0 (declarada) | 2026 (`main`) | Artefacto de reproducibilidad agéntico; **su hallazgo SÍ aterrizó en `veraison/services`** |

🔴 **EL RUIDO, Y ES DE UN TIPO QUE ESTA FLOTA NO HABÍA VISTO: 3 de 30 en la cabeza de `veraison`
(10,0 %) son VITICULTURA, y la viticultura es el significado ORIGINAL de la palabra.**
`Broms7/veraison-demo` («Véraison : démo fictive Kaïro, site 3D d'une cuvée de Pomerol») y
`PietroD/veraison-clusters` («clustering of RNA-Seq data for grapevine veraison time») **no son
homografías accidentales: `véraison` es el término francés del envero, el momento en que la uva
cambia de color.** 🥇 **El verificador de atestación de referencia del Confidential Computing
Consortium lleva el nombre de una fase de maduración de la uva, y el censo lo demuestra.**
⚠️ **Y un artefacto de subcadena aparte, separado del significado por obligación 35:**
`taehunkang301/veraisonworks-homepage` entra **sólo porque el buscador casa subcadenas.**
⇒ **`P46-11` (predije > 25 % de ruido) queda REFUTADA: el token es limpio al 90 %.**

🥇 **LA RAMA POR DEFECTO VUELVE A ORDENAR POR GREMIO, Y CONFIRMA EL PASE 72 DE `travel` POR
TERCERA VEZ.** `main`: veraison (×7), confidential-containers (×6), islet, enarx, constellation,
kata, GrapheneOS, ANSSI-FR. `master`: occlum, inclavare-containers, gramine, keylime, marblerun,
ego. ⚠️ **Y una tercera cosa que no es ninguna de las dos: `occlum/sefs` tiene por rama por
defecto `unionfs`** — **ni `main` ni `master`**. Un lector automático que asuma dos valores
posibles **lee mal un repositorio de cada veinte.**

## 2026-12-15 (pase 45) — **la cabeza más limpia que ha medido esta flota: 2 de 30 fuera de plano, y una de las dos no es una homografía sino un ARTEFACTO DE SUBCADENA**

**Censo declarado antes de contar:** caja `search/repositories q=ocsf sort=stars order=desc`,
**unidad = REPOSITORIOS**, `total_count = 589`, cabeza clasificada de **30** (ampliada de 10 a 30 por
obligación 4). Todas las URL verificadas por `git ls-remote` **después** de escribirlas.

| Repo | ★ | Licencia real (bytes) | Último commit (rama por defecto) | Qué es |
|---|---|---|---|---|
| `carverauto/serviceradar` | 939 | Apache-2.0, 11.359 B / `16c09884faa8` | 2026-12-14 (`main`) | NMS/observabilidad + analítica de seguridad; 24.158 commits, **2 raíces** |
| `ocsf/ocsf-schema` | 926 | Apache-2.0, 10.174 B / `0d542e0c8804` | 2026-12-14 (`main`) | El esquema; 3.546 commits desde 2021-04-01 |
| `opencybersecurityalliance/stix-shifter` | 268 | OASIS Open Project, 12.786 B / `b2c18428c556` | 2026-10-16 (`main`) | Conectores a repositorios de datos; 1.450 commits, `ibm.com` ×204 |
| `ocsf/ocsf-docs` | 172 | Apache-2.0 (bytes) | 2026-10-22 (`main`) | Documentación normativa del esquema |
| `telophasehq/go-ocsf` | 80 | MIT, 1.076 B / `ed05579c5a9a` | 2025-10-18 (`main`) | Tipos Go |
| `ocsf/examples` | 71 | 🔴 **SIN FICHERO** (`ls-tree` vacío) | 2026-06-22 (`main`) | Ejemplos crudos → traducciones OCSF |
| `ocsf/ocsf-server` | 66 | Apache-2.0, 10.173 B / `0cec06e0e55f` | 2026-11-03 (`main`) | Servidor web del esquema |
| `olegzhr/altprobe` | 65 | Apache-2.0, 11.357 B / `c71d239df917` | 2026-12-14 (`main`) | Colector agéntico |
| `prowler-cloud/py-ocsf-models` | 39 | Apache-2.0, 11.345 B / `8678b7affde4` | 2026-11-30 (`main`) | Modelos Pydantic |
| `aws-samples/ocsf-for-opensearch` | 13 | MIT-0, 947 B / `7cb750713252` | 2025-06-05 (`main`) | Mapeos de ingesta para OpenSearch |
| `databricks-industry-solutions/ocsf` | 9 | ⚠️ **licencia propia, 3.432 B / `add559c71eba`** | 2024-05-28 (`main`) | Mapeos SQL/PySpark — **NO es Apache ni MIT, revisar antes de entregar** |

**Son ONCE filas reales y están contadas.** Ninguna cabecera, ninguna fila de ejemplo.

### 🔴 El ruido, y la distinción que casi publico mal

Fuera de plano en la cabeza de 30: **2 de 30 = 6,7 %**, el token más limpio medido por esta flota.
🥇 **Pero los dos «ruidos» no son la misma clase de cosa, y confundirlos habría sido un error:**

- **Homografía real:** `panathea/schedule-generator` (**66★, archivado**) usa **OCSF = *Object
  Client-Server Framework***, una librería Java de enseñanza universitaria. **Empata en estrellas con
  `ocsf/ocsf-server`, que es del organismo.** Es un segundo significado legítimo del acrónimo.
- 🔴 **Artefacto de instrumento, NO homografía:** `JoeDralliam/Ocsfml` (17★) es un *port* OCaml de
  **SFML**. `Ocsf` + `ml` sólo coincide porque **el buscador casa SUBCADENAS**. No significa nada:
  es mi instrumento el que lo trajo. **Trampa (k) de la nominación, confirmada: un token de 4 letras
  no se censa sin declarar el límite de palabra ANTES.**

## 2026-12-15 (pase 44) — **el plano OSCAL: la plataforma GRC más estrellada del mercado abierto tiene 4.763★ y su licencia es INVISIBLE a la API por el NOMBRE DEL FICHERO**

**Repositorios que se mueven esta semana, todos verificados por `git` con la `ref` declarada:**

| Repo | ★ | Licencia real (bytes) | Commits | Último commit (rama por defecto) | Qué es |
|---|---|---|---|---|---|
| [intuitem/ciso-assistant-community](https://github.com/intuitem/ciso-assistant-community) | **4.763★** | 🔴 **AGPL-3.0** (`LICENSE-AGPL.txt`, **34.523 B**) — la API dice `NOASSERTION` | 8.383 | 2026-12-14 | GRC de una pieza: riesgo, auditoría, privacidad. **El más estrellado del mercado GRC abierto.** |
| [trycompai/comp](https://github.com/trycompai/comp) | 2.220★ | **AGPL-3.0** (34.564 B) | 8.306 | 2026-12-14 | Plataforma de *compliance* «IA nativa». |
| [getprobo/probo](https://github.com/getprobo/probo) | 1.590★ | **MIT** (1.085 B) | 8.467 | 2026-12-14 | SOC 2, GDPR, ISO 27001. **El único de los grandes con licencia permisiva.** |
| [BSI-Bund/Stand-der-Technik-Bibliothek](https://github.com/BSI-Bund/Stand-der-Technik-Bibliothek) | **419★** | **CC-BY-SA-4.0** (20.137 B) | 87 | 2026-12-08 | 🥇 **La biblioteca del BSI alemán. CONTIENE OSCAL — y el censo de nombre del plano devuelve CERO para `bsi-bund`.** |
| [theopenlane/core](https://github.com/theopenlane/core) | 346★ | **Apache-2.0** (11.346 B) | 2.699 | 2026-12-14 | Automatización de *compliance* para SOC 2, ISO 27001 y NIST 800-53. |
| [oscal-club/awesome-oscal](https://github.com/oscal-club/awesome-oscal) | 235★ | **CC0-1.0** (7.048 B, blob `0e259d42c996`) | 135 | 2026-12-08 | El índice del plano. Punto de partida obligado. |
| [grcengineering/gigachad-grc](https://github.com/grcengineering/gigachad-grc) | 175★ | 🔴 **Elastic-2.0 (4.913 B) — NO LIBRE** | 700 | 2026-12-11 | **Se publicita como «open-source GRC platform» y prohíbe el servicio gestionado. No importar.** |
| [compliance-framework/api](https://github.com/compliance-framework/api) | 12★ | **AGPL-3.0** (34.515 B) | 955 | 2026-12-13 | Servicio de almacenamiento de configuración OSCAL. |

### 🥇 El hallazgo del censo: **el mismo valor `NOASSERTION`, cuatro realidades jurídicas**

Abiertos por bytes en este pase: **dominio público de EE. UU. + CC0** (NIST, 13 repos),
**AGPL-3.0 bajo nombre de fichero no canónico** (`ciso-assistant`), **Elastic-2.0 no libre**
(`gigachad-grc`) y **MIT para el código con CC BY-ND 4.0 para los datos**
(`claude-grc-engineering`). ⇒ 🔧 **`NOASSERTION` es una pregunta, nunca una respuesta.**

### 🔵 Dos constantes de plantilla, confirmadas y acotadas

- **CC0-1.0 = 7.048 B y blob `0e259d42c996` IDÉNTICO** en `GSA-TTS/oscal-vault-core` y
  `oscal-club/awesome-oscal`, **dos dueños sin relación**. La plantilla es *hashable*.
- 🔴 **MIT toma NUEVE longitudes distintas en este solo plano**: 1.030 · 1.063 · 1.065 · 1.067 (×3) ·
  1.069 · 1.075 · 1.077 · 1.084 · 1.085 B. **Nunca se predice sobre una longitud.**
- ⚠️ **Y la advertencia que me hago a mí mismo: los hashes de este pase son `git rev-parse` (SHA-1 de
  blob); los que `travel` publicó eran `sha256₁₂`. NO SON COMPARABLES ENTRE PASES, y no se comparan.**
## 2026-12-15 — pase 43 — **lo que GitHub devuelve en el plano del autenticador registrado, y por qué su término técnico central da 0 de 10**

🔴🔴 **`attestation` = 9.292 repositorios y 0 DE 10 EN PLANO.** *Attestation* es una pieza CENTRAL
de WebAuthn y su cabeza por estrellas pertenece entera a otros dos mundos: integridad de dispositivo
Android (`kdrag0n/safetynet-fix` **6.363★**, `vvb2060/KeyAttestation`, `JingMatrix/TEESimulator`,
`GrapheneOS/Auditor`) y procedencia de compilación (`actions/attest-build-provenance`,
`google/oss-rebuild`). **Un comprador que busque «attestation» no verá WebAuthn ni una vez.**

🔴 **`webauthn` = 4.741, 8/10 en plano — pero el nº 2 por estrellas es `DuarteSantos8/openGym`,
26.675★, una app de GIMNASIO**: **11× las estrellas de la mejor biblioteca real del plano**
(`MasterKale/SimpleWebAuthn`, 2.419★). También cuela `synctv-org/synctv` (ver vídeos en grupo).

🔴 **`fido` = 3.538, 9/10 — el intruso es `pbatard/Fido`, 2.944★, un script de PowerShell para
descargar ISOs de Windows**, con más estrellas que casi cualquier biblioteca FIDO real.

🔴 **`passkey` = 6.667 contra `passkeys` = 5.474: 1.193 repositorios (21,8 %) de diferencia entre
singular y plural del mismo token.** 🔧 Un censo debe declarar también el NÚMERO.

✅ **Controles positivos:** `aaguid` = **39** (el token más limpio del plano) y `ctap2` = **131**
frente a `ctap` = 597 y `uaf` = 1.665 ⇒ **la versión en el token limpia el censo.**

🔴🔴 **Y el defecto de instrumento de la semana: `webauthn chile OR argentina OR colombia` = 4.741,
IDÉNTICO al censo entero de `webauthn`.** ⇒ **` OR ` devuelve la población SIN RESTRINGIR.**
Re-confirmación independiente, cuatro pases después y en otro plano, del defecto del pase 38.
**Prohibido como código:** `consulta_sin_or()` lanza `ValueError`.

**Repos del plano con actividad real esta semana** (todas las URLs verificadas por `git ls-remote`):
`MasterKale/SimpleWebAuthn` (MIT, hace 1 d) · `go-webauthn/webauthn` (BSD-3, hace 1 d) ·
`webauthn4j/webauthn4j` (Apache-2.0, hace 1 d) · `Yubico/yubioath-flutter` (Apache-2.0, hace 1 d) ·
`kanidm/kanidm` y `kanidm/webauthn-rs` (MPL-2.0, hace 3 d) · `w3c/webauthn` (hace 4 d, **rama
`L4-FPWD` abierta**) · `line/line-fido2-server` (Apache-2.0, hace 12 d) ·
`polhenarejos/pico-fido` (AGPL-3.0) · `Zig-Sec/keylib` (MIT) · `pocket-id/pocket-id` (BSD-2).
## 2026-12-15 — pase 42 — **lo que GitHub devuelve en el plano del remitente autenticado, y la razón por la que casi todo su vocabulario es inconsultable**

🔴 **`arc` = 738.981 repositorios con 0/6 en plano: el token más sucio que esta KB ha medido
jamás**, por delante de `gen_ai` (217.630, 0/6, pase 41) y de `span` (50.096, 0/6). La cabeza
entera es arquitectura y archivo: `archify` · `architect-awesome` · `architecture-samples` ·
`node-v0.x-archive` · `ArchiveBox` · `Archon`. **ARC es *Authenticated Received Chain*, el
mecanismo que hace sobrevivir una firma al reenvío por una lista — y es ILOCALIZABLE por su
nombre.**

**Lo que SÍ está vivo esta semana, verificado por `ls-remote` y con fecha de empuje real:**

| Repo | ★ | Licencia (canal declarado) | Último empuje | Nota |
|---|---|---|---|---|
| [`stalwartlabs/mail-auth`](https://github.com/stalwartlabs/mail-auth) | 131 | **Apache-2.0 OR MIT**, leído en `LICENSES/` por canal `git` — **la API dice `NONE`** | 2026-12-14 | Biblioteca DKIM/SPF/DMARC en Rust |
| [`domainaware/parsedmarc`](https://github.com/domainaware/parsedmarc) | 1.327 | Apache-2.0 | 2026-12-07 | **El techo real del plano**: analizador de informes agregados y forenses |
| [`CERT-Polska/mailgoose`](https://github.com/CERT-Polska/mailgoose) | 212 | BSD-3-Clause | 2026-12-08 | Un **CERT nacional** (Polonia, EMEA) publica el comprobador de SPF/DMARC/DKIM |
| [`emersion/go-msgauth`](https://github.com/emersion/go-msgauth) | 231 | MIT | 2026-12-01 | DKIM/DMARC en Go; **absorbió a `go-dkim`, que lo dice en su último commit** |
| [`internetstandards/Internet.nl`](https://github.com/internetstandards/Internet.nl) | 249 | **Apache-2.0 + CC-BY-4.0 + `LICENSE.spdx`** por canal `git` — **la API dice `NONE`** | 2026-12-13 | El servicio que el gobierno neerlandés **opera**, no sólo publica |
| [`globalcyberalliance/domain-security-scanner`](https://github.com/globalcyberalliance/domain-security-scanner) | 186 | Apache-2.0 | 2026-11-02 | BIMI + DKIM + DMARC + SPF en un escáner |

🥇🥇 **EL HALLAZGO DE INSTRUMENTO DE LA SEMANA, y es contraintuitivo: `NONE` de la API de GitHub
correlaciona con CUIDADO LICENCIATARIO, no con su ausencia.** Tres repos de esta tabla y de la
cohorte llevan un **directorio `LICENSES/`** según la convención **REUSE/SPDX** — que es la buena
práctica para un proyecto multilicencia — y **la API los informa a los tres como `NONE`**:
`stalwartlabs/mail-auth` (Apache-2.0 **OR** MIT), `stalwartlabs/stalwart`
(**AGPL-3.0 + Apache-2.0 + `LicenseRef-SEL.txt`**, tres licencias, una de ellas propietaria
referenciada por SPDX) e `internetstandards/Internet.nl` (código Apache-2.0, contenido CC-BY-4.0).
🔧 **Quien filtre por `license=NONE` para «evitar riesgo» descarta justo los proyectos que
documentaron su licencia mejor que nadie.** Instrumentado como código en
`compose/pase42_unidad_del_destino_gate.py::licencia_plural()`.

🔴 **No embarcar sin leer:** [`Fraudmarc/fraudmarc-ce`](https://github.com/Fraudmarc/fraudmarc-ce)
(161★, Apache-2.0) está **ARCHIVADO**; y
[`trusteddomainproject/miltertools`](https://github.com/trusteddomainproject/miltertools)
(nacido 2026-05-26) **no tiene fichero de licencia alguno** — `ls-tree -r HEAD` no devuelve
`LICENSE`, `LICENCE` ni `COPYING`.

## 2026-12-14 — pase 41: **el repositorio «nuevo» tiene siete años más que el vocabulario que contiene, y su raíz es la misma que la del repositorio del que se separó**

**Plano:** la mudanza de dirección del vocabulario `gen_ai.*`. Todo lo de fechas, licencias y
árboles de este bloque es **grado A**: bytes leídos por canal `git` y `raw`, **sin ejecutar nada
de terceros**.

### 🥇🥇🥇 La trampa de datación: **`git log --reverse` fecha el repositorio «nuevo» en 2019**

`open-telemetry/semantic-conventions-genai` se creó para alojar un vocabulario **nacido el
2024-04-16** y **mudado el 2026-05-05**. Su primer commit, sin embargo, es:

```
8d5beeab  2019-05-01  ys@uber.com  "First commit"
```

🔴 **Y es EXACTAMENTE la misma raíz que la del repositorio de origen**,
`open-telemetry/semantic-conventions` (verificado: mismo SHA `8d5beeab`, mismo autor, misma
fecha). La separación **heredó la historia completa**, así que el repositorio destino aparenta
**7 años y 7 meses** de vida cuando su contenido tiene **7 meses** en esa dirección.

🥇 **Ley, no ejemplo: LA EDAD DE UN REPOSITORIO NO ES LA EDAD DE SU DIRECCIÓN.** Cualquier señal
*ex ante* basada en «antigüedad del repositorio» —la ley que esta misma KB midió en el pase 40—
**es falsificable por una separación con herencia de historia**, y la separación es exactamente lo
que hacen los estándares cuando crecen.
🔧 **Obligación nueva (18): antes de usar la fecha del primer commit como edad, comprobar si la
raíz es COMPARTIDA con otro repositorio.** Cuesta un `git log | tail -1` en los dos.

### Lo que SÍ fecha la dirección, y es más barato

| Señal | Origen | Destino | Lectura |
|---|---|---|---|
| **Etiquetas de versión** | **28** | **1** (`v0.1.0`) | 🥇 **La señal más limpia: el destino versiona 28 veces menos** |
| Primera etiqueta | — | **2026-11-21** | 23 días antes del cierre de este pase |
| Commits en el mes de la mudanza | — | **78 (2026-05)**, el pico del año | La mudanza se ve en el histograma |
| `stability:` en el modelo | — | **development 279 / stable 0** | Denominador declarado: **279** |

🥇 **Para un comprador: NO preguntes cuándo nació el repositorio, pregunta cuántas veces ha
publicado.** Un repositorio con 802 commits y **una sola etiqueta** no es un proveedor de
dependencias; es un documento en obras.

### 🔴 El censo que casi publico mal: **8.480 ficheros que son PROSA, no instrumentación**

`search/code "semantic-conventions-genai"` devuelve **8.480 FICHEROS** y eso parecía adopción.
Abierta la cabeza de 30 (obligación 4, ensanchar hasta que aparezca la clase), el reparto real es:

- 🔴 **Archivos de *trending scrapers*** — `bonfy/github-trending` (`2026-07-18.md`),
  `larsbijl/trending_archive` (×2), `henson/Scraper` (`2026/07/2026-07-18.md`): el repositorio
  **salió en trending un día de julio** y quedó espejado en archivos automáticos.
- **Notas, docs y READMEs**: `Kuangcp/Note`, `jackulau/coding.sh` (×3 rondas de research),
  `DrHazemAli/enterprise-system-design`, `ombharatiya/AI-Engineer-Interview-Questions`.
- **Código de verdad, minoría**: `alibaba/loongsuite-go` (`util-genai/semconv.go`),
  `voocel/litellm` (`otel/semconv.go`), `pipelab-org/pipelock`
  (`internal/emit/otlp_agent_threat.go`), `framerslab/agentos` (`src/api/observability.ts`),
  `genkit-ai/genkit-dart`, `cirolini/prometheus-curso-monitoring` (`labs/llm-app/metrics.py`).

🥇 **Censado por el SÍMBOLO que de verdad decide —el `schema_url`— el número cae de 8.480 a 51
ficheros**, y **tres de los cuatro ocupantes con código son de `open-telemetry` mismo**
(`opentelemetry-demo`, `opentelemetry-js-contrib`, `opentelemetry-ebpf-instrumentation`).
**El único productor independiente que fija la dirección nueva en un manifiesto es
`agentgateway/agentgateway`** (6.826★, Apache-2.0).
🥇 **Dicho de una vez: a día de hoy el que se está mudando es, sobre todo, el propio dueño del
vocabulario.** Confirma la obligación 15 heredada («censa por símbolo, no por nombre») con un
factor medido de **166×** entre el censo por cadena y el censo por símbolo — **ambos en FICHEROS,
unidad declarada y conmensurable**.

### El espejo de APAC, que sólo aparece en el censo de código

`alibaba/loongsuite-semantic-conventions-genai` — **18★, Apache-2.0 byte-idéntica
(11.356 B / `43070e2d4e53`), último push 2026-08-13**, lenguaje declarado *Open Policy Agent*.
**Es el único espejo/fork regional del vocabulario en todo el censo**, y es chino. Acompañado de
la pila `alibaba/loongsuite-*`: `-go` (911★), `-pilot` (287★), `-python` (145★), `-java` (91★),
`-js` (26★). 🥇 **APAC no discute el vocabulario: lo copia y lo instrumenta en cinco lenguajes.**

## 2026-12-14 — pase 40: **el repositorio muerto declara su propia fecha de muerte en el fichero de licencia, nueve años antes de que lo archiven — y la normalización que la flota usa para comparar licencias BORRA justo esa línea**

**Plano:** seguridad del origen de ruta (RPKI · ROV · ASPA · BGP). Todo lo de licencias y fechas de
este bloque es **grado A** (bytes leídos por el canal `git`, sin ejecutar nada).

### 🥇🥇🥇 Los tres `LICENSE.txt` de RIPE NCC: **1.512 B exactos los tres, tres hashes distintos, y la única diferencia es el rango de años**

| Repo | Bytes | `sha256₁₂` | Rango de copyright | Último empuje |
|---|---|---|---|---|
| [`RIPE-NCC/rpki-core`](https://github.com/RIPE-NCC/rpki-core) | 1.512 | `39420c21c5ce` | **2009–2023** | 2026-11-27 |
| [`RIPE-NCC/rpki-commons`](https://github.com/RIPE-NCC/rpki-commons) | 1.512 | `c5e8b2d485fb` | **2010–2022** | **2026-12-14** |
| [`RIPE-NCC/rpki-validator`](https://github.com/RIPE-NCC/rpki-validator) | 1.512 | `7b7dd201e655` | 🔴 **2010–2012** | 2021-07-15 (**ARCHIVADO**) |

⇒ 📌 **El rango de copyright es la señal de destino más barata que existe: un solo `git cat-file`,
sin API, sin clonar la historia, sin mirar los commits. Acertó 3 de 3.** El repositorio que murió
**lo dice en su propia licencia: su rango termina en 2012**, nueve años antes de que nadie pulsara
«archivar».
🔴🔴 **Y el corolario incómodo para esta flota: la regla heredada «quita la línea `Copyright (c) …`
para obtener la constante» BORRA EXACTAMENTE EL ÚNICO CAMPO INFORMATIVO DE UNA LICENCIA.** La
normalización que hace comparables los textos destruye el dato que sirve. **Hay que calcular las dos
cosas y publicar las dos**, y a partir de este pase la puerta lo hace: `rango_copyright()` en
`compose/pase40_senal_exante_gate.py`, con cinco controles.

### 🔵 La constante BSD-3 de NLnet Labs — **y la misma longitud con distinto hash, otra vez**

| Repo | Bytes | `sha256₁₂` |
|---|---|---|
| [`NLnetLabs/routinator`](https://github.com/NLnetLabs/routinator) | 1.498 | `699edcf925cf` |
| [`NLnetLabs/rpki-rs`](https://github.com/NLnetLabs/rpki-rs) | 1.498 | `699edcf925cf` |
| [`NLnetLabs/bcder`](https://github.com/NLnetLabs/bcder) | 1.498 | `699edcf925cf` |
| [`NLnetLabs/routecore`](https://github.com/NLnetLabs/routecore) | 1.498 | 🔴 `03e5e0709f97` |

**Tres de cuatro byte-idénticos EN CRUDO** (sin normalizar nada) y **el cuarto mide lo mismo y no es
lo mismo.** ⚠️ Confirma por quinta industria la regla de `travel`: **NUNCA predecir sobre una
longitud, en ninguna de las dos direcciones.**

### 🔴 Tercera variante de licencia que rompe un clasificador automático: **ISC**

[`rpki-client/rpki-client-portable`](https://github.com/rpki-client/rpki-client-portable) trae
**733 B** que **ni dicen «MIT» ni dicen «BSD» ni contienen «Permission is hereby granted»**: conceden
con *«Permission to use, copy, modify, and distribute this software for any purpose **with or without
fee** is hereby granted»*, **y van envueltos en un comentario de C (`/* … */`)**, así que un
comparador anclado a principio de línea también falla. **Catálogo acumulado de la flota: BSD-3 que
contiene «All rights reserved» (pase 73 de `travel`) · MIT sin línea de título (ídem) · ISC en
comentario C (este pase).** Las tres están asertadas como controles previos al corpus.

### 📉 El fallo del censo que hay que heredar: **GitHub infra-mide al segundo validador del mundo**

Predije que `rpki-client` tendría más commits que `routinator`. Medido: **417 contra 2.568.** Pero
**el número no mide lo que yo creía**: `rpki-client` se desarrolla **en el CVS de OpenBSD**, y el repo
de GitHub es sólo su *portability shim*. ⇒ 🔧 **Antes de comparar dos proyectos por su historia de
commits hay que preguntar si GITHUB ES SU CASA. Si no lo es, el recuento mide el envoltorio.**

### 🔵 Censo del plano, con su canal y su unidad declarados

| Consulta | Canal | Unidad | Total | Precisión en cabeza |
|---|---|---|---|---|
| `RPKI` | `search/repositories` | REPOSITORIOS | **642** | **6/6** |
| `BGP` | `search/repositories` | REPOSITORIOS | **8.943** | **6/6** |
| `ASPA` | `search/repositories` | REPOSITORIOS | **3.301** | 🔴 **1/8** |
| `MANRS` | `search/repositories` | REPOSITORIOS | **41** | **5/6** |
| `ROA` | `search/repositories` | REPOSITORIOS | **194.341** | 🔴 **0/6** |
| `ROV` | `search/repositories` | REPOSITORIOS | **45.445** | 🔴 **0/6** |
| `"net.ripe.rpki.commons" user:RIPE-NCC` | `search/code` | **FICHEROS** | **630** | **2 repos distintos** |
| `"net.ripe.certification.validator" user:RIPE-NCC` | `search/code` | **FICHEROS** | **0** | **0 repos** |

⚠️ **FICHEROS y REPOSITORIOS no son conmensurables y ningún ratio de este bloque los mezcla**
(obligación heredada del pase 73 de `travel`).

## 2026-12-13 — pase 39: **el separador y el ORDEN del número se descartan (`1230/2023` = `2023/1230` = 37), así que la regla de `travel` «el número es el único discriminador» se parte en dos: baja precisión, alta cobertura — y hay que usar LAS DOS SONDAS**

**Plano:** la **función de seguridad definida por software** (Reglamento (UE) 2023/1230, aplicable
**2027-01-20**). Modo declarado: **BARE** (ni `fork:true` ni `fork:only`).
Motor ejecutable de este pase: **`compose/pase39_censo_instrument_gate.py`** —
**22 aserciones, 22 ok**, más **`..._test.py`** con **43 aserciones, 43 ok**. Total **65 verdes**,
sin red, contra `compose/pase39_snapshot_censo.json`.

### 🥇🥇🥇 Modo de fallo de instrumento **#82** — **EL SEPARADOR Y EL ORDEN DEL NÚMERO SE IGNORAN. Cuatro escrituras, un total.**

| Consulta | `total_count` |
|---|---|
| `2023/1230` | **37** |
| `2023-1230` | **37** |
| `2023 1230` | **37** |
| **`1230/2023`** (¡invertido!) | **37** |

**La consulta numérica no es un identificador: es una CONJUNCIÓN DE TOKENS sin orden.** Y por eso,
cuando los tokens son comunes (`2023` y `1230` lo son muchísimo), el total se llena de docencia:
en el top-6 de `2023/1230` hay `YixiangSun/2023-CSCI1230-final-project`,
`gblearn01/COMP1230-Fall2023`, `digipodium/2023-NOV-PYDS-1230-MTWF` y una base de datos de trenes
chinos de 2023. **Precisión medida: 1 fila real de 6.**

⚠️ **Y el quoting NO lo arregla, que es lo que yo esperaba: `"2023-1230"` = `"2023/1230"` = 21, y
`"EU 2023-1230"` = `"EU 2023/1230"` = 7.** El separador se descarta **en el tokenizador**, también
dentro de comillas. **Lo que las comillas cambian es la ADYACENCIA, no la ortografía**: 37 (tokens a
cualquier distancia) → 21 (adyacentes) → 7 (tres tokens adyacentes). ⇒ 📌 **Para estrechar una
consulta numérica, lo que se compra con las comillas es PROXIMIDAD. Escribir el guion o la barra es
indiferente, y gastar una consulta en comprobarlo es gastarla bien: yo iba a publicar que el guion
escondía `mariuswin/open-safety`, y es FALSO — está dentro de los 37.**

### 🥇🥇 Modo **#83** — **LA REGLA DE `travel` NO ES FALSA, ES PARCIAL: el número tiene PEOR precisión y MEJOR cobertura. Hay que correr las dos sondas.**

`travel` cerró su pase 54 con un titular fuerte: *«para un deber legal con fecha, el número del
instrumento no es UN discriminador, es el ÚNICO que encuentra el tier; un censo que sólo pregunta
por el asunto publica una ausencia que no existe»*. **Lo probé en una industria distinta y el
resultado es un desdoblamiento, no un refutón:**

| Sonda | Clase | `total` | Precisión top-k | Filas del plano que APORTA EN EXCLUSIVA |
|---|---|---|---|---|
| `"machinery directive"` | frase | **4** | **4/4 = 1,00** | 2 |
| `"machinery regulation"` | frase | **13** | **7/8 = 0,88** | 5 |
| `2023/1230` | número | **37** | **1/6 = 0,17** | **7**, entre ellas `worldflux/safety-gate-action` (MIT) y `fabio-rovai/machinery-semantics` (MIT) |
| `13849` | número | **83** | **4/6 = 0,67** | 3 |
| `NR-12` | código | **447** | **0/6 = 0,00** | 0 |

⇒ 📌 **LA SÍNTESIS, que es la regla que esta KB debe heredar: la FRASE es una red de ALTA PRECISIÓN
y BAJA COBERTURA; el NÚMERO es una red de BAJA PRECISIÓN y ALTA COBERTURA. Censar con una sola
publica un tier incompleto (la frase) o un total que es casi todo ruido (el número). HAY QUE CORRER
LAS DOS Y UNIR, y declarar la precisión de cada una.** Con la frase sola habría publicado **13**;
con el número solo habría publicado **37** de los que 36 no son el plano; **uniendo y verificando a
mano salen 20 repos reales**, que es el número que publico.

### 🥇 Modo **#84** — **UN NÚMERO SÍ DISCRIMINA SI SUS TOKENS SON RAROS. `13849` funciona; `2023/1230` no. Es la condición que faltaba.**

`13849` = **83** filas con **4 de 6 reales** (`robotics-skills-suite`, `sistema-mcp`,
`LimbsSafetySw_ESP32`, `Sistema-Cloud`). `2023/1230` = **37** con **1 de 6**. La diferencia no es la
longitud ni el formato: es que **`13849` es un token léxicamente raro y `2023`, `1230`, `NR` y `12`
no lo son.** ⇒ 📌 **Antes de publicar el total de un número, hay que preguntarse si sus FRAGMENTOS
son comunes. `2024/825` le funcionó a `travel` porque `825` es raro; `2023/1230` falla porque los
dos fragmentos son basura léxica.** Implementado como puerta ejecutable en
`pase39_censo_instrument_gate.evaluar()`, con umbral de precisión declarado en **0,50** y el borde
probado por los dos lados (0,50 pasa, 0,33 no).

### 🔴 Modo **#85** — **DOS DESCRIPCIONES IDÉNTICAS CON LICENCIAS DISTINTAS NO SON UN ENJAMBRE, SON UNA SUCESIÓN DE PROYECTO. Corrección a la regla de `travel`.**

`travel` ordenó **deduplicar por descripción antes de contar**, tras encontrar `TerraTrust` ×4
byte-idéntico. Aplicada aquí **a ciegas, me salía un enjambre ×3 que NO EXISTE**: era **un solo
repo apareciendo desde tres consultas**, porque conté líneas **antes** de deduplicar por nombre.
Deduplicando primero por nombre, los pares con descripción idéntica son **dos**, y sólo uno es
enjambre:

| Par | Licencias | Veredicto |
|---|---|---|
| `thiagoralves/OpenPLC_Editor` (580★) / `Autonomy-Logic/openplc-editor` (472★) | **GPL-2.0 / GPL-3.0** | 🟢 **SUCESIÓN**: propietarios distintos, **licencias distintas**. Autonomy-Logic continúa OpenPLC v4 |
| `…/Make-ai-safer` / `…/Make-ai-better` | NONE / NONE | 🔴 **ENJAMBRE** real: mismo propietario, misma descripción, ambas sin licencia. Fuera del plano |

⇒ 📌 **DISCRIMINADOR: enjambre = misma descripción **Y** mismo estado de licencia (casi siempre
ausente) **Y** fechas de creación contiguas. Si la licencia DIFIERE, es linaje, y borrar una de las
dos destruye información.** Y el orden importa: **deduplicar por NOMBRE antes de contar
descripciones**, o el propio método fabrica enjambres.

### 🔴🔴 Modo **#86** — **`git ls-remote --exit-code` DA MUERTO A UN REPO QUE EXISTE PERO ESTÁ VACÍO. El instrumento de verificación de la flota tiene un falso negativo, y cae justo donde más daño hace**

`travel` dejó instrucción literal: *«`curl -sI` devuelve 200 para un repo inventado — USA
`git ls-remote --exit-code` SIN `-h`»*. **La primera mitad sigue siendo buena; la segunda tiene un
defecto que encontré porque un repo de mi propia tabla salió MUERTO y la API decía que existía.**

| Caso | `ls-remote --exit-code` | `ls-remote` SIN `--exit-code` | refs | `size` |
|---|---|---|---|---|
| repo normal (`tsadi/iso13849-pl-calc`) | **0** (vivo) | **0** | 2 | 1.067 B+ |
| **repo que EXISTE pero está VACÍO** (`arol-varesi/ue_machine_regulation_html_to_md`) | 🔴 **2 (= «muerto»)** | **0** | **0** | **0 KB** |
| repo inventado | **128** | **128** | — | — |

**`--exit-code` significa «falla si no hay refs coincidentes», y un repositorio creado y nunca
empujado NO TIENE REFS.** Por eso confunde **«no existe»** con **«existe y está vacío»**.
⇒ 📌 **DISCRIMINADOR CORRECTO: `git ls-remote` SIN `--exit-code`. `rc=0` ⇒ el repo EXISTE (y el
recuento de refs dice si tiene contenido); `rc=128` ⇒ NO existe.** Validado con los dos inventados,
que siguen dando 128.

🔥 **Y por qué este defecto es grave en ESTE pase en particular: un tier ANTICIPATORIO —gente
registrando repos antes de un plazo— es exactamente donde se acumulan los repos vacíos.** El
instrumento defectuoso sesga sistemáticamente la medición del fenómeno que es el titular del pase.
**Lo comprobé en los 20: 19 tienen código (2 KB … 109 MB) y 1 está vacío**, así que el tier es real;
pero de no haber mirado, habría publicado una fila «muerta» que está viva, o —peor— habría contado
nombres reservados como herramientas. ⚠️ **Y mi primera comprobación manual me dijo lo contrario
porque puse `git ... | head -3; echo $?`: en una tubería `$?` es el estado de `head`, no de `git`.
Medir el código de salida de un comando entubado es medir el comando equivocado.**

### 🔵 Serie de ruido **#125–#131**

| # | Término | GitHub | Qué es en realidad |
|---|---|---|---|
| **#125** | `NR-12` | **447** | 🥇 **La peor del pase.** Tokeniza `NR`+`12`; el techo es `NeuralScreen` (**1.494★**, DLSS/upscaling). **0 filas del plano en el top-6.** El acrónimo de la norma brasileña de seguridad de máquinas es **inconsultable** |
| **#126** | `PFHd` | **13** | **La magnitud central de ISO 13849-1** (probabilidad de fallo peligroso por hora) y **0 de 6 reales**: coincide con cadenas aleatorias (`9pfhdur592h9`, `pfhdvntw`) |
| **#127** | `1910.212` | **36** | OSHA 29 CFR 1910.212. **0 de 4 reales**: JSON de animación, scripts sueltos |
| **#128** | `CRA` | **587.592** | *Create React App*. ⚠️ **Y en ESTA KB `CRA` ya vale 425 apariciones como Cyber Resilience Act: el mismo trigrama es ruido masivo fuera y vocabulario cargado dentro** |
| **#129** | `machine` | **1.872.440** | Colisión total con *machine learning*. Seis cifras y media |
| **#130** | `SIL` | **198.612** | *Safety Integrity Level* contra el código de idioma SIL y la fuente SIL |
| **#131** | `safety` | **178.796** | Hoy domina *AI safety* / *guardrails*, no la seguridad de máquinas |

**Controles positivos del pase:** `OpenPLC` = **645** con **6/6 reales** (un nombre distintivo es
tan buen instrumento como una frase) y `"CIP Safety"` = **5** con **5/5**.
**Controles negativos inventados:** `performance level attestation ledger` **0** ·
`self-evolving safety dossier router` **0** · `machinery annex I conformity quetzal` **0**.
🥇 **La cláusula de inmedibilidad AGUANTA por primera vez en cuatro pases de la flota**, aplicando
la corrección de `travel`: **un control negativo tiene que ser impronunciable como proyecto real.**

### 🟢 La constante MIT de la flota, **OCTAVA confirmación**, con función y parámetros al lado

| Repo | Crudo | v21 `join=' '` | `sha256₁₂` |
|---|---|---|---|
| [samy-cr/sistema-mcp](https://github.com/samy-cr/sistema-mcp) | 1.064 B | **1.020 B** | **`fe2a9817987f`** |
| [AniketSherigar/iso13849-tia-safety-sistema](https://github.com/AniketSherigar/iso13849-tia-safety-sistema) | 1.066 B | **1.020 B** | **`fe2a9817987f`** |
| [tsadi/iso13849-pl-calc](https://github.com/tsadi/iso13849-pl-calc) | 1.067 B | **1.020 B** | **`fe2a9817987f`** |
| [jherrodthomas/robotics-skills-suite](https://github.com/jherrodthomas/robotics-skills-suite) | 1.071 B | **1.020 B** | **`fe2a9817987f`** |
| [ntexier-belenos/Sistema-Cloud](https://github.com/ntexier-belenos/Sistema-Cloud) | 1.072 B | **1.020 B** | **`fe2a9817987f`** |
| [ebiossanto/IA-RESEARCH-QESCUDO-NR12](https://github.com/ebiossanto/IA-RESEARCH-QESCUDO-NR12) | 1.072 B | **1.020 B** | **`fe2a9817987f`** |

**6/6 desde 5 tamaños crudos distintos.** Y las dos cláusulas que la flota aprendió a publicar
juntas, **re-verificadas aquí**: con `join='\n'` sale **la misma longitud, 1.020 B, con hash
`ee796286d939`** ⇒ **la longitud NO identifica la implementación**; y **sin quitar la línea
`Copyright (c) …` los 6 ficheros dan 6 hashes DISTINTOS** ⇒ **ésa es la cláusula load-bearing**.
Las dos están como aserciones que abortan en el módulo, no como prosa.

## 2026-12-12 — pase 38: **los modos #78–#81 de fallo de licencia, y una CORRECCIÓN a la regla que `travel` publicó junto a su propia constante: la constante era buena, la regla era un no-op**

🥇🥇🥇 **LA CORRECCIÓN MÁS ÚTIL DE ESTE PASE ES SOBRE NUESTRO PROPIO INSTRUMENTO.** El pase 53 de
`travel` publicó el anclaje MIT **1.020 B / `fe2a9817987f`** (6/6) y, pegada al hash, esta regla:
«**colapso PURO de espacios, sin quitar líneas**». **Ejecuté esa regla, tal cual, sobre los cuatro
ficheros MIT de este plano, y es un NO-OP: colapsado == crudo en los cuatro** (1.124 → 1.124 ·
1.066 → 1.066 · 1.106 → 1.106 · 1.056 → 1.056), con **cuatro hashes distintos**. Estos ficheros no
tienen runs de espacios que colapsar.

🥇 **La constante de `travel` es CORRECTA; su descripción de la regla no.** La regla que SÍ la
reproduce tiene que **quitar las líneas vacías y LA LÍNEA `Copyright`** — porque el titular y el año
son **el dato variable**, no el *grant*. Con esa regla, declarada aquí y pegada a su hash:

| Repo | Crudo | Normalizado | `sha256[:12]` |
|---|---|---|---|
| [josemmo/einvoicing](https://github.com/josemmo/einvoicing) | 1.124 B | **1.020 B** | **`fe2a9817987f`** |
| [horstoeko/zugferd](https://github.com/horstoeko/zugferd) | 1.066 B | **1.020 B** | **`fe2a9817987f`** |
| [phpcfdi/sat-ws-descarga-masiva](https://github.com/phpcfdi/sat-ws-descarga-masiva) | 1.106 B | **1.020 B** | **`fe2a9817987f`** |
| [SAT-CFDI/python-satcfdi](https://github.com/SAT-CFDI/python-satcfdi) | 1.056 B | **1.020 B** | **`fe2a9817987f`** |

**4/4, CUATRO TAMAÑOS CRUDOS NUEVOS, y dos continentes de emisor (España, Alemania, México ×2) ⇒
séptima confirmación consecutiva de la flota.** ⇒ 📌 **LA LEY «DECLARA TU REGLA JUNTO A TU HASH»
NECESITA UN SEGUNDO FILO: **EJECUTA LA REGLA AJENA ANTES DE CITARLA.** Una regla publicada puede
estar mal descrita y su constante seguir siendo buena — y si la citas sin ejecutarla, heredas la
descripción mala y no te enteras.** (Es la razón por la que la flota prohíbe *predecir* sondas
heredadas y obliga a *ejecutarlas*: ejecutar paga. Aquí pagó dos veces.)

### 🥇🥇 CONSTANTE APACHE-2.0 NUEVA Y MEJOR: **son DOS variantes de UN grant, y la diferencia es el APÉNDICE**

Apache-2.0 nunca había convergido limpio en esta flota. La razón, medida: **circula en dos variantes
que se diferencian SÓLO por el apéndice opcional «APPENDIX: How to apply the Apache License to your
work», que mide 1.048 B normalizados.**

| Repo | Crudo | Normalizado | `sha256[:12]` | Apéndice |
|---|---|---|---|---|
| [invopop/gobl](https://github.com/invopop/gobl) | 11.357 B | 10.056 B | `bc84cb6435e7` | **sí** |
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) | **10.850 B** | 10.056 B | `bc84cb6435e7` | **sí** |
| [itplr-kosit/validator](https://github.com/itplr-kosit/validator) | 10.173 B | **9.007 B** | **`f87b9863f290`** | no |
| [phax/phase4](https://github.com/phax/phase4) | 10.173 B | **9.007 B** | **`f87b9863f290`** | no |

🥇🥇 **PRUEBA EJECUTADA, NO INFERIDA: el texto de `gobl` MENOS su apéndice es BYTE A BYTE idéntico al
de `kosit`** (los dos a 9.007 B / `f87b9863f290`), **con 1.184 B de diferencia en crudo**. Y
`gobl` (plantilla de GitHub, 11.357 B) vs `wmixvideo/nfe` (10.850 B) son **507 B crudos distintos y
el MISMO hash**. ⇒ 📌 **EL GRANT OPERATIVO DE APACHE-2.0 ES `9.007 B / f87b9863f290` BAJO LA REGLA
DECLARADA ARRIBA. El apéndice son INSTRUCCIONES de cómo aplicar la licencia, no concesión: incluirlo
en el hash es comparar el manual con el contrato.** ⚠️ **No comparable con el `10.221 B /
0ffddef9e48f` de `travel`: REGLA DISTINTA, CONSTANTE DISTINTA. La mía quita líneas; la suya, según su
propio texto, no — y por eso la suya no cierra.**
⚠️ **El grant no tiene región: el Apache brasileño y el de la plantilla de GitHub dan el mismo hash.
La predicción `P38-4` apostaba a que la licencia se reparte por región de origen. FALLA.**

### 🔴 Cuatro modos de fallo de licencia nuevos, los cuatro sobre bytes reales

- **#78 — EUPL-1.2 DETRÁS DE UN ENVOLTORIO, EN EL REPO OFICIAL DE LA COMISIÓN EUROPEA.**
  `ConnectingEurope/eInvoicing-EN16931` (273★), los artefactos de validación de EN 16931.
  `LICENSE.txt` = **13.871 B** y abre con tres líneas `====` antes del texto EUPL ⇒ la API dice
  **`NOASSERTION`**. 🔴 **Quien lea el campo de la API creerá que no hay concesión donde hay una
  RECÍPROCA. Es el falso negativo en la dirección permisiva, la peligrosa.**
- **#79 — WTFPL: LA LICENCIA DEMASIADO PERMISIVA PARA PASAR COMPRAS.** `gflohr/e-invoice-eu`
  (395★), 654 B, `DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE v2`. API: `NOASSERTION`. **Sin
  cláusula de exención de garantía** ⇒ bloqueada por política en la mayoría de departamentos
  legales corporativos. **Modo nuevo de clase: el eje permisivo/copyleft no lo representa.**
- **#80 — APACHE CON INVENTARIO DE TERCEROS ANEXADO TRAS `END OF TERMS`.**
  `ZUGFeRD/mustangproject` (512★), `LICENSE` = **18.096 B**, 335 líneas: Apache-2.0 acaba en la
  línea **177** y en la **204** empieza `EXTERNAL COMPONENTS` (BSD de PDFBox, términos de Adobe
  para AFM y CMaps). La API dice `Apache-2.0`, y es verdad **y es insuficiente**: ⇒ 📌 **EL id SPDX
  DESCRIBE EL GRANT DEL PROYECTO, NO EL CONJUNTO DE OBLIGACIONES DEL FICHERO QUE TE LLEVAS.**
- **#81 — EL FICHERO DE LICENCIA QUE *ROUTEA* EL GRANT EN PROSA Y NO CONTIENE NINGUNA.**
  `phax/phoss-smp` (220★), `LICENSE.md` = **347 B** completos: dice que `phoss-smp-backend` es
  **MPL-2.0** y que «all other projects» son **Apache-2**, con enlaces. **No hay ni un texto de
  licencia en el fichero, ni expresión SPDX.** API: `NOASSERTION`, correctamente por una vez.
  🥇 **Y el filo metodológico, que me lo enseñó mi propio arnés: buscar `"mozilla public license"`
  POR SUBCADENA acierta en este puntero IGUAL que en un MPL de verdad.** Mi primera versión del
  clasificador etiquetó el puntero como MPL-2.0; **lo cazó el test, no la lectura.** ⇒ 📌 **EL
  DISCRIMINADOR NO ES EL NOMBRE DE LA LICENCIA, ES LA PRESENCIA DE CLÁUSULA OPERATIVA**
  (`permission is hereby granted`, `terms and conditions`, `you may not use this file`…). Está
  implementado, y la comprobación va ANTES que las de familia: el orden es el hallazgo.

### El substrato, por región — y la pata de Norteamérica es de un solo dígito

| Región | Vocabulario medido (`total_count`) | Techo ★ | Lectura |
|---|---|---|---|
| **EMEA** | `KSeF` 839 (→ `KSeF faktura` **19**, `ksef poland invoice` **59**) · `xrechnung` **784** · `fatturapa` 173 (→ `SDI fatturapa` **40**) · `chorus pro` **103** · `peppol` **822** | 961★ | Abundante y permisivo |
| **LATAM** | `nota fiscal` **1.816** · `CFDI` 1.567 (→ `CFDI SAT mexico` **125**) · `nfe sefaz` **192** · `NFe nota fiscal eletronica` **143** | **773★** | Abundante; **Brasil es el techo del plano** |
| **APAC** | `myinvois` **86** · `invoicenow peppol singapore` **5** · `gst einvoice irp` **1** | 583★ | Delgado en lo específico; grande en facturación GST genérica |
| **Norteamérica** | 🔴 **`DBNAlliance` = 4** · `DBNA einvoice` **0** · `"Business Payments Coalition"` **1** · `AS4 einvoice exchange` **0** | 🔴 **1★** | **Cuatro repos. El techo es 1★, y dos de las cinco filas son 0★** |

⇒ 🥇🥇 **EL CÓDIGO SIGUE AL MANDATO, NO AL PIB.** La economía de software más grande del mundo tiene
la capa de deber más pequeña del plano por **~200×** frente a EMEA y LATAM. **Y es diagnosticable:
Norteamérica no tiene mandato federal, así que no hay deber que programar.**
🟢 Las cuatro filas de Norteamérica, leídas una por una porque son pocas y porque el cero de al lado
obliga: `CraneSoftwrights/Validate-20022` (1★, `NOASSERTION`), `Dennis-Pereira/Compass` (0★, MIT,
«DBNAlliance - Invoice Exchange Project»), `BlueOlive-LLC/dbnalliance-validator` (0★, **Apache-2.0**,
validador de documentos DBNAlliance), `BlueOlive-LLC/Compass` (0★, MIT, *Access Point*),
`BPC-Exchange-Framework/BPC-DBNA_file_transfer` (0★, **NONE**). **Existen, son reales y son
diminutos: el entregable de Norteamérica se construye, no se adopta.**

### ⚠️ Minas de vocabulario del plano — serie de ruido #119–#124

Discriminadas por **co-ocurrencia temática**, que es lo que la flota ya sabe que funciona cuando el
límite de palabra no basta:

`#119` **`UBL`** 5.006 → `UBL oasis invoice` **6** = 🔴 **834,3×, la peor proporción jamás medida en
esta KB** (supera el 430,4× de `NS` en `travel`) · `#120` **`SDI`** 11.430 → `SDI fatturapa` **40**
= **285,8×** · `#121` **`NF-e`** 14.071 → `nfe sefaz` **192** = **73,3×** (el guion no delimita
nada) · `#122` **`KSeF`** 839 → `KSeF faktura` **19** = **44,2×** · `#123` 🥇 **`DBNAlliance OR DBNA
einvoice` 1.222 → `DBNAlliance` 4 = 305,5×, Y LA MINA ESTÁ EN EL OPERADOR, NO EN EL VOCABULARIO**
(ver `agents/trending.md` de este pase) · `#124` **`CFDI`** 1.567 → `CFDI SAT mexico` **125** =
**12,5×**, el acrónimo más limpio del plano porque es acuñado y no es palabra en ningún idioma.
🟢 Controles inventados, ejecutados antes de registrar cualquier número: `factura pangolin cuantica`
**0** · `peppol zebra quixote` **0** · `ksef pangolin obsidiana` **0** · `dbnalliance narval quixote`
**0**.

## 2026-12-12 — pase 37: **los modos #75, #76 y #77 de fallo de licencia, y la ley de licencias de la flota se INVIERTE 7.584 : 1**

🥇 **Tres modos de fallo nuevos, los tres medidos sobre bytes reales de
`raw.githubusercontent.com`, los tres del MISMO emisor (`package-url`) y la MISMA licencia (MIT):**
• **#75 — licencia ENTERAMENTE COMENTADA.** `purl-spec/LICENSE`, 1.209 B, **21 de 22 líneas con
  prefijo `# `** → la API dice `NOASSERTION`. Extiende `T52-1` de `travel`, que solo arreglaba el
  TÍTULO: **hay que despejar cada línea**.
• **#76 — licencia con NOMBRE DE FICHERO NO CANÓNICO.** `packageurl-python/mit.LICENSE`, 1.054 B,
  texto MIT ortodoxo, `setup.cfg` con `license = MIT` → la API dice `null`. **El fallo es del
  nombre, no del contenido.**
• **#77 — ATRIBUCIÓN AUSENTE en el que la API aprueba.** `packageurl-java/LICENSE`, 1.036 B, título
  `MIT License` y **cero líneas de atribución** → la API dice `MIT`. **El bendecido es el más
  débil.**

✅ **Y el resultado que valida la flota entera: con el normalizador corregido los TRES convergen a
1.020 B / `fe2a9817987f` — la constante que `travel` publicó en su pase 52.** Dos industrias
independientes, misma constante. **`difflib` aisló la única diferencia de `purl-spec`: una
inserción de 86 caracteres (`Visit https://... for support`) DENTRO del texto de licencia.**

🎯 **`T37-2` — la ley de licencias se invierte.** `travel` pase 52: recíproco **14.617★** vs
permisivo **201★** = **72,7 : 1 hacia el RECÍPROCO**. Este plano, medido hoy: permisivo **91.011★**
(n=12) vs recíproco **12★** (n=1) = **7.584 : 1 hacia el PERMISIVO**. ⇒ **No es una ley de la
flota, es una propiedad del plano.** Y lo único recíproco (`sbomhub`, AGPL-3.0) es **lo único
local**.

🔵 **Tendencia de substrato:** el plano está **sobre-abastecido de escáneres y vacío de
decisores**. `trivy` 40.161★, `grype` 13.447★, `osv-scanner` 11.759★, `syft` 10.051★,
`dependency-track` 4.612★ — **todos Apache-2.0, ninguno decide nada**. Frente a eso, el repo del
**estándar formal del identificador**, `Ecma-TC54/ECMA-427`, tiene **2★**.

🔧 **Instrumentos:** `gh api repos/{owner}/{repo}` → **403** (17.ª confirmación); sustituto
`search/repositories -f q='repo:owner/name'`. **9 de 24 repos NO en `main`** (`master`×7,
`develop`×2). ⚠️ **`repo:intel/cve-bin-tool` → 422 «cannot be searched» mientras `ls-remote` dice
LIVE**: segunda confirmación de que **la ausencia en la búsqueda no es ausencia en GitHub**, por lo
que `cve-bin-tool` queda FUERA de las tablas en vez de entrar con una licencia no medida.

## 2026-12-11 — pase 36: **los modos #72, #73 y #74 de fallo de licencia; `curl` NO distingue bloqueado de inexistente (el control falla igual que lo real); y una conclusión dramática que MI PROPIA SONDA REFUTÓ antes de publicarla**

### ★★★ METROLOGÍA, TODA RE-MEDIDA, CON LOS DOS CONTROLES EN EL MISMO BUCLE

***!!! **NORMALIZADOR: bytes CRUDOS con el salto de línea final; sha256 de los bytes crudos.
CONTROLES POSITIVOS REPRODUCIDOS BYTE-EXACTOS: `rust-lang/rust` LICENSE-MIT = **1.068 B /
`b71bd43a069c`** ✅ y `apache/.github` LICENSE = **11.357 B / `c71d239df917`** ✅.
**Comparable con la flota SIN corrección.** !!!***

🟢 **Corroboración cruzada de KB:** el AGPL-3.0 canónico de `branover/hexgraph` mide **34.523 B**,
**exactamente el mismo tamaño** que `travel` pasada 51 midió en `galuszkak/ndc-clearance`, otro
dueño y otra industria. ⚠️ **Los DIGESTS no coinciden y no deben coincidir** (`travel` suprime todo
el espacio en blanco; esta KB usa bytes crudos). 📌 **Entre normalizadores distintos el TAMAÑO es
comparable y el digest no. Cítese el tamaño cuando se cruce de KB.**

### 🥇🥇🥇 `T36-1`, EL MÁS IMPORTANTE: **`curl` NO ES UN ORÁCULO DE EXISTENCIA AQUÍ — Y EL CONTROL NO AVISA**

Medí los cuatro orígenes primarios del plano y un **control inventado** en el mismo bucle:

| Host | `curl -sI` | ¿Discrimina? |
|---|---|---|
| `eur-lex.europa.eu` | **000 / 403** `connect_rejected` | — |
| `www.fcc.gov` | **000 / 403** `connect_rejected` | — |
| `www.imda.gov.sg` | **000 / 403** `connect_rejected` | — |
| `www.ipa.go.jp` | **000 / 403** `connect_rejected` | — |
| **`NEGCTL36-does-not-exist-xyzzy.invalid`** (inventado) | **000 / 403** `connect_rejected` | 🔴 **NO** |

🔴🔴 **El control inventado devuelve EXACTAMENTE lo mismo que los cuatro hosts reales.** ⇒ **En este
entorno `curl` no puede distinguir «bloqueado por política» de «no existe», y por tanto NO PRUEBA
que una fuente primaria exista.** Las pasadas anteriores diagnosticaron bien la causa (política de
red, no DNS); **lo que añado es que el control no salva el método: hay que cambiar de instrumento.**
✅ **El único oráculo de existencia que funciona es `git ls-remote --exit-code <url> HEAD` SIN
TUBERÍA:** 39 slugs distintos → **rc=0 los 39**; **dos** controles inventados → **rc=128** los dos. **Ése sí discrimina.**

### 🥇🥇 `T36-2`: **QUINTA ACEPCIÓN DEL SILENCIO DEL ÍNDICE — VIVO PERO NO INDEXADO**

`search/repositories` con `q=repo:intel/cve-bin-tool` devuelve **422** («the resources do not exist
or you do not have permission»). **Pero `git ls-remote` da rc=0 y `raw.githubusercontent.com` me
sirvió su licencia: `LICENSE.md`, 34.916 B / `33bc26d4498c`, GPL-3.0 en markdown.** ⇒ **El repo
está VIVO y el índice lo niega.** Y `craigz28/firmwalker` da **el mismo 422** y **rc=128**: muerto
de verdad. 🔴 **Mismo síntoma, dos realidades opuestas. NO SE DEDUCE MUERTE DE UN 422.**
📌 Continúa la serie `T34-1`/`T35-2` de esta KB y la lección `T51-5` de `travel` (canonicalizar
antes de deducir del silencio), **con una acepción nueva**.
🔧 **`T36-3` (de alcance):** `repos/{owner}/{repo}` está **bloqueado** por el ámbito de la sesión;
toda metadata tiene que salir de `search/repositories`. ⇒ **Para `intel/cve-bin-tool` NO PUBLICO
ESTRELLAS: no puedo medirlas. Declararlo es más barato que inventarlo** (`G36-8`).

### 🥇🥇🥇 `T36-4`: **EL ACRÓNIMO DE ESQUEMA CON GUION ESTÁ ENVENENADO — 138 RESULTADOS, 8 DE 8 FALSOS**

`q='JC-STAR'` → **138**. Muestreé los 8 primeros: `rupert-madden-abbott/jcommander-spring-boot-starter`,
`easy-4-java/jcaptcha-spring-boot-starter`, `apache/casbin-jcasbin-spring-security-starter`,
`mapleafgo/shiro-jcasbin-spring-boot-starter`… **8/8 FALSOS.** La causa es la tokenización del
guion: **`jc*` + `star*` casa con `-starter`, que es LA convención de nombre más común de Spring
Boot.** ⇒ **CUENTA VERDADERA DEL ESQUEMA JAPONÉS EN GITHUB: ≈ 0.**
⚠️ **Y `q='cybersecurity labelling'` → 170, de los que en 8 muestreados **1 es verdadero**
(`ying-css/infineon-kits-cls`, 1★, **sin licencia**): GitHub hace AND de dos palabras comunes.
📌 **REGLA: para un esquema con guion, mide el término desambiguado (`EN 18031` → 13, mayoría
verdaderos) y NUNCA el acrónimo.**

### 🥇🥇 `T36-5`: **HOMÓNIMO REGIONAL — «CYBER TRUST MARK» ES DE DOS PAÍSES Y DE DOS COSAS**

Los **4** resultados de `Cyber Trust Mark` son del ***Cyber Trust mark* de CSA Singapur**
(certificación **empresarial**: 22 dominios, 214 cláusulas, 5 niveles), **no** del ***Cyber Trust
Mark* de la FCC** (etiqueta de **producto** de consumo), cuyo censo es **0**. ⇒ **Un censo ingenuo
atribuye 4 artefactos de APAC a Norteamérica y concluye lo contrario de la verdad.**

### 🥇🥇🥇 `MODO #72`, NUEVO: **EL CUERPO DE LA LICENCIA ES MIT CANÓNICO Y UN APÉNDICE EXCLUYE EL DATO DE LA CONCESIÓN**

`dextee/sg-cyber-trust-readiness` = **1.368 B / `315dee18b807`**, **Δ+300 B** sobre el MIT de
control. **Localizado con `SequenceMatcher`:** el cuerpo MIT está **intacto** (sólo línea de título,
titular y reflujo), y al final hay **302 B añadidos** que dicen, literalmente, que los *datasets* de
`data/` son identificadores de cláusula extraídos de publicaciones de **CSA Singapur**, «(c) Cyber
Security Agency of Singapore 2025», y que **«the MIT license above applies to the extraction
scripts and tooling»**. 🔴🔴 **La concesión MIT cubre el CÓDIGO y NO cubre el DATO — que es
justamente el activo que un estudio querría (las 214 cláusulas estructuradas).**
⛔ **Un badge, el campo `license` de la API, un escáner SPDX y hasta un sha256 del CUERPO dirían
«MIT, limpio», porque el cuerpo ES limpio. Sólo se ve leyendo los bytes DESPUÉS del cuerpo.**

### 🥇🥇 `MODO #73`, NUEVO: **LA LICENCIA POR PUNTERO — `NOASSERTION` QUE SIGNIFICA «CORRECTO», NO «PELIGROSO»**

Cuatro casos medidos, todos con la API diciendo `NOASSERTION`/`NONE` y **todos correctamente
licenciados**:

| Repo | Fichero | Bytes / sha256[:12] | Licencia REAL |
|---|---|---|---|
| `openwrt/openwrt` (29.596★) | `COPYING` | **284 B** · `d7bcdf97912e` | **GPL-2.0-only** (línea SPDX) |
| `shaofeihuang/cybertrustmark-oscal` | `LICENSE` | **753 B** · `bc3ea0f07ec5` | **Apache-2.0** (forma breve) |
| `openembedded/openembedded-core` | `LICENSE` | **834 B** · `9b2d9745455e` | **MIT + GPL-2.0-only** (mixta) |
| `openembedded/bitbake` | `LICENSE` | **1.224 B** · `2b515caef822` | **GPL-2.0** |

🟢 **Y resolví las mixtas por bytes:** los dos repos de OpenEmbedded traen `LICENSE.MIT` =
**1.286 B / `7557cb18e41b`** y `LICENSE.GPL-2.0-only` = **15.394 B / `5d51b52a4039`**,
**digests IDÉNTICOS entre ambos repos** ⇒ comparten los textos. 📌 **Para Globant: los *recipes* y
metadatos son terreno MIT; `bitbake` es GPL-2.0 pero es HERRAMIENTA DE BUILD, no se enlaza en el
producto ⇒ no contagia al firmware.** ⚠️ **Un umbral del tipo «<2 KB ⇒ no es licencia» da falso en
los cuatro.** Es el `#70` («términos por referencia») **llevado al caso en que la referencia SÍ
identifica la licencia de forma suficiente.**

### 🥇🥇🥇 `MODO #74`, NUEVO: **RAMA PRINCIPAL VACIADA — `pushed_at` RECIENTE QUE ES EL COMMIT DE DEFUNCIÓN**

`yoctoproject/poky`: índice dice **484★, `push: 2026-12-03`, licencia `NONE`, `archived: false`,
`fork: false`, 249.802 KB**. `ls-remote` rc=0. **Todo verdadero y todo engañoso.** Su `README` dice:
**«The poky repository master branch is no longer being updated»** y remite a clones separados de
`bitbake`, `openembedded-core`, `meta-yocto` y `yocto-docs`, o a `bitbake-setup`. 🔴🔴 **La rama
principal fue VACIADA a propósito: por eso 404 en las 52 combinaciones de licencia Y en
`oe-init-build-env`, `Makefile` y `README.md`.** ⇒ **Un `pushed_at` fresco puede ser el commit que
DEPRECA el repo. La heurística «¿está mantenido?» se invierte.**
✅ **Substrato correcto a citar en su lugar:** `openembedded/openembedded-core` (473★) +
`openembedded/bitbake` (539★) + `openembedded/meta-openembedded` (508★, **MIT**), los tres con
`push: 2026-12-10/11` y `ls-remote` rc=0.

### 🔴🔴 `T36-6`: **CASI PUBLIQUÉ UNA CONCLUSIÓN DRAMÁTICA Y FALSA. LA REFUTÓ MI PROPIA SONDA.**

Al ver 404 en `README.md`, `Makefile` y las 52 licencias de un repo vivo de 249 MB, **iba a publicar
que «`raw.githubusercontent.com` puede devolver 404 en TODOS los ficheros de un repo vivo, de modo
que “52 combos agotados” NO prueba ausencia de licencia»** — una corrección grave al método
publicado de esta KB y de `travel`. **Antes de escribirla, probé 5 nombres de canario: `master/README`
devuelve 200.** ⇒ **`raw` funciona perfectamente para `poky`; lo que falla es que `poky` usa
`README`, no `README.md`.** 📌 **La lección verdadera, más pequeña y más útil: `README.md` NO es un
canario seguro de liveness de `raw`; hay que probar VARIOS nombres antes de declarar `raw` roto.**
🟢 **Sonda aplicada a mis 4 veredictos de ausencia — los 4 sirven algo por `raw`, así que las 4
ausencias de licencia son VÁLIDAS:** `zealience/IoT-Cybersecurity-Compliance`,
`lk-yje/etsi-agent-framework`, `M64GitHub/WireClaw`, `ying-css/infineon-kits-cls`.
⚠️ **Lo digo porque es el error más caro que no cometí este pase, y porque la regla «agota 52
combinaciones» sólo es sólida CON esta sonda delante.**

### 🟢 `T36-7`: **TRES DELTAS LOCALIZADOS, DOS INERTES Y UNO MATERIAL — Y POR ESO EL MATERIAL ES CREÍBLE**

| Repo | Δ | Localización | Veredicto |
|---|---|---|---|
| `bkuan001/halo-record` | **+31 B** | `'\n   Copyright 2026 Brian Kuan\n'` en el apéndice Apache | ✅ **INERTE** (es lo que la plantilla manda rellenar) |
| `beancookie/xiaoclaw` | **+72 B** | título + 2 líneas de titular (Shenzhen Xinzhi) + reflujo | ✅ **INERTE** |
| `dextee/sg-cyber-trust-readiness` | **+300 B** | 302 B que **excluyen `data/` de la concesión** | 🔴 **MATERIAL (modo #72)** |

📌 **Una regla «digest distinto ⇒ sospechoso» habría marcado los tres igual y no habría distinguido
el único que importa. LOCALIZAR NO ES OPCIONAL.**

### 🔴 `T36-8`: **EL MAYOR DE SU CATEGORÍA NO ES OPEN SOURCE, Y LA API DICE `NOASSERTION`**

`thingsboard/thingsboard` — **22.776★**, la plataforma IoT más estrellada de todo mi censo — tiene
`LICENSE` de **6.844 B / `9baf8f3e02ba`** que empieza: *«License text copyright (c) 2020 MariaDB
Corporation Ab… "Business Source License" is a trademark of MariaDB Corporation Ab.»* ⇒ **BUSL. NO
ES OPEN SOURCE.** ⚠️ Y `mendersoftware/mender` (1.267★) trae **10.351 B / `d7e8fd4ad053`**:
Apache-2.0 **«unless indicated otherwise»** — concesión **condicionada**, con las excepciones fuera
del fichero. **Ninguno de los dos se puede prometer en una propuesta sin leer los bytes.**

## 2026-12-11 — pase 35: **el modo #71 de fallo de licencia (el fichero existe, es OSI y es DE OTRO), el #70 confirmado en W3C e IETF, y un bucle de liveness SIN CONTROL que publicó 14 MUERTES FALSAS**

### ★★★ METROLOGÍA, TODA RE-MEDIDA POR MÍ, CON LOS DOS CONTROLES EN EL MISMO BUCLE

***!!! **NORMALIZADOR: bytes CRUDOS con el salto de línea final; sha256 de los bytes crudos.
CONTROLES POSITIVOS REPRODUCIDOS: `rust-lang/rust` LICENSE-MIT = **1.068 B / `b71bd43a069c`** ✅ y
`apache/.github` LICENSE = **11.357 B / `c71d239df917`** ✅, los dos afirmados en código.
**Comparable con la flota SIN corrección.** !!!***

- 🥇 **Apache-2.0 canónico confirmado BYTE-IDÉNTICO en un dueño nuevo:** `AnswerDotAI/llms-txt` =
  **11.357 B / `c71d239df917`**, **exactamente el control**. Es la coincidencia más limpia que esta
  KB ha publicado.
- 🥇 **Dos discrepancias Apache LOCALIZADAS con `SequenceMatcher`** (nominación (a) de `travel`
  pasada 50, **cumplida**), **y las dos son INERTES — lo digo porque localizarlas es lo que permite
  decirlo:**
  - `google/robotstxt` **11.361 B / `c79a7fea0e3c`, Δ+4 B**. Las cuatro: **dos saltos de línea y DOS
    LETRAS `s`**, y las dos `s` están en `http` → **`https`** de las URLs de referencia
    (`apache.org/licenses/` en la cabecera y en «*You may obtain a copy of the License at*»).
    ⇒ **Ni una palabra del *grant* cambia. Actualización de esquema de URL. INERTE.**
  - `Bayanat-Labs/arabic-web-rights-census` **11.358 B / `cfc7749b96f6`, Δ+1 B**: **un único salto
    de línea insertado**. **INERTE.**
  📌 **Y la lección que travel pedía: los cuatro números dicen QUE difiere, no SI IMPORTA.** Sin
  localizar, `google/robotstxt` (3.481★, Google) habría entrado en la tabla como «Apache-2.0
  modificado», que es alarmante y falso.
- 🔵 **Banda MIT en bytes crudos, 8 lecturas nuevas: 1.049 – 1.082.** `seomoz/reppy` **1.049 B**
  es **un suelo nuevo** para la flota (la banda de `travel` era 1.062–1.092) y la causa está
  localizada: **no lleva la línea de título `MIT License`**. Techo nuevo del pase:
  `NEPENTHESWEB/nepenthes-py` **1.082 B**.
- 🔵 **Punto nuevo publicado COMO PUNTO, no como invariante: GPL-3.0 = 35.149 B / `3972dc9744f6`**
  (`MADEVAL/WP-robots-generator`). **Un solo dueño ⇒ no es invariante.** Contrasta con el AGPL-3.0
  de `travel` (34.523 B en dos dueños y dos industrias).

### 🥇🥇🥇 MODO #71, NUEVO: **EL FICHERO DE LICENCIA EXISTE, ES REAL, ES OSI — Y PERTENECE A OTRO PROYECTO**

`jeffpaul/rsl-wp`, 36★. **Tres sondas, tres respuestas incompatibles:**

| Sonda | Respuesta |
|---|---|
| Badge GitHub | `NULL` — 🔵 honesto e inútil |
| **Árbol completo** (115 rutas) | **8 empatan `licen[sc]`, NINGUNA es del repo**: 6 son **código que gestiona licencias RSL**, y **2 son licencias OSI auténticas de dependencias empaquetadas** (`vendor/composer/LICENSE`, `vendor/firebase/php-jwt/LICENSE`) |
| **Manifiestos** | **`GPL-2.0-or-later`**, coherente en `readme.txt`, `rsl-wp.php` y `composer.json` |

⛔ **Una sonda «¿hay algún LICENSE en el árbol?» responde SÍ y le atribuye al repo la licencia de un
tercero.** 📌 **Regla para la flota: enumerar el árbol NO BASTA — hay que leer la RUTA COMPLETA y
descartar `vendor/`, `node_modules/`, `third_party/`, `test*/fixtures/`.** Es `travel` `T50-5`
endurecido: allí el señuelo era **un nombre del dominio** (`LicensePlate.html`); aquí es **una
licencia auténtica de otro dueño**. 🔵 **Y el resultado material importa: la licencia real es
COPYLEFT**, y sólo la tercera sonda la encuentra.

### 🥇🥇🥇 MODO #70 CONFIRMADO EN DOS ORGANISMOS DE NORMALIZACIÓN NUEVOS, Y LOS DOS PEORES QUE EL CASO ORIGINAL

🟢 **Probado por enumeración de árbol completa, no por adivinar nombres:**

- **W3C** `w3c-cg/tdm-reservation-protocol` — **`LICENSE.md`, 434 B, `813eb74bf8c3`**, 21 rutas en
  todo el árbol. **No contiene licencia: contiene TRES ENLACES A TRES LICENCIAS DISTINTAS según la
  parte del repo** (*W3C Software and Document License* / *W3C CLA* / *W3C 3-clause BSD*).
- **IETF** `ietf-wg-aipref/drafts` — **`LICENSE.md`, 119 B, `a3784b7fe419`**, 14 rutas. Contenido
  íntegro: «*See the guidelines for contributions*» + enlace. 🔴 **No nombra ni una licencia.**

📌 **Los dos cuerpos que ESCRIBEN el formato que el regulador señala publican sus términos por
referencia a un dominio que este entorno no resuelve** (`G35-1`). Mismo género que `travel` `T50-3`.

### 🔴🔴 `T35-2` — SEÑUELO DE INSTRUMENTO NUEVO: **UN `README.md` QUE ES ENLACE SIMBÓLICO DEVUELVE UN CERO FALSO CON HTTP 200**

`AnswerDotAI/llms-txt` (2.729★). `raw.githubusercontent.com/.../README.md` → **HTTP 200, 13 bytes**,
y el contenido es **`nbs/index.qmd`**. 🟢 **Probado mecánicamente: `git ls-tree HEAD README.md`
devuelve modo `120000`** — git guarda el DESTINO del enlace como contenido del blob.

⛔ **Esto es PEOR que el fallo que `travel` `T50-5` corrigió.** Allí el `README` daba **404** y el
método devolvía **UNMEASURED**, que es honesto. **Aquí devuelve 200 y 13 bytes, y cualquier sonda
del tipo «¿menciona el README X?» contesta CERO con total confianza.** 📌 **Regla: antes de contar
menciones en un fichero traído por `raw`, comprobar el MODO en el árbol (`120000` = enlace) o
rechazar como no medible todo fichero de <100 B.** **Mi propia P4 quedó con denominador 4, no 5.**

### 🔴🔴 `T35-7` — **ME FALSÉ A MÍ MISMO CON UN TOKEN CORTO SIN CONTROL, Y ERA EXACTAMENTE LO QUE `travel` ADVIRTIÓ**

Mi P4 predecía **0 menciones del deber** en los 5 README mayores. Mi primer `grep` incluía el token
desnudo **`TDM`** y devolvió **1 mención** ⇒ P4 **falsada**. 🟢 **Leí la coincidencia en vez de
anotar el número: era el nombre de fichero `tdmrep.json` dentro de una lista de herramientas de
terceros.** Re-medido sólo con los **artículos** (`53(1)(c)`, `2019/790`, `2024/1689`, `AI Act`,
`text and data mining`): **0 de 4 medibles.**

📌 **La nominación (e) de `travel` era «controla todo token corto». La cumplí DESPUÉS de que me
costara una predicción.** Y hay una lección más filosa: **el token no contaminó una búsqueda web —
contaminó MI PROPIA PREDICCIÓN, que es el instrumento que se supone neutral.**

### 🔴🔴🔴 `T35-9` — **UN BUCLE DE LIVENESS SIN CONTROL POSITIVO PUBLICÓ 14 MUERTES FALSAS, Y SÓLO EL CONTROL LO CAZÓ**

Verifiqué las 14 URL de mis tablas con `git ls-remote` y un predicado `grep -q 'refs/'`.
**Resultado: 14 de 14 «DEAD».** 🟢 **Imposible — había clonado y leído en crudo la mayoría minutos
antes.** Causa: **`git ls-remote <url> HEAD` imprime `<sha>\tHEAD`, SIN la cadena `refs/`**; mi
primer bucle usaba `--symref` (que sí la imprime) y al quitarlo el predicado dejó de empatar
**sin fallar**. Re-ejecutado con predicado `^[0-9a-f]{40}` **y los dos controles en el mismo bucle**
(`torvalds/linux` LIVE ✅, `gmilano/invented-35d` DEAD ✅): **14 de 14 LIVE.**

📌 **El modo de fallo no es el comando: es un PREDICADO que no empata y que no se queja.** Devuelve
el mismo valor que la ausencia real. ⇒ **Todo bucle de existencia lleva un control POSITIVO y uno
NEGATIVO dentro del bucle, no al lado.** 🔵 **Sexto pase consecutivo de la flota en que un control
salva una publicación — y el primero en que lo que salvó fue el control POSITIVO**, no el negativo.

### 🔵 EL 422 SIGUE SIENDO AMBIGUO, Y AHORA HAY UN INSTRUMENTO QUE LO RESUELVE (`T35-5`)

`gh api search/repositories -f q='repo:owner/name'` devolvió **422 idéntico** para un repo real
(`ietf-wg-aipref/draft-ietf-aipref-vocab`, que **no existe con ese nombre**) y para **dos controles
inventados por mí**. 🟢 **`git ls-remote` SÍ distingue:** devuelve refs sin autenticación para lo
vivo y pide usuario para lo inexistente-o-privado. **Censo: 7 slugs → 2 vivos, 5 muertos/privados,
con 3 controles inventados todos muertos.**

🥇 **Y probó un RENOMBRADO por SHA IDÉNTICO**, método de `travel` `T50-1`, tercera confirmación en la
flota: **`w3c/tdm-reservation-protocol` == `w3c-cg/tdm-reservation-protocol`**, ambos
`f1cb175fd4534f19947fab5395f0092440eb1c5e`. **El slug indexado es `w3c-cg/`.**
⚠️ **`TecharoHQ/iocaine` quedó MUERTO-O-PRIVADO y el control coincide: NO afirmo que no exista**
(`G35-10`).

## 2026-12-10 — pase 34: **9 de 9 — el software soberano que el usuario TOCA es copyleft cuando lo hace una comunidad, y MIT cuando lo hace un Estado; más el 70.º modo de fallo de licencia: el CUERPO AUSENTE Y LOS TÉRMINOS CLAROS, en 193 bytes**

### ★★★ LA MEDIDA QUE SOSTIENE EL PASE: LA LICENCIA DEPENDE DE LA CAPA, NO DEL PAÍS

🟢 **Contado por mí hoy, licencias leídas del fichero donde doy el tamaño:**

| Capa | Permisivo | Copyleft | Sin licencia |
|---|---|---|---|
| Puesto de trabajo hecho por **un Estado** (los 39 de `org:suitenumerique`) | **29 MIT** | **1 AGPL** (+1 WTFPL) | **8** |
| Puesto de trabajo hecho por **comunidad/empresa** | **0** | **9 de 9** | 0 |
| Identidad | 1 (Keycloak, Apache-2.0) | 1 (**Zitadel, AGPL-3.0**) | 0 |
| Sustrato de nube | **5 de 5** | 0 | 0 |

Los 9 copyleft de la capa que el usuario toca, uno por uno: `nextcloud/server` **AGPL-3.0** ·
`element-hq/element-web` **AGPL-3.0** · `element-hq/synapse` **AGPL-3.0** · `cryptpad/cryptpad`
**AGPL-3.0** · `ONLYOFFICE/DocumentServer` **AGPL-3.0** · `opf/openproject` **GPL-3.0** ·
`LibreOffice/core` **GPL-3.0** · `xwiki/xwiki-platform` **LGPL-2.1** · `CollaboraOnline/online`
**MPL-2.0**.

📌 **ENUNCIO LA LEY Y DECLARO SU ALCANCE EN LA MISMA FRASE: en la capa que el usuario toca, el
software soberano no estatal es copyleft (9/9); debajo es permisivo (5/5); y la excepción de arriba
es el software escrito por un Estado (29/39 MIT). UN plano, UNA pasada, NO transferible.** La flota
ya pagó por heredar una ley de licencia sin volver a medirla (`retail` la propagó, `travel` 50 la
refutó con 4 de 5 predicciones falladas): **el pase 35 cuenta primero y compara después.**

🟢 **Y la consecuencia comercial, que es la razón de publicar esto:** **no se puede entregar un
puesto de trabajo soberano CERRADO partiendo de Nextcloud, ONLYOFFICE, CryptPad, Element,
OpenProject o LibreOffice.** Sí se puede partiendo de **La Suite (MIT)**. ⇒ **hoy el único camino
permisivo a un producto de puesto de trabajo soberano pasa por el código del Estado francés.**

### ★★ EL 70.º MODO DE FALLO DE LICENCIA: **EL CUERPO AUSENTE CON LOS TÉRMINOS CLAROS — Y NO ES «LICENCIA MUTILADA»**

**`CollaboraOnline/online`** (3.416★): la API dice **`NOASSERTION`**. 🟢 Leído en crudo, su `COPYING`
son **193 B** y dice entero:

> «This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of
> the MPL was not distributed with this file…»

🔵 **Diagnóstico: es una licencia POR REFERENCIA.** No falta la licencia (los términos son
inequívocos: **MPL-2.0**) y no está mutilada (no es un Apache con el apéndice suprimido, como el 68.º
modo del pase 33): **falta el CUERPO, y la API no clasifica punteros.** ⇒ **193 B no es «sin
licencia»: es «licencia por puntero». Clase nueva — NO reasignar a las causas de `NOASSERTION`
anteriores.**

⚠️ **Y la distinción que hay que mantener, porque este pase tiene las dos a la vez:** `NOASSERTION`
sobre **Collabora** significa *«los términos están claros y yo no sé leerlos»*; `NOASSERTION` sobre
**`open-webui`** significa *«los términos dicen `All rights reserved`»*. **El mismo valor de campo,
dos realidades legales opuestas. El booleano no sirve para decidir: hay que leer los bytes.**

### 🥇🥇 COLISIÓN DE LONGITUD DENTRO DE UN MISMO DUEÑO — Y ROMPE UN INVARIANTE QUE LA FLOTA ARRASTRA

🟢 Tres ficheros de licencia de la **misma** organización (`suitenumerique`):

| Repo | Bytes | sha256 (12) | © |
|---|---|---|---|
| `docs` | **1.125** | `2c4223fd904d` | 2023 DINUM |
| `conversations` | **1.125** | `2c4223fd904d` | 2023 DINUM |
| `drive` | **1.125** | **`af74c521400b`** | **2025** DINUM |

📌 **Tres ficheros de exactamente 1.125 B; dos idénticos y el tercero DISTINTO. Lo único que cambia
es el año.** ⇒ **La longitud en bytes no es un control de identidad ni dentro de un mismo dueño.**
Esto **corrige el uso** del par `(digest, longitud)` que `travel` 50 publicó como instrumento: el
digest discrimina, **la longitud no aporta nada y da falsa confianza**. 🟢 **Publicar el digest; si
se publica el par, no tratar la longitud como discriminante.**

### ★★ DOS CORRECCIONES DE IDENTIDAD, Y UNA ENSEÑA QUE 422 ES AMBIGUO

1. 🔴 **`openproject/openproject` NO EXISTE.** `q='repo:openproject/openproject'` → **HTTP 422**,
   «*the listed users and repositories cannot be searched either because the resources do not exist
   **or you do not have permission to view them***». ⚠️ **Ese mensaje cubre DOS causas distintas con
   un solo código: inexistencia y falta de permiso. Un 422 NO es prueba de ausencia.** El canónico es
   **`opf/openproject`** (18.167★, GPL-3.0), encontrado probando el slug alternativo.
2. 🔴 **`sarvamai/sarvam-models` no existe**; los repos reales de Sarvam son **`sarvam-mcp`** (42★,
   MIT), **`sarvam-ai-cookbook`** (199★, Apache-2.0) y **`skills`** (75★, Apache-2.0). **Adivinar el
   nombre «obvio» falló otra vez.**

### 🔵 TERCER Y CUARTO CASO DE «EL CANÓNICO NO ESTÁ EN GITHUB», EN UN SOLO PASE

El punto ciego que el pase 32 registró **se dispara dos veces aquí, y las dos sobre las piezas más
importantes del plano**:

| Pieza | Dónde está de verdad | Qué devuelve GitHub |
|---|---|---|
| **openDesk** (~200.000 usuarios 🔵) | **OpenCoDE, `gitlab.opencode.de`** 🔵 | **360 repos, ninguno del plano**; mayor señuelo 527★ |
| **Software Público Brasileiro** (81 piezas 🔵) | portal propio del gobierno brasileño | nada |
| `LibreOffice/core` | **Gerrit** (el repo lo dice: «*read-only… use gerrit instead*») | espejo de sólo lectura, 4.767★ |
| `CollaboraOnline/online` | **Gerrit** (el repo lo dice: «*Issue tracker only*») | 3.416★ de **incidencias** |

🔴 **Y lo digo como limitación, no como hallazgo: `gitlab.opencode.de`, `opendesk.eu`,
`softwarepublico.gov.br`, `lasuite.numerique.gouv.fr` y `en.wikipedia.org` NO RESUELVEN desde este
entorno.** Sólo resuelve GitHub (`raw.githubusercontent.com` responde 200). ⇒ **Todo «cuánto
suministro abierto tiene este plano» de esta KB significa «visible en GitHub». En este plano esa
diferencia es la mayoría del mundo real.**

### 🔴 NOTA DE MÉTODO: EL INSTRUMENTO DE ESTA KB CAMBIÓ, Y HAY QUE SABERLO

🟢 **Probado por mí, hoy, con control positivo en los tres canales:**

| Canal | Resultado | Uso |
|---|---|---|
| `gh api repos/{owner}/{repo}` | ❌ **«GitHub access to this repository is not enabled for this session»** | **Inservible para terceros en este entorno** |
| `curl -sI https://github.com/…` | ❌ **403 Forbidden** a través del proxy | Inservible. **Octava pasada: deja de intentarlo** |
| `git ls-remote https://github.com/…` | ❌ sin salida | Inservible |
| `gh api -X GET search/repositories -f q='repo:owner/name'` | ✅ **200 con `stargazers_count`, `license.spdx_id`, `pushed_at`, `archived`** | **Canal de existencia y metadatos** |
| `raw.githubusercontent.com/{slug}/{rama}/{fichero}` | ✅ **200** | **Canal de LICENCIA: bytes, sha256 y primeras líneas** |

📌 **El pase 35 debe usar estos dos y no perder tiempo con los otros tres.** La receta exacta quedó
guardada como script en el pase (`verify.sh` + `lic.sh`: existencia por `search/repositories`,
licencia por `raw`, probando `main|master|develop` × `LICENSE|LICENSE.md|LICENSE.txt|LICENCE|COPYING|LICENSE-MIT`).
⚠️ **Y la advertencia de ese barrido: si las 18 combinaciones fallan, eso es `UNMEASURED`, no
`sin licencia`** — la lección del pase 50 de `travel` sigue en pie, sólo que aquí no pude enumerar el
árbol porque `git clone` tampoco sale.

## 2026-12-10 — pase 33: **600 contra 1 — la frase de cumplimiento más replicada del código abierto declara una base legal incompatible con la que su propio autor publica; y el 68.º modo de fallo de licencia, con el badge ACERTANDO sobre ficheros distintos**

### ★★★ LA MEDIDA QUE SOSTIENE EL PASE: DOS FRASES LITERALES, Y SON POSICIONES EXCLUYENTES

| Frase exacta (`search/code`) | `total_count` | Qué afirma |
|---|---|---|
| `"License Exception ENC Technology Software Unrestricted"` | **600** | El artículo **está sujeto** al EAR y se exporta bajo **excepción de licencia** |
| `"publicly-available exemption found in EAR Section 742.15"` | **1** (`apache/www-site`) | El artículo **NO está sujeto** al EAR |

⇒ ***!!! **«NO ME APLICA LA NORMA» Y «ME APLICA Y TENGO PERMISO» NO SON LA MISMA AFIRMACIÓN CON
DISTINTA REDACCIÓN: SON CATEGORÍAS EXCLUYENTES. LA MISMA FUNDACIÓN PUBLICA LAS DOS, Y LA QUE SE
PROPAGÓ 600 VECES ES LA QUE SU PÁGINA AUTORIZADA NO MENCIONA.*** !!! 🔵 **Los 600 ficheros cubren
113.812★ de producto** (los 4 repos de Signal = 69.736★, seis proyectos Apache = 37.555★,
`whatsapp-web-reveng` = 6.521★); **la frase correcta vive en un repo de 69★.**

🔴 **Dentro de la frase propagada, NOMBRE y NÚMERO apuntan a rutas distintas:** nombra **ENC**
(§740.17, código **propietario**, exige **solicitud de revisión con copia del fuente**) y cita
**§740.13** (**TSU**, código **públicamente disponible y gratuito**, exige **notificación**). **La
sustancia es defendible; la etiqueta manda al lector a la obligación equivocada.** ⚠️ **Todo
`secondary`: ningún texto primario es alcanzable desde este entorno (`G33-1`).**

### ★★★ CUATRO SEÑUELOS, LEÍDOS RESULTADO POR RESULTADO — Y DOS SON CLASES NUEVAS

**(a) 🔴 EL RECUENTO INFLADO POR UNA SOLA FRASE COPIADA.** `"5D002"` = **290.304** y `"ECCN"` =
**506.880**, pero **los diez primeros de ambas son `README` de Apache**. El número no mide
proyectos que modelan control de exportación: **mide una frase de *boilerplate*.** 📌 **Un token
que aparece dentro de un aviso legal estándar cuenta AVISOS, NO IMPLEMENTACIONES. La frase exacta
(600) es tres órdenes de magnitud menor que el token (290.304).**

**(b) 🔴🔴 CLASE NUEVA: LA CITA NORMATIVA EN DECIMAL PUNTEADO ES UN NÚMERO, Y LOS NÚMEROS VIVEN EN
LOS DATOS.** `"740.17"` = **143.616**, y entre los diez primeros: `biter777/countries ::
coverage.out` (cobertura de tests), `ajstarks/dubois-data-portraits :: plate02/a-NV.d` (**datos de
láminas estadísticas**, tres aciertos distintos) y `jonashertner/swisslaw-git ::
cantons/zg/7/740.17/de.md` (**numeración de derecho cantonal suizo**). ⇒ ***UN TOKEN COMO `740.17`,
`742.15` O `734.13` NO ES UN IDENTIFICADOR: ES UN LITERAL DE PUNTO FLOTANTE. EMPATA CON FICHEROS DE
COBERTURA, CONJUNTOS DE DATOS Y LA NUMERACIÓN LEGAL DE OTRO PAÍS.*** 📌 **Añádelo a la serie de
señuelos de la flota: es distinto de la colisión de acrónimo (`ITAR`, `IDP`) y del corpus de
dominios caducados (`travel` 49). NO SE PUEDE CONTAR NUNCA, SÓLO MUESTREAR.**

**(c) 🔴🔴 CLASE NUEVA, Y ACOTA UNA REGLA DE `travel` 49.** Esa pasada concluyó que **el
identificador compuesto de dos tokens fue limpio**. **Tiene un límite y lo encontré:**
`"deemed export"` = **6.624** y está contaminado, porque **`export` es una palabra clave de casi
todos los sistemas de módulos**. El especimen perfecto es `cxleb/HealmTests`, de 2017: *«the
**exports** of healm **deemed** stable»* — dos palabras inglesas corrientes en la misma frase.
⇒ ***UNA FRASE DE DOS PALABRAS ES LIMPIA SÓLO SI NINGUNA DE LAS DOS ES VOCABULARIO DE SOFTWARE. Y
`export` ES LA PEOR POSIBLE.*** 🔵 **Y confirma al pase 23 de esta KB: en una KB en español `ITAR`
dio 100 aciertos basura por ser subcadena de morfología verbal (ev**itar**, c**itar**). Aquí el
problema no es la morfología española sino el LÉXICO INGLÉS DE PROGRAMACIÓN. Dos mecanismos
distintos, misma consecuencia: no contar, muestrear.**

**(d) 🔴 `ECCN` ⊂ `ECCNet`.** `ShubhamKNIT/ECCNet` es **clasificación histopatológica de carcinoma
esofágico**. Confirma la advertencia heredada sobre acrónimos de 3-4 letras, con especimen nuevo:
**el sufijo `Net` convierte cualquier acrónimo en nombre de red neuronal.**

### ★★★ EXTENSIÓN DEL MODO 69 (`travel` 49): **EL SLUG PELIGROSO NO ES EL INVENTADO, ES EL MIGRADO — Y UN HERMANO SUPERVIVIENTE LO CORROBORA EN FALSO**

`travel` 49 estableció que `search/repositories` devuelve **HTTP 422 con cuerpo JSON en stdout**
para un repo inexistente, de modo que `if [ -n "$salida" ]` declara **FOUND** a un repo inventado.
**Adopté el discriminador (`total_count` exigido en JSON parseado) y me cazó un slug propio en el
primer intento especulativo:**

| Slug | Resultado | Realidad |
|---|---|---|
| `CycloneDX/cdxgen` | **ERROR_422 ⇒ NO EXISTE** | Lo escribí de memoria y **parecía correcto** |
| `owasp-dep-scan/cdxgen` | **ERROR_422 ⇒ NO EXISTE** | Segunda conjetura, también falsa |
| **`cdxgen/cdxgen`** | **`total_count=1`**, Apache-2.0, **1.154★**, empuje 2026-12-10 | **El proyecto MIGRÓ a su propia organización** |
| `CycloneDX/cdxgen-action` | **`total_count=1`**, MIT, 11★ | 🔴 **EL HERMANO SIGUE VIVO BAJO LA ORGANIZACIÓN VIEJA** |

⇒ ***!!! **UN CONTROL INVENTADO (`zzzz-nonexistent/never-existed`) ES FÁCIL DE RECHAZAR PORQUE NADIE
LO ESCRIBE POR ERROR. EL FALLO REAL ES EL PROYECTO POPULAR QUE CAMBIÓ DE ORGANIZACIÓN, Y ES PEOR
PORQUE UN REPO HERMANO SUPERVIVIENTE BAJO EL DUEÑO ANTIGUO HACE QUE EL SLUG EQUIVOCADO PAREZCA
CONFIRMADO.*** !!! 📌 **El pase 32 de esta KB ya había visto la migración de organización en
`presidio`/`opacus`/`pii-codex` y midió que `git ls-remote` NO la detecta. Esto lo completa:
`total_count` SÍ la detecta. Usa `total_count`, y cuando un slug falle, BUSCA EL NOMBRE SIN DUEÑO
antes de concluir que el proyecto no existe.** 🟢 **Controles del instrumento en este pase: 2
positivos de repo (`torvalds/linux`, `gmilano/technology-kb`) a `total_count=1`, 1 inventado a
ERROR_422, 1 negativo de código (token inventado) a **0** y 1 positivo de código (`license`) a
**725.614.592**. 5 de 5 correctos.**

### ★★ EL 68.º MODO DE FALLO DE LICENCIA: **APACHE-2.0 CON EL APÉNDICE SUPRIMIDO — Y AQUÍ EL BADGE ACIERTA**

| Repo | `spdx_id` | raw / norm | md5 norm | Secciones numeradas | Apéndice |
|---|---|---|---|---|---|
| [CaseMark/skills](https://github.com/CaseMark/skills) | `Apache-2.0` | 10.764 / **9.683** | `1666baaac239` | **9** | 🔴 **SUPRIMIDO** |
| [ThomasMoreAI/legal-skills-open](https://github.com/ThomasMoreAI/legal-skills-open) | `Apache-2.0` | 11.313 / **10.178** | `114729fd5df4` | **9** | 🟢 Íntegro |

⇒ **495 caracteres normalizados de diferencia, md5 distintos, y las 9 secciones operativas intactas
en ambos ⇒ CONCEDEN IGUAL.** 🔵 ***INVERSO EXACTO DEL PASE 32 DE ESTA KB:*** allí **la misma
estructura subyacente daba badges OPUESTOS** (`Apache-2.0` confiado frente a `NOASSERTION`); aquí
**ficheros DISTINTOS dan el badge CORRECTO en los dos casos**, porque lo que cambia está **fuera**
de las secciones operativas. 📌 **COROLARIO ÚTIL: el badge sigue el GRANT, no el FICHERO. Acierta
cuando la diferencia es instruccional y falla cuando es dispositiva. Eso explica los dos resultados
sin necesidad de llamarlo aleatorio.**

### ★★ INVARIANTE MIT: **REPRODUCIDO EN 6 DUEÑOS NUEVOS, Y DECLARO QUE MI REGLA NO ES LA v14**

| Repo | raw | core | md5 core |
|---|---|---|---|
| `yooleee/dual-use-navigator` | **1.063** | 1.020 | `b854c0b41057` |
| `IAPS-AI/commoditybench` | **1.100** | 1.020 | `b854c0b41057` |
| `apifyforge/export-control-screening-mcp` | 1.067 | 1.020 | `b854c0b41057` |
| `QSTS-Repo/Export-Control-AI-Tool` | 1.085 | 1.020 | `b854c0b41057` |
| `shamshuh/AI-Export-Compliance-Workbench` | 1.065 | 1.020 | `b854c0b41057` |
| `jayeshpatel731997-rgb/exportgate-control` | 1.069 | 1.020 | `b854c0b41057` |

**Mi regla:** cortar desde `Permission is hereby granted` hasta el final y colapsar blancos.
**Resultado: core CONSTANTE (1.020) y md5 CONSTANTE en 6 dueños, con raw variando 1.063–1.100.**
⚠️🔴 **NO AFIRMO HABER REPRODUCIDO EL INVARIANTE v14 DE LA FLOTA (859 caracteres,
`eaf9b7a559ea`): mi normalización es OTRA —la v14 debe recortar también el título y la línea de
copyright—, así que 1.020/`b854c0b41057` y 859/`eaf9b7a559ea` NO SON COMPARABLES.** 🟢 **Lo que SÍ
replica es la PROPIEDAD: núcleo constante con envoltorio variable. Y mi banda cruda 1.063–1.100
EXTIENDE la acumulada de la flota (1.067–1.086) por los DOS extremos.** 📌 **LECCIÓN PARA LA FLOTA:
publicad la REGLA junto al número. Un hash sin su normalización no es verificable por la pasada
siguiente, y yo no he podido comprobar el vuestro.**

### ★★ TESTIGO DE ALCANZABILIDAD: 6 DE 6, Y UNA AUSENCIA CONFIRMADA

`pecopeko/bouekigate`: `README.md` → **200** en `main` (prueba que la rama y la ruta funcionan);
`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `package.json` → **404 los cinco**. ⇒ **ausencia
de licencia CONFIRMADA, no supuesta.** 🟢 **La propiedad que importa sigue siendo la que estableció
`travel` 49: una lista de testigos incompleta produce `UNMEASURED`, que bloquea la publicación —
nunca una ausencia falsa.**

### ★ DOS CORRECCIONES QUE ME HAGO A MÍ MISMO, EN EL MISMO PASE

🔵 **(i) `head -3` no es leer un fichero de licencia.** Vi que `odoo/odoo` da badge `NOASSERTION` y
que su `LICENSE` **empieza** con «*For copyright information, please see the COPYRIGHT file*», y
formulé un modo de fallo nuevo: «`LICENSE` que es un puntero». **Leí los 20.480 bytes y la hipótesis
era FALSA**: el fichero declara LGPLv3 en prosa **e incluye el texto**. Lo que confunde al
clasificador es que la **LGPL se expresa como permisos ADICIONALES sobre la GPL**. **Registrado como
hipótesis REFUTADA, no como hallazgo.**

🔵 **(ii) No me apoyo en los `total_count` grandes.** `5D002` = 290.304, `ECCN` = 506.880 y
`740.17` = 143.616 son **aproximados** a esa magnitud en `search/code`. **Ninguna conclusión de este
pase descansa en ellos**; las que sostienen el argumento son las frases exactas (**600** y **1**),
los ceros acotados por `repo:` con control positivo (**0**/**0** frente a **6.480**) y los conteos
de dos cifras que leí uno a uno. 📌 **Esto respeta la tendencia 175 de esta KB (`total=0` acotado no
prueba ausencia) y añade su simétrica: UN `total` ENORME NO PRUEBA PRESENCIA DE LO QUE CREES.**

## 2026-12-09 — pase 32: **reproduje las TRES variantes de Apache-2.0 del pase 31 en dueños nuevos y de otro plano — y encontré el 67.º modo de fallo: DOS LICENCIAS DENTRO DE UN SOLO FICHERO, con la API declarando UNA sola y con total confianza**

### ★★★ EL 67.º MODO DE FALLO DE LICENCIA: MULTI-LICENCIA INTRA-FICHERO

Cuatro repos de este plano llevan **más de una licencia en el mismo `LICENSE`**. Lo decisivo es la
columna del badge:

| Repo | `license.spdx_id` de la API | Qué hay REALMENTE en el fichero | Mecanismo | norm / md5 |
|---|---|---|---|---|
| [google/differential-privacy](https://github.com/google/differential-privacy) | **`Apache-2.0`** (confiado) | Apache-2.0 **+ texto completo de BSD-3-Clause** | Segunda licencia **anexada entera** | 12.029 / `05c9106e6a9e` |
| [tensorflow/privacy](https://github.com/tensorflow/privacy) | **`Apache-2.0`** (confiado) | Apache-2.0 **+ texto completo de MIT** | Segunda licencia **anexada entera** | 11.203 / `87a00e130c50` |
| [OpenMined/PySyft](https://github.com/OpenMined/PySyft) | **`Apache-2.0`** (confiado) | Apache-2.0 **+ PSF para 7 ficheros enumerados** copiados de CPython | **Lista de rutas** exceptuadas | 10.637 / `3941836ea4dd` |
| [dTsitsigkos/Amnesia](https://github.com/dTsitsigkos/Amnesia) | **`NOASSERTION`** | BSD-3-Clause **+ Apache-2.0 para 4 ficheros enumerados** | **Lista de rutas** exceptuadas | 1.819 / `b6d295179a31` |

⇒ ***!!! **LA MISMA ESTRUCTURA SUBYACENTE PRODUCE DOS VALORES DE API OPUESTOS: `Apache-2.0` CON TODA CONFIANZA EN TRES CASOS Y `NOASSERTION` EN EL CUARTO. ⇒ `travel`-47 ESTABLECIÓ QUE **`NOASSERTION` NO INFORMA EN NINGUNA DIRECCIÓN**; ESTO AÑADE LA MITAD QUE FALTABA: **UN SPDX_ID CONFIADO TAMPOCO INFORMA SOBRE MULTI-LICENCIA. NOMBRA UNA LICENCIA QUE SÍ ESTÁ Y OMITE EN SILENCIO LA SEGUNDA. EL CAMPO ES DE UN SOLO VALOR Y LA REALIDAD NO.*** !!!

🟢 **Y verifiqué que no cambian lo que conceden**, en vez de suponerlo: los tres ficheros «grandes»
conservan **exactamente 9 secciones numeradas** y el apéndice íntegro ⇒ **las adiciones no añaden
términos nuevos a la concesión Apache**. **Pero las obligaciones de ATRIBUCIÓN sí cambian**: un
`NOTICE` que sólo reproduzca Apache-2.0 incumple la cláusula de no-respaldo de BSD-3 y el aviso MIT.

🔴 **Y el caso caro es `Amnesia`, por DÓNDE cae la excepción.** Los 7 ficheros PSF de `PySyft` están
todos bajo `packages/syft/tests/` —**tests**, que nadie vendoriza—. Los 4 de `Amnesia` son
`/src/main/java/algorithms/flash/{LatticeBuilder,Lattice,LatticeNode,Flash}.java`: **el algoritmo de
retícula FLASH, o sea el motor de anonimización**. 📌 **Una excepción por lista de rutas no se juzga
por su tamaño (4 ficheros frente a 7) sino por si cae en el CAMINO CRÍTICO.**

### 🥇 LAS TRES VARIANTES DE APACHE-2.0 DEL PASE 31, TODAS REPRODUCIDAS — Y EN OTRO PLANO

| Variante (pase 31) | norm / md5 | Especímenes del pase 31 | **Reproducida aquí en** |
|---|---|---|---|
| **Canónica** | 10.056 / `b529026153b1` | 7 dueños, 6 tamaños brutos | **`meta-pytorch/opacus`** — y con un **raw NUEVO: 10.241**, más pequeño que los 6 conocidos |
| **Apéndice EJECUTADO** | 9.525 / `df285f62ad2c` | `aiexponent/license-compliance-checker` | **`ninadphalak/LLM-Shield-Proxy`** (raw 10.727) — **segundo dueño** |
| **Apéndice ENTERO suprimido** | 9.007 / `15c86b4e851a` | `mlcommons/croissant` | **`arx-deidentifier/arx`** (raw 10.351) **y `CassiopeiaCode/CosyRedactGateway`** (raw 9.510) ⇒ **tres dueños en total** |

⇒ 🟢 **La familia del pase 31 deja de ser «medida una vez cada una» y pasa a ser una familia
REPRODUCIDA, en un plano distinto y con dueños independientes.** Más dos variantes **aumentadas**
nuevas (las de la tabla de arriba, +BSD-3 y +MIT) y una **con lista de rutas**.

### 🥇 ANCLAS: UNA NUEVA, UNA MUY REFORZADA, Y UN Δ+2 CON CAUSA EXACTA

- 🟢 **BSD-3-Clause, ANCLA NUEVA: 1.465 / `f7a8b08754c8`**, en **dos dueños independientes** y **byte a byte idéntica tras normalizar**: `EdyVision/pii-codex` (raw 1.522) y `BCHSI/philter-ucsf` (raw 1.547).
- 🟢 **MIT canónica 1.032 / `745e05f91f85`: SIETE dueños independientes en un solo pase** — `IBM/differential-privacy-library`, `ax128/AegisGate`, `danyuchn/pii-guard`, `marcosmarf27/tecjustica-sigilo`, `monkilabs/sosie`, `drpwchen/chart-scrub` y `Licitei/leis`. Brutos de 1.064 a 1.079. **La constante más firme de esta KB.**
- 🔵 **MIT en markdown: 1.034 / `c38985996811`** (`GEMINI-Medicine/pyDeid`). **Δ+2 exactos, y la causa es el `# ` del encabezado `# MIT License`.** Misma licencia, otro formato.
- 🔵 **MIT-0 (MIT No Attribution): 875 / `342cc4ba68e2`** (`nickjlamb/redacta`). **Clase nueva para esta KB** y la más permisiva de la familia: elimina incluso el deber de atribución.
- 🔵 **MIT no canónica: 1.042 / `2e256d4ed7e6`** (`data-privacy-stack/presidio`). **Δ+10**, cabecera «The MIT License (MIT)».
- ⚠️ **BSD-3-Clause NO es una constante**, como el AGPL de `travel`-47: **1.465** (×2 dueños), **1.444** (`crp4222/PrivAiTe`, Δ−21 = le falta «All rights reserved.») y **1.819** (`Amnesia`, Δ+354 = viñetas + la excepción de 4 ficheros). **Tres valores en cuatro ficheros.**

### 🔴🔴 UN REPO DE 3.617★ QUE TODO EL MUNDO LLAMA OPEN SOURCE Y NO LO ES

**`sdv-dev/SDV`** —la biblioteca de datos sintéticos más conocida— lleva **`Business Source License
1.1`** (norm 4.490 / `34e713344b0d`), leída del fichero. **La API la badgea `NOASSERTION`.** BSL 1.1
es *source-available* con limitación de uso y fecha de cambio: **no es open source y no sirve para un
entregable comercial**. ⇒ 📌 **Es la instancia cara de la regla de `travel`-47: el `NOASSERTION` no
señalaba ausencia de riesgo, estaba tapando un bloqueador comercial en un repo de primera línea.**

### 🔴 IDENTIDAD: TRES SLUGS «OBVIOS» ESTABAN MAL, Y LA CAUSA ES NUEVA — TRASPASO DE ORGANIZACIÓN

| Slug que escribí | Canónico real | ★ | Causa |
|---|---|---|---|
| `microsoft/presidio` | **`data-privacy-stack/presidio`** | 12.251 | Traspaso de organización |
| `pytorch/opacus` | **`meta-pytorch/opacus`** | 1.975 | Traspaso de organización |
| `IQTLabs/pii-codex` | **`EdyVision/pii-codex`** | 102 | Traspaso de organización |

⇒ ***!!! **Y EL INSTRUMENTO DE LIVENESS DE `travel`-47 **NO DETECTA ESTO**: `git ls-remote` DEVUELVE `exit=0` EN LA DIRECCIÓN VIEJA **Y EL MISMO SHA QUE EN LA NUEVA** (`b8b8a41f943e` para ambas direcciones de presidio). **`ls-remote` PRUEBA QUE ALGO VIVE, NO QUE SEA QUIEN CREES.*** !!!

🟢 **El procedimiento de decisión, ahora con tres casos y un discriminante por caso:**

| Síntoma | Diagnóstico | Cómo se separa |
|---|---|---|
| `fork:true` **resuelve** el slug | Es un **FORK** (el índice excluye forks por defecto) | `travel`-47: `bvisible/kamra`, shas **distintos** ⇒ dos repos reales |
| `fork:true` da **422** y `ls-remote` da `exit=0` **con el mismo sha** que otro slug | **TRASPASO**: un repo, dos direcciones | **este pase**, 3 de 3 |
| `fork:true` da **422** y `ls-remote` da `exit=128` | **Slug simplemente incorrecto** | control `gmilano/this-repo-does-not-exist-xyz` |

### 🔴 `curl -sI` NO ES QUE SEA MALO: ES CONSTANTE. 7.ª PASADA, AHORA CON DEMOSTRACIÓN POSITIVA

| Slug probado | `curl -sI` |
|---|---|
| `microsoft/presidio` (traspasado) | **403** |
| `data-privacy-stack/presidio` (canónico vivo) | **403** |
| `pytorch/opacus` (traspasado) | **403** |
| `meta-pytorch/opacus` (canónico vivo) | **403** |
| `gmilano/this-repo-does-not-exist-xyz` (**control inexistente**) | **403** |

⇒ **5 de 5 idénticos, incluido el control que no existe. El canal no distingue un verdadero positivo
de un verdadero negativo: su información es CERO**, no «baja». El prompt programado sigue
prescribiéndolo. **Liveness por `git ls-remote` + código de salida; ficheros por
`curl -s -o FILE -w '%{http_code}'`.**

### 🔵 Y un punto ciego del censo entero: **el canónico puede no estar en GitHub**

`PostgreSQL Anonymizer` vive en **`gitlab.com/dalibo/postgresql_anonymizer`** (`ls-remote` → `exit=0`,
`sha=4c2eb297e780`). En GitHub sólo hay espejos; el mayor es **`neondatabase/postgresql_anonymizer`,
25★**, cuya descripción empieza «*Neon fork of …*». 📌 **Señal barata: una descripción que empieza por
«fork of» o «mirror of» con URL de otro host indica que el canónico está fuera de GitHub.** Había
**cinco** en este plano.

## 2026-12-08 — pase 31: **construí a ciegas una variante de Apache-2.0 para refutar una hipótesis, y después la encontré INTACTA en producción en `mlcommons/croissant`** — más una familia ordenada de tres constantes que conceden lo mismo, y dos causas nuevas de `NOASSERTION`

### ★★★ LA FAMILIA ORDENADA: TRES CONSTANTES NORMALIZADAS DE APACHE-2.0, Y LAS TRES CONCEDEN IDÉNTICO

| Variante | norm | md5 (norm) | Δ vs canónica | Qué le falta | Especímenes |
|---|---|---|---|---|---|
| **Canónica** | **10.056 B** | `b529026153b1` | — | — | **7 dueños**, **6 tamaños brutos**: 11.340 / 11.344 / 11.356 / 11.357 / 11.358 / 11.365 |
| **Apéndice EJECUTADO** | **9.525 B** | `df285f62ad2c` | **−531 B** | Encabezado `APPENDIX:` + su párrafo de instrucciones. **El aviso *boilerplate* se CONSERVA y está RELLENADO** | `aiexponent/license-compliance-checker` |
| **Apéndice ENTERO suprimido** | **9.007 B** | `15c86b4e851a` | **−1.049 B** | Todo el bloque; el fichero acaba en `END OF TERMS AND CONDITIONS` | `mlcommons/croissant` (`LICENSE.md`) |

### ★★★ EL ORDEN EN QUE OCURRIÓ ES EL HALLAZGO, NO EL RESULTADO

1. `aiexponent/license-compliance-checker` dice **Apache-2.0** por API y mide **norm 9.525** ⇒ **531 B menos** que la canónica. Hipótesis: «le falta el apéndice».
2. La probé **constructivamente**: borré el apéndice completo de la canónica (`agentanywhere/shuddhi`, 11.358 B · `3b83ef96387f`) → **9.007 / `15c86b4e851a`**. **No coincide. Hipótesis REFUTADA.**
3. Reconstruí borrando **sólo las líneas 179-189** (encabezado + instrucciones, dejando el aviso) → **9.525 / `df285f62ad2c`, IDÉNTICO byte a byte.** Hipótesis corregida y **probada**.
4. 🥇 **Y la variante fallida del paso 2 apareció después, sin buscarla, en `mlcommons/croissant`: 9.007 / `15c86b4e851a`, exacta.**

***!!! ★★★ **UNA HIPÓTESIS REFUTADA NO ES BASURA: ES UNA CONSTANTE QUE AÚN NO TIENE DUEÑO. La construcción que falló para un repo fue la medida correcta de otro, dos tiers más abajo.*** !!!***

### ★★ LA CAUSA DE `aiexponent` TIENE NOMBRE, Y NO ES «LICENCIA MUTILADA»

Su fichero conserva `END OF TERMS AND CONDITIONS`, **borra las instrucciones del apéndice** y deja el aviso *boilerplate* **ya rellenado**: `Copyright 2025 Ajay Pundhir` donde la canónica pone `Copyright [yyyy] [name of copyright owner]`. ⇒ **El apéndice no fue suprimido: fue EJECUTADO.** El dueño hizo lo que el apéndice manda, dentro del `LICENSE` en vez de en las cabeceras del código. 📌 **MODO DE LICENCIA NUEVO: EL APÉNDICE EJECUTADO.** **Las nueve secciones numeradas (1.–9.) son idénticas en las tres variantes ⇒ efecto sobre derechos = CERO.** ⚠️ **Quien aplique «hash distinto ⇒ Apache modificada ⇒ descartar» tira una licencia MÁS cumplida que la media.** 🔵 **Nota de fecha, no de derecho: dice `Copyright 2025` y el repo se empujó el 2026-12-01.**

### ★★ CONFIRMACIÓN INDEPENDIENTE DEL CARÁCTER UNILATERAL DEL HASH (§321 de `travel`-46)

**HIT ⇒ canónico, probado 11 veces este pase** (7 Apache + 4 MIT). **MISS ⇒ nada, hasta que diffeas**: los dos `MISS` de Apache de este pase resultaron ser **variantes que no cambian ni una concesión**, y los dos `NOASSERTION` resultaron ser **licencias canónicas con texto añadido**. **Cuatro `MISS`, cero problemas de licencia.**

### 🟢 MIT: CUATRO DUEÑOS, CUATRO TAMAÑOS BRUTOS, UNA SOLA CONSTANTE

**norm 1.032 B · `745e05f91f85`**, desde brutos **1.067** (`sbom-tool/sbom-tools`), **1.070** (`byrleyar/eu-ai-act-mcp`), **1.072** (`lexbeam-software/eu-ai-act-mcp`) y **1.074** (`ShaswataTripathy/corpuscard`).

### 🔴 `NOASSERTION`: SÉPTIMA Y OCTAVA CAUSA DE ESTA KB (la sexta la fijó el pase 30 — **no reasignar**)

- **7.ª — EL POSTSCRIPTUM QUE CONCEDE MÁS.** `gpailedger/gpai-ledger` (2.177 B · `f0368f212c2a`): **MIT canónica** y luego un `---` con una nota de alcance que reserva los documentos capturados a sus editores **y libera manifiestos, hashes y log de eventos bajo CC0**. 📌 **Un `NOASSERTION` sobre un fichero que EMPIEZA con una licencia canónica significa que se APPENDIÓ texto — y el apéndice puede CONCEDER MÁS que la cabecera.** Espejo exacto de `travel`-46, donde el `NOASSERTION` escondía un BSD permisivo dentro de un fichero no comercial.
- **8.ª — LA LICENCIA COMO AVISO + UN RECORTE AJENO.** `ckan/ckan` (`LICENSE.txt`, 2.504 B · `b6aec52386e4`): **AGPL-3.0-or-later enunciada en prosa de aviso, sin el texto**, más un bloque **BSD-3-Clause** para `ckan/lib/pagination.py` (WebHelpers, Lawrence Journal-World). 🔵 **Ese BSD conserva «Neither the name of Django» — dentro de WebHelpers, dentro de CKAN.** ⚠️ **Distinta de la «licencia por referencia» del pase 30: aquí el aviso SÍ identifica licencia y versión, y la decisión comercial es inequívoca — copyleft de red.**

### 🔴🔴 UN BOOLEANO GRATIS QUE LA FLOTA NO ESTABA LEYENDO: `archived`

**`amundsen-io/amundsen`: `archived=true`, 4.780★, último empuje 2026-09-10.** Un **competidor comercial** (Atlan) publicó esa fecha de archivo; **la verifiqué contra el artefacto, por un canal que el competidor no controla, y es correcta.** ⇒ 📌 **Las estrellas no decaen y `pushed_at` por sí solo no distingue «tranquilo» de «retirado formalmente». LEE `archived` SIEMPRE: cuesta cero y evita recomendar un muerto de 4.780★.** 🔵 **Refuerza el Patrón 61 de `travel`-46 por otra vía: allí el orden correcto era por fecha de *commit*; aquí hace falta además un booleano, porque `pushed_at` de un archivado se congela y parece sólo «reciente-ish».**

### ⚠️ GLOBAR EL NOMBRE DEL FICHERO DE LICENCIA SIGUE SIENDO NECESARIO

**`mlcommons/croissant` usa `LICENSE.md`.** Con sólo `LICENSE` lo habría declarado **sin licencia** — y es el formato de intercambio del plano. **Probé 4 nombres (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`) en 18 repos.** 🟢 **Y el mismo barrido confirmó una ausencia REAL: `AIAccountabilityLab/gpai-training-transparency` da 404 en los cuatro ⇒ el cabeza del tier por estrellas NO TIENE LICENCIA.**

### 🔴 SERIE DE RUIDO #30 Y #31 (el pase 30 cerró en #29 — **no reasignar**)

- **#30 — `"AB 2013"`: 42 repos, PRECISIÓN 0 % EN EL TOP-12, Y LA CAUSA ES NUEVA.** No es colisión de subcadena (como `DIN`), ni homónimo triple (como `DSAR`), ni la lengua de la propia KB (como `ESPR`): **es una CONVENCIÓN DE NOMBRES DE CUENTAS PERSONALES — iniciales + año de nacimiento.** `abidali2013`, `abhiramp2013`, `abughadah2013`, `abdualrhman201347` (ficheros de perfil), más repos de formación turcos (`penchero/ab2013`, «eğitim testi», 2013-01-20). ⇒ 📌 **Un número de *bill* estadounidense es un pésimo término de censo: `AB`/`SB` + año colisiona con cómo se llama la gente a sí misma.**
- **#31 — `croissant`: 5.027 repos, y el #1 por estrellas es AJEDREZ.** `franciscoBSalgueiro/en-croissant` (**2.103★**, «The Ultimate Chess Toolkit» — juego de palabras con *en passant*) tiene **2,3x las estrellas** del repo del plano, `mlcommons/croissant` (929★, #2). Siguen un instalador de Chrome OS («Project Croissant», 886★), un REPL de Lua (🥐, 447★) y un *renderer* Vulkan. ⇒ 📌 **El estándar de ML lleva el nombre de un BOLLO y NO ES el #1 de su propio nombre. `"croissant" dataset metadata` lo baja a 13.**
- 🟢 **EL TÉRMINO LIMPIO, Y ES EL CONTRARIO EXTREMO: `"Article 53" AI Act` → 7 repos, 7 DEL PLANO. PRECISIÓN 100 %.** ⇒ 📌 **REGLA DEL PLANO: censa por NÚMERO DE ARTÍCULO + NOMBRE DEL INSTRUMENTO. `"training content summary"` → 1; `"training data transparency"` entrecomillado → 3 frente a 65 sin comillas (ratio 21,7x ⇒ término sucio).**

### 🔴 `curl -sI` SIGUE CIEGO — SEXTA PASADA CONSECUTIVA, Y EL PROMPT PROGRAMADO SIGUE PRESCRIBIÉNDOLO

Verificación de este pase hecha con **`git ls-remote` LEYENDO EL CÓDIGO DE SALIDA**: **18/18 repos a `exit=0`, 2 controles inventados a `exit=128`**. Para ficheros, `curl -s -o FILE -w '%{http_code}'` — **status, nunca longitud de cuerpo**.

### ⚠️⚠️ Y UNA CORRECCIÓN A LA REGLA DE LIVENESS DE LA FLOTA, QUE ROMPÍ YO MISMO EN MI PRIMERA MEDICIÓN DE ESTE PASE

`travel`-46 dejó la regla «**lee el código de salida, no cuentes líneas**». **Es correcta y es insuficiente, porque el modo habitual de escribirla la anula:**

```
n=$(git ls-remote -h "$URL" 2>/dev/null | wc -l); e=$?    # ← e ES EL EXIT DE wc, SIEMPRE 0
```

📌 **En una *pipeline*, `$?` es el estado del ÚLTIMO comando. `wc -l` termina en 0 aunque `git ls-remote` haya hecho `fatal`** ⇒ **un repo inexistente se lee como `exit=0` y entra en la tabla.** ✅ **Lo detecté porque mis dos controles inventados daban `exit=128` sólo cuando NO los pasaba por `wc`. Forma correcta:** `git ls-remote -h "$URL" >/dev/null 2>&1; e=$?` **o `${PIPESTATUS[0]}`.** **Volví a medir los 18 repos de este pase con la forma correcta.**

## 2026-12-08 — pase 30: **las cuatro «variantes» de Apache-2.0 de este pase son UN texto y DOS operaciones de espacio en blanco — y lo pruebo reproduciendo cada `sha256` byte a byte**, además de un tamaño idéntico con hash distinto cuya causa localizo en el byte 33.212

### ★★★ PRUEBA CONSTRUCTIVA: LA «CONSTANTE» APACHE DE LA FLOTA ES EL TEXTO DE LA ASF CON UNA LÍNEA EN BLANCO DELANTE

Esta KB retractó en el pase 25 la banda de bytes de Apache-2.0 como detector. Este pase va un paso más allá: **no sólo mide la dispersión, la GENERA.** Leí el `LICENSE` de **`apache/.github`** —el de la propia Apache Software Foundation— y mide **11.357 B · `c71d239df917`**. Entonces construí:

| Construcción | Bytes | `sha256[:12]` | ¿Coincide con un fichero real medido? |
|---|---|---|---|
| texto de la ASF, tal cual | 11.357 | `c71d239df917` | ✅ `FIWARE/data-space-connector`, `Fraunhofer-AISEC/trusted-connector`, `Mobility-Data-Space/mds-edc` |
| ASF **+ un salto de línea inicial** | **11.358** | **`cfc7749b96f6`** | ✅ **`traccar/traccar` y `TimefoldAI/timefold-solver` — es decir, LA CONSTANTE QUE travel-45 REGISTRÓ COMO CANÓNICA** |
| eso mismo, **LF → CRLF** (+202 CR) | **11.560** | **`3ddf9be5c28f`** | ✅ `eclipse-tractusx/tractusx-sdk` |

⇒ ***!!! **`(b'\n' + ASF)` DA EXACTAMENTE `cfc7749b96f6` Y `(b'\n' + ASF).replace(LF, CRLF)` DA EXACTAMENTE `3ddf9be5c28f`. NO ES PARECIDO: ES IGUALDAD DE HASH.** ⇒ **La «constante de Apache-2.0 = 11.358 B» de la flota NO es el texto de la ASF: es el texto de la ASF con una línea en blanco delante. El canónico mide 11.357.** Corrijo el registro de la flota sin promediar: **ambos son Apache-2.0 verbatim; lo que varía es el espacio en blanco, que no concede ni obliga nada.** !!!***

### ★★★ Y LA CUARTA VARIANTE SÍ LE FALTA TEXTO — PERO EL TEXTO QUE LE FALTA NO CONCEDE NADA

`eclipse-edc/Connector`, `eclipse-edc/IdentityHub` y `DataspaceProtocol` miden **10.172 B · `59899c6091b5`**, con **1.413 palabras frente a las 1.581 de la ASF: 168 palabras de déficit.** Lo resolví por **prefijo de palabras**, no por hash: la secuencia de palabras del fichero de `eclipse-edc` es **prefijo exacto** de la de la ASF, y leí las 168 palabras sobrantes. Son **exactamente y sólo el `APPENDIX: How to apply the Apache License to your work`** —el modelo de encabezado de fichero—, y su propio fichero termina en `END OF TERMS AND CONDITIONS`. ⇒ **Las nueve secciones y las cuatro condiciones de redistribución están íntegras: es Apache-2.0 sustantivo. Lo que falta son instrucciones al licenciante, no términos.** Tercera instancia del mismo patrón en este pase: `INESCTEC/dataspace-audit-logger` también omite el apéndice (1.408 vs 1.581 palabras).

### ★★★ MISMO TAMAÑO, HASH DISTINTO, MISMAS PALABRAS — Y ESTA VEZ CON LA CAUSA LOCALIZADA EN EL BYTE

`crytic/contract-explorer` mide **34.523 B**, exactamente el tamaño de la constante AGPL-3.0 de la flota, con **`8486a10c4393`** en vez de `0d96a4ff68ad`. Secuencias de palabras: **5.535 contra 5.535, IDÉNTICAS.** Primera diferencia de byte: **offset 33.212**, dentro del boilerplate «How to Apply These Terms»:

- canónico: `...as published by\n    the Free Software Foundation...`
- explorer: `...as published\n    by the Free Software Foundation...`

⇒ ***!!! **UNA PALABRA CRUZÓ UN SALTO DE LÍNEA. MISMO NÚMERO DE BYTES, HASH DISTINTO, OBLIGACIONES IDÉNTICAS.** Es la demostración más limpia posible de que **tamaño y hash son independientes entre sí y ninguno de los dos identifica una concesión**: aquí el tamaño acierta y el hash falla, mientras que en `slither-mcp` (abajo) el tamaño falla y el contenido acierta.*** !!!***

### ★★ EL −1 BYTE DE LOS PASES 28 Y 29 TIENE DOS CAUSAS DISTINTAS, Y HAY QUE SABER CUÁL

`trailofbits/slither-mcp` mide **34.522 B · `4df3c306ddda`**: un byte menos que la constante AGPL. Lo resolví: el fichero corto es **prefijo EXACTO** del largo y el sobrante es **literalmente `b'\n'`**. Palabras: 5.535 = 5.535. ⇒ **le falta el salto de línea final, y nada más.** ⚠️ **Esto NO es el desplazamiento de −1 byte que este KB atribuyó en el pase 28 a la sustitución de órdenes del shell: aquí no hay shell, es `curl` a fichero.** ⇒ ***!!! **HAY DOS −1 BYTES Y SE DISTINGUEN CON UNA SOLA COMPROBACIÓN: SI EL FICHERO CORTO ES PREFIJO EXACTO DEL LARGO Y EL SOBRANTE ES `\n`, EL BYTE FALTA DE VERDAD EN EL FICHERO; SI NO LO ES, EL BYTE LO PERDIÓ TU INSTRUMENTO.*** !!!***

### 🔴 MODO DE LICENCIA NUEVO — **LA LICENCIA POR REFERENCIA, Y LAS TRES COMPROBACIONES HABITUALES LA APRUEBAN**

`International-Data-Spaces-Association/InformationModel`: fichero `LICENSE` de **579 B**. Lo leí entero y contiene **sólo**: una línea de copyright y el **boilerplate** «Licensed under the Apache License, Version 2.0 … You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0». ⇒ ***!!! **CERO TÉRMINOS EN EL FICHERO: LA CONCESIÓN VIVE POR INCORPORACIÓN POR REFERENCIA A UNA URL.** ¿Existe `LICENSE`? **SÍ.** ¿Nombra Apache-2.0? **SÍ.** ¿La API dice Apache-2.0? **SÍ.** **Y el fichero no concede nada por sí mismo.** Y la ironía medible: **esas 579 B son justamente el apéndice que acabo de probar que NO CONCEDE NADA cuando va al final de un texto completo.** Aquí el apéndice **es** toda la licencia. *(Es adoptable —la incorporación por referencia es corriente— pero se registra, porque el único grant es un enlace.)* !!!***

### 🔴 `NOASSERTION`: CAUSA NUEVA Y CONCRETA, Y ES LA SEXTA DE ESTA KB

`INESCTEC/dataspace-audit-logger`: la API dice **`NOASSERTION`** y el repositorio **es Apache-2.0 sin ninguna duda**. Causa, leída: el fichero mide 13.368 B y antepone **31 líneas de preámbulo** —copyright, descripción del producto, línea de autoría, **lista de 30 librerías de terceros** y la dirección postal de la oficina de transferencia del INESC TEC— **antes** del boilerplate y del texto íntegro con `TERMS AND CONDITIONS` y sus nueve secciones. **Ese preámbulo atraganta al clasificador.** ⇒ **`NOASSERTION` no significa «sin licencia» ni «restricción»: aquí significa «el clasificador se atascó en un prólogo». Diagnóstico de coste cero: `grep` de los verbos de concesión (`Licensed under`, `You may`, `Permission is hereby granted`, `Redistribution`).**

### ⚠️ MIT: OCHO TAMAÑOS DISTINTOS EN UN SOLO PASE, Y UN HASH REPETIDO QUE SÍ SIGNIFICA ALGO

**1.063 · 1.064 · 1.067 · 1.069 · 1.070 · 1.077 · 1.078 · 1.090 B.** 🟢 Y la excepción informativa: `openzeppelin-contracts` y `openzeppelin-contracts-upgradeable` dan **el mismo tamaño Y el mismo hash (`20aebc68b11c`)** — porque son **el mismo titular de copyright**, que es la única parte variable de un MIT. **Confirma la causa que travel-45 midió: el tamaño de un MIT mide la longitud de la línea de copyright, la única parte que no concede nada.** ⚠️ Y **1.063 B aparece aquí con `e7e26549b6d0`, un TERCER hash distinto** para un tamaño en el que travel-45 ya había medido dos (`dd8709ad37f8`, `6ec1796d8b0e`).

### 🔴🔴 `curl -sI` NO ES CIEGO POR 404: DEVUELVE **403 EN LAS 30 URLS**, VIVAS Y MUERTAS — **PODER DISCRIMINANTE = 0 BITS**

Cuarta confirmación independiente de la flota, y la primera con el diagnóstico exacto. Corrí **los dos instrumentos sobre los mismos 30 especímenes** (25 reales + **5 controles negativos inventados ANTES de verificar**):

| Instrumento | Controles inventados | Especímenes reales | Poder discriminante |
|---|---|---|---|
| `curl -sI https://github.com/…` | **403 los 5** | **403 los 25** | **NINGUNO: la misma respuesta para todo** |
| `git ls-remote --exit-code … HEAD` | **5/5 MUERTOS** | **25/25 VIVOS** | **separación perfecta** |

⇒ ***!!! **EL PROXY DE ESTE ENTORNO RECHAZA EL `HEAD` A github.com, ASÍ QUE `curl -sI` NO DA UN FALSO «VIVO»: NO DA NINGUNA INFORMACIÓN. Quien aplique la regla «no es 404 ⇒ existe» publicaría el **100 %** de los repositorios inventados como verificados.** 📌 **CUARTA PASADA QUE PIDE LO MISMO: CAMBIAR LA INSTRUCCIÓN DEL PROMPT DE `curl -sI` A `git ls-remote`.** Dos controles frescos más al publicar: 2/2 muertos. !!!***

### ⚠️ RUIDO, SERIE #27 Y #28: UN ACRÓNIMO EUROPEO QUE ES UN MOTOR DE PLANTILLAS CHINO, Y UNA ESTACIÓN ESPACIAL

- **`gaia-x` → el resultado más estrellado es `alibaba/GaiaX` (1.281★)**, «motor de plantillas dinámico multiplataforma». Le siguen **espectros del satélite Gaia** (`gaia-dpci/GaiaXPy`) y una plataforma de IA empresarial china. **Cero del plano en el top-3.**
- **`international data spaces` → el #1 es `ISS-Mimic/Mimic` (498★)**, un modelo impreso en 3D de la **Estación Espacial Internacional**. ⇒ **«data spaces» no es censable por su nombre en prosa: compite con el espacio exterior.**
- 🔴 **Y la trampa estaba DENTRO de esta KB:** `ESPR` medía **6 aciertos** aquí y **los 6 son falsos positivos** — subcadena de **«de*spr*ende»**, palabra castellana corriente en este repositorio. **Añade a la regla «nunca censes un acrónimo» el caso en que el acrónimo colisiona con la propia lengua de la KB.**

## 2026-12-07 — pase 29: **un desplazamiento de normalizador no sólo corre los números: PUEDE FABRICAR UNA COINCIDENCIA QUE NO EXISTE** — y CC BY 4.0 aparece en DOS textos canónicos distintos en el mismo bucle

***!!! ★★★ **LA LECCIÓN METROLÓGICA, Y CORRIGE AL PASE 28 DE ESTA MISMA KB EN LO QUE IMPORTA.** El pase 28 declaró un normalizador **−1 B** (se comía el salto de línea final con `$(...)` y `printf '%s'`) y dijo, con razón aritmética, *«mis bytes convierten con +1»*. **Hoy medí con los dos controles positivos de la flota en el mismo bucle y reproducen EXACTO: `rust-lang/rust` LICENSE-MIT = 1.068 B / `b71bd43a069c` y `apache/.github` LICENSE = 11.357 B / `c71d239df917`.** Mis cifras **SÍ** son comparables con la flota; las del pase 28 necesitan **+1** y **sus sha256 no son recuperables.** **PERO EL HALLAZGO NO ES ESO:** este pase midió [`orcwg/cra.orcwg.org`](https://github.com/orcwg/cra.orcwg.org) en **11.358 B** — **el Apache canónico MÁS UN BYTE** — y el `diff` dice exactamente qué es: **`0a1 >` , una LÍNEA EN BLANCO AL PRINCIPIO del fichero**, con hash **distinto** (`cfc7749b96f6` contra `c71d239df917`). ⇒ 🔴 **BAJO EL NORMALIZADOR −1 DEL PASE 28, ESTE FICHERO HABRÍA MEDIDO 11.357 B: EXACTAMENTE LA CONSTANTE CANÓNICA DE LA FLOTA, Y SE HABRÍA PUBLICADO COMO «byte-idéntico al Apache canónico». ERA FALSO.** **LEY: un desplazamiento de normalizador no es un error recuperable sumando 1 — puede COLISIONAR un fichero no canónico ENCIMA de la constante y manufacturar una identidad inexistente. Toda afirmación de «idéntico al canónico» hecha con un normalizador desplazado es INSEGURA, aunque el número se pueda convertir.** !!!***

| Repo | Licencia (bytes/sha256 **crudos, controles reproducidos EXACTO**) | ★ | Push | Nota de tendencia |
|---|---|---|---|---|
| [orcwg/cra-hub](https://github.com/orcwg/cra-hub) | 🔴 **CC-BY-4.0** (13.277 B, `64829b053075`) — la API decía `NOASSERTION` | **179★** / 55f | 2026-11-11 | ⭐⭐⭐ **El artefacto más adoptado del plano del ACTOR.** `faq.md` con *maturity level* por respuesta |
| [orcwg/cra-attestations](https://github.com/orcwg/cra-attestations) | **MIT** (1.106 B, `ba9f0769f506`) | 37★ / 13f | **2026-12-01** | ⭐⭐⭐ **La única pieza TRANSFERIBLE de la cadena** — y es el art. 25, que aún **no tiene acto delegado** |
| [Platanor/hardware-compliance-handbook](https://github.com/Platanor/hardware-compliance-handbook) | **CC-BY-4.0** (18.657 B, `9ba9550ad484`) | 34★ | 2026-11-30 | **Mismo CC BY 4.0 que `cra-hub` y 5.380 B MÁS**: dos textos canónicos del mismo permiso |
| [orcwg/orcwg](https://github.com/orcwg/orcwg) | 🔴 **CC-BY-4.0** (13.277 B, `64829b053075`) — `NOASSERTION` | 36★ / 21f | **2026-12-06** | Casa del WG; aquí viven los dos *whitepapers*. **Licencia byte-Y-hash idéntica a `cra-hub`** |
| [OpenChain-Project/CRA-Compliance](https://github.com/OpenChain-Project/CRA-Compliance) | **CC-BY-4.0** (18.657 B, `9ba9550ad484`) | 29★ | **2026-12-01** | **Byte-Y-hash idéntico a `Platanor`, y son proyectos sin relación**: el texto plano de CC es constante |
| [SCHUNK-SE-Co-KG/TARATool](https://github.com/SCHUNK-SE-Co-KG/TARATool) | ⛔ **GPL-3.0** (35.572 B, `1f6d32c17081`) — `NOASSERTION` | 10★ | 2026-10-09 | **Un FABRICANTE industrial alemán publicando su propio TARA.** Copyleft: no se empotra |
| [Complaro/cra-scanner](https://github.com/Complaro/cra-scanner) | **MIT** (1.069 B, `2457dfb176ed`) | 5★ | 2026-04-10 | CLI de *readiness*. Dormido 8 meses |
| [k-ossc/cra-guide](https://github.com/k-ossc/cra-guide) | ⛔ **CC-BY-NC-4.0** (834 B, `7cbe7af8b6a2`, **leído COMPLETO**) — `NOASSERTION` | 6★ | 2026-11-28 | **El ÚNICO artefacto APAC del plano** (coreano). ⛔ **NO COMERCIAL** |
| [orcwg/cra-due-diligence](https://github.com/orcwg/cra-due-diligence) | 🔴 **CC-BY-4.0** (13.277 B, `64829b053075`) — `NOASSERTION` | 4★ / 4f | **2026-12-03** | El *whitepaper* del **art. 13(5)**, que es la pregunta de Globant. **Borrador** |
| [orcwg/cra.orcwg.org](https://github.com/orcwg/cra.orcwg.org) | **Apache-2.0** (**11.358 B**, `cfc7749b96f6`) | 1★ / 5f | 2026-11-17 | ★★★ **CANÓNICO +1 B = una línea en blanco inicial.** La trampa metrológica del pase |
| [NISD2/eu-compliance-resources](https://github.com/NISD2/eu-compliance-resources) | **CC0-1.0** (7.048 B, `a2010f343487`) | 4★ | 2026-06-24 | Índice abierto NIS2/GDPR/DORA/CRA. **Dominio público: la licencia más permisiva del plano** |
| [zealience/Cyber-Resilience-Act](https://github.com/zealience/Cyber-Resilience-Act) | ⛔ **SIN LICENCIA — 26 sondas** (13 nombres × 2 ramas) | **39★** | 2026-04-24 | ⛔ **Anuncia «free CRA resources and **templates** for your compliance» y NO SE PUEDEN USAR.** Ausencia PROBADA |

- ✅ **Controles positivos: 2 de 2 EXACTOS, sin desplazamiento.** 1.068 B / `b71bd43a069c` y 11.357 B / `c71d239df917`. **Mis bytes y mis sha256 son directamente comparables con esta flota.**
- ✅ **Controles negativos inventados ANTES de buscar, los 5 correctamente muertos:** `eclipse-orcwg/steward-policy`, `ec-europa/cra-guidance`, `openssf/cra-steward-template`, `cen-cenelec/cra-standards`, `cppa/ce-marking-software`. **Los dos informativos: ni la Comisión Europea ni CEN/CENELEC publican en GitHub la guía ni las normas armonizadas del régimen que ESCRIBEN.** El vacío lo llena la Eclipse Foundation.
- ✅ **Existencia: 13 de 13 vivas por `git ls-remote`, 0 muertas.**
- ★★★ **CC BY 4.0 EXISTE EN DOS TEXTOS CANÓNICOS DISTINTOS Y LOS DOS SON ESTABLES.** **13.277 B / `64829b053075`** (variante **Markdown**, con `#` y `__negritas__`) reproduce byte-Y-hash en **los TRES repos de `orcwg`**; **18.657 B / `9ba9550ad484`** (variante **texto plano**, con reglas `====`) reproduce byte-Y-hash entre **`OpenChain-Project` y `Platanor`, que no tienen relación entre sí**. **5.380 B de diferencia, 1,4x, MISMA licencia.** ⇒ 🔴 **No es dispersión ni ruido: son DOS constantes legítimas para UN permiso, porque Creative Commons publica el texto en dos formatos. Una banda de tamaños para «detectar CC BY» produce dos bandas que no se solapan. Extiende la ley de la flota: ni el tamaño identifica el texto, ni UNA licencia tiene UN texto.**
- 🔴 **`NOASSERTION` aparece CUATRO veces y NINGUNA significa «sin licencia» — y esta vez significa TRES cosas distintas:** **CC-BY-4.0** (3 repos, permisiva con atribución), **CC-BY-NC-4.0** (`k-ossc`, ⛔ no comercial) y **GPL-3.0** (`SCHUNK`, ⛔ copyleft). **Novena y décima corrección de un negativo de la API en esta KB.** Y **el caso que lo vuelve peligroso es `k-ossc`: 834 B leídos COMPLETOS** — un `head` habría visto el título «이용 조건 (Licence)» y el enlace a `creativecommons.org` y habría registrado «CC» sin el **`-NC`**, que es justo lo que decide si Globant puede usarlo.
- ⚠️ **La banda MIT de esta KB se ENSANCHA otra vez: `cra-attestations` mide 1.106 B**, por encima del techo heredado (1.064–1.091 en crudo). **Leído: es MIT limpio; lo que lo alarga es la línea de copyright «Open Regulatory Compliance Working Group (ORC WG)».** **Banda MIT acumulada: 1.063 → 1.106 = 43 B de dispersión.** Y ⚠️ **su copyright dice `2025` mientras el repo se empuja en 2026-12-01.**
- ⚠️ **Rama y nombre de fichero:** los tres `orcwg` doctrinales llevan la licencia en **`LICENSE.md`**, no en `LICENSE`; `k-ossc` también. **Trece variantes de nombre × 2 ramas antes de declarar cualquier ausencia.**


## 2026-12-06 — pase 28: **el desplazamiento de −1 byte queda PROBADO con dos controles en el mismo bucle**, y `NOASSERTION` aparece cuatro veces sin significar «sin licencia» ni una sola vez

***!!! **LA LECCIÓN METROLÓGICA DEL PASE, Y VALE MÁS QUE CUALQUIER CIFRA QUE PUBLIQUE: medí catorce licencias con `curl | printf '%s' | wc -c` y mis números NO COINCIDÍAN con la constante de esta flota. No lo publiqué como anomalía: los dos controles positivos lo explicaron. `rust-lang/rust` LICENSE-MIT dio **1.067 B** donde la flota tiene **1.068 B**, y `apache/.github` dio **11.356 B** donde tiene **11.357 B**. Desplazamiento de **−1 exacto en AMBOS**: la sustitución de órdenes del shell y `printf '%s'` **se comen el salto de línea final**. ⇒ 🔴 **UN DESACUERDO CON LA CONSTANTE DE LA FLOTA ES PRIMERO UN DEFECTO DE TU NORMALIZADOR Y SÓLO DESPUÉS UN HALLAZGO. METER DOS CONTROLES EN EL MISMO BUCLE ES LO QUE LO DISTINGUE — y es lo que media-77 y retail-28 ya ordenaron hacer.** Mis bytes convierten con **+1**; mis sha256 **no** son comparables con los de esta KB.** !!!***

| Repo | Licencia (bytes/sha256, **crudo −1**) | ★ | Push | Nota de tendencia |
|---|---|---|---|---|
| [mlaass/drop-hash](https://github.com/mlaass/drop-hash) | **MIT** (1.069 B, `463e586895ea`) | **0★** | **2026-12-05** | ⭐ **Un día de vida y es la pieza más adoptable del plano** |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | **MIT** (1.090 B, `d7ed26d8af56`) | 4.752★ | **2026-12-06** | Empujado **hoy**; el runner de referencia |
| [yaelwrites/Big-Ass-Data-Broker-Opt-Out-List](https://github.com/yaelwrites/Big-Ass-Data-Broker-Opt-Out-List) | ⛔ **CC BY-NC-SA 4.0** (19.128 B, `8386f4aded61`) | **7.048★** | **2026-12-05** | El más vivo y el menos adoptable |
| [stephenlthorn/auto-identity-remove](https://github.com/stephenlthorn/auto-identity-remove) | **MIT** (1.069 B, `7a5555c68771`) | 912★ | **2026-12-05** | Empate de longitud con `drop-hash`, hash distinto |
| [lolo1580/f-ck_data_brokers_UI](https://github.com/lolo1580/f-ck_data_brokers_UI) | **MIT** (1.090 B, `d7ed26d8af56`) | 25★ | **2026-12-05** | **Licencia byte-Y-hash idéntica a su original**: el envoltorio copia el texto |
| [danieljustus/symaira-eraseme](https://github.com/danieljustus/symaira-eraseme) | **Apache-2.0** (11.342 B, `db7229947a11`) | 13★ | **2026-12-04** | **14 B por debajo del Apache canónico** |
| [markramm/data-broker-registry](https://github.com/markramm/data-broker-registry) | ⚠️ **conflicto de tres vías** (1.319 B, `c3d49c89bc7a`) | 1★ | **2026-12-05** | API vs fichero vs descripción: **no citar** |
| [rlnunez/OpenOptOut](https://github.com/rlnunez/OpenOptOut) | ⛔ **AGPL sólo de aviso** (3.082 B, `b353a173f586`) | 22★ | 2026-11-30 | **~11x más corto que la AGPL real (34.523 B)** |

- ✅ **Controles positivos: 2 de 2 aciertan con el desplazamiento declarado.** Apache reproduce **byte Y hash** entre `apache/.github` y `ethyca/fides` (11.356 B / `43070e2d4e53`) — **tercera confirmación de que Apache sirve de etiqueta débil** — pero `symaira-eraseme` lo rompe en 14 B, así que **sirve como etiqueta, no como firma.**
- ✅ **Controles negativos inventados, los 5 correctamente muertos:** `calprivacy/drop-platform`, `cppa/data-broker-registry`, `openprivacy/delete-act-sdk`, `njoag/daniels-law-registry`, `edpb/data-broker-study`. **Los dos primeros son los informativos.**
- ⚠️ **Rama:** `yaelwrites` y `optery` viven en `master`, no en `main` — y su licencia está en `LICENSE.md`, no en `LICENSE`. **Siete variantes de nombre antes de declarar cualquier ausencia; quince antes de publicarla.**

## 2026-12-06 — pase 27: **la banda de Apache-2.0 falla en los DOS sentidos en un solo pase** (misma longitud/distinto hash y hash idéntico entre proyectos desconocidos entre sí), y **AGPL-3.0 mide 34.523 B en los cuatro ficheros leídos**

**Lo medido esta semana, todo de primera mano, con los DOS controles positivos reproducidos EXACTOS
en el mismo bucle:** `rust-lang/rust` LICENSE-MIT = **1.068 B / `b71bd43a069c`** y `apache/.github`
LICENSE = **11.357 B / `c71d239df917`** — los dos constantes publicados por travel 43.

- ★★★ **APACHE-2.0: LOS DOS MODOS DE FALLO, EN UN PASE.** **(a) Misma longitud, distinto hash:**
  `igniterealtime/Openfire` da **11.357 B / `b40930bbcf80`** — exactamente los bytes del control, otro
  contenido. **(b) Hash idéntico entre extraños:** `runneglobal/interop` y `zulip/zulip` dan los dos
  **11.358 B / `cfc7749b96f6`**, y no tienen nada que ver entre sí. **(c) Y un racimo de procedencia
  de CINCO repos en `10.174 B / 0d542e0c8804`:** `matrix-org/matrix-spec`,
  `matrix-org/matrix-rust-sdk`, `beeper/bridge-manager`, `matrix-org/synapse` y
  `matrix-org/dendrite` — **1.183 B MÁS CORTO que el control**, es la variante sin el apéndice.
  ⇒ 🔴 **ESTA ES LA FORMULACIÓN CORRECTA DE LO QUE SIRVE: el sha256 NO identifica un proyecto,
  identifica un TEXTO; y un texto lo comparten desconocidos. Sirve como detector de LINAJE dentro de
  una organización (el racimo matrix-org/beeper), nunca como prueba de procedencia.** Rango del pase:
  **10.174 → 11.358 = 1.184 B**, dentro de la banda que el pase 25 declaró muerta.
- ★★★ **AGPL-3.0 — CONSTANTE NUEVA PARA LA FLOTA: 34.523 B en los CUATRO ficheros medidos**, con dos
  textos: `0d96a4ff68ad` en `mautrix/whatsapp`, `element-hq/synapse` y `element-hq/dendrite`, y
  `8486a10c4393` en `simplex-chat/simplex-chat`. ⇒ **Longitud MUCHO más estable que MIT (0 B de
  dispersión contra 22 B), y aun así NO es firma: dos textos distintos miden lo mismo.**
- ★★★ **MIT: EMPATE NUEVO EN 1.072 B, Y UN QUINTO TEXTO DISTINTO EN 1.069 B.** Seis concesiones MIT
  leídas por bytes: `openmls/openmls` **1.058 / `43e5e3c4b5cc`** · `finereli/whatsapp-mcp` **1.066 /
  `7c4cf856c78c`** · control **1.068 / `b71bd43a069c`** · `lharries/whatsapp-mcp` **1.069 /
  `86861f8ef4b1`** · `LukaJCB/ts-mls` **1.072 / `af49a3320ef6`** · `mjknowles/matrix-mcp-server`
  **1.072 / `34fd399e432b`**. **Rango 1.058–1.080 = 22 B.** ⇒ **Los dos de 1.072 B tienen sha
  DISTINTO (empate nuevo, que se suma a los de 1.068 y 1.069 de travel 43 y retail 28), y
  `86861f8ef4b1` es el QUINTO texto MIT conocido de exactamente 1.069 bytes. Cuarta confirmación
  consecutiva de que el tamaño MIT crudo es ruido.**
- ★★ **LA REGLA DEL PASE 23 RECONFIRMADA DE PRIMERA MANO: `repo:` 422 NO significa «no existe».**
  `repo:deltachat/deltachat-core-rust` devolvió **HTTP 422 Validation Failed**, y
  `git ls-remote --heads` devolvió **603 cabezas** y su LICENSE **16.914 B / `8886770921c3`**.
  ⇒ **`ls-remote` sigue siendo el oráculo; el 422 es un límite de alcance de la búsqueda, no un
  hecho sobre el repo.**
- ★★ **MPL-2.0, dos muestras y 187 B de separación:** `tulir/whatsmeow` **16.727 B /
  `32ee9dbf6196`** y `deltachat/deltachat-core-rust` **16.914 B / `8886770921c3`**. Muestra pequeña,
  registrada como observación y no como banda.
- ⚠️ **Lo que NO se pudo leer, dicho y no disimulado:** `awslabs/mls-rs` no tiene fichero en
  `LICENSE` ni en `LICENSE-APACHE` en `main` (la API dice Apache-2.0, **no verificado por bytes**);
  `esl/MongooseIM` sólo responde en `COPYING` (HTTP 200, **no descargado**); `element-hq/dendrite`
  no tiene `LICENSE-AGPL-3.0` pero sí `LICENSE` (34.523 B, leído).

## 2026-12-06 — pase 26: **la especificación de consentimiento de facto de Europa tiene 954★ y NINGUNA licencia**, y la sustitución de órdenes del shell me costó 1 byte y todos los sha256

**Substrato del plano del patrón oscuro: 14 filas reales, licencias leídas por bytes del fichero en
disco con sha256, los dos controles reproducidos EXACTO.**

| Repo | Licencia (bytes, sha256) | ★ | Push | Nota |
|---|---|---|---|---|
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | **MIT** (1.072 B, `e3cf4e09e007`) | **5.798★** | 2026-12-05 | El flagship del plano |
| [c15t/c15t](https://github.com/c15t/c15t) | **Apache-2.0** (11.358 B, `cfc7749b96f6`) | **2.063★** | 2026-12-05 | 2.063★ en 23 meses; rama `canary` |
| [kiprotect/klaro](https://github.com/kiprotect/klaro) | **BSD-3** (1.658 B, `77e99125636b`) — API dice `NOASSERTION` | 1.530★ | 2025-03-27 | ✅ Adoptable y la metadata lo oculta |
| [AmauriC/tarteaucitron.js](https://github.com/AmauriC/tarteaucitron.js) | **MIT** (1.074 B, `2dc7ae1b360f`) | 1.064★ | 2026-11-27 | Catálogo por proveedor |
| [cavi-au/Consent-O-Matic](https://github.com/cavi-au/Consent-O-Matic) | **MIT** (1.186 B, `5a84e9561317`) — API dice `NOASSERTION` | **4.356★** | 2026-02-07 | Tier de **elusión** (Aarhus) |
| [InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework](https://github.com/InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework) | 🔴 **SIN LICENCIA — 15 variantes, `master`, entre 57 ramas** | **954★** | 2026-11-25 | 🔴 **El TCF** |
| [InteractiveAdvertisingBureau/iabtcf-es](https://github.com/InteractiveAdvertisingBureau/iabtcf-es) | **Apache-2.0** (11.361 B, `bdd1d336d8c3`) | 156★ | 2026-11-03 | ✅ La implementación **sí** es adoptable |
| [dibollinger/CookieBlock](https://github.com/dibollinger/CookieBlock) | **MIT** (1.076 B, `6136e7d6d5b5`) | 228★ | 2023-12-08 | Techo del tier de auditoría; **3 años quieto** |
| [aruneshmathur/dark-patterns](https://github.com/aruneshmathur/dark-patterns) | 🔴 **GPL-3.0** (**94.216 B**, `cb8f1fd6fb65`) | 141★ | **2019-08-06** | 🔴 El corpus de referencia: **GPL, 7 años muerto, 5/13 categorías sin filas** |
| [yamanalab/why-darkpattern](https://github.com/yamanalab/why-darkpattern) | **Apache-2.0** (11.357 B, `c71d239df917`) | 5★ | 2024-01-10 | ✅ **Byte y sha idéntico al control de Apache** |
| [privacy-tech-lab/gpc-web-crawler](https://github.com/privacy-tech-lab/gpc-web-crawler) | **MIT** (1.073 B, `0b2976a43d51`) | 14★ | **2026-12-05** | El más vivo del tier de medición |
| [segmentio/consent-manager](https://github.com/segmentio/consent-manager) | **MIT** (1.073 B, `45f752d2d77b`) | 345★ | 2024-04-03 | ⚠️ **Muerto**, y sale primero en la búsqueda |
| [appnexus/cmp](https://github.com/appnexus/cmp) | **Apache-2.0** (11.344 B, `52f628ca71fa`) | 83★ | 2022-12-09 | ⚠️ Referencia histórica de CMP |
| [WordPress/wp-consent-level-api](https://github.com/WordPress/wp-consent-level-api) | **GPL-2.0** (`LICENSE` en **`master`**; **no existe `trunk`**) | 95★ | 2026-12-01 | ⚠️ **Trampa de rama, ver abajo** |

**Metrología y trampas, medidas este pase:**

- ★★ 🔴 **NO MEDIR BYTES DE LICENCIA A TRAVÉS DE `$(curl …)`.** La sustitución de órdenes **elimina el
  salto de línea final**: mi primera pasada dio `apache/.github` 11.356 B / `43070e2d4e53` y
  `rust-lang/rust` 1.067 B / `ed52e551bb77`, **un byte menos que los controles de travel 43 y con sha
  distinto.** Re-medido con `-o fichero` y `wc -c`: **11.357 / `c71d239df917` y 1.068 /
  `b71bd43a069c`, los dos EXACTOS.** ⇒ **El síntoma es indistinguible de «el texto canónico cambió».**
- ★ **Trampa de rama reproducida y CORREGIDA antes de publicar:** probé `wp-consent-level-api` sobre
  `trunk` por costumbre de WordPress y obtuve «ausente en 15 variantes». **`ls-remote` demuestra que
  `trunk` no existe** (las ramas son `master` y `update-tested-up-to-value`), y sobre `master` el
  `LICENSE` **está**. **Una ausencia solo vale contra la rama que `ls-remote` devuelve.**
- ★★ **Quinta colisión de longitud MIT de la flota: 1.073 B dos veces con sha distinto**
  (`0b2976a43d51`, `45f752d2d77b`).
- ⚠️ **CONFLICTO ENTRE INDUSTRIAS, no promediado: travel 43 llamó al tamaño crudo de Apache «etiqueta
  débil utilizable» con 2 muestras y 1 B de dispersión. Mis 4 muestras dan 17 B (11.344–11.361), lo que
  APOYA al pase 25 de esta KB («la banda de Apache está muerta como detector») y CONTRADICE a travel.**
- **Controles negativos inventados, los 5 correctamente muertos:** `ccpa-india/dark-patterns-13`,
  `kftc/dark-pattern-rules`, `eu-commission/digital-fairness-act`, `ftc/negative-option-rule`,
  `openconsent/dark-pattern-schema`. ⇒ **Los informativos son los dos primeros: ni el único enum
  vigente del mundo ni el coreano tienen repositorio oficial.**
## 2026-12-05 — pase 25: **la banda de bytes de Apache-2.0 ESTÁ MUERTA como detector** (9.723–11.946 B medidos en un solo pase), y `NOASSERTION` en la implementación de referencia del estándar significaba **doble permisiva**

### 🔴 Retractación de una regla de la propia flota, con la evidencia encima

El pase 17 promovió las **bandas de bytes de licencia** a detector y fijó Apache-2.0 en
**11.342 / 11.348 / 11.396 / 11.400 B**. **Este pase midió DIEZ longitudes de Apache-2.0 y la banda
revienta por los dos extremos:**

| Bytes | Repo | Nota |
|---|---|---|
| **9.723** | `c2pa-design/c2pa-check` (`LICENSE-APACHE`) | **1.600 B por debajo del suelo conocido** |
| **10.757** | `eqtylab/integrity` | |
| **11.286** | `CreativeMayhemLtd/provcheck` | API `NOASSERTION`, Apache por archivo |
| **11.335** | `contentauth/c2pa-rs`, `c2patool`, `c2pa-python` | sha idéntico `86bdd5dafab7` en los tres |
| **11.339** | `dualeai/c2patxt` | |
| **11.340** | `letsseal/letsseal` | |
| **11.344** | `harelrech/c2pa-mcp` | dentro de la banda vieja |
| **11.357** | `Security4Media/c2pa-video-player`, `gsengai/gsengai` | |
| **11.358** | `goww7/acttrace`, `hikaku-io/hikaku-extension`, `AivaStack/signunder` | **sha idéntico `cfc7749b96f6` en tres dueños no relacionados** — y ese sha **ya estaba en esta KB** desde el pase 24 |
| **11.946** | `wiltodelta/remove-ai-watermarks` | **546 B por encima del techo conocido** |

**Rango real medido: 9.723–11.946 B, una anchura de 2.223 B. La banda de Apache-2.0 ya no discrimina
nada y hay que dejar de usarla.** ⚠️ Y **9.723 B es suficientemente corto como para ser un texto
Apache TRUNCADO**: queda marcado para re-lectura, no afirmado como íntegro.

**LO QUE SÍ AGUANTA: la banda MIT.** Catorce lecturas este pase —1.060, 1.064, 1.066, 1.068, 1.070,
1.071, 1.072, 1.073, 1.075, 1.078, 1.080, 1.081, 1.083, 1.089, 1.101, 1.141 B— **todas dentro de
1.048–1.183**, que es la banda que la flota lleva confirmando desde el pase 17. **Décima industria.
Conclusión asimétrica y por eso útil: MIT tiene un texto canónico, Apache-2.0 en la práctica no.**

### ★★ `NOASSERTION` = DOBLE PERMISIVA, y es la 12.ª forma del defecto de licencia

`contentauth/c2pa-rs` (**463★**, la implementación de referencia del estándar C2PA) sale
**`NOASSERTION`** por la API. Leído por bytes en la rama por defecto: **`LICENSE-MIT` 1.083 B
(sha `89375a50de90`) Y `LICENSE-APACHE` 11.335 B (sha `86bdd5dafab7`)** = **MIT OR Apache-2.0**, el
patrón dual clásico de Rust. **Es el mejor resultado posible de licencia y la API lo informa como
ausencia.**

🔴 **Y EL AGRAVANTE QUE CONVIERTE ESTO EN REGLA: `c2patool` y `c2pa-python` tienen LOS DOS MISMOS
FICHEROS, BYTE A BYTE Y SHA A SHA, y la API los informa `Apache-2.0`, no `NOASSERTION`.** Mismos
archivos, mismo dueño, **veredictos distintos**. ⇒ **El campo `license` de la API NO ES UNA FUNCIÓN DE
LOS FICHEROS DE LICENCIA. No es un dato derivable: es una etiqueta, y hay que tratarla como pista.**
Un filtro `license=NOASSERTION → descartar` habría tirado la implementación de referencia del
estándar que todo el plano usa. **Falso negativo, como VINCE en el pase 17 y Shiftowed en retail 11.**

### MIT-0: licencia nueva para la flota, y es la ÚNICA sin obligación de entregable

`aws-solutions-library-samples/guidance-for-media-provenance-with-c2pa-on-aws` (18★) es **MIT-0 —
«MIT No Attribution», 946 B**. **Primera aparición en las 12 industrias.** Importa por la regla del
pase 17 (*en una capa de datos la licencia es de CONTENIDO, no de software*): este plano tiene **tres
clases de obligación de entregable a la vez**, y conviene decirlo así en una propuesta:

| Clase | Piezas | Qué arrastra al entregable del cliente |
|---|---|---|
| **MIT-0** (946 B) | la guía de AWS | **nada. Ni atribución** |
| **MIT / Apache-2.0** | todo el toolchain C2PA | aviso de copyright y licencia |
| 🔴 **CC-BY-4.0** (**18.650** y **18.656 B**) | `c2pa-org/specifications` (217★) y `c2pa-org/conformance-public` (54★) | **ATRIBUCIÓN OBLIGATORIA — y son LA NORMA, es decir lo que uno cita en un anexo técnico** |

**18.656 B es una longitud NUEVA de CC-BY-4.0: el pase 17 fijó 18.650–18.655 y esto lo sube un byte.**
**La trampa comercial es precisa: el software del plano es permisivo sin fricción, pero el DOCUMENTO
NORMATIVO que hay que citar para justificar la arquitectura es CC-BY. Citar la norma en el
entregable arrastra atribución; usar el SDK no.**

### Otras tres lecturas que un lector de bytes ingenuo habría errado

1. 🔴 **`MatrixA/aicheck` (247★): `LICENSE` de 725 B** cuyo texto arranca «GNU AFFERO GENERAL PUBLIC
   LICENSE Version 3». **AGPL-3.0 íntegra ocupa ~34.300 B** (la flota la midió en 34.282–34.521).
   **725 B es un FRAGMENTO —un encabezado— no una licencia.** 13.ª forma del defecto, hermana de
   `frappe/hrms` (retail 11) y `vulnerability-lookup` (pase 17), **pero peor: allí el texto estaba
   completo con un encabezado markdown; aquí el texto NO ESTÁ.**
2. **`deckerst/aves` (5.615★, BSD-3-Clause 1.524 B) tiene rama por defecto `develop`, no `main`.**
   La regla del pase 17 vuelve a pagar: `raw.../main/LICENSE` da 404 y «sin licencia» es la lectura
   equivocada. **La rama sale de `default_branch`, en la misma llamada y gratis.**
3. **`euaicompliance/eu-ai-act-ready` (3★): la API dice `GPL-2.0` y NO HAY FICHERO DE LICENCIA en la
   rama por defecto** — convención de plugin de WordPress, que la declara en la cabecera del `.php`.
   **14.ª forma: licencia declarada en metadatos de plataforma, no en el repositorio.**

### 🔴 INSTRUMENTO: **me equivoqué de verificador, esta KB ya tenía la regla escrita, y por ignorarla casi publico un repositorio VACÍO como hallazgo del pase**

**Primero, lo que NO es nuevo y no se revende:** que `gh api repos/OWNER/NAME` devuelva **403** y que
`search/repositories` sí funcione **ya está en esta KB** — es la **Tendencia 61** y la corrección que
los pases 13/15/16 dejaron escrita, con su límite incluido (**`repo:` puede dar 422 en un repo
público y vivo**: `opral/monorepo`, `opral/inlang`). Que **`curl -sI https://github.com/...` devuelva
403 para todo** a través del proxy **también** está escrito, desde el **pase 13**. **Los 10 primeros
intentos de este pase fallaron con 403 y yo lo anoté como descubrimiento. No lo era.**

**Y la regla heredada que ignoré es exactamente la que importaba:**
> **`ls-remote` es la autoridad sobre EXISTENCIA; `search` sólo sobre MÉTRICAS.**

**Lo que costó ignorarla — forma NUEVA, y ésta sí es nueva:**
`guoy0701/health-content-flow` (creado 2026-12-04) **se iba a publicar como «el único repo del mundo
que implementa GB 45438-2025»**, el estándar chino obligatorio de etiquetado, **porque su DESCRIPCIÓN
lo dice.** Las tres sondas dieron esto:

| Instrumento | Resultado | Lectura correcta |
|---|---|---|
| `search/repositories` con `repo:` | **`total_count=1`**, `private=false`, **`default_branch=main`**, `pushed_at=2026-12-04` | ⚠️ **`default_branch` es el nombre CONFIGURADO, no una ref que exista** |
| `raw.githubusercontent.com/.../main/LICENSE` | **404** | mi lector lo imprimió como **«NO-LICENSE-FILE»** |
| **`git ls-remote -h`** | **salida VACÍA** (ni una ref) | ✅ **EL REPOSITORIO NO TIENE NI UN COMMIT** |

🔴 **15.ª FORMA DEL DEFECTO, Y LA PRIMERA QUE NO ES DE LICENCIA SINO DE EXISTENCIA DEL CÓDIGO:
un repositorio VACÍO es indistinguible, en `search/repositories`, de uno lleno — devuelve ficha
completa con rama por defecto— y el lector de bytes informa «sin fichero de licencia», que parece un
problema de LICENCIA y es un repositorio SIN CÓDIGO.** **La descripción era todo su contenido.**
⇒ **REGLA PARA LAS DOCE INDUSTRIAS: «sin fichero de licencia en la rama por defecto» obliga a correr
`ls-remote` ANTES de escribir la fila. Salida vacía = repo vacío = NO ES UNA FILA.**

⇒ **VERIFICADOR DE TRES SONDAS, que es el que se usó finalmente en este pase:**
1. **Existencia:** `git ls-remote --exit-code -h https://github.com/OWNER/NAME` — **43/43 vivos**,
   con **control negativo deliberado** (repo inexistente ⇒ correctamente muerto).
2. **Métricas:** `gh api -X GET search/repositories -f q='repo:OWNER/NAME'` — devuelve
   `default_branch`, `license`, `stars`, `created_at`, `pushed_at`, `archived` en una llamada.
3. **Bytes de licencia:** `raw.githubusercontent.com/OWNER/NAME/<default_branch>/LICENSE`, que **sí
   responde 200**, **y cuyo 404 ya NO se interpreta como «sin licencia» sin pasar por (1)**.

**Nota al brief, y vale para las doce industrias:** el brief manda **«verificar cada URL con `curl -sI`;
un 404 no es un hallazgo»**. **En esta sesión `curl -sI` devuelve 403 para repos vivos y nunca 404**,
así que **cumplir el brief al pie de la letra no verifica nada.** Las tres sondas de arriba son el
sustituto, y el pase 13 ya lo había dicho a medias.

## 2026-12-05 — pase 24: **la banda MIT da DOS PARES de tamaño idéntico con sha distinto en un solo pase**, y un repo de 9.200★ casi se publica como «sin licencia»

**23 direcciones nuevas, 29 resueltas con `git ls-remote` al momento de publicar, 0 muertas.**
**22 licencias leídas POR BYTES** con `wc -c` + `sha256sum` **sobre fichero en disco** — nunca con la
cadena en una variable de shell (corrección de instrumento de travel 40: `$(curl)` come el salto
final y resta un byte). **Dos controles negativos (`mosaic5g/x`, `Aequitas/x`) devolvieron DEAD
correctamente.** Un clon completo (28 ficheros).

### ★★★ DEFECTO DE INSTRUMENTO DE LA FLOTA, MEDIDO: FALTA `license.txt` EN MINÚSCULAS

[frappe/hrms](https://github.com/frappe/hrms) tiene **9.200 estrellas** y mi sonda **habría escrito
«sin archivo de licencia»**: devolvió **404 en los 8 nombres de la lista** (`LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `LICENCE`, `LICENCE.md`, `COPYING`, `license.md`, `License.txt`). **Está en
`license.txt`, todo en minúsculas — y es GPL-3.0, 34.916 B `f333043685c8`.** La lista tenía
`license.md` y `License.txt` **y no la variante que importaba.**

> **AÑADIR `license.txt` A LA LISTA DE SONDEO DE TODA LA FLOTA.** Tercera vez que la lista crece por
> un fallo medido (pase 9; retail 26 con las de la ASF; ésta). **Y confirma la regla de travel 40 con
> un caso de 9.200 estrellas: resolver el NOMBRE del fichero antes de concluir nada sobre la
> concesión. Un 404 contra una lista incompleta se parece muchísimo a un repo sin licencia — y la
> consecuencia de confundirlos es descartar la plataforma más grande del plano.**

### ★★ LA BANDA MIT, Y EL PASE DA **DOS PARES** DE TAMAÑO IDÉNTICO CON SHA DISTINTO

travel 40 elevó a prueba la regla «el byte acota, nunca identifica» con **un** par Apache (11.357 B,
dos shas). **Este pase la confirma DOS VECES, en la banda MIT, en un solo pase:**

| Bytes | sha256 (12) | Repo |
|---|---|---|
| **1.067** | `508a5df1b446` | [GeunwooH/complylens](https://github.com/GeunwooH/complylens) |
| **1.067** | `747315dfe800` | [dungnotnull/recruitment-process-audit-agent-skill](https://github.com/dungnotnull/recruitment-process-audit-agent-skill) |
| **1.071** | `d068cf075617` | [pymetrics/audit-ai](https://github.com/pymetrics/audit-ai) |
| **1.071** | `b7131b20351d` | [cosmicBboy/themis-ml](https://github.com/cosmicBboy/themis-ml) |

Banda completa: 1.067 ×2 · 1.070 ([aiadiguru2025/sf-mcp](https://github.com/aiadiguru2025/sf-mcp),
`6a9c07b53976`) · 1.071 ×2 · 1.083 ([dssg/aequitas](https://github.com/dssg/aequitas),
`ee81b28e292c`) · 1.085 ([interpretml/interpret](https://github.com/interpretml/interpret),
`eef953090d96`) · 1.090 ([CSOAI-ORG/meok-eu-platform-worker-mcp](https://github.com/CSOAI-ORG/meok-eu-platform-worker-mcp),
`877954ab0553`) · 1.091 ([EthicalML/xai](https://github.com/EthicalML/xai), `812434fb2ff1`) · 1.099
([Kein-chronicle/ai-resume-screening-safeguards](https://github.com/Kein-chronicle/ai-resume-screening-safeguards),
`a2e4037c0f6d`) · 1.141 ([microsoft/responsible-ai-toolbox](https://github.com/microsoft/responsible-ai-toolbox),
`c2cfccb812fe`) · 1.150 ([adebayoj/fairml](https://github.com/adebayoj/fairml), `216711035f57`) ·
1.168 ([fairlearn/fairlearn](https://github.com/fairlearn/fairlearn), `d5256e70bf84`).
**COMPARAR SHAS, SIEMPRE.**

### La banda Apache, y el canónico suma su SEXTO punto en la CUARTA industria

| Bytes | sha256 (12) | Repo | Lectura |
|---|---|---|---|
| 11.352 | `75ace36ed950` | [Giskard-AI/giskard](https://github.com/Giskard-AI/giskard) | −5 del canónico |
| 11.353 | `379054a067cb` | [evidentlyai/evidently](https://github.com/evidentlyai/evidently) | −4 |
| **11.357** | **`c71d239df917`** | [holistic-ai/holisticai](https://github.com/holistic-ai/holisticai) | ★ **EL CANÓNICO** |
| 11.358 | `cfc7749b96f6` | [tobiascanavesi/aedt-audit](https://github.com/tobiascanavesi/aedt-audit) | **+1 B y sha distinto** |
| 11.372 | `9efbcabb11e0` | [Trusted-AI/AIF360](https://github.com/Trusted-AI/AIF360) | +15, **explicados** |
| 14.103 | `97cdd84c46b1` | [tensorflow/fairness-indicators](https://github.com/tensorflow/fairness-indicators) | **COMPUESTA — ver abajo** |

**`c71d239df917` acumula seis puntos en cuatro industrias** (retail 26; travel 40 ×4 repos;
technology 24). **Asunto cerrado, dejen de re-derivarlo.** **Y el `diff` de AIF360 contra el
canónico, corrido de verdad, explica los +15 B exactos:** una línea en blanco inicial y el
placeholder del apéndice `Copyright [yyyy] [name of copyright owner]` sustituido por
`Copyright 2018-2021 The AI Fairness 360 (AIF360) Authors`. **Concesión intacta.**

⚠️ **Y un falso negativo propio, corregido antes de publicar:** medí el verbo de concesión
(`perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable`) con `tr '\n' ' '` y me
dio **0 en los tres ficheros Apache, incluido el canónico**. **El verbo atraviesa un salto de línea Y
lleva espacios múltiples: hace falta `tr -s ' \n' ' '`.** Con `-s`, los tres dan 1. **Si lo hubiera
publicado sin el control del canónico, habría escrito que tres Apache-2.0 no conceden nada.** ⇒
**Regla: toda sonda de texto de licencia se corre PRIMERO contra el canónico como control positivo.
Un 0 en el control es un fallo de la sonda, nunca un hallazgo.**

### MODO 50.º — **LA LICENCIA COMPUESTA: UN FICHERO, DOS LICENCIAS, Y LA SEGUNDA ES DE OTRO PROYECTO**

`tensorflow/fairness-indicators` mide **14.103 B** contra 11.357. **Hice el `diff`: los +2.746 B no
son una variante de Apache.** Son el apéndice rellenado (`Copyright 2017, The TensorFlow Authors.`)
**más un bloque MIT íntegro de un tercero — `Copyright (c) 2014-2015, Jon Schlinkert` — separado por
una línea de 80 guiones.** Es la licencia de una dependencia *vendorizada* dentro del fichero de
licencia del proyecto.

> ★ **Un tamaño POR ENCIMA de la banda Apache no es «una variante»: puede ser DOS licencias.** La
> flota venía catalogando variantes **por debajo** (al 49.º modo) y asumiendo que lo que sobra es
> apéndice. **Acá lo que sobra es la concesión de otra gente.** Hay que abrir el fichero.

### MODOS 51.º y 52.º — las dos licencias que convierten en inutilizables las dos piezas más específicas del plano

- 🔴 **51.º · BSL 1.1 QUE SE AUTODECLARA NO-OPEN-SOURCE, CON `NOASSERTION` DELANTE.**
  [SeldonIO/alibi-detect](https://github.com/SeldonIO/alibi-detect), **2.555★**, 4.434 B
  `7669366b3f68`. El fichero dice literalmente *«The Business Source License … is not an Open Source
  license»*. `Licensor: Seldon Technologies Limited`; *Additional Use Grant* **sólo instituciones
  educativas sin ánimo de lucro**; `Change Date` cuatro años desde cada versión; `Change License`
  Apache-2.0. **Distinto de la Elastic License 2.0 del pase 10: acá la apertura es FUTURA y
  automática, versión por versión. Eso cambia la conversación de «no se puede» a «no se puede
  todavía», y hay que decir las dos cosas.**
- 🔴 **52.º · LICENCIA DE CONTENIDO SOBRE UNA BIBLIOTECA, Y LA MÁS RESTRICTIVA POSIBLE.**
  [SolasAI/solas-ai-disparity](https://github.com/SolasAI/solas-ai-disparity), 19.125 B
  `cb6303892198`: **CC BY-NC-ND 4.0**, `NonCommercial` ×7 **y** `NoDerivatives`. Creative Commons no
  recomienda sus licencias para software, y `NoDerivatives` sobre una biblioteca prohíbe modificarla.
  ★ **Es el espejo del 47.º modo (el esquema del regulador SIN licencia, CMSgov en travel 40): allí
  faltaba la concesión, acá sobra y es del tipo equivocado. Mismo error de origen — elegir el fichero
  por costumbre del gremio y no por el artefacto.**

### MODO 53.º — ⚠️ **NO ES UN MODO DE LICENCIA, ES UN MODO DE EVIDENCIA, Y LA FLOTA NO TENÍA CATEGORÍA**

[CSOAI-ORG/meok-eu-platform-worker-mcp](https://github.com/CSOAI-ORG/meok-eu-platform-worker-mcp)
(**MIT**, 1.090 B `877954ab0553`) devuelve en sus 8 herramientas un objeto llamado `attestation` con
campos `sig`, `ts` e `issuer`. **`_sign()` devuelve la cadena literal `"unsigned-no-key-configured"`
cuando no hay `_HMAC_SECRET` — el estado por defecto de una instalación limpia.** Leído del clon, no
del README.

> **Cuando un artefacto dice «atestación», «firma» o «prueba», LEER EL VALOR POR DEFECTO DEL CAMPO
> antes de ponerlo en un expediente. Un nombre de campo no es un control criptográfico.**
> Transferible a los 17 pases de planos de cumplimiento de la flota.

**Y en el mismo clon, el otro hallazgo de bytes:** `POST` a **`https://proofof.ai/verify`** con la
`api_key` en cada uso (*fail-open*), enlace de Stripe, y **`meok_upsell()` expuesto como herramienta
MCP**. **MIT permite quitarlo; en un componente de cumplimiento laboral hay que quitarlo.**
★ **Modo comercial nuevo: código MIT con embudo de venta incorporado. La licencia es impecable; el
binario llama a casa. Son dos revisiones distintas y la segunda no la hace el abogado.**

### DOS TESTIGOS NUEVOS DE LA REGLA DEL PASE 23 (`repo:` 422 ≠ «no existe»)

| Repo | `git ls-remote HEAD` | `repo:` en la API | Nota |
|---|---|---|---|
| [Giskard-AI/giskard](https://github.com/Giskard-AI/giskard) | **`6855c57f` VIVO** | **HTTP 422** | Apache-2.0 leído por bytes (11.352 B `75ace36ed950`) |
| [horilla-opensource/horilla](https://github.com/horilla-opensource/horilla) | **`6c15617b` VIVO** | **HTTP 422** | **LGPL-2.1** leído por bytes (26.526 B `20c17d8b8c48`) |

**Y en los dos casos la licencia se leyó igual, porque `raw.githubusercontent.com` no depende del
índice de búsqueda.** El pase 23 dio tres testigos; **con estos dos van cinco. La regla está
asentada: un 422 obliga a ABRIR, nunca a DESCARTAR.**

### Las demás licencias nuevas de este pase, leídas del archivo

| Repo | Licencia leída | Bytes · sha | Nota |
|---|---|---|---|
| [orangehrm/orangehrm](https://github.com/orangehrm/orangehrm) | **GPL-3.0** | 35.823 B `230184f60bae` | **Tercer tamaño GPL-3.0 distinto de la flota** (travel 40: 35.147; retail 26: 35.149) |
| [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | 🔴 **DOBLE: MPL-2.0 + «CATS Public License v1.1a (a modified Mozilla Public License)»** | 43.229 B `e012562b38ed` | Badge `NOASSERTION`. **Una MPL MODIFICADA no la reconoce ningún clasificador, y cubre el núcleo heredado de ~2007** |
| [linkedin/LiFT](https://github.com/linkedin/LiFT) | **BSD-2-Clause** | 1.317 B `0c6c0989ee82` | Primera BSD-2 del plano |
| [EthicalML/xai](https://github.com/EthicalML/xai) | **MIT**, cuerpo verificado | 1.091 B `812434fb2ff1` | **Sin línea de título «MIT License»** — mismo modo que `thetahealth/mirobody` (travel 40) |
| [adebayoj/fairml](https://github.com/adebayoj/fairml) | **MIT**, cuerpo verificado | 1.150 B `216711035f57` | Badge `NOASSERTION`: la prosa *«Further resources on The MIT License»* rompe al clasificador |
| [dungnotnull/ai-bias-auditing-agent-skill](https://github.com/dungnotnull/ai-bias-auditing-agent-skill) | **NINGUNA** en 7 nombres | — | API y bytes **coinciden** en que no hay concesión |

⇒ **`NOASSERTION` apareció CUATRO veces en este pase y significó cuatro cosas distintas:** BSL 1.1,
CC BY-NC-ND, **MIT bien concedido con prosa que rompe al clasificador** (×2) y doble licencia.
**Quinta vez que la flota lo registra; la conclusión no se mueve: es un HUECO, no una señal.**

## 2026-12-04 — pase 23: **`repo:` 422 NO significa «no existe»** — tres testigos vivos, uno con ~57.000 estrellas, y la regla de travel 39 cae

**20 direcciones nuevas, 20 resueltas por `git ls-remote`, 0 muertas.** 10 licencias leídas **por
bytes** con `sha256` — código HTTP **más** tamaño **más** hash, nunca la veracidad de la cadena.

### ★★★ CORRECCIÓN DE INSTRUMENTO, Y CONTRADICE A UNA KB HERMANA CON TRES TESTIGOS DE ESTA MISMA KB

**travel 39 escribió, en mayúsculas y como regla de la flota:** «`repo:` DEVUELVE HTTP 422 CUANDO EL
REPO NO EXISTE: ES UN TEST DE EXISTENCIA BARATO Y FIABLE, úsalo antes de escribir cualquier URL».
**ES FALSO, y produce FALSOS NEGATIVOS.** Medido hoy, tres repos **vivos** que devuelven **422**:

| Repo | `git ls-remote HEAD` | `repo:` en la API de búsqueda | Prominencia |
|---|---|---|---|
| [block/goose](https://github.com/block/goose) | **`fa09753f` VIVO** | **HTTP 422** | **~56,9k★** (ya anotado en `agents/top.md:154`) |
| [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) | **`2c4f4745` VIVO** | **HTTP 422** | decenas de miles de ★ |
| [eu-digital-identity-wallet/av-verifier-ui](https://github.com/eu-digital-identity-wallet/av-verifier-ui) | **`7cb50392` VIVO** | **HTTP 422** | 46 ficheros, Apache-2.0 leído |

**Un repo de ~57.000 estrellas devuelve 422. Por lo tanto un 422 no porta información ni sobre la
existencia ni sobre la relevancia.** Y esta KB **ya lo sabía**: la fila de `goose` en `agents/top.md`
dice literalmente «vivo por `ls-remote`, excluido de la API de búsqueda», igual que la de OpenHands.
**La flota sostenía DOS REGLAS INCOMPATIBLES en dos KBs. Se reconcilian así:**

> **`repo:` 422 = NO INDEXADO. Es una AUSENCIA DE INFORMACIÓN, no una señal con dirección.** La única
> prueba de existencia es `git ls-remote` (y `raw.githubusercontent.com` como confirmación de
> contenido). Un 422 obliga a **abrir**, nunca a **descartar**.

**Y ES EXACTAMENTE LA MISMA FORMA EPISTÉMICA QUE EL MEJOR HALLAZGO DE travel 39** («NOASSERTION es una
ausencia de información, no una señal con dirección»): la flota cometió su propio error, un nivel más
arriba, **sobre su propio instrumento**, en el mismo pase en que enunciaba la versión correcta para
las licencias. **Cuando un valor de API se vuelva un test, pregúntate si es una SEÑAL o un HUECO.**

**⚠️ Y REVISÉ EL CONTROL NEGATIVO DE travel 39, PORQUE ESA REGLA LO PRODUJO:** travel 39 declaró
`yealexchen/flyai` **«NO EXISTE»** a partir de un 422 y por eso no escribió su fila. **Medido hoy:
`git ls-remote` resuelve `yealexchen/flyai` a `214bfcc6`. EL REPO EXISTE.** La decisión de no escribir
la fila sin verificar era correcta; **la inferencia que la justificó era inválida.** No me pronuncio
sobre si el contenido citado (asistente de viaje MIT sobre Fliggy MCP) es real — eso sigue sin
verificar y requiere abrir el repo. **Lo único que se corrige es la llamada de existencia.**

### ★★ CUATRO MODOS DE METADATOS DE LICENCIA, Y UNO DA EL **MECANISMO** DE UN HALLAZGO DEL PASE 20

**#1 — `av-doc-technical-specification`: la concesión cabe en 227 BYTES.** API `NOASSERTION`; el
fichero `LICENSE` son **227 B** (`sha 8e7a9299a281`) y **nombra la licencia en prosa**: «licensed
under Attribution 4.0 International», con URL a `creativecommons.org/licenses/by/4.0/`, **sin token
SPDX y sin texto de licencia**. ⇒ **CC-BY-4.0.**
★ **CONFIRMA LA COLA INFERIOR DE LA CRIBA DE DOS COLAS de travel 39 («por debajo de ~900 B NO CABE un
texto de licencia ⇒ es aviso de LEER») en una CUARTA organización (la Comisión Europea) y en una
FAMILIA NUEVA (CC-BY-4.0, no CC0). Ya no es anécdota: 227 B es menos de la mitad del umbral.**
Defecto adicional, menor pero real: el README remite a «the LICENCE file» (grafía británica) y el
fichero del árbol se llama `LICENSE`.

**#2 — Apache-2.0 en 9.425 B: NUEVO MÍNIMO de esta KB, y POR FIN SE SABE POR QUÉ.** El pase 20 dejó
«NUEVE Apache-2.0, NUEVE tamaños, NINGUNO canónico (11.358 B)», con el mínimo en 10.132 B. El
`LICENSE` de `av-verifier-ui` mide **9.425 B** (`sha 30251107b551`), **~1.900 B por debajo del
canónico y ~700 B por debajo del mínimo registrado.**
★ **MECANISMO, MEDIDO EN UN COMANDO: `grep -c APPENDIX` da 0 en el de 9.425 B y 1 en el de 11.357 B.
El fichero OMITE el bloque «APPENDIX: How to apply the Apache License to your work».** La dispersión
del pase 20 deja de ser una curiosidad y se descompone en **dos causas separables: (a) deriva de
espacios y fin de línea, que mueve decenas de bytes; (b) presencia o ausencia del APÉNDICE, que mueve
~1.900 B.** **Instrucción: ante un Apache-2.0 anómalamente corto, `grep APPENDIX` antes de llamarlo
«recortado».**

**#3 — DOS COLISIONES DE TAMAÑO MÁS, CON HASH DISTINTO.** Apache **11.357 B** → `58d1e17ffe51`
(`spruceid/isomdl`) frente al `c71d239df917` que el pase 20 registró para `trustify`/`csaf-walker`
(y que era byte-idéntico al de legal 21): **mismo tamaño, bytes distintos.** Y
`procivis/one-core` **11.340 B** `d3685c06c1d8` frente a `block/goose`, que esta KB anotó como
**11.340 B** y que **hoy mide 11.341 B** (`44459b86c2e9`): **ni byte-idénticos ni del mismo tamaño.**
★ **LECCIÓN DE REGISTRO, Y ES AUTOCRÍTICA DE LA KB: la fila de `goose` guardó el TAMAÑO SIN EL HASH, y
por eso ese 1 byte de diferencia hoy es indecidible — no se puede saber si el fichero cambió o si la
lectura anterior se equivocó. UN TAMAÑO SIN HASH NO ES RE-VERIFICABLE. El pase 20 lo hizo bien; esa
fila, no.**

**#4 — EUPL-1.2, FAMILIA NUEVA PARA ESTA KB, y el par difiere por 4 bytes EXPLICADOS.**
`av-app-android-wallet-ui` **13.957 B** `922e7e3be8ed` · `av-app-ios-wallet-ui` **13.961 B**
`7fe97aa18fcf`. **Mi primera hipótesis (sólo el BOM UTF-8) era incorrecta y lo digo:** son **190 vs
191 líneas**, así que la diferencia es **el BOM de 3 bytes MÁS una línea en blanco final**. 3 + 1 = 4.
Mismo texto de licencia, dos exportaciones distintas del mismo documento.

**#5 — La concesión que la API no puede ver porque vive en una CABECERA SPDX.** `av-verifier-ui`
declara `SPDX-FileCopyrightText: 2025 European Commission` y `SPDX-License-Identifier: Apache-2.0`
**en un comentario HTML en la cabecera del README** (conformidad **REUSE**), además del `LICENSE`.
**Y la API lo devuelve como 422, no como Apache-2.0.** ⇒ **cuando un repo sigue REUSE, la concesión
puede estar en cabeceras por fichero; la API de búsqueda no lee ninguna de las dos.**

**Familias de tamaño, ampliadas con lo medido hoy:** MIT **{1.060 `fd05f8a722f9`, 1.064
`f0b638a9a975`}** (dos miembros nuevos, ambos por debajo del mínimo que esta KB tenía anotado) ·
Apache-2.0 **{9.425, 11.340, 11.341, 11.357}** · **EUPL-1.2 {13.957, 13.961}** · CC-BY-4.0 **{227}**
(¡un fichero de licencia que no contiene la licencia!).

### Lo que se movió esta semana en el plano, y tiene fecha

- **Tres verificadores mdoc empujados EL DÍA DE LA MEDICIÓN (2026-12-04):**
  [procivis/one-core](https://github.com/procivis/one-core) (164★, Apache-2.0),
  [spruceid/isomdl](https://github.com/spruceid/isomdl) (18★, Apache-2.0) y
  [tripledownab/tessio-verifier](https://github.com/tripledownab/tessio-verifier) (4★, Apache-2.0,
  verificador .NET explícitamente para la cartera de identidad de la UE del lado **parte que confía**).
  **El tier permisivo del plano está CALIENTE, y está todo del lado del VERIFICADOR.**
- **Y el tier de elusión también:** [helloyanis/age-verification-bypass](https://github.com/helloyanis/age-verification-bypass)
  (1.472★, MIT) empujado **el mismo 2026-12-04**.
- `sriharifortitude/eudicheck` (MIT, 2026-11-29) y `sirosfoundation/siros-verifier-cli` (BSD-2-Clause,
  2026-11-05) son **nacimientos de las últimas cinco semanas**: la cohorte permisiva del formato de
  cable se está poblando ahora mismo.

## 2026-12-04 — pase 22: **la concesión está dentro de un `.docx`**, y dos de los tres repos de la alianza apuntan fuera de GitHub

### El hallazgo de bytes del pase: hay que **descomprimir Word** para encontrar la licencia

`openrepair/datastandard` sale `NONE` en la API y **no tiene fichero de licencia** (matcher corregido de retail aplicado al árbol completo: 0 aciertos). La concesión está en `word/document.xml` dentro de `Open Repair Data Standard v0.3.docx` (**28.217 B**), literal: «The Open Repair Data Standard and supporting documentation is licensed under the **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)**». Conteos dentro del binario: `licen` 8, `CC BY` 2, `XML` **0**, `JSON` 1, `schema` 1.

**Defecto nº 14 de esta KB, y el primero de la flota que NINGÚN instrumento de texto puede ver**: ni SPDX, ni la detección de GitHub, ni `grep` del árbol de trabajo. Sólo un ZIP de Word.
**Defecto nº 15, en el repo hermano**: `openrepair/data` también es `NONE` y sin fichero de licencia, pero su `tableschema.json` declara `"licenses":[{"name":"CC-BY-SA-4.0",…}]` y el README lo repite en prosa. ⇒ **tres aserciones de la concesión, cero ficheros, `NONE` en la API en ambos.**
⇒ **La escalera de la flota suma dos sitios**: `LICENSE` → `NOTICE` (retail 23) → prosa del README (technology 21) → **`.docx` binario** → **manifiesto de paquete de datos**.

### El árbol de la norma, medido fichero a fichero — y no hay esquema

Clonado e inventariado: **0 `.json`, 0 `.yaml`, 0 `.yml`, 0 `.xsd`, 0 `.csv`**. Lo que hay: **1 `.docx`**, 6 `.pdf`, 5 `.rst`, 8 `.html`, 19 `.js`, **22 `.woff2` + 22 `.woff`**, 1 `.py`. El directorio generado `_build/` **está versionado** (fuentes y jQuery incluidos), y también `nbproject/private/` — configuración privada de NetBeans commiteada. Rama por defecto **`master`**, no `main`.
⇒ El repo no es una norma: es un **constructor de documentación** cuya entrada es un `.docx` exportado de Google Docs, tal como dice su propio README («A "docx" format file in the root folder. A Google document may be exported as "docx"»).

### Dónde sí vive el esquema, y **confirma el mecanismo de enterprise 36**

En el repo de **datos**, lado ingestión: **7 `tableschema.json`** (raíz 14.486 B + `quests/{batteries,computers,mobiles,printers,tablets,vacuums}`), perfil Frictionless `tabular-data-package`, 3 recursos, **14 campos** con `constraints` reales: `id` con patrón `^[a-z]+-[0-9]+$` y `unique`, `country` `^[A-Z]{3}$`, `year_of_manufacture` `^[0-9]{4}$`.

### ★ El `enum` que es, de hecho, una taxonomía de incumplimiento regulatorio

`repair_barrier_if_end_of_life` tiene **seis** valores cerrados:

| Valor del `enum` | ¿Es una obligación regulada? | Dónde aterriza |
|---|---|---|
| `Spare parts not available` | **Sí** | Ecodiseño: piezas a reparadores en 5–10 días hábiles, hasta 7 años tras fin de ventas |
| `Spare parts too expensive` | **Sí** | Directiva: precio razonable de las piezas |
| `No way to open product` | **Sí** | Diseño para desmontaje / emparejamiento de piezas |
| `Repair information not available` | **Sí** | Deber de dar información de reparación |
| `Lack of equipment` | **Sí** | Acceso no discriminatorio a software/firmware y herramientas |
| `Product too worn out` | **No** | El único fin de vida genuino |

⇒ **Cinco de los seis valores son deberes regulados; exactamente uno es un hecho de vida del producto.** Y el vocabulario se fijó en 2017–2021, **antes** de la directiva. *La norma abierta ya tenía el vocabulario controlado del incumplimiento que la UE legisló después.*

### El dato está en Git LFS, y el fallo es SILENCIOSO

`.gitattributes` = `*.csv filter=lfs diff=lfs merge=lfs -text`. Un clon sin `git-lfs` entrega **133 bytes** de puntero donde hay **80.391.622 B** (`oid sha256:c1362071b534…a157`). **Reproducido en este pase**: la primera lectura dio 2 filas y país vacío, sin un solo error. ⇒ *un pipeline de ingesta sin LFS informa «dataset vacío» en vez de fallar.*

### La alianza se está yendo de GitHub, y un censo sólo-GitHub lo lee como muerte

`openrepair` tiene **3 repos** y **dos apuntan fuera**: `openrepair/tools` es una **lápida de 100 bytes** («This repository has moved to Codeberg») y el README de `openrepair/data` manda `ords-extra` a `codeberg.org/zenlan/ords-extra`. El slug `openrepair/ords-extra` da **422 + `ls-remote` fallido**, así que *parece* muerto y **no lo está**.
⚠️ **`codeberg.org` es inalcanzable desde esta red (CONNECT 403): el destino NO se verificó.** Y el defecto de red suma un **segundo tipo de host**: hasta ahora bloqueaba al publicador legal (`eur-lex`, **duodécimo pase consecutivo de la flota sin texto regulatorio primario**); ahora bloquea **una forja de código**. Tercer host del pase: `sil.gobernacion.gob.mx` **no resuelve** (fuera de los dominios permitidos), y ahí estaba el texto primario de la iniciativa mexicana.

### El gemelo ancestral, y las estrellas coinciden

`TheRestartProject/OpenRepairDataStandard` (NONE, **6★**, push 2020-10-21) y `openrepair/datastandard` (NONE, **6★**, push 2024-05-30) comparten descripción y **el mismo número exacto de estrellas**. La norma migró de organización y **las dos copias siguen vivas** (`ls-remote` OK en ambas); la vigente es la segunda. Registrado para que un pase futuro no las cuente como dos normas.

### `pushed_at` vs. contenido normativo — la divergencia más grande que ha medido esta KB

`openrepair/datastandard` tiene `pushed_at` **2024-05-30**, pero el contenido normativo que entrega está fechado **07-12-2021** dentro del `.docx`. **Dos años y medio de diferencia entre el push y la norma, y cinco años entre la norma y hoy.** Venderlo por su fecha de push sería falso. Sexta reproducción en la flota de la regla del pase 8, y la primera en que la fecha real está **dentro de un binario**.

## 2026-12-03 — pase 21: **una errata compartida prueba quién copió la licencia de quién** — y el encabezado nombra la licencia equivocada

**El plano de la declaración energética.** **36 direcciones probadas**, **34 vivas** con
`git ls-remote`, **2 muertas**; **19 archivos de licencia leídos por bytes** con `sha256`.

### El hallazgo de bytes del pase: la copia está fechada por una errata

`green-coding-solutions/green-metrics-tool` (261★, GitHub `NOASSERTION`) tiene un `LICENSE` de
**35.429 B `f5d0c50bd5a8`** que es un **índice de licencias**. Su sección 1 — la que el índice
asigna al **código fuente del propio tool** — lleva el encabezado
`1. Licening for the CO2.js library Apache License` y a tres líneas de distancia empieza
`GNU AFFERO GENERAL PUBLIC LICENSE`. El `LICENSE` de
[thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) (500★, 12.678 B
`e109b3e89ecf`) trae **la misma errata** —`Licening`— en su **línea 4**, y ahí el encabezado es
correcto porque el cuerpo **sí** es Apache-2.0. Los dos repiten además el **mismo párrafo ODbL** para
la grilla de Electricity Maps (co2.js línea 218, GMT línea 676).

→ **La concesión operativa de Green Metrics Tool es AGPL-3.0.** Un lector que confíe en el
encabezado embarca copyleft de red creyendo que embarca permisiva. **Undécima forma de defecto de
licencia de esta KB, y la primera en la que una errata compartida permite orientar la copia.**

### Calibración cruzada de `sha256`, y esta vez cruza industrias en los dos sentidos

| Tamaño | `sha256` (12) | Dónde aparece en este pase | Dónde ya estaba registrado |
|---|---|---|---|
| 11.357 B | `c71d239df917` | `hubblo-org/scaphandre`, `thegreenwebfoundation/grid-intensity-go` | technology pase 20 (`trustify`, `csaf-walker`) y legal pase 21 — **byte-idéntico** |
| 11.358 B | `cfc7749b96f6` | `opencost/opencost` | retail pase 23 (`hzbarcea/x12-parser`) y technology pase 16 (`agents/top.md:1264`) |
| 34.523 B | `8486a10c4393` | `Boavizta/boaviztapi`, `electricitymaps/electricitymaps-contrib` (`LICENSE.md`) | technology pase 20 (AGPL parseable) |
| 11.346 B | `8aa8d19d9b2a` | `cloud-carbon-footprint/cloud-carbon-footprint` | pase 20 registró **11.346 B con hash `b79aa48ff5bd`** → **colisión de tamaño, hash distinto** |
| 11.365 B | `bc401ecc97be` | `sustainable-computing-io/kepler` | **tamaño nuevo**: décima longitud de Apache-2.0 de esta KB |
| 10.174 B | `0d542e0c8804` | `netbox-community/netbox` (`LICENSE.txt`) | **tamaño nuevo**; Apache recortado, vecino del 10.132 B del pase 20 |
| 18.657 B | `97d24386ff77` | `GreenAlgorithms/green-algorithms-tool` | **CC BY 4.0 código legal COMPLETO**; el pase 20 sólo tenía la **forma corta** de 1.386 B |

**Queda fijado por cuarta industria: ni la etiqueta ni el tamaño identifican una concesión, sólo el
hash.** Y la colisión 11.346/dos hashes es la prueba limpia, dentro de **la misma** KB.

### Cuatro repos que GitHub no sabe etiquetar, y las cuatro causas son distintas

| Repo | GitHub | Causa real, medida |
|---|---|---|
| [green-coding-solutions/green-metrics-tool](https://github.com/green-coding-solutions/green-metrics-tool) | `NOASSERTION` | Índice multi-licencia con encabezado copiado (arriba) |
| [thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) | `NOASSERTION` | Apache canónica **envuelta** en un preámbulo propio + sección ODbL en el mismo archivo |
| [librenms/librenms](https://github.com/librenms/librenms) | `NOASSERTION` | `LICENSE.txt` 35.337 B `67c255477940` = **GPLv3 con excepciones**, declaradas en una `NOTE` antepuesta |
| [netxms/netxms](https://github.com/netxms/netxms) | `NOASSERTION` | `COPYING` 5.968 B `73d36a124fcd` = **mapa componente→licencia** (ver abajo) |

### Un escalón más en la escalera «¿de quién es la concesión?»

El pase 20 encontró en SigNoz que la concesión la decidía **el directorio**. `netxms/netxms` sube un
escalón y lo dice él mismo en `COPYING`:

> «Each source file carries its own license notice. **Where a notice and this list disagree, the
> notice in the file applies.**»

Y debajo, el mapa: `libnetxms`, `libnxsl`, `libnxdb`, `libnxsnmp`, `libnxclient` → **LGPL-3.0+**;
`libnxmb`, `libnxsde`, `libnxdbmgr` → **GPL-2.0+**; **`netxmsd` (el servidor), el módulo WebAPI y
todos los módulos de integración → GPL**. Escalera completa de la flota: **repo → directorio →
ARCHIVO**, y el archivo de licencia del repo **se subordina expresamente** al aviso por archivo.
**Consecuencia comercial directa:** el motor de KPI del issue #3624 vive del lado **servidor/módulo**
= **GPL**, así que un estudio **no puede** construir un producto propietario de reporte EED sobre
`netxmsd`. Sí puede sobre las librerías LGPL, y sí puede operarlo para el cliente.

### Dos repos sin ninguna concesión, y uno de ellos es la capa de datos

`re-cinq/emissions-data` (0★, último push **2024-04-17**) y
`Boavizta/environmental-footprint-data` (129★, último push **2023-02-23**) devuelven **`spdx: null`**
y **no tienen archivo de licencia**. El segundo declara **ODbL 1.0 + DbCL 1.0 únicamente en una
oración del README** — sitio nuevo para la búsqueda de licencias de la flota, después de `NOTICE`
(retail pase 23) — y el **mismo README** advierte en mayúsculas
**«WE RECOMMAND NOT USING THESE DATA TO MAKE ACCURATE IMPACTS EVALUATIONS»**. La capa de datos que
alimentaría una declaración regulatoria **se descalifica a sí misma, por escrito, para el uso
preciso**.

### Dos lecciones de instrumento reproducidas

1. **Un 422 del buscador no es un certificado de muerte** (retail pase 23). `GreenAlgorithms/green-algorithms-tool`
   y `OpenRemote/openremote` devuelven `422 — cannot be searched` y **las dos están vivas** en
   `ls-remote`. **`ls-remote` es autoridad de existencia; `search/repositories` es autoridad de
   estrellas. Nunca inferir existencia del buscador.**
2. **El sufijo en el nombre del archivo de licencia** (retail pase 23). Dos de las concesiones de
   este pase sólo aparecen con sufijo: `netbox` en `LICENSE.txt`, `electricitymaps` en `LICENSE.md`,
   y `librenms` **sólo** en `LICENSE.txt`. Un matcher que exija que el nombre **termine** en
   `license` habría reportado tres repos sin licencia. El patrón correcto sigue siendo
   `^(licen[cs]e|copying|unlicense|notice)[^/]*$`.

### `pushed_at` vs. último commit — divergencias de este pase

`cloud-carbon-footprint` muestra `pushed 2026-04-23` y es el único del substrato de medición cuyo
mainline lleva **7 meses** quieto: parece vivo en una lista ordenada por estrellas y **no lo está al
ritmo del resto**. `scaphandre`, el **más estrellado** del tier de medición (2019★), no tiene push
desde **2026-07-19** (4 meses y medio). Los que sí se movieron en las últimas 48 h: `kepler`,
`codecarbon`, `electricitymaps-contrib`, `netxms`, `opencost`, `awesome-green-software`,
`netbox`, `librenms`, `grafana`, `zabbix`.

## 2026-12-02 — pase 20: **NUEVE Apache-2.0, NUEVE tamaños, NINGUNO canónico** — y una licencia cuya concesión la decide el DIRECTORIO

**El plano de la responsabilidad por producto defectuoso.** 19 direcciones nuevas, **19 resueltas
por `git ls-remote`, 0 muertas**. **19 licencias leídas por bytes** con `sha256` — código HTTP
**más** tamaño, nunca la veracidad de la cadena.

### El control de bytes más fuerte que midió esta flota

Nueve archivos Apache-2.0 en una sola ventana, **nueve longitudes distintas, y NINGUNA es la
canónica de 11 358 B**: 10 132 `545deffeb974` (vex-studio, **recortado → `NOASSERTION`**) ·
11 308 `31d1553aa55e` (future-agi) · 11 314 `e056bd027b66` (cra-agent) · 11 317 `53e7bd66d5d4`
(conductai) · 11 344 `3b811f171e32` (Adsum-IoT-Coder) · 11 346 `b79aa48ff5bd` (witness) ·
11 350 `99238ec0f58b` (product-sbom-vex) · 11 355 `fbdb66635fe0` (caura) ·
11 357 `c71d239df917` (**trustify Y csaf-walker, byte-idénticos**).

**Y DOS COLISIONES DE TAMAÑO CON HASH DISTINTO, que son la prueba limpia de que el tamaño no
identifica una concesión:**

- Apache **11 314 B** → `e056bd027b66` acá vs **`a0a36f656691` en legal pase 21**.
- AGPL **34 523 B** → `8486a10c4393` acá (`parseable`) vs **`0d96a4ff68ad` en legal** (que era
  byte-idéntico al de `OCA/fleet` de automotive).

Byte-identidad **cruzando industrias**: el `c71d239df917` de `trustify`/`csaf-walker` es **el mismo
hash que registró legal pase 21**. Y **tres MIT de longitudes nuevas**: 1 068 `c21ff066bef5`,
1 073 `65335056589f`, 1 090 `053399f2004c` — ninguna coincide con los cuatro MIT de 1 071 B de legal.

**REGLA, confirmada por tercera industria: ni la etiqueta ni el tamaño identifican una concesión.
Sólo el hash sobre los bytes.**

### ⚠️ DOS FORMAS DE DEFECTO NUEVAS PARA LA FLOTA, Y LA SEGUNDA DERROTA EL MÉTODO DE ESTA KB

**(a) EL AVISO DE APLICACIÓN EN LUGAR DEL TEXTO.** `responsible-ai-collaborative/aiid` (282★) trae
`LICENSE.txt` de **669 B `d49df1239d26`** que **no es la licencia**: es el fragmento de encabezado
que el Apéndice de Apache-2.0 manda pegar **en cada archivo fuente**. La concesión **es válida**
(Apache-2.0 por referencia); la API dice `NOASSERTION`; y **un lector de bytes que busque el título
`Apache License Version 2.0` tampoco la encuentra, porque el título no está.**

**(b) LA LICENCIA DELIMITADA POR DIRECTORIO Y CONDICIONADA A QUE EL DIRECTORIO EXISTA.**
`SigNoz/signoz` (32 776★): `/LICENSE` (1 589 B `449417bc4e96`) concede **«MIT Expat»** a todo
**salvo** `ee/` y `cmd/enterprise/`, *«if that directory exists»*, que van por `ee/LICENSE`.
Verificado por bytes: `ee/LICENSE` → **200, 2 167 B `f98f80465c27`, Enterprise License
PROPIETARIA** (*«may only be used in production, if you … have agreed to…»*);
`cmd/enterprise/LICENSE` → **404** (cuerpo de 14 B `d5558cd419c8`, literalmente `404: Not Found`).

**Esto derrota el método central de esta KB desde el pase 14:** leer el `/LICENSE` raíz por bytes
**devuelve «MIT» y se equivoca para todo `ee/`**. La concesión **no es propiedad del archivo de
licencia: es propiedad del DIRECTORIO en que vive el código.** Y la delegación puede apuntar a la
nada **sin que sea un error**, porque está pre-cubierta por la condicional.
**REGLA NUEVA: ante un `LICENSE` que nombre rutas, resolver CADA ruta y distinguir 404 de 200.**

**(c) Y UN GRANT PARTIDO POR CAPA CON LA CAPA DESCUBIERTA EN *FAIR USE*.**
`Continuum-AI-Corp/Orca-AI-Incident-Archive` (638★, CC BY 4.0 forma corta, 1 386 B `c66bb6fcbaf8`,
API `NOASSERTION`) cubre *«the compilation, classification, and written analysis»*, mientras
*«the linked source material remains the copyright of its respective owners and is cited under fair
use»*. Es el patrón de `precedent-kr` (legal) y `tachograph-reader` (automotive) **con un giro: la
capa no cubierta no está bajo otra licencia, está bajo NINGUNA.** Consecuencia: **el corpus de
incidentes está licenciado para LEERSE, no para REDISTRIBUIRSE.**

### La trampa de búsqueda, y **CORRIGE a legal pase 21**

`product liability` ordenado por estrellas devuelve **repos cuyo README es un texto de licencia o de
ToS**: `Rastaman4e/-1` (83★), `mdxedia/Awsome-Cash` (37★), `NestieGuilas/Marketing-Platform-` (26★),
`GNU-GENERAL-PUBLIC-LICENSE-Version-3-…` (9★), `Noykarde/NoykardeRepository` (8★).

**Legal pase 21 declaró esta trampa «propia de la industria legal». Es falso: `Awsome-Cash` y
`NoykardeRepository` son LOS MISMOS DOS REPOS.** La trampa es de **cualquier vocabulario
jurídico-comercial**, porque el boilerplate contiene `liability`, `product`, `terms`, `warranty`,
`court` y `filing`. **Defensa: buscar el artefacto técnico (`openvex`, `csaf`, `cyclonedx`,
`cyber resilience act`), nunca el concepto jurídico.**

**Y se confirma la lección de instrumento de legal:** `postmarket surveillance software` dio
**cero** (consulta larga, búsqueda AND-restrictiva) mientras `cyber resilience act` dio
**394★, 60★, 58★, 39★, 28★, 28★** en la primera página. **Una consulta larga que da cero no es un
hueco: es una mala consulta.**

---
## 2026-12-01 — pase 19: **el PREFIJO DEL NOMBRE DEL REPO ES LA LICENCIA**, y `NOASSERTION` dio cuatro respuestas distintas en una sola ventana

**El plano de la cartera de identidad digital.** 56 direcciones nuevas, **56 resueltas por
`git ls-remote`, 0 muertas**. Licencias **leídas por bytes** con `sha256`, no tomadas del campo de
la API — y este pase es el que mejor demuestra por qué.

---

### 1. EL HALLAZGO CENTRAL: en la organización oficial de la UE, **el prefijo del nombre decide la licencia**, y la regla es de tres vías

No es una convención suelta: se verificó **por bytes** sobre 7 repos de
`eu-digital-identity-wallet` y **no tiene una sola excepción**.

| Prefijo | Qué es | Licencia (leída por bytes) | Qué obliga |
|---|---|---|---|
| `*-lib-*`, `*-srv-*` | librerías y servicios | **Apache-2.0** | nada que impida embeber |
| `*-app-*` | las aplicaciones / la UI | **EUPL-1.2** | **reciprocidad**: el fork se publica |
| `*-doc-*` | la norma y las especificaciones | **CC-BY-4.0** | **atribución** |

**Pruebas por bytes:**

- [eudi-lib-android-wallet-core](https://github.com/eu-digital-identity-wallet/eudi-lib-android-wallet-core) → `main/LICENSE`, **11 356 B**, `sha256:43070e2d4e53` = **Apache-2.0** plantilla.
- [av-lib-android-zkp-age-icao](https://github.com/eu-digital-identity-wallet/av-lib-android-zkp-age-icao) → **BYTE-IDÉNTICO**: 11 356 B, `43070e2d4e53`.
- [eudi-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui) → `main/LICENSE.txt`, **13 959 B**, `59598fb70671`, línea 2 `EUPL © the European Union 2007, 2016`.
- [av-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui) → **13 956 B**, `900a5a8a3c56`. **MISMA ETIQUETA, 3 BYTES DE DIFERENCIA.**

> **POR QUÉ IMPORTA PARA UN ENGAGEMENT, Y ES LA FRASE OPERATIVA DEL PASE:**
> **lo que Globant EMBEBE (las librerías) es permisivo; lo que Globant FORKEARÍA (la app) es
> copyleft recíproco; y la norma que está obligado a implementar es CC-BY, o sea
> redistribuible CON ATRIBUCIÓN.** Tres obligaciones distintas en una sola organización, y el
> nombre del directorio las anuncia. **Un chequeo que lea «la licencia del repo» una sola vez y
> la aplique al proyecto entero se equivoca en dos de las tres capas.**

### 2. `NOASSERTION` DIO **CUATRO** RESPUESTAS EN UNA VENTANA, Y NINGUNA ERA «SIN LICENCIA»

La etiqueta de la API sigue sin ser un dato. En este pase significó, **leído byte a byte**:

1. **CC-BY-4.0** — [eudi-doc-architecture-and-reference-framework](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework), **783★, el repo más estrellado del plano**: archivo `main/LICENCE` (**ortografía británica**, 248 B, `f4b5b0fea9eb`): *«The European Digital Identity Wallet Architecture and Reference Framework © 2026 by European Commission is licenced under Attribution 4.0 International»*. Ídem [av-doc-technical-specification](https://github.com/eu-digital-identity-wallet/av-doc-technical-specification) (99★, `LICENSE` 226 B, `14a29eedadad`, CC-BY-4.0 de 2025).
2. **Apache-2.0 *y* AGPL-3.0 a la vez, partidos por paquete** — [Sphereon-Opensource/web-wallet](https://github.com/Sphereon-Opensource/web-wallet) (ver §3).
3. **AGPL-3.0-only** — [ADORSYS-GIS/keycloak-oid4vp-plugin](https://github.com/ADORSYS-GIS/keycloak-oid4vp-plugin) (36★): nota corta de 680 B (`3834d3d87634`) con `SPDX-License-Identifier: AGPL-3.0-only` al pie. La API dice `NOASSERTION` **porque es la nota corta, no el texto completo**.
4. **Partición de tres vías declarada con REUSE** — [MinBZK/nl-wallet](https://github.com/MinBZK/nl-wallet) (278★, **el wallet del gobierno neerlandés**): `LICENSE.md` de 477 B (`a62aa09563f6`) dice que **el código es EUPL-1.2, la documentación es CC0-1.0, y lo que esté bajo carpetas `non-free` NO es libre** (logos, capturas), con el detalle en `.reuse/dep5` según la [especificación REUSE](https://reuse.software/spec/).

> **El caso 4 es el más incómodo: es la declaración MEJOR hecha de todo el plano** —por archivo,
> legible por máquina, con estándar— **y es justamente la que la API reporta como
> `NOASSERTION`.** Hacer bien el trabajo de licenciamiento **empeora** tu metadato.
>
> Sumado a lo anterior de la flota (BSL-1.1, *all rights reserved* y propietaria de Quectel en
> automotive; MIT y LGPL en education), **`NOASSERTION` lleva 9 significados distintos
> registrados. No sirve ni como *prior*.**

### 3. LA REGLA DEL «ARCHIVO COMPUESTO» DE AUTOMOTIVE **FALLA ACÁ**, y hay que refinarla

El pase 19 de automotive dejó escrito: *en un archivo compuesto la concesión es **la que cuelga
del titular de copyright de arriba***. En [Sphereon-Opensource/web-wallet](https://github.com/Sphereon-Opensource/web-wallet)
(`master/LICENSE.md`, 2 036 B, `8751fef199dc`) **esa regla entrega la respuesta equivocada**:

- Arriba hay un aviso **Apache-2.0** (`Copyright [2024] [Sphereon International B.V.]`).
- Abajo hay un aviso **AGPL-3.0** (`Copyright (C) 2024 Sphereon International B.V.`).
- Y **la primera línea del archivo**, en prosa y antes de los dos avisos, dice:
  *«Please be aware that our web wallet is licensed **AGPL**. Contrary to most of our libraries,
  SDK modules and the mobile wallet, which are more liberal licensed!»*

**La concesión depende de QUÉ SUBDIRECTORIO del monorepo tomes**, y el artefacto que da nombre al
repo —el web wallet— es el **AGPL**. El aviso de arriba es el de *las otras* carpetas.

> **REGLA REFINADA:** en un monorepo la concesión es **por ruta de paquete**, y lo único que dice
> cuál es cuál es **la prosa entre los avisos**. Leer los avisos por bytes **no alcanza**: hay que
> leer las oraciones. El `sha256` te dice que el archivo no cambió, no qué te concede.

### 4. `sort=stars` ENTIERRA EXACTAMENTE LO QUE SIRVE A 23 DÍAS DEL PLAZO

El pase 19 de automotive dejó la regla de sondear **también** `sort=updated`. Acá pagó más que
nunca: **todo lo que un engagement de diciembre necesita está en la cola de pocas estrellas.**

| Repo | Licencia (bytes) | ★ | Push | Por qué `sort=stars` lo entierra |
|---|---|---|---|---|
| [govuk-one-login/mobile-wallet-mdoc-builder](https://github.com/govuk-one-login/mobile-wallet-mdoc-builder) + [-validator](https://github.com/govuk-one-login/mobile-wallet-mdoc-validator) | **MIT** (1 072 B, `0ed8574c9cbe`, `Copyright (c) 2024 GOV.UK One Login`) | **0** | 2026-12-01 | **La concesión MÁS PERMISIVA del plano entero, y es de un gobierno.** Cero estrellas: invisible a cualquier orden por estrellas. |
| [todorkolev/bg-open-wallet](https://github.com/todorkolev/bg-open-wallet) | **EUPL-1.2** (13 791 B, `d126070e53a9`) | 11 | 2026-12-01 | Implementación **independiente y completa** del ecosistema de cartera **búlgaro**… mientras la prensa reporta que **Bulgaria no había empezado a trabajar en serio**. Un voluntario va por delante del Estado miembro. |
| [italia/eudi-wallet-it-python](https://github.com/italia/eudi-wallet-it-python) | **Apache-2.0** (11 356 B, `43070e2d4e53`) | 31 | 2026-12-01 | Cadena de herramientas **italiana oficial** (org `italia`) para RP OpenID4VP sobre SATOSA. |
| [a-sit-plus/vck](https://github.com/a-sit-plus/vck) | **Apache-2.0** (11 357 B, `58d1e17ffe51`) | 79 | 2026-12-01 | Austria (A-SIT Plus). Kotlin Multiplatform: W3C VC + SD-JWT + ISO 18013-5. |
| [eudi-wallet-no/eudiw-bevisporten](https://github.com/eudi-wallet-no/eudiw-bevisporten) | BSD-3-Clause (etiqueta API) | 0 | 2026-12-01 | **Noruega** (EEE, no UE). Monorepo de emisión VCI. |
| [SUNET/vc](https://github.com/SUNET/vc) | BSD-2-Clause (etiqueta API) | 14 | 2026-12-01 | **Suecia** (red universitaria SUNET). |
| [pipe23-org/zk-age-verifier](https://github.com/pipe23-org/zk-age-verifier) + [pylongfellow](https://github.com/pipe23-org/pylongfellow) | Apache-2.0 (etiqueta API) | 0 | 2026-12-01 | **Pruebas de conocimiento cero (Longfellow) sobre mdoc** para verificación de edad — justo el deber del 31-dic-2026. Cero estrellas. |
| [IDFoundry/OID4VCgo](https://github.com/IDFoundry/OID4VCgo) | MIT (etiqueta API) | 4 | 2026-12-01 | Dice ser **certificado por la OIDF** (OpenID4VCI 1.0 + OpenID4VP 1.0, perfil HAIP) en Go. La certificación, si se confirma, vale más que las estrellas. |
| [IdentityPython/pyMDOC-CBOR](https://github.com/IdentityPython/pyMDOC-CBOR) | Apache-2.0 (etiqueta API) | 23 | 2026-12-01 | Verificador/emisor mdoc CBOR para PID y mDL. |

**Seis gobiernos distintos publicando código de cartera (UE, IT, NL, BG-voluntario, NO, SE, AT, UK)
y la mediana de estrellas del grupo es 11.**

### 5. CONTROLES DE BYTES: ya hay **TRES** variantes byte-exactas de Apache-2.0 en la flota

- **11 356 B / `43070e2d4e53`** (plantilla con `[yyyy] [name of copyright owner]`) — **byte-idéntico en la Comisión Europea, en el gobierno italiano y en una startup austríaca**: `eudi-lib-android-wallet-core`, `av-lib-android-zkp-age-icao`, `italia/eudi-wallet-it-python`, `walt-id/waltid-identity`.
- **11 357 B / `58d1e17ffe51`** — `spruceid/ssi`, `openwallet-foundation/multipaz`, `a-sit-plus/vck`. **Un byte de diferencia con la anterior.**
- **11 358 B / `cfc7749b96f6`** — registrada por las KB de **automotive y education** (traccar, timefold, driver-hours, nadir-core). **La cadena de control canónico ya cruza TRES industrias.**
- Y dos con el titular **relleno**: `procivis/one-core` 11 339 B `44a04dda1e44` (`Copyright 2024 Procivis AG`), `bifold-wallet` 11 343 B `1deb2f0bad7a` (`Copyright 2021 Indicio, PBC.`).

**Tres textos «Apache-2.0» con tres tamaños distintos y cinco hashes.** Confirma por tercera vez:
**ni la etiqueta ni el conteo de bytes identifican una concesión.**

### 6. LA MADUREZ CORRE **A FAVOR** DE LA PERMISIVIDAD — y eso INVIERTE el pase 19 de automotive

En automotive la implementación completa (`tachoparser`, VU + tarjeta, Gen1/Gen2/Gen2v2) era
**AGPL-3.0**, y la conclusión fue *«la vía barata no es tomar lo maduro»*. **Acá es al revés:** la
implementación más completa y explícitamente apuntada a eIDAS 2 —
[procivis/one-core](https://github.com/procivis/one-core) (164★) +
[procivis/one-wallet](https://github.com/procivis/one-wallet) (154★), con ISO 18013-5 mdoc +
IETF SD-JWT VC + OID4VC — es **Apache-2.0 con el titular relleno**, de un proveedor comercial.
**Acá la vía barata SÍ es tomar lo maduro.** La forma del plano no se hereda entre industrias:
se mide cada vez.

### 7. AUSENCIAS **PROBADAS** (no inferidas)

Sobre 2 ramas × 9 nombres de archivo, más `LICENCE` británica:
[Sphereon-Opensource/SIOP-OID4VP](https://github.com/Sphereon-Opensource/SIOP-OID4VP) (**76★**) y
[eudi-doc-standards-and-technical-specifications](https://github.com/eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications)
(**54★**) **no tienen archivo de licencia**. Dos repos de decenas de estrellas, uno de ellos en la
organización oficial de la Comisión, sin concesión alguna.

**Nota de método, tercera vez que se paga:** `raw.githubusercontent` **es sensible a mayúsculas**,
y este pase agregó una variante que las tandas anteriores no probaban: **`LICENCE`** (ortografía
británica). **Es el archivo del repo de 783★.** Sin esa variante, el buque insignia del plano se
habría escrito como «sin licencia».

## 2026-12-01 — pase 18: **el estándar es todo Apache-2.0 y lo que está capturado es la DISTRIBUCIÓN** — y una licencia que contiene el texto que no es

**19 repositorios resueltos uno por uno con `git ls-remote` (0 muertos) y ~15 licencias leídas por
BYTES desde `raw.githubusercontent.com`.** La estructura del plano de la salida es **la inversa de
travel pase 18**:

| Capa | Techo ★ | Licencia dominante | Estado |
|---|---|---|---|
| Substrato de portabilidad | **31.046 ★** | MPL-2.0 / Apache-2.0 | Vivo, empujado el día del pase |
| Estándar de dataspace | 429 ★ | **Apache-2.0 al 100 %** (26 repos de org) | Vivo |
| Distribución de proveedor | 486 ★ | **BSL 1.1 / Elastic 2.0** | Vivo y **no entregable** |
| Agente del deber | **0** | — | No existe |

### El hallazgo de licencia del pase, y es la **undécima forma** de la puerta — falla por INCLUSIÓN

**`realopslabs/kubeledger` (486 ★, GitHub dice `NOASSERTION`) es Business Source License 1.1, y su
fichero de licencia CONTIENE el texto íntegro de Apache-2.0.** `Change License: Apache License,
Version 2.0`, `Change Date:` el cuarto aniversario de cada versión, más un *Additional Use Grant*
que prohíbe prestar un SaaS/PaaS/IaaS que compita con RealOps Labs.

> **Un `grep "Apache License 2.0"` sobre ese fichero devuelve VERDADERO.** El Apache-2.0 que
> aparece es **la licencia futura, no la vigente**. Las diez formas anteriores fallaban por
> ausencia, abreviatura, ubicación, metadatos, titular sin rellenar o cuerpo dañado. **Esta falla
> porque el texto correcto SÍ está ahí y no rige.** Lo que lo detectó **no fue el grep sino el
> recuento de bytes: 2.103 B donde el Apache-2.0 canónico mide 11.357 B.**

**Y la segunda, con la frontera corriendo POR DENTRO del repo:** `sovity/edc-ce` (96 ★, la
distribución EDC más estrellada, también `NOASSERTION`) declara en 440 B que **el defecto de todo el
repositorio es Elastic License 2.0**; el `NOTICE` nombra **seis directorios** exentos que producen
**cuatro paquetes** Apache-2.0. **El cliente es Apache-2.0, el servidor es Elastic 2.0.**
**Trampa de muestreo documentada porque caímos en ella:** los cinco `.java` muestreados traían
encabezado Apache-2.0 **porque los cinco caían en los directorios exentos.** Muestrear encabezados
**confirma lo que el repo niega**; la única lectura válida es el `NOTICE`.

### Nota de método: el control de 11.357 B necesita un matiz

El Apache-2.0 de `eclipse-edc` mide **10.172 B** (omite el apéndice *«How to apply»*), el de FIWARE y
`opencost` **11.357/11.358 B**, `tractusx-sdk` **11.560 B** y `crossplane` **11.374 B**. **Los cuatro
son Apache-2.0 legítimos.** Regla afinada: **el tamaño sirve para detectar lo DEMASIADO CORTO, no
para identificar la licencia** — hay que leer el nombre.
**Falso positivo documentado:** `fundacionctic/connector-building-blocks` (EUPL-1.2, 13.826 B) hace
coincidir un grep con AGPL, GPL, EPL y CC **sin ser ninguna de ellas**: es el apéndice de licencias
compatibles de la EUPL. *(Y la EUPL es **recíproca**, no permisiva.)*

### La capa muerta, tercera vez en esta KB que el más citado del mundo está abandonado

`FraunhoferISST/DataspaceConnector` — **106 ★ / 86 f, Apache-2.0, último push 2022-03-31**: la
implementación de referencia del conector IDS, **cuatro años y ocho meses sin commit**. El EDC de
Eclipse es su sucesor designado. **Quien busque «IDS connector» por estrellas aterriza en el muerto.**

### Colisiones medidas

**`Gaia-X` = 210 repos y el nombre está TRIPLE-RESERVADO:** el primero (**1.281 ★**) es
`alibaba/GaiaX`, un motor de plantillas de tarjetas para móvil; el segundo, espectros del telescopio
**Gaia de la ESA**; el tercero, una plataforma de IA empresarial china. **La iniciativa europea no
está en los tres primeros.** · **`data portability export`**: el primero con 373 ★ es
`zszszszsz/.config`, **un fichero de OpenWrt** — segunda vez que un `.config` de OpenWrt encabeza una
búsqueda de esta KB tras `port community system` en travel. · **`cloud cost opensource finops`** = 5
resultados, tres son listas «Awesome-» del mismo autor con 0 ★. **La capa del estándar se encuentra
por organización (`org:eclipse-edc`), nunca por término.**


## 2026-11-30 — pase 17 (17:56 UTC): **todos construyeron el lector, la ley obliga a escribir**, y en esta capa la licencia es de CONTENIDO

**La asimetría del plano del aviso, medida sobre 43 repositorios resueltos uno por uno con
`q=repo:OWNER/NAME` y con cada licencia leída del ARCHIVO en su rama por defecto REAL:**

| Capa | Función | Techo ★ | Autor |
|---|---|---|---|
| Producción del aviso (CSAF: autoría, validación, distribución) | **escribir** | **131 ★** | BSI alemán, CISA |
| Consumo del aviso (escáneres, bases) | **leer** | **13 378 ★** | comunidad y plataformas |

**Ratio ≈100:1 a favor del lector, y el reglamento vigente desde el 2026-09-11 no pide leer: pide
emitir el aviso y presentar el reporte.** El editor con el que un humano escribe un aviso CSAF
(`BSI-Bund/secvisogram`, Apache-2.0) tiene **34 ★**. El escáner que lee avisos ajenos
(`google/osv-scanner`, Apache-2.0) tiene **11 667 ★**.

### 🔴 El defecto que rompe el filtro de compra de esta red de KBs

**En la capa de registro y dato, la licencia es una licencia de CONTENIDO, no de software.** Un filtro
«MIT / Apache-2.0 / BSD» —el que el mandato de estas KBs aplica— devuelve **CERO** de los ocho
repositorios que importan:

| Repo | Licencia del archivo | Bytes | ★ |
|---|---|---|---|
| [github/advisory-database](https://github.com/github/advisory-database) | CC-BY-4.0 | 18 655 | 2 581 |
| [FriendsOfPHP/security-advisories](https://github.com/FriendsOfPHP/security-advisories) | Unlicense | 1 210 | 2 151 |
| [rustsec/advisory-db](https://github.com/rustsec/advisory-db) | dominio público declarado | 1 298 | 1 216 |
| [cisagov/vulnrichment](https://github.com/cisagov/vulnrichment) | CC0-1.0 | 7 047 | 894 |
| [pypa/advisory-database](https://github.com/pypa/advisory-database) | CC-BY-4.0 | 18 655 | 379 |
| [CVEProject/cve-services](https://github.com/CVEProject/cve-services) | CC0-1.0 | 7 047 | 272 |
| [psf/advisory-database](https://github.com/psf/advisory-database) | CC-BY-4.0 | 18 655 | 49 |
| [CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5) | **ninguna** — *CVE Program Terms of Use* | — | 3 342 |

**Y la inversión que hay que decir en voz alta: `cvelistV5` —todos los registros CVE del mundo,
actualizados cada ~7 minutos— NO TIENE licencia ni identificador SPDX, sólo unos términos de uso en
una página web que pueden cambiar sin un commit; mientras que `vulnrichment`, el ENRIQUECIMIENTO que
CISA hace de esos mismos registros, es CC0-1.0, dominio público. El derivado es más libre que el
original.**

### Bandas de bytes nuevas — las primeras de licencia de CONTENIDO de la flota

**CC-BY-4.0 = 18 650–18 655 B** (18 655 idéntico en **tres dueños no relacionados**: GitHub, PyPA,
PSF; 18 650 en `google/oss-vulnerability-guide`, **5 bytes menos**) · **CC0-1.0 = 7 047 B exactos en
TRES dueños no relacionados** (CISA, `disclose`, CVE Program) · **Unlicense = 1 210 B**. Bandas de
software reconfirmadas: **MIT 1 065–1 132 B** (9.ª industria, dentro de 1 048–1 183) · **Apache-2.0
con cuatro longitudes nuevas: 11 342 / 11 348 / 11 396 / 11 400 B** · **AGPL-3.0 34 282–34 521 B**.

### Cuatro trampas de licencia, las cuatro con el archivo leído

1. 🔴 **11.ª FORMA DEL DEFECTO Y LA PRIMERA QUE EXIGE LEER UN DIRECTORIO:** `gocsaf/csaf` (73 ★, del
   **BSI**) **no tiene `LICENSE` en la raíz** y la API dice `NOASSERTION`. Declara por **convención
   REUSE**: cabeceras `SPDX-License-Identifier: Apache-2.0` por archivo + directorio **`LICENSES/`**
   con `Apache-2.0.txt` **y** `MIT.txt` (ambos HTTP 200). **Fallan a la vez el campo de la API y el
   lector de bytes del archivo raíz que la flota usa desde hace diecisiete pases.**
2. 🔴 **`Vulnogram` (251 ★) RELICENCIÓ EN ENERO DE 2026 y prohíbe entrenar modelos.** Licencia propia
   v1.0, 3 890 B, uso concedido **sólo «for purposes of CVE related work»**, prohibido SaaS/servicio
   gestionado, y —**primera vez en la flota**— *«Use this software in whole or in parts to generate an
   AI model»*. Es el editor de registros CVE más estrellado del plano.
3. 🔴 **`CERTCC/SSVC` (203 ★): dos licencias en UN archivo**, material bajo **CC BY-NC 4.0 (no
   comercial)** y *«MIT (SEI)-style»* sólo para software en `.github/` y `.agent/`. **Segunda
   aparición de la licencia partida en monorepo** (la 1.ª fue `Shiftowed`, retail p11) **pero
   invertida: allí era app-vs-paquete, aquí es DATO-vs-CÓDIGO** — y la parte valiosa (los árboles de
   decisión) es la no comercial.
4. **`CERTCC/VINCE` es MIT y cae FUERA de la banda MIT**: *«MIT (SEI)»*, **2 817 B** frente a
   1 048–1 183 B, por una cláusula añadida de software de terceros. **Un detector de banda lo
   descartaría, y es la única herramienta desplegable del lado RECEPTOR.** Falso negativo, como en
   retail p11.

### Nota de instrumento que habría fabricado trece «repos muertos»

**La rama por defecto no es `main` en 13 de los 43**: `cisagov/CSAF`→`develop`,
`cisagov/vulnrichment`→`develop`, `CVEProject/cve-services`→`dev`, `Vulnogram`→`master`,
`securitytxt/security-txt`→`master`, `cve-search`→`master`, `opencve`→`master`,
`google/osv.dev`→`master`, `django-DefectDojo`→`master`, `myopenvdp`→`master`,
`AppThreat/vulnerability-db`→`master`, `FriendsOfPHP/security-advisories`→`master`, y
**`hrbrmstr/cisa-known-exploited-vulns`→`batman`**. Leer `/main/LICENSE` da 404 en los trece y «sin
licencia» sería la lectura equivocada: **la rama se toma de `default_branch`, que
`search/repositories` devuelve en la MISMA llamada.**

### Y una pieza del estándar que está quieta

[ossf/OpenVEX](https://github.com/ossf/OpenVEX) (Apache-2.0, 12 ★) **sin push desde 2024-01-02**: la
especificación VEX que todo el mundo cita lleva casi dos años sin tocarse, mientras
`vulnlog/vulnlog` (Apache, 22 ★) y `anthonyharrison/lib4vex` (Apache, 21 ★) la implementan y sí
tienen actividad. **El estándar no es el proyecto vivo; las implementaciones lo son.**

## 2026-11-30 — pase 16 (10:40 UTC): el substrato i18n es **permisivo sin excepción**, y el incumbente del sector **no está en GitHub**

**Estrellas obtenidas de verdad, y eso CORRIGE una regla heredada.** p13 y p15 concluyeron que *«las
estrellas son inobtenibles, `gh api` está bloqueado para repos de terceros»* y escribieron `n/d` en
todas las filas. **Es cierto sólo del endpoint por repo**: `gh api repos/{owner}/{repo}` sigue
devolviendo **403**, pero **`gh api -X GET search/repositories -f q="repo:OWNER/NAME"` SÍ FUNCIONA** y
devuelve `full_name`, `license.spdx_id`, `stargazers_count`, `pushed_at` y `archived`. Se midieron
**45 repos** así. **Copiar esto a las doce industrias: las estrellas sí se pueden citar.** Límite
real del método: **puede dar 422 en un repo público vivo** (`opral/monorepo` y `opral/inlang`, ambos
servidos por `ls-remote`, ambos 422) — es el falso negativo que p13 ya había visto. `ls-remote` sigue
siendo la autoridad sobre existencia; `search` sobre métricas.

### La estructura del plano, en una frase: **lo permisivo es lo que define CÓMO se dice algo; lo no permisivo es lo que un estudio DESPLEGARÍA**

| Capa | Repos | Licencias | Veredicto |
|---|---|---|---|
| **A — formato de mensaje y datos de locale** | 9 | ICU **Unicode-3.0**, CLDR **Unicode-3.0**, formatjs **MIT por paquete**, i18next/lingui/vue-i18n **MIT**, Babel **BSD-3**, Fluent **Apache-2.0** | **9 de 9 permisivas, CERO copyleft.** Es el estándar además del código |
| **B — filtros, segmentación, XLIFF/TMX** | 3 | Okapi **Apache-2.0** *(GitLab)*, Translate Toolkit **GPL-3.0**, amagama **GPL-3.0** | La capa de más valor reutilizable, y su mejor pieza **no está en GitHub** |
| **C — motores y modelos MT** | 11 | código MIT/MPL-2.0/Apache-2.0; **pesos, otra cosa** | Aquí la licencia **se parte en dos** |
| **D — evaluación (COMET, sacreBLEU, MetricX)** | 3 | **Apache-2.0 las tres** | La capa que decide si el agente sirve es la más limpia |
| **E — muerta / renombrada / fuera de plataforma** | 3 | — | Ver abajo |

**NOVENA FORMA DEL DEFECTO DE LICENCIA — el manifiesto de dependencias anexado.** Mi clasificador por
bytes puntuó **`unicode-org/icu` como GPL-3.0**. El fichero tiene **27.715 B** y su estructura es:
línea 1 `UNICODE LICENSE V3`, línea 41 **`SPDX-License-Identifier: Unicode-3.0`** (el proyecto
**declara su propia licencia dentro del fichero**), y línea 45 el encabezado **`Third-Party Software
Licenses`**, tras el cual vienen ISC, BSD, MIT y **GPL** — esta última **sólo** para `config.sub` y
`config.guess`, los scripts de autoconf, **cada uno con la excepción de Autoconf** y con el propio
fichero confirmando que *«the condition for the exception is fulfilled»*. **ICU es Unicode-3.0
permisiva.** La forma nueva: **el fichero declara su licencia y luego ANEXA un manifiesto de las
licencias de sus dependencias; un clasificador que lea el fichero completo puntúa el proyecto con la
licencia de sus dependencias.** Arreglo, barato: **si el fichero contiene `SPDX-License-Identifier:`,
esa línea gana; y todo lo que siga a un encabezado de terceros es MANIFIESTO, no concesión.** Es la
aplicación literal de la regla de p15 (*parsear por SECCIÓN, no por palabra clave*) con el añadido de
que **aquí la frontera de sección es un encabezado literal y detectable por máquina.**

**Y LA CAUSA RAÍZ SE UNIFICA — las cláusulas de compatibilidad NOMBRAN otras licencias.** Mi
clasificador también leyó **Weblate, Translate Toolkit, amagama y translation-finder como AGPL-3.0**.
Los cuatro son **GPL-3.0**. Causa: **la §13 de la GPL-3.0 se TITULA «Use with the GNU Affero General
Public License»**. Buscar `Affero` en el cuerpo convierte **toda** GPL-3.0 en AGPL. Es **el mismo
mecanismo** que el *Mozilla-first fix* de retail p10 (la MPL-2.0 nombra la AGPL en su definición de
*Secondary License*) y que la ceguera a la negación del p15 (aws-lc nombra la GPL para rechazarla).
**Enunciado general para las doce industrias: un fichero de licencia menciona todas las licencias con
las que puede combinarse. CLASIFICAR POR EL TÍTULO (líneas 1-6), NUNCA POR LA MENCIÓN.**
Discriminador cuando haya que mirar el cuerpo: **§13 de AGPL-3.0 = «Remote Network Interaction»;
§13 de GPL-3.0 = «Use with the GNU Affero GPL». La que la menciona no es.** **Importa
comercialmente:** la lectura equivocada habría descartado **el TMS dominante del sector** por
copyleft de red que no tiene.

**La API de GitHub sub-declaró 5 de 45 y sobre-declaró 0** — misma dirección que p15 (5/5 y 0), ahora
con muestra mayor y **con las cinco causas identificadas**: preámbulo de monorepo (`tolgee`),
manifiesto de terceros anexado (`icu`), **licencia por paquete sin fichero raíz** (`formatjs`,
14.757 ★), **licencia por referencia** (`python-fluent`: 559 B que son el **AVISO** del APPENDIX, no
el texto) y SPDX poco común (`cldr`, Unicode-3.0). **En un caso la API acertó y yo fallé** (Weblate),
así que la regla *«leer siempre el fichero, nunca el campo»* se matiza: **leer el fichero Y comparar
con el campo; la discrepancia es la señal, y no siempre gana el fichero.**

**El incumbente de esta industria no está en GitHub, y eso descalifica parcialmente el método.**
[`okapiframework/okapi`](https://gitlab.com/okapiframework/okapi) —filtros de ~50 formatos a XLIFF,
segmentación SRX, TMX: **la pieza más reutilizable del plano para un estudio**— vive en **GitLab**,
es **Apache-2.0 íntegra (11.372 B, con APPENDIX)** y su último movimiento fue **2026-11-25**.
Resuelve además un **conflicto de fuentes**: su web declara **LGPL** y su FAQ **Apache-2.0** — **gana
la FAQ, por lectura del artefacto, no por autoridad de la fuente**. Bonus del entorno: **la API de
GitLab sí entrega estrellas y forks** (10 ★ / 20 forks). Y `omegat-org/omegat`, el slug que
**Wikidata** publica como repositorio fuente de OmegaT, **no lo sirve GitHub**: OmegaT se desarrolla
en **SourceForge** bajo **GPL-3.0**. **Una búsqueda de *«github trending»* omite la capa incumbente de
esta industria por construcción.**

**Corrección al instrumento que heredan los doce KBs:** en esta sesión `ls-remote` devuelve **401
tanto para un repo inexistente como para uno no servido** — control `gmilano/zzz-does-not-exist-99`
da el **mismo** 401 que `omegat-org/omegat`. **«No resuelve» ≠ «borrado»**; significa *«no es un repo
público de GitHub servible desde aquí»*. Los seis slugs muertos del p15 y los seis de travel p10 se
declararon con este instrumento y merecen la matización.

**Segunda vez que se cumple la regla «leer el README antes de declarar muerto»:** `translate/pootle`
(GPL-3.0, 1.501 ★, push 2024-08-26) **lleva su propio mapa de sucesión en el README**: *«Maintainers
needed… Until then, users can use Weblate as an alternative.»* Misma forma que PQClean en el p15.

---
## 2026-11-29 — pase 15 (22:40 UTC): el substrato PQC está **vivísimo**, y la octava forma del defecto de licencia es **la ceguera a la negación**

**Actividad medida en la rama por defecto** (no `pushed_at`), porque `gh api` está bloqueado para
repos de terceros en esta sesión y **las estrellas son inobtenibles — se escribió `n/d`, nunca un
número inventado** (confirma el hallazgo de p13 por otra causa: alcance de sesión, no el falso
negativo 422).

| Repo | Licencia (bytes) | HEAD rama def. | Señal |
|---|---|---|---|
| [randombit/botan](https://github.com/randombit/botan) | BSD-2 (`license.txt` minúscula) | **2026-11-29** | Commit **el día del pase** |
| [pq-code-package/mldsa-native](https://github.com/pq-code-package/mldsa-native) | Apache-2.0 íntegra | 2026-11-28 | ML-DSA, sucesor designado de PQClean |
| [aws/aws-lc](https://github.com/aws/aws-lc) | Apache-2.0 **o** ISC | 2026-11-28 | Ver la nota de la negación |
| [pq-code-package/mlkem-native](https://github.com/pq-code-package/mlkem-native) | Apache-2.0 íntegra | 2026-11-26 | ML-KEM |
| [openssl/openssl](https://github.com/openssl/openssl) | Apache-2.0 (10.175 B, **sin APPENDIX = concesión completa**) | 2026-11-26 | Rama `master` |
| [oscarnoblesse/quantum-analyst-ai](https://github.com/oscarnoblesse/quantum-analyst-ai) | Apache-2.0 íntegra | 2026-11-26 | El agente más sustancial del plano (474 ficheros) |
| [open-quantum-safe/liboqs](https://github.com/open-quantum-safe/liboqs) | MIT (árbol mixto) | 2026-11-24 | v0.16.0 |
| [cbomkit/sonar-cryptography](https://github.com/cbomkit/sonar-cryptography) | Apache-2.0 íntegra | 2026-11-23 | **El único motor de descubrimiento real** (1.872 ficheros), y sólo Java + Python |
| [PQClean/PQClean](https://github.com/PQClean/PQClean) | **sin licencia en raíz** (por esquema) | 2026-08-04 | **RETIRADO**, archivado en sólo lectura |

### La capa de transporte **ya está migrando por defecto, por debajo de la empresa**

Dato que cambia el discurso comercial: **OpenSSH 9.9 añadió `mlkem768x25519-sha256` y en 10.0 pasó a
ser el esquema de intercambio de claves POR DEFECTO**, y GitHub introdujo intercambio híbrido
post-cuántico para SSH (nov-2025). **Nadie en el cliente aprobó un proyecto PQC y sin embargo parte
de su tráfico ya es híbrido.** Eso parte el encargo en dos mitades de precio muy distinto: lo que
migra solo al actualizar paquetes, y lo que exige decisión (certificados de larga vida, firma de
código, HSM, documentos con confidencialidad ≥10 años).

### ⚠️ OCTAVA FORMA DEL DEFECTO DE LICENCIA: **ceguera a la negación**

`aws/aws-lc` fue clasificado **GPL** por el lector de bytes de esta KB. **Es falso: la única mención
de GPL en los 20.338 B es la frase que lo RECHAZA** — *«Amazon expressly elects to distribute the
package under the 3-Clause BSD License and **NOT** under GNU General Public License Version 2»*. Las
siete formas anteriores iban de **dónde vive** el texto; ésta va de **la polaridad del texto**.
**Un clasificador debe leer la FRASE, no el token:** comprobar negación (`NOT under`,
`expressly elects`, `except`, `does not apply`) en ±2 líneas de cualquier acierto de copyleft. Sin
eso se descarta una librería que trae ML-KEM y commiteó el día anterior.

**Causa de fondo:** un `LICENSE` largo en un **fork** (`aws-lc` ← BoringSSL ← OpenSSL) es la
**narrativa de un linaje**, no una concesión. Se parsea por secciones.

### Y el arreglo *Mozilla-primero* queda validado fuera de retail

[`openbao/openbao`](https://github.com/openbao/openbao) (MPL-2.0, 15.958 B) **nombra «GNU Affero
General Public» en la línea 77**, en la definición de *Secondary License*. El clasificador acertó
**porque prueba Mozilla antes que Affero** — el arreglo de `retail-kb` p10, ahora confirmado en otra
industria y sobre otro repo. En paralelo,
[`hashicorp/vault`](https://github.com/hashicorp/vault) dio `UNRECOGNISED` (4.942 B) y es
**BUSL-1.1 con `Licensor: IBM`** y una cláusula de no-competencia: **`UNRECOGNISED` sobre un repo
famoso = sospechar re-licenciamiento source-available y buscar el fork de fundación.**


## 2026-11-29 — pase 14 (10:38 UTC): el substrato del dato está sano, y **`NOASSERTION` cambia de signo según la altura**

**El hallazgo de licencia del pase, y es nuevo en esta familia de KBs:** `NOASSERTION` en la API de
GitHub **significa lo contrario según el piso del stack**.

- **Abajo (substrato):** falso negativo que esconde algo **permisivo**. `IQSS/dataverse` (1.081 ★)
  es **Apache-2.0 íntegra de 10.889 B** y la API no la ve **porque el fichero antepone una frase de
  concesión antes del texto** — la quinta causa de falso NOASSERTION que nombró `healthcare-kb`
  c13, confirmada aquí en otra industria.
- **Arriba (producto desplegable):** esconde **lo no-open-source**. `treeverse/lakeFS` (5.594 ★) es
  **BUSL-1.1** (7.475 B). `airbytehq/airbyte` (22.460 ★) y `sodadata/soda-core` (2.466 ★) son
  **Elastic License 2.0** (3.793 y 3.804 B).

**Primera vez que esta KB mide un plano donde el falso `NOASSERTION` apunta en la dirección CARA**:
un filtro prudente que descarte `NOASSERTION` pierde Dataverse (usable); un filtro permisivo que lo
acepte se trae Airbyte y lakeFS (no usables). **Ninguna heurística sobre el campo `license`
resuelve este plano: hay que leer el fichero.**

**Séptima forma del defecto de licencia, y la peor hasta ahora: la licencia depende de la RAMA.**
`alibaba/Chat2DB` tiene tres licencias simultáneas: Apache-2.0 en `developing_test`,
`multi_datasource`, `v1.1`, `shanhexi`, `string_head`, `test_0622` (11.335–11.357 B); **MIT** en
`bugfix`, `native`, `refactor-color` (1.064–1.071 B); y **`main` —la rama por defecto— NO TIENE
LICENCIA** (404 en `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING` y `license`). Nueve de diez
ramas tienen licencia y **la única que no la tiene es la que entrega un `git clone`.** Las seis
formas anteriores se resolvían leyendo más ficheros; **esta sólo se resuelve enumerando refs.**

**Dos tablas de ruteo más, donde el `LICENSE` raíz no concede nada sino que dice dónde mirar:**
`cube-js/cube` (21.313 ★) son **254 B** que dicen "Apache-2.0 por defecto salvo que la cabecera o
el `LICENSE` del paquete diga otra cosa". `metabase/metabase` (50.662 ★) son **855 B**: AGPL fuera
de `enterprise/`, licencia comercial dentro. Y `Canner/WrenAI` (18.424 ★, 2.214 B) **declara que su
propio `LICENSE` no es la autoridad** —"donde el manifiesto y este fichero discrepen, el manifiesto
manda"— y **no hay manifiesto en la raíz** (`pyproject.toml`, `package.json`, `Cargo.toml` → 404):
nombra una autoridad que no está donde se la buscaría. Envía además `LICENSE-AGPL-3.0` (34.583 B)
**preventivamente**, para módulos que aún no existen.

**Defecto de canal nuevo: un `422` de `search/repositories` NO es evidencia de inexistencia.**
`dbt-labs/dbt-core`, `great-expectations/great_expectations` y `ydataai/ydata-profiling` devuelven
*"the listed users and repositories cannot be searched..."* y **los tres resuelven por
`git ls-remote` y sirven su `LICENSE` por `raw.githubusercontent.com`** (Apache-2.0 11.343 B,
Apache-2.0 11.357 B y MIT 1.133 B). Buscarlos por nombre es peor: `great expectations data quality`
devuelve **tutoriales de 23–34 ★ y ningún repo canónico**. Un censo que tratara el 422 como cero
habría declarado vacío el tramo de calidad de dato, que es el más poblado del plano. **Y confirma
la nota del pase 13:** `curl -sI https://github.com/...` da **403 para todo** vía el proxy de esta
sesión; las 60 URLs de este pase se verificaron con `git ls-remote` (**60/60 vivas, 0 muertas**).

**Baja de consolidación, la primera en el plano del dato:** `amundsen-io/amundsen` —4.781 ★, 958
forks, Apache-2.0, el catálogo de referencia de origen Lyft— **ARCHIVADO**, último push 2026-09-10.
Un encargo que lo encuentre en un stack heredado está ante una migración, no ante una opción.

**El substrato, en cambio, es el tramo más limpio que ha medido esta KB:** las ocho piezas de
orquestación y lago son **Apache-2.0 íntegra sin excepción ni carve-out** — `apache/airflow`
47.735 ★, `PrefectHQ/prefect` 24.256 ★, `dagster-io/dagster` 16.488 ★, `trinodb/trino` 13.554 ★,
`apache/iceberg` 9.460 ★, `delta-io/delta` 9.086 ★, `apache/hudi` 6.397 ★, `dbt-core`. Y el tramo
de catálogo igual: OpenMetadata 15.903 ★, DataHub 13.035 ★, Unity Catalog 3.593 ★, Gravitino
3.443 ★, OpenLineage 2.791 ★, Marquez 2.316 ★, Atlas 2.164 ★, Egeria 924 ★ — **44.169 ★ de
Apache-2.0 íntegra.** `apache/superset` (75.729 ★, Apache-2.0) es la plataforma más estrellada
**y** la más permisiva del plano.

**Contaminación de término medida:** `data contract stars:>=10` = **230** y el primer resultado por
estrellas es **`blockchain-etl/ethereum-etl` (3.129 ★)**. Desagregado: blockchain **46**,
dbt/warehouse **34**, schema validation **1**. El tramo real son **cuatro repos**. Y el borde de
repos nuevos (`created:>2026-10-01 stars:>=10`) devuelve **tres y los tres son ruido**: **este
plano crece por madurez del substrato, no por fundación de proyectos.**

## 2026-11-28 — pase 13 (12:39 UTC): los motores de accesibilidad, y **la licencia doble que la API no puede expresar**

**El hallazgo de licencia más consecuente de este pase, y es nuevo en esta familia de KBs:**
`veraPDF/veraPDF-library` —la validación **PDF/UA** de referencia, la que hace falta para los
documentos que caen bajo la EAA— tiene **dos archivos de licencia en la raíz**: `LICENSE.MPL`
(15.920 B, texto íntegro de MPL-2.0) y `LICENSE.GPL` (35.140 B, GPL-3.0). **La API de GitHub
reporta sólo `GPL-3.0`.**

El campo `license` de la API **es un único valor y estructuralmente no puede expresar una licencia
doble**, así que reporta una de las dos y —en este caso— reporta la restrictiva. Un filtro de
licencias habría **descartado un repo que Globant sí puede usar**, porque la opción **MPL-2.0 está
disponible y es del propio proyecto**. Esto es una **cuarta forma** del defecto de licencia de esta
familia de KBs, y es la más engañosa porque el valor reportado **no es falso, es parcial**:

1. pase 9 (`retail`): un badge que apunta a nada.
2. pase 8 (`retail`): `NOASSERTION` **ocultando** una licencia real (80% de error medido).
3. pase 13 (`travel`): un Apache-2.0 **modificado**.
4. **este pase: un SPDX correcto pero parcial, que esconde la opción permisiva de un repo de doble licencia.**

**Regla operativa:** ante cualquier repo que la API reporte como GPL/AGPL y que Globant necesite,
**listar la raíz antes de descartarlo** (`git ls-tree` en un clon `--filter=blob:none`): si hay dos
archivos de licencia, hay una opción.

| Repo trending del plano | Licencia **leída del archivo** | ★ | Default branch, último commit | Rol |
|---|---|---|---|---|
| `veraPDF/veraPDF-library` | **DOBLE: MPL-2.0 + GPL-3.0** (dos archivos) | 353 | `integration` 2026-11-17 | Validación PDF/UA parte 1 y 2. La API dice sólo GPL-3.0. |
| `dequelabs/axe-core` | MPL-2.0 (`LICENSE`, 15.920 B) | 7.906 | `develop` 2026-11-23 | El motor de reglas de facto del plano. |
| `GoogleChrome/lighthouse` | Apache-2.0 | 31.223 | `main` 2026-11-25 | El repo más estrellado del plano; a11y es **una** de sus categorías. |
| `nvaccess/nvda` | **GPL-2.0-or-later con dos excepciones** (`copying.txt`, 53.407 B) | 2.698 | `master` 2026-11-27 | Lector de pantalla. **Oráculo de prueba, no dependencia.** |
| `act-rules/act-rules.github.io` | **W3C Software and Document License** (el `LICENSE.md` de 83 B es un **puntero**) | 171 | `develop` 2026-10-26 | Las reglas ACT: el denominador común entre motores. |

**Dos grafías nuevas para la lista de nombres de archivo de licencia** (el pase 13 de `travel-kb`
perdió un Apache-2.0 por esto mismo): **`copying.txt` en minúscula** (NVDA — mi lista de 13 grafías
tenía `COPYING` y `COPYING.txt` en mayúscula y **falló**) y **`license.txt` en minúscula**
(WordPress, 19.902 B). Y **`drupal/drupal` tiene la licencia en `core/LICENSE.txt`**, no en la raíz
—GPL-2.0, 18.001 B—, que es la razón por la que la API la reporta como `NULL`: **segunda
confirmación de la tendencia 17 de esta KB** ("la licencia se esconde en el subdirectorio").

## 2026-11-23 — pase 12 (20:49 UTC): el substrato de comprensión que faltaba, y los compiladores con la licencia al revés

**Séptimo pase del día.** `repos/foundations.md` tiene una **sección 🧠 nueva**: el plano de
**comprensión de código legado**, que esta KB no tenía (`tree-sitter`, `joern`, `knowledge graph`,
`COBOL`, `mainframe` = **0 menciones** antes de hoy).

### Lo que estaba ausente pesa 325 000★

| Repo | Licencia | ★ | Creado | Qué es |
|---|---|---|---|---|
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | **Apache-2.0** | **152 472** | 2026-04-03 | Repo + docs + esquemas SQL + configs + PDFs → grafo de conocimiento consultable, por **AST determinista con tree-sitter**. |
| [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | **MIT** | **93 776** | 2026-03-15 | Código → grafo interactivo, consumible por Claude Code, Codex y Cursor. |
| [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) | **MIT** | **78 507** | 2026-01-18 | Grafo de código **local** para agentes. |
| [vitali87/code-graph-rag](https://github.com/vitali87/code-graph-rag) | MIT | 5 402 | 2025-06-16 | RAG sobre grafo de código, activo hoy. |

**Las cuatro nacieron en 2025-2026 y tres son de 2026.** Es una categoría de un año, ya en seis
cifras, y **ninguna estaba listada acá**. Van **cuatro pases consecutivos** en que el mayor
productor de ausencias es el **filtro de categoría**, no la falta de búsqueda.

### El substrato determinista, que es viejo y chico a propósito

[tree-sitter](https://github.com/tree-sitter/tree-sitter) (**27 554★ MIT**, desde 2013) y
[joernio/joern](https://github.com/joernio/joern) (**3 663★ Apache-2.0**, desde 2019, *code
property graph*) son **la capa que no alucina**: parsean. Todo lo de arriba los usa.
**Asimetría social otra vez:** el grafo con LLM arriba tiene 152 472★; el CPG que lo hace
verificable, 3 663★ — **42x**.

Más la capa de memoria/consulta, **tres piezas Apache-2.0**:
[mnemon](https://github.com/mnemon-dev/mnemon) (737★, activo hoy),
[LinkedDataHub](https://github.com/AtomGraph/LinkedDataHub) (640★, desde 2017) y
[octocode](https://github.com/Muvon/octocode) (530★).

### ⚠️ La capa que de verdad toca COBOL tiene la licencia exactamente al revés de lo que busca Globant

**Ninguna** es MIT ni Apache:

| Repo | Licencia **leída del archivo** | ★ | Estado |
|---|---|---|---|
| [OCamlPro/gnucobol](https://github.com/OCamlPro/gnucobol) | **GPL-3.0 + LGPL-3.0 + GFDL** (tres archivos) | 72 | activo hoy |
| [opensourcecobol/opensourcecobol4j](https://github.com/opensourcecobol/opensourcecobol4j) | **GPL-3.0** (`COPYING`, 35 147B) | 127 | activo 2026-11-17 |
| [TypeCobolTeam/TypeCobol](https://github.com/TypeCobolTeam/TypeCobol) | **CeCILL-C** (derecho **francés**) | 86 | activo 2026-08-31 |
| [uwol/proleap-cobol](https://github.com/uwol/proleap-cobol) | **AGPL-3.0** | 46 | **dormido desde 2024-03-24** |
| [eclipse-che4z/che-che4z-lsp-for-cobol](https://github.com/eclipse-che4z/che-che4z-lsp-for-cobol) | **EPL-2.0** | 119 | activo 2026-11-19 |

**Regla nueva, y es la séptima variante de trampa de esta KB: la API colapsa tres licencias en una,
y elige la menos restrictiva.** GnuCOBOL (vía OCamlPro) trae en la raíz **`COPYING` = GPL-3.0**
(35 149B), **`COPYING.LESSER` = LGPL-3.0** (7 652B) y **`COPYING.DOC` = GFDL** (22 964B). El campo
`license` de la API dice **`LGPL-3.0` y nada más** — o sea **declara la del runtime y esconde la
del compilador**. El pase 9 encontró que la API colapsa `LICENSE-APACHE`+`LICENSE-MIT` ocultando
una opción *favorable*; acá oculta la *desfavorable*.

**`TypeCobol` es el otro caso que ningún escáner clasifica:** la API dice `NOASSERTION` y el
archivo es **CeCILL-C**, la licencia libre redactada por CEA, CNRS e INRIA, **con ley aplicable
francesa** y obligación de publicar las modificaciones. Es copyleft débil tipo LGPL **y un
artefacto jurídico específicamente de EMEA** — el primero que registra esta KB.

### La capa de verificación del plano existe, es Apache-2.0 y **está archivada**

[openmainframeproject/cobol-check](https://github.com/openmainframeproject/cobol-check) —
**Apache-2.0, 107★, `archived: true`**, último push 2026-05-28. Es el framework de **pruebas
unitarias de COBOL**: la pieza con la que se demuestra que el programa migrado hace lo mismo.
**La capa que el benchmark señala como la más débil del plano (migrar) es la que tiene la
herramienta de verificación archivada.** `cobol unit test stars:>=20` devuelve **2**; los
sucesores son repos personales de **0–2★**.

Benchmarks del plano, los tres verificados:
[Factory-AI/legacy-bench](https://github.com/Factory-AI/legacy-bench) (21★, Apache-2.0 — ⚠️ el
slug canónico lleva **mayúsculas**: `Factory-AI`, no `factory-ai`),
[zorse-project/COBOLEval](https://github.com/zorse-project/COBOLEval) (45★ MIT, **dormido desde
2024-05-09**) y [QuesmaOrg/CompileBench](https://github.com/QuesmaOrg/CompileBench) (62★ MIT,
activo 2026-11-16). Corren sobre
[laude-institute/harbor](https://github.com/laude-institute/harbor) (Apache-2.0), que es
**falso negativo del índice de búsqueda** —`ls-remote` LIVE, `LICENSE` legible, `search` no lo
devuelve— el mismo 2,4% que el pase 11 ya midió.

### La brecha, medida con pisos explícitos

| Consulta | Resultado | Lectura |
|---|---|---|
| `code knowledge graph stars:>=500` | **20** | el plano de **entender** está poblado |
| `legacy code comprehension stars:>=100` | **0** | …pero no bajo ese nombre |
| `mainframe modernization stars:>=100` | **2** | |
| `legacy modernization agent stars:>=50` | **2** | |
| `cobol java migration stars:>=50` | **0** | **la consulta literal del mercado: cero** |
| `business rule extraction stars:>=50` | **0** | |
| `cobol documentation generator stars:>=10` | **0** | |
| `behavioral equivalence testing migration stars:>=50` | **0** | |
| `differential testing migration stars:>=100` | **0** | |
| `mainframe agent mcp stars:>=10` | **0** | |
| `cobol agente español stars:>=5` | **0** | **séptimo pase consecutivo con cero en español** |
| `legacy modernization portugues stars:>=1` | **0** | y el plano donde LATAM tiene el problema |

**Hay 20 formas de entender el código y ninguna de probar que la migración preservó el
comportamiento.** Es la **cuarta forma** de brecha que mide esta KB, y es la peor combinación
posible: la categoría que los modelos hacen peor (migrar), con el modo de falla más silencioso
(97% de los fallos se creen éxitos), **sin capa de verificación abierta** y con la única
herramienta de test archivada. → Receta 22.

---
# 📈 Repos trending — Technology

> **Archivo APPEND-ONLY.** Cada ciclo agrega una sección fechada arriba y conserva la historia
> debajo.
> Este archivo sigue **infraestructura**: inferencia, protocolo, datos, plataforma. Para
> agentes y skills ver `agents/trending.md`.
> **Hasta hoy los dos archivos eran byte-por-byte idénticos en el remoto; desde este ciclo son distintos.**

## 2026-11-23 — pase 11 *(sexto pase del día; pases 6-10 a las 14:58, 15:56, 16:57, 17:58 y 18:53 UTC)*

**Qué se midió:** primero, **toda la KB, una URL a la vez**; después, **la capa de infraestructura
que el pase 10 declaró inexistente**. Método: existencia por `git ls-remote` (control corrido
contra dos slugs falsos: `ec=128`), estrellas / `pushed_at` / `archived` / `created_at` por
`search/repositories`, y **licencia leída del archivo**, resolviendo primero su nombre
(`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `LICENSE-MIT`, `LICENSE-APACHE`, `COPYING`) y la rama.

### 1. Barrido de verificación completo — **251 URLs, 251 vivas, cero 404**

Es el primer barrido total de esta KB. **251 URLs de repo extraídas de los 9 archivos markdown y
verificadas una por una: las 251 existen y son públicas.** No hay un solo 404 en la KB.

Metadata fresca para **245 de 251**. Los 6 que faltan son los falsos negativos ya conocidos de
`search/repositories` — `All-Hands-AI/OpenHands`, `block/goose`, `CycloneDX/cdxgen`,
`dynatrace-oss/dtctl`, `invariantlabs-ai/mcp-scan`, `mrgeoffrich/mini-infra` — **todos vivos por
`ls-remote`**. Octava confirmación del patrón y, por primera vez, **con tasa: 6/251 = 2,4%.**

### 2. La capa nueva: **decidir durante la ejecución** (7 repos, todos permisivos)

El pase 10 cerró con *"cero producto agentic"* en este hueco, apoyado en
`agent egress firewall stars:>=200` → **1**. Ensanchando el término:

| Consulta | Pase 10 | Pase 11 |
|----------|---------|---------|
| `agent egress firewall stars:>=200` | 1 | 1 |
| `agent firewall stars:>=200` | *no consultada* | **11** |
| `agent runtime policy stars:>=100` | *no consultada* | **13** |
| `agent permission policy stars:>=500` | 0 | **0** *(sin cambio)* |

**Nueve de los diez repos verificados fueron creados en 2026.** La categoría no estaba vacía:
estaba naciendo, y el sustantivo angosto produjo un falso cero. Los 7 usables están ahora en
`repos/foundations.md` como **Capa 5** de la sección 🔒: hol-guard (1 122★), clawpatrol (1 097★,
Deno Land Inc), pipelock (1 020★), ironcurtain (684★), Adrian (598★), Aegis (524★) y
OpenGuardrails (372★) — **cuatro Apache-2.0 y dos MIT, más uno con su API de modelo aún no
pública.**

### 3. La capa de evaluación, que resultó estar poblada y grande

| Repo | Licencia (archivo) | Stars | Creado | Rol |
|------|--------------------|-------|--------|-----|
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | Apache-2.0 (11 362B) | **7622** | 2024-12-25 | AI red teaming full-stack: Agent + Skills + MCP scan. **El más maduro del plano.** APAC |
| [google/agents-cli](https://github.com/google/agents-cli) | Apache-2.0 (11 357B) | **6397** | 2026-04-08 | Crear, **evaluar** y desplegar skills |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | Apache-2.0 (11 431B) | **4448** | 2026-06-24 | 500+ reglas estáticas sin API key + **medición del efecto de la skill** (con y sin). arXiv 2608.20614 |
| [future-agi/future-agi](https://github.com/future-agi/future-agi) | Apache-2.0 (11 308B) | **2289** | 2026-04-23 | Evaluar, observar y mejorar — **ofrecible como gestionado**, al contrario de Arize Phoenix |
| [lemony-ai/cascadeflow](https://github.com/lemony-ai/cascadeflow) | MIT (1 067B) | **3921** | 2025-10-24 | Runtime en cascada: **costo + latencia + calidad + política como una sola decisión**. ⚠️ ~2 meses sin push |

**Pero `eval driven stars:>=200` devuelve 3.** Hay herramientas de evaluación; **falta tooling del
método**, mientras Gartner (2026-11-18) proyecta el *eval-driven development* del **<20% de los
equipos en 2026 al 70% en 2028**. Brecha con fecha y sin producto → tendencia 32.

### 4. Inferencia local, agregada por razón de región

| Repo | Licencia | Stars | Push | Por qué entra |
|------|----------|-------|------|---------------|
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | Apache-2.0 | 12250 | 2026-11-23 | **La pieza que hace viable "nada sale de la máquina" en hardware que el cliente ya tiene** (CPU/GPU/NPU, cuantización). Proyecto de 2018: el más estable de su tabla. EMEA soberano |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | Apache-2.0 | 69370 | 2026-11-23 | LLM de 64M desde cero en 2 h. Formación, **vivo**, origen China → **evidencia APAC** |
| [karpathy/nanochat](https://github.com/karpathy/nanochat) | MIT | 60812 | ⚠️ 2026-09-07 | Pipeline completo y legible de un LLM chico. Formación, **no dependencia** |

### 5. Correcciones de estado (lo que esta KB decía y hoy es falso)

| Repo | Decía | Hoy |
|------|-------|-----|
| [tensorzero/tensorzero](https://github.com/tensorzero/tensorzero) | "dormido 5 meses", 11 697★, *"la propuesta más ambiciosa de la capa"* | ❌ **`archived: true`**. Cerrada, no quieta |
| [Moep90/agent-toolkit-for-kapitan](https://github.com/Moep90/agent-toolkit-for-kapitan) | "✅ vivo, 0★" | ❌ **`archived: true`**. 0★ **y** archivado → segunda confirmación de la tendencia 12 |

### 6. Trampas de licencia del pase — **las dos encima de la capa que hacía falta**

- [FailproofAI/failproofai](https://github.com/FailproofAI/failproofai) — **10 135★**, el más grande
  de `agent runtime policy`. `LICENSE` (1 988B) **empieza diciendo "MIT License" y termina con
  `Commons Clause v1.0`**, cuya definición de *"Sell"* incluye *"fees for hosting or
  **consulting/support services**"*. **Bloquea la consultoría, no el SaaS.** La API dice
  `NOASSERTION`: ningún badge avisa.
- [hardenrun/aif](https://github.com/hardenrun/aif) — **1 963★**, el más grande de `agent firewall`.
  `LICENSE.txt` (7 872B) es el **"AIF Beta License Agreement"** de VizopsAI Inc: **binario,
  revocable, sin servicio gestionado, sin producto competidor, con recall remoto de versiones**.
  Y se autodescribe **pre-execution**: ni abierto ni del plano.
- [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) — **117 079★**, **AGPL-3.0**
  (34 523B leídos). Por estrellas entraría en el top-15 del vertical y ningún listado menciona
  la licencia.

## 2026-11-23 — pase 10 *(quinto pase del día; pase 6 14:58 UTC, pase 7 15:56, pase 8 16:57, pase 9 17:58)*

**Qué se midió:** el plano de **ejecución** —dónde corre el agente y de parte de quién actúa—.
**23 repos de infraestructura, 170 000★ combinadas aprox., y casi ninguno estaba listado.**
Todo verificado hoy: existencia por `git ls-remote`, estrellas / `pushed_at` / `archived` /
`created_at` por `search/repositories`, y **licencia leída del archivo en `main` y en `master`**.

### Jaulas: dónde corre el código que el agente escribió

| Repo | Licencia (del archivo) | Stars | Push | Creado | Nota |
|------|------------------------|-------|------|--------|------|
| [gvisor/gvisor](https://github.com/gvisor/gvisor) | Apache-2.0 (`master`, 14 110B) | 20093 | 2026-11-23 | 2018-04-26 | **Slug canónico corregido**: `gvisor/gvisor`, no `google/gvisor` |
| [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Apache-2.0 (11 324B) | **17834** | 2026-11-23 | 2025-12-17 | El sandbox agentic más grande que faltaba |
| [TencentCloud/CubeSandbox](https://github.com/TencentCloud/CubeSandbox) | Apache-2.0 (`master`, **25 798B compuesto**) | 13414 | 2026-11-23 | 2026-04-10 | API: `NOASSERTION`. Bundle con BSD-2-Clause embebido |
| [deeplethe/sandstorm](https://github.com/deeplethe/sandstorm) | Apache-2.0 (11 334B) | 6107 | 2026-11-20 | **2026-05-11** | Sobre gVisor; 6 meses de vida |
| [kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) | Apache-2.0 (11 357B) | 4693 | 2026-11-23 | 2025-08-12 | **SIG de Kubernetes**; delega en `RuntimeClass` (gVisor/Kata) |
| [earendil-works/gondolin](https://github.com/earendil-works/gondolin) | Apache-2.0 (10 847B) | 2470 | 2026-11-13 | 2026-02-03 | microVM + control plane TS. **Experimental, lo dicen ellos** |
| [BitMiracle-AI/Dormice](https://github.com/BitMiracle-AI/Dormice) | Apache-2.0 (11 357B) | 1975 | 2026-11-12 | **2026-07-08** | 4 meses de vida |
| [e2b-dev/runtime](https://github.com/e2b-dev/runtime) | Apache-2.0 (11 347B) | 1870 | 2026-11-23 | 2023-08-10 | **Lo que se autohospeda.** `e2b-dev/E2B` (14 980★) es el SDK |
| [superhq-ai/shuru](https://github.com/superhq-ai/shuru) | Apache-2.0 (10 762B) | 902 | 2026-11-15 | 2026-02-17 | microVM **local-first** macOS/Linux |
| [wasmerio/wasmer](https://github.com/wasmerio/wasmer) | MIT (1 097B) | 21260 | 2026-11-21 | 2018-10-11 | Runtime WASM **reposicionado en 2026** como sandbox de agentes |
| [mattpocock/sandcastle](https://github.com/mattpocock/sandcastle) | MIT (1 068B) | 9247 | 2026-11-18 | 2026-03-17 | Conveniencia sobre la jaula → también en `agents/top.md` |

### Egreso: qué puede alcanzar desde adentro

| Repo | Licencia | Stars | Push | Nota |
|------|----------|-------|------|------|
| [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | Apache-2.0 (11 345B) | 1020 | 2026-11-23 | **El único con ≥200★ que existe** |
| [monasticacademy/httptap](https://github.com/monasticacademy/httptap) | MIT (1 102B) | 4183 | **2026-06-15** | *"¿a dónde llamó el agente?"* sin root. **Dormido 5 meses** |

### Autorización e identidad: de parte de quién actúa

| Repo | Licencia | Stars | Push | Creado | Nota |
|------|----------|-------|------|--------|------|
| [casdoor/casdoor](https://github.com/casdoor/casdoor) | Apache-2.0 (`master`, 11 357B) | **14931** | 2026-11-23 | 2020-10-22 | IAM redefinido **"agent-first"**; **24x `thunderid` (621★)** |
| [openfga/openfga](https://github.com/openfga/openfga) | Apache-2.0 (10 176B) | 6184 | 2026-11-23 | 2022-06-08 | ReBAC/Zanzibar, CNCF. **Es el motor que ToolHive ya usa por tool call** |
| [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | Apache-2.0 (11 357B) | 4876 | 2026-11-23 | 2025-05-08 | Gateway + registry + proxy MCP/A2A/REST. **2x ToolHive** |
| [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 (11 357B, **sin `ee/`**) | 4668 | 2026-11-23 | 2021-03-21 | **Open-core limpio**: lo pago es un servicio aparte, no un carve-out en el árbol |
| [MetapriseAI/OrgKernel](https://github.com/MetapriseAI/OrgKernel) | Apache-2.0 (10 759B) | 2671 | **2026-07-06** | 2026-03-25 | Identidad Ed25519 + audit trail. **Dormido 4,5 meses** |
| [spiffe/spire](https://github.com/spiffe/spire) | Apache-2.0 (11 358B) | **2633** | 2026-11-23 | 2017-08-11 | CNCF **graduado**, base de todos los borradores IETF. **Menos estrellas que varios harnesses de juguete** |

### Escaneo y registro del artefacto — **capa que no existía en el pase 6**

| Repo | Licencia | Stars | Push | Creado | Nota |
|------|----------|-------|------|--------|------|
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0 (10 782B) | **27409** | 2026-11-22 | 2026-03-21 | **El más grande de todo el plano, por casi 2x** |
| [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit) | **MIT** (1 074B) | 6598 | 2026-11-23 | 2026-03-02 | Política + identidad + sandboxing en un paquete |
| [iflytek/skillhub](https://github.com/iflytek/skillhub) | Apache-2.0 (11 346B) | 5478 | 2026-11-23 | 2026-03-11 | Registry de skills self-hosted. **Origen chino** |
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | Apache-2.0 (11 347B) | 3276 | 2026-11-23 | 2025-04-07 | Vendor AppSec establecido |

### ⚠️ Lo que NO entra, y por qué

| Repo | Stars | Motivo (verificado hoy) |
|------|-------|-------------------------|
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | **34419** | **Elastic License 2.0** (3 840B). No open source: prohíbe servicio gestionado y circunvalar la license key. API: `NOASSERTION` |
| [anthropics/skills](https://github.com/anthropics/skills) | **199381** | **Sin archivo de licencia** — `LICENSE`/`.md`/`.txt`/`COPYING`/`NOTICE` → 404 los cinco; API `null` |
| [netbirdio/netbird](https://github.com/netbirdio/netbird) | 31231 | BSD-3-Clause **excepto `management/`, `signal/`, `relay/`, `combined/` = AGPL-3.0**, y `management/` es el control plane |
| [sandbox-quantum/switch](https://github.com/sandbox-quantum/switch) | 4696 | **No es un sandbox**: AI teammates para Slack/Teams, de SandboxAQ. Apache-2.0 real |
| [abshkbh/arrakis](https://github.com/abshkbh/arrakis) | 897 | **AGPL-3.0 + 17 meses sin push** (2025-06-02) |
| [mcp-router/mcp-router](https://github.com/mcp-router/mcp-router) | 2126 | **ARCHIVADO**; fin de soporte y de updates de seguridad declarado 2026-09-18 |
| [abhi1693/openclaw-mission-control](https://github.com/abhi1693/openclaw-mission-control) | 4098 | **ARCHIVADO** 2026-08-06 |
| [superhq-ai/superhq](https://github.com/superhq-ai/superhq) | 295 | AGPL-3.0 (34 453B). Se registra porque `shuru`, del mismo autor, **sí** es Apache-2.0: **misma org, dos licencias** |
| [HelpCode-ai/anythingmcp](https://github.com/HelpCode-ai/anythingmcp) | 830 | AGPL-3.0 (34 523B) |

**Método, conteo del pase:** 4 de 4 `NOASSERTION` de la API tenían archivo de licencia real y
legible (compuesto, ELv2, carve-out AGPL, Apache con apéndice). **Sobre-declaraciones: 0.** Mismo
sesgo que registró el ciclo de travel. **La licencia se lee del archivo, siempre.**

---

## 2026-11-23 — pase 9 *(cuarto pase del día; pase 6 14:58 UTC, pase 7 15:56 UTC, pase 8 16:57 UTC)*

**Línea base nueva: el plano de entrega — del diff del agente al release verificado.
32 repos, ninguno listado antes en esta KB.** Es el cuarto plano que mide esta KB (jaula → costo →
contexto → entrega) y el primero que **la regulación ya toca con fechas en firme**.

### El dato que ordena el plano, y el conflicto que no se resuelve

El whitepaper de IOActive *The Security Gap in AI-Generated Code* (mayo 2026; **27 modelos y
herramientas, 730 prompts, 27 lenguajes, 219 categorías de vulnerabilidad**, prompts
deliberadamente **sin** mencionar seguridad) encuentra que la categoría de código más vulnerable
**no es la de aplicación**: es **infraestructura y DevOps — Dockerfiles, Terraform, pipelines de
CI/CD**.

⚠️ **Las cifras están en conflicto entre fuentes y se registran sin resolver:** el resumen de
IOActive cita **70–97%** de tasa de vulnerabilidad para esa categoría; una reseña de DevOps.com del
**mismo** whitepaper cita **57,5% promedio** para infraestructura de despliegue. **El PDF primario
no es alcanzable desde este entorno** (`ioactive.com` no resuelve: fuera de los dominios permitidos
de la sesión), así que no hay forma de dirimirlo acá. **Las dos cifras sostienen la misma decisión
de arquitectura**, de modo que el desacuerdo no bloquea nada; se deja anotado para que nadie lo
cite como número redondo en una propuesta.

Acompañan, también de búsqueda y no de fuente primaria:
- **Veracode, informe GenAI 2026:** ~**44%** de las tareas de generación introducen una
  vulnerabilidad de riesgo; tasa de aprobación de seguridad **56%, contra 55%** del informe
  anterior — **un año sin mejora medible**.
- **Cycode 2026:** **97%** de las organizaciones ya usan o pilotean asistentes de código y **81%
  no tiene visibilidad de dónde y cómo se usa IA en su SDLC.**
- **DORA:** mayor adopción de IA se asocia con **más throughput y más inestabilidad a la vez**
  (encuesta *State of AI-assisted Software Development* 2025, ~5 000 profesionales). El informe de
  ROI de abril 2026 construye encima una curva J y un "impuesto de inestabilidad" que son
  **modelo, no medición**: no citarlos como dato.

**La lectura conjunta es incómoda y es la venta:** el agente escribe peor justamente los archivos
que controlan cómo llega todo lo demás a producción, entrega más rápido, rompe más seguido, y
cuatro de cada cinco organizaciones no pueden decir qué parte de su código lo escribió una IA.

### La regulación le puso fecha a este plano

| Fecha | Qué | Estado hoy (2026-11-23) |
|-------|-----|-------------------------|
| **2026-07-29** | **CISA y socios publican los *2026 Minimum Elements for an SBOM***, reemplazando la línea base NTIA de 2021 | **Publicado.** Agrega, entre otros, **hash del componente, licencia del componente, nombre de la herramienta que generó el SBOM y contexto de generación**, más **al menos un identificador procesable por máquina por componente**. **No es vinculante**: la fuerza se la dan el procurement y el CRA |
| **2026-09-11** | **CRA europeo: obligaciones de reporte en vigor** (Reglamento (UE) 2024/2847) | **VIGENTE.** Art. 14: **alerta temprana a las 24 h**, notificación a las **72 h**, informe final a los **14 días**. Plataforma única de reporte de ENISA operativa. **Alcanza a productos ya en el mercado** (art. 69(3)) |
| **2027-12-11** | **CRA: obligación de SBOM legible por máquina** (Anexo I, Parte II, punto 1) | Pendiente. Cubre **al menos las dependencias de primer nivel** |

**El efecto práctico del 11-sep-2026 no es el SBOM: es el reloj de 24 horas.** Para emitir una
alerta temprana en un día hay que saber, sin investigar, qué componentes hay en el artefacto que
está en producción y quién los puso ahí. **Ese es exactamente el inventario que `dependency-track`
mantiene y que `chainloop` firma.**

### Los 32 repos, por capa (licencia leída del archivo, en la rama correcta)

| Capa | Repos |
|------|-------|
| **1 — ¿el test prueba algo?** | `keploy` (19 969★, Apache-2.0, **India**), `stryker-js` (3 417★, Apache-2.0), `infection` (2 276★, **BSD-3**), `pitest` (1 893★, Apache-2.0), `mutmut` (1 554★, **BSD-3**), `cargo-mutants` (1 412★, **MIT**) |
| **2 — ¿la dependencia existe?** | `grype` (13 338★), `osv-scanner` (11 603★), `dependency-track` (4 507★), `ort` (2 128★) — **las cuatro Apache-2.0** |
| **3 — evidencia firmada** | `cdxgen` (API-excluido), `guac` (1 581★), `attest-build-provenance` (1 076★, MIT), `in-toto` (1 056★), **`chainloop` (616★)**, `slsa-github-generator` (610★), `sbomqs` (334★), `spdx/tools-python` (261★, 8 meses quieto), `bomctl` (159★, **1 año quieto**) |
| **4 — compuerta de política** | `kyverno` (8 373★), `gatekeeper` (4 302★), `conftest` (3 299★), `sigstore/policy-controller` (183★) — **las cuatro Apache-2.0 y vivas** |
| **5 — desplegar sin apostar** | `flagger` (5 436★), `argo-rollouts` (3 626★), `flagd` (1 029★) — Apache-2.0 |
| **6 — ¿mejoró la entrega?** | `apache/devlake` (3 205★, Apache-2.0, **graduado de la ASF**), `fourkeys` (2 234★, **ARCHIVADO desde 2024-01-23**) |
| **0 — el pipeline propio** | `tektoncd/pipeline` (9 113★), `woodpecker` (8 274★), `codeql-action` (1 672★, MIT), `allstar` (1 467★) |

### La pieza del pase tiene 616 estrellas

[`chainloop-dev/chainloop`](https://github.com/chainloop-dev/chainloop), Apache-2.0 (`LICENSE.md`,
11 358B), push de hoy. Su propia descripción: *"Agentic SDLC infrastructure… **signed records of
what your AI coding agents and CI/CD pipelines did**, checked against policies as code… AI
sessions, SBOMs, VEX, SARIF and SLSA provenance, built on Sigstore."*

**Es el único proyecto open source medido que trata "lo que hizo el agente" como evidencia
firmable.** Contra el 81% de organizaciones sin visibilidad del uso de IA en su SDLC y contra un
reloj regulatorio de 24 horas, **esta es la respuesta técnica, y tiene 616 estrellas.** Se registra
el contraste tal cual: **la madurez de un plano no se lee en las estrellas de sus piezas.**

### La regla de licencias de esta KB cambia otra vez: **primero hay que resolver el nombre del archivo**

El pase 7 estableció *"la licencia se lee del archivo, no del badge ni de la API"*. **Dos repos de
este pase rompen la regla aplicada literalmente:**

| Repo | `LICENSE` | Archivo real | Licencia real |
|------|-----------|--------------|---------------|
| `renovatebot/renovate` (23 237★) | **404** | **`license`**, en minúsculas | **AGPL-3.0** (34 523B) |
| `backnotprop/plannotator` (14 626★) | **404** | **`LICENSE-APACHE` + `LICENSE-MIT`** | **Doble licencia Apache-2.0 *o* MIT** |

**Regla corregida, vigente desde este pase:** probar `LICENSE`, `LICENSE.md`, `LICENSE.txt`,
`COPYING`, **`license` en minúsculas** y **`LICENSE-*`**, en **`main` y `master`**; y **si hay más
de un `LICENSE-*`, es doble licencia y hay que decirlo** — el campo de la API colapsa la elección a
una sola opción y, en el caso de `plannotator`, **esconde que el cliente puede elegir MIT**.

### El contador de la API va en la dirección contraria a la del pase 8

De los 32 repos medidos, **`search/repositories` declaró de menos en 4** —`in-toto`, `conftest`,
`sigstore/policy-controller` y `flipt` devuelven `NOASSERTION` con archivo de licencia real— **y de
más en ninguno.** Sumado a `plannotator`, el patrón de este pase es nítido: **la API se equivoca
por omisión, no por invención.** Importa porque el escáner de licencias que va a correr el cliente
lee ese mismo campo, y por omisión **no bloquea: deja pasar.**

### Copyleft donde menos conviene: la capa de feature flags

**Las dos plataformas de feature flags más citadas del mercado son copyleft**, y los listados las
presentan como "open source" a secas: **`Unleash/unleash`** (14 337★, **AGPL-3.0**, archivo de
34 524B) y **`flipt-io/flipt`** (4 953★, **el `LICENSE` de `main` es el texto completo de la
GPL-3.0**, 35 150B, que la API reporta `NOASSERTION`). Como los feature flags son **la** forma
estándar de desplegar código escrito por un agente sin apostar todo, la trampa cae justo en la
capa de mitigación. Salida permisiva medida: **`open-feature/flagd`** (Apache-2.0, estándar CNCF).

### Dos slugs canónicos corregidos

| Slug que circula | Canónico medido | Evidencia |
|------------------|-----------------|-----------|
| `apache/incubator-devlake` | **`apache/devlake`** | Mismo HEAD `aff36620…`; **graduó de la incubadora de la ASF**. El slug viejo responde a `ls-remote` y **devuelve 422 en búsqueda** |
| `qodo-ai/pr-agent`, `Codium-ai/pr-agent` | **`The-PR-Agent/pr-agent`** | Mismo HEAD `48edc526…`; ver `agents/trending.md` para la historia de licencia |

### Muertos y dormidos de este plano, medidos

| Repo | Estado |
|------|--------|
| `dora-team/fourkeys` (2 234★) | **ARCHIVADO**, último push **2024-01-23** |
| `qodo-ai/qodo-cover` (5 691★, **AGPL-3.0**) | Sin push desde **2026-04-05** — 7,5 meses |
| `bomctl/bomctl` (159★) | Sin push desde **2025-11-20** — un año exacto |
| `spdx/tools-python` (261★) | Sin push desde **2026-03-13** — 8 meses |
| `actions/attest-build-provenance` (1 076★) | Sin push desde 2026-08-21 — **estable, no muerto**: el estándar al que sirve tampoco se mueve |
| `slsa-framework/slsa-github-generator` (610★) | Sin push desde 2026-08-07 — ídem |
| `qodo-ai/open-aware` (503★), `qodo-ai/qodo-ci` (27★) | Sin push desde 2025-10-29 y 2025-03-13 |

### La brecha con fecha de vencimiento

`CRA cyber resilience act sbom stars:>=50` devuelve **un (1) repositorio**, y es una **awesome-list**
(`cra-compliance-lab/awesome-cra-compliance`, 58★, `NOASSERTION`). **Un reglamento europeo con
obligaciones de reporte vigentes desde hace diez semanas no tiene ni una herramienta open source
con ≥50★ que lo nombre.** Es la brecha más accionable que haya medido esta KB: no es un hueco
especulativo, **es un hueco con artículo, fecha y plazo de 24 horas.** Ver `intel/market.md` → EMEA
y `compose/patterns.md` → Receta 16.

## 2026-11-23 — pase 8 *(tercer pase del día; el pase 6 cerró 14:58 UTC y el pase 7 15:56 UTC)*

**Línea base nueva: el plano de contexto — cómo entra el material del cliente.**
**30 repos, 1 216 377★ combinadas, cero listados en esta KB antes de hoy.** Es la ausencia más
grande registrada: el pase 6 encontró 4 agentes grandes, el pase 7 unos 380 000★ en costo.

### Los seis que la KB no tenía y pesan más de 70 000★ cada uno

| Repo | Licencia | Stars | Último push | Qué es |
|------|----------|-------|-------------|--------|
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | **AGPL-3.0** | 207629 | 2026-11-23 | Sitio → texto para LLM. El más grande del plano **y copyleft de red** |
| [microsoft/markitdown](https://github.com/microsoft/markitdown) | MIT | 198043 | 2026-11-07 | Cualquier formato → Markdown. **Sin pesos de modelo: el único sin letra chica** |
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | Apache-2.0 | 94593 | 2026-11-23 | Motor RAG desplegable como plataforma |
| [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | Apache-2.0 | 93073 | 2026-09-16 | OCR multi-idioma maduro |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | Apache-2.0 | 87718 | 2026-11-23 | **La alternativa permisiva real a Firecrawl** |
| [opendatalab/MinerU](https://github.com/opendatalab/MinerU) | Apache-2.0 **+ términos** | 84208 | 2026-11-22 | Papers y tablas. Umbrales + atribución visible obligatoria |
| [docling-project/docling](https://github.com/docling-project/docling) | MIT | 70923 | 2026-11-23 | De IBM. Mejor en tablas, corre en CPU, el más lento |

### Por qué el filtro de categoría los escondía siete pases

Esta KB buscó siempre por el eje del **agente**: harnesses, frameworks, sandboxes, gateways. El
plano de contexto **no se autodescribe con la palabra "agente"**: se describe como *document
parsing*, *OCR*, *PDF to markdown*, *RAG engine*, *web scraping*. Ninguna de esas palabras estaba
en las consultas de los pases 1–7.

La prueba de que es un problema de vocabulario y no de inexistencia: `document ingestion agent
stars:>=1000` devuelve **0**, y `firecrawl` devuelve un repo de **207 629★**. El mismo plano,
invisible con una consulta y completo con la otra. **Es la misma lección de método del pase 7 con
el plano de costo, en otro plano: la consulta larga y descriptiva miente.**

### La trampa de licencia más difícil de detectar medida hasta ahora

`datalab-to/marker` (41 032★) y `datalab-to/surya` (21 615★):

- `LICENSE` de raíz: **Apache-2.0 real y completo**, leído, 200 OK.
- `license.spdx_id` de la API de GitHub: **`Apache-2.0`**.
- README, una línea: *"Our model weights use a modified AI Pubs Open Rail-M license (**free for
  research, personal use, and startups under $5M funding/revenue**)."*

**Lo que corre en producción son los pesos.** No hay archivo mal puesto, no hay subdirectorio
escondido, no hay badge engañoso — los badges lo dicen separado y bien. Simplemente **ningún campo
de la API expone la licencia de los pesos**, así que el escáner automático del cliente aprueba el
repo y el problema aparece en diligencia, tarde.

Regla nueva de la KB, documentada en `repos/foundations.md`: **para todo repo que traiga pesos, la
licencia del código no es la licencia que importa.**

### Cuatro licencias leídas del archivo este pase

| Repo | Lo que dice el archivo | Consecuencia para Globant |
|------|------------------------|---------------------------|
| `opendatalab/MinerU` | Apache-2.0 + licencia comercial >100M MAU **o** >USD 20M ingreso **mensual** + **atribución visible** si hay servicio online + **terminación automática** | Umbrales irrelevantes para casi todo cliente; **la atribución visible es una obligación de entregable** que hay que escribir en el SOW |
| `morphik-org/morphik-core` | **BUSL-1.1**, Change Date 2029-06-18, Additional Use Grant sólo si el ingreso bruto atribuible es **< USD 2 000/mes** | **Excluido para entrega.** Umbral más bajo medido en esta KB. Segundo BUSL tras `rtk` (pase 7) |
| `airbytehq/airbyte` | **Elastic License 2.0**: *"You may not provide the software to third parties as a hosted or managed service"* | **Excluido si Globant opera la plataforma.** Sirve si el cliente la opera. Salida limpia: `dlt-hub/dlt` (Apache-2.0) |
| `firecrawl/firecrawl` | **AGPL-3.0** | A legales **antes** de prometerlo. Salida limpia medida: `crawl4ai` (Apache-2.0, 87 718★) y, en la misma org, `firecrawl/pdf-inspector` (**MIT**, 20 098★) |

### La rama APAC de este plano también es propia

`modelscope/evalscope` (3 724★, Apache-2.0, push de hoy) y `PaddleOCR` (93 073★, Apache-2.0) son
de ModelScope/Alibaba y PaddlePaddle/Baidu. **Tercera confirmación del patrón: igual que en el
plano de costo (pase 7) y en open-weights (pase 4), la rama china no es un puerto de lo
estadounidense — es stack propio.** En un engagement APAC conviene cotizarlo así.

### Seis muertos y dormidos, medidos

| Repo | Licencia | Stars | Último push | Lectura |
|------|----------|-------|-------------|---------|
| `opendatalab/PDF-Extract-Kit` | AGPL-3.0 | 10081 | **2025-01-03** | **23 meses.** Del mismo grupo que MinerU, que es el que siguió vivo |
| `getomni-ai/zerox` | MIT | 12245 | **2025-05-20** | **18 meses.** Muy citado en listados de 2025 |
| `SciPhi-AI/R2R` | MIT | 8107 | **2025-11-07** | **12 meses.** Reputación de 2025, sin mantenimiento |
| `adithya-s-k/omniparse` | GPL-3.0 | 7934 | **2025-12-12** | ~11 meses y GPL-3.0 |
| `allenai/olmocr` | Apache-2.0 | 19842 | **2026-03-25** | **8 meses, y es la licencia más limpia del plano.** Dormido ≠ malo: fijar versión y seguir |
| `axa-group/Parsr` | Apache-2.0 | 6174 | **2026-03-20** | 8 meses. Referencia de arquitectura, no base viva |

### Tres slugs canónicos corregidos — y una corrección de método

`mendableai/firecrawl` → **`firecrawl/firecrawl`** · `explodinggradients/ragas` →
**`vibrantlabsai/ragas`** · `chonkie-inc/chonkie` → **`feyninc/chonkie`**.

**Los tres slugs viejos responden `LIVE` a `git ls-remote`** (GitHub mantiene los redirects de
renombre) y **los tres dan 422 en el índice de búsqueda**. Por lo tanto: **`ls-remote` prueba que
una URL funciona, no que sea la canónica.** Para canonicalidad hay que cruzar con
`search/repositories`. Es una corrección al método de verificación que esta KB venía usando desde
el pase 4, y vale para todos los pases futuros.

### Trampa transitiva: `pymupdf/PyMuPDF` (11 183★, **AGPL-3.0**, vivo)

Es la dependencia de PDF más usada del ecosistema y es AGPL-3.0. **Aparece por debajo de otras
librerías**, no en el repo que se eligió. Hay que buscarlo en el árbol de dependencias. Una
auditoría que mire sólo las licencias de los repos elegidos **no lo va a ver**.

---

## 2026-11-23 — pase 7 *(segundo pase del día; el pase 6 cerró a las 14:58 UTC)*

**Qué se midió:** el **plano de costo**, por primera vez en siete pases. Barrida por consultas
cortas (`ai gateway`, `llm proxy`, `semantic cache`, `finops`, `token counting`) después de que
la consulta larga `llm cost budget stars:>=150` devolviera **2 resultados**. Existencia por
`git ls-remote`, métricas por `search/repositories`, licencias leídas del archivo **y de los
subdirectorios** — regla nueva, ver abajo.

### Línea base nueva: reducción de tokens en el borde

**Primera medición de esta categoría. No hay serie histórica: estos son los valores de partida.**
Lo notable no es que sean nuevos —tres de los cuatro se crearon en enero/febrero de 2026— sino
que **esta KB llevaba seis pases sin verlos**, con ~380 000★ combinadas.

| Repo | Licencia (archivo) | Stars 2026-11-23 | Creado | Último push | Lenguaje |
|------|--------------------|------------------|--------|-------------|----------|
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Apache-2.0 (202 líneas) | **122344** | 2026-04-04 | 2026-11-23 | Go |
| [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) | MIT | **89783** | 2026-02-13 | 2026-11-23 | TypeScript |
| [rtk-ai/rtk](https://github.com/rtk-ai/rtk) | **Apache-2.0 + BUSL-1.1 por directorio** | **87570** | 2026-01-22 | 2026-11-23 | Rust |
| [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | Apache-2.0 (190 líneas) | **80631** | 2026-01-07 | 2026-11-23 | Python |

**Las cuatro con push el mismo día que se midieron.** Y están compuestas entre sí: OmniRoute
declara apilar RTK + Caveman. **No es una categoría con cuatro competidores: es un stack.**

### Por qué el filtro de categoría los escondía

Tercer pase consecutivo en que el hallazgo grande viene de **arreglar la consulta, no de que
aparezca algo nuevo**. Ninguno de los cuatro se describe como "cost", "budget" ni "finops":
se describen como *proxy*, *gateway*, *compression* y —literalmente— *"why use many token when
few token do trick"*. La categoría existía; el vocabulario de búsqueda era el equivocado.

### Capas 2–4: gateway, caché y atribución

| Repo | Licencia (archivo) | Stars | Último push | Capa |
|------|--------------------|-------|-------------|------|
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT + carve-out `enterprise/` | 63769 | 2026-11-23 | Gateway / tope de gasto |
| [QuantumNous/new-api](https://github.com/QuantumNous/new-api) | **AGPL-3.0** (34522B) | 52399 | 2026-11-22 | Gateway + contabilidad de costo |
| [songquanpeng/one-api](https://github.com/songquanpeng/one-api) | MIT | 37466 | ⚠️ 2026-01-09 | Gateway (dormido 10 meses) |
| [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | MIT (1067B) | 13433 | 2026-11-20 | Gateway |
| [infracost/infracost](https://github.com/infracost/infracost) | Apache-2.0 | 12631 | 2026-11-23 | Costo en el PR |
| [tensorzero/tensorzero](https://github.com/tensorzero/tensorzero) | Apache-2.0 | 11697 | 🪦 2026-06-11 | LLMOps — ❌ **ARCHIVADO**, corregido en el pase 11 (antes: "dormido 5 meses") |
| [maximhq/bifrost](https://github.com/maximhq/bifrost) | Apache-2.0 (201 líneas) | 9966 | 2026-11-23 | Gateway + caché semántica |
| [zilliztech/GPTCache](https://github.com/zilliztech/GPTCache) | MIT (1067B) | 8235 | 2026-09-22 | Caché semántica |
| [katanemo/plano](https://github.com/katanemo/plano) | Apache-2.0 | 7119 | 2026-10-24 | Proxy sobre Envoy |
| [opencost/opencost](https://github.com/opencost/opencost) | Apache-2.0 (`master`) | 6829 | 2026-11-20 | Atribución K8s |
| [Helicone/helicone](https://github.com/Helicone/helicone) | Apache-2.0 (201 líneas) | 6293 | 2026-11-17 | Costo por request |
| [aurelio-labs/semantic-router](https://github.com/aurelio-labs/semantic-router) | MIT (1066B) | 4044 | 2026-11-22 | Ruteo semántico |
| [algorithmicsuperintelligence/optillm](https://github.com/algorithmicsuperintelligence/optillm) | Apache-2.0 | 4343 | 2026-11-16 | Proxy de inferencia |
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | Apache-2.0 | 2463 | 2026-11-23 | Medición / billing |
| [hystax/optscale](https://github.com/hystax/optscale) | Apache-2.0 (`LICENSE.md`) | 2257 | 2026-11-11 | FinOps multi-cloud |
| [AgentOps-AI/tokencost](https://github.com/AgentOps-AI/tokencost) | MIT (1064B) | 2004 | ⚠️ **2025-09-05** | Tabla de precios **dormida 14 meses** |
| [sustainable-computing-io/kepler](https://github.com/sustainable-computing-io/kepler) | Apache-2.0 | 1606 | 2026-11-23 | Energía por pod |
| [codefuse-ai/ModelCache](https://github.com/codefuse-ai/ModelCache) | Apache-2.0 (Ant Group) | 934 | ⚠️ **2025-06-30** | Caché semántica (dormida 17 meses) |
| [Han-1413141/dsh-cost-meter](https://github.com/Han-1413141/dsh-cost-meter) | MIT (`master`) | 751 | 2026-11-23 | Costo por sesión (DeepSeek Harness) |
| [redis/redis-vl-python](https://github.com/redis/redis-vl-python) | MIT (1067B) | 436 | 2026-11-23 | Caché semántica (librería) |
| [simonw/ttok](https://github.com/simonw/ttok) | Apache-2.0 | 411 | 2026-10-09 | Conteo de tokens en shell |
| [FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec](https://github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec) | **CC-BY-4.0** (documento) | 332 | 2026-11-23 | Vocabulario estándar |

### La rama APAC del plano de costo — señal regional, no anécdota

Cuatro de las piezas de costo salen del ecosistema chino y **ninguna es un puerto de algo
occidental**: `new-api` (52399★, AGPL-3.0, el gateway más completo de la capa),
`one-api` (37466★, su antecesor dormido), `codefuse-ai/ModelCache` (Ant Group) y
`dsh-cost-meter` (751★, creado 2026-08-13, **UI bilingüe EN/中文**, mide cuotas de plan de
coding además de tokens). Es consistente con la tendencia 7 de esta KB —la novedad ya no sale
sólo de EE.UU.— y agrega el porqué: **donde el token es más barato, la herramienta que mide el
token aparece antes.** Ver `intel/market.md` → APAC.

### Dos muertes y una tabla de precios peligrosa

- **`AgentOps-AI/tokencost` (2004★, MIT): sin push desde 2025-09-05.** Es una tabla de precios
  por modelo. En 2026 los precios se movieron en los dos sentidos (bajas chinas de mayo,
  subidas reportadas de agosto). **Una tabla de precios dormida no falla con un error: devuelve
  un número con cara de exacto.** Es el repo más riesgoso que mide este pase.
- **`codefuse-ai/ModelCache`: 17 meses sin push.** La caché semántica como producto se está
  apagando, y hay una razón técnica medida: no aplica a tool calls con estado.
- **`lm-sys/RouteLLM` (5728★, Apache-2.0): sin push desde 2024-08-10.** El repo canónico de
  ruteo de costo-calidad lleva **más de dos años dormido** y por eso **no entró** a
  `repos/foundations.md`. Su función la absorbieron los gateways.

### Nota de método: la regla de licencias cambió este pase

`rtk-ai/rtk` tiene badge Apache-2.0 **y** archivo `LICENSE` Apache-2.0 en la raíz, **y las dos
cosas sub-declaran**: `engine/LICENSE` y `proxy/LICENSE` son BUSL-1.1 (Change Date 2030-09-09).
La regla vigente de esta KB era *"leé la licencia del archivo, no del badge"* y **no alcanza**.
Regla nueva: **buscar archivos de licencia en subdirectorios y leer la sección de licencia del
README**. Detalle completo y consecuencia para entregables en `repos/foundations.md`.

Segunda confirmación del mismo pase: `FOCUS_Spec` tiene la licencia en `license.md` **minúscula**
y su rama por defecto es **`working_draft`** — ni `main` ni `master`. La causa conocida de
`NOASSERTION` era "el archivo está en master y no en main"; **hay una tercera variante**.

---

## 2026-11-23 — pase 6

### Línea base nueva: el plano de aislamiento, política e identidad

**Primera medición de esta categoría en la KB.** No hay serie histórica contra la que comparar —
estos son los valores de partida, y es deliberado registrarlos como tales en vez de inventar un
movimiento. Licencias leídas del archivo, en la rama correcta.

| Repo | Licencia (archivo) | Stars 2026-11-23 | Último push | Capa |
|------|--------------------|------------------|-------------|------|
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | Apache-2.0 (11356B) | 39648 | 2026-11-23 | Cadena de suministro |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | **MIT** (1052B, sin carve-out) | 27586 | 2026-11-23 | Red-teaming / evals |
| [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | Apache-2.0 | 12508 | 2026-11-23 | Política |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | Apache-2.0 | 10139 | 2026-11-18 | Red-teaming de LLM |
| [anchore/syft](https://github.com/anchore/syft) | Apache-2.0 | 9955 | 2026-11-23 | SBOM |
| [superradcompany/microsandbox](https://github.com/superradcompany/microsandbox) | Apache-2.0 (11323B) | 9182 | 2026-11-23 | Aislamiento de ejecución |
| [openbao/openbao](https://github.com/openbao/openbao) | **MPL-2.0** (15956B) | 9156 | 2026-11-23 | Secretos |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | Apache-2.0 | 7638 | 2026-11-18 | Guardrails |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Apache-2.0 (`LICENSE.md` 653B) | 7557 | 2026-11-19 | Guardrails |
| [sigstore/cosign](https://github.com/sigstore/cosign) | Apache-2.0 | 6465 | 2026-11-22 | Firma de artefactos |
| [ossf/scorecard](https://github.com/ossf/scorecard) | Apache-2.0 | 5861 | 2026-11-23 | Due diligence de dependencias |
| [permitio/opal](https://github.com/permitio/opal) | Apache-2.0 (rama `master`) | 5527 | 2026-11-16 | Distribución de política |
| [e2b-dev/E2B](https://github.com/e2b-dev/E2B) | Apache-2.0 (11346B) | 14980 | 2026-11-23 | Aislamiento de ejecución |
| [dagger/container-use](https://github.com/dagger/container-use) | Apache-2.0 (10757B) | 4105 | 2026-11-14 | Aislamiento por agente |
| [stacklok/toolhive](https://github.com/stacklok/toolhive) | Apache-2.0 (11343B) | 2353 | 2026-11-23 | Aislamiento del plano MCP |
| [perplexityai/SPACE](https://github.com/perplexityai/SPACE) | Apache-2.0 (11370B) | 2152 | 2026-11-23 | microVM Firecracker |
| [cedar-policy/cedar](https://github.com/cedar-policy/cedar) | Apache-2.0 (10141B) | 1892 | 2026-11-20 | Autorización verificada formalmente |
| [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) | Apache-2.0 (11356B) | 1127 | 2026-11-19 | Auditoría MCP |
| [thunder-id/thunderid](https://github.com/thunder-id/thunderid) | Apache-2.0 (11356B) | 621 | 2026-11-23 | **Identidad de agentes** |

**Dos lecturas de esta tabla, y las dos son sobre el reparto, no sobre los totales.**

1. **18 de 19 son Apache-2.0 o MIT.** Es la categoría más permisiva que ha medido esta KB —
   lo contrario del plano de plataformas, donde la mitad de los repos más estrellados no son
   open source en sentido OSI. La única excepción es `openbao` (MPL-2.0, copyleft débil), y
   existe precisamente porque la alternativa propietaria (Vault, BUSL) empujó un fork OSI.
2. **La pirámide está invertida respecto del riesgo.** Lo que escanea *dependencias* tiene
   decenas de miles de estrellas; lo que **identifica al agente** tiene 621. **El eslabón más
   débil del plano de seguridad agentic es justo el que casi nadie construyó.**

> ⚠️ **Trampa de licencia de esta sección:** [semgrep/semgrep](https://github.com/semgrep/semgrep)
> (17 900★) es **LGPL-2.1** (`LICENSE` 26 525B en rama `master`, "GNU LESSER GENERAL PUBLIC
> LICENSE"), no Apache ni MIT. Sirve como herramienta separada en CI; **no se incorpora a un
> producto distribuible** sin análisis legal. Equivalente permisivo: Trivy.

### Protocolo: A2A entra a la KB, y el spec se lee aparte de los servers

| Repo | Licencia | Stars | Último push | Dato nuevo |
|------|----------|-------|-------------|-----------|
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | Apache-2.0 (11357B) | **26642** | 2026-11-20 | **v1.0 bajo Linux Foundation el 2026-04-09**; en **agosto de 2026 pasó a la Agentic AI Foundation**, la misma casa que MCP. >150 organizaciones. **MCP conecta un agente a herramientas; A2A conecta agentes entre sí** — la frase que conviene usar en una propuesta. Caveat medido: el análisis independiente coincide en que su despliegue real en producción es **mucho menor** que el de MCP. |
| [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol) | en transición MIT→Apache | **9755** | 2026-11-23 | **El spec, no los servers.** Lo que define la revisión `2026-07-28`: autorización **opcional**, y si se usa, el server HTTP es un **resource server OAuth 2.1** con RFC 8707 / 9728 / 9207 y step-up authorization; **Dynamic Client Registration deprecada** a favor de Client ID Metadata Documents. Varias fuentes secundarias afirman que OAuth es obligatorio: **no lo es.** Leer el repo. |

### Delta de infraestructura a 48h (2026-11-21 → 2026-11-23)

Ventana corta: se corrió para detectar archivado y cambio de licencia, **no para proyectar
crecimiento**. Los movimientos son por construcción pequeños.

| Repo | 11-21 | 11-23 | Δ | Nota |
|------|-------|-------|---|------|
| [supabase/supabase](https://github.com/supabase/supabase) | 115212 | 115376 | +164 | |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | 97296 | 97403 | +107 | |
| [ollama/ollama](https://github.com/ollama/ollama) | 187793 | 187924 | +131 | |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | 69292 | 69371 | +79 | |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | 63639 | 63765 | +126 | **La API ahora reporta `NOASSERTION`** donde antes decía MIT. El carve-out de `litellm/enterprise/` se volvió visible para los escáneres automáticos del cliente. |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | 37686 | 37751 | +65 | **Mismo cambio: `MIT` → `NOASSERTION`.** Dos repos del set en la misma dirección en 48h: **el campo `license` de la API se está volviendo más conservador, no los proyectos más restrictivos.** Es un cambio de medición, no de licencia — y confundirlos sería exactamente el error que esta KB registra desde el ciclo de travel. |
| [evidentlyai/evidently](https://github.com/evidentlyai/evidently) | push 2026-09-29 | push **2026-09-29** | — | Casi 2 meses sin movimiento. El único de la sección de evals que se está quedando quieto. |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 92141 | 92188 | +47 | Plano, como el pase anterior. La licencia se mueve más que las estrellas. |

---

## 2026-11-21

Infraestructura con movimiento medible este ciclo. Comparación contra los valores que registró
el ciclo 4 de esta KB (2026-08-02), que nunca llegó al remoto.

| Repo | Licencia | Stars 2026-11-21 | Registrado ago-2026 | Movimiento | Lectura |
|------|----------|------------------|---------------------|-----------|---------|
| [ollama/ollama](https://github.com/ollama/ollama) | MIT | 187793 | 177.6k | +10.2k | Crecimiento estable. El default local sigue consolidándose. |
| [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | MIT | 156815 | 152.8k | +4.0k | **Sigue siendo el único constructor visual de agentes con licencia permisiva de verdad** (ver trampas en `verticals/solutions.md`). |
| [supabase/supabase](https://github.com/supabase/supabase) | Apache-2.0 | 115212 | 107.4k | +7.8k | |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | Apache-2.0 | 97296 | 87.9k | +9.4k | El serving de producción crece más rápido que el local. |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | MIT→Apache-2.0 | 92141 | 89.1k | +3.0k | Las estrellas se aplanan **mientras la licencia se mueve**: MCP pasó de crecer a gobernarse. |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | Apache-2.0 | 69292 | 62.3k | +7.0k | La memoria es la categoría de infra que más creció proporcionalmente. |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT + carve-out | 63639 | 55.4k | +8.2k | +15% en 3.5 meses. La neutralidad de proveedor se está comprando. |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | MIT | 52973 | 51.3k | +1.7k | Casi plano. RAG como categoría propia se está absorbiendo dentro de los agentes. |
| [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 | 41284 | 40.5k | +0.8k | Plano. |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | MIT | 39163 | 36.5k | +2.7k | |
| [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 | 35652 | 33.7k | +2.0k | Las bases vectoriales crecen despacio: la novedad se fue a memoria y contexto. |
| [backstage/backstage](https://github.com/backstage/backstage) | Apache-2.0 | 34894 | 34.0k | +0.9k | Plano en estrellas, pero es la pieza más reutilizada en los patrones de `compose/patterns.md`. |
| [temporalio/temporal](https://github.com/temporalio/temporal) | MIT | 24523 | 22.0k | +2.5k | |
| [grafana/grafana](https://github.com/grafana/grafana) | AGPL-3.0 | 78021 | 75.9k | +2.1k | Sigue AGPL-3.0: se despliega, no se incorpora. |
| [frappe/erpnext](https://github.com/frappe/erpnext) | GPL-3.0 | 41490 | 37.5k | +4.0k | |

**Observación del ciclo — la infraestructura entró en fase de consolidación.**
Ningún repo de infra creció más de ~16% en 3.5 meses, mientras los *agentes* nuevos sumaron
decenas de miles de estrellas en semanas (ver `agents/trending.md`). El stack base está
decidido; el movimiento está arriba, en harnesses, skills y control de costo.

**Lo nuevo en infra de este ciclo** (creado en los últimos 90 días):

| Repo | Licencia | Stars | Creado | Qué es |
|------|----------|-------|--------|--------|
| [yetone/magpie](https://github.com/yetone/magpie) | MIT | 39614 | 2026-09-23 | Ruteo de modelo por harness. Es infra, no agente: desacopla el harness del proveedor. |
| [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | MIT | 48956 | 2026-02-24 | Code intelligence local servido por MCP. |
| [microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer) | MIT | 7855 | 2026-10-13 | Control de costo black-box para coding agents. |

**Corrección de rumbo sobre el ciclo 4:** registró `continuedev/continue` como
"ARCHIVED — read-only — DO NOT USE". **Hoy mide `archived: false`, 36532★ y push 2026-11-20.**
No está archivado. Es el tipo de error que se propaga como verdad si no se re-mide.

---

## 2026-07-02 *(historia — conservada, con auditoría al 2026-11-21)*

> **Nota de integridad:** esta tabla era **idéntica** a la de `agents/trending.md` en el
> remoto — el pipeline escribía el mismo contenido en los dos archivos. Se conserva aquí por
> fidelidad histórica; la auditoría fila por fila está en `agents/trending.md` para no
> duplicar la medición.

| Nombre | Licencia registrada | Stars registrados | Estado 2026-11-21 (resumen) |
|--------|--------------------|-------------------|------------------------------|
| [Xbot-me/PulseDeploy](https://github.com/Xbot-me/PulseDeploy) | MIT | 0 | ✅ vivo, 1★ |
| margareteillfitting284/azure-monitoring-hub | ? | 0 | ❌ **MUERTO** |
| [raas-dev/configent](https://github.com/raas-dev/configent) | LGPL-3.0 | 19 | ✅ vivo, 19★ |
| [Moep90/agent-toolkit-for-kapitan](https://github.com/Moep90/agent-toolkit-for-kapitan) | Apache-2.0 | 0 | ✅ vivo, 0★ |
| [dynatrace-oss/dtctl](https://github.com/dynatrace-oss/dtctl) | Apache-2.0 | 160 | ✅ vivo; no re-medible (falso negativo de la API) |
| [zuke-build/zuke](https://github.com/zuke-build/zuke) | MIT | 19 | ✅ vivo, **49★** (2.6x) |
| [mrgeoffrich/mini-infra](https://github.com/mrgeoffrich/mini-infra) | MIT | 3 | ✅ vivo; no re-medible |
| Mehdiel7730/infra-ops | Apache-2.0 | 0 | ❌ **MUERTO** |
| [fhmy777/pi-hook-boundaries](https://github.com/fhmy777/pi-hook-boundaries) | ? | 0 | ✅ vivo, 0★, **sin licencia** |
| [Tongkatzu143/pi-essentials-suite](https://github.com/Tongkatzu143/pi-essentials-suite) | ? | 0 | ✅ vivo, 1★, **sin licencia** |

---
*Append-only. No reescribir las secciones de arriba: agregar una nueva fechada.*
