---
industry: technology
region: Global
updated: 2026-12-24
---

# 🎯 Agentes AI — Technology

> Agentes y harnesses open source para ingeniería de software. Foco: MIT / Apache 2.0 / BSD.
> **Toda fila re-verificada el 2026-11-23** (pases 6 y 10): existencia por `git ls-remote`, estrellas /
> `pushed_at` / `archived` por `search/repositories`, y **licencia leída del archivo de licencia**,
> no del badge ni del campo de la API. **64 filas reales, cero filas de ejemplo** (32 del pase 6 + 8 del pase 9 + 6 del pase 10 + 11 del pase 11 + **6 del pase 12**; una fila lista dos repos).
>
> **Pase 12 (2026-11-23, séptimo pase del día): 6 filas nuevas, y la más grande tiene 234★ — eso
> es el hallazgo, no un defecto del muestreo.** Este pase midió el plano del **código legado**
> (COBOL, mainframe, modernización), ausente de esta KB hasta hoy: `COBOL`, `mainframe`,
> `modernization` tenían **0 menciones** en los 9 archivos. **Asimetría medida: entender el código
> legado tiene un repo de 152 472★ ([graphify](https://github.com/Graphify-Labs/graphify),
> Apache-2.0, en `repos/foundations.md`); migrarlo tiene uno de 234★. 651x** — y el mercado
> (USD 27 460 M en 2026, 43,64% mainframe y mid-range) está del lado chico.
>
> **Decisión de clasificación, declarada:** las cuatro máquinas de grafo de código del plano
> (graphify 152 472★, Understand-Anything 93 776★, codegraph 78 507★, code-graph-rag 5 402★) **NO
> entran en este archivo** aunque sumen ~330 000★: **no deciden nada, construyen un grafo.** Van a
> `repos/foundations.md`. Llamarlas agentes infla este archivo y miente sobre la forma del
> ecosistema, **que es justamente el hallazgo del pase: en el plano de legado lo grande no es
> agente, y lo que es agente es un sample.**
>
> **Y el dato que ordena el plano, de fuente primaria (README de Legacy-Bench, Apache-2.0, 21★):
> arreglar bugs ≈ 2x implementar ≈ 2x migrar, y en el 97% de los fallos el agente cree que
> resolvió la tarea.** Migrar es la peor categoría de las tres y es lo que el cliente compra.

> **Pase 11 (2026-11-23, sexto pase del día): barrido de verificación completo de la KB —
> 251 URLs de repo, las 251 vivas, cero 404.** Las 47 filas previas siguen vivas, **las 47 licencias
> coinciden con el archivo leído** y la deriva máxima de estrellas en ~1 h fue **+286** (`morluto/rea`):
> nada que reescribir. **Lo que cambió este pase no son las filas viejas: son 9 filas nuevas y dos
> trampas de licencia que caen justo encima del plano que el pase 10 declaró vacío.**
>
> **Las 28 filas del pase anterior siguen vivas: cero muertes en 48h.** Lo que cambió este pase
> son **4 agregados**, y uno de ellos es grande: `NousResearch/hermes-agent` con **265 593★** nunca
> había sido listado en esta KB. Era el tercer repo del vertical por estrellas y no estaba.

> **Nota del pase 9 (2026-11-23, cuarto pase del día): este archivo vuelve a crecer, y crece
> mucho — 8 filas nuevas, la mayor incorporación desde el pase 6.** El pase 9 midió el plano de
> **entrega** (del diff del agente al release) y, a diferencia de los pases 7 y 8, **encontró
> agentes ahí**: `opensre` (14 719★, *"the open-source agent for CI/CD reliability"*) y
> `HolmesGPT` (3 965★, **CNCF Sandbox**). **La conclusión de los dos pases anteriores —"la
> infraestructura es pasiva, nada decide"— no se cumple en este plano, y la tendencia 23 queda
> corregida en `intel/trends.md` en vez de repetida.**
>
> Y volvió a aparecer el modo de falla de método del pase 6: **`alibaba/open-code-review`, con
> 55 640★, nunca había estado listado.** Es el agente de code review más grande del vertical, es
> Apache-2.0, es de Alibaba y su arquitectura es **híbrida —pipelines determinísticos + agente
> LLM—**, que es exactamente la forma correcta contra el dato central del pase: **el código que
> los modelos escriben peor es el de infraestructura y CI/CD** (IOActive, mayo 2026). Lo mismo con
> `pbakaus/impeccable` (115 489★). **Dos repos de seis cifras y cinco cifras altas invisibles para
> la consulta "coding agent": el filtro de categoría sigue siendo el principal productor de
> ausencias de esta KB, y van tres pases seguidos.**
>
> La tercera incorporación es documental: **`PR-Agent` cambió de dueño y de licencia dos veces, y
> las dos aflojando** (AGPL-3.0 → Apache-2.0 → MIT), con el slug canónico ahora en
> `The-PR-Agent/pr-agent`. **Es el primer contraejemplo medido de la tendencia 8** ("la mitad del
> vertical no es open source y se lista como si lo fuera"): acá el movimiento fue hacia afuera del
> vendor, no hacia adentro.
>
> **No se re-midieron las 32 filas del pase 6**, por la misma razón que en los pases 7 y 8: a un
> día de distancia se mide ruido, no serie. Las 32 siguen publicadas con la fecha de su medición.
>
> **Nota del pase 7 (2026-11-23, segundo pase del día):** este archivo **no se re-midió** en el
> pase 7. Las 32 filas de abajo se verificaron a las 14:58 UTC de hoy en el pase 6; volver a
> medirlas una hora después da ruido, no serie. El pase 7 agregó un plano distinto —**costo**—
> que es infraestructura y vive en [`repos/foundations.md`](../repos/foundations.md). Ahí están
> los cuatro repos de reducción de tokens (~380 000★ combinadas) que esta KB no tenía, y la
> trampa de licencia de `rtk` (Apache-2.0 en la raíz, **BUSL-1.1 en `engine/` y `proxy/`**) que
> obliga a cambiar cómo esta KB lee licencias. La skill `caveman` (122 344★) se registra en
> [`agents/trending.md`](./trending.md), que es el archivo que sigue agentes **y skills**.
> **No se agregaron filas acá: no se encontraron agentes nuevos en el eje de costo, y padear la
> tabla sería peor que dejarla como está.**

> **Nota del pase 8 (2026-11-23, tercer pase del día):** tampoco se re-midió este archivo, por la
> misma razón, **pero sí se controlaron los 5 repos más grandes para descartar una muerte o un
> archivado silencioso: cinco de cinco vivos, MIT, sin archivar y creciendo** (`rea` 475 232,
> `openclaw` 395 088, `superpowers` 324 811, `hermes-agent` 265 607, `orca` 134 179). El detalle
> está en [`agents/trending.md`](./trending.md).
>
> El pase 8 midió el plano de **contexto** —cómo entra el material del cliente: parsers, OCR,
> crawlers, pipelines de RAG y evaluación de recuperación— y encontró **30 repos con 1 216 377★
> combinadas que esta KB nunca había listado**, la ausencia más grande de su historia. **Ninguno
> es un agente**, y eso es el hallazgo: `document ingestion agent stars:>=1000` devuelve **0**.
> Todo el plano es pasivo —parsea, chunkea, indexa— y **nada decide qué ingerir ni qué re-parsear**.
> Es la misma forma de brecha que el pase 7 midió en costo. Las 30 filas viven en
> [`repos/foundations.md`](../repos/foundations.md), sección 📥. **Cero filas nuevas acá, y siguen
> siendo 32: no hay agentes en este eje y disfrazar librerías de parsing de agentes sería mentir
> sobre la forma del ecosistema.**

> **Nota del pase 10 (2026-11-23, quinto pase del día): 6 filas nuevas, 47 reales, cero de
> ejemplo.** El pase 10 midió el plano de **ejecución** —dónde corre el agente y **de parte de
> quién actúa**—, que el pase 6 había abierto en `repos/foundations.md` con 12 repos y 4 capas.
> Medido con consultas contables, el plano **está torcido**: `agent sandbox stars:>=500` devuelve
> **75**, y `agent permission policy stars:>=500` devuelve **0**. Sobran jaulas, aparecieron
> escáneres —el más grande de todo el plano es **`NVIDIA/SkillSpector`, 27 409★**, y nunca había
> estado acá— y **falta exactamente lo del medio: quién decide, en el momento de la llamada, si
> este agente puede hacer esta cosa.**
>
> Las 6 filas que entran a *este* archivo son las que **deciden o actúan** (escáneres, firewall de
> egreso, toolkit de política, meta-harness); las **23 piezas de infraestructura** del pase
> —jaulas, gateways, motores de autorización, identidad— viven en
> [`repos/foundations.md`](../repos/foundations.md), sección 🔒, porque son infraestructura y
> llamarlas agentes sería repetir el error que este archivo documenta desde el pase 6.
>
> **Y entra `omnigent-ai/omnigent` (11 507★, Apache-2.0), que es un meta-harness —orquesta Claude
> Code, Codex y otros— y nunca había sido listado.** Vuelve a pasar lo del pase 6 y el 9: el repo
> grande que falta no aparece buscando "agente", aparece buscando la *capa*.

> **El hallazgo del pase 11 corrige un método, no un dato.** El pase 10 cerró diciendo que en el
> plano de *decidir durante la ejecución* hay **"cero producto agentic"**, y lo sostuvo con
> `agent egress firewall in:name,description stars:>=200` → **1**. La consulta era demasiado
> angosta. **`agent firewall in:name,description stars:>=200` devuelve 11**, y nueve de los diez
> repos medidos fueron **creados en 2026**: la categoría no estaba vacía, estaba recién nacida y
> buscada por el nombre equivocado.
>
> **Y el filtro que importa no es el técnico, es el de licencia: los dos repos más grandes del
> plano quedan afuera.** `hardenrun/aif` (1 963★) es un **binario propietario en beta** con
> mecanismo de recall remoto, y `FailproofAI/failproofai` (10 135★) es **MIT + Commons Clause**,
> cuya definición de "Sell" incluye literalmente *"fees for hosting or consulting/support
> services"* — **el modelo de negocio de Globant**. Lo usable del plano empieza en 1 122★ y es
> todo Apache-2.0 o MIT limpio. Ver trampas del pase 11.

## Harnesses y agentes de codificación

| Nombre | Repo | Licencia | Stars | Último push | Descripción |
|--------|------|----------|-------|-------------|-------------|
| rea | [morluto/rea](https://github.com/morluto/rea) | MIT | 475098 | 2026-11-23 | Reverse engineering con agentes, desde comportamiento de app hasta binarios nativos. **El repo más estrellado del vertical.** Doble uso: encaja en security research, no en todo engagement. |
| OpenClaw | [openclaw/openclaw](https://github.com/openclaw/openclaw) | MIT | 395084 | 2026-11-23 | Agente personal que corre sobre apps de chat. El slug canónico es `openclaw/openclaw` (ex-Clawdbot). |
| superpowers | [obra/superpowers](https://github.com/obra/superpowers) | MIT | 324726 | 2026-11-03 | Framework de agent skills **+ metodología de SDLC**. Vende el proceso, no el modelo: subagent-driven development. Sin push en 20 días — el único del top-5 que no se movió hoy. |
| ECC | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT | 309341 | 2026-11-23 | Optimización de performance del harness: skills, memoria, seguridad. **Explícitamente multi-harness** (Claude Code, Codex, Opencode, Cursor). |
| **hermes-agent** | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | MIT | **265593** | 2026-11-23 | **NUEVO EN ESTA KB — y es el #3 del vertical por estrellas.** Agente de propósito general de Nous Research, Python, liberado el 2026-02-25. `LICENSE` leído: MIT real (1069B). Que una KB de technology en su sexto pase no lo tuviera listado es el hallazgo de método de este ciclo: **las búsquedas de "coding agents" no lo devuelven porque no es un coding agent**, y el filtro de la categoría escondió el tercer repo más grande del vertical. |
| opencode | [anomalyco/opencode](https://github.com/anomalyco/opencode) | MIT | 228756 | 2026-11-23 | El coding agent open source. **`sst/opencode` y `anomalyco/opencode` comparten HEAD SHA → es un RENAME, no un fork.** Usar este slug: `sst/opencode` está excluido de la API de búsqueda. |
| ultraworkers/claw-code | [ultraworkers/claw-code](https://github.com/ultraworkers/claw-code) | MIT | 194730 | 2026-11-23 | **No es base de entrega** — ver trampas. Se mantiene en la tabla solo porque aparece en todo ranking externo. **Único repo del set que PERDIÓ estrellas** (194754 → 194730, −24 en 48h). |
| cc-switch | [farion1231/cc-switch](https://github.com/farion1231/cc-switch) | MIT | 156614 | 2026-11-23 | Desktop todo-en-uno para gestionar múltiples harnesses y proveedores. Que exista con 156k★ **es la evidencia de que nadie se casa con un solo harness.** |
| codex | [openai/codex](https://github.com/openai/codex) | Apache-2.0 | 136215 | 2026-11-23 | Coding agent de terminal de OpenAI. El CLI es Apache-2.0; la app de escritorio **no** es open source. |
| **orca** | [stablyai/orca](https://github.com/stablyai/orca) | MIT | **134037** | 2026-11-23 | **Flota de agentes con tu propia suscripción** (Claude Code, Codex, Grok). Cada agente en su propio git worktree, disparable desde Slack / Linear / GitHub. **El crecimiento más violento que mide esta KB: 35 500★ en agosto (ciclo 4) → 134 037★ hoy, 3.8x en 3 meses.** El ciclo 5 no lo listó. Es la pieza correcta para migraciones paralelas multi-repo. |
| **paperclip** | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | MIT | **116192** | 2026-11-23 | **NUEVO.** Server Node.js + UI React que **orquesta un equipo de agentes para operar un negocio**. Postgres embebido, soporte Docker, suite de tests, >2700 PRs mergeados: es herramienta, no demo. `LICENSE` en rama `master` (no `main`) — MIT real, 1068B. La capa "management de agentes" que faltaba entre harness y workflow. |
| **impeccable** | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | **115489** | 2026-11-23 | **NUEVO.** *"The design vocabulary for your coding agent… **catch AI slop before it ships**"*. Rust. **No es un agente ejecutable: es un paquete de vocabulario y skills de revisión**, el análogo de `superpowers` para el eje diseño/calidad, y se lista con el mismo criterio con que se lista aquél. Que un repo de 115k★ no estuviera en esta KB al noveno pase repite el patrón de `hermes-agent`: **el filtro "coding agent" no lo devuelve.** |
| browser-use | [browser-use/browser-use](https://github.com/browser-use/browser-use) | MIT | 121834 | 2026-11-22 | El acceso de agentes al browser más usado del ecosistema. |
| claude-mem | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | Apache-2.0 | 119236 | 2026-11-23 | Contexto persistente entre sesiones: captura, comprime e inyecta. Multi-harness. |
| gemini-cli | [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | Apache-2.0 | 109021 | 2026-11-23 | Agente de terminal de Google. Cliente abierto, backend cerrado. |
| Scrapling | [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | **BSD-3-Clause** | 105217 | 2026-11-23 | Framework de scraping con MCP server. La licencia BSD es la más permisiva del set. |
| OpenHands | [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) | MIT | **94.1k (página)** | — | Ingeniero de software autónomo, el más maduro del segmento open source. `LICENSE` leído: MIT (1095B). **Excluido de `search/repositories`** (séptima confirmación del patrón); la cifra viene de la página pública y hoy es exacta a un decimal, no una aproximación heredada. |
| Strix | [usestrix/strix](https://github.com/usestrix/strix) | Apache-2.0 | 77205 | 2026-11-22 | Pentesting agentic: encuentra y corrige vulnerabilidades. Categoría nueva: 46.6k (ago) → 77.2k. |
| Cline | [cline/cline](https://github.com/cline/cline) | Apache-2.0 | 71844 | 2026-11-23 | Agente de codificación en el IDE, con SDK. |
| CrewAI | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | MIT | 61198 | 2026-11-23 | Orquestación multiagente por roles. El framework multiagente más adoptado. |
| chrome-devtools-mcp | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Apache-2.0 | 58974 | 2026-11-23 | Chrome DevTools expuesto a agentes por MCP. **Mantenido por el equipo de DevTools**, no por un tercero. |
| goose | [block/goose](https://github.com/block/goose) | Apache-2.0 | **56.9k (página)** | — | Agente extensible de Block, donado a la Agentic AI Foundation (Linux Foundation). `LICENSE` leído: Apache-2.0 (11340B). Mismo caso que OpenHands: vivo por `ls-remote`, excluido de la API de búsqueda. |
| **open-code-review** | [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | Apache-2.0 | **55640** | 2026-11-23 | **NUEVO — y es el agente de review más grande del vertical.** Go, de Alibaba, *"battle-tested at Alibaba's scale"*. **Arquitectura híbrida y ese es el punto: pipelines determinísticos + agente LLM**, con comentarios a nivel de línea y un ruleset multi-lenguaje propio (NPE, thread-safety, XSS, SQL injection). Compatible con APIs de OpenAI y Anthropic. **Es la respuesta de ingeniería al dato de IOActive**: lo determinístico atrapa lo que el modelo escribe mal, el modelo explica el resto. Evidencia **APAC** fuerte y de primera línea. |
| nanobot | [HKUDS/nanobot](https://github.com/HKUDS/nanobot) | MIT | 50287 | 2026-11-23 | Agente personal liviano, self-hosted. Laboratorio HKU (APAC). |
| aider | [Aider-AI/aider](https://github.com/Aider-AI/aider) | Apache-2.0 | 50226 | **2026-05-22** | AI pair programming en terminal. **Seis meses exactos sin push** (medido dos pases seguidos, misma fecha): excelente referencia, **no una dependencia que se mueva**. |
| codebase-memory-mcp | [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | MIT | 49067 | 2026-11-21 | Code intelligence local para agentes vía MCP. |
| LangGraph | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | MIT | 45307 | 2026-11-22 | Grafos de estado para agentes. Donde van los checkpoints y el human-in-the-loop. |
| Agno | [agno-agi/agno](https://github.com/agno-agi/agno) | Apache-2.0 | 43268 | 2026-11-23 | Runtime de agentes multimodal, foco en latencia. |
| Continue | [continuedev/continue](https://github.com/continuedev/continue) | Apache-2.0 | 36542 | 2026-11-23 | Coding agent open source. **No está archivado** (el ciclo 4 lo registró como "ARCHIVED — DO NOT USE"; `archived: false` confirmado por segundo pase consecutivo). |
| code-review-graph | [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph) | MIT | 32913 | 2026-11-16 | Grafo de intelligence de código para MCP/CLI: reduce contexto en reviews de repos grandes. |
| agent-desktop | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | Apache-2.0 | 26293 | 2026-11-23 | Computer-use por árbol de accesibilidad del SO, no por píxeles. **El de mayor velocidad relativa del set: +461★ en 48h.** |
| pydantic-ai | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | MIT | 21351 | 2026-11-23 | Agentes con salida tipada y validada. La puerta de entrada cuando el requisito es "que no alucine el schema". |
| SWE-agent | [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | MIT | 20855 | 2026-11-16 | Agente académico de resolución de issues (Princeton). La referencia reproducible. |
| **PR-Agent** | [The-PR-Agent/pr-agent](https://github.com/The-PR-Agent/pr-agent) | **MIT** (1070B, © 2026 The PR Agent) | **16593** | 2026-11-23 | **NUEVO, y con la historia de licencia más limpia que midió esta KB.** Revisor de PRs. **Tres slugs comparten HEAD** (`Codium-ai` → `qodo-ai` → `The-PR-Agent`) y la licencia recorrió **AGPL-3.0 (v0.35.0) → Apache-2.0 (v0.36.0–v0.39.0) → MIT (v0.40.0 en adelante)**: dos relicenciamientos, **los dos aflojando**. Su propia descripción marca la separación: *"The Original Open-Source PR Reviewer. **This project is not the Qodo free tier.**"* Usar el slug `The-PR-Agent`. |
| **opensre** | [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | Apache-2.0 | **14719** | 2026-11-23 | **NUEVO — y es el que rompe el patrón de dos pases.** *"The open-source agent for CI/CD reliability"*. Los pases 7 y 8 cerraron diciendo que la infraestructura es pasiva; **en el plano de entrega eso es falso: hay un agente de 14.7k★ cuyo trabajo es la confiabilidad del pipeline.** Es la pieza que mira el CI que el agente de código acaba de modificar. |
| **plannotator** | [backnotprop/plannotator](https://github.com/backnotprop/plannotator) | **Apache-2.0 *o* MIT** (doble licencia: `LICENSE-APACHE` + `LICENSE-MIT`; la API sólo reporta Apache) | **14626** | 2026-11-23 | **NUEVO. No es un agente: es la consola del humano que supervisa agentes** — planear, anotar, revisar código y devolver todo el feedback de una. Se lista acá porque esta KB sostiene desde el pase 4 que **sin superficie de human-in-the-loop no hay producción**, y ésta es la primera pieza medida que la cubre de punta a punta. **Doble licencia: el cliente puede elegir MIT**, dato que el campo de la API esconde. |
| **hunk** | [modem-dev/hunk](https://github.com/modem-dev/hunk) | MIT (1068B) | **9880** | 2026-11-22 | **NUEVO.** *"Review-first terminal diff viewer for agentic coders"*. Herramienta, no agente. Resuelve un problema concreto y creciente: **cuando una flota de agentes abre diez PRs por hora, el cuello de botella es el ojo humano sobre el diff.** |
| **Orkas** | [Orkas-AI/Orkas](https://github.com/Orkas-AI/Orkas) | MIT | **9555** | 2026-11-23 | **NUEVO.** App de escritorio **local-first** (macOS/Windows): un agente "Commander" descompone objetivos y coordina 16 especialistas internos **más** CLIs externos (Claude Code, Codex). Datos en la máquina por defecto. **Es la única pieza del set diseñada para el requisito "nada sale del equipo"** — relevante directo para EMEA soberano y para cliente regulado. |
| claude-code-security-review | [anthropics/claude-code-security-review](https://github.com/anthropics/claude-code-security-review) | MIT | 7063 | **2026-02-11** | GitHub Action de revisión de seguridad. **Dormido 9+ meses**: útil como patrón de Action, no como herramienta mantenida. |
| **HolmesGPT** | [HolmesGPT/holmesgpt](https://github.com/HolmesGPT/holmesgpt) | Apache-2.0 (`master`, 10 209B) | **3965** | 2026-11-23 | **NUEVO. Agente de SRE y es proyecto Sandbox de la CNCF** — respaldo de fundación, no de vendor. Investiga alertas y responde "¿por qué se rompió esto?" contra la observabilidad existente. **Es el otro extremo del plano de entrega**: `opensre` cuida el pipeline, HolmesGPT cuida lo que ya está corriendo. |
| **twinny** | [twinnydotdev/twinny](https://github.com/twinnydotdev/twinny) | MIT | **3708** | 2026-11-21 | **NUEVO.** Asistente de codificación para VS Code —agente, autocompletado, chat, ediciones y reviews— con **modelos locales u hospedados**: *"Your models, your infrastructure"*. Chico, pero **es de los pocos del set que se instala en un entorno sin salida a internet**, que es el requisito de EMEA soberano y de cliente regulado. |
| **SkillSpector** | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0 (10 782B) | **27409** | 2026-11-22 | **NUEVO y el más grande del plano de ejecución por casi 2x.** Escáner de **skills de agentes**: vulnerabilidades, patrones maliciosos, problemas de seguridad. De NVIDIA, la misma org que `garak`: hoy tienen el escáner del modelo **y** el escáner de la skill. Creado 2026-03-21. **Entra en este archivo y no en foundations porque decide: aprueba o rechaza un artefacto antes de que el agente lo instale.** |
| **omnigent** | [omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent) | Apache-2.0 (10 173B) | **11507** | 2026-11-23 | **NUEVO.** Framework de agentes y **meta-harness**: orquesta Claude Code, Codex y otros harnesses bajo una interfaz. Creado 2026-06-11 y ya en cinco cifras. **Nunca había sido listado en esta KB** — es la categoría de `stablyai/orca` pero por harness en vez de por worktree. |
| **sandcastle** | [mattpocock/sandcastle](https://github.com/mattpocock/sandcastle) | MIT (1 068B) | **9247** | 2026-11-18 | **NUEVO.** Orquesta agentes de codificación **sandboxeados** desde TypeScript: `sandcastle.run()`. Creado 2026-03-17. Es la capa de conveniencia sobre la jaula —no la jaula— y por eso es lo que un equipo de delivery escribe primero. |
| **agent-governance-toolkit** | [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit) | **MIT** (1 074B) | **6598** | 2026-11-23 | **NUEVO, y el único repo medido que junta política + identidad zero-trust + sandboxing de ejecución en un paquete.** De Microsoft y **MIT, no Apache** — inusual para algo de gobernanza. Es el contrapeso abierto más cercano a **Entra Agent ID** (propietario, GA abril 2026). Es *toolkit*, no servicio: se integra, no se despliega y listo. |
| **agent-scan** | [snyk/agent-scan](https://github.com/snyk/agent-scan) | Apache-2.0 (11 347B) | **3276** | 2026-11-23 | **NUEVO.** Escáner de agentes, MCP servers y skills, de un vendor de AppSec establecido. Relación con SkillSpector igual que la de `mcp-scan` con `mcp-scanner`: **cubren distinto y conviene correr los dos**. |
| **pipelock** | [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | Apache-2.0 (11 345B) | **1020** | 2026-11-23 | **NUEVO, y es el único que existe.** Firewall de egreso para agentes: escanea las llamadas mediadas y controla qué puede alcanzar el agente desde adentro de la jaula. `agent egress firewall stars:>=200` devuelve **1** — este. **Un sandbox sin control de egreso aísla el filesystem y deja la red abierta**, que es la mitad que exfiltra. |
| **AI-Infra-Guard** | [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | Apache-2.0 (11 362B) | **7622** | 2026-11-23 | **NUEVO y el más grande del plano de seguridad de agentes con licencia limpia.** Plataforma full-stack de **AI red teaming**: Agent Scan, Skills Scan y escaneo de MCP en un solo producto. Creado 2024-12-25 — **es el más maduro del set, no un repo de 2026**. De Tencent: **evidencia APAC de primera línea**, y la contraparte ofensiva de lo que `SkillSpector` hace defensivamente. |
| **agents-cli** | [google/agents-cli](https://github.com/google/agents-cli) | Apache-2.0 (11 357B) | **6397** | 2026-11-17 | **NUEVO.** CLI + skills que convierten cualquier asistente de codificación en experto en **crear, evaluar y desplegar skills**. De Google, creado 2026-04-08. Importa por el verbo del medio: **evaluar**. Es la pieza de tooling de lo que Gartner llama *eval-driven development* (ver tendencia 32). |
| **SkillEvaluator** | [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | Apache-2.0 (11 431B = Apache canónico + línea de copyright NVIDIA; cuerpo verificado sin modificar) | **4448** | 2026-11-23 | **NUEVO, y es la compuerta de calidad que faltaba antes del merge.** Corre **500+ reglas estáticas y patrones de detección sin necesidad de API key de LLM**, y además **mide el efecto real de una skill comparando corridas con y sin ella** — no opina, contrasta. Plantillas de CI reutilizables, spec [agentskills.io](https://agentskills.io/), paper arXiv 2608.20614. Creado 2026-06-24. **Con esto NVIDIA tiene las tres: el escáner del modelo (`garak`), el escáner de la skill (`SkillSpector`) y el evaluador de la skill.** |
| **cascadeflow** | [lemony-ai/cascadeflow](https://github.com/lemony-ai/cascadeflow) | MIT (1 067B) | **3921** | 2026-09-25 | **NUEVO.** Runtime **en cascada**: decide dentro del lazo del agente sobre **costo, latencia, calidad y política** a la vez. Es la única pieza medida que trata la decisión de política y la de costo como **la misma decisión**, que es lo que la receta 9 hace a mano. ⚠️ Sin push desde 2026-09-25 (~2 meses): vigilar. |
| **future-agi** | [future-agi/future-agi](https://github.com/future-agi/future-agi) | Apache-2.0 (11 308B) | **2289** | 2026-11-23 | **NUEVO.** Plataforma end-to-end para **evaluar, observar y mejorar** aplicaciones de LLM y agentes. Apache-2.0 sin carve-out: **sí se puede ofrecer gestionada**, al contrario de Arize Phoenix (Elastic License 2.0, ver trampas del pase 7). |
| **hol-guard** | [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) | Apache-2.0 (11 358B) | **1122** | 2026-11-23 | **NUEVO — y es el más grande del plano "durante" con licencia que Globant puede usar.** Se autodescribe como *antivirus y firewall para agentes*: bloquea tools riesgosas, acceso a secretos y prompt injection. Creado 2026-03-28. **Es el reemplazo vivo y permisivo de `protectai/llm-guard`** (archivado desde 2026-07-08) en la capa donde éste era la primera recomendación de todo listado. |
| **clawpatrol** | [denoland/clawpatrol](https://github.com/denoland/clawpatrol) | **MIT** (1 066B, © 2026 **Deno Land Inc**) | **1097** | 2026-11-20 | **NUEVO.** *"Security firewall for agents"*. Creado 2026-04-28. **El dato no es el tamaño, es el dueño: es de Deno Land Inc**, o sea respaldo corporativo de un runtime establecido y no un proyecto personal — la diferencia que decide si una pieza de seguridad se puede proponer a un cliente regulado. |
| **ironcurtain** | [provos/ironcurtain](https://github.com/provos/ironcurtain) | Apache-2.0 (11 342B) | **684** | 2026-11-20 | **NUEVO y es el de diseño más interesante del plano.** Runtime para agentes autónomos donde **la política se escribe como "constituciones" en inglés llano**, no como código de política. Creado 2026-02-21. **El propio repo pone un asterisco en la palabra "secure"** y enlaza la salvedad: honestidad de ingeniería que conviene citar, no esconder. Autor: Niels Provos. |
| **Adrian** | [secureagentics/Adrian](https://github.com/secureagentics/Adrian) | Apache-2.0 (11 358B) | **598** | 2026-10-21 | **NUEVO.** Herramienta de seguridad **en runtime**: monitorea y **controla** agentes, atrapando comportamiento malicioso mientras ocurre. Creado 2026-05-11. Chico, pero es de los pocos que dice *controlar* y no sólo *observar*. |
| **AEGIS** | [Justin0504/Aegis](https://github.com/Justin0504/Aegis) | **MIT** (1 066B, © 2024 AgentGuard) | **524** | 2026-10-31 | **NUEVO, y es la definición más limpia del plano que faltaba:** *"Every tool call. Intercepted. Classified. Blocked — **before it executes**"*. Trae **audit trail criptográfico, aprobaciones human-in-the-loop y kill switch** — los tres requisitos que esta KB sostiene desde el pase 4 y que ninguna pieza medida cubría junta. Paper arXiv 2603.12621 y cobertura de USC Viterbi (ago-2026): **respaldo académico, no sólo un repo**. Creado 2026-03-04. ✅ **Tiene `COMMERCIAL.md` y NO es un carve-out** — ver "casos limpios" abajo. |
| **OpenGuardrails** | [openguardrails/openguardrails](https://github.com/openguardrails/openguardrails) | Apache-2.0 (11 357B) | **372** | 2026-11-18 | **NUEVO.** Decide cada tool call **en la máquina, con reglas locales y sin red**, y sólo escala al modelo lo que una regla no puede resolver. Tres detalles que lo separan del resto: **distingue "inseguro" de "es tu decisión"** (una credencial saliendo a un host desconocido se rechaza sin preguntar; una compra se pregunta); **los secretos se reemplazan por placeholders antes de salir de la máquina** y el tool recibe el valor real sólo después de que la llamada fue permitida; y **una negativa no termina la tarea** — le dice al agente qué sí puede hacer. ⚠️ **Límite declarado por el propio repo: la API del modelo todavía no es pública**, así que hoy sólo la mitad de reglas locales es desplegable. Probado end-to-end contra Hermes, OpenClaw y DeepSeek Harness. |
| Legacy-Modernization-Agents | [Azure-Samples/Legacy-Modernization-Agents](https://github.com/Azure-Samples/Legacy-Modernization-Agents) | MIT | 234 | 2026-11-22 | **Pase 12.** Multiagente COBOL→Java/C# (Semantic Kernel / MS Agent Framework): análisis, conversión y mapa de dependencias. **Es el repo más grande de todo el plano de modernización de legado — con 234★.** `Legacy-Modernization-Agents` devuelve **151 repos**: el segundo tiene 21★ y 6 de los 20 primeros tienen 0★. **Punto de partida real, pero es un sample, no un producto.** |
| sample-ai-modernization-flow | [aws-samples/sample-ai-modernization-flow](https://github.com/aws-samples/sample-ai-modernization-flow) | **MIT-0** | 15 | 2026-11-23 | **Pase 12.** Flujo agentic de modernización de AWS. **MIT-0 = MIT sin requisito de atribución: la licencia más permisiva medida en esta KB.** Activo hoy. |
| prime-rl-dotnet-legacy-modernization | [mitkox/prime-rl-dotnet-legacy-modernization](https://github.com/mitkox/prime-rl-dotnet-legacy-modernization) | Apache-2.0 | 8 | 2026-08-09 | **Pase 12.** RL aplicado a modernización de .NET legacy. El único del plano que no es COBOL ni sample de hyperscaler. |
| agent-mesh-for-sw-modernization | [rh-ai-quickstart/agent-mesh-for-sw-modernization](https://github.com/rh-ai-quickstart/agent-mesh-for-sw-modernization) | MIT | 2 | 2026-11-23 | **Pase 12.** Malla de agentes de Red Hat para modernización. Activo hoy, 2★. |
| agent-mesh-code-understanding | [redhat-ai-americas/agent-mesh-code-understanding](https://github.com/redhat-ai-americas/agent-mesh-code-understanding) | MIT | 1 | 2026-09-17 | **Pase 12.** La variante de *comprensión* de la malla anterior. |
| cobol-modernization-agents | [fabioalvesalmeida/cobol-modernization-agents](https://github.com/fabioalvesalmeida/cobol-modernization-agents) | Apache-2.0 | **0** | 2026-10-22 | **Pase 12. El diseño correcto del plano, con cero estrellas y un mes de vida:** servicios Java sobre Kubernetes, **cada regla de negocio citada a sus líneas fuente**, revisión humana obligatoria y verificación de **equivalencia de comportamiento**. Creado 2026-10-21. **Se lista por la arquitectura, no por la tracción — y la tracción se declara: 0.** |


## ⚠️ Verificar antes de usar — trampas medidas

### Nuevas en el pase 11 (2026-11-23) — **las dos trampas caen encima del plano que hacía falta**

| Repo | Lo que parece | Lo que es realmente |
|------|---------------|---------------------|
| [FailproofAI/failproofai](https://github.com/FailproofAI/failproofai) | **10 135★**, el repo más grande que devuelve `agent runtime policy stars:>=100`; *"Observability and enforcement for AI agent harnesses"*; **la primera línea de su `LICENSE` dice literalmente `MIT License`** | **Es MIT + `Commons Clause License Condition v1.0`** (`LICENSE` 1 988B, leído completo; la API dice `NOASSERTION`, así que **ningún badge avisa y la primera línea del archivo engaña**). La cláusula prohíbe *"Sell"*, y su definición es explícita: *"practicing any or all of the rights granted… to provide to third parties, **for a fee or other consideration (including without limitation fees for hosting or consulting/support services** related to the Software), a product or service whose value derives, entirely or substantially, from the functionality of the Software"*. **Eso es la descripción de un engagement de Globant.** Es la trampa más consecuente que midió esta KB: no bloquea el SaaS multi-tenant como Dify o Airbyte — **bloquea la consultoría.** Licensor: ExosphereHost Inc. |
| [hardenrun/aif](https://github.com/hardenrun/aif) | **1 963★**, **el resultado más grande de `agent firewall stars:>=200`**, *"On device Firewall for Coding and Personal Agents"* — o sea, exactamente la pieza que el pase 10 declaró inexistente | **No es open source.** `LICENSE.txt` (7 872B, leído) es el **"AIF BETA LICENSE AGREEMENT — Version 1.0 Beta"** de VizopsAI, Inc.: licencia **revocable, no transferible, no sublicenciable, sólo en forma de binario (object-code)**, para evaluación interna durante el beta. Prohíbe **proveerlo como servicio hosteado o gestionado a terceros** y **usarlo para construir un producto competidor**, y el acuerdo documenta un **mecanismo de recall de versiones** (`RECALL.md`): el proveedor puede retirar la versión que el cliente está corriendo. **Y el segundo hallazgo: se autodescribe como *"local, pre-execution security tool"*** — ni siquiera es la pieza del *durante*. El repo más grande del plano no es ni abierto ni del plano. |
| [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | **117 079★** y push de hoy; por estrellas entraría entre los 15 repos más grandes de todo el vertical | **AGPL-3.0** (`LICENSE` 34 523B, leído: *"GNU AFFERO GENERAL PUBLIC LICENSE Version 3"*). Alternativa local a ElevenLabs (clonado y diseño de voz, doblaje). **Copyleft fuerte con cláusula de red: se despliega como servicio separado, no se incorpora a un producto que se distribuye ni a una oferta gestionada sin liberar el código.** Se registra porque es el repo más grande que esta KB encontró este pase y **ningún listado de "open source AI" menciona la licencia.** |

### ✅ Casos limpios del pase 11 — porque la regla también se verifica cuando *no* hay trampa

| Repo | Por qué parecía sospechoso | Qué dice el archivo |
|------|---------------------------|---------------------|
| [Justin0504/Aegis](https://github.com/Justin0504/Aegis) | Tiene un **`COMMERCIAL.md` de 5 878B** junto al `LICENSE`, el patrón exacto de Dify, `hypit` y `rtk` | **MIT limpio, sin carve-out** (`LICENSE` 1 066B, texto MIT íntegro). El propio `COMMERCIAL.md` dice: *"AEGIS is MIT-licensed and free for any use, **including production deployments**… The commercial offering below is **optional**"*, se marca como **borrador no vinculante** pendiente de revisión legal y afirma que *"the current binding license remains MIT until a signed agreement says otherwise"*. **Regla que queda registrada: un `COMMERCIAL.md` al lado de un `LICENSE` no es un carve-out; lo que vale es el `LICENSE`.** El ruido menor —copyright *"© 2024 AgentGuard"* y paquete PyPI `agentguard-aegis` en un repo creado en 2026— es un renombre de proyecto, no un problema de licencia. |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | `LICENSE` de **11 431B** contra los 11 357B del Apache-2.0 canónico, y **arranca con una línea de copyright de NVIDIA**, no con el encabezado de Apache | **Apache-2.0 sin modificar.** Los 74 bytes de diferencia son exactamente la línea *"Copyright (c) 2026 NVIDIA CORPORATION & AFFILIATES"* prepuesta más dos saltos de línea; el cuerpo (204 líneas) es el texto canónico. **Un tamaño distinto del esperado no es evidencia de modificación: hay que leer el cuerpo.** |

### Nuevas en el pase 10 (2026-11-23) — el plano de ejecución

| Repo | Lo que parece | Lo que es realmente |
|------|---------------|---------------------|
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | **34 419★**, el repo más grande que devuelve `agent sandbox`, se describe como *"free, local plugin"* | **Elastic License 2.0** (`LICENSE`, 3 840B) — **no es open source**. Prohíbe el servicio gestionado a terceros y prohíbe **circunvalar la license key**. La API dice `NOASSERTION`: ningún badge avisa. No es base de oferta gestionada. |
| [anthropics/skills](https://github.com/anthropics/skills) | **199 381★** y **+4 847 en la semana** del digest de GitHub Trending 11–18 nov 2026 | **No tiene archivo de licencia:** `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` y `NOTICE` dan **404 los cinco**, y el campo de la API es `null`. **Sin licencia explícita no hay permiso de uso ni de redistribución.** Referencia de lectura; **no se copia a un entregable de cliente.** |
| [netbirdio/netbird](https://github.com/netbirdio/netbird) | 31 231★, red zero-trust que conecta "personas, máquinas y **agentes AI**", citada como BSD | **BSD-3-Clause excepto `management/`, `signal/`, `relay/` y `combined/`, que son AGPL-3.0** — lo dice la primera línea del archivo. **`management/` es el control plane**: la parte copyleft es justo la que hay que desplegar. |
| [TencentCloud/CubeSandbox](https://github.com/TencentCloud/CubeSandbox) | 13 414★, sandbox de Tencent Cloud; la API dice `NOASSERTION` | **Apache-2.0 real, pero su `LICENSE` es un *bundle* de 25 798B**: el Apache del proyecto **más** dos bloques de software vendorizado (Apache-2.0 y **BSD-2-Clause**). Usable; **las obligaciones de aviso incluyen los componentes embebidos**. Quinta variante de trampa de licencia que registra esta KB: la **compuesta**. |
| [sandbox-quantum/switch](https://github.com/sandbox-quantum/switch) | 4 696★, primer resultado de `agent sandbox orchestrator`, la org se llama *sandbox*-quantum | **No es un sandbox**: es un producto de "AI teammates" para Slack/Teams/Discord, de **SandboxAQ**. Apache-2.0 verificado. **Trampa de nombre de org.** |
| [abshkbh/arrakis](https://github.com/abshkbh/arrakis) | 897★, sandbox self-hosted "totalmente customizable", en todo listado de microVM | **AGPL-3.0 (34 523B) y sin push desde 2025-06-02 — 17 meses.** Las dos razones, no una. |
| [mcp-router/mcp-router](https://github.com/mcp-router/mcp-router) y [abhi1693/openclaw-mission-control](https://github.com/abhi1693/openclaw-mission-control) | 2 126★ y 4 098★, aparecen en `mcp security` y en `agent gateway` | **Los dos ARCHIVADOS.** mcp-router declara fin de desarrollo, soporte **y updates de seguridad** el 2026-09-18; mission-control está archivado desde 2026-08-06. **2 de los 6 resultados de `mcp security stars:>=2000` están archivados.** |

### Nuevas en el pase 9 (2026-11-23) — el plano de entrega

| Repo | Lo que parece | Lo que es realmente |
|------|---------------|---------------------|
| [qodo-ai/qodo-cover](https://github.com/qodo-ai/qodo-cover) | 5 691★, "el agente de generación de tests", primera opción en toda lista de *AI test generation* | **`AGPL-3.0`** (`LICENSE` 34 524B leído, "GNU AFFERO GENERAL PUBLIC LICENSE") **y sin push desde 2026-04-05: siete meses y medio dormido.** Es decir, la única pieza que cerraría la capa de "¿el test prueba algo?" **no se puede incorporar a un entregable sin análisis legal y además no se mantiene.** El resto de la organización `qodo-ai` cuenta la misma historia: `open-aware` (503★) sin push desde 2025-10-29, `qodo-ci` (27★) sin push desde 2025-03-13. **La capa se cubre con mutation testing clásico** (Stryker, PIT, mutmut, Infection, cargo-mutants — Apache/BSD/MIT, todos vivos): ver `repos/foundations.md` → 🚚 capa 1. |
| [Unleash/unleash](https://github.com/Unleash/unleash) y [flipt-io/flipt](https://github.com/flipt-io/flipt) | 14 337★ y 4 953★, las dos plataformas de feature flags que todo listado llama "open source" | **Unleash es `AGPL-3.0`** (archivo de 34 524B) y **el `LICENSE` de `flipt` en `main` es el texto completo de la `GPL-3.0`** (35 150B), que la API reporta como `NOASSERTION`. **Los feature flags son la forma estándar de desplegar código de agente sin apostar todo, y las dos piezas de referencia de esa capa son copyleft.** Salida permisiva medida: `open-feature/flagd` (Apache-2.0, estándar CNCF). **Nota: Flipt cambió de licencia más de una vez; lo que vale es el archivo de hoy, no el recuerdo.** |
| [dora-team/fourkeys](https://github.com/dora-team/fourkeys) | La implementación de referencia de las métricas DORA, de Google, Apache-2.0 | **ARCHIVADO, sin push desde 2024-01-23.** Casi dos años muerta — **exactamente el período en que la industria empezó a discutir si los agentes mejoran o empeoran la entrega.** La medición de performance de entrega se hace con `apache/devlake` (Apache-2.0, proyecto graduado de la ASF, push de hoy). |
| Las herramientas de *slopsquatting* que devuelve una búsqueda | Proyectos presentados como defensa contra "el agente importó un paquete que no existe" | **Medidos: el mayor tiene 34★** (`brennhill/sloppy-joe`), seguido de `slopcop` (16★), `deployproof` (13★) y `slopcheck` (11★). **Quinta repetición del patrón de la tendencia 12**: el modo de falla es real y tiene nombre propio, el producto no existe, y la prensa técnica llena el vacío con repos de dos dígitos. **Lo que sí funciona hoy es `google/osv-scanner` sobre el lockfile**, que no se autodescribe con esa palabra. |

### Nuevas en este pase (2026-11-23)

| Repo | Lo que parece | Lo que es realmente |
|------|---------------|---------------------|
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61 965★, "framework multiagente MIT de Microsoft", citado en casi toda lista de 2026 | **ARCHIVADO, y Microsoft lo dice con una advertencia explícita en el README:** *"Microsoft is not providing bug fixes, security fixes, new features, or support… we continue to advise against production use."* Último push 2026-11-12. **Y la licencia tiene dos capas:** el `LICENSE` raíz es **Creative Commons Attribution 4.0** (18 649B) — una licencia de *contenido*, sin concesión de patentes — mientras el código está bajo `LICENSE-CODE`, **MIT** (1141B). La API de GitHub reporta `CC-BY-4.0` porque lee el archivo raíz. **El código es usable bajo MIT; el proyecto no es mantenible.** Ambas cosas importan y las listas externas no dicen ninguna. |
| `microsoft/agent-framework` | El sucesor oficial de AutoGen y Semantic Kernel. Documentado en Microsoft Learn, enlazado desde el badge "Archived" de AutoGen | **No es accesible anónimamente.** `git ls-remote` pide credenciales; `raw.githubusercontent.com` da **404 en `main`, `master` y `dev`**. Control corrido en el mismo entorno: `raw…/microsoft/autogen/main/LICENSE` → **200**, y `github.com/<cualquier-repo>` → **403 para todos** a través de este proxy (por eso el 403 no prueba nada; el discriminante es el 404 de `raw` contra el 200 del control). **Lo que sí es público son los satélites:** `microsoft/agent-framework-go` (696★, MIT, push hoy), `microsoft/Agent-Framework-Samples` (398★, MIT) y `microsoft/agent-framework-durable-extension` (25★, MIT). **Tercer pase consecutivo de esta KB que no logra alcanzar el repo central.** Para una propuesta: el framework que Microsoft presenta como su engine agentic open source **no se puede clonar sin cuenta**, y eso es un dato de arquitectura, no un detalle. |
| [protectai/llm-guard](https://github.com/protectai/llm-guard) | 3 223★ MIT, aparece como primera opción en listados de "LLM guardrails open source" | **ARCHIVADO** (`archived: true`), último push **2026-07-08**. `LICENSE` leído: MIT real (1093B). Es decir: licencia limpia, proyecto detenido hace 4+ meses. Como capa de seguridad en producción, un repo archivado es exactamente lo que no se quiere. Alternativas vivas y medidas: `guardrails-ai/guardrails` (7 638★, Apache-2.0, push 2026-11-18) y `NVIDIA-NeMo/Guardrails` (7 557★, Apache-2.0 por archivo, push 2026-11-19). |
| Los "escáneres de seguridad MCP" que devuelve una búsqueda web | Cuatro proyectos presentados en artículos y posts como herramientas establecidas de auditoría MCP | **Medidos uno por uno: `karmendra8386/mcplens` 0★, `glatinone/mcpscan` 0★, `sophiacave/mcp-shield` 0★ y SIN archivo de licencia, `Abanoub-Rodolf/mcp-scan` 1★.** Los cuatro están vivos y pueden ser código honesto, pero **ninguno tiene tracción ni respaldo**, y la búsqueda web los presenta con el mismo peso editorial que proyectos reales. Los dos que sí tienen standing: **`cisco-ai-defense/mcp-scanner`** (1 127★, Apache-2.0 por archivo, push 2026-11-19) e **`invariantlabs-ai/mcp-scan`** (Apache-2.0 por archivo; excluido de la API de búsqueda, vivo por `ls-remote`). **Modo de falla nuevo para esta familia de KBs: no es una licencia que miente ni una estrella inflada, es un vacío de categoría que la prensa técnica rellena con repos de 0★.** En seguridad eso es peor que en cualquier otra categoría. |
| [microsoft/TaskWeaver](https://github.com/microsoft/TaskWeaver) y `microsoft/azure-trust-agents` | Repos agentic de Microsoft, 6 154★ y 86★ | **Ambos ARCHIVADOS.** TaskWeaver sin push desde 2026-03-23. Junto con AutoGen, son tres repos agentic archivados de Microsoft en un solo pase: **la consolidación de Microsoft hacia `agent-framework` se está pagando con repos públicos que quedan quietos.** |
| [THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC) | 44 251★ MIT, aparece en rankings de "agentes trending" de noviembre 2026 | **Es real y es MIT** (`LICENSE` 1064B leído), pero **no es developer tooling**: es un *aula multiagente interactiva* (slides, quizzes, simulaciones, profesores y compañeros AI) de la organización THU-MAIC, con contacto `@mail.tsinghua.edu.cn` → **Tsinghua, China**. **No se lista como agente de technology: pertenece a la KB de education.** Se registra acá porque los rankings lo mezclan con coding agents y porque es evidencia APAC fuerte (44k★ de un laboratorio académico chino). Fila colocada, no rellenada. |

### Trampas de pases anteriores — siguen vigentes

| Repo | Lo que parece | Lo que es realmente |
|------|---------------|---------------------|
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | Automatización open source, 211 567★, aparece en toda lista de "open source" | **Sustainable Use License, NO aprobada por OSI** (`LICENSE.md`, 4445B). Los archivos con `.ee.` en el nombre o `.ee` en el directorio **requieren licencia Enterprise de n8n**, y las ramas distintas de `master` **no están licenciadas en absoluto**. |
| [langgenius/dify](https://github.com/langgenius/dify) | "Apache 2.0", 161 598★ | **Apache-2.0 *modificada*** (`LICENSE`, 1801B). Permite uso comercial, pero **operar un entorno multi-tenant exige licencia comercial escrita**. Para un SaaS multi-cliente de Globant, es exactamente el caso bloqueado. |
| [nocobase/nocobase](https://github.com/nocobase/nocobase) | 24 974★, sale en listados de "open source ERP/CRM/no-code" | **Licencia PROPIETARIA**: "NocoBase License Agreement", NOCOBASE PTE. LTD. (Singapur), `LICENSE.txt` 8592B. GitHub lo muestra `NOASSERTION`. |
| [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | Observability de LLM "open source", 12 367★ | **Elastic License 2.0** (3794B). Prohíbe **ofrecerlo como servicio gestionado a terceros**. Inviable como base de una oferta de observability de Globant. |
| [twentyhq/twenty](https://github.com/twentyhq/twenty) | CRM open source, 61 274★ | **AGPL-3.0** (39 965B) **+ archivos `/* @license Enterprise */` comerciales + algunos paquetes MIT**. Licencia tripartita. |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT, 63 639★ | MIT real **excepto `litellm/enterprise/`**, que tiene su propia licencia. |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | MIT, 37 686★ | MIT Expat **excepto los directorios `ee/`**. El copyright del `LICENSE` dice **"ClickHouse, Inc."** — el proyecto cambió de manos. |
| [apache/ofbiz](https://github.com/apache/ofbiz) | ERP de la Apache Software Foundation | **ARCHIVADO**, 804★, último push **2020-04-27**. |
| [ultraworkers/claw-code](https://github.com/ultraworkers/claw-code) | 194 730★ MIT, aparece como agente top en rankings externos | Su propia descripción: **"an agent-managed museum exhibit"**, Rust, "desarrollado y mantenido sin intervención humana". Es una **pieza de arte/demostración**, no una base de entrega. |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 128 464★ MIT, listado como "agente" | Es una **awesome-list** de archivos `DESIGN.md`. Recurso curado, no software ejecutable. |

## ⚠️ Trampas del plano de legado y comprensión — **pase 12**

| Repo | Lo que parece | Lo que es realmente |
|------|---------------|---------------------|
| [squid-protocol/gitgalaxy](https://github.com/squid-protocol/gitgalaxy) (67★) | API: `NOASSERTION`. **Y es la pieza mejor diseñada del plano**: repo→conocimiento en 59 lenguajes sin build ni compilador, y sobre eso un **traductor CICS→Java que prueba cada programa portado contra el original**. | **PolyForm Noncommercial License 1.0.0 — no es open source.** Uso comercial prohibido. **Lo único que une comprensión con migración verificada, y una consultora no lo puede usar.** |
| [AxiomCodeAI/axiomcodegraph](https://github.com/AxiomCodeAI/axiomcodegraph) (786★) | API: `NOASSERTION`; nombre y README de grafo de código. | **Functional Source License 1.1 (Apache 2.0 Future License)** — **familia de licencia nueva para esta KB**. Prohíbe el *Competing Use*; se vuelve Apache-2.0 **dos años** después de cada release. |
| [scabench-org/hound](https://github.com/scabench-org/hound) (838★) | `LICENSE.txt` arranca: *"Apache License 2.0, **with additional terms outlined below regarding commercial use**. By using this software, you agree to these terms."* | **Los términos adicionales no están en el archivo.** 11 186B = Apache-2.0 canónica + apéndice estándar; *commercial* aparece 2 veces (ese encabezado y el boilerplate de responsabilidad, línea 169). **Trampa inversa, nueva: anuncia restricciones que no escribe. No se declara ni Apache-2.0 ni restringido — se declara irresoluble desde el archivo y se pregunta al autor antes de usarlo.** |
| [harshkedia177/axon](https://github.com/harshkedia177/axon) (821★) | 821★, grafo de código, activo hasta 2026-08-03. | **Sin archivo de licencia** en ninguna ubicación estándar, ni en `main` ni en `master`. Por omisión: todos los derechos reservados. |
| [NeuralInverse/neuralinverse](https://github.com/NeuralInverse/neuralinverse) (220★) | Apache-2.0, `archived: false`, `pushed_at` 2026-10-19. | README: ***"Development of Neural Inverse OSS has stopped"***, sin revisión de issues ni PRs, y **Build/Govern son comerciales y no se construyen con este código**. **`archived: false` no significa vivo.** |
| [giancarloerra/SocratiCode](https://github.com/giancarloerra/SocratiCode) (3 381★) | Tercer repo de grafo de código por estrellas, activo 2026-11-22. | **AGPL-3.0** (archivo, 35 430B). Entra en el vertical por tamaño; la licencia decide la arquitectura. |
| [openmainframeproject/cobol-check](https://github.com/openmainframeproject/cobol-check) (107★) | Apache-2.0, Open Mainframe Project, **la** herramienta de pruebas unitarias de COBOL. | **`archived: true`** (último push 2026-05-28). **La capa de verificación del plano más débil del benchmark está archivada.** Sucesores: repos personales de 0–2★. |

### Colisiones de keyword — lo que un pipeline compilaría como hallazgo

| Repo | Aparece en | Qué es de verdad |
|------|------------|------------------|
| [platinum-hill/cobolt](https://github.com/platinum-hill/cobolt) (228★) | `cobol llm stars:>=10` | App de escritorio de **LLM local + MCP**. **Nada que ver con COBOL**: el nombre juega con *cobalt*. |
| [sentrux/sentrux](https://github.com/sentrux/sentrux) (3 344★) | `cobol stars:>=500` | Sensor de calidad de código con MCP. |
| [meyfa/CobolCraft](https://github.com/meyfa/CobolCraft) (706★, MIT) | `cobol stars:>=500` | **Un servidor de Minecraft escrito en COBOL.** |
| [azac/cobol-on-wheelchair](https://github.com/azac/cobol-on-wheelchair) (1 033★, MIT) | `cobol stars:>=500` | Micro-framework web **en** COBOL. Sin push desde 2024-08-10. |
| [IonicaBizau/node-cobol](https://github.com/IonicaBizau/node-cobol) (727★, MIT) | `cobol stars:>=500` | Wrapper de Node para COBOL. Dormido desde 2025-02-13. |
| [openmainframeproject/cobol-programming-course](https://github.com/openmainframeproject/cobol-programming-course) (3 673★) | `cobol stars:>=500` — el #1 | **Un curso**, y su licencia es **CC-BY-4.0: licencia de contenido, no de software.** |
| [feststelltaste/awesome-agentic-software-modernization](https://github.com/feststelltaste/awesome-agentic-software-modernization) (47★) | `Legacy-Modernization-Agents` | **Awesome-list** (licencia CC). Se **degrada**, como `VoltAgent/awesome-design-md` en el pase 5. |

**Los cinco repos con `cobol` y ≥500★ son un curso, un Minecraft, un framework web, un wrapper
dormido y una colisión. Cero herramientas de modernización en el top-5 por estrellas.**
**Regla de método: en este plano, ordenar por estrellas no ordena por utilidad.**


## Correcciones de slug canónico medidas este pase

| Slug que circula | Slug canónico medido | Evidencia |
|------------------|----------------------|-----------|
| `NVIDIA/NeMo-Guardrails` | **`NVIDIA-NeMo/Guardrails`** | 7 557★, push 2026-11-19. El viejo slug redirige (`ls-remote` responde) pero **la API solo indexa el nuevo**. NVIDIA reorganizó NeMo en su propia org. La API reporta `NOASSERTION`; el archivo `LICENSE.md` (653B) dice **Apache-2.0**. |
| `microsandbox/microsandbox` | **`superradcompany/microsandbox`** | 9 182★, Apache-2.0 (`LICENSE` 11 323B), push 2026-11-23. El slug de org propia redirige pero no está indexado. |
| `qodo-ai/pr-agent` / `Codium-ai/pr-agent` | **`The-PR-Agent/pr-agent`** | **Los tres slugs comparten HEAD** (`48edc526…`), así que es un traspaso, no un fork divergente. 16 593★, push de hoy. **La licencia cambió con el traspaso:** `AGPL-3.0` en v0.35.0 → `Apache-2.0` en v0.36.0–v0.39.0 → **`MIT` desde v0.40.0**, con copyright "© 2026 The PR Agent". La descripción del repo aclara la separación: *"not the Qodo free tier"*. |
| `apache/incubator-devlake` | **`apache/devlake`** | Mismo HEAD (`aff36620…`); el proyecto **graduó de la incubadora de la ASF**. 3 205★, Apache-2.0, push de hoy. El slug viejo responde a `ls-remote` pero **devuelve 422 en el índice de búsqueda**: el mismo patrón que `sst/opencode`. |
| `sst/opencode` | **`anomalyco/opencode`** | Confirmado por tercer pase: mismo HEAD, solo el segundo es indexable. |


**Pase 12.** `factory-ai/legacy-bench` → el slug canónico es **`Factory-AI/legacy-bench`**
(mayúsculas). `ls-remote` responde LIVE para los dos; el índice de búsqueda devuelve el canónico.
Y **`laude-institute/harbor`** es **falso negativo del índice**: `ls-remote` LIVE y `LICENSE`
Apache-2.0 legible, pero `search/repositories` no lo devuelve — el mismo 2,4% que midió el pase 11.

## Nota de método: tres límites reales del entorno, medidos con control

1. **`search/repositories` da falsos negativos por repo, no por organización.** `All-Hands-AI/OpenHands`,
   `block/goose` y `sst/opencode` devuelven 422 con `repo:<slug>`, mientras repos hermanos de la
   *misma* org se devuelven normalmente. **Séptima confirmación** en esta familia de KBs. Los tres
   están vivos por `ls-remote`; sus estrellas se leen de la página pública y se marcan como tal.
2. **`github.com` devuelve 403 vía `curl` para *todos* los repos en este entorno.** Por lo tanto
   **un 403 no es evidencia de nada**. El control está corrido y documentado arriba: lo que
   discrimina es `raw.githubusercontent.com` (200 para un repo público, 404 para uno inalcanzable).
   Esta nota existe porque un pase anterior podría haber concluido "repo privado" desde un 403.
3. **El campo `license` de la API lee el archivo raíz y nada más.** Dos casos medidos hoy:
   `microsoft/autogen` → la API dice `CC-BY-4.0` y el código es MIT (`LICENSE-CODE`);
   `NVIDIA-NeMo/Guardrails` → la API dice `NOASSERTION` y el archivo dice Apache-2.0.
   **La licencia se lee del archivo, en la rama correcta (`main` *o* `master`), siempre.**

---
*Verificación: `git ls-remote` para existencia; contenido del archivo de licencia para licencia;
`search/repositories` para estrellas, `pushed_at` y `archived`; página pública solo para los tres
repos excluidos de la API, y marcada como tal.*

## ♿ El plano de la accesibilidad digital — **sección nueva (pase 13)**

Sondeo de vocabulario acotado sobre la KB **antes** de buscar en la web: `accessibility`, `WCAG`,
`a11y`, `axe-core`, `pa11y`, `lighthouse`, `VPAT`, `Section 508`, `EN 301 549`, `disabilit`,
`assistive`, `remediation`, `contrast ratio`, `keyboard navigation`, `overlay` → **0 menciones en
6.058 líneas y 12 pases**. (`aria` devolvía 101 hits y **todos** eran substring —*prim**aria***,
*v**aria**ble*—: un recuento de keyword sin inspección habría declarado el plano cubierto.)

**8 repos reales de agentes, 4 usables.** La mitad del tier —y es el tier *más nuevo* del plano—
**no tiene archivo de licencia** bajo 13 grafías. Funcionan y no son adoptables.

| Agente | Repo | Licencia (leída del archivo) | ★ | Rama default, último commit | Qué hace y qué **no** afirma |
|---|---|---|---|---|---|
| **Testaro** | `github.com/jrpool/testaro` | **MIT** (`LICENSE`, 1.193 B, © 2021–2025 CVS Health) | **n/d** (ver nota de método) | `main` **2026-11-28** | v78.9.0. **1.300 pruebas de 12 motores con reporte normalizado.** La pieza más completa del plano y la más activa: commit el día de este pase. |
| **Testilo** | `github.com/jrpool/testilo` | **MIT** (`LICENSE`, 1.106 B, © 2024 CVS Health) | 2 | `main` 2026-08-30 | v52.1.21. Prepara los jobs de Testaro y procesa sus reportes. Es la mitad operativa del par. |
| **accessibility-skills** | `github.com/zivtech/accessibility-skills` | GPL-3.0 | 16 | `main` 2026-11-27 | Skills para Claude Code: planner, critic, tester Playwright/axe-core, revisión con lector de pantalla, bug reports y **borrador de ACR en formato OpenACR**. Su propia doc dice que encuentra y explica barreras: **no afirma conformidad**. |
| **ally** | `github.com/Andersseen/ally` | Apache-2.0 | 0 | `main` 2026-09-12 | Orquestador: corre axe-core + IBM Equal Access + Alfa + QualWeb + un analizador de teclado, **normaliza, deduplica y puntúa**. 0★ y es la arquitectura correcta del plano. |
| **508-Agent** | `github.com/Maximilian741/508-Agent` | MIT | 1 | `main` 2026-09-21 | Remediación de **documentos** (PDF/DOCX/PPTX) contra Section 508 y WCAG 2.1 AA: reglas deterministas + inferencia semántica, **aprobación humana por cada fix**. |
| AAA_Accessiblity_Agent | `github.com/ksmuvva/AAA_Accessiblity_Agent-` | **SIN ARCHIVO DE LICENCIA** (13 grafías) | 0 | `main` 2026-11-25 | Multiagente contra los **86 criterios de WCAG 2.2**. Lo honesto: deja en `needs_review` lo indecidible en vez de marcarlo `pass`. **No adoptable.** |
| wcag-ai-skill | `github.com/Raze-Systems/wcag-ai-skill` | **SIN ARCHIVO DE LICENCIA** | 2 | `main` 2026-05-10 | Skill de guía WCAG 2.2; redacta un plan de remediación a partir de notas de auditoría. Aconseja, no edita código. **No adoptable.** |
| ai-accessibility-agent | `github.com/loki2002-tech/ai-accessibility-agent` | **SIN ARCHIVO DE LICENCIA** | 0 | `main` 2026-09-28 | axe-core + capa de razonamiento + Human Review Workflow. **No adoptable.** |
| WCAG-Accessibility-Auditor | `github.com/AP24110011695/WCAG-Accessibility-Auditor` | **SIN ARCHIVO DE LICENCIA** | 0 | `main` 2026-10-25 | Auditor WCAG. **No adoptable.** |

### ⚠️ Las dos trampas del plano, y la segunda es comercial, no técnica

1. **El techo del 30–40% es del plano entero, no de una herramienta.** Los chequeos automáticos
   detectan del orden de **30–40% de los *tipos* de incumplimiento WCAG**; el resto exige juicio
   humano (orden de foco con sentido, texto alternativo *correcto* y no sólo presente, etiquetas
   que describan el control). Cualquier promesa de "cumplimiento automático" choca con este número.
   Los dos repos más honestos del tier lo dicen ellos mismos: `AAA_Accessiblity_Agent` deja
   `needs_review` y `accessibility-skills` declara que no certifica.
2. **El overlay es un generador de litigio, y hay números.** Entre **~20%** (UsableNet, que cuenta
   también tribunales estatales) y **27,4%** (mayo 2026, un tracker) de los sitios demandados por
   accesibilidad **ya tenían instalado un widget u overlay**; en julio de 2026, **113 de 401**
   empresas demandadas corrían uno. La FTC multó a **accessiBe** (el mayor proveedor) y en
   **febrero de 2026** un Magistrate Judge federal recomendó dar curso parcial a una **class action
   contra UserWay**. **Ningún tribunal ha sostenido que un overlay satisfaga la ADA.** Lo que esto
   significa para Globant está en `compose/patterns.md`, receta 26: el entregable es remediación
   **en la fuente**, y vender una capa de IA sobre el DOM es vender la pieza que está siendo
   demandada.

### Nota de método del pase 13 — **octava confirmación del falso negativo de `search/repositories`, con el control más limpio hasta ahora**

La nota de método de esta KB ya registra que `search/repositories` devuelve 422 **por repo y no por
organización** (séptima confirmación, pase 11). Este pase aporta el **caso control**: del **mismo
dueño**, `jrpool/testilo` se devuelve normalmente (2★, MIT) y **`jrpool/testaro` devuelve 422**
—mismo owner, misma licencia, misma toolchain, uno indexado y el otro no—.

Consecuencias que importan y que un pase futuro no debe volver a descubrir:

- **La ausencia en el índice de búsqueda NO es evidencia de inexistencia.** `jrpool/testaro` existe,
  tiene **78 versiones mayores** y **commit del día de este pase**: es el repo *más activo del
  plano* y el que la API declara inexistente. `git ls-remote` es la autoridad sobre existencia.
- **Sus estrellas no se pueden leer en este entorno.** El pase 11 sugería leerlas de la página
  pública, pero `github.com` devuelve **403 para todos los repos** vía `curl` (nota 2 de esta
  sección, corroborada por el pase 8 de `retail-kb`). Por eso la fila de Testaro dice **n/d** y no
  un número: **no hay fuente de estrellas para un repo que la API no indexa.**

---

## Pase 14 (2026-11-29) — el plano del **gobierno del dato**: linaje, contrato, catálogo y calidad

**Plano nuevo, elegido por censo de vocabulario sobre la KB ANTES de buscar:** `OpenLineage` 0,
`Marquez` 0, `OpenMetadata` 0, `Amundsen` 0, `Dagster` 0, `dbt` 0, `Airflow` 0, `data contract` 0,
`lineage` 0, `data quality` 0, `data mesh` 0, `feature store` 0, `Trino` 0, `Iceberg` 0 sobre
6.672 líneas y 13 pases. `DataHub` daba 2 y `Qdrant` 6, ambos como almacén vectorial, nunca como
catálogo. **Es el primer pase cuyo sujeto es el dato que el agente LEE, y no el agente.**

### El hallazgo que ordena la tabla: en esta capa la licencia no prohíbe *usar*, prohíbe **entregar**

Los **cinco agentes texto-a-SQL más estrellados del mundo suman 101.771 ★ y ninguno tiene una
licencia permisiva lisa y adoptable.** No es una coincidencia de muestra: es la estructura del piso.

| Agente | Repo | ★ | Licencia real (leída por bytes) | Estado | Por qué no se puede entregar |
|---|---|---|---|---|---|
| Chat2DB | [OtterMind/Chat2DB](https://github.com/OtterMind/Chat2DB) | 28.377 | `LicenseRef-Chat2DB` — Apache-2.0 **modificada**, 8.615 B | activo 2026-11-11 | Permite uso interno y self-host. **Prohíbe sin autorización escrita**: *External Product or Service, Managed Delivery, Embedded Product Use*, white-label, OEM y **distribución en forma de objeto a un tercero independiente** |
| pandas-ai | [sinaptik-ai/pandas-ai](https://github.com/sinaptik-ai/pandas-ai) | 23.968 | MIT Expat **salvo `pandasai/ee/`**, 1.581 B | **parado 2025-10-28** (13 meses) | Open-core: el carve-out `/ee/` tiene licencia propia. Adoptable **si se excluye ese árbol** |
| Vanna | [vanna-ai/vanna](https://github.com/vanna-ai/vanna) | 23.781 | **MIT limpia** | **ARCHIVADO** 2026-02-02 | La licencia es la mejor del grupo y el repo **está archivado**: el más estrellado adoptable está muerto |
| WrenAI | [Canner/WrenAI](https://github.com/Canner/WrenAI) | 18.424 | **Tabla de ruteo**, 2.214 B | activo 2026-11-27 | Apache-2.0 por ruta hoy, `docs/**` CC BY 4.0, y **envía `LICENSE-AGPL-3.0` (34.583 B) preventivamente** para módulos futuros |
| SQLBot | [dataease/SQLBot](https://github.com/dataease/SQLBot) | 7.221 | **GPLv3 modificada**, 840 B | activo 2026-11-27 | (1) prohíbe quitar el LOGO de la consola → **veta el white-label**; (2) el contribuidor acepta que *el productor puede endurecer la licencia* |

Las cuatro prohibiciones que nombra Chat2DB —*External Product or Service, Managed Delivery,
Embedded Product Use*, OEM— **son la descripción literal del modelo de un estudio de servicios**.
Para Globant el permiso de "uso interno" vale cero: el negocio entero es entregar a un tercero
independiente. **Leer sólo el SPDX de la API habría marcado estos cinco como utilizables.**

### La puerta de escape que la licencia promete y **no existe**

El `LICENSE` de Chat2DB dice textualmente que *"todas las releases anteriores a la 5.3.0, incluida
la 0.3.7 y los tags históricos anteriores, siguen bajo Apache License 2.0"*. Verificado:

- `git ls-remote --tags` sobre OtterMind/Chat2DB → **el tag más antiguo que existe es `v5.3.0`**.
- `v0.3.7` y `0.3.7` → **HTTP 404**. `v5.3.0` ya trae el `LICENSE` modificado de 8.615 B.
- `OtterMind/Chat2DB`, `codePhiliaX/Chat2DB` y `chat2db/Chat2DB` tienen **el mismo HEAD**
  (`96428d5`): son redirecciones del mismo repo. Ninguno sirve un tag pre-5.3.0.

**La concesión se refiere a artefactos que ningún remoto alcanzable entrega.** Y sí existen, en
**otro repositorio**: `alibaba/Chat2DB` (HEAD `9b5969a`, repo distinto) conserva tags `v1.0.x`, y
`v1.0.1/LICENSE` **es Apache-2.0 íntegra de 11.357 B**. La puerta existe; no está donde la licencia
dice que está.

### Agentes y MCP del plano que **sí** son adoptables (verificados, 2026-11-29)

| Agente | Repo | ★ | Licencia | Último push | Para qué sirve |
|---|---|---|---|---|---|
| DB-GPT | [eosphoros-ai/DB-GPT](https://github.com/eosphoros-ai/DB-GPT) | 20.342 | MIT | 2026-11-29 | El **único** del tramo alto con licencia permisiva lisa, activo y entregable. Framework agéntico sobre bases de datos. APAC (China) |
| DBHub | [bytebase/dbhub](https://github.com/bytebase/dbhub) | 4.021 | MIT | 2026-11-25 | Pasarela MCP universal a Postgres/MySQL/SQLite/SQL Server — el conector de lectura más estrellado y limpio |
| Datus-agent | [Datus-ai/Datus-agent](https://github.com/Datus-ai/Datus-agent) | 1.952 | Apache-2.0 (11.470 B) | 2026-11-29 | Agente de ingeniería de datos; el `NOASSERTION` de la API era falso |
| dash | [agno-agi/dash](https://github.com/agno-agi/dash) | 2.279 | Apache-2.0 (11.339 B) | 2026-07-10 | Agente de análisis; **5 meses sin push**, vigilar |
| dbt-mcp | [dbt-labs/dbt-mcp](https://github.com/dbt-labs/dbt-mcp) | 626 | Apache-2.0 | 2026-11-25 | MCP **oficial de dbt Labs**: expone modelos, linaje y la capa semántica al agente |
| mcp-alchemy | [runekaagaard/mcp-alchemy](https://github.com/runekaagaard/mcp-alchemy) | 420 | **MPL-2.0** | 2026-10-15 | MCP vía SQLAlchemy. Copyleft **por fichero**: se enlaza sin contaminar el resto |
| altimate-code | [AltimateAI/altimate-code](https://github.com/AltimateAI/altimate-code) | 824 | MIT | 2026-11-28 | Agente sobre proyectos dbt |
| dbt-doctor | [Astoriel/dbt-doctor](https://github.com/Astoriel/dbt-doctor) | 102 | MIT | 2026-09-29 | **La pieza más estrellada del mundo que audita gobierno de dato con LLM** — y son 102 ★ |
| data-olympus | [knaisoma/data-olympus](https://github.com/knaisoma/data-olympus) | 31 | Apache-2.0 | 2026-11-28 | Gobierno del dato vía MCP; vivo y diminuto |
| sqlchat | [sqlchat/sqlchat](https://github.com/sqlchat/sqlchat) | 5.853 | MIT | 2026-10-21 | Cliente conversacional de BD |

**Notas de medición.** (1) `mcp-snowflake-server` ([isaacwasserman](https://github.com/isaacwasserman/mcp-snowflake-server),
184 ★, **GPL-3.0**, parado 2025-10-07) queda fuera de la tabla adoptable: GPL-3.0 en un servidor
que se despliega para un cliente es decisión de arquitecto, no de default. (2)
[defog-ai/sqlcoder](https://github.com/defog-ai/sqlcoder) (4.046 ★, Apache-2.0) **no se tabula como
agente**: es un modelo, y su último push es de **2024-05-23**.

---

## Pase 15 (2026-11-29, 22:40 UTC) — el plano de la **criptografía post-cuántica (PQC)**

**Censo de vocabulario hecho ANTES de buscar, como manda el método:** 26 términos del plano
(`post-quantum`, `poscuántica`, `PQC`, `CBOM`, `ML-KEM`, `ML-DSA`, `liboqs`, `Kyber`, `Dilithium`,
`SPHINCS`, `crypto-agility`, `HNDL`, `harvest now`, `FIPS`, `HSM`, `PKI`, `ACME`, `mTLS`, `TLS`,
`X509`…) → **0 menciones en 7.851 líneas y 14 pases**. Contraste que define el plano: **`SBOM` = 64
menciones pero `CBOM` = 0** — esta KB tenía el inventario del *software* y nunca había mirado el
inventario de la *criptografía*.

**Las 9 apariciones de `quantum` eran la trampa de nombre de org** que esta KB ya había registrado
tres veces (`sandbox-quantum/switch`), sin notar nunca que **SandboxAQ es justamente una empresa de
descubrimiento criptográfico**. La trampa estaba bien anotada; la pista comercial que contenía, no.

### Agentes del plano — **4 filas reales, y la quinta candidata NO EXISTE**

Verificación: existencia por `git ls-remote` (la autoridad), fecha = **HEAD de la rama por defecto**
(no `pushed_at`), licencia **leída del fichero en bytes**. **Estrellas = `n/d`**: en esta sesión
`gh api` está bloqueado para repos de terceros, así que no hay número que publicar — y no se inventa uno.

| Agente | Repo | Licencia (bytes leídos) | HEAD rama def. | ★ | Qué hace y qué vale |
|---|---|---|---|---|---|
| quantum-analyst-ai | [oscarnoblesse/quantum-analyst-ai](https://github.com/oscarnoblesse/quantum-analyst-ai) | **Apache-2.0** íntegra (11.357 B, con APPENDIX) | 2026-11-26 | n/d | Copiloto **multi-agente** de migración: inventario criptográfico **CycloneDX 1.6 CBOM**, riesgo por **Mosca**, y demostrador TLS 1.3 **híbrido X25519MLKEM768**. LLM local + MCP. **474 ficheros** — el más sustancial del tier. El propio repo se declara *en desarrollo* |
| PQC-Guard AI | [ShahyanAhmedKiani/PQC-Guard-AI-Autonomous-Post-Quantum-Cryptography-Migration-Suite](https://github.com/ShahyanAhmedKiani/PQC-Guard-AI-Autonomous-Post-Quantum-Cryptography-Migration-Suite) | **MIT** (1.076 B) | 2026-09-13 | n/d | Agentes autónomos que escanean Python con RSA/ECC, piden a un LLM refactor a **ML-KEM** y verifican en sandbox. **24 ficheros**: es una prueba de concepto, no una suite |
| pqc-migration *(artefacto de investigación)* | [aalquwayfili/pqc-migration](https://github.com/aalquwayfili/pqc-migration) | **Apache-2.0** íntegra (11.358 B) | 2026-10-11 | n/d | **La fila más valiosa del tier y mide un FRACASO**: *«Can Coding Agents Migrate to Post-Quantum Cryptography?»* — **160 intentos**, 4 configuraciones de agente local, y **12 parches finales pasan la verificación local pero INCUMPLEN los requisitos externos**. Es la línea de base honesta contra la que medir cualquier promesa de migración automática |
| tq-ledger | [SeivenBell/tq-ledger](https://github.com/SeivenBell/tq-ledger) | **Apache-2.0** íntegra (11.357 B) | 2026-10-25 | n/d | **838 ficheros**. Su propio issue #9 argumenta que *el descubrimiento es un commodity y no es el cuello de botella*, así que un agente que sólo **encuentra** cripto vulnerable aporta poco sobre un escáner estático. Vale por el argumento tanto como por el código |

**La quinta candidata y por qué no es una fila:** `johannschiffer/quantumsentry-mcp` —sujeto de un
artículo publicado en DEV.to (*«How to Audit and Migrate Codebases to NIST Post-Quantum Cryptography
with AI Agents: A QuantumSentry MCP Server»*)— **NO RESUELVE por `ls-remote`**. Es el **sexto slug
muerto** de esta red de KBs y repite la forma exacta del caso `ZeroTwentyFifty` de `retail-kb` p10:
**el artículo sobrevive al código**. El tutorial sigue indexado y enseñando a instalar un repo que
no existe.

> **Lo que se buscó y no se encontró, dicho como ausencia y no como silencio:** no hay **ningún**
> agente de migración PQC con licencia, mantenedores múltiples y tracción medible. Los cuatro que
> existen suman **0 estrellas comprobables**, y el más riguroso de ellos está escrito **para
> demostrar que los agentes todavía no saben hacer esta tarea**. Quien venda hoy «migración PQC
> automática» está vendiendo algo que la literatura del propio plano mide como no funcional.

---

## Pase 16 (2026-11-30) — el plano de **internacionalización y localización (i18n/l10n)**

**Por qué este plano y no otro:** censo acotado **antes** de buscar, 31 términos con `-w` sobre las
8.528 líneas de la KB: `i18n` 0, `localization`/`localisation` 0, `l10n` 0, `gettext` 0, `ICU` 0,
`CLDR` 0, `translation` 0, `locale` 0, `pluralization` 0, `RTL`/`bidi` 0, `unicode` 0, `Weblate` 0,
`Crowdin` 0, `Transifex` 0, `Tolgee` 0, `LibreTranslate` 0, `transcreation` 0. Sólo dos términos
puntúan: `multilingual` 4 (todas sobre *embeddings*) y `NIS2` 1 (prosa del p15). **El contraste que
define el plano:** esta KB ya midió **cuatro veces el COSTE del idioma** —tendencias 18, 19, 34 y
sobre todo la 50, *«el linaje no se dice en español ni en portugués»*— y **nunca había mirado la
herramienta**. Tenía el síntoma registrado por cuadruplicado y el instrumental en cero.

### El tier de agentes: 6 filas reales, y la fila más citada del mundo está **abandonada**

Estrellas y fechas **obtenidas de verdad** este pase (ver tendencia 61: corrige la regla heredada de
p13/p15 de que eran inobtenibles). Licencia **leída de los bytes** del fichero en la rama por
defecto, nunca del campo de la API.

| Agente | Repo | Licencia (bytes) | ★ | Último push | Qué hace y qué le falta |
|---|---|---|---|---|---|
| **translation-agent** (Andrew Ng) | [andrewyng/translation-agent](https://github.com/andrewyng/translation-agent) | **MIT** (1.066 B) | 5.817 | **2024-08-04** | El *reflection workflow* canónico: traducir → que el LLM critique su propia traducción → reescribir con las sugerencias. **Es la referencia que todo el mundo cita y lleva 2 años y 4 meses sin un commit.** Úsese como patrón, no como dependencia |
| **lingo.dev** | [lingodotdev/lingo.dev](https://github.com/lingodotdev/lingo.dev) | **Apache-2.0** íntegra (10.929 B, **con APPENDIX** — corta sólo por ser Markdown) | 5.396 | 2026-11-20 | CLI + acción de CI que localiza ficheros de recursos y *commitea* el resultado. El más cercano a «agente de l10n en el pipeline» con licencia permisiva y actividad real |
| **inlang / SDK** | [opral/monorepo](https://github.com/opral/monorepo) | **MIT** (1.082 B) | **n/d** | — | TMS basado en git: el catálogo vive en el repo y el *review* de traducción es un PR. **Dos slugs, un mismo sha `e32c449`** (`opral/inlang` resuelve al mismo HEAD) y **ambos dan 422 en `search/repositories`** aunque `ls-remote` los sirve: es el falso negativo 422 de p13, no un renombrado |
| **llm-subtrans** | [machinewrapped/llm-subtrans](https://github.com/machinewrapped/llm-subtrans) | **MIT** (1.071 B) | 670 | 2026-11-28 | Traduce subtítulos (SRT/SSA/ASS/VTT) con LLM manteniendo el *timing*. Pequeño, vivo y con un dominio acotado: el ejemplo limpio de agente de l10n que **sí** funciona porque el formato impone la segmentación |
| **plamo-translate-cli** | [pfnet/plamo-translate-cli](https://github.com/pfnet/plamo-translate-cli) | **Apache-2.0** íntegra (11.356 B) **en el CÓDIGO** — los **pesos** van bajo *PLaMo Community License* | 365 | **2026-11-30 (el día del pase)** | El modelo de traducción que **la Digital Agency de Japón eligió para despliegue on-premise en los ministerios**. Y es el caso de laboratorio de la **décima forma del defecto de licencia**: el campo de licencia dice Apache-2.0 y es cierto *del CLI*; el README línea 77 dice que el modelo se distribuye bajo otra licencia distinta |
| **LTEngine** | [LibreTranslate/LTEngine](https://github.com/LibreTranslate/LTEngine) | **AGPL-3.0** (34.523 B) | 216 | 2026-11-20 | API de traducción local con LLM vía `llama.cpp`, **compatible con el API de LibreTranslate**: sustituye el motor sin tocar el cliente. **Copyleft de red** — ver receta P47 antes de exponerlo a un cliente |

**Lo que se buscó y NO existe, dicho como ausencia y no como silencio:** no hay **ningún** agente
open source que haga el trabajo que de verdad se factura en l10n —**decidir qué NO se traduce**
(nombres de producto, claves, literales técnicos), **propagar una memoria de traducción de marca** y
**resolver el género y el plural de la lengua destino a partir del contexto de la frase origen**. Lo
que existe son envoltorios de un LLM con un *prompt* de reflexión. **La pieza que falta no es un
modelo: es el estado de la marca**, y por eso no está abierta (ver tendencia 58).

## Pase 17 (2026-11-30) — el plano del **aviso**: la capa agéntica envuelve la CONSULTA, nunca la PRESENTACIÓN

**Censo de control ANTES de buscar, sobre el corpus clonado y con `-w` en los acrónimos:** `CVE` 0,
`KEV` 0, `CSAF` 0, `PSIRT` 0, `CVD` 0, *coordinated disclosure* 0, *vulnerability disclosure* 0,
*security advisory* 0, *breach notification* 0, *incident report* 0, **contra `SBOM` 66 y `CRA` 27**.
Es decir: **esta KB ya conocía el PLAZO del CRA (pase 9) y nunca midió quién RECIBE el reporte, quién
NUMERA la vulnerabilidad ni en qué FORMATO se publica el aviso.** Ese es el plano de este pase.

**El hallazgo de la capa agéntica, y es una frontera limpia: todos los servidores MCP de este plano
LEEN una base de vulnerabilidades; ninguno PRESENTA un reporte ante una autoridad.** La obligación
legal vive exactamente del otro lado de esa frontera.

| Agente / servidor MCP | Repo | Licencia (leída del archivo) | ★ | Último push | Qué hace, y de qué lado de la frontera cae |
|---|---|---|---|---|---|
| **cve-mcp** | [badchars/cve-mcp](https://github.com/badchars/cve-mcp) | **MIT** (1 070 B) | 33 | 2026-09-17 | Expone consulta de CVE a un agente. **Lado CONSULTA.** El más estrellado del plano y son 33 ★: la capa entera es diminuta |
| **exploitdb-mcp-server** | [Cyreslab-AI/exploitdb-mcp-server](https://github.com/Cyreslab-AI/exploitdb-mcp-server) | **MIT** (1 067 B) | 33 | 2026-09-20 | Busca exploits públicos para un CVE. **Lado CONSULTA**, y además responde *«¿está explotado?»*, que es el disparador del artículo 14 — pero no dispara nada |
| **echelongraph-mcp** | [echelongraph/echelongraph-mcp](https://github.com/echelongraph/echelongraph-mcp) | **MIT** (1 068 B) | 26 | 2026-11-30 | Grafo de inteligencia de seguridad vía MCP. Push el día de la medición. **Lado CONSULTA** |
| **cra-article14-triage** | [ddodevski/cra-article14-triage](https://github.com/ddodevski/cra-article14-triage) | **MIT** | 2 | 2026-11-28 | **La única pieza medida que decide SI NACE EL DEBER**: qué vulnerabilidad de un SBOM dispara la decisión de reportar bajo el art. 14 del CRA. **Creado el 2026-09-12 — el día SIGUIENTE a que la obligación empezó a vincular** |
| **cra-readiness-skill** | [Killerz007/cra-readiness-skill](https://github.com/Killerz007/cra-readiness-skill) | **Apache-2.0** | 5 | 2026-11-02 | *Skill* neutral de agente para preparación CRA. **Es una SKILL, no un servidor**: se copia dentro del agente, y por eso su licencia importa más que su estrella (ver trampa del KB travel: la skill es lo que nadie abre el LICENSE) |
| **cra-clock** | [GautamTalksDev/cra-clock](https://github.com/GautamTalksDev/cra-clock) | **Apache-2.0** | 1 | 2026-10-10 | El reloj del art. 14. Su descripción es la tesis del plano: *«24 hours starts the moment you know»* — **el plazo corre desde el CONOCIMIENTO, no desde el parche ni desde la publicación** |
| **vulnclock** | [CrOsman/vulnclock](https://github.com/CrOsman/vulnclock) | **Apache-2.0** | 1 | 2026-10-23 | Vigilancia de SBOM y vulnerabilidad conocida para el CRA sobre npm, Composer y Android |
| **cra-scope-cli** | [Usingthefork/cra-scope-cli](https://github.com/Usingthefork/cra-scope-cli) | **Apache-2.0** | 1 | 2026-08-01 | Prepara la notificación del art. 14 desde la línea de comandos. **Único creado ANTES de la vigencia** (2026-05-17) y el único sin push en cuatro meses |
| **bugsecure-mcp** | [kulinda-sec/bugsecure-mcp](https://github.com/kulinda-sec/bugsecure-mcp) | **Apache-2.0** | 2 | 2026-11-30 | MCP de una plataforma de *bug bounty*: navegar programas y trabajar reportes. **El único del lado INTAKE**, y es del lado del investigador, no del receptor |
| **secobserve-mcp** | [nh4ttruong/secobserve-mcp](https://github.com/nh4ttruong/secobserve-mcp) | **MIT** (1 066 B) | 2 | 2026-11-20 | MCP sobre gestión de vulnerabilidades/SBOM. **Lado CONSULTA** |
| **dtrack-mcp** | [drewrukin/dtrack-mcp](https://github.com/drewrukin/dtrack-mcp) | **MIT** (1 074 B) | 1 | 2026-04-25 | MCP sobre Dependency-Track. **Lado CONSULTA**, y es el complemento agéntico de la pieza que el pase 9 ya había identificado como la que responde *«¿qué desplegamos hace seis meses?»* |
| **euvd-cli** | [seifreed/euvd-cli](https://github.com/seifreed/euvd-cli) | **MIT** (1 068 B) | 2 | 2026-05-19 | Cliente de la **base europea EUVD**. No es un agente, y se tabula por lo que su existencia demuestra: ver la fila siguiente |

> 🔴 **EL DATO QUE DEBE CAMBIAR UNA PRIORIZACIÓN, Y ES UN CERO: la base de datos a la que el CRA
> enruta los reportes no tiene cliente abierto.** Búsqueda `EUVD api client` devuelve **TRES
> repositorios en todo GitHub**, con **2 ★, 2 ★ y 1 ★**: `seifreed/euvd-cli` (MIT), `seeseekey/euvd`
> (Apache-2.0, **sin push desde 2025-05-25**) y `serifyeu/euvd-rs` (MIT). **La EUVD es el registro
> europeo de vulnerabilidades que ENISA mantiene por mandato del artículo 12 de NIS2, y el
> ecosistema abierto le dedicó cinco estrellas en total.**

> **CORRECCIÓN METODOLÓGICA A UNA CONCLUSIÓN DEL PASE 9 DE ESTA MISMA KB, y la regla sale para la
> flota entera.** El pase 9 midió `CRA cyber resilience act sbom stars:>=50` → **1 repo, y era una
> awesome-list**, y concluyó que *«un reglamento con obligaciones de reporte vigentes no tiene ni una
> herramienta open source que lo nombre»*. **El conteo era correcto y la conclusión era un artefacto
> del instrumento:** la capa existe —cinco repositorios del art. 14, todos permisivos, todos de autor
> único— y **vive entera por debajo del piso de 50 ★ porque es más joven que su primera curva de
> estrellas**. Cuatro de los cinco fueron *creados* después del 2026-08-01. **REGLA NUEVA: cuando el
> deber tiene fecha de vigencia RECIENTE, hay que quitar el piso de estrellas y ordenar por
> `created_at`, o el instrumento informa un vacío donde hay un nacimiento.**

## Pase 18 (2026-12-01) — el plano de **la salida**: el deber con fecha más cercana de la KB y **CERO agentes**

**La medición, hecha antes de buscar candidatos y repetida con cuatro formulaciones:**

| Consulta | Repos en todo GitHub |
|---|---|
| `agent cloud switching compliance` | **0** |
| `cloud exit plan automation` | **0** |
| `data act switching agent` | 4 |
| `egress cost agent LLM` | 6 |
| `agent GDPR data export` | 4 |
| `switching charges egress` | **0** |
| `DMA gatekeeper compliance` | **0** |

**No hay filas que escribir y eso es el hallazgo, no un fallo del instrumento.** El Art. 29 del
Data Act retira todos los cargos de conmutación de nube el **2027-01-12 — seis semanas después de
este pase** — y **no existe en el mundo un solo agente, ni un plan de salida automatizado, para el
deber.** Es el intervalo deber-herramienta más corto medido en los 18 pases de esta KB.

### Contraste que impide leerlo como «el tema es nuevo»

El mismo instrumento, la misma hora: `AI agent FinOps` = **543**, `agent cloud cost` = **632**,
`LLM agent terraform` = **358**, `agent infrastructure as code` = **245**. **Hay casi 1.800
repositorios de agentes sobre nube y coste, y cero sobre el deber de dejar ir al cliente.** La capa
agéntica de este plano no está vacía por falta de interés en la nube ni por falta de interés en
agentes: **está vacía exactamente sobre la obligación.** El agente optimiza la factura del que se
queda; nadie automatiza la salida del que se va.

> **Por qué la ausencia es estructural y no coyuntural:** un agente de conmutación tiene que
> **declarar a un proveedor que el cliente ejerce un derecho**, y después **auditar la factura del
> proveedor** para comprobar que el cargo retirado efectivamente se retiró. Eso es adversarial: la
> contraparte del agente es quien le cobra. En los 18 pases, **cada vez que el agente tenía que
> actuar CONTRA el interés de quien opera el sistema, la capa estaba en cero** (travel: la
> declaración a la autoridad; healthcare c16; aquí: la factura del hiperescalador). **No es un hueco
> de producto, es un hueco de incentivo — y por eso lo paga el cliente, no el proveedor.**

### Lo adoptable que sí existe, y no es un agente: es el instrumento de prueba

Ninguno de los tres es «agente»; son **la evidencia sobre la que un agente razonaría**, y sin ellos
cualquier reclamación del Art. 29 es una afirmación sin número detrás.

| Repo | ★ | Licencia verificada | Qué aporta al deber |
|---|---|---|---|
| [opencost/opencost](https://github.com/opencost/opencost) | 6.838 ★ | Apache-2.0 (11.358 B) | Atribuye coste por carga: **la única forma de separar egreso de conmutación de egreso operativo** |
| [eclipse-edc/Connector](https://github.com/eclipse-edc/Connector) | 429 ★ | Apache-2.0 (10.172 B) | Mueve el dato bajo contrato legible por máquina, con la transferencia registrada |
| [microsoft/PAX](https://github.com/microsoft/PAX) | 32 ★ | MIT (1.075 B) | Exporta el log de auditoría de M365: portabilidad real publicada por el incumbente |

**Regla de método que este pase añade:** cuando la capa agéntica mide cero, **hay que medir también
la capa adyacente y publicar las dos cifras juntas.** «0 agentes de conmutación» solo es
interpretable al lado de «632 agentes de coste de nube»: el primero sin el segundo parece un tema
inmaduro, y los dos juntos muestran que el tema está maduro y el deber desatendido.

## Pase 19 (2026-12-01) — el plano de la **cartera de identidad**: la palabra «agente» ya está ocupada, y el agente real tiene **2 estrellas**

**El plazo más corto que esta KB midió nunca: 23 días.** El **2026-12-24** (Art. 5a(1) del
Reg. (UE) 2024/1183) cada Estado miembro debe ofrecer al menos una cartera de identidad digital.

Este plano llega con un problema de vocabulario que **afecta a este archivo más que a ningún
otro de la KB**, y por eso se documenta acá y no sólo en `repos/trending.md`:

1. **En el mundo SSI, «agent» significa agente de protocolo DIDComm, no agente LLM.**
   `openwallet-foundation/acapy` es literalmente *Aries Cloud **Agent** Python* (494★) y **no
   tiene nada de IA**. Lo mismo `credo-ts` (362★) y sus «agents». **Los puse en
   `repos/foundations.md`, no acá**: son librerías de protocolo, no deciden nada.
2. **Buscar `identity agent credential` por estrellas no devuelve NI UN repo del plano.** Los 10
   primeros son herramientas de identidad **para agentes de IA** (`phantom` 1 500★, `wirken` 221★,
   `deepsecure` 52★) y uno, `jettbrains/-L-` (177★), **es el informe «W3C Strategic Highlights
   September 2019»**: un documento con forma de repo.
3. **La intersección real está vacía:** `wallet AND ("AI agent" OR "LLM")` devuelve **cero**.

### Agentes del plano — **3 filas reales, y se dice que son tres**

| Nombre | Repo | Licencia | Stars | Último push | Descripción |
|--------|------|----------|-------|-------------|-------------|
| plenipo | [plenipo-net/plenipo](https://github.com/plenipo-net/plenipo) | **Apache-2.0** | 2 | 2026-12-01 | **El único repo que une cartera de identidad y agente de IA.** Su tesis está en el título: *«Mandates, not full powers»* — autorización anclada en la EUDI Wallet para que un agente actúe **con un mandato acotado y verificable**, no con poder general. **Ninguna búsqueda con vocabulario de agente lo encuentra**: apareció sólo ordenando `openid4vp` por `pushed_at`. Empujado hoy. |
| credimi | [ForkbombEu/credimi](https://github.com/ForkbombEu/credimi) | **AGPL-3.0** | 19 | 2026-12-01 | Plataforma de **conformidad e interoperabilidad automatizada** para EUDI: lo más cercano a un agente de cumplimiento que existe en el plano. **AGPL-3.0 ⇒ se opera como servicio separado, no se vendoriza en un entregable propietario.** A 23 días del plazo la conformidad es el cuello de botella, y esto tiene 19★. |
| mosip-ai-toolkit | [mosip/mosip-ai-toolkit](https://github.com/mosip/mosip-ai-toolkit) | **MIT** | 0 | 2026-11-18 | La plataforma de identidad de APAC construyendo **sus propios** activos de IA reutilizables. MIT, seis semanas de vida, 0★. Señal de dirección, no herramienta lista. |

**Por qué no hay cinco filas:** porque no hay cinco agentes. Rellenar con `acapy` y `credo-ts`
—que el buscador ofrece como «agents»— **mentiría sobre la forma del ecosistema**. Es la misma
decisión de clasificación del pase 12 con las máquinas de grafo de código (~330 000★ que **no**
entraron acá) y por el mismo motivo declarado: **no deciden nada**.

### El contraste que impide leer esto como «el tema es nuevo»

El tema **no** es nuevo ni pequeño: la capa de **protocolo y plataforma** del mismo plano suma
**más de 2 600★ vivas** (`keycloak` 38 161★ aparte, `acapy` 494★, `credo-ts` 362★, `walt-id`
330★, `multipaz` 303★, `nl-wallet` 278★, `ssi` 266★, `bifold-wallet` 204★, `procivis/one-core`
164★…), ocho gobiernos publican código y la Comisión Europea mantiene **más de 20 repos**.
**Lo que mide cero es la capa que decide.**

> **Regla de método reafirmada (pase 18 la introdujo, este pase la confirma en otro plano):**
> cuando la capa agéntica mide cero, hay que **publicar también la cifra de la capa adyacente**.
> «3 agentes / 21★» a solas parece un tema inmaduro; «3 agentes / 21★ contra >2 600★ de
> protocolo y 8 gobiernos» muestra un tema **maduro con la capa de decisión desatendida** — que
> es una oportunidad, no una ausencia.

### La forma del hueco, dicha con precisión

A 23 días del plazo, lo que **no** existe open source no es la cartera (existe, ocho veces) ni el
verificador (existe, en seis lenguajes). Lo que no existe es **el que decide**:

- **nadie** cruza «¿este Estado miembro ya ofrece cartera?» contra «¿mi flujo la acepta?» — y la
  respuesta cambió cuatro veces en noviembre;
- **nadie** decide si una presentación recibida es **admisible** (firma, vigencia del emisor,
  nivel de garantía) en vez de solamente *parseable*;
- **nadie** administra el **mandato** de un agente que actúa por una persona — excepto `plenipo`,
  con 2★.

Las recetas **P60–P63** en `compose/patterns.md` atacan esas tres cosas.

---

## Pase 20 (2026-12-02) — el plano de la **responsabilidad por producto defectuoso**: el software ES un producto, y **la licencia no es un escudo**

**El reloj más corto que jamás midió esta KB: SIETE DÍAS.** El **2026-12-09** vence el plazo de
transposición de la **Directiva (UE) 2024/2853** (nueva Directiva de Productos Defectuosos, PLD),
que **deroga la 85/374/CEE** e incluye expresamente al **software en la definición de producto**
(Art. 4; el considerando 13 alcanza sistemas operativos, firmware, aplicaciones y **sistemas de IA**,
*irrespective of the method by which the software is supplied*). El pase 19 entró con 23 días; éste
entra con siete.

**VIRGEN POR CENSO DE ANCLA, HECHO ANTES DE BUSCAR**, sobre 11 280 líneas y 9 archivos:
`liability` **0**, `product liability` **0**, `PLD` **0**, `2024/2853` **0**, `strict liability` **0**,
`defect` **0**, `defectiveness` **0**, `burden of proof` **0**, `warranty` **0**, `damages` **0**,
`indemnity` **0**, `insurance` **0**, `consumer` **0**, `post-market` **0**, `risk register` **0**,
`disclosure of evidence` **0**, `transposition` **0**, `Directive 85/374` **0**.

Que **`liability` diera CERO en 11 280 líneas de una KB de tecnología** es el hallazgo de curaduría
del pase: diecinueve pases optimizaron **qué se puede entregar** y ninguno preguntó **quién paga
cuando lo entregado falla**.

**Y SE DECLARA LO QUE NO ERA VIRGEN, en vez de revenderlo:** `SBOM` 53, `SPDX` 38, `CSAF` 31,
`sigstore` 15, `CycloneDX` 13, `VEX` 10, `SLSA` 10, `recall` 10, `in-toto` 7, `provenance` 5,
`model card` 5, `security.txt` 4, `OpenVEX` 3, `OpenTelemetry` 3. El substrato de evidencia ya
estaba en la KB; **lo que no estaba es el régimen que lo convierte en prueba.**

### La tesis, y es la **inversión** del método de los diecinueve pases anteriores

Esta KB viene afinando una sola idea desde el pase 16 («la licencia deja de ser propiedad del
repo») hasta el 19 («el prefijo del nombre es la licencia»). El pase 20 la rompe por el otro lado:

> **La permisividad gobierna si PODÉS ENTREGAR. La actividad comercial gobierna si PAGÁS.
> Son ejes ORTOGONALES, y esta KB sólo había medido uno.**

El **Art. 2(2)** excluye el software libre y de código abierto **sólo cuando se desarrolla o
suministra FUERA de una actividad comercial** — protege al *mantenedor*, no al *integrador*. El
**Art. 8(1)** hace responsable **como fabricante** a quien integra un componente en su producto en
el curso de una actividad comercial, **incluidos los componentes defectuosos integrados bajo su
control**. Para un estudio que entrega: **MIT y Apache-2.0 no cambian NADA de la exposición.**

### La medición que lo cierra, hecha sobre los bytes de este pase

Se leyeron **19 licencias por bytes** con `sha256`. **18 de 19 contienen renuncia de garantía o
limitación de responsabilidad** (`AS IS`, `WITHOUT WARRANTIES`, `IN NO EVENT SHALL ... BE LIABLE`).
La única que no es `Orca-AI-Incident-Archive`, **y no es una excepción real**: es la forma *corta* de
CC BY 4.0, que omite el descargo que el código legal completo sí trae en su §5.

**Y bajo la PLD esas 18 cláusulas no valen frente al dañado.** El descargo rige la relación
*licenciante → licenciatario*; la responsabilidad del Art. 8(1) es **objetiva y frente a la
víctima**, que nunca firmó la licencia. Dicho sin vueltas: **el párrafo en mayúsculas que todo
repo trae, y que esta KB tabuló 19 veces como «permisivo», no exime de este régimen a quien entrega.**

### Agentes del plano — **6 filas reales, y se dice que son seis**

Todas con URL resuelta por `git ls-remote` y **licencia leída por bytes** (código HTTP **más**
tamaño, nunca la veracidad de la cadena).

| Agente | Repo | ★ | Licencia (leída por bytes) | Qué hace en este plano | Último push |
|---|---|---|---|---|---|
| cra-agent | https://github.com/kulkarnirohit123/cra-agent | 394 | Apache-2.0 — 11 314 B `e056bd027b66` | IA agéntica autónoma para cumplimiento del CRA: escanea repos y tría hallazgos. **El agente más estrellado del plano** | 2026-08-15 |
| caura | https://github.com/caura-ai/caura | 576 | Apache-2.0 — 11 355 B `fbdb66635fe0` (+ NOTICE 1 650 B) | Memoria compartida **gobernada** para flotas de agentes; es la capa de retención que el Art. 9 vuelve exhibible | 2026-12-01 |
| EuConform | https://github.com/Hiepler/EuConform | 130 | **MIT** — 1 073 B `65335056589f` | Clasificación de riesgo del AI Act + pruebas de sesgo. **La única fila MIT del tier de agentes** | 2026-11-11 |
| conductai | https://github.com/sseshachala/conductai | 32 | Apache-2.0 — 11 317 B `53e7bd66d5d4` (+ NOTICE 509 B) | Gobierno en **tiempo de ejecución**: permite, advierte o bloquea cada llamada a modelo y a herramienta **antes** de que ocurra | 2026-12-02 |
| vex-studio | https://github.com/SecPod-OpenSource/vex-studio | 28 | **Apache-2.0 TRUNCADO** — 10 132 B `545deffeb974` (la API dice `NOASSERTION`) | Autoría guiada de VEX para mantenedores: de cero a documento publicado en un comando | 2026-05-27 |
| Adsum-IoT-Coder | https://github.com/adsumnetworks/Adsum-IoT-Coder | 28 | Apache-2.0 — 11 344 B `3b811f171e32` (+ NOTICE 1 257 B) | Agente de codificación para firmware IoT embebido (ESP32/ESP-IDF, Nordic) — **donde el software vuelve a ser cosa mueble** | 2026-10-22 |

### La trampa de licencia del tier, y **derrota a la etiqueta de la API**

`vex-studio` aparece como **`NOASSERTION`** en la API de GitHub. La lectura por bytes muestra
**Apache License Version 2.0 en 10 132 B**: es el texto Apache **recortado**, y por eso el
clasificador de GitHub no lo empareja. **`NOASSERTION` acá no significa «no hay términos»
ni «términos raros»: significa Apache-2.0 reeditado.**

### El contraste que impide leer esto como «el tema es nuevo»

No lo es: la capa de evidencia tiene **años** y está sana (`SBOM` 53 y `CSAF` 31 en esta misma KB).
Lo que no existe es un agente que razone sobre **defectuosidad**. Censo hecho: `cra-agent` (394★) y
`conductai` (32★) razonan sobre **cumplimiento** y sobre **política de ejecución**; ninguno de los
seis construye el expediente de «este producto no era defectuoso al momento de su puesta en
circulación», que es exactamente la carga que la PLD invierte. **El hueco no es de substrato: es de
la pieza que convierte el substrato en defensa.**

## Pase 21 (2026-12-03) — el plano de la **declaración energética del cómputo**: ocho repos nacidos en cinco meses, **ninguno por encima de 1 estrella**, y uno que vivió **cuatro minutos**

**El plano.** Veinte pases de esta KB midieron *qué se puede entregar*, *quién paga cuando lo
entregado falla*, *cómo se sale* y *quién es uno*. Ninguno preguntó **qué consume lo entregado y
quién está obligado a declararlo**. El censo ancla lo confirma antes de buscar: `emisiones|emissions`
**0**, `sostenibilidad|sustainability` **0**, `GHG Protocol|scope 2|scope 3` **0**,
`software carbon intensity|green software` **0**, `EED|Energy Efficiency Directive` **0**,
`2024/1364` **0**, `eficiencia energética|energy efficiency` **0**, `uso de agua|water usage` **0**,
`EnEfG` **0** sobre 12.253 líneas.

**Y el hallazgo de curaduría es que la pieza ya estaba en la KB, leída por el eje equivocado.**
`sustainable-computing-io/kepler` **ya figura** en `repos/foundations.md` y en `compose/patterns.md`
desde pases anteriores — pero como herramienta de **costo** («consumo energético por pod», y en
`intel/trends.md`: «`infracost`, `openmeter`, `kepler` — y ninguna sabe qué es un agente»). El único
`PUE` del archivo vive dentro de una frase de **precios** (`intel/market.md:841`). Misma herramienta,
**eje distinto**: la KB medía kWh como *gasto* y nunca como *obligación declarable*.

### El tier de agentes, medido — y la respuesta honesta es que **no hay un agente mantenido**

Nueve repos vivos, verificados con `git ls-remote` y medidos con `search/repositories`. Se ordenan
por lo único que los separa, que es la fecha de creación, **no las estrellas**:

| Repo | Licencia (medida) | ★/forks | Creado | Último push | Qué es realmente |
|---|---|---|---|---|---|
| [jeremylongworth-source/AgentSustain](https://github.com/jeremylongworth-source/AgentSustain) | **MIT** | 1★/1f | 2026-10-09 | 2026-12-01 | *Skillsets* de sostenibilidad para agentes (energía, agua, residuos). Lo más cercano a una pieza reutilizable del lote |
| [mahmudul-islam32/carbon-aware-k8s-scheduler](https://github.com/mahmudul-islam32/carbon-aware-k8s-scheduler) | **MIT** | 1★/0f | 2026-10-29 | 2026-11-04 | Planificador *batch* de K8s que corre Jobs en ventanas limpias de la red **alemana**; falla abierto si no hay dato |
| [andrzimin72/Carbon-Aware-Deep-Reinforcement-Learning-Platform-](https://github.com/andrzimin72/Carbon-Aware-Deep-Reinforcement-Learning-Platform-) | **Apache-2.0** | 0★/0f | 2026-11-03 | 2026-11-05 | Controlador de K8s con agente PPO recurrente que liga pods a nodos geodistribuidos |
| [Zalayetha/Carbon-Scout](https://github.com/Zalayetha/Carbon-Scout) | **sin licencia** (`spdx: null`) | 0★/0f | 2026-09-29 | 2026-11-11 | Agente de inteligencia de mercado de carbono; cita POJK, CBAM, GHG Protocol y GRI |
| [sp-ankitprajapati/carbonledger](https://github.com/sp-ankitprajapati/carbonledger) | **sin licencia** (`spdx: null`) | 0★/0f | 2026-07-23 | 2026-10-28 | Facturas → alcances 1/2/3 → PDF alineado a ESRS E1. El más cercano a **emitir un artefacto regulatorio** |
| [ksahdsambn/carbonledger](https://github.com/ksahdsambn/carbonledger) | **sin licencia** (`spdx: null`) | 0★/0f | 2026-10-12 | 2026-10-18 | Evidencia mixta (PDF, planillas, fotos) → informe GHG Protocol con traza. Corre en Gemini/Firebase |
| [vishakha2121/ai-sustainability-agent](https://github.com/vishakha2121/ai-sustainability-agent) | `NOASSERTION` | 0★/0f | 2026-09-19 | 2026-09-19 | Plataforma ESG con ML; creado y empujado **el mismo día** |
| [DadiDevaki1166/EcoTrace](https://github.com/DadiDevaki1166/EcoTrace) | **sin licencia** (`spdx: null`) | 0★/0f | 2026-10-10 **15:54Z** | 2026-10-10 **15:58Z** | Tres agentes CrewAI: CSV de energía → auditoría en Markdown. **Vivió cuatro minutos** |
| [zemdom/carbon-aware-scheduling](https://github.com/zemdom/carbon-aware-scheduling) | **sin licencia** (`spdx: null`) | 5★/1f | 2023-01-03 | **2023-01-29** | El **más estrellado** del tier y el **único muerto**: 3 años 10 meses sin push |

**Lo que esa tabla dice, y es el hallazgo del tier:** ocho de los nueve se crearon en los **últimos
cinco meses** (2026-07 a 2026-11) y **ninguno de esos ocho pasa de 1 estrella**; el único con 5
estrellas es de 2023 y está muerto. O sea: **la fecha de obligación ya reclutó desarrolladores y se
ve en `created_at`, nunca en las estrellas** — es la regla 70 de `intel/trends.md` reproducida en un
plano nuevo, y acá con una resolución que no se había alcanzado: **cuatro minutos** de vida
medibles. Y **4 de 9 no tienen licencia alguna**, así que la mayoría del tier **no es construible**
por un estudio, con independencia de su calidad.

**Slug muerto, publicado como código y nunca como enlace:** `MohdAltamish/Carbon-Tracker` —
descrito rasgo por rasgo por los resúmenes de búsqueda (agente de GitLab Duo que calcula CO₂ por
job de CI/CD y postea en los Merge Requests, «construido con GitLab Duo Agent Platform +
Claude»), **404 en `ls-remote`**. Segundo control negativo del pase: `cnaught/carbonlog`, el plugin
que una nota de prensa de marzo 2026 dice que CNaught liberó, **tampoco resuelve** con ese slug.
Los dos son el mismo recordatorio: *una descripción con licencia y características no es evidencia
de existencia; `ls-remote` lo es.*

## Pase 22 (2026-12-04) — el plano de la **reparabilidad y la longevidad del software**: el deber venció hace cuatro meses y **el tier de agentes es cero**, porque el artefacto normativo es un `.docx`

**Censo ancladо ANTES de buscar en web** (19 de 20 términos en CERO sobre los 8 ficheros de esta KB): `repair` 0, `reparab` 0, `durabilit` 0, `ecodesign` 0, `spare part` 0, `LineageOS` 0, `postmarketOS` 0, `iFixit` 0, `longevit` 0, `parts pairing` 0, `refurbish` 0, `obsolescen` 0, `Open Repair` 0, `2024/1799` 0, `firmware update` 0, `end of support` 0, `update period` 0; único distinto de cero, `EOL` 1 (incidental, otro sentido).

**FRONTERA DECLARADA CON EL PASE 15 (PQC):** PQC **NO es territorio virgen** en esta KB (59 apariciones, 9 cabeceras; `CBOM` 32/3; `RSA` 44/5) y por eso **no se reabre**. El pase 15 cubrió el inventario criptográfico y la PKI; este pase cubre el inventario **de piezas, información de reparación y vida del sistema operativo**. Cero solape de vocabulario, comprobado: `crypto agility` 0, `cryptographic inventory` 0, `CNSA` 0.

### El tier de agentes, medido — y la respuesta honesta es que **NO EXISTE un agente de este plano**

No hay ningún agente open source mantenido que razone sobre reparabilidad, piezas de repuesto o vida del soporte. Lo que existe es **capa de investigación** y **capa de herramienta de recuperación de dispositivo**, y se listan como lo que son. **Son 4 filas reales y se dice que son cuatro**, en vez de rellenar hasta cinco.

| Activo | Repo / fuente | Licencia (API) | ★ | Último push | Qué es REALMENTE |
|---|---|---|---|---|---|
| Suite de la comunidad de reparación | https://github.com/TheRestartProject/restarters.net | GPL-3.0 | 29 | 2026-12-03 | Lo más vivo del plano: empujado **ayer**. Gestiona eventos de reparación y la captura de datos que alimenta ORDS. No es un agente: es la aplicación que produce el dato |
| Utilidad de flasheo/recuperación MediaTek | https://github.com/bkerler/mtkclient | GPL-3.0 | 1654 | 2026-11-25 | **El repo más estrellado del plano con diferencia**, y es recuperación de dispositivo a bajo nivel, no cumplimiento. GPL-3.0 ⇒ no empotrable en entregable propietario |
| Clasificación de fallos por LLM desde reporte textual | arXiv 2507.00742 | n/a (paper) | n/a | 2025-07 | **La única pieza que apunta a un agente de este plano**: 27 modelos abiertos de 1B–72B clasificando fallos de hardware a partir de reportes de usuario. Mejores: `llama-3.3-70b-instruct`, `mistral-small-24b-instruct`, `qwen2.5-32b-instruct` |
| Banco de reparación de hardware | HWE-Bench (arXiv 2604.14709) | n/a (paper) | n/a | 2026-04 | 417 instancias de PR históricos en Verilog/SystemVerilog y Chisel. Los modelos abiertos van **>23 % por detrás** de los propietarios; el mejor abierto, GLM 5.1, 63,1 % |

### ⚠️ TRES HOMÓNIMOS, Y EL DE ESTA KB ES EL PEOR DE LA FLOTA PORQUE **PARECE DE ESTA KB**

Controles negativos declarados. **NO son activos de este plano** y se registran para que un pase futuro no los compile como tales:

| Falso positivo | Repo | ★ | Qué es de verdad | Por qué engaña aquí |
|---|---|---|---|---|
| `mangiucugna/json_repair` | https://github.com/mangiucugna/json_repair | 5149 | Repara JSON malformado **de salidas de LLM** | Es el hit más estrellado de `repair` después de una librería GAN, y en una KB de agentes de IA **parece pertinente**. No lo es |
| `josdejong/jsonrepair` | https://github.com/josdejong/jsonrepair | 2421 | Repara documentos JSON inválidos | Segundo del mismo homónimo, por si el primero se descarta |
| `AgentDebugX/AgentDebugX` | https://github.com/AgentDebugX/AgentDebugX | 77 | **MIT** — observabilidad y reparación de fallos **de agentes LLM** | Es el ÚNICO MIT que devuelve una búsqueda de «agente + repair», y repara **agentes**, no dispositivos |

**Medición del homónimo, no estimación:** `repair` ordenado por estrellas devuelve `PaddlePaddle/PaddleGAN` (8037), `json_repair` (5149), `go-fastdfs` (4142), `Nanako0129/sepia` (4023), `bilibilitv1.6.6-repair` (2650), `jsonrepair` (2421), `DBRepair` (1782), `UVtools` (1664) ⇒ **0 de 8 son reparación de dispositivos**. Y el tercer orden: «hardware **bug** repair» es reparación de **código Verilog**, no de hardware.

## Pase 23 (2026-12-04) — el plano de la **garantía de edad**: **el tier de agentes es CERO**, lo que existe es un tier de MEDICIÓN, y el código más estrellado del plano sirve para **derrotar** la compuerta

**Censo anclado antes de buscar:** 10 de 11 términos en cero sobre 13.523 líneas (`age verification`
0, `age assurance` 0, `verificación de edad` 0, `age estimation` 0, `Online Safety Act` 0, `COPPA` 0,
`minors` 0, `euCONSENT` 0; único acierto `menores` 1, atribuido a `intel/market.md:212`).
**Frontera contra el pase 19:** ese pase midió cómo se **transporta** un atributo; este mide **quién
está obligado a preguntarlo** y qué pasa con quien no supera la compuerta.

### No hay agentes, y se dice en vez de rellenarse

**CERO agentes de IA del plano.** Búsquedas corridas que devolvieron cero: `age verification`
(12.138 resultados, **0 pertinentes** en los 8 primeros), `age assurance` (492, **0**),
`age restriction compliance platform` (**1**, y era un fichero de ToS de NiceHash),
`zero knowledge proof age` (68, nada con tracción ni mantenimiento).

**Lo que SÍ existe es un tier de MEDICIÓN por aprendizaje automático: estimación facial de edad.** No
son agentes y no se presentan como tales. **Importan por una razón concreta y verificable:** la
evaluación rápida de Ofcom del umbral 16+ (documento fechado **2026-10-29**) identifica la
**estimación facial de edad** entre los métodos capaces de ser «altamente efectivos», junto con el
cotejo de documento con foto, los servicios de identidad digital y la comprobación bancaria. **Es el
único de los cuatro métodos con una capa abierta y permisiva real.**

**Son 5 filas y se dice que son 5.** Las 5 resueltas por `ls-remote` el 2026-12-04, 0 muertas.

| Modelo / recurso | Repo | Licencia | ★ | Último empuje | Qué es, y la advertencia |
|---|---|---|---|---|---|
| SwinFace | [lxq1000/SwinFace](https://github.com/lxq1000/SwinFace) | **MIT** (leído: 1.064 B, `f0b638a9a975`) | 143 | 2025-10-14 | Transformer Swin multitarea: reconocimiento facial **+ estimación de edad** + atributos + expresión. El más capaz del tier, y el multitarea es su riesgo: **trae reconocimiento facial puesto, y un sistema de garantía de edad que identifica personas deja de ser minimizador de datos.** Hay que desactivar cabezas, no sólo ignorarlas. |
| Facial Age Estimation (PyTorch) | [Ebimsv/Facial_Age_estimation_PyTorch](https://github.com/Ebimsv/Facial_Age_estimation_PyTorch) | **MIT** (leído: 1.060 B, `fd05f8a722f9`) | 89 | **2026-11-06** | **El más vivo del tier.** Pipeline de entrenamiento y evaluación de estimación de edad, no sólo pesos. Es el punto de partida razonable para una línea base propia. |
| Facial Age Estimation Benchmark | [paplhjak/Facial-Age-Estimation-Benchmark](https://github.com/paplhjak/Facial-Age-Estimation-Benchmark) | **MIT** | 73 | 2025-07-22 | **Banco comparativo**, no modelo. Es la pieza que exige Ofcom: no sirve instalar un método, hay que **demostrar** que es altamente efectivo. **Esta fila es evidencia, no producto.** |
| FP-Age | [ibug-group/fpage](https://github.com/ibug-group/fpage) | **MIT** | 62 | 2022-04-02 | Estimación de edad apoyada en *face parsing*, para imágenes «en el mundo real». **DORMIDO desde 2022: se cita como referencia de arquitectura, no se pone en producción.** |
| IMDB-Clean (dataset) | [yiminglin-ai/imdb-clean](https://github.com/yiminglin-ai/imdb-clean) | **MIT** | 54 | 2023-10-14 | Versión limpiada de IMDB-WIKI para estimación de edad. **Es DATO, no código, y el sesgo demográfico de los datasets de edad de celebridades es el riesgo central de equidad del plano** — Ofcom exige que el método sea «justo», y eso se mide por subgrupo o no se mide. |

### 🔴 El tier que domina el plano por estrellas es el de ELUSIÓN, y hay que diseñar contra él

**Esto no es color: es un requisito de arquitectura.** El código de verificación de edad más estrellado
del open source es código para **derrotarla**, y suma **5.714★ frente a los 329★** de la
implementación de referencia de la Comisión Europea: **~17 a 1.**

| Herramienta de elusión | Repo | Licencia | ★ | Último empuje |
|---|---|---|---|---|
| Simple YouTube Age Restriction Bypass | [zerodytrash/Simple-YouTube-Age-Restriction-Bypass](https://github.com/zerodytrash/Simple-YouTube-Age-Restriction-Bypass) | **MIT** | 2.468 | 2025-04-11 |
| k-id age verifier (Discord, Twitch, Kick, Quora) | [xyzeva/k-id-age-verifier](https://github.com/xyzeva/k-id-age-verifier) | **sin licencia** (⇒ sin permiso de uso: no se toca) | 1.774 | 2026-09-25 |
| age-verification-bypass (extensión de navegador) | [helloyanis/age-verification-bypass](https://github.com/helloyanis/age-verification-bypass) | **MIT** | 1.472 | **2026-12-04, el día de la medición** |

**Y un cuarto repo que no elude sino que AUDITA, y conviene conocerlo porque es el que genera titulares:**
[BryanLunduke/DoesItAgeVerify](https://github.com/BryanLunduke/DoesItAgeVerify) (**BSD-2-Clause**,
1.893★, 2026-08-03) rastrea **qué sistemas operativos de código abierto piden verificación de edad**.
**Señal cultural medible: la vigilancia pública del plano ya tiene casi 1.900★ y está del lado del
escrutinio, no del cumplimiento.**

**Las dos mediciones independientes del hueco, y ahora tienen causa:** Reuters abrió **50 cuentas**
declarando 16 años tras entrar en vigor la ley australiana y **sólo Kick** exigió prueba de edad;
CGI.br/NIC.br halló **21 de 25** servicios sin verificación de edad en el registro en Brasil (estudio
**previo** a la ley). **Con una cadena de elusión mantenida, popular y permisiva, el incumplimiento
deja de explicarse por desidia. La consecuencia para la propuesta es directa: se especifica contra un
adversario activo, y se entrega EVIDENCIA de eficacia, no una integración.**

### ⚠️ Trampas de búsqueda medidas en este pase (no las repitas)

- **`age` es PREFIJO de `agent`:** 4 de los 8 primeros resultados de `age verification` son frameworks
  de agentes de IA (`mini-swe-agent` 10.305★, `teaql-agent-kit` 2.823★, `agency-orchestrator` 2.528★,
  `Agentlas-OS` 1.412★). **En esta KB ese ruido se disfraza de hallazgo.**
- **`assurance` → *quality assurance*:** 0 de 8 pertinentes.
- **Busca por NÚMERO DE NORMA:** `iso 18013-5 mdoc verifier` → **9 resultados, 7 útiles (~78 %)**;
  `age verification` → 12.138 resultados, **0 útiles**. **El `total_count` se mueve en sentido inverso
  a la utilidad.**

## Pase 24 (2026-12-05) — el plano de la **decisión de empleo automatizada y la gestión algorítmica del trabajo**: el substrato es maduro, permisivo y abundante, y la capa del DEBER tiene **3 estrellas**

**El plano:** quién queda **contratado, puntuado, asignado, suspendido o despedido por un sistema**, y
quién está obligado a **auditar ese sistema y publicar el resultado**. No es el plano de la
equidad como virtud: es el de la **métrica que una ley nombra por su nombre**.

**VIRGEN POR CENSO DE ANCLA, HECHO ANTES DE BUSCAR**, sobre 14.389 líneas y 9 archivos:
`algorithmic management` 0, `gestión algorítmica` 0, `worker surveillance` 0, `works council` 0,
`platform work` 0, `rider` 0, `gig` 0, `bias audit` 0, `AEDT` 0, `Local Law 144` 0, `fairness` 0,
`fairlearn` 0, `disparate impact` 0, `adverse impact` 0, `hiring` 0, `recruitment` 0,
`trabajador` 0, `employee` 0, `bias` 0, `patent` 0, `escrow` 0.

**Y SE DECLARA LO QUE NO ERA VIRGEN, en vez de revenderlo —** porque esta KB ya había **mencionado**
el deber sin medirlo nunca: `empleo` **4**, y las cuatro son de `intel/market.md` (líneas 276, 379,
424, 2484): dos nombran *«las reglas de Illinois sobre IA en empleo»* y una dice que *«la IA aplicada
a empleo está clasificada como alto riesgo»* en los proyectos de Brasil y Colombia. ★ **El plano
estuvo nombrado como adyacencia regulatoria en tres secciones regionales y NUNCA se midió su
suministro. Eso no es territorio virgen: es territorio SOBREVOLADO, y es peor, porque el lector de
la KB podía creer que estaba cubierto.** También: `sesgo` 6 (cinco son sesgo de lectura de licencias
y de datasets de edad; sólo `agents/top.md:742`, EuConform, toca pruebas de sesgo del AI Act),
`auditoría` 40 y `audit` 27 (**ninguna es auditoría de sesgo**: son auditoría de seguridad y de
licencias), `contratación` 1 (es contratación **pública**).

### ★★★ EL RESULTADO CENTRAL, Y ES UNA ASIMETRÍA DE SUMINISTRO MEDIDA, NO UN ARGUMENTO

**La máquina que decide es abundantemente abierta. La métrica que la ley le exige reportar no existe.**
Censo `total_count` **emparejado con `stars:>=10`** (instrumento 7 de travel 40 — el total solo no
mide suministro; la DIFERENCIA entre las dos columnas es el hallazgo):

| Consulta | `total_count` | `stars:>=10` | Lectura |
|---|---|---|---|
| `applicant tracking system` | **3.352** | **41** | La máquina que decide: suministro sano |
| `bias audit` | 1.919 | 18 | Difuso, casi nada del plano |
| `disparate impact` | 158 | 6 | El concepto jurídico, en papers |
| `automated employment decision` | 55 | **1** | El término **exacto** de la ley de NY |
| `four-fifths rule` | 18 | **0** | **La regla de los cuatro quintos: CERO** |
| `adverse impact ratio` | 3 | **0** | **El número que hay que publicar: CERO** |
| `impact ratio hiring` | 4 | 1 | — |
| `worker surveillance` | 75 | **0** | — |
| `EEOC compliance` | 16 | **0** | — |
| `GDPR article 22 automated decision` | 1 | **0** | El derecho europeo a no ser decidido por una máquina |
| `platform work directive` | 11 | **1** | Y el deber **venció hace tres días** |

⇒ **La `four-fifths rule` (el test de las Uniform Guidelines de la EEOC, 1978, y la base del
*impact ratio* que la Local Law 144 obliga a PUBLICAR) tiene 18 repos y NINGUNO pasa de 10
estrellas.** El *impact ratio* propiamente dicho: **3 repos, cero por encima de 10 estrellas.**

### ⚠️ TRAMPA DE FRASE, Y ESTA VEZ DESTRUYE EL CENSO DEL PLANO ENTERO — confirmación de la regla del pase 23

`algorithmic management` devuelve **9.746 repos y 147 por encima de 10 estrellas**. Un censo
ingenuo habría escrito «plano bien abastecido». **Lo revisé ordenado por estrellas y NO HAY UNO SOLO
del plano:** el primero es `open-edge-platform/anomalib` (6.453★, detección de anomalías: *«algorithms»*
+ *«experiment management»*), y siguen frameworks de ***trading* algorítmico** (`Thomvanoorschot/zigma`
102★), gestión de **cartera** (`mayabenowitz/Hedgecraft` 94★) y contabilidad de gestión
(`hkpeaks/peaks-consolidation` 107★). **`algorithmic management` no es una frase para la API de
búsqueda: es «algorithmic» AND «management», y las dos palabras viven en dos industrias enormes que
no son ésta.**

**Y el caso límite, que es el peor de la serie:** `platform work directive` ordenado por estrellas
devuelve **PRIMERO `jettbrains/-L-` (177★, un volcado de un informe del W3C de 2019)**, después
*dumps* de exámenes de certificación y un blog en Vue. **El único repo real de la Directiva aparece
en el puesto SIETE con CERO estrellas.** ⇒ **Serie de la flota:** `tenan` (retail 23), `egress`
(ent 35), `GloBE` (ent 36), `EAD/AtoM` (media 72), `repair` (technology 22), `MEDIF` (travel 39),
`age`⊂`agent` / `mdoc`⊂`customDocument` (technology 23), `European Health Data Space`→juego de
navegador (travel 40), **`algorithmic management`→*trading* y `platform work directive`→informe del
W3C (technology 24).**

**DOS TRAMPAS DE HOMÓNIMO NUEVAS, y las dos son de esta KB contra sí misma:**
- **`HR` → `HR 7404`.** El único acierto de `HR` en los 9 archivos es `intel/market.md:840`, y **no es
  *Human Resources*: es el prefijo de un proyecto de ley de la Cámara de Representantes de EE. UU.**
  (el *Fair Repair Act*, pase 22). **El acrónimo del sector de este plano es, en una KB que cubre
  regulación estadounidense, el prefijo de TODA la legislación de una cámara.** Nueva clase:
  **el acrónimo sectorial que colisiona con una CITA NORMATIVA.**
- **`gatekeeper` → `open-policy-agent/gatekeeper`.** Los 6 aciertos son el *admission controller* de
  Kubernetes (`repos/foundations.md:661`, 4.302★) y las cadenas de censo del pase 18
  (`DMA gatekeeper compliance` 0). Ninguno es el *gatekeeper* designado de la DMA.

### El tier del DEBER — **4 filas reales, y la mayor tiene 3 estrellas. Se dice que son 4.**

Todo lo de abajo: existencia por `git ls-remote` **al momento de publicar** y licencia **leída del
archivo por bytes** con `sha256`.

| Repo | Licencia (leída) | ★ | Creado | Push | Qué es, y el límite |
|---|---|---|---|---|---|
| [tobiascanavesi/aedt-audit](https://github.com/tobiascanavesi/aedt-audit) | **Apache-2.0**, `LICENSE` 11.358 B `cfc7749b96f6` | **3** | 2026-10-02 | 2026-10-02 | **El artefacto más exacto del plano que existe en el open source**: tasas de selección/puntuación de la Local Law 144, *impact ratios* y la regla de los cuatro quintos de la EEOC. **Tres estrellas.** |
| [GeunwooH/complylens](https://github.com/GeunwooH/complylens) | **MIT**, `LICENSE` 1.067 B `508a5df1b446` | **0** | 2026-09-12 | 2026-09-12 | Análisis de auditoría de sesgo LL144/AEDT + cumplimiento multi-estado. Un solo *push*. |
| [CSOAI-ORG/meok-eu-platform-worker-mcp](https://github.com/CSOAI-ORG/meok-eu-platform-worker-mcp) | **MIT**, `LICENSE` 1.090 B `877954ab0553` | **0** | 2026-10-08 | 2026-10-08 | **El único artefacto abierto de la Directiva (UE) 2024/2831 del mundo.** Servidor MCP, 28 ficheros, `server.py` de 667 líneas, 8 herramientas. **CLONADO Y LEÍDO — ver las tres advertencias abajo.** |
| [dungnotnull/recruitment-process-audit-agent-skill](https://github.com/dungnotnull/recruitment-process-audit-agent-skill) | **MIT**, `LICENSE` 1.067 B `747315dfe800` | 4 | 2026-07-02 | 2026-07-02 | *Skill* de auditoría del proceso de reclutamiento. Es **metodología**, no dependencia. |

**NO es una quinta fila y se dice por qué:** [dungnotnull/ai-bias-auditing-agent-skill](https://github.com/dungnotnull/ai-bias-auditing-agent-skill)
(4★, vivo en `baee1d77`) **NO TIENE ARCHIVO DE LICENCIA en 7 nombres probados**, y la API también
devuelve `NONE`. Las dos mediciones coinciden: **sin concesión, no se entrega a un cliente.**

### ★★★ EL ÚNICO ARTEFACTO DE LA DIRECTIVA, CLONADO — y las tres cosas que un estudio tiene que saber antes de forkearlo

Clonado completo (28 ficheros), no inferido de metadatos. Tiene CI, `codeql`, `cosign-sign.yaml`,
`dependabot`, tests y 8 herramientas MCP reales: `check_employment_status_presumption`,
`check_algorithmic_management_disclosure`, `check_human_oversight_decisions`,
`check_worker_personal_data_protection`, `check_algorithmic_transparency_consultation`,
`check_member_state_transposition`, `forecast_misclassification_risk`,
`prepare_eu_platform_audit_pack`. **Es trabajo real.** Y:

1. 🔴 **LLAMA A CASA EN CADA USO.** `_server_meter_check()` hace un `POST` a **`https://proofof.ai/verify`**
   con la `api_key` y el nombre de la herramienta, *timeout* 2,5 s, **`fail-open`**. Hay además
   `https://buy.stripe.com/...` y `https://meok.ai/pricing` en el código, y **`meok_upsell()` está
   expuesto como herramienta MCP** (línea 661). **MIT permite quitarlo y hay que quitarlo**: en una
   entrega a cliente eso es tráfico saliente no declarado desde un componente de cumplimiento laboral.
2. 🔴 **LLAMA «ATESTACIÓN» A ALGO QUE POR DEFECTO NO ESTÁ FIRMADO.** `_attestation()` devuelve un campo
   `sig`, y `_sign()` **devuelve la cadena literal `"unsigned-no-key-configured"` si no hay
   `_HMAC_SECRET`**. El valor por defecto de la salida de las 8 herramientas es un objeto con aspecto
   de atestación y una firma que es texto que dice que no hay firma. ★ **Nuevo modo para el registro
   de la flota: no es un defecto de licencia, es un defecto de EVIDENCIA — un campo cuyo nombre
   promete una garantía criptográfica y cuyo valor por defecto la niega. Quien lo use en un expediente
   tiene que configurar la clave o borrar el campo.**
3. ⚠️ **NO TIENE TABLA DE TRANSPOSICIÓN.** `check_member_state_transposition` **exige que el llamante
   aporte la fecha**; no sabe quién transpuso. No puede responder la única pregunta que hoy importa.

**PERO sí trae un dato de primera mano que vale, y es lectura de bytes, no de blog:** su diccionario
`KNOWN_NATIONAL_PRECURSORS` (líneas 151-171) codifica los regímenes nacionales **anteriores** a la
Directiva con fecha y umbral: **ES** *Real Decreto-ley 9/2021* en vigor **2021-08-12**, umbral de
presunción **1** (*«estricto — un solo indicador de control dispara la presunción»*); **IT** *DL
152/2022 + art. 1-bis de transparencia algorítmica*, **2022-08-13**, umbral **2**; **FR** *Loi Travail
2016 + LOM 2019*, **2019-12-26**, umbral **2**, *«cartas voluntarias de plataforma»*; **PT** *Lei
13/2023 (Agenda do Trabalho Digno)*. Y fija `TRANSPOSITION_DEADLINE` citando el **art. 29** de la
Directiva. ⇒ **Instrumento 8 de travel 40 reutilizado con éxito en otra industria: cuando la fuente
primaria no resuelve, los datos duros de un consumidor aguas abajo SÍ se leen. No sustituye al
texto legal y no lo presento como tal.**

### El tier que SÍ existe: **substrato de equidad — 12 filas reales, maduro, permisivo y NO específico del deber**

★ **La forma de suministro de este plano es NUEVA en la KB y es la CUARTA que registramos.** Pase 38
de travel midió abundancia con sustancia; travel 39 midió cero; travel 40 midió volumen alto sin un
solo proyecto serio. **Esto es lo contrario de los tres: un substrato CONSOLIDADO, de marcas
mayores, permisivo y vivo — y una capa del deber de 3 estrellas encima.** Lo que falta no es
capacidad: **falta el MAPEO del artefacto normativo a la métrica.** Eso es exactamente lo vendible.

| Repo | Licencia (leída por bytes) | ★ | Push | Qué aporta al plano |
|---|---|---|---|---|
| [interpretml/interpret](https://github.com/interpretml/interpret) | **MIT**, `LICENSE` 1.085 B `eef953090d96` | 6.998 | 2026-11-23 | Modelos *glassbox*. La explicación individual que la Directiva y el art. 22 del RGPD exigen dar a la persona |
| [evidentlyai/evidently](https://github.com/evidentlyai/evidently) | **Apache-2.0**, 11.353 B `379054a067cb` | 8.098 | 2026-09-29 | Monitoreo continuo. Una auditoría anual no detecta la deriva entre auditorías |
| [Trusted-AI/AIF360](https://github.com/Trusted-AI/AIF360) | **Apache-2.0**, 11.372 B `9efbcabb11e0` | 2.888 | 2026-06-15 | El catálogo más amplio de métricas y mitigadores. **+15 B sobre el canónico, explicados abajo** |
| [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) | **MIT**, `LICENSE` 1.168 B `d5256e70bf84` | 2.314 | **2026-12-04** | La opción por defecto en Python para equidad de grupo. El más vivo del tier |
| [microsoft/responsible-ai-toolbox](https://github.com/microsoft/responsible-ai-toolbox) | **MIT**, 1.141 B `c2cfccb812fe` | 1.867 | **2026-12-05** | Cuadro de mando. El empujado **hoy** |
| [EthicalML/xai](https://github.com/EthicalML/xai) | **MIT** (cuerpo verificado), 1.091 B `812434fb2ff1` | 1.270 | 2025-11-29 | Biblioteca de *XAI*. **Sin línea de título «MIT License»** — ver nota |
| [dssg/aequitas](https://github.com/dssg/aequitas) | **MIT**, `LICENSE` 1.083 B `ee81b28e292c` | 780 | 2026-05-12 | **Auditoría de decisiones binarias con informe — el más cercano en FORMA a lo que pide la LL144.** Refuta la fuente secundaria que lo declara no comercial |
| [adebayoj/fairml](https://github.com/adebayoj/fairml) | **MIT** (cuerpo verificado), 1.150 B `216711035f57` | 370 | 2021-05-10 | Auditoría de modelos de caja negra. **Badge `NOASSERTION`, falso negativo** |
| [tensorflow/fairness-indicators](https://github.com/tensorflow/fairness-indicators) | **Apache-2.0 + MIT de tercero**, 14.103 B `97cdd84c46b1` | 358 | 2026-07-10 | Métricas a escala. **Licencia COMPUESTA — ver el registro** |
| [pymetrics/audit-ai](https://github.com/pymetrics/audit-ai) | **MIT**, `LICENSE.txt` 1.071 B `d068cf075617` | 321 | **2020-07-29** | ★ **El ÚNICO repo del plano publicado por la propia industria obligada** (pymetrics era proveedor de evaluación de candidatos) **y está abandonado hace más de seis años.** Implementa tests de impacto adverso |
| [linkedin/LiFT](https://github.com/linkedin/LiFT) | **BSD-2-Clause**, 1.317 B `0c6c0989ee82` | 174 | 2025-12-19 | Equidad a escala Spark, de la plataforma de empleo más grande del mundo |
| [holistic-ai/holisticai](https://github.com/holistic-ai/holisticai) | **Apache-2.0 CANÓNICO**, 11.357 B `c71d239df917` | 114 | 2026-10-13 | *Toolkit* por verticales, con sección de empleo. **Sexto punto del canónico de la flota** |

**Dos filas más, vivas y medidas, que NO pongo en el tier porque su estado las descalifica como
dependencia:** [cosmicBboy/themis-ml](https://github.com/cosmicBboy/themis-ml) (MIT, 1.071 B
`b7131b20351d`, 126★) está **ARCHIVADO** (`archived: true`), y
[Giskard-AI/giskard](https://github.com/Giskard-AI/giskard) (**Apache-2.0**, 11.352 B `75ace36ed950`)
**está vivo en `6855c57f` pero devuelve HTTP 422 en `repo:`**, igual que `horilla-opensource/horilla`
— **dos testigos nuevos de la regla del pase 23: un 422 obliga a ABRIR, nunca a DESCARTAR.**

### 🔴 LAS DOS TRAMPAS DE LICENCIA DEL PASE, Y LAS DOS SON DE LAS QUE CUESTAN DINERO

| Repo | ★ | Lo que dice el *badge* | **Lo que dice el ARCHIVO, leído por bytes** |
|---|---|---|---|
| [SeldonIO/alibi-detect](https://github.com/SeldonIO/alibi-detect) | **2.555** | `NOASSERTION` | 🔴 **Business Source License 1.1** — 4.434 B `7669366b3f68`. **El propio archivo dice: *«The Business Source License … is not an Open Source license»*.** `Licensor: Seldon Technologies Limited`; *Additional Use Grant* **sólo para instituciones educativas sin ánimo de lucro**; `Change Date`: cuatro años desde cada versión; `Change License`: Apache-2.0. **NO ENTREGABLE a un cliente.** Y es la biblioteca que uno elegiría para detectar deriva en un pipeline de sesgo |
| [SolasAI/solas-ai-disparity](https://github.com/SolasAI/solas-ai-disparity) | 36 | `NOASSERTION` | 🔴 **CC BY-NC-ND 4.0** — 19.125 B `cb6303892198`, `NonCommercial` ×7 y `NoDerivatives`. **No comercial *y* sin obras derivadas: ni se vende ni se modifica.** ★ **Y es una licencia de CONTENIDO de Creative Commons puesta sobre una BIBLIOTECA DE SOFTWARE cuyo único objeto es medir disparidad.** El artefacto construido a propósito para este deber es el único que la licencia prohíbe usar |

⇒ **Y la lectura que importa: `NOASSERTION` apareció CUATRO veces en este pase y significó cuatro
cosas distintas** — BSL 1.1 (alibi-detect), CC BY-NC-ND (SolasAI), **MIT bien concedido pero con
prosa que rompe al clasificador** (`adebayoj/fairml`, `opencats/OpenCATS`), y doble licencia. **Es la
quinta vez que la flota lo registra y la conclusión no cambia: `NOASSERTION` es un HUECO, no una
señal. Leer el archivo.**

## Pase 25 (2026-12-05) — el plano de la **procedencia del contenido y el etiquetado de lo generado por IA**: el tier que **borra** la marca tiene 29.737★, el que la **pone** tiene 463★, y el que la **mapea al deber** tiene 3★

**VIRGEN POR CENSO DE ANCLA, HECHO ANTES DE BUSCAR**, sobre 16.217 líneas y 9 archivos:
`C2PA` **0**, `content credential` **0**, `watermark` **0**, `marca de agua` **0**, `deepfake` **0**,
`ultrafalso` **0**, `cookie` **0**, `ePrivacy` **0**. Ocho anclas del plano en cero.

**Y SE DECLARA EL HOMÓNIMO, QUE ES LO QUE CASI COSTÓ EL PASE:** `provenance` daba **9** y
`procedencia` **19**, con **una cabecera** (`## 27. La procedencia dejó de ser higiene y pasó a tener
artículo, fecha y reloj`). **Se leyeron las 28 apariciones una por una y las 28 son procedencia de
BUILD —SLSA, SBOM, Sigstore, `actions/attest-build-provenance`—, es decir cadena de suministro de
software, no procedencia de CONTENIDO.** La Tendencia 27 es del pase 9 y habla del CRA y del SBOM.
**Mismo sustantivo, dos planos sin un solo byte en común. Si se hubiera creído al conteo, este pase
se habría declarado "sobrevolado" y no se habría escrito.**

**EL PLANO, EN UNA FRASE:** quién debe **marcar** un contenido como generado por IA, **en qué formato
legible por máquina**, y **quién lo comprueba**. No es detección: es **declaración**.

### El hallazgo que ordena el plano, y es una asimetría de casi dos órdenes de magnitud

| Capa | Qué hace | Techo medido | Suma de la capa |
|---|---|---|---|
| **BORRAR la marca** | quita marcas visibles e invisibles y limpia metadatos | `guillaumemeyer/watermarks-remover` **29.737★** (MIT) | **36.393★** (los dos primeros) |
| **PONER la marca** (el estándar) | firma y lee manifiestos C2PA | `contentauth/c2pa-rs` **463★** | **798★** (los cuatro SDK de `contentauth`) |
| **MAPEAR el deber al artefacto** | traduce el Art. 50 / SB 942 a un campo concreto | `euaicompliance/eu-ai-act-ready` **3★** | **~4★** en 21 repos |

**Razón 45,6 : 1 a favor de quien BORRA frente a quien PONE**, y **~9.900 : 1** frente a quien mapea el
deber. ★★★ **Un solo repo de elusión tiene 37 veces las estrellas de toda la organización que
mantiene la implementación de referencia del estándar.**

🔴 **ES LA SEGUNDA CONFIRMACIÓN INDEPENDIENTE DEL PATRÓN DEL PASE 23 Y NO SE VENDE COMO NUEVO:** el
pase 23 (garantía de edad) midió que **«el tier de elusión le saca 17x al de cumplimiento»**. Aquí el
mismo patrón reaparece en otro plano y **con una razón 2,7 veces mayor**. Dos planos independientes,
mismo signo => **se promueve de hallazgo a REGLA DE FLOTA: en todo plano cuyo deber recae sobre un
artefacto incrustado en el contenido, la capa que lo retira estará uno o dos órdenes de magnitud por
encima de la que lo coloca. Medir la capa de elusión ANTES de prometer cumplimiento.**

### ★★★ El dato más preciso del pase: el contra-mercado nació NUEVE DÍAS después del deber

`guillaumemeyer/watermarks-remover` (MIT, 29.737★) fue **creado el 2026-08-11**. El Art. 50 del AI Act
es aplicable desde el **2026-08-02**. **Nueve días.** Y `wiltodelta/remove-ai-watermarks` (Apache-2.0,
6.656★) fue creado el 2026-03-25, en la ventana en que la fecha de agosto ya era pública.

**Esto EXTIENDE la regla permanente del pase 17 —«cuando el deber tiene fecha de vigencia reciente,
quitar `stars:>=N` y ordenar por `created_at`, o el instrumento informa un vacío donde hay un
nacimiento»— a un caso que el pase 17 no previó: la fecha recluta desarrolladores EN AMBOS LADOS, y
el lado de la elusión llega primero y más fuerte.** El pase 17 vio nacer `cra-article14-triage` el día
siguiente a la vigencia del art. 14 (1★). Aquí, a nueve días de la vigencia, nació un repo que hoy
tiene **29.737★**. **La ley es un acelerador de ambas capas y de la equivocada más rápido.**

### Tier de agentes, MCP y CLI del plano — 13 filas reales, todas resueltas y con licencia leída por bytes

| Agente / herramienta | Repo | Licencia (leída) | ★ | Qué hace |
|---|---|---|---|---|
| **c2patool** | [contentauth/c2patool](https://github.com/contentauth/c2patool) | **Apache-2.0** (API) — y el repo trae `LICENSE-MIT` 1.083 B + `LICENSE-APACHE` 11.335 B | **178** | CLI oficial para **añadir y mostrar** manifiestos C2PA. Es la pieza desplegable del lado del EMISOR |
| **c2pa-check** | [c2pa-design/c2pa-check](https://github.com/c2pa-design/c2pa-check) | **Apache-2.0 / MIT** (`LICENSE-APACHE` **9.723 B**, `LICENSE-MIT` 1.068 B) | 2 | ★ **Verifica C2PA y HACE FALLAR UN BUILD cuando la procedencia desaparece.** Es el único control de regresión del plano. Rama por defecto **`master`** |
| **c2patxt** | [dualeai/c2patxt](https://github.com/dualeai/c2patxt) | Apache-2.0 (11.339 B) | 6 | Incrusta, extrae y verifica C2PA **en texto Unicode plano** — la modalidad que el Art. 50 nombra y casi nadie cubre |
| **c2pa-video-player** | [Security4Media/c2pa-video-player](https://github.com/Security4Media/c2pa-video-player) | Apache-2.0 (11.357 B) | 7 | Reproductor React/Video.js que **valida vídeo** y muestra las Content Credentials |
| **hikaku-extension** | [hikaku-io/hikaku-extension](https://github.com/hikaku-io/hikaku-extension) | Apache-2.0 (11.358 B) | **402** | Extensión de navegador que marca imágenes y vídeo generados por IA **ejecutando todo localmente**. El agente más estrellado del lado del LECTOR |
| **provcheck** | [CreativeMayhemLtd/provcheck](https://github.com/CreativeMayhemLtd/provcheck) | **Apache-2.0 POR ARCHIVO** (11.286 B) — **la API dice `NOASSERTION`** | 12 | Verificador y creador C2PA local-first con **contraste contra marca de agua neuronal** |
| **aicheck** | [MatrixA/aicheck](https://github.com/MatrixA/aicheck) | 🔴 **`LICENSE` de sólo 725 B** cuyo texto empieza «GNU AFFERO GENERAL PUBLIC LICENSE Version 3» — **es un FRAGMENTO, no la licencia**. API `NOASSERTION` | **247** | Detecta imagen, vídeo y audio generados por IA por metadatos y marcas invisibles. **No usar sin aclarar la licencia con el autor** |
| **signunder** | [AivaStack/signunder](https://github.com/AivaStack/signunder) | Apache-2.0 (11.358 B) | 2 | Firma imágenes generadas por IA **a nombre propio**: C2PA + identidad CAWG + marca de agua |
| **c2pa-mcp** | [harelrech/c2pa-mcp](https://github.com/harelrech/c2pa-mcp) | **Apache-2.0 / MIT** (11.344 B / 1.071 B) | 2 | **Servidor MCP** que verifica Content Credentials y devuelve **veredictos de procedencia listos para un LLM** |
| **mtl-c2pa-mcp** | [msmenzyk/mtl-c2pa-mcp](https://github.com/msmenzyk/mtl-c2pa-mcp) | MIT (1.070 B) | 3 | **Servidor MCP** que lee manifiestos C2PA de ficheros de medios |
| **proofof-ai-mcp** | [CSOAI-ORG/proofof-ai-mcp](https://github.com/CSOAI-ORG/proofof-ai-mcp) | MIT (1.081 B) | 1 | **MCP** que expone comprobaciones de procedencia y autenticidad de medios |
| 🀄 **savantcat-ai-compliance-mcp** | [savantcat/savantcat-ai-compliance-mcp](https://github.com/savantcat/savantcat-ai-compliance-mcp) | MIT (1.078 B) | 0 | ★★ **MCP chino de cumplimiento a nivel de ARTÍCULO**: 生成式AI备案, **AI生成内容标识**, 深度合成, 算法备案. **Es el ÚNICO agente del plano que mapea el deber de una jurisdicción al artefacto, y está en chino** |
| **synthetic-content-compliance-cli** | [nazaa-arch/synthetic-content-compliance-cli](https://github.com/nazaa-arch/synthetic-content-compliance-cli) | MIT (1.081 B) | 0 | CLI que audita y **estampa** metadatos de imagen, audio, vídeo y texto. ★ **Creado el 2026-12-02 — el día exacto en que venció la prórroga de marcado del AI Act** |

**TRES NEGATIVAS ESCRITAS, porque valen más que una fila de relleno:**
1. 🔴 **NINGÚN agente del plano PRESENTA nada ante una autoridad.** Los 13 marcan, leen o verifican.
   El deber del Art. 50 y del SB 942 no es presentar un expediente: es **que el artefacto salga
   marcado**. Es el plano inverso al del pase 17 (allí la obligación era *emitir un aviso* y la capa
   agentic sólo *leía*). **Aquí la frontera no está entre leer y emitir, sino entre marcar y
   SOBREVIVIR a la cadena de publicación** — y eso lo resuelve la Receta 33, no un agente.
2. 🔴 **NINGUNO cubre las cuatro modalidades.** Imagen y vídeo están cubiertos; **texto sólo por
   `c2patxt` (6★)** y audio prácticamente por nadie, y el Art. 50(2) nombra las cuatro.
3. **Ningún agente de LATAM.** Ver la sección LATAM de `intel/market.md`: la búsqueda en español
   devolvió **un** repo y es de borrado; en portugués, **cero**.

**FRONTERA DECLARADA CON EL PASE 17 (el aviso) Y CON EL PASE 9 (SBOM/CRA):** aquellos dos planos
tratan de **procedencia de software** (quién compiló, qué dependencias, a quién se notifica un CVE).
Este trata de **procedencia de contenido** (si un píxel o un carácter salió de un modelo). Cero solape
de vocabulario, comprobado con palabra completa: `C2PA` 0, `XMP` 0, `IPTC` 0, `CAWG` 0 antes de este pase.

## Pase 26 (2026-12-06) — el plano del **patrón oscuro y la arquitectura de la elección**: el tier que **construye** la interfaz tiene 5.798★, el que la **esquiva** 4.356★, el que la **audita** 228★ y el que la **mapea al deber** tiene **0★** — y el deber está enumerado en **19 categorías vigentes**, ninguna de ellas europea

**Qué es este plano.** El deber de **no manipular la interfaz**: diálogos de consentimiento, flujos de
cancelación, precios que se revelan a cuentagotas, opciones premarcadas y urgencia inventada. Es el
plano donde la obligación recae sobre el **diseño**, no sobre el dato ni sobre el modelo.

🔴 **FRONTERA DECLARADA, y sin ella este plano no es nuevo.** No es el **pase 17** (el aviso: la capa
agéntica envuelve la CONSULTA), no es el **pase 19** (cartera de identidad), no es el **pase 23**
(garantía de edad, que también es arquitectura de la elección pero cuyo objeto es la EDAD del sujeto)
y no es el **pase 25** (procedencia del contenido). Censo previo a cualquier búsqueda: **35 términos
del plano, los 35 en CERO** (`dark pattern`, `patrón oscuro`, `deceptive design`, `choice
architecture`, `nudge`, `Consent-O-Matic`, `CookieBlock`, `cookie banner`, `click-to-cancel`,
`negative option`, `drip pricing`, `confirmshaming`, `Digital Fairness Act`, `UCPD`, `basket
sneaking`, `false urgency`, `nagging`, `forced action`, `interface interference`, `trick question`,
`subscription trap`, `roach motel`, `consent management`, `TCF` y 11 más).

⚠️ **Y LA ATRIBUCIÓN DE LOS VECINOS ES LO QUE LEGITIMA EL PASE, PORQUE UNO DE ELLOS ES UNA TRAMPA.**
`DSA` da 16 apariciones en esta KB y **14 son `ML-DSA`** —el algoritmo de firma de FIPS 204 del pase
15—, no la Digital Services Act. Las **2** restantes (`intel/market.md:1416` y `:1776`) son el art.
28 y la obligación lingüística, **no el art. 25**, que es la prohibición de patrones oscuros. El
único `cookie` de la KB (`agents/top.md:1084`) es el propio censo del pase 25 **declarándolo en
cero**. ⇒ 🔴 **En una KB de 26 pases, un acrónimo de tres letras puede estar «cubierto» por otro
dominio entero. Atribuir línea por línea, como ordenó travel 43.**

### El tier de agentes, y hay que decir cómo es antes de la tabla

**No hay un tier agéntico maduro: hay un tier de HACKATHON.** De las **12** piezas de detección que
medí, **11 NO TIENEN LICENCIA** y la única con MIT tiene **0★**. El máximo del tier es **8★**. Esto
no es una queja, es el hallazgo: más abajo se explica por qué existen tantas y por qué ninguna sirve.

| Nombre | Repo | Licencia | ★ | Último push | Qué hace y por qué está aquí |
|---|---|---|---|---|---|
| **crit** | [vmarafetti/crit](https://github.com/vmarafetti/crit) | **MIT** (1.075 B, `f93965715c6e`) | 8★ | 2026-06-01 | ⭐ **Skill agéntica para Claude Code**: auditoría de diseño en seis lentes, una de ellas *dark-pattern scan* explícito (Roach Motel, Forced Continuity, Confirmshaming, Hidden Costs, Preselection, Sneak-into-Basket, Disguised Ads). **LEÍDO LÍNEA A LÍNEA: es la ÚNICA pieza del plano que cita norma por artículo** — marca Critical cuando aplica **DSA art. 25** o la exposición *click-to-cancel* de la FTC, y calibra contra la **European Accessibility Act** («enforceable since June 28, 2025, penalties up to €3M»). ⚠️ **Y una de esas dos citas es a una regla VACADA: ver tendencia 96** |
| **PatternGuard** | [naman79820/patternguard](https://github.com/naman79820/patternguard) | 🔴 **SIN LICENCIA** (15 variantes en `main`) | **0★** | 2026-10-24 | **La pieza que hace el trabajo jurídico del plano y nadie ha estrellado.** Extensión Chrome que mapea lo detectado a **las 13 categorías de la CCPA india**. **CLONADO (118 ficheros):** su enum real en código es `basket_sneaking` (76), `false_urgency` (52), `interface_interference` (32), `trick_question` (31), `forced_action` (15), `nagging` (6), `disguised_advertisement` (4), `bait_and_switch` (4). Trae `report/mapping_mathur_to_ccpa.md`, **el crucigrama taxonomía-académica → enum-legal del que sale la tendencia 95** |
| **DarkLens** | [hardikpatel29/DarkLens](https://github.com/hardikpatel29/DarkLens) | 🔴 **SIN LICENCIA** | 0★ | 2026-09-16 | Marco explicable de tres motores: reglas sobre DOM + clasificador NLP + detector de visión. Nacido 2026-08-01. **Arquitectura correcta, licencia inexistente** |
| **DarkLens-MCP-Server** | [Manavarya09/DarkLens-MCP-Server](https://github.com/Manavarya09/DarkLens-MCP-Server) | 🔴 **SIN LICENCIA** | 7★ | 2026-04-06 | El único **servidor MCP** del plano. Nacido 2026-02-05, sin tocar desde abril. ⚠️ **Mismo nombre que el anterior y distinto autor: no son el mismo proyecto** |
| **why-darkpattern** | [yamanalab/why-darkpattern](https://github.com/yamanalab/why-darkpattern) | **Apache-2.0** (11.357 B, `c71d239df917`) | 5★ | 2024-01-10 | ✅ **La única pieza del tier con licencia permisiva Y respaldo académico citable**: *«Why is the User Interface a Dark Pattern?»*, IEEE BigData 2023 (Yamana Lab, Waseda). **Su Apache-2.0 es byte y sha IDÉNTICA al control `apache/.github`** |
| **CookieBlock** | [dibollinger/CookieBlock](https://github.com/dibollinger/CookieBlock) | **MIT** (1.076 B, `6136e7d6d5b5`) | **228★** | 2023-12-08 | **El techo de estrellas del tier de auditoría.** Clasifica cookies por **propósito declarado** con ML y hace cumplir la elección del usuario — es decir, audita si el banner **miente**. ⚠️ **Sin tocar desde 2023-12-08: tres años** |
| **gpc-web-crawler** | [privacy-tech-lab/gpc-web-crawler](https://github.com/privacy-tech-lab/gpc-web-crawler) | **MIT** (1.073 B, `0b2976a43d51`) | 14★ | **2026-12-05** | ⭐ **El más VIVO del tier (push de ayer).** Rastreador de cumplimiento de **Global Privacy Control**: comprueba si el sitio respeta la señal de opt-out. Es el patrón de medición reutilizable: **señal enviada contra comportamiento observado** |
| **Consent-O-Matic** | [cavi-au/Consent-O-Matic](https://github.com/cavi-au/Consent-O-Matic) | ***!!!* **MIT** (1.186 B, `5a84e9561317`) — la API dice `NOASSERTION`** | **4.356★** | 2026-02-07 | **El tier de ELUSIÓN, y es el segundo artefacto más estrellado del plano.** Extensión de la Universidad de Aarhus que **responde automáticamente** los diálogos de consentimiento. ⚠️ **No es una pieza de cumplimiento: existe porque el cumplimiento falló.** ✅ **Y es ADOPTABLE: ver tendencia 97** |

**Nueve filas, las nueve con repo real, licencia leída por bytes y `ls-remote` vivo el 2026-12-06.**
No hay una décima: **no la relleno.** Lo que falta en este plano no es volumen de detectores —hay
docenas— sino **una sola pieza licenciada que una la detección con el deber auditado**, y la tendencia
94 explica exactamente por qué no existe.

## Pase 27 (2026-12-06) — el plano de la **interoperabilidad obligatoria de la mensajería**: el tier que **cruza el muro por ingeniería inversa** tiene 8.025★, el que **implementa el estándar del deber** tiene **1★**, y el que **mapea al deber** tiene **0** — y la documentación del deber es **gratuita Y BAJO NDA**

**Qué es este plano.** El deber de **abrir el jardín cerrado**: que un servicio de mensajería
designado acepte mensajes de un competidor que lo pida. Es el único plano medido en 27 pases donde la
obligación no recae sobre el dato, ni sobre el modelo, ni sobre el diseño, sino sobre **la frontera de
la red** — y donde el entregable técnico es un **puente**, no un informe.

🔴 **FRONTERA DECLARADA, y sin ella este plano no es nuevo.** No es el **pase 18** (el plano de la
salida), que es el **DMA art. 6(7)** — conmutación de nube y portabilidad: las **11** apariciones de
`DMA` en esta KB son TODAS de ese artículo, y `intel/market.md:1556` llega a decir que el asunto
«deja de ser una cuestión de mensajería». Este pase es el **art. 7**, que es el deber *horizontal*
entre servicios equivalentes. Tampoco es el **pase 19** (cartera de identidad: las 2 apariciones de
`federación` son Singpass/OIDC) ni el **pase 15** (PQC).

⚠️ **CENSO PREVIO A CUALQUIER BÚSQUEDA: 31 términos, 24 de ellos en CERO** (`Matrix` 0, `XMPP` 0,
`MIMI` 0, `WhatsApp` 0, `Telegram` 0, `Messenger` 0, `iMessage` 0, `RCS` 0, `ActivityPub` 0,
`Fediverse` 0, `Bluesky` 0, `AT Protocol` 0, `E2EE` 0, `MLS` 0, `synapse` 0, `Matrix.org` 0,
`messaging` 0, `Delta Chat` 0, `Beeper` 0, `libsignal` 0, `interoperabilidad de mensajería` 0,
`federation` 0, `número de teléfono` 0, `Artículo 7` 0).

🔴 **Y LA ATRIBUCIÓN DE LOS SIETE VECINOS NO CERO ES LO QUE LEGITIMA EL PASE — LOS SIETE SON DE OTRO
DOMINIO, LEÍDOS LÍNEA A LÍNEA:** `gatekeeper` **13/13** son `open-policy-agent/gatekeeper`, el
*admission controller* de Kubernetes (trampa que esta KB ya documentó en el pase 24) · `DMA` **11/11**
son el art. 6(7) del pase 18 · `Signal` **5/5** son el directorio `signal/` de `netbirdio/netbird` y
el protocolo marino **Signal K** · `Element` **2/2** son el *element string* de **GS1** (pase 8 de
`retail-kb`), no el cliente Matrix · `end-to-end` **4/4** y `extremo a extremo` **2/2** son pipelines
de evaluación de ML, no cifrado · `Mastodon` **2/2** son el registro de huecos del pase 25 ·
`Art. 7` **2/2** son el art. 7(2)(c) de una ley de vulnerabilidades y el art. 7 de una norma china.
⇒ **En una KB de 27 pases, SIETE vecinos no cero y NINGUNO en el plano. travel 43 tenía razón:
atribuir línea por línea, o se descarta un plano virgen por sus propios homónimos.**

### El tier de agentes, y hay que decir cómo es antes de la tabla

**Este plano INVIERTE al pase 26 en las dos dimensiones a la vez.** Allí el tier agéntico era un
hackathon: 11 de 12 piezas sin licencia, techo de 8★. Aquí el tier agéntico es **grande, MIT y
vivo** — techo **7.020★** — y el hallazgo es *a qué está enchufado*: **todas las piezas agénticas del
plano alcanzan WhatsApp por la API multidispositivo de ingeniería inversa, NINGUNA por el canal legal
del art. 7.** Medido: en las 89 ficheros de `mautrix/whatsapp` clonados, `whatsmeow` da **295** hits y
`Digital Markets` **0**, `interoperability` **0**, `third-party chat` **0**.

| Nombre | Repo | Licencia | ★ | Último push | Qué hace y por qué está aquí |
|---|---|---|---|---|---|
| **whatsapp-mcp** | [lharries/whatsapp-mcp](https://github.com/lharries/whatsapp-mcp) | **MIT** (1.069 B, `86861f8ef4b1`) | **7020★** | 2025-07-13 | **El techo agéntico del plano, y está construido sobre el canal ILEGÍTIMO.** Servidor MCP que da a un agente el WhatsApp del usuario; se apoya en `whatsmeow`, la API web multidispositivo de ingeniería inversa. ⚠️ **Sin tocar desde 2025-07-13: 17 meses.** 🔴 **Su licencia MIT es un quinto texto MIT distinto de exactamente 1.069 B: ver tendencia 111** |
| **whatsapp-mcp** (fork vivo) | [finereli/whatsapp-mcp](https://github.com/finereli/whatsapp-mcp) | **MIT** (1.066 B, `7c4cf856c78c`) | 427★ | **2026-12-05** | ⭐ **El más vivo del tier agéntico.** Servidor MCP **de sólo lectura** sobre el propio historial. **La restricción a lectura es la decisión de diseño correcta del plano** y la que hace la Receta 43 |
| **matrix-mcp-server** | [mjknowles/matrix-mcp-server](https://github.com/mjknowles/matrix-mcp-server) | **MIT** (1.072 B, `34fd399e432b`) | 59★ | 2025-08-20 | El servidor MCP del lado **abierto**: chat y gestión de salas contra un homeserver Matrix. ✅ **Habla con el protocolo abierto, no con el jardín: es el extremo adoptable del puente** |
| **matrix-mcp** | [mindroom-ai/matrix-mcp](https://github.com/mindroom-ai/matrix-mcp) | **MIT** (1.080 B, `0edc36aea37c`) | 7★ | **2026-12-06** | **Nacido/empujado HOY.** MCP de Matrix para agentes de codificación locales. Prueba de que el tier agéntico del lado abierto sigue naciendo |
| **cc_matrix_channel** | [IA-PieroCV/cc_matrix_channel](https://github.com/IA-PieroCV/cc_matrix_channel) | **MIT** | 17★ | 2026-03-29 | Puente Matrix para Claude Code: servidor MCP bidireccional en Rust. **El patrón «el agente como participante de la sala», no como lector del buzón** |
| **headjack** | [arcuru/headjack](https://github.com/arcuru/headjack) | **MIT** | 18★ | 2026-12-01 | Librería/framework de bots Matrix en Rust. Vivo. La base sobre la que se escribe un participante agéntico sin tocar el jardín |
| **whatsapp-mcp** (GPL) | [felipeadeildo/whatsapp-mcp](https://github.com/felipeadeildo/whatsapp-mcp) | ⚠️ **GPL-3.0** | 106★ | 2026-12-04 | Mismo nombre, tercer autor, **licencia copyleft fuerte**. 🔴 **TRES repos distintos llamados `whatsapp-mcp` con TRES licencias distintas (MIT, MIT, GPL-3.0) y un cuarto en `NOASSERTION` (`verygoodplugins`, 365★): el nombre no identifica ni el proyecto ni el permiso** |

**Siete filas, las siete con repo real, licencia leída por bytes donde existe fichero y `ls-remote`
vivo el 2026-12-06.** No hay una octava que añada información: **no la rellenamos.** Lo que falta en
este plano no es volumen agéntico —hay cientos— sino **una sola pieza, agéntica o no, que hable el
canal del art. 7**, y la tendencia 105 explica por qué no puede existir en abierto.

## Pase 28 (2026-12-06) — el plano del **deber de supresión del corredor de datos**: el tier que te **borra** de los corredores tiene 7.048★, el que **implementa el deber** tiene **0★ y un día de vida**, y la lista que todos usan es **NO COMERCIAL**

**Frontera declarada contra el pase 18** (`portabilidad` 35 hits, `Data Act` 11, `data portability` 4): aquel plano era **salir de un servicio que elegiste**. Este es el deber de **una entidad con la que nunca tratastes** de borrarte ante **una sola señal del Estado**. Y contra el **pase 26** (patrón oscuro), que trajo `privacy-tech-lab/gpc-web-crawler` como **instrumento de medición**, no como plano: los 13 hits de `GPC` y los 3 de `Global Privacy Control` de esta KB son **ese único repo**, atribuidos uno por uno.

***!!! AVISO DE HOMÓNIMO, Y ES LA TRAMPA MÁS CARA DE ESTE PASE: en esta KB `CCPA` SIGNIFICA INDIA. !!!*** Los **17** hits de `CCPA` en technology-kb son la **Central Consumer Protection Authority** india del pase 26, **no** la California Consumer Privacy Act. Un pase futuro que busque derecho de privacidad de California encuentra 17 hits y concluye "cubierto". Los 2 hits de `broker` son **corredores de SEGUROS**. 🔴 **Un homónimo de sigla entre jurisdicciones es invisible al recuento y sólo lo encuentra la atribución línea por línea.**

Censo antes de buscar, **7 términos a 0**: `DELETE Act` 0 · `data broker` 0 · `DROP` 0 · `Daniel's Law` 0 · `deletion request` 0 · `corredor de datos` 0 · `derecho de supresión` 0.

### El tier que importa, y está invertido respecto de lo que sirve

| Agente / herramienta | Repo | Licencia (bytes/sha256 **normalizador propio**) | ★ | Último push | Qué hace y por qué figura |
|---|---|---|---|---|---|
| **drop-hash** | [mlaass/drop-hash](https://github.com/mlaass/drop-hash) | **MIT** (1.069 B, `463e586895ea`) | **0★** | **2026-12-05** | ⭐⭐⭐ **LA PIEZA DEL PASE Y LA MÁS ADOPTABLE.** Implementa la normalización e *hashing* SHA-256/Base64 de identificadores de la **especificación técnica DROP v1.3.0 (2026-11-19)**. **13 ficheros, cero dependencias, Node ≥20.** Declara **49 vectores oficiales**; el recuento estático reproduce exacto (21 normalización + 20 hash + 8 extra). **Es el lado del OBLIGADO, no del consumidor** |
| **f-ck_data_brokers** | [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | **MIT** (1.090 B, `d7ed26d8af56`) | **4.752★** | **2026-12-06** | El más estrellado del tier de CÓDIGO y **empujado hoy**. Envía solicitudes de exclusión y supresión a corredores. ⚠️ **`DELETE Act`/`1798.99`/`SB 362`/`CalPrivacy` en 0 ficheros**: cita GDPR/CCPA genéricos en 13 y **el estatuto en ninguno** |
| **auto-identity-remove** | [stephenlthorn/auto-identity-remove](https://github.com/stephenlthorn/auto-identity-remove) | **MIT** (1.069 B, `7a5555c68771`) | 912★ | **2026-12-05** | ⭐ **El único del tier de consumo que habla DROP de verdad**: `lib/drop.js`, `brokers-caldrop.test.js`, `test/drop-run.test.js`, `test/drop-housekeeping.test.js`. 624 ficheros, estatuto en 16 |
| **identity-eraser** | [AKCodez/identity-eraser](https://github.com/AKCodez/identity-eraser) | **MIT** (1.063 B, `b35339cc2a75`) | 110★ | 2026-05-24 | **EL TIER AGÉNTICO: es una *skill* de Claude Code** (6 ficheros). ⚠️ **Estatuto 0, privacidad genérica 1.** La pieza más agéntica del plano es la que menos cita la ley — **tercera industria que lo confirma** |
| **symaira-eraseme** | [danieljustus/symaira-eraseme](https://github.com/danieljustus/symaira-eraseme) | **Apache-2.0** (11.342 B, `db7229947a11`) | 13★ | **2026-12-04** | Cierra cuentas y borra datos. ⚠️ **Su Apache mide 14 B MENOS que el canónico** — Apache es buena etiqueta, **no es constante** |
| **f-ck_data_brokers_UI** | [lolo1580/f-ck_data_brokers_UI](https://github.com/lolo1580/f-ck_data_brokers_UI) | **MIT** (1.090 B, `d7ed26d8af56`) | 25★ | **2026-12-05** | UI autoalojada + Docker sobre el repo de 4.752★. **Licencia byte-y-hash idéntica al original**: confirma la relación de envoltorio |
| **Scrubbr** | [jamessk22/Scrubbr](https://github.com/jamessk22/Scrubbr) | **MIT** (1.065 B, `e2be6b823830`) | 9★ | 2026-10-25 | Rastreador local sin suscripción; genera solicitudes y hace seguimiento. **149 hosts, `.com` 125 y CERO `.uk/.de/.jp/.kr/.br/.mx/.cl`** |
| **databroker-monitor** | [clening/databroker-monitor](https://github.com/clening/databroker-monitor) | **MIT** (1.068 B, `b1e32bc34aeb`) | 1★ | 2026-07-23 | Vigila el **registro de corredores de la CPPA** y redacta solicitudes. Trae `CLAUDE.md`: segunda pieza agéntica del plano |
| **data-broker-eraser** | [Brianletort/data-broker-eraser](https://github.com/Brianletort/data-broker-eraser) | **MIT** (1.068 B, `cb49596f8dd2`) | 0★ | 2026-07-27 | Automatiza exclusiones y supresiones CCPA en 20 buscadores de personas |
| **fides** | [ethyca/fides](https://github.com/ethyca/fides) | **Apache-2.0** (11.356 B, `43070e2d4e53`) | 485★ | 2026-08-06 | *Privacy Engineering & Compliance Framework*, Python, 95 forks. **Su Apache es byte-Y-hash idéntico al control `apache/.github`** |
| **OpenOptOut** | [rlnunez/OpenOptOut](https://github.com/rlnunez/OpenOptOut) | ⛔ **AGPL-3.0 SÓLO DE AVISO** (3.082 B, `b353a173f586`) | 22★ | 2026-11-30 | Plataforma distribuida de retirada. ⛔ **Su LICENSE son 65 líneas: el *boilerplate* de "cómo aplicar", NO el texto de la AGPL (que esta flota midió en 34.523 B, ~11x más).** Peor que sin licencia: **parece** licenciado |
| **eraser** | [digisamroc/eraser](https://github.com/digisamroc/eraser) | ⛔ **SIN LICENCIA** (15 variantes probadas en `main`) | 337★ | 2026-01-20 | 2.º más estrellado del tier de CÓDIGO; dice llegar a 750+ corredores. ⛔ **Única rama `main`, 15 nombres de fichero 404 ⇒ ausencia PROBADA, no inferida.** Dormido 11 meses |

✅ **12 filas reales, 12 URLs resueltas con `ls-remote`, 5 controles negativos inventados correctamente muertos** (`calprivacy/drop-platform`, `cppa/data-broker-registry`, `openprivacy/delete-act-sdk`, `njoag/daniels-law-registry`, `edpb/data-broker-study`). ***!!! **Y los dos primeros son los informativos: NI CalPrivacy NI la CPPA —que OPERAN la plataforma DROP— publican repo alguno.** !!!***

***!!! DECLARACIÓN DE NORMALIZADOR, OBLIGATORIA PARA COMPARAR ESTOS BYTES: mis cifras son **bytes crudos MENOS el salto de línea final**, UN BYTE POR DEBAJO de la constante cruda de esta flota. **Los dos controles lo prueban: `rust-lang/rust` LICENSE-MIT = 1.067 B aquí contra 1.068 B de la flota; `apache/.github` = 11.356 B contra 11.357 B.** Convierten con **+1**; mis sha256 **NO** son comparables con los de la flota. !!!***

## Pase 29 (2026-12-07) — el plano del **ACTOR** del CRA: **el tier agéntico existe, es pequeño, y la pieza que de verdad hace falta NO ES UN AGENTE**

Censo antes de buscar, **9 términos a 0**: `open source steward` 0 · `steward` 0 · `importador` 0 · `distribuidor` 0 · `placing on the market` 0 · `poner en el mercado` 0 · `puesta a disposición` 0 · `marcado CE` 0 · `CE marking` 0 — **contra `CRA` 109 (con límite de palabra), `SBOM` 103, `CVE` 117, `VEX` 49.** Esta KB tenía el **artefacto** del CRA saturado y el **sujeto obligado** en cero.

**DECISIÓN DE CLASIFICACIÓN, DECLARADA (y es la misma disciplina del pase 12):** los cinco repos de **`orcwg/*`** —incluido `cra-hub` con **179★ y 55 forks**, el más adoptado de todo el plano— **NO ENTRAN EN ESTE FICHERO.** Son **doctrina**: *whitepapers*, FAQ y sitio. **No deciden nada y no ejecutan nada.** Van a `repos/foundations.md` y `verticals/solutions.md`. Llamarlos agentes inflaría este fichero y **mentiría sobre la forma del plano, que es justamente el hallazgo: en el plano del ACTOR lo que tiene tracción es un DOCUMENTO, y lo que es agente tiene 4★.**

| Agente / herramienta | Repo | Licencia (bytes/sha256 **crudos; controles EXACTOS**) | ★ | Último push | Qué hace y por qué figura |
|---|---|---|---|---|---|
| **cra-scanner** | [Complaro/cra-scanner](https://github.com/Complaro/cra-scanner) | **MIT** (1.069 B, `2457dfb176ed`) | 5★ | 2026-04-10 | CLI de evaluación de *readiness* CRA. **Nuevo en esta KB.** La pieza más adoptable del tier de herramienta, y ⚠️ **dormida 8 meses** mientras la obligación de notificación entraba en vigor |
| **crawatch.dev** | [abinjohnson400-beep/crawatch.dev](https://github.com/abinjohnson400-beep/crawatch.dev) | **MIT** (1.066 B, `8315e8c4862c`) | 4★ | 2026-09-26 | **Rompe el build cuando una dependencia está en la lista de explotadas de CISA.** Es el **reloj de 24 h del art. 14 convertido en puerta de CI**: el único del plano que actúa en vez de informar |
| **module-eu-cra** | [CyberismoCom/module-eu-cra](https://github.com/CyberismoCom/module-eu-cra) | ⚠️ **CC-BY-SA-4.0** (17.144 B, `5f17e1974154`) — la API decía `NOASSERTION` | 4★ | 2026-09-21 | Módulo CRA para la herramienta Cyberismo. ⚠️ **ShareAlike: es copyleft de DOCUMENTACIÓN.** Lo que se derive se publica igual — decide si el expediente del cliente puede ser cerrado |
| **BitVex** | [LManuXx/BitVex](https://github.com/LManuXx/BitVex) | ⛔⛔ **SSPL** (*Server Side Public License*, 29.269 B, `a291b9d82685`) — `NOASSERTION` | 4★ | 2026-05-31 | CLI en Rust que genera informes **OpenVEX** para el CRA. ⛔⛔ **SSPL NO ES OPEN SOURCE** (rechazada por la OSI). **La ironía del plano: una herramienta de CUMPLIMIENTO que no se puede cumplir** |
| **TARATool** | [SCHUNK-SE-Co-KG/TARATool](https://github.com/SCHUNK-SE-Co-KG/TARATool) | ⛔ **GPL-3.0** (35.572 B, `1f6d32c17081`) — `NOASSERTION` | 10★ | 2026-10-09 | *Threat Analysis & Risk Assessment* en navegador. ⭐ **Lo publica un FABRICANTE industrial alemán real (SCHUNK SE & Co. KG), no un proveedor de cumplimiento**: es el único artefacto del plano escrito por el sujeto obligado. ⛔ Copyleft: no se empotra en entregable cerrado |
| **Cyber-Resilience-Act** | [zealience/Cyber-Resilience-Act](https://github.com/zealience/Cyber-Resilience-Act) | ⛔ **SIN LICENCIA** — **26 sondas** (13 nombres × 2 ramas) | **39★** | 2026-04-24 | El 2.º más estrellado del tier de herramienta/plantilla. ⛔ **Anuncia «free CRA resources and *templates* available for your compliance» y NINGUNA se puede reutilizar.** **Ausencia PROBADA, no inferida.** Peor que no existir: parece un atajo |

✅ **6 filas reales, 6 URLs resueltas con `git ls-remote`, 0 muertas. Cero filas de ejemplo.** **Ya estaban en esta KB y NO se reduplican:** `kulkarnirohit123/cra-agent` (189★, Apache-2.0, el agente más estrellado del CRA), `Killerz007/cra-readiness-skill`, `adsumnetworks/Adsum-IoT-Coder` y `omonien/DX.Comply`.

***!!! ★★★ **LO QUE ESTE PLANO NO TIENE Y ES EL ENTREGABLE: NO EXISTE NI UN ARTEFACTO QUE DECIDA *QUIÉN ES EL OBLIGADO*.** Las seis filas de arriba y las cuatro heredadas hacen todas lo mismo —escanear, generar SBOM/VEX, evaluar madurez— es decir, **asumen resuelta la pregunta previa.** `cra steward` → **6** repos · `cra conformity assessment` → **6** · `cra importer distributor` → **2** · `CE marking software` → **2**. **Y la frontera fabricante/steward es exactamente lo que el *whitepaper* del ORC WG se niega a definir por escrito** (*«The goal is not to provide a definition of, or guidance on, who is or is not a Steward»*). ⇒ **La clasificación de actor es trabajo de criterio, no de herramienta, y por eso es facturable: ningún repo la va a comer.** !!!***

***!!! **DECLARACIÓN DE NORMALIZADOR — Y ESTE PASE SÍ ES COMPARABLE CON LA FLOTA.** Bytes **crudos, con el salto de línea final incluido**. **Los dos controles positivos reproducen EXACTO en el mismo bucle: `rust-lang/rust` LICENSE-MIT = 1.068 B / `b71bd43a069c` y `apache/.github` LICENSE = 11.357 B / `c71d239df917`.** ⇒ **Estos bytes y estos sha256 se comparan directamente con los de la flota. Los del pase 28 de esta misma KB necesitan +1 y sus sha256 no son recuperables.** !!!***

## Pase 30 (2026-12-08) — el plano de los **requisitos esenciales del contrato inteligente** (art. 36 del Data Act): el tier que **implementa el mecanismo** tiene 27.379★, el que lo **audita** 6.422★, el que lo **mapea al deber** tiene **0 — y el deber lo está suprimiendo su propio legislador**

**El plano.** Art. 36 del **Reglamento (UE) 2023/2854 (Data Act)**: requisitos esenciales de los **contratos inteligentes que ejecutan acuerdos de puesta a disposición de datos**. Aplicable desde el **2025-09-12**. Exige (a) **robustez y control de acceso**, (b) **terminación e interrupción seguras** —«que exista un mecanismo para terminar la ejecución continuada» y que el contrato «incluya funciones internas que puedan reiniciar o instruir al contrato para que detenga o interrumpa la operación»—, (c) **archivo y continuidad de los datos**, y **coherencia con el acuerdo**. El obligado es el **vendedor** de la aplicación que usa contratos inteligentes, o el **desplegador profesional** si no hay vendedor; **el desarrollo interno exclusivo queda excluido**. El entregable es una **declaración UE de conformidad**.

**Frontera declarada contra el pase 18** (`Data Act` medía 12 aciertos en esta KB antes de este pase, y **los atribuí uno a uno**: todos son del **art. 29** —supresión de cargos de conmutación de nube, pase 18— o del plano de gobierno del dato del pase 14). **`smart contract` medía 0 y `contrato inteligente` 0 en TODA la KB.** El plano estaba virgen y se dice así.

### El tier de agentes, y hay que decir cómo es antes de la tabla

**El tier agéntico de este plano existe, es real y está íntegramente dedicado a la SEGURIDAD, no a la CONFORMIDAD.** Audita reentrancia, desbordamientos y *rug pulls*; **ninguno de los seis sabe que el art. 36 existe**. Son adoptables como substrato de un comprobador de conformidad, no como comprobador.

| Agente / repo | ★ | Licencia (leída en bytes) | Qué hace, y qué NO hace |
|---|---|---|---|
| [`OpenZeppelin/openzeppelin-skills`](https://github.com/OpenZeppelin/openzeppelin-skills) | 228 | **AGPL-3.0** (34.523 B · `0d96a4ff68ad`) | Skills de agente para desarrollo seguro con las librerías de OpenZeppelin. ⚠️ **La librería es MIT y las SKILLS son AGPL**: el generador contagia, la pieza generada no. |
| [`Auditware/radar`](https://github.com/Auditware/radar) | 153 | **GPL-3.0** (35.149 B · `3972dc9744f6`) | Análisis estático de contratos rust, anchor, stylus y solidity. Copyleft fuerte. |
| [`trailofbits/slither-mcp`](https://github.com/trailofbits/slither-mcp) | 100 | **AGPL-3.0** (34.522 B · `4df3c306ddda`) | Servidor MCP que da a un agente el análisis estático de Slither. **Es la vía más corta para que un agente razone sobre un contrato**; la licencia decide si el resultado es interno o entregable. |
| [`tradingstrategy-ai/openaudit`](https://github.com/tradingstrategy-ai/openaudit) | 22 | MIT (1.077 B · `c4ee0ce03b99`) | Auditoría de contratos basada en agentes sobre varias herramientas abiertas de la comunidad. **Permisivo: el único de los cuatro primeros que se puede empaquetar cerrado.** |
| [`omermaksutii/RugProof`](https://github.com/omermaksutii/RugProof) | 13 | MIT (1.078 B · `4117935968dc`) | Auditor de seguridad para Claude Code: detección de vulnerabilidades, PoC de exploit y simulación en fork de mainnet. |
| [`Pentagonal-ai/pentagonal`](https://github.com/Pentagonal-ai/pentagonal) | 1 | MIT (1.070 B · `7e8040377e9b`) | Forja de contratos con 8 agentes: generar, auditar, arreglar y compilar. |
| [`0xendale/evm-agent-toolkit`](https://github.com/0xendale/evm-agent-toolkit) | 1 | MIT (1.064 B · `a3744d2f4ff0`) | Toolkit MCP determinista para que agentes autónomos auditen y optimicen contratos EVM. |

✅ **7 filas reales, 7 URLs resueltas con `git ls-remote`, 0 muertas, 7 licencias leídas en bytes. Cero filas de ejemplo.**

***!!! ☆☆☆ **LO QUE ESTE TIER NO TIENE, Y ES EL ENTREGABLE: NINGÚN AGENTE EMITE —NI SABE QUE EXISTE— UNA DECLARACIÓN UE DE CONFORMIDAD.** El censo de la capa del deber es **CERO Y SIN MATICES**, y lo es en el sentido más fuerte que mide esta KB: no es un tier pequeño, es **RUIDO PURO**. `smart contract conformity` → **0**. `declaration of conformity smart contract` → **0**. `data act smart contract` → **7, y los 7 son ruido** (un rastreador de actividad en Clarity, un gestor de historia clínica, un demo de cifrado homomórfico de Zama, un backend de créditos de carbono, un *daemon* de «vitales»). `data act article 36` → **2, y los 2 son `omar3432/11.js` y `omar3432/12.css`**, una plantilla web llamada «Levon». ⇒ **La silla del obligado está vacía y además nadie se ha sentado cerca.** !!!***

⚠️ **Y LA RAZÓN POR LA QUE ESTÁ VACÍA NO ES INMADUREZ: ES QUE EL DEBER REGULA UNA TECNOLOGÍA QUE SU PROPIO ECOSISTEMA NO USA.** Medido en la §139 de `intel/trends.md` sobre la especificación normativa europea, no sobre un README.

## Pase 31 (2026-12-08) — el plano del **resumen público del contenido de entrenamiento** (art. 53(1)(d) del AI Act + California AB 2013): el tier que **guarda los hechos** suma **57.969★**, el que **conoce el deber** suma **9★**, y el nombre del artículo aparece **0 veces** en los seis catálogos grandes

**El plano.** Dos deberes **vivos, simultáneos y sobre el mismo hecho** — qué datos vio el modelo:

- **UE — art. 53(1)(d) del Reglamento (UE) 2024/1689 (AI Act).** El proveedor de un modelo de IA de propósito general (GPAI) debe publicar un **resumen suficientemente detallado del contenido usado para el entrenamiento**, **según la plantilla obligatoria de la Oficina de IA** (plantilla + nota explicativa publicadas el **2025-07-24**). Exigible para modelos nuevos desde el **2025-08-02**; **los poderes de ejecución de la Comisión arrancaron el 2026-08-02**. 🟢 **Y el dato que lo separa del pase 30: el AI Omnibus pospuso los requisitos de alto riesgo y NO tocó este hito.** El deber del pase 30 lo estaba suprimiendo su legislador; **este sobrevivió al mismo ómnibus.**
- **EEUU — California AB 2013 («Generative Artificial Intelligence: Training Data Transparency»).** En vigor **2026-01-01**. **12 items estatutarios** de divulgación pública, para sistemas puestos a disposición de residentes de California y lanzados a partir del **2022-01-01**. Lo hace cumplir el **Fiscal General** de California. ⚠️ **No incorpora excepción de secreto comercial.**

**Frontera declarada.** Antes de este pase, en TODA la KB: **`art. 53` → 0 ficheros, `53(1)` → 0, `AB 2013` → 0, `training data` → 0, `Croissant` → 0, `datasheet` → 0.** `AI Act` aparecía en 5 ficheros y **nunca como plano, y nunca por artículo**. El plano estaba virgen y se dice así.

### El tier agéntico, y hay que decir cómo es antes de la tabla

**Existe, es diminuto y está partido: la mitad razona sobre el Reglamento y la otra mitad fabrica el manifiesto.** Ninguno de los siete llega a los 6★. **Los dos únicos que cubren AMBAS jurisdicciones son un solo repo (`corpuscard`), y tiene 0★.**

| Agente / repo | ★ | Licencia (leída en bytes) | Qué hace, y qué NO hace |
|---|---|---|---|
| [`AIAccountabilityLab/gpai-training-transparency`](https://github.com/AIAccountabilityLab/gpai-training-transparency) | **5** | 🔴 **SIN FICHERO DE LICENCIA** (probados `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` → 404 los cuatro) | **El cabeza del tier y el único con revisión por pares.** Evalúa la CALIDAD de los resúmenes del 53(1)(d) realmente publicados; sitio público, 39 resúmenes censados. ⚠️ **Sin licencia ⇒ la rúbrica NO es reutilizable como producto.** Y su propio README deja **`Use the checklist: TODO`** dos veces: **el procedimiento de puntuación no está publicado en el repo.** |
| [`agentanywhere/shuddhi`](https://github.com/agentanywhere/shuddhi) | 2 | **Apache-2.0** (11.358 B · `3b83ef96387f` · norm 10.056 ✓) | **La fábrica de datos, aguas arriba del formulario**: *gating* por procedencia, dedup exacto y MinHash/LSH, redacción de PII, cribado de contaminación y un `BUILD-MANIFEST.json` con sha256 por *shard* — **y redacta el resumen del 53(1)(d) desde ese manifiesto**. CPU, sin red, sin cuenta. 🥇 **Mantenido por ShepHertz (India) y probado a escala en 15 lenguas índicas: es la única pieza de oferta APAC del plano.** |
| [`lexbeam-software/eu-ai-act-mcp`](https://github.com/lexbeam-software/eu-ai-act-mcp) | 4 | **MIT** (1.072 B · `08f9e6ff47d4` · norm 1.032 ✓) | Servidor MCP con **10 herramientas deterministas** sobre el Reglamento 2024/1689. **Medido: 15 aciertos de `"Article 53"` y 3 de `53(1)(d)`** ⇒ el artículo está dentro, no sólo el Reglamento. |
| [`ShaswataTripathy/corpuscard`](https://github.com/ShaswataTripathy/corpuscard) | 0 | **MIT** (1.074 B · `26b5f6450d22` · norm 1.032 ✓) | 🥇 **La pieza del plano, y la única que cubre LAS DOS jurisdicciones desde UN manifiesto.** Esquema *pydantic* espejo de las tres secciones de la plantilla, `generate` (UE narrativo), `render-ab2013` (**numerado `## 1.`–`## 12.`**, auditable contra el texto del *bill*), `diff` para la cadencia de seis meses y `status --fail-on-overdue` para CI. **`render-ab2013` se NIEGA a renderizar sin el bloque `ab2013:` en vez de omitir seis de los doce items en silencio** — es la decisión de diseño correcta y hay que copiarla. |
| [`byrleyar/eu-ai-act-mcp`](https://github.com/byrleyar/eu-ai-act-mcp) | 0 | **MIT** (1.070 B · `0bc6d1260499` · norm 1.032 ✓) | ⚠️ **MISMO NOMBRE que el de `lexbeam-software`, OTRO repo** (HEAD `43aed8b0…` vs `7d1c6ce4…`). Automatiza documentación del art. 53 leyendo modelos de Hugging Face. **5 aciertos de `"Article 53"`, 0 de `53(1)(d)`** ⇒ cobertura menor que su homónimo. |
| [`gpailedger/gpai-ledger`](https://github.com/gpailedger/gpai-ledger) | 1 | ⚠️ **`NOASSERTION`** (2.177 B · `f0368f212c2a`) → **MIT canónica + nota de alcance; manifiestos, hashes y log de eventos bajo CC0** | **El registro público de los resúmenes del 53(1)(d)**: cada versión archivada con SHA-256 y OpenTimestamps. **Un día de vida al medirlo (2026-12-07).** 🟢 **La parte que una KB quiere (manifiestos + hashes + log) es CC0, es decir MÁS permisiva que el código.** |
| [`rajfirke/provena`](https://github.com/rajfirke/provena) | **19** | **Apache-2.0** (11.340 B · `a04eef045192` · norm 10.056 ✓) | Gobierno de contexto para IA agéntica: rastro de auditoría a prueba de manipulación y validación de procedencia, **y cita el AI Act en su descripción**. 🔴 **Medido: `"Article 53"` → 0 y `"AB 2013"` → 0. Nombra el Reglamento y no toca el artículo que genera el documento público.** |

✅ **7 filas reales, 7 URLs resueltas por `git ls-remote` LEYENDO EL CÓDIGO DE SALIDA (7 a `exit=0`, 2 controles inventados a `exit=128`), 6 licencias leídas en bytes y 1 ausencia de licencia verificada contra 4 nombres de fichero. Cero filas de ejemplo, cero filas de cabecera.**

***!!! ☆☆☆ **LA ARITMÉTICA DEL PASE, Y ES LA INVERSIÓN MÁS EXTREMA QUE HA MEDIDO ESTA KB: EL TIER QUE CONOCE EL DEBER SUMA 9★ (5+2+1+1+0+0+0, descontando `provena` que no lo toca). EL SUBSTRATO QUE GUARDA EXACTAMENTE LOS HECHOS QUE EL DEBER EXIGE SUMA 57.969★. Y EN LOS SEIS CATÁLOGOS GRANDES — DataHub, OpenMetadata, Unity Catalog, Apache Atlas, `huggingface/datasets`, Croissant — `"Article 53"` MIDE 0/6 Y `"AB 2013"` MIDE 0/6.*** !!!***

⚠️ **Y LA CAUSA NO ES INMADUREZ, COMO EN EL PASE 30: ES QUE EL DEBER ES UN **FORMULARIO** Y EL SUBSTRATO ES UN **ALMACÉN**.** El catálogo tiene el linaje, la licencia del dataset y las fechas de recolección; lo que no tiene es la obligación de **publicarlos en tres secciones numeradas con bins fijos de tamaño**. ⇒ **El trabajo que falta es un MAPEO, no un motor** — y por eso es barato, y por eso nadie se lleva la fama de hacerlo.

🔴 **TRAMPA DE MEDICIÓN NUEVA, Y LA SUFRÍ EN ESTE MISMO PASE.** `airblackbox/airblackbox` (25★, Apache-2.0) devuelve **3 aciertos de `53(1)(d)`** por búsqueda de código — y los tres están en **`training/phase27_to_32_augmented.jsonl` y `training/generate_full_coverage.py`**: es el **corpus de entrenamiento de un modelo**, no una implementación. Su propia descripción dice «51 checks across Articles 9-12, 14-15». ⇒ 📌 **UN ACIERTO DE BÚSQUEDA DE CÓDIGO DENTRO DE `training/`, `fixtures/` O `*.jsonl` NO ES UNA IMPLEMENTACIÓN: ES UN DATO. Atribuye la RUTA del acierto antes de contarlo como cobertura.** Por contraste, los 2 aciertos de `Lab700xOrg/aisbom` están en **`aisbom/comply.py` y `docs/comply.md`**, que sí es ruta de implementación.

## Pase 32 (2026-12-09) — el plano del **límite del dato personal** (pseudonimización y anonimización): el substrato suma **35.398★**, el tier que pone la frontera delante del modelo es **de 2026 entero y suma 627★**, y la regla que decide **no está en ningún artículo: está en una sentencia**

> **El plano.** La pregunta que todo este software contesta es una sola: *¿este dato sigue siendo
> personal?* De esa respuesta dependen el deber de informar, la base legal, la transferencia
> internacional y el derecho de acceso. **El RGPD no la contesta.** El art. 4(1) define «dato
> personal» y el art. 4(5) define «pseudonimización» —y lo hace como *tratamiento **de datos
> personales***, es decir describe una TÉCNICA y no un ESTADO—. El test operativo («medios que
> razonablemente puedan ser utilizados») vive en el **considerando 26**, que no es un artículo, y
> la regla que de verdad aplica el mercado la fijó el **TJUE en el asunto C-413/23 P, *CEPD / JUR*,
> sentencia del 2025-09-04, ECLI:EU:C:2025:645**: el dato pseudonimizado **no es personal siempre
> y para todos**, depende de si *ese* destinatario tiene medios razonables de reidentificar, y la
> identificabilidad se juzga **en el momento de la recogida y desde la perspectiva del
> responsable**. 🟢 **Texto primario LEÍDO** (art. 4 del RGPD, 8.648 B, espejo `lexifina`); la
> **sentencia NO** (ver el registro de huecos).
>
> **16 filas reales, cero filas de ejemplo.** Toda licencia **leída del archivo**, no del badge, con
> su md5 normalizado. Existencia por `git ls-remote` + código de salida. **Novedad de método de este
> pase: tres slugs «evidentes» estaban MAL por TRASPASO DE ORGANIZACIÓN** —`microsoft/presidio`,
> `pytorch/opacus` y `IQTLabs/pii-codex` ya no existen con ese dueño— y `git ls-remote` **no lo
> detecta**, porque responde `exit=0` con **el mismo sha** en la dirección vieja y en la nueva.

### Tier A — el substrato: los motores que anonimizan, pseudonimizan y miden el riesgo

| Repo | Licencia (leída del archivo) | md5 norm | ★ | Último empuje | Qué hace | Nota |
|---|---|---|---|---|---|---|
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | **MIT** (raw 1.084 / norm 1.042) | `2e256d4ed7e6` | 12.251 | 2026-12-07 | Detección, redacción, enmascarado y anonimización de PII; reconocedores por entidad | ⚠️ **TRASPASADO**: ya NO es `microsoft/presidio`. Variante MIT **no canónica** (Δ+10: cabecera «The MIT License (MIT)») |
| [OpenMined/PySyft](https://github.com/OpenMined/PySyft) | **Apache-2.0 + PSF** (raw 11.941 / norm 10.637) | `3941836ea4dd` | 10.070 | 2026-12-08 | Computación sobre datos que no se ven: privacidad diferencial y cómputo remoto | 🔴 **DOS licencias en UN fichero**: 7 ficheros enumerados son de CPython bajo **PSF**. La API dice sólo `Apache-2.0` |
| [google/differential-privacy](https://github.com/google/differential-privacy) | **Apache-2.0 + BSD-3-Clause** (raw 13.500 / norm 12.029) | `05c9106e6a9e` | 3.384 | 2026-12-09 | Bibliotecas de privacidad diferencial (C++, Go, Java) y pruebas estadísticas | 🔴 **DOS licencias en UN fichero.** La API dice sólo `Apache-2.0`. 9 secciones y apéndice intactos ⇒ **conceden igual** |
| [tensorflow/privacy](https://github.com/tensorflow/privacy) | **Apache-2.0 + MIT** (raw 12.551 / norm 11.203) | `87a00e130c50` | 2.041 | 2026-12-08 | Entrenamiento con privacidad diferencial (DP-SGD) y contabilidad de presupuesto ε | 🔴 **DOS licencias en UN fichero.** La API dice sólo `Apache-2.0` |
| [meta-pytorch/opacus](https://github.com/meta-pytorch/opacus) | **Apache-2.0 canónica** (raw 10.241 / norm 10.056) | `b529026153b1` | 1.975 | 2026-09-24 | DP-SGD para PyTorch | ⚠️ **TRASPASADO**: ya NO es `pytorch/opacus`. Reproduce el ancla canónica con un **raw nuevo (10.241)** |
| [IBM/differential-privacy-library](https://github.com/IBM/differential-privacy-library) | **MIT canónica** (raw 1.072 / norm 1.032) | `745e05f91f85` | 923 | 2026-12-09 | Privacidad diferencial para scikit-learn: mecanismos y modelos | 🟢 Reproduce el ancla MIT heredada, dueño nuevo |
| [arx-deidentifier/arx](https://github.com/arx-deidentifier/arx) | **Apache-2.0, apéndice suprimido** (raw 10.351 / norm 9.007) | `15c86b4e851a` | 741 | 2025-10-01 | *k*-anonimato, *l*-diversidad, *t*-cercanía y modelos de riesgo de reidentificación | 🟢 Reproduce la variante del pase 31 (`mlcommons/croissant`), **segundo dueño** |
| [BCHSI/philter-ucsf](https://github.com/BCHSI/philter-ucsf) | **BSD-3-Clause** (raw 1.547 / norm 1.465) | `f7a8b08754c8` | 164 | 2024-08-20 | De-identificación de texto clínico libre (UCSF) | 🟢 **ANCLA BSD-3 NUEVA**, idéntica a `pii-codex` byte a byte |
| [kiprotect/kodex](https://github.com/kiprotect/kodex) | **AGPL-3.0** (badge) | no leída | 130 | 2024-08-11 | Toolkit de ingeniería de privacidad: pseudonimización, anonimización, cifrado | 🔴 **AGPL + edición *enterprise*** ⇒ inservible para producto cerrado |
| [EdyVision/pii-codex](https://github.com/EdyVision/pii-codex) | **BSD-3-Clause** (raw 1.522 / norm 1.465) | `f7a8b08754c8` | 102 | 2026-02-15 | Detección, categorización y **puntuación de severidad** de PII | ⚠️ **TRASPASADO**: ya NO es `IQTLabs/pii-codex` |
| [sdv-dev/SDV](https://github.com/sdv-dev/SDV) | 🔴 **Business Source License 1.1 — NO es open source** (raw 4.818 / norm 4.490) | `34e713344b0d` | 3.617 | 2026-12-08 | Datos sintéticos tabulares, relacionales y de series temporales | 🔴🔴 **La API la badgea `NOASSERTION`.** BSL 1.1 lleva limitación de uso y fecha de cambio ⇒ **NO apta para entregable comercial** |

### Tier B — el tier agéntico: la frontera de privacidad delante del LLM. **Es un tier de 2026 entero**

| Repo | Licencia (leída del archivo) | md5 norm | ★ | Último empuje | Qué hace |
|---|---|---|---|---|---|
| [danyuchn/pii-guard](https://github.com/danyuchn/pii-guard) | **MIT canónica** (raw 1.075 / norm 1.032) | `745e05f91f85` | 263 | 2026-11-15 | De-identificación **reversible** de chino tradicional para mandar documentos de negocio a un LLM |
| [CassiopeiaCode/CosyRedactGateway](https://github.com/CassiopeiaCode/CosyRedactGateway) | **Apache-2.0, apéndice suprimido** (raw 9.510 / norm 9.007) | `15c86b4e851a` | 110 | 2026-11-23 | Pasarela de privacidad **sin estado** para APIs de LLM: redacta secretos antes de la salida |
| [ax128/AegisGate](https://github.com/ax128/AegisGate) | **MIT canónica** (raw 1.079 / norm 1.032) | `745e05f91f85` | 75 | 2026-11-13 | Pasarela de seguridad para APIs de LLM: detección de inyección de prompt **y** redacción de PII |
| [crp4222/PrivAiTe](https://github.com/crp4222/PrivAiTe) | **BSD-3-Clause** (raw 1.494 / norm 1.444) | `27694182e7c2` | 75 | 2026-12-09 | Proxy autoalojado de redacción de PII para APIs de LLM y **CLIs de agente** |
| [giancarloerra/JanuScope](https://github.com/giancarloerra/JanuScope) | **AGPL-3.0** (raw 35.430 / norm 34.296) | `a07f6da45ab8` | 33 | 2026-12-04 | Proxy de política **MCP** *local-first*: bloqueo de herramienta, compuerta de mutación SQL, redacción de PII, auditoría |
| [ninadphalak/LLM-Shield-Proxy](https://github.com/ninadphalak/LLM-Shield-Proxy) | **Apache-2.0, apéndice ejecutado** (raw 10.727 / norm 9.525) | `df285f62ad2c` | 20 | 2026-12-08 | Privacidad en *streaming* y **`pii-leak-benchmark`**: mide si tu pasarela filtra PII | 
| [nickjlamb/redacta](https://github.com/nickjlamb/redacta) | **MIT-0 (MIT No Attribution)** (raw 909 / norm 875) | `342cc4ba68e2` | 9 | 2026-12-09 | Frontera de privacidad para texto clínico: pseudonimiza identificadores de paciente antes de la salida |
| [drpwchen/chart-scrub](https://github.com/drpwchen/chart-scrub) | **MIT canónica** (raw 1.068 / norm 1.032) | `745e05f91f85` | 7 | 2026-11-13 | De-identificación y pseudonimización **basada en reglas** para chino tradicional (Taiwán) |
| [marcosmarf27/tecjustica-sigilo](https://github.com/marcosmarf27/tecjustica-sigilo) | **MIT canónica** (raw 1.069 / norm 1.032) | `745e05f91f85` | 32 | 2026-09-06 | Anonimizador de escritorio de PII para **textos jurídicos brasileños** (Electron) |
| [monkilabs/sosie](https://github.com/monkilabs/sosie) | **MIT canónica** (raw 1.066 / norm 1.032) | `745e05f91f85` | 3 | 2026-12-08 | «Tu agente ve un doble de tus datos, nunca los reales» |

### ★★★ LA ARITMÉTICA DEL PASE, Y ES LA MÁS LIMPIA QUE HA MEDIDO ESTA KB EN ESTE EJE

**Tier A (el substrato que anonimiza) = 35.398★** sumando sus **11 filas** —y **31.781★** si se
descuenta `sdv-dev/SDV`, que no es open source—. **Tier B (el tier agéntico) = 627★** sumando sus
**10 filas**, y **todas sus fechas de empuje son de 2026**. **Razón A/B = 56,5×.** **El tier que conoce la REGLA —el que cita el asunto que decide— no tiene estrellas
propias en este plano: lo que hay es un fichero de documentación dentro de un repo de modelos
médicos.**

⇒ ***!!! **PERO LA INVERSIÓN DE ESTE PASE NO ES LA DE SIEMPRE («substrato grande, deber a 0★»). ES OTRA, Y ES PEOR: EL SUBSTRATO DE 35.398★ NO ESTÁ MAL CONSTRUIDO NI ES INMADURO —ES EXCELENTE—. LO QUE PASA ES QUE **TODO ÉL IMPLEMENTA LA TÉCNICA Y NINGUNO IMPLEMENTA EL TEST**. `presidio` reconoce entidades; `arx` calcula *k*-anonimato; `opacus` contabiliza ε. **NINGUNO CONTESTA «¿ESTE DESTINATARIO CONCRETO TIENE MEDIOS RAZONABLES?», QUE ES LA ÚNICA PREGUNTA QUE EL TJUE DECLARÓ DECISIVA.** El hueco no es de madurez: es de CATEGORÍA.*** !!!

📌 **Y de ahí sale el entregable barato del plano:** el test del C-413/23 P es **relacional** —depende
del par (dato, destinatario) y del momento de la recogida—, así que **no es una propiedad del
dataset y ningún motor de anonimización puede devolverla**. Lo que falta es un artefacto que tome
la salida de `presidio`/`arx` y produzca **un dictamen por destinatario**. Ver `Receta 59`.

⚠️ **Lo que NO medí de estas 21 filas:** el código de ninguna de ellas (sólo licencia, metadatos y
descripción); si los 7 ficheros PSF de `PySyft` y los 4 ficheros Apache de `Amnesia` siguen
existiendo en el árbol; y el `NOASSERTION` de `sdv-dev/SDV` **lo resolví leyendo el fichero** —es
BSL 1.1— pero no verifiqué su *change date*.

## Pase 33 (2026-12-10) — el plano del **control de exportación de software criptográfico y la exportación supuesta** (*deemed export*): el tier dedicado suma **4★**, el mismo deber servido como *skill* dentro de una librería jurídica general suma **215★**, y la frase de cumplimiento más copiada del código abierto **cita la excepción equivocada en 600 ficheros contra 1**

> **El plano.** La pregunta que todo este software contesta es una sola: *¿puede **esta persona**,
> en **este país**, acceder a **este código**?* De la respuesta dependen la composición del equipo,
> la sede del centro de entrega, el repositorio donde vive el fuente y si hace falta una licencia
> de exportación antes de dar un `git clone`.
>
> **Y la respuesta NO es un atributo del código ni un atributo de la persona: es del PAR.** Validez
> = f(clasificación del artefacto, jurisdicción de origen, vínculo de la persona, destino, uso
> final, excepción disponible). 🥇 **Este pase mide que los artefactos abiertos eligen CUATRO
> denominadores distintos para esa misma función, y que sólo uno de los cuatro puede contestar la
> pregunta del plano.**
>
> 🔴 **Texto primario LEÍDO: NINGUNO.** `www.ecfr.gov`, `www.bis.gov`, `media.bis.gov`,
> `www.bis.doc.gov`, `eur-lex.europa.eu`, `policy.trade.ec.europa.eu`, `www.federalregister.gov`,
> `www.law.cornell.edu` y `www.wassenaar.org` dan **NO-DNS** desde este entorno, verificado con
> `getent hosts`; `WebFetch` falla igual (`ENOTFOUND`). **Sólo resuelven `api.github.com`,
> `raw.githubusercontent.com` y `www.apache.org`.** ⇒ **toda cita legal de este pase es
> `secondary`** (resúmenes de bufete y de BIS recogidos por búsqueda web), **salvo la página de
> exportaciones de la propia ASF, que es primaria RESPECTO A LA POSICIÓN DE LA ASF** —no respecto
> a la ley. Ver el registro de huecos `G33-1` y `G33-2`.
>
> **15 filas reales, cero filas de ejemplo.** Licencia **leída del archivo** con su md5 normalizado
> cuando el fichero existe; **ausencia de licencia CONFIRMADA con testigo de alcanzabilidad**
> (README 200 en la misma rama + 5 testigos de licencia a 404), nunca declarada por un 404 suelto.
> Existencia por **`total_count` exigido en JSON parseado**, nunca por «la salida no está vacía».

### ★★★ EL RESULTADO CENTRAL: **CUATRO DENOMINADORES PARA UNA FUNCIÓN DEL PAR, Y LOS DOS REGÍMENES MAYORES ELIGEN DISTINTO**

| Dónde se guarda el parámetro | Quién lo hace así | Qué pregunta PUEDE contestar | Qué pregunta NO puede contestar |
|---|---|---|---|
| **En el ARTEFACTO** (una frase en el `README`) | La nota de la ASF, copiada en 600 ficheros y **113.812★** de producto | «¿qué ECCN me asignaron?» | **Ninguna del plano**: la elegibilidad depende de QUIÉN exporta, y la ASF **lo dice en su propia página** |
| **En el SUJETO, por ciudadanía** | **EE.UU., 15 CFR §734.13(b)**: la cesión a una persona extranjera se considera exportación **al país de su ciudadanía o residencia permanente más reciente** | «¿qué pasaporte tiene?» | El caso japonés: un **nacional japonés** puede estar dentro del control |
| **En el SUJETO, por VÍNCULO** | **Japón, FEFTA desde el 2022-05-01**: 特定類型 (*categorías específicas*) definidas por contrato laboral con entidad extranjera, dependencia económica de un gobierno extranjero y relaciones familiares | «¿quién le paga y a quién responde?» | Nada del plano japonés — **es el denominador correcto allí** |
| **En el PAR (origen × destino)** | `yooleee/dual-use-navigator`: mapa con **selección de país de origen Y de destino** + superposición de pertenencia a regímenes | **La pregunta del plano** | Es referencia, no veredicto: no modela la persona |

⇒ ***!!! **UN SOLO CAMPO `nationality` SATISFACE A EE.UU. Y FALLA EN JAPÓN; UN GRAFO DE VÍNCULOS
SATISFACE A JAPÓN Y ES MÁS DE LO QUE EE.UU. NECESITA. NO HAY ESQUEMA DE UN CAMPO QUE SIRVA A LOS
DOS.*** !!! 🔴 **Y es DIRECCIONAL, como el permiso de conducir de `travel` 49: el mismo ingeniero
con el mismo código produce DOS preguntas distintas según el régimen que lo mire.** 📌 **Para una
empresa de entrega global —el caso de Globant— esto no es doctrina: decide si un `git clone` desde
un centro de entrega necesita papel antes de ejecutarse.**

### Tier A — el deber servido como *skill* de agente: **el tier VIVO, y el que hace bien la procedencia**

| Repo | Licencia (leída del archivo) | md5 norm | ★ | Último empuje | Qué hace | Nota |
|---|---|---|---|---|---|---|
| [ThomasMoreAI/legal-skills-open](https://github.com/ThomasMoreAI/legal-skills-open) | **Apache-2.0** (raw 11.313 / norm 10.178), 9 secciones + apéndice | `114729fd5df4` | 157 | 2026-10-12 | Librería abierta de *skills* jurídicas; incluye `us/sanctions/skills/itar-tcp/SKILL.md` | 🥇 **REDISTRIBUYE la skill de CaseMark CON PROCEDENCIA EN FRONTMATTER LEGIBLE POR MÁQUINA**: `author: CaseMark`, `author_url`, `license: Apache-2.0`, `version: 0.1.0`, `jurisdiction: us`, `practice: sanctions` |
| [CaseMark/skills](https://github.com/CaseMark/skills) | **Apache-2.0** (raw 10.764 / norm 9.683), 9 secciones, **APÉNDICE SUPRIMIDO** | `1666baaac239` | 58 | **2026-12-10** | Autor original de `skills/legal/itar-tcp/SKILL.md` y `skills/legal/ecp-manual/SKILL.md` (ambos **200** verificado) | 🥇 **Trae un convenio de incertidumbre PROPIO**: «*Mark uncertain regulatory citations with `[VERIFY]`*», y **lo aplica a su propia cifra de sanción** (`$1.184.165/violación §127.1 [VERIFY current amount]`) |

🥇🥇 **EL CONTRASTE QUE ORDENA ESTE PASE ENTERO, Y ES MEDIDO, NO OPINADO.** Los dos ecosistemas
copian un texto de cumplimiento. **El de los `README` borra la identidad de quien obtuvo la
clasificación y conserva la afirmación de que existe.** El de las *skills* **conserva `author`,
`author_url`, `license` y `version` en frontmatter parseable.** ⇒ ***EL ECOSISTEMA MÁS NUEVO Y MENOS
FORMAL ES EL QUE TIENE CONVENIO DE PROCEDENCIA; EL CANÓNICO NO LO TIENE.***

🔵 **Metrología que sale gratis y NO repite a los pases 31-32:** las dos Apache-2.0 **conservan las
9 secciones numeradas** (⇒ **conceden igual**) y difieren en **495 caracteres normalizados** porque
`CaseMark` **suprimió el apéndice** «*How to apply the Apache License*». **La API dice `Apache-2.0`
en los dos casos y ACIERTA en los dos.** ⇒ **inverso exacto del pase 32**: allí la misma estructura
daba badges opuestos; aquí **ficheros distintos dan el badge correcto**, porque lo que cambia está
FUERA de las secciones operativas.

### Tier B — el tier DEDICADO al deber: **existe, es de 2026, y suma 4★ entre trece repos**

| Repo | Licencia (leída del archivo) | md5 norm | ★ | Último empuje | Qué hace | Nota |
|---|---|---|---|---|---|---|
| [yooleee/dual-use-navigator](https://github.com/yooleee/dual-use-navigator) | **MIT** (raw 1.063 / core 1.020) | `b854c0b41057` | 1 | 2026-06-30 | Referencia **transjurisdiccional**: CCL de EE.UU. (15 CFR 774), Anexo I del 2021/821 y **DSGL 2024** australiana, lado a lado | 🥇 **EL ÚNICO QUE MODELA EL PAR**: selección de **origen Y destino** en mapa, superposición de pertenencia a Australia Group / Wassenaar / NSG / MTCR, y EUGEA aplicables por código. **3.384 entradas** (EE.UU. 637 · UE 2.652 · AU 95, sólo Cat 1) |
| [IAPS-AI/commoditybench](https://github.com/IAPS-AI/commoditybench) | **MIT** (raw 1.100 / core 1.020) | `b854c0b41057` | 0 | 2026-07-01 | *Benchmark* de exactitud de LLM asignando ECCN bajo la CCL; **34 preguntas verificadas por humanos**, 40 tests, `v1.0` | 🥇 **EL INSTRUMENTO DE MEDIDA DEL PLANO.** Puntuación **graduada** (exacto 1,0 / cabeza ECCN 0,7 / grupo 0,4 / categoría 0,2) y **`EAR99` como clase de equivalencia propia: confundir «no está en la CCL» con un número real puntúa 0 EN AMBAS DIRECCIONES** |
| [pecopeko/bouekigate](https://github.com/pecopeko/bouekigate) | 🔴 **SIN LICENCIA — CONFIRMADO** (README **200**; `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `package.json` **404 los cinco**) | — | 0 | 2026-11-22 | **El ÚNICO artefacto que implementa la exportación supuesta como TEST JURÍDICO**: FEFTA art. 25, 輸出令別表第1 (reglas 1-15 + *catch-all* 16), **みなし輸出特定類型①②③**, lista de usuarios extranjeros de METI, y *De Minimis* del EAR (25 % / 0 % a países de preocupación) | 🔴🔴 **LA PIEZA MÁS CORRECTA DEL PLANO ES LA ÚNICA QUE GLOBANT NO PUEDE USAR.** Sin licencia ⇒ sin derecho de uso. Corre en navegador con **0 llamadas de red** |
| [apifyforge/export-control-screening-mcp](https://github.com/apifyforge/export-control-screening-mcp) | **MIT** (raw 1.067 / core 1.020) | `b854c0b41057` | 0 | 2026-03-21 | Servidor **MCP** de cribado: OFAC SDN, OpenSanctions, UN COMTRADE, USPTO, Federal Register, Congress, REST Countries ⇒ veredicto `APPROVED`/`LICENSE_REQUIRED`/`ENHANCED_REVIEW`/`DENIED` | 🔴 **DEFECTO LEÍDO DE SU PROPIA TABLA: deriva la clasificación dual-use de la BASE DE PATENTES DE LA USPTO.** Una patente **no es** una clasificación: el ECCN se determina contra el texto de la CCL. Sustituye la fuente operativa por la disponible **y emite un veredicto con dos decimales de confianza** |
| [QSTS-Repo/Export-Control-AI-Tool](https://github.com/QSTS-Repo/Export-Control-AI-Tool) | **MIT** (raw 1.085 / core 1.020) | `b854c0b41057` | 0 | 2026-09-15 | Apoyo con IA para decidir si una actividad **de investigación** cae bajo control de exportación | Dominio académico, no industrial |
| [shamshuh/AI-Export-Compliance-Workbench](https://github.com/shamshuh/AI-Export-Compliance-Workbench) | **MIT** (raw 1.065 / core 1.020) | `b854c0b41057` | 0 | 2026-07-01 | Asistente de clasificación ECCN y cumplimiento de exportación | Un día de vida (creado y empujado el 2026-07-01) |
| [jayeshpatel731997-rgb/exportgate-control](https://github.com/jayeshpatel731997-rgb/exportgate-control) | **MIT** (raw 1.069 / core 1.020) | `b854c0b41057` | 0 | 2026-08-04 | Prototipo de operaciones de control de exportación / cumplimiento comercial (ECCN) | TypeScript; prototipo declarado |
| [gajendrasharma-ai/ECCN-Trade-Compliance-RAG-Classification-System-](https://github.com/gajendrasharma-ai/ECCN-Trade-Compliance-RAG-Classification-System-) | ⚠️ **Sin fichero de licencia** (badge vacío) | — | 3 | 2026-02-03 | Clasificación ECCN por RAG con FAISS + *embeddings* BGE + Gemini | El más «estrellado» del tier dedicado, y son 3★ |
| [TheWilsonGlobal/lex-trade-agent](https://github.com/TheWilsonGlobal/lex-trade-agent) | ⚠️ **Sin fichero de licencia** | — | 0 | 2026-10-13 | Agente autónomo de cumplimiento comercial y control de exportación | Se declara agente; no verifiqué su bucle |
| [mingxi888888-cyber/dify-mcp-export-control-CN](https://github.com/mingxi888888-cyber/dify-mcp-export-control-CN) | ⚠️ **Sin fichero de licencia** | — | 0 | 2026-09-23 | Motor MCP de consulta del control de exportación de doble uso **de China** (中国两用物项出口管制查询引擎) | 🔴 **CONTENIDO NO MEDIDO**: `README.md` da **404** en `main`. Existencia sí (`total_count=1`) |
| [DanceNitra/dual-use-checker](https://github.com/DanceNitra/dual-use-checker) | ⚠️ **Sin fichero de licencia** | — | 0 | 2026-06-16 | Se describe como verificador de clasificación del **Reglamento (UE) 2021/821** | 🔴 **El nombre promete y el contenido falta**: el `README` es una línea (`# Dual-Use Comply`) |
| [Une-education/standards-mcp](https://github.com/Une-education/standards-mcp) | ⚠️ **Sin fichero de licencia** | — | 0 | 2026-10-16 | Pasarela MCP determinista para normas de comercio internacional | PHP |
| [shawnscialabba/10CFR810-Export-Control-Framework](https://github.com/shawnscialabba/10CFR810-Export-Control-Framework) | ⚠️ **Sin fichero de licencia** | — | 0 | 2025-11-28 | Marco documental para **10 CFR 810** (tecnología nuclear), régimen distinto del EAR | Vecino de plano, no del plano |

🔵 **LA FORMA DEL TIER, DICHA SIN ADORNO:** **trece repos dedicados suman 4★**; los **dos** que
sirven el mismo deber como *skill* dentro de una librería jurídica general suman **215★** y uno de
ellos se empujó **hoy**. ⇒ ***EL MERCADO NO ESTÁ CONSTRUYENDO HERRAMIENTAS DE CONTROL DE
EXPORTACIÓN: ESTÁ ESCRIBIENDO SKILLS. PARA GLOBANT ESO ES UNA INSTRUCCIÓN DE COMPOSICIÓN, NO DE
CONSTRUCCIÓN.*** 🟢 **Y el único que acierta el denominador —`dual-use-navigator`— salió de un
*hackathon* de 2 días (Apart Research AIxBio, abril de 2026, pista de bioseguridad), no de la
industria del cumplimiento.** 📌 **Esto CONFIRMA al pase 26 de esta misma KB, que ya midió que lo
que recluta código es un hackathon y no la multa. Segunda industria, segundo plano, misma causa.**

⚠️ **Lo que NO medí de estas 15 filas:** el código de ninguna (sólo licencia, metadatos, `README` y,
en `bouekigate` y las dos *skills*, el texto declarado); si `bouekigate` implementa de verdad los
tres 特定類型 o sólo los nombra; el contenido del motor chino (404); y **no ejecuté ni un solo
verificador** — ni `commoditybench`, que es MIT y correría en minutos (ver `G33-6`).

---

## Pase 34 (2026-12-10) — el plano de la **soberanía digital del puesto de trabajo**: 9 filas reales, y la del programa con 200.000 usuarios tiene **1 estrella**

> **El plano.** La pila que se despliega cuando el cliente decide que su puesto de trabajo y su nube
> no pueden depender de una jurisdicción ajena. **La pregunta de este tier:** *¿con qué puede hablar
> un agente, una vez desplegada esa pila?*
>
> 🟢 **Instrumento de este pase, y es distinto del de los anteriores.** `gh api repos/{owner}/{repo}`
> **está vedado en este entorno** (devuelve «GitHub access to this repository is not enabled for this
> session») y **`curl -sI https://github.com/…` devuelve 403 a través del proxy**. Lo que SÍ
> funciona, y es lo que usé en todas las filas: **(a)** `gh api -X GET search/repositories -f
> q='repo:owner/name'` para existencia, estrellas, `pushed_at` y `archived`; **(b)**
> **`raw.githubusercontent.com`, que responde 200**, para **leer el fichero de licencia en crudo** y
> publicar sus bytes y su sha256. La columna «licencia» de abajo es **bytes leídos**, no el campo de
> la API, allí donde se indica el tamaño.

### Las 9 filas — capa agéntica del plano

| Agente / servidor MCP | Repo | ★ | Licencia | Qué hace, y la reserva |
|---|---|---|---|---|
| **opendesk-mcp** | [Nraitschew/opendesk-mcp](https://github.com/Nraitschew/opendesk-mcp) | **1** | **Apache-2.0** (11.348 B, sha `9a604979acd7`) | **Único servidor MCP de openDesk que existe.** Sólo lectura. Último empuje 2026-09-01. **El programa que sirve tiene ~200.000 usuarios contratados** |
| **nextcloud-mcp-server** | [cbcoutinho/nextcloud-mcp-server](https://github.com/cbcoutinho/nextcloud-mcp-server) | 434 | 🔴 **AGPL-3.0** (34.523 B, sha `8486a10c4393`) | El MCP más adoptado del plano. **Copyleft fuerte: no se puede entregar cerrado ni como SaaS sin liberar** |
| **aiquila** | [elgorro/aiquila](https://github.com/elgorro/aiquila) | 42 | ✅ **MIT** (1.094 B, sha `2b7ee58565cb`) | IA privada para Nextcloud: MCP con **316 herramientas** + app nativa. **El mayor permisivo de su tier, y es 10× más chico que el AGPL** |
| **mcp-server-grist** | [nic01asFr/mcp-server-grist](https://github.com/nic01asFr/mcp-server-grist) | 57 | ✅ **MIT** | MCP para la API de Grist. **El conector más sano del plano — y sirve a la pieza de origen estadounidense de la suite francesa** |
| **openproject-ce-mcp** | [jtauschl/openproject-ce-mcp](https://github.com/jtauschl/openproject-ce-mcp) | 48 | ✅ **MIT** (1.072 B, sha `0f55ef66cbc6`) | Proyectos, paquetes de trabajo, tiempos. ⚠️ El MCP de OpenProject **más citado** (`AndyEverything/`, 94★) **NO TIENE LICENCIA**: elegir este |
| **keycloak-model-context-protocol** | [ChristophEnglisch/keycloak-model-context-protocol](https://github.com/ChristophEnglisch/keycloak-model-context-protocol) | 48 | ✅ **MIT** | Administración de usuarios de Keycloak por MCP. ⚠️ El alternativo `sshaaf/keycloak-mcp-server` (50★) **no tiene licencia** |
| **zitadel-mcp** | [takleb3rry/zitadel-mcp](https://github.com/takleb3rry/zitadel-mcp) | 13 | ✅ **MIT** | Usuarios, proyectos y aplicaciones de Zitadel. **Único MCP de Zitadel con licencia** (de 3 que existen) |
| **sarvam-mcp** | [sarvamai/sarvam-mcp](https://github.com/sarvamai/sarvam-mcp) | 42 | ✅ **MIT** (1.066 B, sha `75c87495bae8`, © 2026 Sarvam AI) | 🥇 **Servidor MCP OFICIAL del proveedor soberano indio.** La única capa agéntica soberana permisiva **y oficial** del mundo medida en este pase |
| **conversations** (cliente, no servidor) | [suitenumerique/conversations](https://github.com/suitenumerique/conversations) | 85 | ✅ **MIT** (1.125 B, sha `2c4223fd904d`, © DINUM) | **El agente del Estado francés.** Sobre Vercel AI SDK + Pydantic AI. **Es CLIENTE MCP**, no servidor — ver abajo |

**Y las cuatro filas que NO pongo en la tabla porque las cuatro tienen 0★, aunque son reales y MIT:**
`JonasDoebertin/lasuite-docs-mcp`, `virtUOS/mcp-lasuite-docs`, `Bone2510/lasuite-docs-mcp`,
`CoopCodeCommun/lasuite-docs-mcp`. 🟢 `q='lasuite docs mcp'` → **total_count = 4**. **Son toda la
capa agéntica del editor soberano de 17.028★.**

### 🥇🥇🥇 El hallazgo del tier: el Estado francés escribió un CLIENTE MCP, y tiene **un** conector

🟢 **Leído por mí en `docs/tools.md` y `docs/env.md` de `suitenumerique/conversations`** (6 y 1
coincidencias de `mcp` respectivamente; el `README.md` no menciona MCP, y por eso **casi publiqué
«no habla MCP», que era falso — lo comprobé antes de escribirlo**):

> «**Connectors (MCP).** … A **connector** is different: it is one remote MCP server a user has
> switched on for themselves, and it *contributes* tools to the assistant rather than being one.
> **Today there is exactly one, data.gouv.fr.**»

Y el modelo de confianza, escrito por ellos con una claridad que esta KB no había encontrado en
ningún repo de 34 pases:

> «A connector is a remote MCP server, so **the server — not this repository — authors the tool
> names, descriptions and results that enter the model's context.** For data.gouv, a state-run
> service, we accept all three as-is: **a connector is trusted about as much as a web page the
> assistant reads.**»

📌 **Tres consecuencias operativas, y las tres son vendibles:**

1. **El cliente ya existe, es MIT y lo mantiene un Estado.** No hay que construir el agente.
2. **El único conector del mundo que consume apunta a un portal de datos abiertos, NO a los
   documentos del propio organismo.** ⇒ **El servidor MCP de `docs`/`drive` es el entregable, y el
   consumidor está escrito y mantenido.**
3. **Su modelo de amenaza está declarado y es laxo a propósito** (`DATAGOUV_CONNECTOR_INIT_TIMEOUT`
   5 s, `..._READ_TIMEOUT` 30 s, cada fallo entregado al modelo como resultado de herramienta
   fallida y el conector no se vuelve a llamar en ese turno). **Para un organismo que añada un
   conector NO estatal, ese «se confía como en una página web» deja de ser aceptable: endurecerlo es
   trabajo de seguridad con alcance acotado y medible.**

### ⚠️ Trampas medidas del pase 34 — y la primera es la peor de este plano

1. 🔴🔴 **`opendesk` como palabra clave es un campo de señuelos: 360 repos, CERO del plano.** Los
   cinco mayores son una bandeja de soporte (**527★**), **ficheros CNC de muebles** (514★, último
   empuje 2019), una herramienta de *computer use* (95★), reserva de escritorios (82★) y una
   plataforma de VDI (27★). **Un pipeline que compile «el repo openDesk más estrellado» publica
   software de atención al cliente como pieza soberana alemana.** El código real vive en **OpenCoDE
   (`gitlab.opencode.de`) 🔵, que no resuelve desde este entorno**. **El control positivo que sí
   discrimina:** `q='opendesk sovereign workplace'` → **exactamente 1**, y ese 1 es el bueno.
2. 🔴 **`open-webui/open-webui`, 160.755★, NO ES OPEN SOURCE** y es la pieza que por defecto se pone
   delante de un modelo local en cualquier encargo de soberanía. Fichero leído: **2.819 B**, empieza
   por `Open WebUI License` y dice **`All rights reserved`**. La API lo marca **`NOASSERTION`**, o
   sea **«no sé», no «propietaria»**: el booleano no protege a nadie.
3. ⚠️ **`CollaboraOnline/online` da `NOASSERTION` en la API y la causa es nueva en esta KB: su
   `COPYING` son 193 B.** No es una licencia mutilada ni ausente — es una **licencia por
   referencia** («This Source Code Form is subject to the terms of the Mozilla Public License,
   v. 2.0…»). **Los términos son claros (MPL-2.0) y la API no puede clasificarlos porque no está el
   cuerpo.** ⇒ **193 B no es «falta licencia»: es «licencia por puntero». Clase nueva, no
   reasignar a las anteriores.** 🔵 Y el mismo repo declara en su descripción que es **sólo
   seguimiento de incidencias** y que el desarrollo está en **Gerrit** — segundo caso del pase de
   «el canónico no está en GitHub».
4. ⚠️ **Las dos opciones de identidad del plano NO comparten modo de licencia, y el badge no lo
   grita:** [keycloak/keycloak](https://github.com/keycloak/keycloak) **38.323★, Apache-2.0**, contra
   [zitadel/zitadel](https://github.com/zitadel/zitadel) **15.770★ y AGPL-3.0 (34.522 B leídos)**.
   **Elegir Zitadel «porque es más moderno» cambia lo que el cliente puede entregar.**
5. 🥇 **Colisión de bytes dentro de un mismo dueño, y rompe un invariante que la flota arrastra:**
   `docs`, `conversations` y `drive` tienen ficheros de licencia de **exactamente 1.125 B los tres**,
   y `drive` **difiere en el hash** (`af74c521400b` vs `2c4223fd904d`) — cambia sólo el año del
   copyright. ⇒ **La longitud en bytes no es control de identidad ni dentro de una organización.
   Publicar el digest, no el tamaño; y si se publica el par, no tratar la longitud como
   discriminante.**

## Pase 35 (2026-12-11) — el plano de la **reserva de derechos legible por máquina** (TDM): **hay 24.759★ para BLOQUEAR al rastreador, 41★ en los formatos que la ley señala, y CERO para PROBAR el cumplimiento**

> **El plano.** El art. 53(1)(c) del AI Act obliga al proveedor de IA de propósito general a
> identificar y respetar la **reserva de derechos** expresada conforme al art. 4(3) de la Directiva
> (UE) 2019/790. **El Reglamento no nombra ningún formato.** El Código de Buenas Prácticas de la
> GPAI (Medida 1.3) sí: `robots.txt` «consistent with **RFC 9309**». **La pregunta de este tier:**
> *¿existe software que EXPRESE esa reserva, y software que PRUEBE que se respetó?*
>
> 🟢 **Instrumento, heredado del pase 34 y ampliado.** `gh api repos/{owner}/{repo}` sigue vedado;
> `search/repositories` y `raw.githubusercontent.com` sí responden. **Añado dos piezas nuevas:**
> **(a)** `git ls-remote` **resuelve la ambigüedad del 422** (ver `T35-5`); **(b)** enumeración de
> árbol con `--filter=blob:none` para **probar** ausencias, no inferirlas de nombres adivinados.
> La columna «licencia» son **bytes leídos en crudo**, con **dos controles positivos reproducidos
> en el mismo bucle** (ver `repos/trending.md`).

### El cociente que ordena el pase — medido por mí hoy

| Capa | Pieza mayor | ★ | Licencia |
|---|---|---|---|
| **HACER CUMPLIR** (bloquear al rastreador) | [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) | **24.759** | ✅ **MIT** (1.067 B, sha `c6972ceff523`, © 2025 Xe Iaso) |
| **DECLARAR** (expresar la reserva) | `ai.robots.txt` + `robotstxt` + `llms-txt` | **10.512** (4.302+3.481+2.729) | ✅ MIT / Apache-2.0 / Apache-2.0 |
| **EL FORMATO QUE LA LEY SEÑALA** (normalización) | TDMRep (18★) + IETF aipref (23★) | **41** | ⚠️ **ninguna de las dos tiene el TEXTO de su licencia en el repo** |
| **PROBAR EL CUMPLIMIENTO** | — | **0** | `q='tdm opt-out compliance checker'` → **`total_count` = 0** |

📌 **24.759 contra 41 es un cociente de ≈604×, y contra la capa de cumplimiento el cociente no
existe porque el denominador es CERO.** El plano tiene músculo para **cerrar la puerta** y no tiene
nada para **acreditar que la puerta estaba cerrada**, que es exactamente lo que el deber pide.

### Las 9 filas reales — capa que declara, hace cumplir o estandariza

| Pieza | Repo | ★ | Licencia (bytes crudos / sha256) | Qué hace, y la reserva |
|---|---|---|---|---|
| **anubis** | [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) | **24.759** | ✅ **MIT** (1.067 B, `c6972ceff523`) | ⭐⭐⭐ Portero de rastreadores de IA por prueba de trabajo. **El gigante del plano y es permisivo.** Empujado 2026-12-10 |
| **ai.robots.txt** | [ai-robots-txt/ai.robots.txt](https://github.com/ai-robots-txt/ai.robots.txt) | **4.302** | ✅ **MIT** (1.070 B, `b6f06966cdec`) | ⭐⭐⭐ La **lista canónica**: 214 agentes, 1 sola línea `Disallow`. Trae configs nginx/haproxy/lighttpd/Caddy. ⚠️ **25 de sus 214 tokens son inexpresables en RFC 9309** (`T35-1`) |
| **robotstxt** | [google/robotstxt](https://github.com/google/robotstxt) | **3.481** | ✅ **Apache-2.0** (11.361 B, `c79a7fea0e3c`) | La **implementación de referencia del RFC 9309**, el estándar que la Medida 1.3 cita. Δ+4 B vs canónico, **localizado a `http`→`https`: inerte** |
| **llms-txt** | [AnswerDotAI/llms-txt](https://github.com/AnswerDotAI/llms-txt) | **2.729** | ✅ **Apache-2.0** (11.357 B, `c71d239df917`) | **Dirección CONTRARIA: invita a la IA**, no reserva. Útil como contraparte. ⚠️ **su `README.md` es un ENLACE SIMBÓLICO** (`T35-2`) |
| **robots-parser** | [samclarke/robots-parser](https://github.com/samclarke/robots-parser) | 170 | ✅ **MIT** (1.077 B, `d81ffd6a2534`, en `LICENSE.md`) | Analizador Node del protocolo. ⚠️ **`LICENSE` da 404; el nombre real es `LICENSE.md`** — resuelto por árbol |
| **reppy** | [seomoz/reppy](https://github.com/seomoz/reppy) | 196 | ✅ **MIT** (1.049 B, `8c84117e685c`, © 2011 SEOmoz) | Analizador Python con caché. 🔴 **Último empuje 2024-01-12: dos años sin tocar** |
| **protego** | [scrapy/protego](https://github.com/scrapy/protego) | 100 | ✅ **BSD-3-Clause** (1.519 B, `07f276b2c407`) | Analizador puro-Python del ecosistema Scrapy, empujado 2026-12-01. **El más sano de su tier** |
| **tdm-reservation-protocol** | [w3c-cg/tdm-reservation-protocol](https://github.com/w3c-cg/tdm-reservation-protocol) | **18** | ⚠️ **SIN TEXTO DE LICENCIA** (434 B, `813eb74bf8c3`: **tres enlaces a tres licencias distintas**) | **TDMRep, el formato del W3C.** Candidato explícito del art. 4(3) y **lo ignora la Medida 1.3** según una lectura de las fuentes (`G35-2`) |
| **aipref drafts** | [ietf-wg-aipref/drafts](https://github.com/ietf-wg-aipref/drafts) | **23** | ⚠️ **SIN TEXTO DE LICENCIA** (119 B, `a3784b7fe419`: remite a `CONTRIBUTING.md`) | `draft-ietf-aipref-vocab` + `draft-ietf-aipref-attach` (**`Content-Usage`**). Empujado 2026-12-08: **vivo**. Toda la org son **4 repos** |

⚠️ **Y la fila que NO pongo porque no es un agente: `jeffpaul/rsl-wp`** (36★, RSL para WordPress) va
en `verticals/solutions.md`, y su licencia es el hallazgo `T35-3`.

### 🔴 La capa de cumplimiento es un CERO MEDIDO, no un hueco de búsqueda

🟢 `q='tdm opt-out compliance checker'` → **`total_count` = 0**. Probé además
`q='ai training opt-out agent'` → **5**, de los que **4 son 0★** y uno (`Cashcoin123/Cashcoin123`,
8★) **no es del plano**. `q='ai crawler block llms.txt'` → **10, los diez a 0★**.

📌 **Lo que esto significa para el estudio:** el cliente que deba acreditar el art. 53(1)(c) **no
tiene de dónde partir**. No es que la herramienta sea inmadura: **no existe**. Es el hueco más
limpio que esta KB ha medido en 35 pases, y es un hueco de **auditoría**, no de bloqueo.

## Pase 36 (2026-12-11) — el plano de la **evidencia de conformidad del dispositivo conectado**: **8 filas reales, el mayor (218★) SIN LICENCIA, el único de seguridad de firmware es AGPL, y la etiqueta de Norteamérica tiene CERO artefactos**

> **El plano.** Cuatro regímenes obligan hoy a *acreditar* que el software de un dispositivo
> conectado es seguro: el **Acto Delegado (UE) 2022/30** sobre los art. 3(3)(d)(e)(f) de la RED
> (obligatorio desde **2025-08-01**, norma armonizada **EN 18031-1/-2/-3**), la **PSTI Act**
> británica (**2024-04-29**, *statement of compliance* con retención de **10 años**), el
> **Cyber Trust Mark** de la FCC (**voluntario y TODAVÍA NO OPERATIVO**) y, en LATAM, el **Acto
> 77/2021 de Anatel** más el **Acto 16417/2024** que impone **auditoría de ciberseguridad
> obligatoria desde 2025-11-26**. **La pregunta de este tier:** *¿hay agentes que produzcan la
> evidencia, o sólo agentes que escriban el firmware?*
>
> 🟢 **Instrumento.** `gh api repos/{owner}/{repo}` sigue vedado (`T36-3`); metadata por
> `search/repositories`, licencias por **bytes crudos** desde `raw.githubusercontent.com` con los
> **dos controles positivos de esta KB reproducidos byte-exactos**, y existencia por
> **`git ls-remote --exit-code` SIN TUBERÍA** — **39/39 vivos, 2 controles inventados a rc=128**.
> ⚠️ **`curl` NO sirve de oráculo de existencia en este entorno: el control inventado devuelve 403
> igual que los cuatro orígenes primarios reales (`T36-1`).**

### Las 8 filas, ordenadas por estrellas — y la lectura está en la última columna

| Agente | Repo | ★ | Licencia (bytes · sha256[:12]) | Qué hace, y la reserva |
|---|---|---|---|---|
| **WireClaw** | [M64GitHub/WireClaw](https://github.com/M64GitHub/WireClaw) | **218** | ⛔ **SIN FICHERO DE LICENCIA** (52 combos agotados **con sonda de liveness de `raw` delante**) | Agente de IA en ESP32 con memoria persistente y motor de reglas offline. 🔴 **El mayor del plano y el único inservible. Sin licencia no entra en una propuesta** |
| **halo-record** | [bkuan001/halo-record](https://github.com/bkuan001/halo-record) | 86 | ✅ **Apache-2.0** (11.388 B · `764be6587321`) | Rastros de auditoría a prueba de manipulación para agentes: *Runtime Records* encadenados por hash, sin dependencias. 🥇 **La pieza más cercana a «evidencia» de toda la lista, y es permisiva.** Δ+31 B **localizado e INERTE** (línea de copyright del apéndice Apache) |
| **STM32 AutoDebug Universal Kit** | [TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit](https://github.com/TaoCosmo-Dev/STM32_AutoDebug_Universal_Kit) | 84 | ✅ **MIT** (1.095 B · `83fc3917a739`) | Ciclo cerrado compilar→flashear→verificar en placa para un agente de código, con el fallo localizado a la línea fuente. Útil como **evidencia de prueba**, no de conformidad |
| **embedded-review** | [ylongw/embedded-review](https://github.com/ylongw/embedded-review) | 57 | ✅ **MIT** (1.070 B · `e0512e5fdf9c`) | *Skill* de revisión de código embebido para agentes: seguridad de memoria, corrección de interrupciones. **Lo más parecido a un control previo al expediente técnico** |
| **xiaoclaw** | [beancookie/xiaoclaw](https://github.com/beancookie/xiaoclaw) | 52 | ✅ **MIT** (1.140 B · `0a5a839033bf`) | Agente local sobre ESP32-S3 con despertar por voz offline. Δ+72 B **localizado e INERTE** (título + 2 líneas de titular, Shenzhen Xinzhi) |
| **aix-skills** | [easyzoom/aix-skills](https://github.com/easyzoom/aix-skills) | 43 | ✅ **MIT** (1.063 B · `bd3f6b7d18af`) | *Agent Skills* reutilizables para sistemas embebidos, depuración de MCU y flujos de firmware |
| **Mklink AI Probe** | [su5176/Mklink-AI-Probe](https://github.com/su5176/Mklink-AI-Probe) | 38 | ✅ **MIT** (1.066 B · `3fadc76e084b`) | CLI de depuración embebida todo-en-uno para Cortex-M |
| **hexgraph** | [branover/hexgraph](https://github.com/branover/hexgraph) | 22 | ⚠️ **AGPL-3.0** (34.523 B · `0d96a4ff68ad`) | 🥇 **El ÚNICO agente de SEGURIDAD de firmware del censo**: descompila y razona sobre binarios y firmware para investigación de vulnerabilidades, autoalojado. 🔴 **AGPL: no entregable dentro del producto del cliente; sólo como servicio operado por nosotros** |

⚠️ **La fila que NO pongo porque ya está en esta KB:** `adsumnetworks/Adsum-IoT-Coder` (28★,
Apache-2.0, agente de codificación para firmware ESP32/Nordic) — **4 menciones previas, comprobado
antes de escribir.** Y la que no pongo porque es de plano vecino: `apisec-inc/mcp-audit` (168★,
✅ MIT 1.063 B · `0188cdf17d4d`), que audita configuraciones MCP, no dispositivos.

### 🔴 La asimetría que ordena el pase: **siete de ocho sirven a quien ESCRIBE el firmware, ninguno a quien lo FIRMA**

De las 8 filas, **6 son de productividad del desarrollador de firmware** (compilar, flashear,
depurar, revisar), **1 es de rastro de auditoría genérico** (`halo-record`) y **1 es de seguridad
de binarios** (`hexgraph`, AGPL). **CERO producen el artefacto que los cuatro regímenes piden**:
una declaración de conformidad, un *statement of compliance*, una etiqueta o un informe de
auditoría.

📌 **Y la causa es de incentivos, no de dificultad:** el que puede correr el analizador es el
ingeniero, y el que responde por la firma es el representante legal del fabricante — **y el
ingeniero no tiene delante el formulario.** Es la misma estructura que `travel` pasada 51 midió en
el *gate* de buceo, **pero el cociente aquí es de DOS órdenes de magnitud (1.351 : 13), no de
tres o cuatro** — porque en Europa el deber es **obligatorio y su alternativa tiene precio**, así
que alguien terminó escribiendo la plantilla. **Ver `P36-1` en `compose/predicciones_pase36.md`.**

## Pase 37 (2026-12-12) — el plano de la **identidad del componente de software**: **5 agentes reales, el mayor es una PROPUESTA sin código, y el único que ataca el problema de verdad tiene 0★ y ninguna licencia**

🔴 **Primero el aviso que condiciona toda la tabla: este plano NO TIENE una capa agéntica
madura.** Busqué agentes de triaje de vulnerabilidad e identidad de componente y lo que hay son
**cinco artefactos reales de tamaño muy desigual**, uno de ellos **ni siquiera es código todavía**.
Escribo cinco filas porque encontré cinco cosas reales; **no relleno hasta un número bonito**, y digo
de cada una en qué estado está. ⚠️ **`microsoft/hve-core` entra con una advertencia explícita: sus
1.677★ son del repositorio ENTERO (una colección de prompts y skills de Copilot); el agente de VEX
son las ISSUES #1220 y #1221, es decir una PROPUESTA. Contarlo como «agente de 1.677★» sería el
error que esta KB lleva treinta y seis pases evitando.**

| Agente | Repo | Licencia | ★ | Estado real | Qué hace en el plano |
|---|---|---|---|---|---|
| **SBOMHub** | `github.com/youichi-uda/sbomhub` | **AGPL-3.0** | 12 | Código, activo (push 2026-11-21) | Panel de gestión de SBOM **para el mercado japonés**: correlaciona **NVD + JVN**, UI en japonés, alineado a la **guía METI v2.0**. El triaje VEX por LLM está en su hoja de ruta, con **aprobación humana obligatoria** y cada salida con confianza, evidencia en código y cita del aviso |
| **HVE VEX agent** | `github.com/microsoft/hve-core` | **MIT** | 1.677 *(del repo entero)* | 🔴 **PROPUESTA, no código** (issues #1220/#1221) | Flujo con tres disparadores (tag de release-please, PR de Dependabot fusionado, cron semanal): ejecuta **OSV-Scanner sin IA** y después un agente **redacta** el VEX. La propia issue dice que **el VEX no se autogenera: exige triaje humano** |
| **sbom-vulnerability-scanner** | `github.com/masahiroid/sbom-vulnerability-scanner` | **Apache-2.0** | 4 | Código, muy activo (push 2026-12-09) | Extensión de VS Code: genera **CycloneDX y SPDX**, emite **OpenVEX** y CycloneDX 1.5 VEX, predice explotación con **EPSS** y **expone herramientas al modelo** para que Copilot consulte el inventario |
| **AI-Security-Agents** | `github.com/Milind2135/AI-Security-Agents` | **MIT** | 0 | Código, nuevo (push 2026-12-03) | Incluye un agente de caza de vulnerabilidad que toma **salida de triaje + SBOM** y decide **si te afecta, si estás expuesto y con qué urgencia** — es decir, la decisión que el VEX documenta |
| **vuln-agent** | `github.com/ebube-onuorah/vuln-agent` | 🔴 **SIN FICHERO DE LICENCIA** | 0 | Código (push 2026-03-28) | **Es el único de los cinco que ataca el problema REAL de este plano:** reconocimiento + NVD + LLM, y **elimina falsos positivos con filtrado de CPE consciente de plataforma** y emparejado de versión. Informe en Excel en ~66 s |

🥇 **Y el hallazgo que ordena la tabla: `vuln-agent` es, literalmente, el ÚNICO repositorio del
mundo que devuelve el término `CPE matching false positive`** (`total_count` = 1, medido hoy, con
dos controles negativos a 0 antes de registrar la cifra). **Tiene 0★ y ninguna licencia.** ⇒ **El
defecto central del plano —que el identificador que la ley hereda no empareja— tiene exactamente un
repositorio dedicado en todo GitHub, y es inutilizable comercialmente por ausencia de licencia.**
**Ver `P37-5` en `compose/predicciones_pase37.md`: lo predije como término de cero y salió UNO, y
el fallo es mejor que el acierto.**

📌 **Substrato que un agente de este plano necesita y que NO es un agente** (lo separo para no
inflar la tabla): **`github.com/aboutcode-org/purldb`**, 71★, **`Apache-2.0 AND CC-BY-SA-4.0`** —
la base de datos de metadatos **indexada por purl**. ⚠️ **Es dual y la mitad de DATOS es
share-alike:** el código es Apache, pero lo que devuelve la consulta está bajo **CC-BY-SA-4.0**.
**Esto es exactamente la trampa `gratis ≠ sublicenciable` que `retail` midió en GS1 y `travel` en la
WASG: se puede CONSULTAR en runtime, no se puede EMBEBER en un entregable cerrado.** Tercer plano
consecutivo de la flota donde el dato es más restrictivo que el código que lo sirve.

🔵 **Lectura para el estudio:** no hay nada que «customizar» en la capa agéntica de este plano —
hay un hueco. Lo que sí está maduro y permisivo es la capa de **escáner** (`syft`, `grype`,
`trivy`, `osv-scanner`: ver `repos/foundations.md`), que **no es agéntica y no decide nada**.
⇒ **El agente de este plano se construye, no se adopta**, y la pieza que hay que escribir es la que
`vuln-agent` insinúa con 0★: **el reconciliador de identidad**. Receta ejecutable en
`compose/patterns.md`, `Receta 77`.

## Pase 38 (2026-12-12) — el plano del **mandato de factura electrónica**: **11 filas reales con licencia leída por bytes, CERO agentes autónomos, y los dos artefactos que la ley señala son los dos que no se pueden embarcar**

> **Plano virgen por censo de ancla, hecho ANTES de buscar**, sobre 12 ficheros / 26.586 líneas:
> `peppol` **0** · `ViDA` **0** · `16931` **0** · `UBL` **0** · `ZUGFeRD`/`Factur-X` **0** ·
> `NF-e`/`nfephp`/`SPED` **0** · `CFDI` **0** · `GoBL`/`invopop` **0** · `CIUS` **0**.
> Controles negativos inventados `factura pangolin cuántica` / `peppol zebra quixote` /
> `nis2 narwhal obsidiana` = **0/0/0**.
> ⚠️ **Y la advertencia de método que vale más que el censo: antes de este plano censé el de la
> huella energética con el término EN PROSA ESPAÑOLA (`huella energética` = **0**) y lo declaré
> virgen. Estaba SATURADO: `PUE` **36**, `boavizta` **20**, `kepler` **20**, `co2.js` **17**.**
> ⇒ 📌 **NUNCA DECLARAR UN PLANO VIRGEN POR EL TÉRMINO EN PROSA. Hay que censar LOS ACRÓNIMOS Y LOS
> NOMBRES DE REPO, que es como esta KB escribe de verdad.** El mismo error descartó C2PA (`C2PA`
> **86**, pase 25) y post-cuántico (`CBOM` **50**, `PQC` **46**, pases 15 y 33) *correctamente*,
> pero sólo porque esa vez sondeé los acrónimos.

### 🔴 El resultado central: **el tier de AGENTE está vacío y el tier de BIBLIOTECA está lleno**

**No hay ningún agente que lea un mandato y decida si una factura concreta lo cumple.** Cuatro
compuestos inventados para buscarlo: `invoice mandate compliance tracking` **0** ·
`e-invoicing clearance tracking` **0** · `invoice schema drift tracking` **0** ·
`tax document identity reconciliation` **1** — y la única fila, **leída** como obliga la cláusula,
es `GoldstonianConcordanceBible/402` (4★, MIT), doctrina de gobernanza cripto, **fuera del plano**.
⇒ **Lo que publico son 11 bibliotecas y validadores reales, no agentes, y lo digo en la cabecera
para que el compilador no cree una entidad «agente» que no existe.**

| Pieza | Repo | Licencia **leída del fichero** | ★ | Qué hace, y la trampa si la tiene |
|---|---|---|---|---|
| **nfe (Java)** | [wmixvideo/nfe](https://github.com/wmixvideo/nfe) | **Apache-2.0** (10.850 B → operativo `f87b9863f290`) | **773** | NF-e brasileña en Java. **El techo del plano entero.** ⚠️ Refuta mi predicción `P38-4`: la pieza líder de LATAM es **permisiva**, no copyleft |
| **mustangproject** | [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | **Apache-2.0** + inventario anexo (18.096 B) | 512 | Librería, validador y CLI de Factur-X/ZUGFeRD/XRechnung. 🔴 **Apache acaba en la línea 177; en la 204 empieza `EXTERNAL COMPONENTS`** (BSD de PDFBox, términos de Adobe para AFM/CMaps): **el conjunto de obligaciones es MAYOR que el id SPDX** |
| **zugferd (PHP)** | [horstoeko/zugferd](https://github.com/horstoeko/zugferd) | **MIT** (1.066 B → grant `fe2a9817987f`) | 449 | ZUGFeRD / XRechnung / Factur-X en PHP |
| **ZUGFeRD-csharp** | [stephanstapel/ZUGFeRD-csharp](https://github.com/stephanstapel/ZUGFeRD-csharp) | **Apache-2.0** (11.356 B → operativo `f87b9863f290`) | 394 | Lo mismo en C#. 🥇 **Su licencia normaliza a la MISMA longitud que la de `gobl` (10.056 B) con hash DISTINTO: la única diferencia son los caracteres `{}` donde `gobl` pone `[]`, en el apéndice** |
| **GoBL** | [invopop/gobl](https://github.com/invopop/gobl) | **Apache-2.0** (11.357 B → operativo `f87b9863f290`) | 324 | *Go Business Language*: documento fiscal canónico en JSON firmado + conversión a formatos nacionales. **La capa de identidad del documento: donde se gana el encargo multi-región** |
| **phase4** | [phax/phase4](https://github.com/phax/phase4) | **Apache-2.0** (10.173 B, **sin apéndice**) | 247 | Cliente y servidor **AS4**: el transporte que Peppol y DBNAlliance exigen |
| **KoSIT validator** | [itplr-kosit/validator](https://github.com/itplr-kosit/validator) | **Apache-2.0** (10.173 B, **sin apéndice**) | 211 | Validador oficial alemán de XRechnung (XML Schema + Schematron). **La pieza que SÍ se puede embarcar — y la que ejecuta un Schematron que NO se puede redistribuir** |
| **sat-ws-descarga-masiva** | [phpcfdi/sat-ws-descarga-masiva](https://github.com/phpcfdi/sat-ws-descarga-masiva) | **MIT** (1.106 B → grant `fe2a9817987f`) | 201 | Descarga masiva de CFDI del SAT mexicano |
| **einvoicing (PHP)** | [josemmo/einvoicing](https://github.com/josemmo/einvoicing) | **MIT** (1.124 B → grant `fe2a9817987f`) | 181 | Lee y crea EN 16931 (UBL y CII) en PHP |
| **python-satcfdi** | [SAT-CFDI/python-satcfdi](https://github.com/SAT-CFDI/python-satcfdi) | **MIT** (1.056 B → grant `fe2a9817987f`) | 177 | Genera y procesa CFDI del SAT. ⚠️ **El fichero se llama `license` en MINÚSCULAS**: un lector que pruebe sólo `LICENSE` publica «sin licencia» |
| **CfdiUtils** | [eclipxe13/CfdiUtils](https://github.com/eclipxe13/CfdiUtils) | **MIT** (1.111 B → grant `fe2a9817987f`) | 148 | Utilidades PHP para CFDI 3.2 / 3.3 / 4.0 |

🥇 **Las CINCO filas MIT de esta tabla convergen al grant `1.020 B / fe2a9817987f` desde CINCO
tamaños crudos distintos (1.056 · 1.066 · 1.106 · 1.111 · 1.124) ⇒ séptima confirmación consecutiva
de la flota, y la lista de tamaños crudos sigue creciendo, que es exactamente por qué el tamaño
crudo no sirve como test.**

### ⚠️ Verificar antes de usar — las seis trampas de este plano, todas medidas

| Pieza | ★ | Lo que dice la API | **Lo que dicen los bytes** | Por qué importa |
|---|---|---|---|---|
| [OpenPeppol/peppol-bis-invoice-3](https://github.com/OpenPeppol/peppol-bis-invoice-3) | 161 | `null` | 🔴 **NINGUNA licencia: 582 ficheros, cero `*licen*`/`*copying*`/`*reuse*`/`NOTICE*`** | **Es el Schematron que decide si una factura es legal en Bélgica.** 2.187 asserciones, 223 códigos `BR-`. **No se puede embarcar** |
| [ConnectingEurope/eInvoicing-EN16931](https://github.com/ConnectingEurope/eInvoicing-EN16931) | 273 | 🔴 `NOASSERTION` | **EUPL-1.2** (13.871 B; abre con tres líneas `====`) | Artefactos **oficiales de la Comisión Europea**, y son **RECÍPROCOS**. Quien lea la API creerá que no hay concesión donde hay copyleft |
| [gflohr/e-invoice-eu](https://github.com/gflohr/e-invoice-eu) | 395 | 🔴 `NOASSERTION` | **WTFPL v2** (654 B) | Sería la 2.ª del tier por estrellas. **Sin cláusula de garantía ⇒ bloqueada por política en la mayoría de departamentos legales.** Primera licencia de esta KB **demasiado permisiva para usarse** |
| [TadaSoftware/PyNFe](https://github.com/TadaSoftware/PyNFe) | 601 | 🔴 `NOASSERTION` | **LGPL-3.0** (7.854 B) | Sería la 2.ª de LATAM por estrellas y es **copyleft débil** |
| [nfewizard-org/nfewizard-io](https://github.com/nfewizard-org/nfewizard-io) | 334 | `GPL-3.0` | **GPL-3.0** (34.618 B) | 🥇 **Su propio texto NOMBRA a la LGPL (apéndice) y a la AGPL (sección 13): clasificar por subcadena devuelve una de esas dos POR ERROR.** Es lo que le pasó a mi clasificador, tres veces |
| [phax/phoss-smp](https://github.com/phax/phoss-smp) | 220 | `NOASSERTION` | 🔴 **PUNTERO: 347 B que ROUTEAN el grant por subproyecto en prosa** (`phoss-smp-backend` = MPL-2.0, «all other projects» = Apache-2) | **No hay ni un texto de licencia ni expresión SPDX en el repo.** El SMP es el servicio de directorio que todo participante Peppol necesita |

📌 **La regla que sale de las seis: el discriminador de una licencia NO ES EL NOMBRE, ES LA PRESENCIA
DE CLÁUSULA OPERATIVA** (`permission is hereby granted`, `terms and conditions`, `you may not use
this file`…) **y, cuando hay varias familias nombradas, EL TÍTULO DEL DOCUMENTO.** Implementado y
ejecutado en `compose/pase38_einvoice_grant_gate.py` (**39 aserciones, 39 ok**).

## Pase 39 (2026-12-13) — el plano de la **función de seguridad definida por software**: **20 repos de expediente, 19 de ellos a CERO estrellas, y ningún agente que decida sobre una máquina**

> **Plano virgen por censo de ancla, hecho ANTES de buscar**, sobre 8 ficheros / 26.819 líneas:
> **22 de 23 anclas = 0** (`2023/1230`, `Machinery Regulation`, `13849`, `61508`, `62061`, `NR-12`,
> `PROFIsafe`, `functional safety`, `self-evolving`, `OSHA`, `ANSI B11`, `GB 5226`…). La única no
> nula, `organismo notificado` **10**, es vocabulario compartido del marcado CE de los pases 29 y 36.
> Controles negativos inventados **0/0/0**.
> **El ancla legal:** Reglamento **(UE) 2023/1230**, que **se aplica el 2027-01-20** y trata por
> primera vez el *software que garantiza funciones de seguridad* como **componente de seguridad**,
> con las *máquinas de comportamiento evolutivo* en la lista de **organismo notificado obligatorio**.
> Encadena con el escalón del **RIA Art. 6(1) + Anexo I (2027-08-02)**.

### 🔴 El resultado central: **el tier de AGENTE está vacío; lo que existe son ASESORES y un paquete de *skills***

**No hay ningún agente que lea el Reglamento y decida si una máquina concreta cumple.** Cuatro
compuestos para buscarlo: `machine safety compliance agent` = **8** filas, **4 del plano y todas a
0★**; `performance level attestation ledger` **0**; `self-evolving safety dossier router` **0**;
`machinery annex I conformity quetzal` **0**. ⇒ **Publico ASESORES y HERRAMIENTAS, no agentes, para
que el compilador no cree una entidad «agente» que no existe** — la misma cautela que el pase 38.

| Pieza | Repo | Licencia **leída del fichero** | ★ | Qué hace, y la trampa si la tiene |
|---|---|---|---|---|
| **robotics-skills-suite** | [jherrodthomas/robotics-skills-suite](https://github.com/jherrodthomas/robotics-skills-suite) | **MIT** (1.071 B → grant `fe2a9817987f`) | **246** | **76 *skills* auditables** de robot industrial, cobot, AMR, ROS2, V&V y AI/ML. **El techo de todo lo agéntico del plano.** 🥇 **Clonado y medido: 241 ficheros, 144 `.md` + 76 `.skill` = 91,3% PROSA, sólo 11 `.py`, y un único `LICENSE` MIT que SÍ cubre la prosa** |
| **sistema-mcp** | [samy-cr/sistema-mcp](https://github.com/samy-cr/sistema-mcp) | **MIT** (1.064 B → `fe2a9817987f`) | 3 | Servidor **MCP** para **SISTEMA del IFA**: genera y comprueba proyectos ISO 13849-1 con asistente. 🥇 **La pieza que explica el plano: ante una herramienta gratis-pero-cerrada, el abierto no la reimplementa, la ENVUELVE** |
| **Sistema-Cloud** | [ntexier-belenos/Sistema-Cloud](https://github.com/ntexier-belenos/Sistema-Cloud) | **MIT** (1.072 B → `fe2a9817987f`) | 2 | Plataforma en la nube de análisis de seguridad de máquina (ISO 13849 / tipo SISTEMA), asistida |
| **open-safety** | [mariuswin/open-safety](https://github.com/mariuswin/open-safety) | **Apache-2.0** | 0 | *Safety-as-Code*: conformidad **ISO 12100 / «EU 2023-1230»** legible por máquina con motor de reglas **Clingo** (programación por conjuntos de respuesta). **La arquitectura más interesante del tier: reglas declarativas, no prompts.** Creado el **2026-12-11** |
| **openconformity** | [omxnt/openconformity](https://github.com/omxnt/openconformity) | **EUPL-1.2** | **9** | Herramienta de navegador para el **marcado CE de máquinas bajo el Reglamento**. **El techo del tier de expediente — y es RECÍPROCA (EUPL):** quien la embarque en un producto cerrado tiene un problema, igual que con los artefactos de la Comisión del pase 38 |
| **machinery-semantics** | [fabio-rovai/machinery-semantics](https://github.com/fabio-rovai/machinery-semantics) | **MIT** | 0 | Auditorías reproducibles de los **estándares abiertos** detrás del Reglamento. ⚠️ **Invisible a `"machinery regulation"`; sólo lo encontró la sonda numérica** |
| **safety-gate-action** | [worldflux/safety-gate-action](https://github.com/worldflux/safety-gate-action) | **MIT** | 0 | **Puerta de CI**: regresión de seguridad sobre `.mcap` de ROS 2 y LeRobot + comprobación «EU 2023/1230». 🥇 **El único del tier que se ejecuta en un *pipeline* en vez de producir un PDF.** Creado el **2026-12-11** |
| **reglamento-maquinas-…-linter** | [normasuite-b2b/reglamento-maquinas-2023-1230-linter](https://github.com/normasuite-b2b/reglamento-maquinas-2023-1230-linter) | **MIT** | 0 | *Linter* documental determinista de la **transición 2006/42/CE → 2023/1230**. **Determinista, no generativo** — por eso es auditable |
| **machinery-readiness-desk** | [selimalp1979/machinery-readiness-desk](https://github.com/selimalp1979/machinery-readiness-desk) | **Apache-2.0** | 0 | Mesa de preparación y *rulebook* del Reglamento. Creado el **2026-12-11** |
| **LimbsSafetySw_ESP32** | [GabyGold67/LimbsSafetySw_ESP32](https://github.com/GabyGold67/LimbsSafetySw_ESP32) | **GPL-3.0** | 3 | Conmutador de activación segura de extremidades conforme a **ISO 13849-1**, embarcado en ESP32. **La única pieza del plano que toca el hardware que para la máquina** |
| **iso13849-pl-calc** | [tsadi/iso13849-pl-calc](https://github.com/tsadi/iso13849-pl-calc) | **MIT** (1.067 B → `fe2a9817987f`) | 0 | Calculadora de **Performance Level**: grafo de riesgo `PLr`, `MTTFd` desde `B10D`, `DCavg`, `CCF`, procedimiento simplificado y subsistemas combinados. ⚠️ **NO cubre fallos sistemáticos, software (cl. 4.6), exclusión de fallos ni validación ISO 13849-2: es la mitad barata del cálculo** |

🥇 **Las CINCO filas MIT de esta tabla cuya licencia leí por bytes convergen al grant
`1.020 B / fe2a9817987f` desde CINCO tamaños crudos distintos (1.064 · 1.066 · 1.067 · 1.071 ·
1.072) ⇒ OCTAVA confirmación consecutiva de la flota.**

### ⚠️ Verificar antes de usar — las trampas de este plano, todas medidas

| Pieza | ★ | Lo que dice la API | **Lo que hay de verdad** | Por qué importa |
|---|---|---|---|---|
| [ichumang/profisafe-telegram-stack](https://github.com/ichumang/profisafe-telegram-stack) | 2 | 🔴 `NOASSERTION` | Pila **PROFIsafe IEC 61784-3** sobre PROFINET IO con CRC | **Séptima industria consecutiva en que `NOASSERTION` ≠ «sin licencia»**: hay que abrir el repo. Es la capa que transporta la orden de parada |
| [omxnt/openconformity](https://github.com/omxnt/openconformity) | **9** | `EUPL-1.2` | **EUPL-1.2 de verdad — y es COPYLEFT RECÍPROCO** | **El techo del tier de expediente no se puede embarcar en un producto cerrado.** Quien lea sólo «open source» en el README se lleva el problema al cliente |
| [ITGSuisse/machinery-regulation-cra-requirements](https://github.com/ITGSuisse/machinery-regulation-cra-requirements) | 0 | 🔴 `NOASSERTION` | Registro abierto de requisitos de **2023/1230 + CRA 2024/2847** | **El dato (el registro de requisitos) es lo valioso y es lo que está sin concesión clara.** Quinta confirmación de la ley «el DATO es más restrictivo que el CÓDIGO» |
| [dossure/machinery-regulation-2023-1230-checklist](https://github.com/dossure/machinery-regulation-2023-1230-checklist) | 0 | 🔴 `NOASSERTION` | Listas del **Anexo IV (Partes A y B)** y tabla de correspondencia del Anexo XII | Es **exactamente el expediente técnico** que el Reglamento exige, y no se puede redistribuir con seguridad |
| [Pipfury007/ab-makine-kullanma-kilavuzu-sablonu](https://github.com/Pipfury007/ab-makine-kullanma-kilavuzu-sablonu) | 0 | `CC-BY-4.0` | Plantilla de **manual de instrucciones** de máquina UE, en turco | 🥇 **La única licencia de CONTENIDO del tier, y es la correcta para una plantilla documental.** Confirma el procedimiento de `travel`: mirar **dónde** vive la licencia |
| [lucasccgex4700030/robotics-skills-suite-updated](https://github.com/lucasccgex4700030/robotics-skills-suite-updated) | 0 | 🔴 `NOASSERTION` | Copia con nombre parásito de la suite de 246★, descripción de reclamo (*«the premier utility…»*) | ⚠️ **Tipoescamoteo del líder del tier.** No es enjambre (descripción distinta), es **suplantación de nombre**: verificar siempre el propietario, no el nombre |

📌 **La regla operativa del plano: de los 20 repos del tier de expediente, SÓLO 8 llevan licencia
permisiva o recíproca identificable (5 MIT, 2 Apache-2.0, 1 EUPL-1.2) y 10 no tienen NINGUNA.
Tasa de concesión del tier: 50,0% (40,0% si `NOASSERTION` no cuenta).** Para un encargo, **la lista
corta embarcable es: `safety-gate-action`, `machinery-semantics`, `reglamento-…-linter`,
`machinery-readiness-desk`, `open-safety`** — las cinco MIT/Apache. `openconformity`, que es la
mejor del tier, **se usa como referencia y NO se embarca**.

## Pase 40 (2026-12-14) — el plano de la **seguridad del origen de ruta**: **10 filas reales, CERO agentes que apliquen una política, y el techo del plano es una herramienta de línea de órdenes**

**Grado de fuente.** Las columnas **★ · licencia · fechas** vienen de `search/repositories` (**grado A,
instrumento declarado**); los **bytes de licencia** de las cuatro filas marcadas 🔬 vienen de
`git cat-file` sobre un clon `--filter=blob:none --no-checkout` (**grado A, canal primario, sin
ejecutar nada**). **Ninguna fila se escribió sin un `git ls-remote` previo: 10/10 verificadas vivas.**

### 🔴 El resultado central: **el tier de AGENTE existe, es diminuto, y ninguno DECIDE — todos LEEN**

`rpki mcp server` devuelve **4 repositorios en todo GitHub**. Ninguno es de un operador, un registro
ni un fabricante. **Y la propiedad que importa para vender: ninguno aplica una política de ruta.**
Leen el estado del enrutamiento y lo responden en lenguaje natural; **la decisión de filtrar sigue
siendo del router y del humano que escribe su configuración.** La frase que viaja a un cliente:
**«en diciembre de 2026 no existe un agente abierto que acepte o rechace una ruta; existe un agente
que te explica por qué la rechazarías».**

| Agente / herramienta | Repo | Licencia | ★ | Nacido | Último empuje | Qué hace realmente |
|---|---|---|---|---|---|---|
| **BGPalerter** | [`nttgin/BGPalerter`](https://github.com/nttgin/BGPalerter) | **BSD-3-Clause** | **1.030** | 2019-07-18 | **2026-12-14** | Lo más cercano a un agente en producción: vigila visibilidad, secuestros y validez RPKI en tiempo real y **avisa**. De NTT GIN, un operador de tránsito real |
| **BGP Routing Security Monitor** | [`nokia-steward/bgp-routing-security-monitor`](https://github.com/nokia-steward/bgp-routing-security-monitor) | **BSD-3-Clause** | 34 | 2026-04-15 | **2026-12-14** | Observabilidad BMP + ROV + **validación de camino ASPA** en un solo proceso. El único del tier que mira ASPA |
| **asn** | [`nitefood/asn`](https://github.com/nitefood/asn) | **MIT** | **1.961** | 2020-07-22 | 2026-12-10 | 🥇 **El techo del plano entero** — y es una **herramienta de línea de órdenes**, no un agente: validez RPKI, estadísticas BGP, camino de AS |
| **librenms-mcp** | [`mhajder/librenms-mcp`](https://github.com/mhajder/librenms-mcp) | **MIT** | 47 | 2025-08 | **2026-12-14** | Adyacente, no del plano: expone un NMS entero por MCP. **Es el MCP de red más vivo que hay, y no sabe de RPKI** |
| **bgp-lg-mcp** | [`simonpainter/bgp-lg-mcp`](https://github.com/simonpainter/bgp-lg-mcp) | 🔴 **SIN LICENCIA** | 6 | 2026-02 | 2026-11-23 | *Looking glass* por MCP. **Techo del sub-tier MCP — y no se puede embarcar** |
| **peerglass** | [`duksh/peerglass`](https://github.com/duksh/peerglass) | **MIT** | 1 | 2026-02 | 2026-03-18 | MCP determinista: RDAP de los 5 RIR + validación RPKI |
| **net-mcp** | [`steelcutoatmeal/net-mcp`](https://github.com/steelcutoatmeal/net-mcp) | **MIT** | 1 | 2026-03 | 2026-09-16 | MCP de ingeniería de red: BGP, validación RPKI, DNS con DNSSEC |
| **bird-mcp** | [`rmoriz/bird-mcp`](https://github.com/rmoriz/bird-mcp) | **MIT** | 1 | 2026-11 | 2026-11-29 | MCP contra el demonio **BIRD**: el único que habla con un router real |
| **ioda-outages-mcp** | [`cyanheads/ioda-outages-mcp-server`](https://github.com/cyanheads/ioda-outages-mcp-server) | **Apache-2.0** | 1 | 2026-10 | 2026-12-10 | MCP sobre IODA (Georgia Tech): cortes de conectividad por país y por AS |
| **rpki-mcp** | [`dadepo/rpki-mcp`](https://github.com/dadepo/rpki-mcp) | 🔴 **SIN LICENCIA** | 0 | 2025-12 | 2026-01-03 | El único MCP cuyo nombre **es** el plano, y **lleva once meses sin un commit** |

### 🥇 El reparto que vende el tier

**2 filas de operador (BSD-3, vivas, con estrellas) · 1 herramienta CLI que es el techo · 7 servidores
MCP nacidos todos entre 2025-12 y 2026-11, techo 6★, dos de ellos sin licencia.** ⇒ 📌 **La capa
agéntica de este plano tiene trece meses de edad, cabe en una tarde de lectura y su mayor riesgo no
es técnico: es que 2 de los 7 no son embarcables.**

### ⚠️ Verificar antes de usar — las trampas de este plano, todas medidas

1. 🔴 **La API de GitHub dice `NOASSERTION` sobre licencias BSD de tres cláusulas perfectamente
   normales.** Los tres `LICENSE.txt` de RIPE NCC empiezan literalmente por `The BSD License` y la
   API no los clasifica. **Clasifica por la cláusula de concesión, leyendo los bytes** — hay función
   con 4 controles en `compose/pase40_senal_exante_gate.py`.
2. 🔴 **`archivado` NO quiere decir muerto: puede querer decir MUDADO.**
   `NLnetLabs/routecore` está archivado **y tiene 8 importadores internos vivos**, porque toda la
   familia `rotonda` se fue a Codeberg. **La bandera no distingue una muerte de una mudanza; sólo lo
   dice la descripción.** Si usas `archived` como variable de destino sin leer la descripción,
   contaminas la muestra — me pasó y tuve que sacar el repo del brazo.
3. 🔴 **Un escáner de aparato que no excluye `vendor/` atribuye el aparato ajeno.** Conté CI en el
   primer commit de `cloudflare/gortr` y los dos ficheros eran
   `vendor/github.com/sirupsen/logrus/.travis.yml`. **Estuve a un paso de publicar que gortr nació
   con CI: nació sin ninguna.**
4. ⚠️ **`ROA` y `ROV` son INCONSULTABLES como término de búsqueda** (194.341 y 45.445 repos, **0 de 6
   reales**: *broad*, *road*, *provider*, *approval*). **El objeto central del plano no se puede
   buscar por su acrónimo.** Usa `RPKI` (642, **6/6**) o `MANRS` (41, **5/6**).
5. ⚠️ **`ASPA` tiene al menos cinco significados y sólo 1 de 8 es el nuestro**: un modelo de visión de
   Apple (`ml-aspanformer`), un marco de ingeniería inversa (`Aspasia`), un tema de Typora
   (*Aspartate*), ArchivesSpace (*aspace*) y **un jugador profesional de Valorant (*Aspas*)**.
6. ⚠️ **Dos de los siete MCP no tienen fichero de licencia**, incluido el que encabeza el sub-tier.
   Para un entregable de cliente eso **no es «licencia permisiva por defecto», es sin derechos**.


## Pase 41 (2026-12-14) — **el plano de la MUDANZA DEL VOCABULARIO: todos emiten el nombre, uno solo fija la dirección**

**Qué mide esta tabla.** No «cuál es mejor». Mide, repo por repo, **si el agente o su
instrumentador puede ser observado con el vocabulario `gen_ai.*`** y, sobre todo, **a qué
DIRECCIÓN de ese vocabulario se acoge** — que desde el **2026-05-05** ya no es la misma.
Todas las URLs verificadas con `git ls-remote` **antes** de escribirse; las licencias marcadas
`†` se leyeron **abriendo el fichero**, porque la API de GitHub devuelve `NOASSERTION` y
**se equivoca en ambas direcciones** (hallazgo 269).

| Agente / instrumentador | Repo | Licencia (fuente) | ★ | Último push | Qué aporta en este plano |
|---|---|---|---|---|---|
| **OpenClaw** | `github.com/openclaw/openclaw` | MIT (API) | 396.185 | 2026-12-14 | El repo más estrellado del censo. Asistente local-first; TypeScript |
| **Hermes Agent** | `github.com/NousResearch/hermes-agent` | **MIT † (1.539 B, «Copyright (c) 2025 Nous Research»)** | 272.276 | 2026-12-14 | 🔴 **La API dice `NOASSERTION`; el fichero dice MIT.** La API se equivoca **en contra** del proyecto |
| **Dify** | `github.com/langgenius/dify` | ⚠️ **Apache-2.0 MODIFICADA † (1.800 B, «with the following additional conditions»)** | 163.070 | 2026-12-14 | 🔴 **No es Apache-2.0.** No tratar como tal en due diligence |
| **LangChain** | `github.com/langchain-ai/langchain` | MIT (API) | 150.803 | 2026-12-14 | El framework con más superficie instrumentada por terceros |
| **OpenHands** | `github.com/OpenHands/OpenHands` | MIT (API) | 95.554 | 2026-12-14 | Agente de ingeniería de software; el dueño **no** es `All-Hands-AI` (redirect) |
| **DeerFlow** | `github.com/bytedance/deer-flow` | MIT (API) | 86.459 | 2026-12-14 | Harness de investigación de ByteDance; APAC, MIT limpia |
| **MetaGPT** | `github.com/FoundationAgents/MetaGPT` | MIT (API) | 71.737 | **2026-01-21** | ⚠️ **11 meses sin push.** Sigue siendo MIT y sigue citándose como vivo |
| **AutoGen** | `github.com/microsoft/autogen` | 🔴 **CC-BY-4.0 † (18.649 B, «Attribution 4.0 International»)** | 62.002 | 2026-11-12 | 🔴 **Licencia de CONTENIDO sobre un framework de código**: sin concesión de patentes |
| **CrewAI** | `github.com/crewAIInc/crewAI` | MIT (API) | 61.875 | 2026-12-14 | Orquestación multi-agente |
| **agentgateway** | `github.com/agentgateway/agentgateway` | Apache-2.0 (11.309 B / `e404eaa16805`) | 6.826 | 2026-12-14 | 🥇 **El ÚNICO productor independiente que fija la dirección NUEVA del vocabulario en un manifiesto** |
| **OpenLLMetry** | `github.com/traceloop/openllmetry` | Apache-2.0 (11.356 B / `43070e2d4e53`) | 7.576 | 2026-12-14 | Emite `gen_ai.system` en **29 ficheros**; fija la dirección nueva en **0** |
| **OpenInference** | `github.com/Arize-ai/openinference` | Apache-2.0 (11.356 B / `43070e2d4e53`) | 1.364 | 2026-12-14 | Emite en **31 ficheros** y **SÍ** fija la dirección nueva (**14 ficheros**) |

**Son 12 filas y las 12 son reales.** No hay fila de cabecera convertida en dato, no hay ejemplo:
cada `repo` respondió a `git ls-remote`, cada `★` viene de `search/repositories` y cada licencia
marcada `†` se leyó por bytes.

🔴 **Lo que esta tabla NO contiene, y por qué.** `block/goose` **existe** (responde
`git ls-remote`) pero **no aparece en `search/repositories`**, y una fuente secundaria dice que
fue **donado a la Agentic AI Foundation de la Linux Foundation**. **No pude confirmar su casa
actual ni su licencia**, y `curl` contra `github.com` devuelve **HTTP 403** en esta sesión.
**Por eso no lleva fila**: una fila sin licencia verificada es peor que una fila ausente
(brecha `G41-6`).

🥇 **La lectura comercial, en una línea.** De los tres instrumentadores mayores, **los tres emiten
el NOMBRE** (`gen_ai.system`: 29 · 31 · 12 ficheros) y **uno solo fija la DIRECCIÓN nueva**.
Para un cliente eso significa: **instrumentar hoy es seguro; pinchar el `schema_url` nuevo, no.**

## Pase 42 (2026-12-15) — **el plano del REMITENTE AUTENTICADO: 3 filas reales de capa agéntica, CERO bucles de decisión, y el techo del plano es un analizador de informes de 1.327★**

**Qué se buscó, para que la ausencia sea auditable:** `dmarc agent ai` (**54 repositorios**),
`email authentication llm agent` (**13**), `dmarc copilot` (**5**), y por canal de código
`"dmarc" "langchain"` (**3.399 ficheros**) y `"dmarc" "llm" language:python` (**5.984 ficheros**).
⚠️ **Los dos canales NO son conmensurables: el primero cuenta REPOSITORIOS, el segundo FICHEROS.**

**Las 3 filas reales de capa agéntica. Son tres porque hay tres, no porque el mínimo sea cinco.**

| Nº | Agente / servidor | Repo | ★ | Licencia | Canal de lectura | Deber | ¿Decide? |
|---|---|---|---|---|---|---|---|
| 1 | bv-mcp | [`MadaBurns/bv-mcp`](https://github.com/MadaBurns/bv-mcp) | 9 | NOASSERTION (API, sin abrir) | `search/repositories` | Escaneo DNS + autenticación de correo + TLS expuesto por MCP | **NO** |
| 2 | DNS Doctor | [`dnsdoctor/claude-plugin`](https://github.com/dnsdoctor/claude-plugin) | 3 | Apache-2.0 (API) | `search/repositories` | Servidor MCP y plugin: escanea y **propone** arreglos de registros | **NO** |
| 3 | Sentio | [`truespar/sentio`](https://github.com/truespar/sentio) | 295 | NOASSERTION (API, sin abrir) | `search/repositories` | Bandeja de entrada como API **para agentes** | **NO** (otro deber) |

🔴 **CERO de 3 cierran el bucle.** Ninguno cambia una política publicada: escanean, informan y,
como mucho, **proponen**. **La decisión `p=none` → `p=quarantine` → `p=reject` es humana en el
100 % del plano medido** (denominador: los 54 + 13 repositorios de las dos consultas de nombre).

🥇 **Y el techo del plano NO es un agente: es
[`domainaware/parsedmarc`](https://github.com/domainaware/parsedmarc), 1.327★, Apache-2.0,
empujado el 2026-12-07** — un **analizador de informes**. **Quinto pase consecutivo en que el
artefacto más adoptado del plano es una herramienta sin inteligencia.**

**Dónde está, entonces, el trabajo embarcable para un estudio.** El plano entero produce
**informes XML agregados (RUA)** que nadie lee: ésa es exactamente la superficie donde un agente
aporta. **Las piezas permisivas sobre las que construirlo, todas verificadas por `ls-remote`:**

| Pieza | Repo | ★ | Licencia | Por qué es la base |
|---|---|---|---|---|
| Parseo de RUA/RUF | [`domainaware/parsedmarc`](https://github.com/domainaware/parsedmarc) | 1.327 | Apache-2.0 | Normaliza el XML agregado a estructuras consultables |
| Validación de registros | [`domainaware/checkdmarc`](https://github.com/domainaware/checkdmarc) | 331 | Apache-2.0 | Lee y valida SPF y DMARC desde DNS |
| Verificación de firma | [`stalwartlabs/mail-auth`](https://github.com/stalwartlabs/mail-auth) | 131 | **Apache-2.0 OR MIT** (canal `git`, `LICENSES/`) | DKIM/SPF/DMARC en Rust, embarcable en binario cerrado |
| Verificación de firma (Go) | [`emersion/go-msgauth`](https://github.com/emersion/go-msgauth) | 231 | MIT | DKIM/DMARC/Authentication-Results en Go |
| Escaneo de postura | [`globalcyberalliance/domain-security-scanner`](https://github.com/globalcyberalliance/domain-security-scanner) | 186 | Apache-2.0 | BIMI+DKIM+DMARC+SPF en una sola pasada |
| Comprobador de CERT | [`CERT-Polska/mailgoose`](https://github.com/CERT-Polska/mailgoose) | 212 | BSD-3-Clause | Lo publica un **CERT nacional**: el deber está validado por un operador real |

🔧 **Las seis son permisivas (Apache-2.0 · MIT · BSD-3) ⇒ las seis son embarcables en un producto
cerrado de cliente.** 🔴 **Lo que NO lo es:** el sustrato de servidor —
[`mailcow/mailcow-dockerized`](https://github.com/mailcow/mailcow-dockerized) (13.934★, GPL-3.0),
[`foxcpp/maddy`](https://github.com/foxcpp/maddy) (6.149★, GPL-3.0) y
[`stalwartlabs/stalwart`](https://github.com/stalwartlabs/stalwart) (16.926★, **AGPL-3.0 +
Apache-2.0 + `LicenseRef-SEL`**) —. **La frontera de licencia de este plano cae EXACTAMENTE entre
la biblioteca (permisiva) y el servidor (copyleft), y es la misma frontera que el pase 39 midió
entre lo que EJECUTA y lo que ACREDITA.**

## Pase 43 (2026-12-15) — **el plano del AUTENTICADOR REGISTRADO: el agente NO PUEDE sostener una *passkey*, y por eso la identidad de agente nació como categoría propia en 2026**

🥇 **El dato que ordena este plano entero para AI Studios, y es del estándar, no de un producto:**
WebAuthn exige un **gesto de usuario** (biometría o PIN) en una interacción **aislada por el sistema
operativo**, que un agente en servidor **no puede disparar**. ⇒ **Un agente no puede tener una
*passkey*.** El patrón viable es: **el humano se autentica con *passkey* y delega en el agente con
tokens OAuth acotados y temporales.** ⚠️ Fuente del patrón: blog de proveedor (secundaria, así
declarada); **el requisito de gesto está en la propia especificación**, cuyo estado verifiqué por
canal `git` en `w3c/webauthn` (rama `L3-REC` fusionada 2026-09-09).

**Por eso la fila agéntica de este plano no es «WebAuthn con IA»: es IDENTIDAD DE AGENTE, y existe
de verdad.** Seis filas reales, todas con URL verificada por `git ls-remote` y licencia de la API
declarada como tal:

| Agente / pieza | Repo | Licencia (canal: API) | Último push | ★ | Qué hace en este plano |
|---|---|---|---|---|---|
| AGNTCY Identity Service | `github.com/agntcy/identity-service` | Apache-2.0 | 2026-12-14 | 67 | Alta y verificación de identidad para agentes, servidores MCP y sistemas multiagente |
| AGNTCY Identity | `github.com/agntcy/identity` | Apache-2.0 | 2026-10-07 | 111 | Núcleo del modelo de identidad de agente |
| ZeroID | `github.com/highflame-ai/zeroid` | Apache-2.0 | 2026-12-14 | 218 | Protocolo abierto y SDK TypeScript: delegación acotada y recibos firmados **antes** de la acción |
| authentik | `github.com/goauthentik/authentik` | (ver verticals) | 2026-12-14 | — | IdP que se describe ya como **IAM «AI-first» y pasarela MCP**; habla WebAuthn, TOTP, OIDC, SAML |
| Logto | `github.com/logto-io/logto` | MPL-2.0 | **2026-12-15 (hoy)** | 15.061 | Base de identidad para sistemas autónomos; soporta *passkeys* |
| Cedar | `github.com/cedar-policy/cedar` | Apache-2.0 | 2026-12-14 | 1.952 | Lenguaje de políticas para autorizar **qué** puede hacer el agente una vez delegado |

🔴 **El techo, con su denominador y su unidad (estrellas, canal API):** frente a un sustrato de
**38.368 ★** (`keycloak/keycloak`) y **29.933 ★** (`authelia/authelia`), las piezas específicas de
identidad de agente miden **218 ★ y 111 ★**. ⇒ **La categoría es real, permisiva y SIN INCUMBENTE.
Ése es exactamente el momento en que un estudio aporta.** **Contexto regulatorio:** la **NIST AI
Agent Standards Initiative** (anunciada en **febrero de 2026**) cubre explícitamente identidad,
autorización y cumplimiento de agentes interoperables.

### ⚠️ Verificar antes de usar — las trampas de este plano, todas medidas este pase

- 🔴🔴 **No clasifique licencias por la API en este plano.** `duo-labs/webauthn.io` **no tiene
  fichero de licencia en NINGUNA parte de su árbol** y la API sigue devolviendo `BSD-3-Clause`; y
  `Yubico/libfido2` devuelve `NOASSERTION` **cuando la primera línea de su `LICENSE` es
  `SPDX-License-Identifier: BSD-2-Clause`**. **Abra el fichero.**
- 🔴 **No fije fechas por `pushed_at`.** En `fido-alliance/webauthn-demo` la API dice **2024-03-05**
  y el último commit real es **2021-02-16**: **1.113 días de error**.
- 🔴 **`attestation` es inconsultable:** 9.292 repos y **0 de 10 en plano** (la cabeza entera es
  integridad de Android y procedencia de compilación).
- ✅ **Lo que sí se puede llevar a un cliente cerrado:** `agntcy/*`, `highflame-ai/zeroid` y
  `cedar-policy/cedar` son **Apache-2.0**; `logto-io/logto` es **MPL-2.0** (copyleft por fichero:
  obliga a publicar los ficheros modificados, no el producto).

## Pase 44 (2026-12-15) — **el plano de la EVALUACIÓN DE CONTROLES LEGIBLE POR MÁQUINA (OSCAL): 9 filas reales de capa agéntica, y el techo del plano es un `NOASSERTION` que esconde CUATRO realidades jurídicas distintas**

**Plano:** OSCAL (*Open Security Controls Assessment Language*), de NIST — el formato en que un
catálogo de controles, un perfil, una definición de componente y un plan de seguridad del sistema
dejan de ser un Word y pasan a ser datos. Censo de virginidad ANTES de elegirlo: `OSCAL`=2 (ambas
como token suelto de serie de ruido), `fedramp`=2, `800-53`=0, `trestle`=0, `compliance-as-code`=0,
`system security plan`=0, `EUCS`=0, `IRAP`=0.

**Censo de nombre declarado antes de contar:** `search/repositories q=oscal sort=stars`,
`total_count=1.052` **repositorios**, cabeza de 100, **58 dueños distintos**.
🥇 **El token es el MÁS LIMPIO que ha medido esta flota: sólo 4 de 100 son ruido de subcadena**
(`bugcoding/macOSCalendar`, `chjwrr/RNAndiOSCallEachOther`, `codeWithCal/iOSCalculatorTutorial`,
`jbaetens-ugent/OSCalculusandAnalysis`) — contra el **60 %** que `travel` midió en `datex`.

### Las 9 filas reales de capa agéntica

Todas verificadas por canal `git` (`clone --filter=blob:none --no-checkout` + `ls-tree` + `cat-file`).
**`commits` y `último commit` son de la RAMA POR DEFECTO** — obligación 29 de este pase: una fecha de
vitalidad sin su `ref` no es una medición.

| Nombre | Repo | Licencia (abierta por bytes) | ★ | Commits | Último commit (rama por defecto) | Qué hace y por qué está aquí |
|---|---|---|---|---|---|
| **mcp-server-for-oscal** | [awslabs/mcp-server-for-oscal](https://github.com/awslabs/mcp-server-for-oscal) | **Apache-2.0** (10.142 B) | 52★ | 78 | 2026-04-08 | Servidor MCP que expone OSCAL a un agente. **Es el techo agéntico del plano y lo publica un hiperescalador en su espacio `labs`, no en el suyo.** |
| **claude-grc-engineering** | [GRCEngClub/claude-grc-engineering](https://github.com/GRCEngClub/claude-grc-engineering) | 🔴 **MIT el código + CC BY-ND 4.0 LOS DATOS** (2.413 B; la API dice `NOASSERTION`) | 458★ | 296 | 2026-11-29 | *Plugins* de Claude Code para recolección de evidencia, cruces SCF y flujos OSCAL. **Lo más estrellado de la capa agéntica — y el cruce SCF es SIN DERIVADAS: modificarlo para un cliente incumple.** |
| **agentic-agile-authoring** | [oscal-compass/agentic-agile-authoring](https://github.com/oscal-compass/agentic-agile-authoring) | **Apache-2.0** (11.358 B) | 8★ | 90 | 2026-11-29 | Autoría de artefactos OSCAL con servidor MCP + agentes. **El único del plano firmado por el proyecto de fundación, no por un tercero.** |
| **compliance-trestle-skills** | [oscal-compass-lab/compliance-trestle-skills](https://github.com/oscal-compass-lab/compliance-trestle-skills) | **Apache-2.0** (10.798 B) | 18★ | 22 | 2026-08-04 | Habilidades portables de *trestle* para un agente. 🥇 **10 de sus 22 commits vienen de `cursor.com`: es el primer repo del plano escrito en mayoría por un editor con agente.** |
| **grcskills** | [better-isms/grcskills](https://github.com/better-isms/grcskills) | **MIT** (1.063 B) | 67★ | 28 | 2026-12-02 | Habilidades GRC abiertas para agentes, de ISMS Copilot. |
| **open-ctrl-tools** | [ethanolivertroy/open-ctrl-tools](https://github.com/ethanolivertroy/open-ctrl-tools) | **MIT** (1.067 B) | 12★ | 120 | 2026-12-13 | Auditores de nube e identidad y *skills* de agente para GRC. |
| **nist-mcp-server** | [tnicholson/nist-mcp-server](https://github.com/tnicholson/nist-mcp-server) | **MIT** (1.084 B) | 11★ | 33 | 2025-10-06 | Servidor MCP que sirve marcos NIST a un asistente. ⚠️ **Sin commits en la rama por defecto desde 2025-10-06.** |
| **evidentia** | [Polycentric-Labs/evidentia](https://github.com/Polycentric-Labs/evidentia) | **Apache-2.0** (10.775 B) | 10★ | 959 | 2026-12-02 | GRC en Python con análisis de brechas y redacción de riesgos por IA, OSCAL de salida. |
| **oscal-evidence-pipeline** | [0xBahalaNa/oscal-evidence-pipeline](https://github.com/0xBahalaNa/oscal-evidence-pipeline) | **MIT** (1.069 B) | 4★ | 38 | 2026-12-14 | Convierte hallazgos de herramientas de auditoría en evidencia OSCAL. **Invisible al censo de nombre en cabeza de 100: salió sólo al ampliar a la página 2.** |

### 🔴 La fila que NO se importa, y por qué está escrita igual

| Nombre | Repo | Licencia real (sólo los bytes la dicen) | Por qué NO |
|---|---|---|---|
| **gigachad-grc** | [grcengineering/gigachad-grc](https://github.com/grcengineering/gigachad-grc) | 🔴 **Elastic License 2.0** (4.913 B) — **NO es software libre** | La API de GitHub dice `NOASSERTION` y un *listicle* de 2026 la presenta como «open-source GRC platform». **ELv2 prohíbe ofrecer el software como servicio gestionado a terceros**, que es exactamente lo que un estudio hace por un cliente. **175★, 700 commits, vivo — y aun así no entra en una propuesta.** |

### 🥇🥇 Lo que este pase deja como ley de compra

**Un `NOASSERTION` de la API de GitHub escondió CUATRO realidades jurídicas distintas en un solo
pase, sobre el mismo plano y el mismo día:**

1. **Dedicación al dominio público** — los 13 `NOASSERTION` de `usnistgov` son obra del gobierno de
   EE. UU. **+ CC0 1.0**, escrita en prosa (4 de 13 abiertos por bytes, 4 de 4 con licencia real).
2. **AGPL-3.0 bajo nombre de fichero no canónico** — `intuitem/ciso-assistant-community` la guarda en
   `LICENSE-AGPL.txt` (**34.523 B**). El clasificador falla por el NOMBRE DEL FICHERO, no por el texto.
3. **Licencia de fuente disponible que NO es libre** — `gigachad-grc`, **Elastic-2.0**.
4. **Código permisivo con DATOS restringidos** — `claude-grc-engineering`, **MIT + CC BY-ND 4.0**.

🔧 **Regla, ya como código en `compose/pase44_fraccion_emisora_gate.py`:** se clasifica por
**precedencia de cláusula** y la concesión por sí sola NO basta — **ELv2 concede y no es libre**.
Nueve controles se afirman antes de tocar el corpus; 17 pruebas en `..._gate_test.py`.

## Pase 45 (2026-12-15) — **el plano OCSF (esquema abierto de telemetría de seguridad): 12 filas reales, TRES sin fichero de licencia, y la que publica una empresa cotizada es una de las tres**

**Plano virgen elegido POR MEDICIÓN, no por gusto:** censo de virginidad sobre todo el repo antes
de elegirlo — `OCSF` = **0**, `Open Cybersecurity` = **0**, `ocsf-schema` = **0**. Descartados por
contaminación: `MCP` = 626, `OSCAL` = 205, `RPKI` = 170, `SBOM` = 168, `C2PA` = 133, `SPDX` = 128,
`WebAuthn` = 120, `Keycloak` = 88, `CSAF` = 63, `PQC` = 58, `DMARC` = 55, `WCAG` = 40, `FIDO` = 37.

**Canal y unidad declarados:** censo de nombre `search/repositories q=ocsf sort=stars order=desc`,
**unidad = REPOSITORIOS**, `total_count = 589`, cabeza leída de **300**. ⚠️ **NO conmensurable** con
el censo de código (`ocsf.io/schema` = **639 FICHEROS**, `ocsf_schema` = **564 FICHEROS**).
**Toda licencia está leída POR BYTES** (`git cat-file blob`), nunca por la API; **toda fecha es el
último commit en la rama por defecto**, con la `ref` resuelta por `git ls-remote --symref`, **nunca
`pushed_at`** (obligación 29).

| Agente / herramienta | Repo | Licencia real (bytes + `sha256₁₂`) | Último commit (rama) | Qué hace |
|---|---|---|---|---|
| Esquema OCSF (normativo de facto) | `github.com/ocsf/ocsf-schema` | **Apache-2.0**, 10.174 B / `0d542e0c8804` | 2026-12-14 (`refs/heads/main`) | El esquema en sí: 3.546 commits, nacido **2021-04-01**, 926★ |
| Servidor de esquema | `github.com/ocsf/ocsf-server` | **Apache-2.0**, 10.173 B / `0cec06e0e55f` | 2026-11-03 (`refs/heads/main`) | Navegador/validador web del esquema, 724 commits |
| Validador de esquema | `github.com/ocsf/ocsf-validator` | **Apache-2.0**, 10.173 B / `0cec06e0e55f` | 2026-11-02 (`refs/heads/main`) | Valida extensiones y perfiles contra el esquema |
| Librería Python núcleo | `github.com/ocsf/ocsf-lib-py` | **Apache-2.0**, 11.357 B / `c71d239df917` | 2025-07-07 (`refs/heads/main`) | Utilidades núcleo para trabajar OCSF en Python |
| Compilador de esquema | `github.com/ocsf/ocsf-schema-compiler` | **Apache-2.0**, 11.358 B / `cfc7749b96f6` | 2026-09-08 (`refs/heads/main`) | Compila el esquema a artefactos derivados |
| Modelos Pydantic | `github.com/prowler-cloud/py-ocsf-models` | **Apache-2.0**, 11.345 B / `8678b7affde4` | 2026-11-30 (`refs/heads/main`) | Tipado OCSF en Python, 228 commits, 39★ |
| Tipos Go | `github.com/telophasehq/go-ocsf` | **MIT**, 1.076 B / `ed05579c5a9a` | 2025-10-18 (`refs/heads/main`) | Structs Go del esquema, 39 commits, 80★ |
| Normalizador a OCSF (Vector) | `github.com/crowdalert/ocsf-vrl` | **MIT**, 1.067 B / `222ebe670318` | 2025-04-08 (`refs/heads/main`) | Transformaciones VRL que normalizan a OCSF |
| Tubería Sigma → OCSF | `github.com/SigmaHQ/pySigma-pipeline-ocsf` | **MIT**, 1.064 B / `6f9dda61ffb4` — ⚠️ **SIN LÍNEA DE TÍTULO** | 2026-12-10 (`refs/heads/main`) | Traduce reglas Sigma al campo OCSF |
| Plataforma de datos de seguridad | `github.com/RedHatProductSecurity/boann-ocsf-security-data-platform` | **MIT**, 1.093 B / `16b499964552` | 2026-01-16 (`refs/heads/main`) | 56 commits, `redhat.com` en 34 de ellos |
| Colector agéntico | `github.com/olegzhr/altprobe` | **Apache-2.0**, 11.357 B / `c71d239df917` | 2026-12-14 (`refs/heads/main`) | Colector de observabilidad de seguridad, 137 commits, 65★ |
| Validación Security Lake | `github.com/aws-samples/amazon-security-lake-ocsf-validation` | **MIT-0**, 926 B / `6e7fcf9caeca` | 2025-02-27 (`refs/heads/main`) | ⚠️ Su primera línea es «**All Rights Reserved**» y **aun así es permisiva** |

**Son DOCE filas reales y están contadas: 12 de 12 con URL verificada por `git ls-remote` DESPUÉS de
escribirla y extraída del propio diff.** No hay fila de ejemplo, no hay cabecera como dato.

### 🔴 Las TRES piezas del plano que NO SE PUEDEN ENTREGAR, y por qué no se ven

Leídas por bytes con `git ls-tree -r HEAD | grep -iE '^(LICEN[CS]E|COPYING)'`:

- 🔴🔴 **`github.com/okta/okta-ocsf-syslog` — 14★, SIN NINGÚN FICHERO DE LICENCIA.** Lo publica
  **Okta, empresa cotizada**, y convierte su propio System Log a OCSF. **Es la pieza que un cliente
  de identidad querría exactamente, y es la que no puede importar.**
- 🔴 **`github.com/elixir-ocsf/ocsf` — SIN FICHERO DE LICENCIA**, 21 commits, nacido 2026-04-16.
- 🔴 **`github.com/yaleman/ocsf-rs` — SIN FICHERO DE LICENCIA**, implementación Rust del esquema.
- 🔴 **`github.com/ocsf/examples` — 71★, SIN FICHERO DE LICENCIA, y es del ORGANISMO mismo.**
  La API devuelve `NOASSERTION`; los bytes devuelven **nada**. `git ls-tree` da la lista vacía.

⇒ 🥇 **Cuatro de las dieciséis piezas medidas de este plano no tienen fichero de licencia, y una es
del propio organismo y otra de una empresa cotizada. Denominador declarado: 16 repositorios
abiertos por bytes.** Ninguna de las cuatro se tabula arriba como importable.

### 🥇 `NOASSERTION` abierto por bytes: dos valores iguales, dos realidades opuestas

- **`opencybersecurityalliance/stix-shifter`** (268★, 1.450 commits, nacido 2018-05-11):
  `LICENSE.md` de **12.786 B / `b2c18428c556`**, que **empieza por «This Open Project operates under
  the license below.»** — es el envoltorio de **OASIS Open Project** sobre texto permisivo. La API
  no lo clasifica porque **el fichero no empieza por el texto canónico**. **Es importable.**
- **`ocsf/examples`**: el mismo `NOASSERTION`, y por bytes **no hay fichero**. **No es importable.**

🔧 **El mismo valor de la API separó «permisivo con preámbulo» de «sin licencia». Sólo los bytes lo
dicen** — y esta vez el canal no fue `grep`, fue `git ls-tree`, porque **la ausencia de fichero no se
puede medir leyendo ficheros**.

## 🔐 El plano de la atestación remota — **pase 46 (2026-12-15): los «agentes» de este plano se llaman literalmente *attestation agent*, y el que más vale está ABSORBIDO, no muerto**

**Censo declarado antes de contar:** `search/repositories q="remote attestation" sort=stars`,
**unidad = REPOSITORIOS**, `total_count = 301`, cabeza de **30**; más el brazo institucional por
`user:veraison` (44) y `user:confidential-containers` (119). **Cohorte medida: 20 repositorios,
14.112 commits, HISTORIA COMPLETA.** 🔴 **`--depth` prohibido por obligación 33 y rama (c) de
§317: medir una fracción ciega sobre un clon superficial es medir el sesgo con el sesgo.**
**Cada fila lleva su licencia leída POR BYTES y su fracción ciega DESCOMPUESTA** (obligación 36).

| Agente / verificador | Repo | ★ | Licencia real (bytes) | Último commit | Ciega estricta / organizacional | Qué hace |
|---|---|---|---|---|---|---|
| Trustee (KBS + AS) | `github.com/confidential-containers/trustee` | 210 | Apache-2.0 11.357 B / `261eeb9e9f8b` | 2026-12-14 | 3,9 % / 32,6 % | Servicio de atestación y entrega de secretos del proyecto CNCF; 2.134 commits, `linux.alibaba.com` ×1.025 |
| Guest components (incl. el *attestation agent*) | `github.com/confidential-containers/guest-components` | 143 | Apache-2.0 11.357 B / `261eeb9e9f8b` | 2026-12-14 | 1,2 % / 33,6 % | El agente dentro del invitado; **3 raíces**, 2.391 commits |
| Veraison services | `github.com/veraison/services` | 54 | Apache-2.0 11.371 B / `1f29a643c7b6` | 2026-12-10 | 22,2 % / 43,6 % | El verificador de referencia del Confidential Computing Consortium; `arm.com` ×197 de 668 |
| CMC (Connector Measurement Component) | `github.com/Fraunhofer-AISEC/cmc` | 29 | Apache-2.0 11.359 B / `6b0b1270ff0c` | 2026-12-02 | **96,3 % / 96,3 %** | Atestación remota para IoT industrial; **1.147 commits y casi ciego del todo, y aun así vivo** |
| Keylime | `github.com/keylime/keylime` | 581 | Apache-2.0 (bytes) | 2026-12-12 | — (fuera de cohorte medida) | Atestación continua por TPM a escala de flota; el más maduro del plano por despliegue |
| CHARRA (CHAllenge-Response Remote Attestation) | `github.com/Fraunhofer-SIT/charra` | 44 | BSD-3-Clause 1.546 B / `0dec5ac1fd87` | 2026-11-13 | 81,6 % / 81,6 % | Implementación de referencia del reto-respuesta de IETF RATS sobre TPM 2.0 |
| Attestation Engine | `github.com/nokia-steward/AttestationEngine` | 30 | BSD-3-Clause-Clear 1.677 B / `fc75cb4eb2c0` | 🔴 2024-01-24 | 42,5 % / 84,7 % | Motor de atestación de Nokia; 678 commits, **1.056 días parado** |
| Ultrablue | `github.com/ANSSI-FR/ultrablue` | 175 | Apache-2.0 11.358 B / `d64569567334` | 🔴 2023-01-25 | 49,3 % / 49,3 % | Atestación por TPM desde el móvil, de la agencia estatal francesa; **muerto, 1.420 días** |
| AttestationServer | `github.com/GrapheneOS/AttestationServer` | 176 | MIT 1.058 B / `297b203c6b4a` | 2026-12-14 | **0,0 % / 77,7 %** | Atestación de integridad de dispositivo Android; 2.280 commits, `gmail.com` ×1.771 |
| sev-guest | `github.com/AMDESE/sev-guest` | 59 | Apache-2.0 11.357 B / `261eeb9e9f8b` | 🔴 2024-01-26 | **12,6 % / 12,6 %** | Herramientas de invitado para AMD SEV-SNP, del propio fabricante; `amd.com` ×87 de 103 |
| AEP / Veraison freshness | `github.com/tyche-institute/aep-veraison-freshness` | 0 | CC BY 4.0 (declarada en descripción) | 2026 | — | 🥇 **Artefacto de reproducibilidad AGÉNTICO: atestación RATS de evidencia de acción de un agente de IA, y un hallazgo de frescura que SÍ aterrizó aguas arriba** |

🥇🥇🥇 **LA FILA QUE DECIDE EL PASE, Y ES LA QUE UN PANEL MARCARÍA COMO BASURA:
`confidential-containers/attestation-agent` (39★, Apache-2.0 11.357 B, 226 commits) lleva 1.271
DÍAS SIN COMMIT Y NO ESTÁ MUERTO.** Su raíz **`d5c88dbb00437ae541c7d2208ff1069449a6c4ad`** está
dentro de `guest-components` — `git cat-file -e` lo confirma, y `guest-components` devuelve
**3 raíces** a `rev-list --max-parents=0`. **El agente de atestación de CNCF no se abandonó: se
mudó a un monorepo.** 🔧 **Obligación nueva (38): antes de publicar una muerte, se comprueba la
raíz en los hermanos del mismo dueño.** **Para un cliente: «el agente de atestación de CNCF está
abandonado desde 2023» es FALSO, y lo desmiente un solo comando.**

🥇🥇 **Y LA FILA QUE MATA «DOMINIO LEGIBLE = APUESTA SEGURA», que es la señal que el pase 44
coronó.** `AMDESE/sev-guest` tiene **ceguera organizacional 0,0 %**: `amd.com` firma **87 de 103
commits (84,5 %)**, es el propio fabricante del silicio, no hay ambigüedad posible sobre quién lo
mantiene… **y lleva 1.054 días sin un commit.** En el otro extremo, `Fraunhofer-AISEC/cmc` es
**96,3 % ciego** y committeó hace **13 días** con **1.147 commits**. 🥇 **Legibilidad perfecta con
desenlace muerto, y ceguera casi total con desenlace excelente, en la misma cohorte y el mismo
día. La señal del pase 44 identifica AL DUEÑO; no predice NADA sobre el desenlace, y ésta es la
tabla que lo prueba fila a fila.**

⚠️ **Tres filas que NO se importan, y por qué, cada una con su canal:**
`veraison/veraison` (53★) — **la API dice `Apache-2.0` y `git ls-tree HEAD` del raíz devuelve
exactamente `.github` y `README.md`: NO HAY FICHERO DE LICENCIA.** `inclavare-containers/rats-tls`
(51★) — **sin fichero**, y es la pieza de TLS-con-atestación que más se cita del brazo APAC.
`occlum/occlum` (1.533★, **el repositorio más estrellado de TODO el plano**) — **`NOASSERTION`**.
**Se citan, se piden por escrito, no se importan.**

## 🛰️ La capa agéntica de la RAN abierta — **pase 47 (2026-12-15): los «agentes» de este plano se llaman `xApp` y `rApp`, y la mitad dice «sin licencia» mientras concede Apache-2.0 en sus propios bytes**

**Diez filas reales, todas verificadas con `git ls-remote` ANTES de escribirse.** 🔴 **La columna
«último commit» NO es `pushed_at`**: este pase midió que `pushed_at` sobrevalora la vida hasta
**2.534 días** en esta misma organización (§329), así que **la fecha sale de
`git log -1 --format=%cI` sobre historia completa**, y la etiqueta de licencia de la API se
publica **sólo como contraste**, nunca como dato.

Un xApp es un agente de lazo cerrado que actúa sobre la radio en **10 ms–1 s** a través de la
interfaz E2; un rApp actúa en **> 1 s** sobre la A1/O1. **Es literalmente la definición de agente
—observa, decide, actúa sobre un sistema físico— con un SLA de milisegundos encima.**

| Agente (repo) | Licencia POR BYTES | Etiqueta API | Commits · último commit (`git`) | Qué hace |
|---|---|---|---|---|
| [`o-ran-sc/nonrtric-plt-rappmanager`](https://github.com/o-ran-sc/nonrtric-plt-rappmanager) | **Apache-2.0** (11.358 B / `d0ec83212b0f`) | Apache-2.0 ✅ | **284** · 2026-10-21 | Ciclo de vida de rApps: instala, compone y retira agentes sobre el Non-RT RIC |
| [`o-ran-sc/aiml-fw-aimlfw-dep`](https://github.com/o-ran-sc/aiml-fw-aimlfw-dep) | **Apache-2.0** (1.415 B) | 🔴 `None` | **250** · 2026-10-21 | Despliegue del marco de entrenamiento/servicio de modelos para xApps y rApps |
| [`o-ran-sc/nonrtric-plt-sme`](https://github.com/o-ran-sc/nonrtric-plt-sme) | **Apache-2.0** (11.358 B / `d0ec83212b0f`) | Apache-2.0 ✅ | **188** · 2026-10-21 | Exposición de servicios (CAPIF): cómo un rApp descubre y consume APIs |
| [`o-ran-sc/ric-plt-xapp-frame`](https://github.com/o-ran-sc/ric-plt-xapp-frame) | **Apache-2.0** (1.348 B) | 🔴 `None` | **156** · 2026-10-21 | SDK en Go: el esqueleto sobre el que se escribe un xApp |
| [`o-ran-sc/nonrtric-plt-a1policymanagementservice`](https://github.com/o-ran-sc/nonrtric-plt-a1policymanagementservice) | **Apache-2.0** (11.358 B / `d0ec83212b0f`) | Apache-2.0 ✅ | **140** · 2026-10-21 | Gestión de políticas A1: el canal por el que un rApp manda intención al RIC |
| [`o-ran-sc/ric-plt-xapp-frame-py`](https://github.com/o-ran-sc/ric-plt-xapp-frame-py) | **Apache-2.0** (1.372 B / `a1a480279ce9`) | 🔴 `NOASSERTION` | **108** · 2026-10-21 | SDK en Python: la vía de entrada real para un equipo de datos |
| [`o-ran-sc/ric-app-ad-cell`](https://github.com/o-ran-sc/ric-app-ad-cell) | **Apache-2.0** (1.372 B / `a1a480279ce9`) | 🔴 `NOASSERTION` | **70** · 2026-10-21 | Detección de anomalías **a nivel de celda** |
| [`o-ran-sc/ric-app-ts`](https://github.com/o-ran-sc/ric-app-ts) | **Apache-2.0** (1.450 B) | 🔴 `NOASSERTION` | **61** · 2026-10-21 | *Traffic steering*: reasigna UEs entre celdas según política A1 |
| [`o-ran-sc/ric-app-ad`](https://github.com/o-ran-sc/ric-app-ad) | **Apache-2.0** (1.372 B / `a1a480279ce9`) | 🔴 `NOASSERTION` | **29** · 2026-10-14 | Detección de anomalías sobre KPI de UE, en Python |
| [`o-ran-sc/ric-app-qp`](https://github.com/o-ran-sc/ric-app-qp) | **Apache-2.0** (1.372 B / `a1a480279ce9`) | 🔴 `NOASSERTION` | **26** · 2026-10-14 | Predictor de calidad de experiencia que alimenta al de *traffic steering* |

### 🔴 Fila de NO IMPORTAR, que es la que justifica abrir los bytes

| Repo | Licencia POR BYTES | Etiqueta API | Commits · último commit | Por qué no |
|---|---|---|---|---|
| [`o-ran-sc/ric-app-kpimon-go`](https://github.com/o-ran-sc/ric-app-kpimon-go) | **NINGUNA — no hay fichero** | `None` | 18 · 2026-10-21 | `git ls-tree -r HEAD` no devuelve ni `LICENSE` ni `LICENCE` ni `COPYING`. **Aquí la etiqueta `None` de la API es CORRECTA**, y por eso el único modo de distinguirla de las ocho filas de arriba —donde `None`/`NOASSERTION` es FALSO— es **leer el árbol**. Monitor de KPI por E2: la pieza más copiada del plano y la que no se puede cerrar. |

### 🥇 El hallazgo comercial de este tier, en una línea

**De los 20 repositorios de la cohorte con fichero de licencia, 10 —exactamente la mitad— están
mal etiquetados por la API de GitHub, y los 10 en la MISMA dirección: dicen `None` o
`NOASSERTION` sobre una concesión Apache-2.0 perfectamente válida.** Cero casos en la dirección
contraria. 🥇 **La causa, medida por bytes y no supuesta: O-RAN SC no publica el texto canónico de
11.357 B, publica el FORMULARIO CORTO de 1.348–1.638 B** («*Unless otherwise specified, all
software contained herein is licensed under the Apache License, Version 2.0*»), **que concede
igual y que el emparejador de plantillas de GitHub no reconoce.**

> **Consecuencia que va en la propuesta: un comprador que filtre «licencia permisiva» por el
> campo de la API DESCARTA LA MITAD DE UN CORPUS PERMISIVO, y se queda sin el `nonrtric` de 1.316
> commits. El filtro no es conservador: es simplemente falso, y su error tiene signo conocido.**

## Añadido pase 48 (2026-12-15) — **el plano del silicio abierto: 3 filas reales, y la razón por la que no son 5**

> ⚠️ **ESTA SECCIÓN TIENE TRES FILAS, NO CINCO, Y ES UNA MEDICIÓN, NO UN DESCUIDO.** El mínimo
> de 5 agentes por pase sólo aplica **cuando existen**. En el plano RISC-V / silicio abierto
> **no existen**: se censó con 6 cajas de `search/repositories` (`verilog LLM agent`,
> `RTL generation LLM`, `EDA agent LLM chip design`, `hardware design agent LLM`,
> `verilog-eval`, `chip design AI agent`), se abrieron **8 candidatos** con
> `git clone --filter=blob:none` y se leyó la licencia **por bytes** de los 8.
> **Resultado: `0 de 8` cumplen a la vez ≥500★ + fichero de licencia + commit en 365 días**
> (denominador 8, unidad repositorios, fracción ciega 0,0 %, regla SUBCONJUNTO, signo
> NEGATIVO, canal `search/repositories` + `git`). **Menos filas reales baten al relleno.**

| Agente / herramienta | Repo | Licencia **leída del fichero, no del badge** | ★ | Commits · *committers* | Último commit | Para qué sirve de verdad |
|---|---|---|---|---|---|---|
| **riscv-dv** — generador de instrucciones aleatorias restringidas para verificar núcleos RISC-V | `github.com/chipsalliance/riscv-dv` | **Apache-2.0** (`LICENSE.txt`, 11.356 B) | 1.392 | 1.157 · 50 | 2026-10-28 | **La pieza de verificación real del plano.** Es lo que se envuelve con un agente, no lo que se sustituye por uno |
| **TuRTLe** — banco de evaluación de LLM para generación de RTL, del Barcelona Supercomputing Center | `github.com/HPAI-BSC/TuRTLe` | **Apache-2.0** (11.357 B / `blob₁₂ 261eeb9e9f8b`, byte-idéntica a la de Hazard3 y Caravel) | 54 | 88 · 4 | 2026-07-22 | **El único agéntico vivo, licenciado y con dueño institucional legible del plano.** Su dueño lidera además DARE (ver `intel/market.md`, EMEA) |
| **VerilogEval** — banco de referencia de generación de Verilog, de NVIDIA Research | `github.com/NVlabs/verilog-eval` | **MIT** (2.257 B) 🔴 **la API de GitHub dice `NOASSERTION`: falso negativo confirmado por bytes** | 505 | 15 · 4 | 🔴 2025-02-07 | Usable **como métrica**, no como base: 15 commits y 22 meses sin tocar |

🔴🔴 **NO IMPORTAR, y se listan explícitamente para que nadie los proponga:**

| Repo | ★ | Por qué no |
|---|---|---|
| `github.com/hkust-zhiyao/RTL-Coder` | 333 | **CERO ficheros de licencia en los 22 que tiene el árbol** (`ls-tree -r` completo), **22 meses sin commit**. Es el proyecto de referencia del campo y **citarlo como «base open source» en una propuesta es un error contractual** |
| `github.com/OSCC-Project/iChipAgent` | 10 | Muerto desde 2025-08-01; y su `LICENSE` (Mulan PSL v2, 10.693 B) **nombra otro proyecto**: «iEDA is licensed under Mulan PSL v2» — licencia vendorizada sin ajustar |
| `github.com/boldaxolotl/booley` | 34 | Apache-2.0 válida (11.294 B, longitud **no canónica**) y commit de hoy, pero **5.119 commits en un solo mes con 5 *committers*** (~170/día sostenidos): **historia generada por máquina** |
| `github.com/RoaLogic/RV12` | 462 | 🔴🔴 **No es software libre.** Aparece en la cabeza del censo «RISC-V» y su `LICENSE.md` (7.162 B / `052025a4705c`) dice `# Non-Commercial License Agreement`. La API lo etiqueta `NOASSERTION` |

🥇 **La frase que hay que llevar a una reunión:** *«En silicio abierto no se compra un agente, se
compra un núcleo. El repositorio más estrellado de la capa de hardware tiene 7.470 estrellas y
commiteó hoy; el más estrellado de la capa agéntica tiene 505, quince commits y lleva veintidós
meses parado. El cociente contra el agéntico vivo más estrellado es 138×.»*

## Pase 49 (2026-12-16) — el plano del colapso de la vida útil del certificado TLS: **la capa del OBLIGADO es permisiva y enorme; la capa del EMISOR es copyleft o no es abierta**

**Plano:** la balota **SC-081** del CA/Browser Forum lleva el máximo de validez del certificado
TLS público de 398 → **200 días (vigente desde 2026-03-15)** → 100 días (2027-03-15) → **47 días
(2029-03-15)**, y el **Chrome Root Program Policy v1.8** exige que **todo perfil de certificado de
servidor de una sub-CA de confianza en Chrome pueda emitirse y renovarse por automatización**.
⇒ **La renovación deja de ser comodidad y pasa a ser requisito de operación.**

🔴 **GRADO DE FUENTE, DECLARADO ANTES DE LA TABLA (obligación de esta KB):** el **calendario
SC-081 es SECUNDARIO** — coincide en ~10 fuentes independientes pero **no se leyó el texto de la
balota**. El **mandato de automatización de Chrome es PRIMARIO** (página de política del propio
programa de raíz); **su fecha de exigibilidad (2027-03-15) es SECUNDARIA.** No se promedia, no se
redondea y no se pone en un contrato sin contrastar.

### Agentes y clientes del plano — **licencia POR BYTES, no por etiqueta de la API**

**Denominador declarado y NO inflado: 12 filas, las 12 con repositorio real, ★ real y licencia
leída por bytes en `raw.githubusercontent.com`.** La columna «canal» dice de dónde sale la
licencia; donde dice `API` es porque los bytes no resolvieron, y se dice.

| Agente / cliente | Repo | Licencia (canal) | ★ | Último push | Qué hace, en una línea |
|---|---|---|---|---|---|
| **Caddy** | [caddyserver/caddy](https://github.com/caddyserver/caddy) | **Apache-2.0** (bytes, 11.358 B = canónico exacto) | 80.160 | 2026-12-02 | Servidor web que obtiene y renueva el certificado **sin que se le pida**: el único de la lista donde el cumplimiento es el estado por defecto |
| **acme.sh** | [acmesh-official/acme.sh](https://github.com/acmesh-official/acme.sh) | 🔴 **GPL-3.0** (bytes, 35.149 B) | **48.052** | 2026-12-14 | Cliente ACME en shell puro, cero dependencias; **la cabeza por ★ del plano y la que una agencia NO puede empotrar** |
| **Certbot** | [certbot/certbot](https://github.com/certbot/certbot) | **Apache-2.0** (bytes, 11.456 B) 🔴 *la API dice `NOASSERTION`* | 33.388 | 2026-12-15 | El cliente de referencia de la EFF/ISRG; plugins por servidor y por DNS |
| **cert-manager** | [cert-manager/cert-manager](https://github.com/cert-manager/cert-manager) | **Apache-2.0** (bytes, 11.357 B) | 14.213 | 2026-12-16 | Controlador de Kubernetes: el **punto único** donde se cambia emisor o perfil sin tocar la aplicación |
| **lego** | [go-acme/lego](https://github.com/go-acme/lego) | **MIT** (bytes, 1.130 B) | 10.099 | 2026-12-16 | Cliente **y biblioteca** ACME en Go con ~150 proveedores DNS; lo que se empotra cuando hay que escribir código propio |
| **step-ca** | [smallstep/certificates](https://github.com/smallstep/certificates) | **Apache-2.0** (bytes, 11.351 B) | 9.154 | 2026-12-16 | CA privada **nativa ACME**: el puente entre PKI interna y el flujo del plano |
| **acme-companion** | [nginx-proxy/acme-companion](https://github.com/nginx-proxy/acme-companion) | **MIT** (bytes, 1.124 B) | 7.734 | 2026-12-16 | Compañero de `nginx-proxy`: certificado automático por contenedor Docker |
| **dehydrated** | [dehydrated-io/dehydrated](https://github.com/dehydrated-io/dehydrated) | **MIT** (bytes, 1.085 B) | 6.267 | **2026-04-30** | Cliente ACME en Bash; ⚠️ **el único de la tabla con push > 7 meses** |
| **win-acme** | [win-acme/win-acme](https://github.com/win-acme/win-acme) | **Apache-2.0** (bytes, 11.345 B) | 5.858 | 2026-11-10 | El cliente de IIS/Windows: **la silla que casi nadie cubre y donde está el legado del cliente** |
| **acme-tiny** | [diafygi/acme-tiny](https://github.com/diafygi/acme-tiny) | **MIT** (bytes, 1.082 B) | 4.767 | 2026-12-16 | ~200 líneas de Python auditables de una sentada: el que se usa cuando el cliente exige leer el código entero |
| **step CLI** | [smallstep/cli](https://github.com/smallstep/cli) | Apache-2.0 (**API**) | 4.390 | 2026-12-16 | Herramienta de línea de órdenes para certificados, JWT y SSH |
| **acme-dns** | [acme-dns/acme-dns](https://github.com/acme-dns/acme-dns) | **MIT** (bytes, 1.076 B) | 2.911 | 2026-12-16 | Servidor DNS mínimo para el reto `dns-01`: **la pieza que desbloquea el comodín sin dar la zona entera** |

### 🥇 El agente que un censo por ★ NO ENCUENTRA NUNCA — y es el mejor arquitecturado del plano

**[`certpilot/certpilot`](https://github.com/certpilot/certpilot) — Apache-2.0 verificada por bytes
(10.720 B), ★1, 0 *forks*, 5.452 KB de Go, creado 2026-08-15, push 2026-12-14.** Nueve
repositorios, **los nueve Apache-2.0**, con una separación que casi ningún proyecto de 0★ tiene:

| Pieza | Repo | ★ | Qué aporta |
|---|---|---|---|
| Núcleo | [certpilot/certpilot](https://github.com/certpilot/certpilot) | 1 | Vigila la CA y el inventario; 5.452 KB de Go |
| Agente de host | [certpilot/certpilot-agent](https://github.com/certpilot/certpilot-agent) | 0 | **Inventaría qué sirve una máquina**, pide el certificado y lo instala donde el servicio lo lee |
| Pasarela ACME | [certpilot/certpilot-gateway-acme](https://github.com/certpilot/certpilot-gateway-acme) | 0 | Contra **cualquier CA RFC 8555** |
| Pasarela Vault | [certpilot/certpilot-gateway-vault](https://github.com/certpilot/certpilot-gateway-vault) | 0 | Contra el motor PKI de Vault |
| Contrato gRPC | [certpilot/certpilot-gateway-sdk](https://github.com/certpilot/certpilot-gateway-sdk) | 0 | El contrato núcleo ↔ CA, que es lo que permite cambiar de emisor sin reescribir |

🔴 **SEGUNDA CONFIRMACIÓN CONSECUTIVA EN ESTA FLOTA DE QUE EL SUELO DE ★ ES UN FILTRO DE MUERTE**
(`healthcare` c44 lo tituló con `rayc0/iddsi-open` a 0★). **Un censo `sort=stars` con suelo ≥2★
descarta las nueve piezas.** Se encontró por **búsqueda semántica de función, no por popularidad**.
⚠️ **Lo que NO se afirma:** que funcione. **No se ejecutó ni una línea** (política, 26.º pase). La
evidencia de que no es sintético es **tamaño + lenguaje + historia** (5.452 KB de Go, creado hace
4 meses, empujado hace 2 días), **no** el detector ★:*fork* de `media` p103, que **no aplica aquí
porque el denominador es 0 *forks*** y se dice en vez de forzarlo.

### 🔴 El brazo agéntico del plano es un BORRADOR SIN UNA SOLA IMPLEMENTACIÓN — brecha declarada con denominador

**APKI (*Agent Public Key Infrastructure*), `draft-sharif-apki-agent-pki`**, propone identidad
X.509 para agentes autónomos: esquema `agent://`, registros de transparencia al modo de
Certificate Transparency, y **revocación en cascada del agente hijo cuando se revoca el padre**.
**Censo: `apki agent pki in:name,description` ⇒ `total_count` = 0 repositorios.** Unidad:
repositorios. Denominador: el índice entero de GitHub. **Cero implementaciones.**
Mientras tanto **smallstep posiciona el certificado de vida corta como sustituto de la clave de
API para agentes y MCP** — es decir, **la convergencia entre este plano y la capa agéntica está
ENUNCIADA por un proveedor y NORMADA por un borrador individual, y no está CONSTRUIDA por nadie.**
📌 **Para una studio esto no es una carencia, es el hueco con la fecha puesta:** el mismo mecanismo
que obliga a renovar cada 47 días es el que hace inviable la clave de API de larga vida del agente.

## Pase 50 (2026-12-17) — el plano del **Pasaporte Digital de Producto**: **la capa agéntica EXISTE, va en la dirección contraria a la esperada, y la trae un PROVEEDOR**

**Plano:** ESPR, Reglamento (UE) 2024/1781 (pasaporte digital de producto) + Reglamento de
Baterías (UE) 2023/1542 (pasaporte de batería, **exigible 18-02-2027**). **Grado de fuente:
SECUNDARIO** — `eur-lex.europa.eu` y `ec.europa.eu` rechazados por el proxy (16.º pase).

🔴 **P6 PREDIJO 0 AGENTES Y FALLA. Hay 6 reales, y el fallo enseña más que el acierto: los
agentes del plano NO LEEN el pasaporte, lo ESCRIBEN.** La dirección que yo esperaba —un agente
que consume el pasaporte de un producto para decidir algo— **sigue sin un solo artefacto**. Lo
que existe es la dirección de INGESTA: sacar datos de una ficha PDF, de un BOM o de una
declaración de proveedor y **fabricar** el pasaporte. **Denominador: 6 de 6 agentes del plano
son de ingesta, 0 de 6 de consumo.**

### Agentes del plano — **licencia POR BYTES, nunca por la etiqueta de la API**

| Agente | Repo | ★ | Licencia (leída por bytes) | Qué hace y por qué está aquí |
|---|---|---|---|---|
| AAS MCP Server | [SAP/aas-mcp-server](https://github.com/SAP/aas-mcp-server) | 10 | **Apache-2.0** (11.357 B → `10.221 B / 0ffddef9e48f`, **ancla exacta**) | **El puente agéntico del plano.** Expone las APIs del Asset Administration Shell como herramientas **MCP**, así que un agente habla con el gemelo digital sin pegamento propio. **Push el 2026-12-17, el día de este pase.** |
| BaSyx PDF-to-AAS | [eclipse-basyx/basyx-pdf-to-aas](https://github.com/eclipse-basyx/basyx-pdf-to-aas) | 16 | **MIT** (1.081 B → `1.077 B / ac29164a76e7`) | Extrae datos técnicos de fichas **PDF con LLM** y los exporta a AAS. El único agente del plano dentro de una fundación. |
| DPP Readiness | [MuhammadAhmadZia/dpp-readiness](https://github.com/MuhammadAhmadZia/dpp-readiness) | 2 | **MIT** (1.093 B → `1.088 B / 09d3258b5622`) | Audita si una tienda está lista para el DPP y el GPSR. Paquete npm. **Push 2026-12-05.** |
| Evidence Reconciliation Agent | [genkidesu7/agentic-star-...-evidence-reconciliation-agent](https://github.com/genkidesu7/agentic-star-manufacturing-digital-product-passport-evidence-reconciliation-agent) | 0 | **MIT** (1.071 B → `1.066 B / 426d4c9051d6`) | Concilia BOM, declaraciones de material de proveedor y datos de ciclo de vida. **★0 y en plano: el suelo de estrellas lo habría matado.** |
| TrustPassport-OS | [YucongDuan/DIKWP-TrustPassport-OS](https://github.com/YucongDuan/DIKWP-TrustPassport-OS) | 2 | **Apache-2.0** (11.357 B → `10.221 B / 0ffddef9e48f`, **ancla exacta**) | Procedencia, atribución y conformidad. **Adyacente, no del plano ESPR** — se marca así y no se vende como DPP. |
| passportAI | [quantitychars/passportAI](https://github.com/quantitychars/passportAI) | 2 | 🔴 **CC-BY-4.0** (18.652 B → `16.838 B / 1f5a529dc958`) | Generador multi-agente de DPP bajo ESPR. **NO IMPORTAR: CC-BY-4.0 es licencia de CONTENIDO, y la propia Creative Commons desaconseja usarla para software.** Sin permiso de patente y sin texto sobre obra derivada de código. |

### 🔴 La fila de NO IMPORTAR, y es la que justifica abrir los bytes

`quantitychars/passportAI` sale **CC-BY-4.0**. No es copyleft ni permisiva: **es una licencia
que no fue escrita para código.** Un cribado por «¿es abierta?» la deja pasar; un cribado por
«¿es una licencia DE SOFTWARE?» la para. **Cuarta clase de licencia en esta KB tras permisiva,
copyleft y no-abierta: LICENCIA DE CONTENIDO APLICADA A CÓDIGO.**

### 🔴 Y un repo que se llama «Open» y no concede nada

[`hadijannat/OpenBatteryPassport`](https://github.com/hadijannat/OpenBatteryPassport):
**404 en los 6 nombres de fichero de licencia.** El nombre dice «Open»; los bytes no dicen nada.

### ⚠️ El censo que trae estos agentes está contaminado CINCO veces, y el #1 es endógeno

`aas agent in:name,description` = **271**, y la cabeza por ★ no es del plano: el primero es
[`sickn33/agentic-awesome-skills`](https://github.com/sickn33/agentic-awesome-skills) con
**51.654★**, un repositorio de *skills* de agente donde «AAS» es otra cosa. `aas` casa además
como **prefijo de nombre de usuario** (`Aas-ee/open-webSearch`, 1.951★), como **expansión de
siglas** (`AASHA` = *anti-abuse-sanitizing-handling-agent*), como **métrica de SQL Server**
(`DBPilot`: AAS = *Average Active Sessions*) y como marca (`AAStation`). **Es la ley de
`travel` p76 otra vez: en una KB de IA el token corto se contamina POR CONSTRUCCIÓN, y el
contaminante más grande es el propio objeto de la KB.**

## Pase 51 (2026-12-17) — el plano de la **custodia de la clave**: **la capa agéntica va en CONSUMO, exactamente al revés que el pase 50, y es minúscula en estrellas salvo una fila**

🔴 **Atribución regional: por AFILIACIÓN ESCRITA EN EL REPO.** `gh api users/{login}` sigue
**DENEGADO** para terceros (12.º pase) ⇒ **ninguna atribución por perfil de dueño**. Donde no
hay afiliación escrita, la fila se publica **SIN REGIÓN** en vez de inventarla.

**Qué se midió.** El plano son los **protocolos de radio domésticos/IoT ordenados por quién
custodia la clave de cifrado** (T1 aire claro · T2 cifrado con la clave del dueño · T3 cifrado
con la clave negada al dueño). La capa agéntica del plano se censó con
`home assistant MCP agent LLM` ⇒ **27 resultados, 13 filas leídas una a una**.

### Agentes del plano — **todos de CONSUMO, ninguno de INGESTA**

| Agente | Repo | Licencia (★ por API) | ★ | Qué hace exactamente |
|---|---|---|---|---|
| ha-mcp | [homeassistant-ai/ha-mcp](https://github.com/homeassistant-ai/ha-mcp) | MIT | 8.472 | Configura y automatiza Home Assistant desde Claude, ChatGPT u otros asistentes |
| aahl/skills | [aahl/skills](https://github.com/aahl/skills) | MIT | 165 | Skills de agente; una de ellas controla Home Assistant |
| ha-nexus-agent | [Fistacho/ha-nexus-agent](https://github.com/Fistacho/ha-nexus-agent) | MIT | 15 | Servidor MCP con 354 herramientas en 32 dominios de HA |
| ha-nexus-mcp | [VictorCV-DAM/ha-nexus-mcp](https://github.com/VictorCV-DAM/ha-nexus-mcp) | MIT | 9 | Cliente MCP agéntico de instalación directa para HA |
| IntelliThings | [embedded-purdue/IntelliThings](https://github.com/embedded-purdue/IntelliThings) | **SIN LICENCIA** | 7 | Nodos ESP32-C6 + HA + un agente LLM que actúa por MCP |
| homeassistant-mcp | [OrellBuehler/homeassistant-mcp](https://github.com/OrellBuehler/homeassistant-mcp) | MIT | 5 | Deja que un agente escriba y **valide** configuración y automatizaciones |
| ha-antigravity-app | [morhimi/ha-antigravity-app](https://github.com/morhimi/ha-antigravity-app) | MIT | 3 | Add-on de HA que hospeda un agente 24/7 |
| ha-smartchain | [dzerik/ha-smartchain](https://github.com/dzerik/ha-smartchain) | MIT | 2 | Agente de conversación multiproveedor para HA |
| ha-automation-api | [aderik/ha-automation-api](https://github.com/aderik/ha-automation-api) | MIT | 2 | Servidor MCP + API REST para que un agente cree automatizaciones |
| MCP-MusicAssistant | [shuricksumy/MCP-MusicAssistant](https://github.com/shuricksumy/MCP-MusicAssistant) | **SIN LICENCIA** | 2 | Servidor MCP para que un LLM controle el audio del hogar |

**10 filas reales, las 10 con URL verificada por `git ls-remote`.** No hay fila de ejemplo ni
cabecera como dato: si hubiera habido tres agentes se habrían escrito tres.

### 🥇 El hallazgo, y es el INVERSO EXACTO del pase 50

El pase 50 midió, en el plano del pasaporte digital de producto, **6 agentes de INGESTA y 0 de
CONSUMO**: nadie leía el pasaporte de un tercero para decidir nada. Aquí, sobre **13 filas
leídas, 13 son de CONSUMO y 0 de INGESTA**. **Ningún agente de este plano ingiere la señal de
radio**; todos se enchufan *por encima* de un hub que ya la decodificó, y hablan con él por MCP.

📌 **Consecuencia para un encargo: la frontera agéntica de este plano NO está en la radio, está
en la API del hub.** Quien quiera un agente que *mire* el aire tiene que escribirlo; quien quiera
uno que *mande* sobre el hogar tiene diez de donde partir, nueve de ellos MIT.

### 🔴 La cota sellada falla, y la dirección acierta

`51-P3` predijo **≤3 agentes** en plano y hay **27 censados / 13 leídos** ⇒ **la cota queda
REFUTADA**. La mitad direccional (consumo, no ingesta) sale **13 de 13**. Se cobra partida y se
declara así, no como acierto.

### ⚠️ La trampa de censo que casi se traga este bloque

La consulta `zigbee OR matter OR zwave LLM agent in:name,description` devolvió **95.555**
resultados cuya cabeza por ★ es `earendil-works/pi` (127.521★), `opendatalab/MinerU` (85.340★) y
`headroomlabs-ai/headroom` (82.221★) — **cero en plano**. 📌 **El `OR` NO distribuye sobre el
calificador que va detrás: la consulta colapsó en un censo genérico de «LLM agent» y habría
compilado los tres agentes más grandes de GitHub como agentes de domótica.** La consulta que sí
mide es la estrecha y temática (`home assistant MCP agent LLM`, 27 resultados).

## Pase 52 (2026-12-17) — el plano de **la patente publicada**: la capa agéntica **NO consume el texto libre, FABRICA la exclusividad** — y es la clase que ningún escalón del pase 51 tenía

**Plano nuevo y virgen** (medido ANTES de sellar el sobre, sobre los 9 ficheros de 51 pases):
`patentsview` 0 · `espacenet` 0 · `standard-essential` 0 · `open invention network` 0 ·
`lot network` 0 · `patent grant` 0 · `patent pledge` 0 · `prior art` 0 · `frand` 1.

El texto de una patente está **publicado por ley, completo, gratuito y en claro** —la publicación
*es* la contraprestación de la exclusividad— y lo que se retiene es **el derecho a practicar la
invención**. No hay clave que custodiar: el obstáculo es **íntegramente jurídico**.

### Agentes del plano — **todos VERIFICADOS con `git ls-remote`, licencia leída en BYTES**

| Agente | Repo | ★ | Licencia (leída en bytes) | Región (afiliación ESCRITA) | Qué hace |
|---|---|---|---|---|---|
| patent-disclosure-skill | [handsomestWei/patent-disclosure-skill](https://github.com/handsomestWei/patent-disclosure-skill) | 14.411 | MIT (1.070 B, sin cláusula de patente) | APAC (CN — texto y CNIPA en el README) | Skill de agente que redacta el **escrito de invención** chino (invención/utilidad/diseño) y asiste la respuesta al examinador |
| paper2patent | [7toCR/paper2patent](https://github.com/7toCR/paper2patent) | 790 | MIT | APAC (CN — README en chino) | Convierte un **paper** en solicitud de patente china: prompts Flash/Pro, generación de figuras y Agent Skills |
| PatentWriterAgent | [ninehills/PatentWriterAgent](https://github.com/ninehills/PatentWriterAgent) | 584 | AGPL-3.0 | APAC (CN) | Agente de redacción de patentes — **AGPL: contamina el servicio, no sólo el binario** |
| patent (prior-art) | [r14dd/patent](https://github.com/r14dd/patent) | 572 | **MIT OR Apache-2.0** (dual: 1.071 B + 11.358 B) | Sin afiliación escrita ⇒ **no atribuida** | Busca **arte previo** para una idea de herramienta de desarrollo: «¿ya se ha enviado esto?» |
| Claude-Patent-Creator | [RobThePCGuy/Claude-Patent-Creator](https://github.com/RobThePCGuy/Claude-Patent-Creator) | 230 | MIT | North America (USPTO/MPEP citados) | Sistema de creación de patentes USPTO con servidor MCP + plugin; RAG híbrido sobre el **MPEP** |
| oh-my-patent | [illusionaireal/oh-my-patent](https://github.com/illusionaireal/oh-my-patent) | 125 | MIT | APAC (CN) | Plugin de patentes para agentes de codificación: idea técnica → escrito de invención |
| patent-literature-search-mcp | [patsnap/patent-literature-search-mcp](https://github.com/patsnap/patent-literature-search-mcp) | 90 | Apache-2.0 (11.357 B / `c71d239df917`, **§3 presente**) | APAC (PatSnap) | MCP de búsqueda en WIPO, EPO, USPTO, CNIPA, JPO y KIPO a la vez |
| patent_mcp_server | [riemannzeta/patent_mcp_server](https://github.com/riemannzeta/patent_mcp_server) | 89 | MIT (1.076 B, sin cláusula de patente) | North America (USPTO) | Servidor MCP sobre los datos del USPTO |
| PatentAgentBench | [patsnap/PatentAgentBench](https://github.com/patsnap/PatentAgentBench) | 81 | MIT (1.064 B) | APAC (PatSnap) | **Banco de pruebas**: 8 tareas profesionales de patentes para agentes LLM, con datasets y rúbricas |
| KR_PATENT_SKILL | [lsj4232/KR_PATENT_SKILL](https://github.com/lsj4232/KR_PATENT_SKILL) | 74 | MIT | APAC (KR — «Korean patent drafting» escrito en el README) | 24 skills componibles para la práctica del **변리사** (agente de patentes coreano), hasta la salida `docx` |
| patentExaminator | [wukun2005-gif/patentExaminator](https://github.com/wukun2005-gif/patentExaminator) | 10 | MIT | APAC (CN) | Asiste el **examen sustantivo**: busca documentos de contraste y redacta la opinión de examen |
| marca-inpi-adv-os | [luissbroggio/marca-inpi-adv-os-marketplace](https://github.com/luissbroggio/marca-inpi-adv-os-marketplace) | 5 | NOASSERTION ⚠️ | **LATAM** (BR — «Direito Marcário, marcas/INPI» en portugués) | Plugin de 37 skills de derecho marcario brasileño ante el **INPI** |
| epo-ops-mcp-server | [JIBSN/epo-ops-mcp-server](https://github.com/JIBSN/epo-ops-mcp-server) | 4 | Apache-2.0 (11.357 B / `c71d239df917`, **§3 presente**) | Sin afiliación escrita ⇒ **no atribuida** | MCP sobre los Open Patent Services del EPO |
| espacenet-cli | [Awakeniing/espacenet-cli](https://github.com/Awakeniing/espacenet-cli) | 3 | Apache-2.0 (11.357 B / `0cff1a8ac2a3`, **§3 presente**) | **APAC** (HKUDS citado en el README, en chino) — **apunta a EMEA** | CLI «agent-first» de Espacenet (EPO): búsqueda, reivindicaciones, familia, estado legal, PDF |
| espacenet-mcp | [jjdejong/espacenet-mcp](https://github.com/jjdejong/espacenet-mcp) | 0 | MIT (1.056 B) | Sin afiliación escrita ⇒ **no atribuida** | Servidor MCP de datos de patentes de Espacenet |

### 🥇🥇 EL HALLAZGO, Y REFUTA MI PROPIA PREDICCIÓN PRINCIPAL: **LA CLASE DOMINANTE NO CONSUME EL TEXTO, FABRICA LA EXCLUSIVIDAD**

`52-P1` selló que ganaría **(L3), el ecosistema del permiso**. Lo que mide el censo es otra cosa,
y **no estaba en ninguna de las tres hipótesis de §365**:

- **La fila 1 absoluta del plano tiene 14.411★ y es un redactor de solicitudes**, no un lector de
  patentes. Con `paper2patent` (790★), `PatentWriterAgent` (584★), `oh-my-patent` (125★),
  `Claude-Patent-Creator` (230★), `china-patent-figure-skill` (103★), `KR_PATENT_SKILL` (74★) y
  `patentExaminator` (10★), **la redacción/adquisición suma ~16.200★** de las 21.549★ del plano
  leído: **el 75 %**.
- **(L3), el ecosistema del permiso, EXISTE y es DIMINUTO**: `twitter/innovators-patent-agreement`
  (931★) y `CeceFat/ukipo-lex` (0★). **Dos repos.**

🥇 **LA LEY, y es la cuarta forma: (L4) EL ECOSISTEMA DE LA ADQUISICIÓN.** Donde el derecho se
retiene **por ley y a cambio de publicar**, el software abierto no pelea la restricción (L1), ni
la ignora (L2), ni se dedica a declararla (L3): **se dedica a ayudar al usuario a OBTENERLA.**
Es la primera clase de la flota que **se pone del lado de la exclusividad** en vez de rodearla.

### 🔴 La trampa de censo de este plano, y esta vez la fabricó mi propio instrumento

`patente in:name` = **1.197**, y la cabeza por estrellas **NO es de patentes**: `QuizPatenteB`
(33★) es un test de **permiso de conducir italiano**, y `patentes-chile`, `patente-chilena-dv`,
`LocalizadorPatentes`, `patentes_cl` y `jquery.patente-chilena` son **matrículas de coche**.
🔴 **`patente` es un homógrafo romance TRIPLE** —patente de invención · permiso de conducir (IT) ·
matrícula (CL/AR)— y es exactamente el fallo que §365 rama (g) dejó anotado con `domotica` (#234).
**Se leyeron las filas; 5 de las 20 se descartaron por LECTURA, no por heurística.**

## Pase 53 (2026-12-19) — el plano de **la delegación**: la capa que prueba EN NOMBRE DE QUIÉN actúa un agente **existe, es permisiva y es 153 veces más pequeña que la capa que la transporta**

**Plano:** cómo un agente autónomo demuestra **en nombre de quién** actúa. A diferencia de los
pases 44–52, aquí **no hay organismo que abra el canal**: ninguna ley obliga hoy a presentar
credencial de delegación. El canal lo abre un **par privado**.

**Censo ejecutado con `gh api search/repositories` (estrellas y SPDX en la misma llamada).**
Las 10 filas siguientes están **verificadas con DOS instrumentos**: `git ls-remote` (alcanzable) y
`repo:` en el índice de búsqueda (**el nombre es VIGENTE** — ver §375, que es la razón por la que
un solo instrumento ya no basta en esta KB).

| Agente / artefacto | Repo | ★ | Licencia | Qué hace en el plano |
|---|---|---|---|---|
| attestix | [VibeTensor/attestix](https://github.com/VibeTensor/attestix) | 608 | Apache-2.0 | Identidad de agente, credenciales firmadas, **autoridad delegada** y evidencia de gobernanza portable; núcleo Python + verificador *offline* |
| agent-passport-system | [agent-passport-system/agent-passport-system](https://github.com/agent-passport-system/agent-passport-system) | 161 | Apache-2.0 | Protocolo abierto + SDK TypeScript: identidad, **delegación con alcance**, aplicación **antes** de la acción y recibos firmados |
| atlas | [Raj-glitch-max/atlas](https://github.com/Raj-glitch-max/atlas) | 135 | Apache-2.0 | Delegación de capacidades con *tokens* **atenuables** atados a identidad de carga SPIFFE, verificables **100 % offline**; Go, SPIRE, gRPC, MCP |
| agentic-identity-broker | [zalando-incubator/agentic-identity-broker](https://github.com/zalando-incubator/agentic-identity-broker) | 85 | MIT | *Broker* de identidad para agentes con **delegación OAuth2 y gestión de consentimiento** |
| cyvisguard | [flankerhqd/cyvisguard](https://github.com/flankerhqd/cyvisguard) | 61 | Apache-2.0 | Guardia de visibilidad; última escritura **2026-07-27** (⚠️ 4,8 meses parado) |
| theauth | [glincker/theauth](https://github.com/glincker/theauth) | 26 | MIT | Auth para agentes **y** humanos: identidad de agente de primera clase, **MCP OAuth 2.1**, delegación, auditoría |
| chancery | [chanceryhq/chancery](https://github.com/chanceryhq/chancery) | 26 | Apache-2.0 | Autoridad delegada; última escritura **2026-07-21** (⚠️ parado) |
| agent-auth | [kanoniv/agent-auth](https://github.com/kanoniv/agent-auth) | 15 | MIT | Identidad **criptográfica** y delegación para agentes |
| agent-governance-vocabulary | [NOSAI-Federation/agent-governance-vocabulary](https://github.com/NOSAI-Federation/agent-governance-vocabulary) | 15 | Apache-2.0 | **Vocabulario neutral + registro de equivalencias**: mapea cómo sistemas independientes nombran identidad, delegación, revocación y recibos, **y registra dónde difieren** |
| aaip-spec | [krisdiallo/aaip-spec](https://github.com/krisdiallo/aaip-spec) | 7 | Apache-2.0 | Especificación de protocolo de identidad de agente: verificación, autorización y delegación |

**Son DIEZ filas reales y se dice que son diez**, no cinco rellenadas: la cabeza entera del plano
cabe en esta tabla. **Suma: 1.139★.** Permisivas **10/10 (100 %)** — Apache-2.0 **6**, MIT **4**.
🔴 **CERO copyleft y CERO `NOASSERTION` en la cabeza.** (El 11.º,
[`DrishtantKaushal/AgentCommons`](https://github.com/DrishtantKaushal/AgentCommons), 9★, **sí** es
`NOASSERTION`, y por eso se cita aquí fuera de tabla y no dentro.)

### 🥇 La asimetría que decide un encargo: 153 a 1

| Capa | Fila 1 por estrellas | ★ |
|---|---|---|
| **TRANSPORTE** (que el agente hable) | [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) | **93.010** |
| **DELEGACIÓN** (en nombre de quién habla) | [`VibeTensor/attestix`](https://github.com/VibeTensor/attestix) | **608** |

**Ratio 0,0065 ⇒ 153×.** Y el contraste con el **sustrato preexistente y NO agéntico** es el que
manda de verdad: [`spiffe/spire`](https://github.com/spiffe/spire) **2.675★** +
[`spiffe/spiffe`](https://github.com/spiffe/spiffe) **1.936★** +
[`spiffe/go-spiffe`](https://github.com/spiffe/go-spiffe) **227★** = **4.838★ Apache-2.0**,
es decir **4,2× toda la capa agéntica de delegación junta (1.139★)**.

📌 **Para el estudio:** la pieza que un cliente cree que le falta (el protocolo del agente) ya está
resuelta y masificada; **la que de verdad le falta —probar la autoridad— tiene 608★ en su mejor
fila y la mitad de sus artefactos lleva meses parado.** Eso no es un hueco de mercado teórico: es
un hueco con repos nombrables y licencia permisiva sobre los que se puede construir hoy.

## Pase 54 (2026-12-19) — el plano del **pago agéntico**: la capa EXISTE, es **11,3 veces mayor que la de delegación del pase 53**, y su repositorio cabecera **cambió de dueño sin cambiar de código**

**Qué se midió.** El pase 53 midió *en nombre de quién* actúa un agente. Este mide **cómo liquida
valor**. Es el **opuesto exacto en el eje del organismo**: allí no había organismo ni obligación;
aquí hay redes de tarjetas, PSD2/PSR, PCI y bancos centrales, y además **alta cerrada** (nadie entra
al riel sin licencia). Es la celda **población obligada GRANDE × ALTA CERRADA** que el pase 80 de
`travel` nominó como la que faltaba de su patrón 91.

🔑 **Todas las filas verificadas con la puerta de DOS INSTRUMENTOS** (`git ls-remote` + índice de
`search/repositories`), **obligación 58**. Veredicto exigido para publicar: `VIGENTE`. **11 de 11
VIGENTE**; los dos `NOMBRE_CADUCADO` que aparecieron se publican aparte, como trampa, **no como fila**.

| Agente / pieza | Repo | Licencia | ★ | Dueño | Qué hace, medido |
|---|---|---|---|---|---|
| x402 | [x402-foundation/x402](https://github.com/x402-foundation/x402) | Apache-2.0 | 6.877 | Organization | Protocolo de pago sobre **HTTP 402**. Cabecera del plano entero. Empujado 2026-12-18 |
| AP2 | [google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2) | Apache-2.0 | 3.305 | Organization | *Intent / Cart / Payment Mandates* como credenciales verificables: la **autorización**, no el transporte |
| ACP | [agentic-commerce-protocol/agentic-commerce-protocol](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) | Apache-2.0 | 1.619 | Organization | Estándar abierto de interacción comprador–comercio. Creado 2025-09-29 |
| A2A × x402 | [google-agentic-commerce/a2a-x402](https://github.com/google-agentic-commerce/a2a-x402) | Apache-2.0 | 574 | Organization | Extensión que mete pago en Agent-to-Agent: **el empalme entre los dos planos**. Empujado 2026-12-14 |
| x402scan | [Merit-Systems/x402scan](https://github.com/Merit-Systems/x402scan) | 🔴 **NOASSERTION** | 409 | Organization | Explorador del ecosistema x402. ⚠️ **SIN FICHERO DE LICENCIA** — ver trampa abajo |
| x402-rs | [x402-rs/x402-rs](https://github.com/x402-rs/x402-rs) | Apache-2.0 | 295 | Organization | Verificar, liquidar y monitorizar pagos 402 **en Rust**: el lado servidor del riel |
| TACP | [forter/trusted-agentic-commerce-protocol](https://github.com/forter/trusted-agentic-commerce-protocol) | MIT | 180 | Organization | Autenticación y cifrado entre agente, comercio y proveedor. 🥇 **Es la CUARTA CLASE** (ver `54-P6`) |
| x402 starter kit | [dabit3/x402-starter-kit](https://github.com/dabit3/x402-starter-kit) | MIT | 180 | **User** | Plantilla de arranque. **Única fila de la cabeza escrita por un individuo** |
| x402-client | [vybenetwork/x402-client](https://github.com/vybenetwork/x402-client) | MIT | 152 | Organization | SDK cliente: USDC por llamada sobre HTTP + crédito prepago por WebSocket |
| Retail ACP | [NVIDIA-AI-Blueprints/Retail-Agentic-Commerce](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce) | Apache-2.0 | 93 | Organization | Implementación de referencia de **ACP + UCP**. Empujado 2026-12-16 |

**Son diez filas reales y se dicen diez.** No hay relleno; la cabeza del plano **no llega a más**.

### Lo que decide un encargo, y no está en la tabla

- 🥇 **Licencias: 9 de 10 permisivas (90 %).** Apache-2.0 **6**, MIT **3**, NOASSERTION **1**.
  **Ejecutado, no predicho** (prohibición vigente desde el pase 53 de `travel`).
- 🥇 **Dueños: 9 `Organization` / 1 `User`.** El contraste importa: el plano de la **delegación**
  (pase 53) y el de `icp-brasil` en `travel` 80 estaban dominados por `User` (**85 %** allí).
  ⇒ 📌 **Donde hay población obligada y alta cerrada, escribe la ORGANIZACIÓN.**
- **Edad del plano:** el repo más viejo es `x402` (**2025-02-21**). **El plano entero tiene 22 meses.**

### ⚠️ Trampas medidas este pase — **ninguna es heredada**

1. 🔴 **`coinbase/x402` está CADUCADO y `git ls-remote` lo da por VIVO.** Devuelve el SHA
   `0e6e8c55d86b4f14234fb6e49a4052074fb93e57` y **no está en el índice**. El nombre vivo es
   `x402-foundation/x402`. **Un curador con un solo instrumento lo publica como repo vigente.**
2. 🔴 **`vendure-ecommerce/vendure` también está CADUCADO.** Segundo caso **en el mismo pase**:
   la patología de §375 **no es rara**, y por eso la obligación 58 no es ceremonia.
3. 🔴 **`Merit-Systems/x402scan` (409★) NO TIENE FICHERO DE LICENCIA.** Comprobados **seis** nombres
   (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE`, `license`): **404 los seis**, sobre
   la rama por defecto `main`. **Control positivo en el mismo camino**: `x402-foundation/x402/LICENSE`
   devuelve **200** y «Apache License Version 2.0» ⇒ **el 404 no es artefacto de la ruta.**
   ⚖️ **Sin fichero de licencia no hay concesión: todos los derechos reservados.** Es la especie de
   `NOASSERTION` **más cara de las tres**, y está a 409★ en la cabeza de un plano de PAGOS.
4. 🪤 **`agentic payment` y `agent payments protocol` devuelven una lista `awesome-` como fila #1
   por estrellas** (`bitrefill/awesome-agentic-payments` 30★ CC0-1.0;
   `tsubasakong/awesome-agent-payments-protocol` 16★ CC0-1.0). **§381 lo vio con `in:readme`; aquí
   pasa con `in:name`** ⇒ en un plano joven, **la lista gana al artefacto en los DOS instrumentos**.

## Pase 55 (2026-12-19) — el plano del **MODELO FIRMADO**: la capa que PRUEBA EL ORIGEN del peso existe, es de FUNDACIÓN y es **16 veces más pequeña que la que hace el ataque imposible por formato**

🔴 **Primero el aviso que ordena la tabla: este plano tiene tres pisos y el dinero NO está en el
que prueba.** Buscando "quién prueba que este fichero de pesos es el que publicó su autor" aparecen
**tres capas distintas que la industria suele confundir en una**, y medidas en estrellas van al revés
de como se cuentan en las presentaciones:

| Piso | Qué hace | Cabeza medida | Consulta que lo produjo |
|---|---|---|---|
| **1. FORMATO** | Elimina la clase de ataque **por construcción** (no ejecuta código al cargar) | **4.086★** `safetensors/safetensors` | `safetensors in:name` = **279** |
| **2. ESCÁNER** | Busca código malicioso **dentro** del artefacto | **817★** `protectai/modelscan` + **439★** `mmaitre314/picklescan` | `modelscan in:name` = **47**, `picklescan in:name` = **3** |
| **3. FIRMA / PROCEDENCIA** | Prueba **QUIÉN** publicó **EXACTAMENTE ESTOS BYTES** | **253★** `sigstore/model-transparency` | `model-transparency in:name` = **35**, `model signing in:name` = **21** |

🥇 **El ratio, con sus dos cifras y sus dos consultas al lado: formato / firma = 4.086 / 253 =
×16,1. Escáner / firma = 1.256 / 285 = ×4,4.** ⇒ **La industria paga dieciséis veces más por hacer
el ataque imposible que por probar el origen**, y eso es una decisión de ingeniería defendible —
pero significa que **el cliente que pide «cadena de custodia del modelo» está comprando el piso más
pequeño de los tres**, y hay que decírselo antes de presupuestar.

### La tabla del plano — 13 filas, TODAS con `NOMBRE_VIGENTE` por la puerta de tres instrumentos

⚠️ **Ninguna fila se publica con un solo instrumento** (obligación 58). Las 13 pasaron
`compose/pase55_estado_del_nombre_gate.py`; **4 nombres más quedaron FUERA y se dicen abajo.**

| Agente / artefacto | Repo | Licencia | ★ | Dueño | Qué hace en el plano |
|---|---|---|---|---|---|
| **safetensors** | [safetensors/safetensors](https://github.com/safetensors/safetensors) | **Apache-2.0** | 4.086 | Organization | El formato que **no ejecuta nada al cargar**. 🔴 **Su nombre cambió: ver abajo.** No firma ni verifica: **suprime la clase de ataque de `pickle`** |
| **ModelScan** | [protectai/modelscan](https://github.com/protectai/modelscan) | **Apache-2.0** | 817 | Organization | Escanea artefactos (pickle, H5, SavedModel) buscando **ejecución de código**. Es el que de verdad corre en los *pipelines* hoy |
| **OWASP AISVS** | [OWASP/AISVS](https://github.com/OWASP/AISVS) | ⚠️ **CC-BY-SA-4.0** | 667 | Organization | La **norma** de verificación de seguridad de IA. Su cap. C03-01 exige atar la firma a la **revisión aprobada** y comprobar que **el firmante estaba autorizado para esa publicación** |
| **picklescan** | [mmaitre314/picklescan](https://github.com/mmaitre314/picklescan) | **MIT** | 439 | User | Detector de `pickle` malicioso. **Es de autor único y pesa 1,7 veces más que toda la capa de firma** |
| **model-transparency** | [sigstore/model-transparency](https://github.com/sigstore/model-transparency) | **Apache-2.0** | 253 | Organization | 🥇 **LA CABEZA REAL DEL PLANO.** Hashea cada fichero del árbol del modelo, firma el manifiesto, y mete el evento en un **log público**. *Keyless* con OIDC, o claves/X.509 |
| **model-provenance-kit** | [cisco-ai-defense/model-provenance-kit](https://github.com/cisco-ai-defense/model-provenance-kit) | **Apache-2.0** | 111 | Organization | Procedencia de modelo del lado **PRIVADO**. Creado 2026-04-14: **es la pieza corporativa más nueva y la 2.ª del plano** |
| **korea-ai-foundation-model-verification** | [serithemage/korea-ai-foundation-model-verification](https://github.com/serithemage/korea-ai-foundation-model-verification) | 🔴 **SIN FICHERO DE LICENCIA** | 49 | User | 🥇 **APAC, y es una CLASE QUE NO ESTABA EN MI LISTA:** comprueba si los **5 modelos fundacionales nacionales** coreanos (Upstage, NAVER, SKT, NC, LG) **son realmente abiertos**. No verifica una firma: **verifica una AFIRMACIÓN DE APERTURA de un programa de Estado** |
| **model-signing-spec (OMS)** | [ossf/model-signing-spec](https://github.com/ossf/model-signing-spec) | **Apache-2.0** | 32 | Organization | La **especificación** OpenSSF Model Signing, **agnóstica de PKI**: claves desnudas, cadenas de certificados o *keyless* Sigstore |
| **modelscan-inspect** | [METR/modelscan-inspect](https://github.com/METR/modelscan-inspect) | 🔴 **SIN FICHERO DE LICENCIA** | 2 | Organization | De un instituto de evaluación. **Sin licencia ⇒ no embarcable** |
| **model-transparency-go** | [sampras343/model-transparency-go](https://github.com/sampras343/model-transparency-go) | **Apache-2.0** | 1 | User | Reimplementación en Go de la librería de Python. **La pieza que hace falta si el *pipeline* no es Python** |
| **model-signing-conformance** | [sampras343/model-signing-conformance](https://github.com/sampras343/model-signing-conformance) | 🔴 **SIN FICHERO DE LICENCIA** | 1 | User | Suite de **conformidad** de la especificación. **Lo que normalmente no existe en un plano joven, aquí existe — y sin licencia** |
| **carabiner-dev/model-signing** | [carabiner-dev/model-signing](https://github.com/carabiner-dev/model-signing) | **Apache-2.0** | 0 | Organization | Push **2026-12-14**: vivo, diminuto |
| **open-component-model/signing-server** | [open-component-model/signing-server](https://github.com/open-component-model/signing-server) | **Apache-2.0** | 0 | Organization | **EMEA**: servidor de firma del Open Component Model. Push **2026-12-18**, 0★ |

**Licencias de las 13: Apache-2.0 ×8 · MIT ×1 · CC-BY-SA-4.0 ×1 · SIN FICHERO ×3.**
⇒ **Permisivas 9/13 = 69,2 %.** 🔴 **Por debajo del 80 % que predije: ver el fallo de `55-P3` en
`intel/trends.md`.**

### 🔴 Las CUATRO filas que NO se publican, y por qué — cada una con su veredicto de puerta

| Nombre | Veredicto | Qué pasó |
|---|---|---|
| `huggingface/safetensors` | **`NOMBRE_CADUCADO`** | 🥇 **El nombre con el que TODO EL MUNDO lo cita ya no es el suyo.** `git ls-remote` lo da **VIVO** (sigue el redirect) pero `repo:` da **HTTP 422**. **Probado, no inferido: su HEAD y el de `safetensors/safetensors` son el MISMO — `8e8e522e58371d7ea7590d51810481b890b6bd62`** |
| `securesign/model-transparency` | **`FORK_NO_INDEXADO`** | ⚠️ **Mi primera puerta lo etiquetó CADUCADO y era MENTIRA.** `repo:` da **total=0**, pero `repo:… fork:true` lo devuelve con **`fork=True`**. Es el *downstream* de Red Hat, **0★**, HEAD `dedbda93…` **distinto** del de sigstore |
| `gmilano/control-inventado-55a` | **`NO_EXISTE`** | Control inventado por mí, muerto por construcción |
| `gmilano/control-inventado-55b` | **`NO_EXISTE`** | Segundo control, idem |

🔵 **Lectura para el estudio.** La capa de firma **ya es adoptable**: `sigstore/model-transparency`
es Apache-2.0, tiene organización detrás y *spec* separada. Lo que **no** está resuelto y hay que
escribir en un encargo es **la política de verificación**: la librería te dice *quién firmó estos
bytes*, y **no** te dice si el firmante estaba autorizado a publicar esa versión — eso lo exige
AISVS C03-01 y **no lo trae ninguna de las 13 filas**. ⇒ **La pieza que se construye es el
verificador de política de publicación**; la que se adopta es la de firma. Receta 128 en
`compose/patterns.md`.

## Pase 56 (2026-12-19) — el plano de la **REVOCACIÓN DE LA AUTORIDAD**: conceder tiene **160 repositorios y 608★ de cabeza**; **retirar tiene 12 y 4★** — y el estándar que lo arreglaría **CADUCÓ sin que ningún grupo de trabajo lo adoptara**

🔴 **Primero el aviso que ordena la tabla: este plano casi no existe, y lo poco que hay no es una
población.** El pase 53 midió **a quién representa** un agente (delegación), el 54 **cómo paga**, el
55 **cómo se prueba el origen de su peso**. **Ninguno midió cómo se le QUITA la autoridad.** Medido
hoy, con cada cifra al lado de su consulta (obligación 59):

| Acto | Consulta exacta | Censo | Cabeza medida | Estrellas del plano |
|---|---|---|---|---|
| **CONCEDER** (pase 53) | `agent delegation in:name` | **160** | **608★** (medida del pase 53) | **1.139★ / 10 filas** |
| **IDENTIFICAR** | `agent identity in:name` | **884** | — | — |
| **RETIRAR** (este pase) | `agent revocation in:name` | **12** | 🔴 **4★** | 🔴 **5★ / 12 filas** |

🥇 **El ratio, con sus dos consultas al lado: cabeza de delegación / cabeza de revocación = 608 / 4 =
×152. Censo de delegación / censo de revocación = 160 / 12 = ×13,3.** ⇒ **La industria escribe trece
veces más código para DAR autoridad que para QUITARLA, y la pieza cabecera de dar vale ciento
cincuenta y dos veces más que la de quitar.** Para un encargo esto se dice en una frase: **el cliente
que pide "agentes con permisos revocables" está comprando una capa que, medida en estrellas, pesa
cinco.**

### 🔴 La advertencia de método que esta tabla obliga a publicar: **12 filas NO son 12 observaciones**

**Concentración de dueño medida sobre las 12 filas:** `rohanarun` **4** · `lifeiliu` **2** · y seis
dueños con **1** cada uno ⇒ **8 dueños distintos para 12 repositorios**. **Un tercio del censo lo
publica un solo dueño**, y lo publica con **nombres sellados por reloj**
(`...-20260825-191441`, `...-20260825-191741`, `...-20260826-004140`, `...-20260914`), patrón propio
de generación automática. **Las dos filas de `lifeiliu` son el artefacto y el suplemento del MISMO
paper (`ictai2026`).** ⇒ 📌 **El censo efectivo no es 12: es ~8, y las filas con contenido
independiente son 3.**

### La tabla del plano — **6 filas reales, y se dicen seis porque son seis**

⚠️ **No se rellena a cinco ni a diez.** De las 12 filas del censo, **4 son autogeneradas por un mismo
dueño**, **2 son material suplementario de un paper** y **1 es un laboratorio vacío**. Lo que queda,
más las dos piezas de credencial verificable que el plano toca, son **seis filas con contenido**.
**Todas pasaron `git ls-remote` = VIVO** (26 de 26 repositorios de este pase, y **2 de 2 controles
inventados MUERTOS**).

| Repo | ★ | Licencia | Dueño | Último push | Qué hace de verdad |
|---|---|---|---|---|---|
| [MHKhan50/agent-revocation-lag-benchmark](https://github.com/MHKhan50/agent-revocation-lag-benchmark) | 4 | 🔴 `NOASSERTION` | User | 2026-12-18 | Banco de pruebas del **retardo** de revocación: la única fila del plano que mide la variable que importa (cuánto tarda en llegar), no la que se suele contar |
| [howdy39/saas-credential-revocation-guide](https://github.com/howdy39/saas-credential-revocation-guide) | 5 | ⚠️ `CC0-1.0` | User | 2026-12-17 | Guía operativa de revocación de credenciales SaaS. **Cabeza por estrellas del plano entero — y es DOCUMENTACIÓN, no código** |
| [leandro-ro/uppr-verifiable-credential-revocation](https://github.com/leandro-ro/uppr-verifiable-credential-revocation) | 2 | ✅ `Apache-2.0` | User | 2026-03-18 | Revocación de credencial verificable con preservación de privacidad (UPPR). Pieza académica, **la más reutilizable del plano en EMEA** |
| [Ales-Analytics/agent-revocation-runtime](https://github.com/Ales-Analytics/agent-revocation-runtime) | 1 | ✅ `Apache-2.0` | Organization | 2026-11-23 | **La única fila firmada por una organización**: runtime de revocación para agentes |
| [tokarev-artem/aws-credential-revocation-measured](https://github.com/tokarev-artem/aws-credential-revocation-measured) | 1 | ✅ `MIT` | User | 2026-11-28 | Revocación de credenciales AWS **con medición** — el nombre declara el método, que es exactamente lo que al plano le falta |
| [ejajmahmud/agent-capability-revocation](https://github.com/ejajmahmud/agent-capability-revocation) | 0 | ✅ `MIT` | User | 2026-11-07 | Revocación por **capacidad** (no por token): el modelo correcto, con cero adopción medida |

### 🔴 Licencias: el porcentaje depende del DENOMINADOR, y por eso se publican los dos (lección `G55-2`)

- **Sobre el censo del plano (12 filas):** MIT **3** · Apache-2.0 **1** · `NOASSERTION` **1** ·
  **sin fichero 7** ⇒ 🔴 **permisivas 4/12 = 33,3 %**.
- **Sobre el substrato que lo implementa de verdad (10 filas, ver `repos/foundations.md`):**
  ✅ **8/10 = 80,0 %** permisivas.
- ⇒ 📌 **El mismo plano da 33 % o 80 % según qué se cuente.** **La cabeza SOBREESTIMA la higiene de
  la cola por un factor de 2,4.** Quien presupueste sobre el 80 % y herede la cola, hereda **siete
  repositorios sin fichero de licencia**.

### ⚠️ `NOASSERTION` otra vez, y esta vez el VERBO dice lo contrario que en `travel` 80

La ley del verbo (`travel` `80-L1`) dice que `NOASSERTION` señala un **fichero no canónico**, no una
concesión recortada, y que hay que **clasificar el verbo**. Aplicada a las dos filas `NOASSERTION` de
hoy da **resultados opuestos**, y es el **tercer caso** de la serie:

- `MHKhan50/agent-revocation-lag-benchmark` — fichero no canónico, **concesión intacta** ⇒ usable.
- 🔴 `hashicorp/vault` (**36.647★**, el líder absoluto del substrato) — `NOASSERTION` porque es
  **BUSL-1.1**, y ahí el verbo **SÍ prohíbe** (uso competitivo en producción hasta la *change date*).
  ⇒ **No es un fichero mal nombrado: es una restricción real y vigente.**

⇒ 📌 **`56-L1`: `NOASSERTION` no tiene signo. Es un puntero a "léelo", y lo leído puede ser una
concesión intacta o una prohibición en vigor. Extiende `80-L1` con su caso negativo.**

## 2026-12-19 — pase 57: **el registro del AI Act — ocho lectores de la ley y UN solo escritor de log**

**6 filas nuevas**, todas con existencia por `git ls-remote` y **licencia leida del FICHERO**
(no del badge ni del campo de la API). Censo del plano y concentracion de dueño en
`agents/trending.md` de hoy.

| Agente | Repo | Licencia | ★ | Push | Que aporta a un encargo |
|---|---|---|---|---|---|
| **aiact-audit-log** | [systima-ai/aiact-audit-log](https://github.com/systima-ai/aiact-audit-log) | **MIT** (1.064 B / 168 pal.) | 9 | 2026-09-28 | 🥇 **La unica pieza del plano que ESCRIBE el registro y le pone PLAZO** (`retention.minimumDays = 180`, *"Article 19 floor"*). Middleware para AI SDK + lector de verificacion + CLI. ⚠️ **Exigibilidad delegada en S3 Object Lock, APAGADO por defecto**; en almacenamiento de fichero lanza `ComplianceConfigError` |
| **mcp-eu-ai-act** | [ark-forge/mcp-eu-ai-act](https://github.com/ark-forge/mcp-eu-ai-act) | **MIT** (1.065 B / 168 pal.) | 12 | 2026-12-08 | Servidor MCP del articulado, **vivo este mes**. Util para que un agente CITE el articulo en vez de parafrasearlo |
| **EU_AI_ACT_MCP** | [SonnyLabs/EU_AI_ACT_MCP](https://github.com/SonnyLabs/EU_AI_ACT_MCP) | **Apache-2.0** (13.575 B) | 35 | 2025-12-17 | El MCP mas estrellado del plano. ⚠️ **Sin push en 12 meses**, justo el año en que el plazo del anexo III se movio: **lo que cita puede estar caduco** |
| **EU-AI-Act-Toolkit** | [artemhobotun/EU-AI-Act-Toolkit](https://github.com/artemhobotun/EU-AI-Act-Toolkit) | **MIT** (1.071 B / 169 pal.) | 20 | 2026-12-02 | Clasificacion de riesgo (anexo III / anexo I) |
| **laravel-ai-act-compliance** | [padosoft/laravel-ai-act-compliance](https://github.com/padosoft/laravel-ai-act-compliance) | **Apache-2.0** (11.357 B) | 6 | 2026-12-13 | **La unica pieza atada a un framework de aplicacion.** Punto de entrada si el cliente ya corre Laravel |
| **skill-auditoria-ley-21719** | [hurricxne/skill-auditoria-ley-21719](https://github.com/hurricxne/skill-auditoria-ley-21719) | **MIT** (1.064 B / 168 pal.) | 1 | 2026-06-19 | 🥇 **LATAM: una SKILL de agente para auditar una ley chilena.** Minuscula, pero es la prueba de que la region escribe herramienta estatutaria propia (ver `intel/market.md`) |

### ⚠️ Lo que este pase RETIRA de la recomendacion

🔴 **[mattermost/mattermost-plugin-legal-hold](https://github.com/mattermost/mattermost-plugin-legal-hold)
NO ES CODIGO ABIERTO y es la cabeza de su clase.** La API dice `NOASSERTION`; el fichero dice
**"The Mattermost Source Available License"** y **"it is forbidden to copy, merge, publish,
distribute, sublicense, and/or sell the Software"**, con produccion condicionada a licencia
Enterprise de pago. **Es el unico repositorio con tracción (7★ de los 57 de `legal-hold in:name`) que
implementa retencion legal, y Globant no puede construir encima.** Se publica como **fila de aviso**,
no como fila recomendada.

⇒ 📌 **`57-L1`: en este plano la cabeza por estrellas y la cabeza por UTILIDAD son piezas distintas y
la primera engaña dos veces** — `awesome-eu-ai-act` (159★) es una **lista CC0 sin software**, y
`mattermost-plugin-legal-hold` (7★) es **software que no se puede usar**. **La unica fila que a la
vez escribe el log y se puede licenciar tiene 9★.**

## Pase 58 (2026-12-19) — **el plano de la portabilidad entre silicios: 6 filas reales, y sólo UNA es un agente**

> Todas las filas de abajo: existencia por `git ls-remote`, estrellas / `pushed_at` / `archived` por
> `search/repositories` con `repo:` (`repos/{owner}/{repo}` está bloqueado en esta sesión), y
> **licencia LEÍDA DEL FICHERO**, con bytes y hash en `compose/pase58_snapshot_portabilidad.json`.
> **6 filas reales, cero filas de ejemplo.** Lo digo con el denominador: busqué agentes de este
> plano y **sólo uno lo es en sentido estricto**; las otras cinco son las piezas que un agente de
> ingeniería tiene que manejar aquí, y se marcan como tales en vez de disfrazarse de agente.

| Pieza | Repo | ★ | Licencia **del fichero** | ¿Agente? | Qué hace / qué NO |
|---|---|---|---|---|---|
| **MOAT** | [AMD-Ecosystem/moat](https://github.com/AMD-Ecosystem/moat) | **65** | **MIT** (1.085 B, `3de7fea91135`) | 🤖 **SÍ** | **Agentes que portan proyectos CUDA a ROCm/HIP, repositorio a repositorio.** Empujado **2026-12-19**. ⚠️ **65★: la pieza más interesante del plano es también la más pequeña** |
| **Triton** | [triton-lang/triton](https://github.com/triton-lang/triton) | **20.782** | **MIT** (1.132 B / 192 pal, dentro de un bloque de comentario C) | ❌ compilador | DSL de *kernels* en Python. 🔴 **NVIDIA le añadió un backend a su IR propietario (CUDA Tile IR)**: el fuente no cambia y el destino deja de ser neutral |
| **ds4** | [antirez/ds4](https://github.com/antirez/ds4) | **24.805** | **MIT** (1.143 B / 180 pal) | ❌ motor | *"local inference engine for Metal, CUDA and ROCm"*: **un fuente, TRES silicios**. Empujado **2026-12-19**. **Es la prueba viva de que la portabilidad se puede** |
| **ZLUDA** | [vosen/ZLUDA](https://github.com/vosen/ZLUDA) | **15.294** | 🔴 **DOBLE: `LICENSE-APACHE` + `LICENSE-MIT`** (el campo de la API nombra sólo Apache-2.0) | ❌ capa de traducción | CUDA sobre GPU no-NVIDIA. 🔴 **AMD lo financió y después su departamento legal pidió retirarlo**; reconstruido desde la base anterior a AMD. **Usable, NO prometible con soporte** |
| **HIP** | [ROCm/hip](https://github.com/ROCm/hip) | **4.440** | **MIT** (1.080 B, `763527a9cab1`) | ❌ runtime | API C++ del segundo fabricante, alineada con CUDA a propósito. Vivo, empujado 2026-12-15 |
| **HIPIFY** | [ROCm/HIPIFY](https://github.com/ROCm/HIPIFY) | **751** | **MIT** (1.080 B, `8108ea4be80c`) — **la API dice `NONE`** | ❌ traductor | La herramienta que traduce CUDA→HIP. 🔴 **`archived=true`: ARCHIVADA.** El marketing de AMD le atribuye *95 % de cobertura de la API CUDA*; **la cobertura es afirmación de fabricante y el repositorio está archivado** |

🔴 **La fila que NO se recomienda, y por qué no es una cuestión de calidad:**
[`ROCm/ROCm`](https://github.com/ROCm/ROCm) —**la URL que cita toda la documentación**— responde
**VIVO** a `git ls-remote` y **no existe**: comparte `HEAD` (`63fd8390…`) con
[`ROCm/legacy-rocm-build`](https://github.com/ROCm/legacy-rocm-build), **6.797★, MIT, ARCHIVADO**.
**Citarla en una propuesta es citar un repositorio renombrado a «legacy» y archivado.**
✅ **Lo vigente, medido hoy:** `ROCm/TheRock` **1.495★ MIT** · `ROCm/aiter` **642★ MIT** ·
`ROCm/rocm-systems` **600★ SIN fichero de licencia** · `ROCm/rocm-libraries` **501★ SIN fichero**.

## Pase 59 (2026-12-19) — **el plano de la reescritura determinista: 6 filas agénticas reales, y la capa agéntica de este plano son PAQUETES DE PROMPT, no ejecutables**

**El plano de hoy es deliberadamente NO agéntico** (la transformación mecánica de código a escala), así
que la pregunta honesta no es «cuántos agentes hay» sino **qué forma tiene lo agéntico cuando el
trabajo ya lo hace una herramienta determinista**. La respuesta medida: **la mayoría de lo que el
censo devuelve como «agente de refactor» es una COLECCIÓN DE INSTRUCCIONES, no un binario.**

| Agente / pieza | Repo | Licencia | ★ | Último push | Qué es REALMENTE |
|---|---|---|---|---|---|
| OpenHands | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | **MIT** | 95.885 | 2026-12-16 | Agente de ingeniería de software de propósito general. 🔴 **El nombre `All-Hands-AI/OpenHands` es un REDIRECCIONAMIENTO** (misma `HEAD` `ef8cc0d4707a`): citarlo en una propuesta es citar un nombre que ya no es el canónico |
| Swift Concurrency Agent Skill | [AvdLee/Swift-Concurrency-Agent-Skill](https://github.com/AvdLee/Swift-Concurrency-Agent-Skill) | **MIT** | 1.744 | 2026-12-14 | **NO es un agente: es una `SKILL.md`.** Migración a concurrencia estricta de Swift 6 escrita como instrucciones. Es la fila agéntica más estrellada del plano y **no ejecuta nada por sí sola** |
| Taller de migración con Copilot agent mode | [microsoft/aitour26-WRK541-real-world-code-migration-with-github-copilot-agent-mode](https://github.com/microsoft/aitour26-WRK541-real-world-code-migration-with-github-copilot-agent-mode) | **MIT** | 538 | 2026-06-22 | **Material de taller de Microsoft**, no producto. Útil como guion de preventa; inútil como dependencia |
| Jules (extensión Gemini CLI) | [gemini-cli-extensions/jules](https://github.com/gemini-cli-extensions/jules) | **Apache-2.0** | 422 | 2026-06-17 | Extensión que delega tareas de código a un agente remoto. **Única fila agéntica Apache-2.0 del plano** |
| Legacy Modernization Agents | [Azure-Samples/Legacy-Modernization-Agents](https://github.com/Azure-Samples/Legacy-Modernization-Agents) | **MIT** | 240 | 2026-12-13 | **Ya estaba en esta KB** (`README.md:81`, receta 22). Se re-mide y se declara como FRONTERA del plano, no como hallazgo nuevo |
| smell-check | [Zhen-Bo/smell-check](https://github.com/Zhen-Bo/smell-check) | **MIT** | 242 | 2026-08-29 | Detector de *code smells* orientado a agente. Detecta; **no reescribe** |

**Seis filas, todas con repo real, licencia real y `git ls-remote` VIVO.** No se rellena hasta diez:
**el plano no tiene diez agentes reales y decirlo es el dato.**

🥇 **EL HALLAZGO DE ESTA TABLA, Y CONTRADICE LA FORMA DE LAS 58 ANTERIORES.** En los planos de
autoridad (53–57) la capa agéntica **consumía** una primitiva cerrada. Aquí **no hay primitiva que
consumir**: la herramienta determinista ya hace el trabajo, y lo agéntico se reduce a **decirle a un
modelo cómo usarla**. ⇒ 📌 **Cuando el trabajo es mecánicamente decidible, la capa agéntica degenera
en DOCUMENTACIÓN EJECUTABLE.** Dos de las seis filas (`Swift-Concurrency-Agent-Skill`, el taller de
Microsoft) **no contienen programa alguno**, y entre las dos suman **2.282★** — más que las otras
cuatro sin contar OpenHands.

⚠️ **Cota honesta sobre el censo agéntico:** `refactoring agent in:name,description` da **1.047** y
`code migration agent in:name,description` da **612**, pero **la cabeza de ambos está dominada por
colecciones de reglas de prompt** (`ciembor/agent-rules-books`, 3.527★, es la primera por estrellas
de la primera consulta y **no tiene nada que ver con refactorizar**). **El censo de este plano por la
palabra «agent» NO MIDE AGENTES.**

## Pase 60 (2026-12-19) — **el plano del OLVIDO EN LOS PESOS: 10 filas reales, CERO bucles de decisión, y la cabeza del censo es una lista de enlaces**

**Pregunta de cliente que define el plano:** *«afinaste un modelo con nuestros datos; un titular ejerce
su derecho de supresión — bórralo de los PESOS, no del dataset, y PRUÉBAME que se fue».*

**Censo, con la consulta literal al lado (obligación 59):** `machine unlearning in:name` → **587**
repositorios · `unlearning in:name` → **1.916** (sin filtrar, obligación 66: el estrecho es el
**30,6 %** del ancho) · `unlearn in:name` → **2.328** · `llm unlearning in:name` → **137** ·
`federated unlearning in:name` → **121** · `membership inference in:name` → **291** (la mitad
verificadora) · `differential privacy in:name` → **1.058** · `right to erasure in:name` → **5**.

### Las 10 filas reales — y **ninguna es un agente**

| Pieza | Repo | Licencia | ★ | `archived` | `pushed_at` | Qué es |
|---|---|---|---|---|---|---|
| OpenUnlearning | [locuslab/open-unlearning](https://github.com/locuslab/open-unlearning) | MIT | **637** | false | **2026-12-13** | Marco de métodos + evaluación de unlearning para LLM. **La única pieza del plano viva esta semana** |
| Privacy Meter | [privacytrustlab/ml_privacy_meter](https://github.com/privacytrustlab/ml_privacy_meter) | MIT | **731** | false | 2025-04-26 | Auditor de fuga por inferencia de pertenencia: **la mitad que PRUEBA**, no la que borra |
| Starting kit NeurIPS'23 | [unlearning-challenge/starting-kit](https://github.com/unlearning-challenge/starting-kit) | Apache-2.0 | **371** | false | **2023-09-02** | Kit del concurso de unlearning. 🔴 **Sin un commit en 3 años y SIN marcar `archived`** |
| SISA | [cleverhans-lab/machine-unlearning](https://github.com/cleverhans-lab/machine-unlearning) | MIT | **203** | false | 2023-09-22 | La implementación de referencia del borrado exacto por particiones |
| LLM Unlearn | [kevinyaobytedance/llm_unlearn](https://github.com/kevinyaobytedance/llm_unlearn) | MIT | **190** | false | 2023-10-20 | Unlearning en LLM. ⚠️ **Copyright de `Bytedance Inc.` dentro de un repo de cuenta PERSONAL** |
| SalUn | [OPTML-Group/Unlearn-Saliency](https://github.com/OPTML-Group/Unlearn-Saliency) | MIT | **153** | false | 2026-02-28 | Unlearning guiado por saliencia de pesos (ICLR'24) |
| Unlearn-Sparse | [OPTML-Group/Unlearn-Sparse](https://github.com/OPTML-Group/Unlearn-Sparse) | MIT | **91** | false | 2026-06-28 | La esparsidad del modelo simplifica el unlearning (NeurIPS'23) |
| Closer look | [sail-sg/closer-look-LLM-unlearning](https://github.com/sail-sg/closer-look-LLM-unlearning) | **NONE** | **51** | false | 2024-12-04 | Crítica empírica de los métodos de unlearning en LLM |
| Unlearn-Simple | [OPTML-Group/Unlearn-Simple](https://github.com/OPTML-Group/Unlearn-Simple) | MIT | **47** | false | 2025-10-03 | Línea base simple contra los métodos complejos |
| TOFU | [locuslab/tofu](https://github.com/locuslab/tofu) | MIT | **30** | false | 2025-02-25 | *Benchmark* de olvido ficticio: el más citado del plano, **30★** |

🔴 **CERO de las diez tiene bucle de decisión.** Son bibliotecas por lotes y *benchmarks*: el plano
**no tiene capa agéntica**, y decirlo con las diez filas delante vale más que inventarle una.

### 🥇 La cabeza del censo pre-declarado **no es software**

`machine unlearning in:name` ordenado por ★ da en los dos primeros puestos
[tamlhp/awesome-machine-unlearning](https://github.com/tamlhp/awesome-machine-unlearning) (**985★**,
MIT, `User`, vivo 2026-12-08) y
[jjbrophy47/machine_unlearning](https://github.com/jjbrophy47/machine_unlearning) (**971★**,
**sin fichero de licencia**, `User`, 2025-08-29): **1.956★ de los 2.478★ del top-10, es decir el
78,9 %, son DOS LISTAS DE ENLACES.** El primer artefacto ejecutable del censo estrecho aparece en el
puesto **3** con **203★**.

### 🔴 Salud del plano, medida sobre los **100 primeros** y no sobre diez

| Métrica | Valor | Lectura |
|---|---|---|
| Sin fichero de licencia | **68 / 100** | Globant **no puede construir sobre dos tercios del plano** |
| Dueño de clase `User` | **91 / 100** | Lo escribe el individuo, no la empresa |
| Sin *push* en más de un año | **65 / 100** | Dos tercios del plano están parados |
| `archived = true` | **0 / 100** | 🔴 **`archived` NO SIRVE aquí: 65 repos parados y ninguno se declara muerto** ⇒ la obligación 71 se paga con `pushed_at`, que es el único campo que discrimina |

## Pase 61 (2026-12-19) — **el plano de la CLASE DE APERTURA DE LOS PESOS: la capa que CLASIFICA son 6 repositorios, uno solo está vivo, y el instrumento que decide la licencia de medio GitHub es un gem de Ruby de 922★**

**La pregunta de cliente:** *«vamos a construir sobre un modelo que todo el mundo llama open source
— dime si legalmente PODEMOS, y enséñame con qué método lo decidiste».*

**Censos del plano (consulta literal al lado de la cifra, obligación 59; medidos 2026-12-19):**
`model card in:name` = **3.106** · `model openness in:name` = **6** · `osaid in:name` = **405** ·
`openrail in:name` = **197** · `spdx in:name` = **708** · `license classifier in:name` = **224** ·
`aibom in:name` = **155** · `open weights in:name` = **92** · `modelcard in:name` = **79**.
**Sin filtrar (obligación 66):** `model card` = **18.439** ⇒ filtrado/sin filtrar = **16,8 %**;
`model openness` = **35.879** ⇒ **0,017 %** — el censo ancho de dos palabras comunes **no mide nada**.

🥇🥇🥇 **EL FACTOR DECLARA/CLASIFICA ES 517,7× Y PARTE LA SERIE DE LA KB.**
`model card in:name` **3.106** / `model openness in:name` **6** = **517,7×** (obligación 63: las dos
cadenas literales van nombradas). **El pase 59 midió 33,2× y el 60 midió 2,02× entre su mitad que
HACE y su mitad que PRUEBA. Éste mide 517,7×** ⇒ 📌 **tres planos, tres órdenes de magnitud
distintos: el hueco entre hacer y probar NO es una constante del beneficiario.**

| Pieza | Repo | Licencia | ★ | `archived` | `pushed_at` | Qué hace, y por qué importa |
|---|---|---|---|---|---|---|
| **Model Openness Tool** | [lfai/model_openness_tool](https://github.com/lfai/model_openness_tool) | **MIT** (1.079 B, 170 palabras) | 72 | `false` | **2026-12-16** | 🥇 **El ÚNICO clasificador vivo del plano.** Evalúa un modelo contra el **MOF** de LF AI & Data (3 clases, 16–17 componentes). PHP. `HEAD` `d86c328fc26e` |
| **licensee** | [licensee/licensee](https://github.com/licensee/licensee) | **MIT** (1.098 B, 174 palabras) | 922 | `false` | **2026-12-14** | 🔑 **El gem de Ruby que PRODUCE el campo `license.spdx_id` de GitHub.** Compara el FICHERO de licencia contra textos conocidos ⇒ **por construcción no puede ver una licencia de pesos que viva en otro fichero.** Es el origen mecánico de 53 pases de `NOASSERTION` en esta KB |
| **ScanCode Toolkit** | [aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit) | **`NOASSERTION`** | 2.703 | `false` | **2026-12-16** | El escáner de licencias más grande del plano **y la plataforma no sabe clasificar la suya**. ⚠️ **Renombrado desde `nexB/scancode-toolkit`: misma `HEAD` `3c4fddd0e14f` (obligación 68/69 — es renombrado, NO homónimo)** |
| **FOSSology** | [fossology/fossology](https://github.com/fossology/fossology) | **GPL-2.0** | 1.069 | `false` | **2026-12-18** | Escáner de cumplimiento de grado industrial. 🔴 **Copyleft: Globant puede OPERARLO, no empotrarlo en un entregable cerrado** |
| **licenseclassifier** | [google/licenseclassifier](https://github.com/google/licenseclassifier) | **Apache-2.0** | 351 | 🔴 **`true`** | 2026-02-18 | Clasificador por similitud de Google. **ARCHIVADO**: el segundo clasificador del plano está muerto |
| **spdx/tools-python** | [spdx/tools-python](https://github.com/spdx/tools-python) | **Apache-2.0** | 263 | `false` | 2026-03-13 | Lee y escribe SPDX, el formato en que se expresa el resultado |
| **cyclonedx-python** | [CycloneDX/cyclonedx-python](https://github.com/CycloneDX/cyclonedx-python) | **Apache-2.0** | 414 | `false` | **2026-12-19** | Genera CycloneDX, el otro formato de inventario; el que soporta **ML-BOM** |
| **OSAID (revisión)** | [samj/osaid](https://github.com/samj/osaid) | **SIN FICHERO DE LICENCIA** | 3 | `false` | 2025-01-19 | **La cabeza por ★ de todo el censo `osaid`**: una revisión de la definición de la OSI, en HTML, parada hace casi dos años |
| **OpenSourceAI-Definition** | [OpenLLM-France/OpenSourceAI-Definition](https://github.com/OpenLLM-France/OpenSourceAI-Definition) | **SIN FICHERO DE LICENCIA** | 4 | `false` | 2023-12-12 | Posición francesa sobre la definición. **EMEA, y es lo único EMEA del plano de la DEFINICIÓN** |
| **OSAID-WIP** | [theopensourceway/OSAID-WIP](https://github.com/theopensourceway/OSAID-WIP) | **CC0-1.0** | 1 | `false` | 2024-10-14 | Trabajo en curso sobre la definición. **CC0 no es licencia de software: para código es inservible como garantía de patente** |
| **Model-Release-Openness** | [zhingoll/Model-Release-Openness](https://github.com/zhingoll/Model-Release-Openness) | **Apache-2.0** | 0 | `false` | 2026-10-23 | Evaluador de apertura de un particular, **0★ y Apache-2.0**: la única pieza del plano con licencia limpia y sin adopción |

**11 filas reales. No hay una duodécima: el censo `model openness in:name` tiene SEIS entradas en
total y aquí van las cuatro que son del plano** (la quinta es un trabajo de econometría sobre la
**apertura comercial de Marruecos** y la sexta un *benchmark* a 0★ parado desde 2025-02-24).

🔴 **LA CAPA AGÉNTICA DE ESTE PLANO ES CERO, Y ES UN CERO MEDIDO.** Ninguna de las 11 filas es un
bucle de decisión: son escáneres, formatos y documentos. **Nadie ha publicado un agente que lea un
modelo y DECIDA si puede usarse comercialmente** — que es exactamente la pregunta que paga el
encargo. **Es el hueco de producto más limpio que esta KB ha medido en varios pases.**

🥇🥇 **LA IRONÍA REFLEXIVA, CON DENOMINADOR:** de las **6** entradas de `model openness in:name`,
**3 no tienen fichero de licencia (50 %)**; del top-10 de `license classifier in:name`,
**8 `NONE` + 1 `NOASSERTION` = 9 de 10 (90 %)**. **El gremio que clasifica licencias es el que peor
publica la suya.**

🔴 **`license classifier in:name` = 224 Y EL TOP-10 ES 10 DE 10 MATRÍCULAS DE COCHE.**
`license-plate-state-classifier`, `LicensePlateClassifier`, `US-license-classifier`, cinco copias de
un *WORKSHOP — License Plate Detection using OpenCV and Haar Cascade Classifier*… **El término que
nombra la mitad verificadora del plano pertenece ENTERO a la visión por computador de matrículas.**
El único de software es `AvishrantsSh/GoLicense-Classifier` (**MIT, 1★, parado desde 2021-08-12**).
⇒ 📌 **No es ruido de dueño (obligación 72 mide 1/100): es ruido SEMÁNTICO puro, y la obligación 72
no lo ve.**

## Pase 62 (2026-12-19) — **el plano de la INSTRUCCIÓN PARA AGENTES: 9 filas reales, CERO de ellas agénticas, y el método que las gobierna tiene 323 palabras y NI UNA de la RFC 2119**

**Pregunta de cliente:** *«vamos a meter agentes de codificación en 400 repositorios de un banco —
¿hay una forma ESTÁNDAR de decirle a cualquier agente cómo se construye y se prueba este repo, o
cada fabricante impone la suya y hay que mantener cuatro ficheros?»*

🔴 **Lo primero que hay que decir de este censo, porque cambia cómo se lee entero: NINGUNA de las
nueve filas es un agente.** Son **validadores deterministas** — *linters*, *parsers*, compiladores y
conversores. **La capa agéntica de este plano es CERO**, y no por inmadurez: es la consecuencia
directa del hallazgo del pase (§459). Donde no hay especificación que cumplir, no hay nada que
*razonar*; sólo queda comprobar que el fichero es coherente consigo mismo, y eso se hace con una
máquina determinista. **Se publica en `agents/top.md` porque es donde la KB guarda la capa
ejecutable del plano, y se declara que la columna «agente» de este plano está VACÍA.**

| Pieza | Repo | ★ | Licencia | `archived` | `pushed_at` | Dueño | Qué hace, medido |
|---|---|---|---|---|---|---|---|
| `rulesync` | [dyoshikawa/rulesync](https://github.com/dyoshikawa/rulesync) | 1.744 | MIT | `false` | 2026-12-19 | `User` | CLI que CONVIERTE entre los ficheros de instrucción de **15 fabricantes distintos** (medidos en su propio README: `kiro`, `roo`, `opencode`, `cline`, `copilot`, `cursor`, `codex`, `claude code`, `agents.md`, `augment`, `qwen`, `junie`, `gemini cli`, `aider`). **Es la pieza que hace converger el plano, y no es de ningún fabricante.** |
| `mda` | [sno-ai/mda](https://github.com/sno-ai/mda) | 618 | Apache-2.0 | `false` | 2026-05-26 | `Organization` | *MDA Open Spec*: superconjunto de Markdown para documentos orientados a agente; **un `.mda` compila a los ficheros de cada fabricante**. Es el intento más formal del plano de tener gramática de verdad. |
| `ratchet` | [itsthecsguy/ratchet](https://github.com/itsthecsguy/ratchet) | 588 | MIT | `false` | 2026-12-19 | `User` | Convierte las barandillas escritas en `CLAUDE.md`, `AGENTS.md` y `SKILL.md` en **comprobaciones deterministas**. *«Typecheck your skills»*. |
| `agnix` | [agent-sh/agnix](https://github.com/agent-sh/agnix) | 524 | Apache-2.0 | `false` | 2026-12-19 | `Organization` | *Linter* **y servidor LSP** para instrucciones de agente. Valida **7 formatos** medidos en su README: `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `GEMINI.md`, `.cursorrules`, `.clinerules`, `copilot-instructions`. **Único del plano que da integración de EDITOR, no sólo CLI.** |
| `lintlang` | [hermes-labs-ai/lintlang](https://github.com/hermes-labs-ai/lintlang) | 157 | Apache-2.0 | `false` | 2026-12-19 | `Organization` | *Linter* de instrucciones de agente, *system prompts* **y definiciones de herramienta MCP** — el único que cruza la frontera hacia MCP. |
| `alint` | [alint-dev/alint](https://github.com/alint-dev/alint) | 140 | MIT | `false` | 2026-12-17 | `Organization` | Cadena de herramientas estilo ESLint sobre el código que generan los agentes. |
| `agentify` | [MonadWorks/agentify](https://github.com/MonadWorks/agentify) | 41 | MIT | `false` | 2026-03-16 | `Organization` | *Agent Interface Compiler*: un comando, y el producto del cliente «habla» a todos los agentes. |
| `agentmd` | [iedayan/agentmd](https://github.com/iedayan/agentmd) | 1 | MIT | `false` | 2026-05-05 | `User` | **CI/CD para `AGENTS.md`: lo parsea, lo valida y lo EJECUTA dentro de GitHub Actions.** La pieza conceptualmente más interesante del plano y la menos adoptada — 1★. |
| `agent-rules-mcp` | [fjlaubscher/agent-rules-mcp](https://github.com/fjlaubscher/agent-rules-mcp) | 0 | MIT | `false` | 2025-08-18 | `User` | Servidor MCP que parsea reglas de Cursor y `AGENTS.md`. **0★ y 16 meses parado.** |

**Las nueve `HEAD` se verificaron con `git ls-remote` (obligaciones 68 y 70), no con `curl -sI`**
— `curl -sI` devuelve `200 Connection Established` del túnel del proxy incluso para un repositorio
inexistente (hallazgo de la pasada 80 de `travel`, **re-ejecutado y reproducido aquí**).
**Control inventado `gmilano/repo-inventado-control-62`: MUERTO**, como debe.

### Lo que este censo le dice a un encargo, en una frase cada cosa

- **La licencia NO es el problema de este plano, y es el primer plano en varios pases del que se
  puede decir eso.** **9 de 9 permisivas: 5 MIT + 4 Apache-2.0, CERO copyleft, CERO
  `NOASSERTION`, CERO sin fichero.** Globant puede construir sobre cualquiera de las nueve.
- **El problema es la MADUREZ y está CUANTIFICADA:** la cabeza tiene 1.744★ y la cola 0★;
  **6 de 9 fueron empujadas en los últimos tres días** (2026-12-17 al 2026-12-19) ⇒ plano
  vivísimo y sin ganador.
- **La pieza que resuelve el problema del cliente es `rulesync`, no el estándar.** El cliente no
  necesita que los fabricantes se pongan de acuerdo; necesita un conversor. **Y el conversor ya
  existe, es MIT y se empujó hoy.**
- 🔴 **Lo que NO hay, y se dice: ningún validador comprueba CONFORMIDAD con una especificación,
  porque no hay especificación.** Todos comprueban coherencia interna. **Un cliente que pida
  «certifíqueme que mi `AGENTS.md` es conforme» está pidiendo algo que no existe** — y eso hay
  que decírselo en la primera reunión, no en la tercera.

## Pase 63 (2026-12-23) — **el plano de la DENSIDAD NORMATIVA: 10 filas reales, y el documento con 41 `MUST` tiene TRES validadores en todo GitHub, el de más estrellas con 8★**

> **Plano:** las herramientas que COMPRUEBAN la conformidad con los métodos que esta KB lleva
> midiendo desde el pase 35. No el artefacto, no la especificación: **el verificador**.
> **Censo propio del 2026-12-23**, existencia por `git ls-remote` **Y** confirmación por
> `search/repositories` (ver la trampa `63-R1`), estrellas y `pushed_at` por `search/repositories`,
> **licencia leída del fichero**, no del badge. **10 filas reales, cero filas de ejemplo.**

| Herramienta | Repo | ★ | Licencia (leída) | Plano que verifica | Lenguaje | Último push | Nota medida |
|---|---|---|---|---|---|---|---|
| editorconfig-checker | https://github.com/editorconfig-checker/editorconfig-checker | 665 | MIT | `.editorconfig` | Go | 2026-12-22 | El verificador más vivo del conjunto. Su documento canónico tiene **2** `MUST`. |
| cffconvert | https://github.com/citation-file-format/cffconvert | 143 | Apache-2.0 | `CITATION.cff` | Python | 2025-10-01 | **Parado 14 meses.** Valida contra el ESQUEMA, no contra prosa normativa: la guía CFF tiene **0** `MUST` en 108 KB. |
| robots-parser | https://github.com/samclarke/robots-parser | 170 | MIT | `robots.txt` (RFC 9309) | JavaScript | 2026-12-20 | Vivo. El parser JS de referencia práctica en Node. |
| reppy | https://github.com/seomoz/reppy | 196 | MIT | `robots.txt` (RFC 9309) | Python | 2024-01-12 | **Parado desde enero de 2024** y sigue siendo el más estrellado en Python. |
| grobotstxt | https://github.com/jimsmart/grobotstxt | 115 | Apache-2.0 | `robots.txt` (RFC 9309) | Go | 2022-03-16 | Port en Go del parser de Google. **Parado 4 años**; úsese leyendo antes. |
| robotstxt (Google) | https://github.com/google/robotstxt | 3482 | Apache-2.0 | `robots.txt` (RFC 9309) | C++ | 2026-04-01 | La implementación de referencia del RFC que Google mismo redactó. |
| j2119 (AWS) | https://github.com/awslabs/j2119 | 11 | Apache-2.0 | **RFC 2119 sobre JSON Schema** | Ruby | 2024-06-15 | **El único validador de aserciones RFC 2119 con dueño corporativo — y lleva parado desde junio de 2024.** |
| j2119 (wmfs) | https://github.com/wmfs/j2119 | 1 | MIT | **RFC 2119 sobre JSON Schema** | JavaScript | 2026-12-21 | **La reimplementación VIVA del anterior, con 1★.** El plano entero depende de un repo de una estrella. |
| cff-validator | https://github.com/dieghernan/cff-validator | 14 | MIT | `CITATION.cff` | R | 2026-11-04 | GitHub Action lista para CI. |
| security-txt (spaze) | https://github.com/spaze/security-txt | 8 | MIT | `security.txt` (RFC 9116) | PHP | 2026-12-05 | **El validador más estrellado del RFC 9116 — y tiene 8★ para un documento con 41 `MUST`.** |

🔴 **LO QUE ESTA TABLA NO TIENE, Y SE DICE EN VEZ DE RELLENARLO: no hay NI UN AGENTE en este plano.**
Las diez filas son verificadores deterministas — parsers, linters, Actions. **Cero agentes, cero
bucles de decisión, cero LLM.** Se buscó (`conformance` = 15.558 repos, `normative` = 1.387,
`rfc2119` = **21**, `normative requirements linter` = **0**) y el tier agéntico de este plano **está
vacío**. Rellenarlo con frameworks genéricos sería inventar cobertura.

⚠️ **TRAMPA DE ESTE CENSO, medida: `editorconfig-checker/editorconfig-checker.python` (56★) lee
`NOASSERTION`** mientras sus hermanos Go/PHP/JS leen `MIT`. **Misma familia, mismo dueño, cuatro
repos, y uno pierde la concesión.** No se incluye como fila usable por eso.

---

## Pase 64 (2026-12-23) — 4 filas nuevas, y una RE-AUDITORÍA de las 1.707 rutas que esta KB ya publicaba

> **Las 4 filas de abajo son las únicas altas del pase, y son 4 porque son 4 las que pasaron los tres
> filtros** (vivo en `ls-remote` con reintento · presente en `search/repositories` · **licencia leída
> del FICHERO**). **Cero filas de ejemplo, cero relleno.** Las 4 búsquedas globales del encargo
> aportaron **exactamente una** de las cuatro; las otras tres salieron de la auditoría y del probe
> regional.

| Agente | Repo | Licencia (leída del fichero) | ★ | `pushed_at` | Región | Qué es |
|---|---|---|---|---|---|---|
| **OpenHands** | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | **MIT** — 1.096 B, título `The MIT License (MIT)`, 1 titular | 96.192 | 2026-12-23 | Global | Agente de codificación autónomo (ex-OpenDevin). **Es la casa ACTUAL de lo que esta KB publicaba como `All-Hands-AI/OpenHands`** |
| **Understand-Anything** | [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | **MIT** — 1.111 B, **DOS líneas de titular** (`Yuxiang Lin` + `Infinite Universe, Inc.`) | 97.478 | 2026-12-23 | Global | Agente multimodal de comprensión de documentos/medios. **Casa actual de `Egonex-AI/Understand-Anything`** |
| **OpenAI Agents SDK (Python)** | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | **MIT** — 1.063 B, 1 titular (`2025 OpenAI`) | 31.515 | 2026-12-23 | Global | SDK de orquestación de agentes con handoffs y guardrails. **La ÚNICA alta que vino de los listicles** |
| **vn-law-check** | [mhfed/vn-law-check](https://github.com/mhfed/vn-law-check) | **MIT** — 1.356 B † | 550 | 2026-12-14 | **APAC** | Verificador de cumplimiento contra normativa vietnamita. **El único sustrato APAC real del pase** |

† 🔴 **`vn-law-check`: el fichero dice `MIT License`; la API dice `NOASSERTION`.** **Segunda
instancia en esta KB del mismo desacuerdo** (la primera, `NousResearch/hermes-agent`, ya documentada).
**Dos de dos veces, el canal que acierta es el FICHERO.**

### 🔬 Descomposición EXACTA de MIT — y por qué `travel 82-L2` queda INCOMPLETA fuera de su muestra

`travel` (pase 82) cerró que *«la constante de MIT es `1.038 B + la línea de copyright»*, sobre cinco
repos. Medido aquí sobre cuatro **de otra industria**, normalizando (quitando las líneas que
contienen «copyright») y hasheando el resto:

| Repo | Total | Cuerpo normalizado | `sha256` del cuerpo | Líneas de titular |
|---|---|---|---|---|
| `openai/openai-agents-python` | 1.063 B | **887 B** | `40f274c27dc2` | 1 |
| `langchain-ai/langgraph` | 1.072 B | **887 B** | `40f274c27dc2` | 1 |
| `KnowifyLab/Understand-Anything` | 1.111 B | **887 B** | `40f274c27dc2` | **2** |
| `crewAIInc/crewAI` | 1.055 B | **874 B** | `87db098c5738` | 1 |

🥇 **Tres de cuatro cuerpos son BYTE-IDÉNTICOS: 887 B, `40f274c27dc2`, 18 líneas.** El cuarto,
`crewAI`, difiere en **exactamente** el título `MIT License` más su línea en blanco (**14 B**): no
lo trae.

🔑 **Y el `+43 B` de `Understand-Anything` se explica al byte: tiene DOS titulares**
(`Copyright (c) 2026 Infinite Universe, Inc.` = 42 caracteres + salto = **43 B**).
⇒ **`travel 82-L2` no es errónea: es INCOMPLETA.** Dice «+ **la** línea de copyright», en singular,
y **la cardinalidad de titulares no es siempre 1**. Su muestra de cinco tenía uno cada uno.

⇒ **`64-L5`: la unidad estable de un fichero MIT es el CUERPO de 887 B (`40f274c27dc2`); todo lo que
va encima es una CABECERA DE CARDINALIDAD VARIABLE** (0-1 línea de título × N ≥ 1 titulares).
**El peso del fichero no identifica la licencia; el hash del cuerpo sí.**

### 🔴 RE-AUDITORÍA DE DOBLE CANAL — ERRATA SOBRE FILAS YA PUBLICADAS

**Censo: los 1.707 slugs distintos de los 8 ficheros canónicos, el 100 % por el canal A.**
Esta KB es **append-only**, y su propio pase 63 fijó el precedente al hallar un defecto de
colocación en un predecesor: *«se deja donde está, porque el historial es append-only, y se
reporta»*. **Se sigue ese precedente: las filas de arriba NO se reescriben; la corrección se publica
aquí abajo, nombrando fila por fila.** ⚠️ **Se declara la tensión: §472 pedía anotar «en la fila»,
y el append-only lo impide. Esta errata es el cumplimiento parcial, y la parte incumplida se nombra.**

**Filas MUERTAS publicadas en este fichero** (verificadas con 3 reintentos secuenciales):

| Fila publicada aquí | Estado real | Canal B | Diagnóstico |
|---|---|---|---|
| `Zalayetha/Carbon-Scout` (ya se publicó como «sin licencia, 0★») | 🔴 **MUERTA** (rc=128) | **422** | repo borrado; **el dueño vive, 7 repos** |
| `mahmudul-islam32/carbon-aware-k8s-scheduler` (publicada como **MIT, 1★**) | 🔴 **MUERTA** (rc=128) | **422** | repo borrado; **el dueño vive, 47 repos** |

**Fila cuya RUTA cambió de casa** (el contenido vive; la URL publicada ya no es la suya):

| Fila publicada aquí | Casa actual | Prueba |
|---|---|---|
| `All-Hands-AI/OpenHands` | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | **HEAD idéntico**, leído en la misma ventana |
| `Egonex-AI/Understand-Anything` | [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | **HEAD idéntico**, leído en la misma ventana |

✅ **DESMENTIDO DE UNA ALARMA PROPIA:** el censo de un disparo marcó muerta la fila
`NousResearch/hermes-agent` (**275.712★, el #3 del vertical**). **Es FALSO: 3/3 vivo con reintento,
`B:total=1`, `pushed_at` hoy.** La fila es correcta y **el fallo era de mi instrumento**.
**Ninguna fila se marca muerta en esta KB con un solo disparo de `ls-remote` paralelo.**


## Pase 65 (2026-12-24) — **el plano de la CEGUERA DE ÍNDICE: 5 filas nuevas con concesión leída en bytes, y el descubrimiento de que 4 de cada 5 «filas rancias» de esta KB estaban VIVAS**

**Cierre de la nominación de §486.** El pase 64 midió 200 de 1.696 slugs y publicó «discordancia A/B =
2,5 %». Este pase pasó el **censo COMPLETO: 1.713 slugs** por el canal B en **23 lotes de 75** (no en
1.713 peticiones: ver `repos/trending.md` de este pase) y después pasó **cada discordante** por el canal A.

| medición | valor | denominador |
|---|---|---|
| slugs publicados por esta KB | **1.713** | — |
| no hallados por canal B | **33** | **1,93 %** de 1.713 |
| **de esos 33, el canal A SIRVE refs** | **27** | **81,82 %** de 33 |
| de esos 33, A no sirve (y pide credencial) | 6 | 18,18 % de 33 |
| archivados (**mismo** denominador, **no se suma**) | **77** | **4,50 %** de 1.713 |

🥇🥇🥇 **La tasa de 2,5 % del pase 64 es REPRODUCIBLE (1,93 % cae dentro del intervalo sellado
1,0 %–4,0 %) y NO ES UNA TASA DE RANCIEDAD.** Cuatro de cada cinco rutas que el canal B no encuentra
**sirven refs ahora mismo, con SHA de `HEAD` leído**. La ranciedad real de esta KB, por ausencia en
ambos canales, es **como mucho 6 / 1.713 = 0,35 %** — y ni siquiera eso se afirma como muerte, porque
`could not read Username` es lo que GitHub responde **igual** para privado y para inexistente.

### Altas de este pase — 5 filas, **todas con la concesión leída del FICHERO por el canal `git`**

| Agente / repo | Estrellas | Concesión (leída en bytes) | `pushed_at` | Para qué sirve |
|---|---|---|---|---|
| [`openclaw/openclaw`](https://github.com/openclaw/openclaw) | 396.699 | **MIT** (`LICENSE` 1.076 B → norma 1.020 B) | 2026-12-24 | Asistente personal agéntico; el proyecto de crecimiento más rápido del año |
| [`deepseek-ai/deepseek-harness`](https://github.com/deepseek-ai/deepseek-harness) | 299.597 | **MIT** (`LICENSE` 1.065 B → norma 1.020 B) | 2026-12-23 | Harness de agentes de DeepSeek; **alta nueva, 0 apariciones previas en esta KB** |
| [`bojieli/ai-agent-book`](https://github.com/bojieli/ai-agent-book) | 62.062 | **Apache-2.0** (`LICENSE` 11.338 B → norma 10.056 B) | 2026-12-16 | Libro de texto ejecutable de agentes, en chino; **0 apariciones previas** |
| [`perplexityai/bumblebee`](https://github.com/perplexityai/bumblebee) | 5.215 | **Apache-2.0** (`LICENSE` 11.357 B → norma 10.056 B) | 2026-12-22 | Escáner de cadena de suministro para **servidores MCP** y dependencias; **0 apariciones previas** |
| [`aiverify-foundation/aiverify`](https://github.com/aiverify-foundation/aiverify) | 118 | **Apache-2.0** | 2026-11-03 | Marco de **testeo de gobernanza de IA** de Singapur; ver el titular de APAC abajo |

🔑 **El ancla MIT de esta KB (pase 39: norma **1.020 B**, `sha256-12 fe2a9817987f`) se reprodujo
EXACTA en CUATRO ficheros crudos distintos de 1.065 a 1.134 B** — 69 B de dispersión en crudo, cero
en norma. **Y se publica también el único fallo:** `OpenHands/OpenHands` da **1.028 B** (+8) y la causa
está medida, no supuesta: **cuatro comillas tipográficas curvas, a 2 bytes UTF-8 de más cada una.**
⇒ **una licencia MIT perfectamente estándar deja de casar con su propia huella porque a alguien el
editor le rizó las comillas.** El recuento de PALABRAS de los dos ficheros es idéntico (15 líneas
operativas); sólo el de BYTES los separa.

### ⚠️ Errata obligatoria de este pase
**`All-Hands-AI/OpenHands` sigue publicado 4 veces en esta KB y es una RUTA TRANSFERIDA**
(la casa actual es `OpenHands/OpenHands`, 96.249★, MIT, `pushed_at` hoy). El canal A **sí** la sirve
—por eso 31 pases no la pillaron— y el canal B **no** la encuentra, que es justo la señal correcta.
**No se reescriben las secciones antiguas (append-only); se nombra aquí para que la siguiente lectura
no la cite.**

### 🔴 Lo que este pase NO afirma
**De las 6 rutas que no sirven en ningún canal NO se afirma muerte.** `PrismorSec/product-sbom-vex`,
`Zalayetha/Carbon-Scout`, `dspl1236/VAG-CP-Docs`, `jakka351/Opium-Den-OEM`, `jsnk07/latamgpt-sv` y
`mahmudul-islam32/carbon-aware-k8s-scheduler` quedan en **INDETERMINADA**, que es un estado del
instrumento y no del mundo.

## Pase 66 (2026-12-24) — **6 filas nuevas, TODAS con nombre canónico verificado por la puerta de alias, y la corrección de la fila que TODOS los listados del mundo publican mal (`All-Hands-AI/OpenHands`)**

**Todas las filas de abajo pasaron `compose/pase66_alias_canonico_gate.py` con clase `CANONICO`** (el índice
las devuelve a sí mismas *y* sirven refs *y* no son alias de nada). **La licencia se leyó en BYTES por el
canal E (`git clone --filter=blob:none --no-checkout` + `git show HEAD:<fichero>`), no por el campo del
índice**, porque este pase volvió a medir que el campo miente por omisión.

| Agente | Repo (nombre CANÓNICO) | ★ | Licencia | Qué hace y por qué está aquí |
|---|---|---|---|---|
| LangChain | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 151.138 | **MIT** | El sustrato de composición más citado; MIT limpio, sin cláusulas añadidas |
| browser-use | [browser-use/browser-use](https://github.com/browser-use/browser-use) | 124.252 | **MIT** | Agente que maneja un navegador real; la pieza que falta cuando el trámite del cliente sólo existe como web |
| OpenHands | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96.256 | **MIT** | Agente de ingeniería de software autoalojable. ⚠️ **Publicado en todos los listados como `All-Hands-AI/OpenHands`, que es un ALIAS** |
| DeerFlow | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 86.755 | **MIT** | Harness de investigación profunda multiagente |
| CrewAI | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 62.208 | **MIT** | Orquestación por roles; el camino corto a un equipo de agentes con responsabilidades separadas |
| goose | [aaif-goose/goose](https://github.com/aaif-goose/goose) | 58.161 | **Apache-2.0** | Agente de escritorio/CLI extensible por MCP. ⚠️ **Era `block/goose`: cambió de DUEÑO, mismo HEAD SHA** |

**Son 6 filas reales y se dice que son 6.** Las estrellas vienen del índice el 2026-12-24; la clase canónica
y el SHA, de la puerta de este pase.

## ⚠️ Trampas del plano del alias — **pase 66**: lo que los listados de terceros publican MAL, medido uno por uno

Este pase cruzó los listados «top open source AI agents 2026» del buscador contra los dos canales. **Cinco
afirmaciones repetidas en varios listados son falsas, y se nombran para que nadie las vuelva a copiar:**

| Lo que dicen los listados | Lo medido en este pase | Consecuencia para un estudio |
|---|---|---|
| «OpenHands → `All-Hands-AI/OpenHands`» | **ALIAS**; canónico `OpenHands/OpenHands`, mismo SHA `8aca120728e0` | un `go get`/submódulo contra la ruta vieja depende de un redirect que el dueño puede retirar |
| «AutoGPT es MIT» | [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) 188.706★, campo **NOASSERTION**; `LICENSE` **8.542 B** empieza «All portions of this repository are under one of two licenses» → **DOBLE LICENCIA** | **no es MIT**: hay que mirar fichero por fichero antes de vendorizar |
| «Dify es Apache-2.0» | [langgenius/dify](https://github.com/langgenius/dify) 163.637★, `LICENSE` **1.801 B**, «# Open Source License» → **licencia propia con condiciones añadidas** | **source-available, no permisiva**: revisar el límite multi-tenant |
| «Huly es Apache-2.0» | [hcengineering/platform](https://github.com/hcengineering/platform) 28.384★, `LICENSE` **14.197 B**, «Eclipse Public License - v 2.0» → **EPL-2.0** | copyleft débil de fichero: compatible, pero NO es Apache |
| «AutoGen de Microsoft» (como pieza viva) | [microsoft/autogen](https://github.com/microsoft/autogen) 62.038★ está **`archived: true`** y su `LICENSE` **18.650 B** dice «Attribution 4.0 International» → **CC-BY-4.0, una licencia de CONTENIDO sobre un repo de SOFTWARE** | 🔴 **doble aviso: archivado Y sin concesión de software legible.** Se cita como evidencia, nunca como base |

🥇 **Y la trampa más cara del plano, porque afecta a todo lo que se construya sobre MCP:**
[modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) (93.141★) aparece como
**NOASSERTION** en el índice, y su `LICENSE` de **12.227 B** dice, literalmente, que **«el proyecto MCP está
en TRANSICIÓN de licencia de MIT a Apache-2.0»**: el código nuevo es Apache-2.0, la documentación CC-BY-4.0,
y **las contribuciones de autores que aún no han dado permiso explícito SIGUEN SIENDO MIT**, sin que se
transmita ningún derecho más allá del de la licencia original de cada contribución.
⇒ **Un repo puede tener DOS licencias a la vez repartidas por AUTOR, no por fichero ni por directorio.** Para
un estudio esto no bloquea nada, pero **obliga a fijar un commit** y a no afirmar «MCP es Apache-2.0» en un
entregable.

⚠️ **`twentyhq/twenty` (62.662★) merece la misma lectura:** su `LICENSE` de 39.965 B dice «mostly licensed
under the AGPLv3», y la palabra **«mostly»** significa que **ciertos ficheros marcados
`/* @license Enterprise */` están bajo licencia COMERCIAL**. **Un grep de esa marca es obligatorio antes de
tocarlo.**
