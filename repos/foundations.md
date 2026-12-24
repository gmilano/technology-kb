---
industry: technology
region: Global
updated: 2026-12-24
---

# 🏗️ Repos fundacionales — Technology

> Bases sobre las cuales construir: inferencia, acceso a modelos, protocolo, memoria, vectores,
> orquestación durable, evaluación/observabilidad, aislamiento/política/identidad, costo,
> contexto y —**nuevo en este pase**— **entrega: qué prueba que lo que el agente escribió es
> seguro de desplegar**. Los agentes se montan arriba. **131 filas, 130 repos distintos**
> (`litellm` aparece dos veces a propósito: una por neutralidad de proveedor, otra por tope de
> gasto). Licencias leídas del archivo, en la rama correcta, **también en los subdirectorios**,
> **también las de los pesos del modelo** y —desde este pase— **resolviendo primero el nombre del
> archivo**, porque `LICENSE` en mayúsculas no siempre existe (ver nota de método del pase 9).
>
> **Lo que agrega el pase 9:** el plano de **entrega** (sección 🚚), con **32 filas nuevas** y el
> dato que lo ordena: el estudio de IOActive de mayo 2026 encuentra que **la categoría de código
> que los modelos escriben peor es la de infraestructura y CI/CD** — Dockerfiles, Terraform,
> pipelines. **El agente escribe peor justamente los archivos que controlan cómo llega todo lo
> demás a producción.** Y, a diferencia de los pases 7 y 8, **este plano no es pasivo**: tiene
> agentes reales, que están en `agents/top.md`.
>
> **Lo que agrega el pase 8:** el plano de **contexto** (sección 📥), con **30 filas nuevas y
> 1 216 377★ combinadas que esta KB nunca había listado** — la ausencia más grande de su historia.
> Incluye la trampa de licencia más difícil de detectar medida hasta ahora: `marker` y `surya` son
> Apache-2.0 **de verdad** en el código y **requieren licencia paga** para los pesos, que son lo
> que efectivamente corre.
>
> **Lo que agrega el pase 7:** el plano de **costo**, con 28 filas nuevas. La tendencia 1 de esta
> KB afirma desde el pase 2 que la competencia se movió al costo, y durante cinco pases no tuvo
> un solo repo detrás. Al medirla aparecieron cuatro repos de **~380 000★ combinadas** que la KB
> nunca había listado, y el encuadre resultó estar mal: **el plano de costo no es FinOps, es
> comprimir antes de enviar el request.**
>
> **Lo que agregó el pase 6** y sigue vigente: **aislamiento, política e identidad de agentes** —
> cómo encerrar al agente, cómo autorizarlo y cómo identificarlo, que es lo que un cliente
> regulado pregunta primero.

## Inferencia y acceso a modelos

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [ollama/ollama](https://github.com/ollama/ollama) | MIT | 187924 | 2026-11-22 | Correr modelos abiertos localmente con un comando. Su propia descripción lista Kimi, GLM, MiniMax y DeepSeek **antes** que gpt-oss: el default local es open-weights no-estadounidense. | Sí — es el piso de todo despliegue con dato sensible |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | Apache-2.0 | 97403 | 2026-11-23 | Servidor de inferencia de alto throughput. Lo que se usa cuando Ollama ya no alcanza. | Sí — la capa de serving de producción |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | **MIT + carve-out** | 63765 | 2026-11-23 | Proxy y SDK unificado sobre ~100 proveedores. **MIT excepto `litellm/enterprise/`**. **Dato nuevo: la API de GitHub ya reporta `NOASSERTION` para este repo** (antes decía MIT) — el carve-out se volvió visible también para los escáneres automáticos del cliente. | Sí — es *la* pieza de neutralidad de proveedor |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | Apache-2.0 (11 357B) | 12250 | 2026-11-23 | Toolkit de **optimización y despliegue de inferencia** (Intel): cuantización y ejecución eficiente en CPU/GPU/NPU. **Agregado en el pase 11** por una razón de región, no de popularidad: es la pieza que hace viable *"nada sale de la máquina"* en **hardware que el cliente ya tiene**, sin comprar GPUs. Proyecto de 2018 — el más viejo y estable de esta tabla | ✅ **Sí** — EMEA soberano y cliente regulado |
| [karpathy/nanochat](https://github.com/karpathy/nanochat) | MIT (1 072B) | 60812 | ⚠️ 2026-09-07 | *"The best ChatGPT that $100 can buy"*: pipeline completo y legible de entrenamiento + inferencia de un LLM chico. **Agregado en el pase 11 como material de capacitación, no como dependencia** — es la referencia que un equipo lee para entender el stack de punta a punta. ⚠️ Sin push desde 2026-09-07 | ⚠️ **Referencia / formación**, no base de producto |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | Apache-2.0 (11 357B) | 69370 | 2026-11-23 | Entrenar un LLM de 64M desde cero en dos horas. **Agregado en el pase 11**: mismo rol formativo que `nanochat` pero **vivo** (push de hoy) y **documentado en chino e inglés** — origen China, **evidencia APAC** y la vía práctica para un equipo que necesita entender fine-tuning antes de vendérselo a un cliente | ⚠️ **Referencia / formación** |

## Protocolo e interoperabilidad

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | **MIT → Apache-2.0 (en transición)** | 92188 | 2026-11-19 | La colección de referencia de MCP servers. El `LICENSE` (12 227B) dice que el código nuevo es Apache-2.0, la documentación CC-BY-4.0, y **las contribuciones sin consentimiento de relicenciamiento siguen bajo MIT**. Es un mosaico, no una licencia única. | Sí — pero auditar por archivo si el cliente exige una sola licencia |
| [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol) | **en transición (ídem)** | 9755 | 2026-11-23 | **La especificación misma**, no los servers. Es donde se lee qué exige la revisión `2026-07-28`: autorización opcional, y si se usa, el server HTTP actúa como **resource server OAuth 2.1** con resource indicators (RFC 8707), descubrimiento de metadata (RFC 9728), validación de issuer (RFC 9207) y step-up authorization. **Dynamic Client Registration quedó deprecada** en favor de Client ID Metadata Documents. Leer el spec, no los blogs: las fuentes secundarias se contradicen sobre si OAuth es obligatorio (no lo es). | Sí — es el contrato, y hay que leerlo |
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | **Apache-2.0** | 26642 | 2026-11-20 | Agent2Agent: comunicación **entre agentes de distintos frameworks**. v1.0 bajo gobernanza de la Linux Foundation (**2026-04-09**), y en **agosto de 2026 pasó a la Agentic AI Foundation**, la misma casa que MCP. >150 organizaciones. **La división es limpia y conviene explicarla así en una propuesta: MCP conecta un agente a herramientas; A2A conecta agentes entre sí.** Caveat medido: el análisis independiente coincide en que su escala en producción es **mucho menor** que la de MCP. | Sí — pero como apuesta de interoperabilidad, no como requisito de hoy |

## 🔒 Aislamiento, política e identidad de agentes — **sección nueva (pase 6)**

> **Por qué existe esta sección.** La evidencia de este ciclo dice que la barrera de producción
> es gobernanza, no capacidad. Y cuando se busca "cómo aislar un agente" la prensa técnica
> devuelve repos de 0★ (ver trampas en `agents/top.md`). Las piezas reales existen, son
> **casi todas Apache-2.0**, y están en cuatro capas distintas que conviene no confundir.

### Capa 1 — Aislamiento de ejecución (dónde corre el código que el agente escribió)

| Repo | Licencia | Stars | Último push | Por qué importa |
|------|----------|-------|-------------|-----------------|
| [e2b-dev/E2B](https://github.com/e2b-dev/E2B) | **Apache-2.0** | 14980 | 2026-11-23 | Sandboxes para ejecutar código generado por agentes, con SDK. El más adoptado del segmento y el de API más madura. |
| [superradcompany/microsandbox](https://github.com/superradcompany/microsandbox) | **Apache-2.0** | 9182 | 2026-11-23 | Sandboxes self-hosted. **El slug canónico es `superradcompany/…`**, no `microsandbox/microsandbox` (ver correcciones de slug en `agents/top.md`). |
| [perplexityai/SPACE](https://github.com/perplexityai/SPACE) | **Apache-2.0** | 2152 | 2026-11-23 | *Sandboxed Platform for Agentic Code Execution.* Cada sandbox es una **microVM Firecracker** con filesystem propio, manejada por API HTTP. **Aislamiento a nivel hipervisor, no de contenedor** — la diferencia material cuando el cliente pregunta "¿y si el agente escapa del container?". Liberado por Perplexity; nuevo y chico, pero es la única pieza del set con ese modelo de aislamiento. |
| [dagger/container-use](https://github.com/dagger/container-use) | **Apache-2.0** | 4105 | 2026-11-14 | Entornos de desarrollo **containerizados por agente**: cada agente trabaja en su propio contenedor y su propia rama. Complemento natural de `stablyai/orca` (que hace lo mismo con git worktrees). |

### Capa 2 — Aislamiento y auditoría del plano de herramientas (MCP)

| Repo | Licencia | Stars | Último push | Por qué importa |
|------|----------|-------|-------------|-----------------|
| [stacklok/toolhive](https://github.com/stacklok/toolhive) | **Apache-2.0** | 2353 | 2026-11-23 | **La pieza que faltaba y que una búsqueda web afirma que no existe.** Corre **cada MCP server en un contenedor aislado**, aplica identidad y política de acceso **por request**, maneja secretos cifrados y aislamiento de red, y cada server arranca con un archivo de permisos mínimo **sin credenciales locales**. Es la diferencia entre "instalamos 30 MCP servers" y "operamos 30 MCP servers". |
| [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) | **Apache-2.0** | 1127 | 2026-11-19 | Escáner estático de MCP servers con respaldo corporativo. **El único del segmento con tracción medible de cuatro cifras.** |
| [invariantlabs-ai/mcp-scan](https://github.com/invariantlabs-ai/mcp-scan) | **Apache-2.0** (leído del archivo) | *excluido de la API* | — | Detecta **drift de configuración** y tool poisoning. Vivo por `ls-remote`; cae en el mismo falso negativo de `search/repositories` que OpenHands y goose. Complementario al de Cisco: uno mira el server, el otro mira el cliente. **La recomendación medible de este ciclo es correr los dos** — la auditoría pública de 2026 concluye que ninguno solo alcanza. |

### Capa 3 — Política y autorización (qué le está permitido hacer)

| Repo | Licencia | Stars | Último push | Por qué importa |
|------|----------|-------|-------------|-----------------|
| [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | **Apache-2.0** | 12508 | 2026-11-23 | El motor de política de facto de la industria (CNCF graduado). Política como código en Rego, **externa al agente**. Si la decisión de "puede o no puede" vive en el prompt, no es auditable; si vive en OPA, lo es. |
| [permitio/opal](https://github.com/permitio/opal) | **Apache-2.0** (rama `master`) | 5527 | 2026-11-16 | Distribuye política y datos a los agentes de OPA **en tiempo real**. Lo que hace viable cambiar una regla sin redeployar el agente. |
| [cedar-policy/cedar](https://github.com/cedar-policy/cedar) | **Apache-2.0** | 1892 | 2026-11-20 | Lenguaje de autorización de AWS, **verificado formalmente**. Más chico que OPA pero con análisis estático de políticas: el argumento correcto cuando el cliente exige demostrar que una política no puede permitir algo. |

### Capa 4 — Identidad del agente (quién es y de parte de quién actúa)

| Repo | Licencia | Stars | Último push | Por qué importa |
|------|----------|-------|-------------|-----------------|
| [thunder-id/thunderid](https://github.com/thunder-id/thunderid) | **Apache-2.0** | 621 | 2026-11-23 | **Proyecto de LF Decentralized Trust** (Linux Foundation). Stack IAM que trata a los **agentes AI como identidades de primera clase con autoridad delegada**, junto a humanos y máquinas; OAuth 2.1, OIDC, verifiable credentials, y guías propias de autorización MCP. **Es chico (621★) y se registra como temprano, no como maduro.** Se lista porque es la única pieza open source medida que ataca el problema y porque tiene gobernanza de fundación. |
| [openbao/openbao](https://github.com/openbao/openbao) | **MPL-2.0** | 9156 | 2026-11-23 | Gestión de secretos, fork OSI de Vault bajo la Linux Foundation. **MPL-2.0, no Apache/MIT**: copyleft débil por archivo, usable en producto comercial sin contaminar el resto, pero **no es permisivo** y conviene decirlo. Es la alternativa cuando el cliente rechaza la licencia BUSL de HashiCorp Vault. |

> **Brecha declarada en esta sección, y es la importante.** No existe un estándar terminado de
> identidad de agentes. Lo medido: la revisión MCP `2026-07-28` resuelve **autenticación** sobre
> OAuth 2.1 (que a su vez **sigue siendo Internet-Draft, no RFC**), pero **no define formato de
> audit trail**; el borrador AIMS (`draft-klrc-aiagent-auth-03`) es individual, **sin adopción de
> working group**; MCP-I y el trabajo de identidad de agentes de DIF son borradores tempranos; y
> NIST anunció su **AI Agent Standards Initiative en febrero de 2026**, que incluye identidad y
> seguridad de agentes pero todavía no produce norma. **Identidad no es autorización**: los
> primitivos disponibles dicen *quién* es el agente, no *qué* puede hacer en cada llamada. Del
> lado propietario, **Microsoft Entra Agent ID llegó a GA en abril de 2026** — es decir, el
> ecosistema cerrado ya tiene producto y el abierto todavía no. **Esa asimetría es una oportunidad
> de arquitectura para Globant y un riesgo de lock-in para el cliente.**

### Capa 5 — **La decisión durante la ejecución** — *sección nueva (pase 11)*

> **Esta capa existe porque el pase 11 corrigió al pase 10.** El pase 10 declaró este hueco vacío
> con la consulta `agent egress firewall stars:>=200` → 1. Con el término ensanchado,
> `agent firewall stars:>=200` devuelve **11**, y `agent runtime policy stars:>=100` devuelve **13**.
> **La categoría existía: nueve de los diez repos verificados fueron creados en 2026.**
>
> **Pero los dos más grandes no son usables, y por licencia, no por calidad** — ver las trampas
> del pase 11 en `agents/top.md`. Lo que queda, y es lo que se lista acá, **arranca en 1 122★.**

| Repo | Licencia (archivo leído) | Stars | Último push | Qué decide, exactamente |
|------|--------------------------|-------|-------------|-------------------------|
| [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) | **Apache-2.0** (11 358B) | 1122 | 2026-11-23 | **El más grande usable de la capa.** *Antivirus y firewall para agentes*: bloquea tools riesgosas, acceso a secretos y prompt injection. **Es el reemplazo vivo y permisivo de `protectai/llm-guard`** (archivado 2026-07-08), que sigue siendo la primera recomendación de todo listado |
| [denoland/clawpatrol](https://github.com/denoland/clawpatrol) | **MIT** (1 066B, © 2026 Deno Land Inc) | 1097 | 2026-11-20 | *"Security firewall for agents"*. **El valor no es el tamaño: es el dueño.** Respaldo de Deno Land Inc — un runtime establecido, no un proyecto personal. Es la diferencia entre proponerlo y no poder proponerlo a un cliente regulado |
| [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | **Apache-2.0** (11 345B) | 1020 | 2026-11-23 | **Egreso.** Firewall de salida con DLP y escaneo de prompt injection, consciente de MCP. Ya listado en el pase 10: **una jaula sin control de egreso aísla el filesystem y deja la red abierta** |
| [provos/ironcurtain](https://github.com/provos/ironcurtain) | **Apache-2.0** (11 342B) | 684 | 2026-11-20 | **El diseño más interesante de la capa:** la política se escribe como **"constituciones" en inglés llano**, no como Rego ni Cedar. **El repo pone un asterisco sobre la palabra *secure* y enlaza la salvedad** — honestidad que conviene citar al cliente, no esconder. Autor: Niels Provos |
| [secureagentics/Adrian](https://github.com/secureagentics/Adrian) | **Apache-2.0** (11 358B) | 598 | 2026-10-21 | Monitorea **y controla** agentes en runtime, atrapando comportamiento malicioso mientras ocurre. De los pocos que dice *controlar* y no sólo *observar* |
| [Justin0504/Aegis](https://github.com/Justin0504/Aegis) | **MIT** (1 066B, limpio — ver "casos limpios") | 524 | 2026-10-31 | **La definición más precisa del plano:** *"Every tool call. Intercepted. Classified. Blocked — before it executes"*. Trae **audit trail criptográfico + aprobaciones human-in-the-loop + kill switch**, los tres juntos. arXiv 2603.12621, cobertura USC Viterbi (ago-2026) |
| [openguardrails/openguardrails](https://github.com/openguardrails/openguardrails) | **Apache-2.0** (11 357B) | 372 | 2026-11-18 | Decide **en la máquina, con reglas locales y sin red**; sólo escala al modelo lo indecidible. Tres ideas que vale copiar aunque no se adopte el repo: **distingue "inseguro" de "es tu decisión"**; **reemplaza secretos por placeholders antes de que el request salga** y le da el valor real al tool sólo tras permitir la llamada; y **una negativa no termina la tarea** (le dice al agente qué sí puede hacer). ⚠️ **Su API de modelo todavía no es pública**: hoy sólo la mitad de reglas locales es desplegable |

> **Cómo se compone esta capa con las anteriores, en una frase:** la capa 1 **contiene**, el escáner
> de artefacto (`SkillSpector`, `agent-scan`, `AI-Infra-Guard`) decide **una vez antes de instalar**,
> `SkillEvaluator` decide **antes del merge**, y esta capa 5 decide **en cada llamada**. Las cuatro
> son necesarias y **ninguna sustituye a otra** — es el punto de la receta 20.
>
> **Brecha que sigue abierta, y ahora con número:** el techo usable de esta capa es **1 122★**
> contra **27 414★** del escáner que decide antes. **24x de asimetría.** Y
> `agent permission policy stars:>=500` devuelve **0** por segundo pase consecutivo: para
> *"¿este agente, de parte de este usuario, puede hacer esta cosa?"* sigue habiendo sólo primitivos
> genéricos (OPA, OpenFGA, Cedar, SPIRE) y **ningún producto agentic.** Tendencia 33.

### Capa transversal — Red-teaming, guardrails y cadena de suministro

| Repo | Licencia | Stars | Último push | Por qué importa |
|------|----------|-------|-------------|-----------------|
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | **MIT** (1052B, sin carve-out) | 27586 | 2026-11-23 | Evaluación **y red-teaming** de prompts y agentes, desde CLI y CI. **El repo permisivo más grande de seguridad de LLM por un factor de ~3.** `LICENSE` leído carácter por carácter: texto MIT completo sin cláusula enterprise. |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | **Apache-2.0** | 39648 | 2026-11-23 | Escaneo de vulnerabilidades de contenedores, IaC y dependencias. Lo que corre **dentro** del pipeline que el agente modifica. |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | **Apache-2.0** | 10139 | 2026-11-18 | Escáner de vulnerabilidades **de LLM**: prompt injection, jailbreak, fuga de datos. El complemento ofensivo de los guardrails. |
| [anchore/syft](https://github.com/anchore/syft) | **Apache-2.0** | 9955 | 2026-11-23 | Generación de SBOM. **Con agentes que agregan dependencias solos, el SBOM dejó de ser trámite y pasó a ser control.** |
| [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | **Apache-2.0** | 7638 | 2026-11-18 | Validadores de entrada/salida de LLM. **Reemplazo vivo de `protectai/llm-guard`, que está archivado** (ver trampas). |
| [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | **Apache-2.0** (`LICENSE.md`, 653B) | 7557 | 2026-11-19 | Guardrails programables por diálogo. **Slug canónico nuevo**: NVIDIA reorganizó NeMo en su propia org; la API reporta `NOASSERTION` y el archivo dice Apache-2.0. |
| [sigstore/cosign](https://github.com/sigstore/cosign) | **Apache-2.0** | 6465 | 2026-11-22 | Firma de artefactos y attestations. **Si un agente construyó el artefacto, la firma es la única prueba de qué entró a producción.** |
| [ossf/scorecard](https://github.com/ossf/scorecard) | **Apache-2.0** | 5861 | 2026-11-23 | Puntúa automáticamente la salud de seguridad de una dependencia open source. **El antídoto directo al modo de falla de este ciclo**: se lo corre sobre cualquier repo que una búsqueda web recomiende, antes de adoptarlo. |

> ⚠️ **Trampa de licencia en esta sección:** [semgrep/semgrep](https://github.com/semgrep/semgrep)
> (17 900★, el SAST más citado para pipelines de agentes) es **LGPL-2.1** — `LICENSE` de 26 525B
> en la rama `master`, encabezado "GNU LESSER GENERAL PUBLIC LICENSE". No es Apache ni MIT.
> Usable como herramienta separada en CI; **no se incorpora a un producto distribuible** sin
> análisis legal. Alternativa permisiva para el mismo lugar del pipeline: Trivy (Apache-2.0).

### 🔬 Pase 10 (2026-11-23) — **la sección se midió, y está torcida**

> El pase 6 abrió esta sección con 4 capas y 12 repos, y cerró declarando la brecha correcta:
> *"identidad no es autorización"*. **El pase 10 midió el tamaño de esa brecha con consultas
> contables, y el resultado es una asimetría que no se veía con 12 repos:**
>
> | Consulta (GitHub `search/repositories`, 2026-11-23) | Total | Lectura |
> |---|---|---|
> | `agent sandbox in:name,description stars:>=500` | **75** | La jaula está **llena**. Cuatro repos sobre 4 500★, **todos Apache-2.0**, y **dos creados en 2026** |
> | `sandbox microvm in:name,description stars:>=300` | **3** | El aislamiento a nivel hipervisor sigue siendo nicho |
> | `agent permission policy in:name,description stars:>=500` | **0** | **Cero.** No existe el repo que decida, por llamada, si *este* agente puede hacer *esta* cosa |
> | `agent egress firewall in:name,description stars:>=200` | **1** | `pipelab-org/pipelock`, 1 020★ — **único** |
> | `mcp security in:name,description stars:>=2000` | **6** | Dos de los seis están **archivados** |
>
> **La forma de la brecha, dicha de una vez:** sobran *jaulas* (dónde corre) y aparecieron
> *escáneres* (qué se instala, y el más grande del plano entero es de NVIDIA con 27 409★).
> **Falta exactamente lo del medio: quién decide, en el momento de la llamada, si este agente
> —actuando de parte de este usuario— puede hacer esta cosa.** Para eso hay primitivos genéricos
> buenos (OPA 12 508★, OpenFGA 6 184★, Cedar 1 892★, SPIRE 2 633★) y **ningún producto agentic**.
> El escáner decide **una vez, antes**; la jaula **no decide nada**; y entre medio no hay nadie.

#### Capa 1 (ampliada) — Aislamiento de ejecución

| Repo | Licencia (leída del archivo) | Stars | Último push | Creado | Por qué importa |
|------|------------------------------|-------|-------------|--------|-----------------|
| [gvisor/gvisor](https://github.com/gvisor/gvisor) | **Apache-2.0** (`master/LICENSE`, 14 110B) | 20093 | 2026-11-23 | 2018-04-26 | El kernel en espacio de usuario que casi todo lo demás usa por debajo. **Corrección de slug: el canónico es `gvisor/gvisor`, no `google/gvisor`** — el viejo sigue resolviendo por redirect y por eso nunca falla un `ls-remote`, pero `search/repositories` sólo devuelve el nuevo. Consistente con su donación a la CNCF. |
| [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | **Apache-2.0** (11 324B) | 17834 | 2026-11-23 | 2025-12-17 | **El sandbox agentic más grande que esta KB nunca había listado.** Runtime de sandbox para agentes, extensible. Push de hoy. |
| [TencentCloud/CubeSandbox](https://github.com/TencentCloud/CubeSandbox) | **Apache-2.0** (`master/LICENSE`, **25 798B compuesto**) | 13414 | 2026-11-23 | 2026-04-10 | Sandbox liviano y concurrente, de Tencent Cloud. **Su archivo de licencia es un *bundle*:** Apache-2.0 del proyecto **más** dos bloques `Open Source Software Licensed under…` (Apache-2.0 y **BSD-2-Clause**) de componentes vendorizados. Por eso la API dice `NOASSERTION`. **Es usable, pero las obligaciones de aviso incluyen los componentes embebidos** — no alcanza con copiar un Apache genérico. |
| [deeplethe/sandstorm](https://github.com/deeplethe/sandstorm) | **Apache-2.0** (11 334B) | 6107 | 2026-11-20 | 2026-05-11 | Sandbox sobre gVisor. Nacido en 2026 y ya en cuatro cifras altas. |
| [kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) | **Apache-2.0** (11 357B) | 4693 | 2026-11-23 | 2025-08-12 | **La pieza con mejor gobernanza del segmento: es un SIG de Kubernetes.** No implementa aislamiento propio: define el objeto y **delega en el `RuntimeClass`** (gVisor o Kata). Es la respuesta correcta cuando el cliente ya opera Kubernetes y no quiere un plano de cómputo nuevo. |
| [earendil-works/gondolin](https://github.com/earendil-works/gondolin) | **Apache-2.0** (10 847B) | 2470 | 2026-11-13 | 2026-02-03 | microVM Linux con control plane en TypeScript. Declarado **experimental por sus propios autores** — se registra como temprano. |
| [BitMiracle-AI/Dormice](https://github.com/BitMiracle-AI/Dormice) | **Apache-2.0** (11 357B) | 1975 | 2026-11-12 | 2026-07-08 | Sandbox de agentes, creado hace 4 meses. |
| [e2b-dev/runtime](https://github.com/e2b-dev/runtime) | **Apache-2.0** (11 347B) | 1870 | 2026-11-23 | 2023-08-10 | **Distinción que esta KB tenía mal implícita:** lo que se autohospeda es *este* repo (1 870★), no `e2b-dev/E2B` (14 980★), que es el **SDK**. Si el cliente exige correr el sandbox adentro, el repo a auditar es éste y su tracción es 8x menor. `e2b-dev/infra` redirige acá. |
| [superhq-ai/shuru](https://github.com/superhq-ai/shuru) | **Apache-2.0** (10 762B) | 902 | 2026-11-15 | 2026-02-17 | microVM **local-first** para macOS y Linux. El caso "la notebook del consultor", no el cluster. |
| [wasmerio/wasmer](https://github.com/wasmerio/wasmer) | **MIT** (1 097B) | 21260 | 2026-11-21 | 2018-10-11 | Runtime WebAssembly de 2018 **reposicionado en 2026 como sandbox de agentes** (su propia descripción ya lo dice). Aislamiento por WASM: arranque de milisegundos, superficie de syscalls mínima, **a cambio de no poder correr cualquier binario**. La opción correcta para herramientas, no para "corré este repo del cliente". |
| [mattpocock/sandcastle](https://github.com/mattpocock/sandcastle) | **MIT** (1 068B) | 9247 | 2026-11-18 | 2026-03-17 | Orquesta agentes de codificación sandboxeados desde TypeScript (`sandcastle.run()`). Capa de *conveniencia* sobre la jaula, no jaula. |

#### Capa 1b (nueva) — Egreso: qué puede *alcanzar* el agente desde adentro de la jaula

| Repo | Licencia | Stars | Último push | Por qué importa |
|------|----------|-------|-------------|-----------------|
| [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | **Apache-2.0** (11 345B) | 1020 | 2026-11-23 | **El único repo de firewall de egreso de agentes con ≥200★ que existe.** Escanea las llamadas mediadas y controla el egreso MCP. Un sandbox sin control de egreso aísla el filesystem y **deja la red abierta**: es la mitad del problema, y la mitad que exfiltra. |
| [monasticacademy/httptap](https://github.com/monasticacademy/httptap) | **MIT** (1 102B, texto MIT sin título) | 4183 | **2026-06-15** | Intercepta y muestra el HTTP/HTTPS que hace un proceso, sin root. La forma barata de contestar *"¿a dónde llamó el agente?"*. ⚠️ **Sin push hace 5 meses** — se lista como herramienta de diagnóstico, no como dependencia de producto. |

#### Capa 2 (ampliada) — Plano de herramientas (MCP)

| Repo | Licencia | Stars | Último push | Por qué importa |
|------|----------|-------|-------------|-----------------|
| [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | **Apache-2.0** (11 357B) | 4876 | 2026-11-23 | Gateway + **registry** + proxy delante de MCP, A2A y REST/gRPC. **Duplica la tracción de ToolHive (2 353★) y tiene respaldo de IBM.** Donde ToolHive aísla cada server, éste centraliza el catálogo: se complementan, no compiten. |

#### Capa 3 (ampliada) — Política y autorización

| Repo | Licencia | Stars | Último push | Por qué importa |
|------|----------|-------|-------------|-----------------|
| [openfga/openfga](https://github.com/openfga/openfga) | **Apache-2.0** (10 176B) | 6184 | 2026-11-23 | Autorización **relacional** (ReBAC, estilo Zanzibar), CNCF. **Es el motor que ToolHive ya usa para chequear cada tool call**, así que entra en esta KB por una ruta medida y no por lista. Responde "¿este usuario puede ver este objeto?", que es la pregunta que OPA contesta peor. |
| [cerbos/cerbos](https://github.com/cerbos/cerbos) | **Apache-2.0** (11 357B, **sin directorio `ee/`** — verificado, 404) | 4668 | 2026-11-23 | Autorización desacoplada por servicio. **Open-core limpio:** el repo es Apache-2.0 entero y lo pago es Cerbos Hub, un servicio aparte. A diferencia de LiteLLM o Langfuse, **no hay carve-out adentro del árbol** — y esa es la razón por la que se lista. |

#### Capa 4 (ampliada) — Identidad del agente

| Repo | Licencia | Stars | Último push | Por qué importa |
|------|----------|-------|-------------|-----------------|
| [casdoor/casdoor](https://github.com/casdoor/casdoor) | **Apache-2.0** (`master`, 11 357B) | 14931 | 2026-11-23 | IAM que **se redefinió como "agent-first"**: su propia descripción dice IAM + gateway MCP/agente. Con 14 931★ es **24x `thunder-id/thunderid` (621★)**, la pieza que el pase 6 listaba como única de esta capa. Nacido en 2020 como IAM clásico (Casbin), lo que significa **madurez de IAM real**, no un proyecto de 2026 que descubrió OAuth. |
| [spiffe/spire](https://github.com/spiffe/spire) | **Apache-2.0** (11 358B) | 2633 | 2026-11-23 | Implementación de referencia de SPIFFE, **CNCF graduado**, y el primitivo que todos los borradores IETF de identidad de agentes dan por supuesto. **Dato incómodo y deliberadamente registrado: 2 633★** — el estándar de identidad de workload tiene *menos* estrellas que varios harnesses de juguete de este mismo vertical. La capa que la regulación va a exigir es la que menos tracción social tiene. |
| [MetapriseAI/OrgKernel](https://github.com/MetapriseAI/OrgKernel) | **Apache-2.0** (10 759B) | 2671 | **2026-07-06** | Identidad criptográfica de agente (Ed25519) + audit trail. Ataca exactamente la brecha declarada en el pase 6 (*"MCP no define formato de audit trail"*). ⚠️ **Sin push hace 4,5 meses** — se registra como evidencia de que alguien intentó, no como pieza desplegable. |

#### Capa 5 (NUEVA en el pase 10) — Qué se instala: escaneo y registro del artefacto

> Esta capa **no existía en el pase 6** y hoy contiene el repo más grande de todo el plano.
> El vector cambió: ya no es sólo "el agente ejecuta código peligroso", es **"el agente instala
> una skill o un MCP server que alguien escribió"**. La cadena de suministro se corrió del
> paquete npm a la *skill*.

| Repo | Licencia | Stars | Último push | Creado | Por qué importa |
|------|----------|-------|-------------|--------|-----------------|
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | **Apache-2.0** (10 782B) | **27409** | 2026-11-22 | 2026-03-21 | **El repo más grande de este plano entero, por casi 2x sobre el segundo.** Escáner de *skills* de agentes: vulnerabilidades, patrones maliciosos. De NVIDIA, igual que `garak` — la misma org tiene hoy el escáner del modelo **y** el escáner de la skill. |
| [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit) | **MIT** (1 074B) | 6598 | 2026-11-23 | 2026-03-02 | **El único repo medido que junta las tres cosas de esta sección en un paquete: política, identidad zero-trust y sandboxing de ejecución.** Y es **MIT**, no Apache — inusual en Microsoft para algo de gobernanza. Es el contrapeso abierto más cercano a Entra Agent ID (propietario, GA abril 2026), aunque es *toolkit*, no servicio. |
| [iflytek/skillhub](https://github.com/iflytek/skillhub) | **Apache-2.0** (11 346B) | 5478 | 2026-11-23 | 2026-03-11 | Registry de skills **self-hosted para empresa**: publicar, versionar, auditar. El lado "catálogo interno" de la misma capa. Origen chino (iFlytek) — relevante para la tendencia de que la novedad ya no sale sólo de EE.UU. |
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | **Apache-2.0** (11 347B) | 3276 | 2026-11-23 | 2025-04-07 | Escáner de agentes, MCP servers y skills, de un vendor de AppSec establecido. Complementa a SkillSpector del mismo modo que mcp-scan complementa a mcp-scanner: **conviene correr los dos**. |

#### ⚠️ Trampas nuevas del pase 10 — las cuatro de licencia, más dos cadáveres

| Repo | Lo que parece | Lo que es realmente (verificado hoy) |
|------|---------------|--------------------------------------|
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | **34 419★**, el repo más grande que devuelve `agent sandbox`, descrito como *"free, local plugin"* | **Elastic License 2.0** (`LICENSE`, 3 840B). **No es open source.** Prohíbe ofrecerlo como servicio gestionado a terceros y prohíbe mover, cambiar, deshabilitar o **circunvalar la license key**. La API lo reporta `NOASSERTION`, así que ningún badge avisa. **Para Globant: no es base de oferta gestionada.** |
| [netbirdio/netbird](https://github.com/netbirdio/netbird) | 31 231★, red zero-trust que conecta "personas, máquinas y agentes AI", citada como BSD | **BSD-3-Clause *excepto* `management/`, `signal/`, `relay/` y `combined/`, que son AGPL-3.0.** Lo dice la **primera línea** del `LICENSE` (1 788B). Y `management/` **es el control plane** — es decir, la parte copyleft es justo la que hay que desplegar. Mismo modo de falla que LiteLLM y Langfuse, pero al revés: acá el carve-out es la pieza central, no un extra. |
| [sandbox-quantum/switch](https://github.com/sandbox-quantum/switch) | 4 696★, aparece primero en `agent sandbox orchestrator`, la org se llama *sandbox*-quantum | **No es un sandbox.** Es un producto de "AI teammates" para Slack/Teams/Discord, de **SandboxAQ** (SB Technology Inc.). Licencia real: **Apache-2.0** (12 714B, apéndice completado, © 2026 SandboxAQ) — la API dice `NOASSERTION`. **Trampa de nombre de org, no de licencia.** |
| [anthropics/skills](https://github.com/anthropics/skills) | **199 381★**, nombrado en el digest de GitHub Trending del 11–18 de noviembre 2026 (**+4 847** en la semana) | **No tiene archivo de licencia.** `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` y `NOTICE` dan **404 los cinco**; el campo de la API es `null`. Vivo por `ls-remote`. **Sin licencia explícita no hay permiso de uso, modificación ni redistribución** — por más que esté en trending y sea de un proveedor conocido. Se usa como referencia de lectura, **no se copia a un entregable de cliente**. |
| [abshkbh/arrakis](https://github.com/abshkbh/arrakis) | 897★, sandbox self-hosted "totalmente customizable", sale en todo listado de microVM | **AGPL-3.0** (34 523B) **y sin push desde 2025-06-02 — 17 meses.** Copyleft fuerte y abandonado: las dos razones, no una. |
| [mcp-router/mcp-router](https://github.com/mcp-router/mcp-router) | 2 126★, router de MCP, aparece en `mcp security` | **ARCHIVADO.** El propio repo declara fin de desarrollo, soporte y updates de seguridad el **2026-09-18**, y su `LICENSE.md` (4 081B) aplica términos distintos según el archivo. **Dos de los seis resultados de `mcp security stars:>=2000` están archivados** — incluido [abhi1693/openclaw-mission-control](https://github.com/abhi1693/openclaw-mission-control) (4 098★, MIT, archivado 2026-08-06). |

> **Corrección de una fuente secundaria (no de esta KB).** Un listado de CRMs open source de 2026
> afirma que `twentyhq/twenty` es **BSL-1.1**. Se leyó el archivo hoy: 39 965B, primera línea
> *"This project is mostly licensed under the GNU Affero General Public License v3.0"*. **El valor
> AGPL-3.0 que esta KB ya publicaba es el correcto y la fuente secundaria está equivocada.**
> Se deja registrado porque el error circula.
>
> **Conteo de método del pase 10 — la API volvió a sub-declarar, 4 de 4.** `CubeSandbox`,
> `context-mode`, `netbird` y `switch` dieron `NOASSERTION` en `search/repositories` y **los
> cuatro tienen archivo de licencia real y legible** (uno compuesto, uno ELv2, uno con carve-out
> AGPL, uno Apache con apéndice). **Sobre-declaraciones: cero.** Es el mismo sesgo que registró
> el ciclo de travel, y confirma la regla de esta KB: **la licencia se lee del archivo, siempre.**

## Memoria y recuperación

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | Apache-2.0 | 69371 | 2026-11-23 | Capa de memoria de largo plazo para agentes. | Sí — resuelve como librería lo que `claude-mem` resuelve a nivel harness |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | MIT | 52987 | 2026-11-20 | Framework de ingesta e indexado para RAG. | Sí |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy) | MIT | 39194 | 2026-11-21 | Programar y *optimizar* prompts en vez de escribirlos. | Sí — donde el prompt deja de ser texto y pasa a ser código compilable |
| [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 | 35675 | 2026-11-23 | Base vectorial en Rust, self-hosted. | Sí — la opción permisiva del segmento |

## Datos y backend de aplicación

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [supabase/supabase](https://github.com/supabase/supabase) | Apache-2.0 | 115376 | 2026-11-23 | Postgres gestionado + auth + storage + realtime, self-hostable. | Sí — el backend por defecto de un PoC que después escala |
| [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 | 41292 | 2026-11-23 | Constructor de herramientas internas. La UI de operador que todo agente necesita para human-in-the-loop. | Sí — la consola de supervisión sin escribir frontend |

## Orquestación durable

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [temporalio/temporal](https://github.com/temporalio/temporal) | MIT | 24568 | 2026-11-23 | Workflows durables con reintentos y estado persistente. **La pieza que convierte "un agente que a veces falla" en un proceso de negocio auditable.** | Sí — imprescindible en cualquier agente de larga duración |
| [backstage/backstage](https://github.com/backstage/backstage) | Apache-2.0 | 34904 | 2026-11-23 | Portal de developers (CNCF, origen Spotify). El catálogo de servicios y dueños. | Sí — es el **grafo de contexto organizacional** que un agente necesita para saber a quién afecta un cambio |

## Evaluación y observabilidad de agentes

> Categoría poblada y mayoritariamente Apache-2.0, **sin ganador**: siete opciones viables y dos
> de las más citadas que no son open source (ver trampas en `agents/top.md`).

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | **MIT Expat + carve-out `ee/`** | 37751 | 2026-11-23 | Tracing y evals de LLM, self-hostable. El `LICENSE` lleva copyright de **ClickHouse, Inc.** — el proyecto cambió de manos. **Igual que litellm, la API ya reporta `NOASSERTION`.** | Sí, con el carve-out presente |
| [mlflow/mlflow](https://github.com/mlflow/mlflow) | Apache-2.0 | 28940 | 2026-11-23 | Ciclo de vida de ML, LLM y agentes con gobernanza de la Linux Foundation. **La opción institucionalmente más segura.** | Sí |
| [comet-ml/opik](https://github.com/comet-ml/opik) | Apache-2.0 | 23489 | 2026-11-23 | Tracing de agentes, evals online y optimización. | Sí |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | Apache-2.0 | 19604 | 2026-11-23 | Evals estilo pytest: agentes, RAG, multi-turn y safety desde una librería. Corre local. | Sí — el camino más corto a "tenemos tests del agente" |
| [evidentlyai/evidently](https://github.com/evidentlyai/evidently) | Apache-2.0 | 8078 | **2026-09-29** | Evaluación y monitoreo de LLM, RAG, agentes y modelos clásicos. **Casi 2 meses sin push** — el único de esta sección que se está quedando quieto. | Sí, con la salvedad |
| [traceloop/openllmetry](https://github.com/traceloop/openllmetry) | Apache-2.0 | 7550 | 2026-11-23 | Instrumentación **OpenTelemetry-nativa**. La opción correcta si el cliente ya tiene stack OTel. | Sí — se enchufa al observability existente en vez de reemplazarlo |
| [openlit/openlit](https://github.com/openlit/openlit) | Apache-2.0 | 3099 | 2026-11-23 | Alternativa OTel más chica, con foco en costo y trazas. | Sí, como complemento |
| [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | **Apache-2.0** (11 362B) | 7622 | 2026-11-23 | Plataforma full-stack de **AI red teaming**: Agent Scan, Skills Scan y escaneo MCP en un producto. **Agregado en el pase 11.** Creado 2024-12-25 — el más maduro del plano de seguridad de agentes. Tencent: **evidencia APAC**, y Apache-2.0 sin carve-out | ✅ **Sí** — el más maduro del plano |
| [google/agents-cli](https://github.com/google/agents-cli) | **Apache-2.0** (11 357B) | 6397 | 2026-11-17 | CLI + skills para **crear, evaluar y desplegar** skills de agentes, de Google. **Agregado en el pase 11** por el verbo del medio: es tooling de *eval-driven development*, el método que Gartner proyecta del <20% al 70% de los equipos (2026→2028) | ✅ **Sí** |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | **Apache-2.0** (11 431B = canónico + línea de copyright NVIDIA; cuerpo verificado) | 4448 | 2026-11-23 | **La compuerta de calidad antes del merge.** 500+ reglas estáticas **sin API key de LLM**, plantillas de CI reutilizables y —lo que lo separa de un linter— **mide el efecto de una skill comparando corridas con y sin ella**. arXiv 2608.20614. **Agregado en el pase 11** | ✅ **Sí** — compuerta en CI |
| [future-agi/future-agi](https://github.com/future-agi/future-agi) | **Apache-2.0** (11 308B) | 2289 | 2026-11-23 | Plataforma end-to-end para evaluar, observar y mejorar apps de LLM y agentes. **Agregada en el pase 11**: Apache-2.0 sin carve-out, o sea **la alternativa ofrecible como servicio gestionado** frente a Arize Phoenix (Elastic License 2.0) | ✅ **Sí**, ofrecible gestionada |

## 💸 Costo: reducir tokens, enrutar, cachear y atribuir — **sección nueva (pase 7)**

> **Por qué existe esta sección.** La tendencia 1 de esta KB dice desde el pase 2 que *"la
> competencia se movió de la capacidad al costo"*. Durante cinco pases esa tendencia no tuvo
> **un solo repo detrás**: se sostenía en cuatro agentes que mencionaban costo de pasada. Este
> pase mide el plano y el resultado obliga a corregir el encuadre: **el plano de costo no es
> FinOps, es compresión antes de enviar el request**, y es una de las categorías más grandes
> del vertical por estrellas — **~380 000★ combinadas en cuatro repos que esta KB nunca listó.**
>
> Las búsquedas de `llm cost budget` devolvían 2 resultados. Las búsquedas cortas
> (`ai gateway`, `llm proxy`, `semantic cache`, `finops`) devolvieron el plano completo.
> **Se confirma otra vez la regla de acortar la consulta, y se confirma su mitad nueva: hay que
> leer los resultados, no el total.**

### Capa 1 — Reducción de tokens en el borde (antes de que el request salga de la máquina)

La capa con más tracción y la que la KB no tenía. Las cuatro son permisivas y las cuatro
comprimen **localmente**: ninguna manda el contenido a un tercero para comprimirlo.

| Repo | Licencia (archivo) | Stars | Creado | Último push | Mecanismo | Ahorro declarado (auto-reportado) |
|------|--------------------|-------|--------|-------------|-----------|-----------------------------------|
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | **Apache-2.0** (202 líneas, sin modificar) + marca registrada sobre nombre y logo | **122344** | 2026-04-04 | 2026-11-23 | Skill + proxy local. Cuatro piezas separables: *say less* (estilo de respuesta), *read less* (comprime logs/JSON/CSV/YAML/salida de tests), *auto* (elige modelo), *blocks* (reusa scripts). Instala por `npx skills add`; plugin de Claude Code y extensión de Gemini CLI | **33.2% menos tokens de entrada** por sesión completa (6 tareas sintéticas, 18 pares, 18/18 respuestas correctas). Por archivo: YAML 99.1%, CSV 98.9%, tests 98.9%, logs 98.5%, JSON 98.5%. **HTML empeora 9.9%** |
| [rtk-ai/rtk](https://github.com/rtk-ai/rtk) | ⚠️ **Apache-2.0 + BUSL-1.1 según el directorio** — ver trampa abajo | **87570** | 2026-01-22 | 2026-11-23 | Binario Rust sin dependencias. Un hook reescribe `git status` → `rtk git status` y filtra la salida antes de que la lea el agente. Si el filtro falla devuelve la salida cruda y preserva el exit code. 100+ comandos, 18 herramientas | **60–90%** en comandos de dev comunes. Demo: `cargo test` 94.2%, `ls` 82.3%. **El README dice explícitamente que cortar 90% de la salida NO corta 90% del costo total** |
| [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | **Apache-2.0** (190 líneas, sin modificar) | **80631** | 2026-01-07 | 2026-11-23 | Router de contenido → compresor por tipo: SmartCrusher (JSON), CodeCompressor (AST de código), Kompress-v2 (texto). `CacheAligner` marca contenido volátil que rompería el prefijo de KV-cache del proveedor. **Tres modos: librería, proxy (`--port 8787`, sin cambios de código) y server MCP** | **20%** en coding agents (escenarios: 21% búsqueda de código, 57% debug de incidentes SRE, 42% exploración de codebase, 30% triage de issues); **60–95% en JSON** |
| [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) | **MIT** (copyright a nombre personal, no de la org) | **89783** | 2026-02-13 | 2026-11-23 | Gateway local (`localhost:20128/v1`), un endpoint → muchos proveedores. Fallback por cuota en cuatro niveles (Subscription → API Key → Cheap → Free) con circuit breakers y 22 estrategias de ruteo. **Compone RTK + Caveman ("compresión apilada")** | **15–95%**, ~89% promedio. El README dice 394 proveedores y 1 491 modelos; el *About* dice 375 y 1 400+: **las dos cifras del mismo repo no coinciden** |

**Lo que separa a headroom de las otras tres: publica evals de calidad, no sólo de ahorro.**
GSM8K 0.870 con y sin compresión; TruthfulQA 0.530 → 0.560 (dentro del intervalo de confianza);
SQuAD v2 97% con 19% de compresión; BFCL 97% con 32%. Las otras tres reportan ahorro y
—salvo el 18/18 de caveman— no reportan el efecto en la tarea. **Para una propuesta, el ahorro
sin eval de calidad no es un dato defendible: es una hipótesis.**

**Tres advertencias que hay que leer antes de prometer el ahorro:**

1. **El ahorro de "say less" puede ser cero según cómo factura el proveedor.** Las reglas de
   caveman cuestan ~1 160 tokens de entrada; si el cliente paga por request y no por token
   (caso GitHub Copilot), respuestas más cortas **no bajan la factura**.
2. **rtk cuenta tokens como bytes/4.** El propio repo lo dice: los porcentajes son confiables,
   los absolutos son aproximados. No sirve para facturar; sirve para decidir.
3. **caveman manda telemetría anonimizada por defecto** (`caveman telemetry off` o
   `DO_NOT_TRACK=1`). En rtk la telemetría está **apagada** por defecto. En un engagement con
   datos de cliente esa diferencia se revisa **antes** de instalar, no después.

### ⚠️ Trampa nueva del pase: la licencia escondida en el subdirectorio (rtk)

**Modo de trampa que esta KB no había visto, y que rompe la regla vigente.** La regla era
*"leé la licencia del archivo, no del badge"*. En `rtk-ai/rtk` **el badge dice Apache-2.0, el
archivo `LICENSE` de la raíz dice Apache-2.0 — y ambos sub-declaran**, porque la restricción
vive en otros dos archivos de licencia dentro de subdirectorios:

| Descarga | Licencia | Contiene |
|----------|----------|----------|
| `rtk-<target>` (la que instala el script por defecto) | **Apache-2.0 + BUSL-1.1** | Hook core, todos los filtros **y el pipeline engine** |
| `rtk-oss-<target>` | **Apache-2.0 solamente** | Hook core y todos los filtros. **Sin engine** |
| `rtk-proxy-<target>` | **BUSL-1.1** | El daemon proxy. Nunca se bundlea con los otros dos |

`engine/LICENSE` y `proxy/LICENSE` son **Business Source License 1.1** (texto de MariaDB),
Licensor *RTK AI Labs*, **Change Date 2030-09-09**, Change License Apache-2.0. El
*Additional Use Grant* **permite uso en producción sin cargo**, incluido como componente del
binario `rtk` y del daemon `rtk-proxy`. Lo que **no** cubre es *"ofrecer el Licensed Work, o un
derivado, a terceros como producto o servicio pago u hospedado"*.

**Lectura directa para Globant, sin rodeos:** ese carve-out apunta exactamente al modelo de
negocio de una consultora. Usar `rtk` **dentro** del equipo que trabaja para el cliente está
cubierto por el grant. **Embeberlo en un entregable que el cliente revende, o exponerlo como
servicio hospedado, no lo está** hasta 2030-09-09. El camino Apache-2.0 limpio existe y es
explícito: `RTK_EDITION=oss sh` o `brew install rtk-ai/tap/rtk-oss` — se pierde el engine, se
conservan los 100+ filtros, que es de donde sale el 60–90%. **Regla actualizada para esta KB:
leer la licencia de la raíz no alcanza; hay que buscar archivos de licencia en subdirectorios
y leer la sección de licencia del README.**

### Capa 2 — Gateway, ruteo y tope de gasto

| Repo | Licencia (archivo) | Stars | Último push | Rol | Nota |
|------|--------------------|-------|-------------|-----|------|
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | **MIT + carve-out `litellm/enterprise/`** | 63769 | 2026-11-23 | Proxy multi-proveedor con **presupuesto y rate limit por key y por team** | Ya listado en esta KB por neutralidad de proveedor. **Lo que agrega este pase: es también la pieza de tope de gasto con más tracción**, y el tope por key/team es justo lo que hace posible el showback |
| [QuantumNous/new-api](https://github.com/QuantumNous/new-api) | ⚠️ **AGPL-3.0** (34522B, leída del archivo) | 52399 | 2026-11-22 | Gateway self-hosted con ruteo, control de acceso, **usage tracking y contabilidad de costo** | **El gateway más completo de la capa y el menos usable para un entregable cerrado.** AGPL: si se expone por red, el cliente debe poder recibir el fuente. Se usa interno, no se embebe |
| [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | **MIT** (1067B) | 13433 | 2026-11-20 | Gateway con guardrails, ruteo condicional y fallbacks | **La opción MIT limpia** de la capa: sin carve-out, sin copyleft |
| [maximhq/bifrost](https://github.com/maximhq/bifrost) | **Apache-2.0** (201 líneas) | 9966 | 2026-11-23 | Gateway en Go con **presupuestos jerárquicos** y caché semántica integrada | Permisivo y activo. Los benchmarks de overhead son del propio proyecto |
| [lidge-jun/opencodex](https://github.com/lidge-jun/opencodex) | **MIT** (rama `master`) | 18724 | 2026-11-22 | Proxy de proveedor para Codex CLI y Claude Code | Resuelve "usar el modelo barato con el harness que el equipo ya tiene" |
| [katanemo/plano](https://github.com/katanemo/plano) | **Apache-2.0** | 7119 | 2026-10-24 | Proxy y data plane sobre Envoy: ruteo de LLM, observabilidad, guardrails | El único de la capa construido sobre **Envoy**: encaja donde ya hay service mesh. Sin push en ~1 mes |
| [lemony-ai/cascadeflow](https://github.com/lemony-ai/cascadeflow) | **MIT** (1 067B) | 3921 | ⚠️ **2026-09-25** | Runtime **en cascada**: decide dentro del lazo sobre **costo, latencia, calidad y política a la vez** | **Agregado en el pase 11.** La única pieza medida que trata la decisión de política y la de costo como **la misma decisión** — lo que la receta 9 hace a mano. ⚠️ ~2 meses sin push: vigilar antes de comprometerlo |
| [algorithmicsuperintelligence/optillm](https://github.com/algorithmicsuperintelligence/optillm) | **Apache-2.0** | 4343 | 2026-11-16 | Proxy de inferencia que aplica técnicas de razonamiento en el proxy | Sube calidad a costa de tokens: **el vector opuesto al resto de la sección**. Útil para saber qué NO poner delante de un agente con presupuesto |
| [songquanpeng/one-api](https://github.com/songquanpeng/one-api) | **MIT** | 37466 | ⚠️ **2026-01-09** | Gestión y redistribución de keys LLM, binario único | **10 meses sin push.** Fue el gateway de referencia del ecosistema chino y hoy `new-api` (fork vivo, AGPL) tomó la posta. Se lista por historia, no para adoptar |
| [tensorzero/tensorzero](https://github.com/tensorzero/tensorzero) | **Apache-2.0** | 11697 | 🪦 **2026-06-11** | Plataforma LLMOps: gateway + observabilidad + evals + optimización | ❌ **ARCHIVADO — corregido en el pase 11.** Los pases anteriores lo registraron como *"la propuesta más ambiciosa de la capa y la más quieta"*; `archived: true` confirmado por API el 2026-11-23. **No está quieta: está cerrada. No proponerla.** Salida: `litellm` o `Portkey-AI/gateway` para el gateway, `langfuse`/`Helicone` para la observabilidad, `deepeval` para los evals — tres piezas vivas en vez de una muerta |

### Capa 3 — Caché semántica (no pagar dos veces por la misma pregunta)

| Repo | Licencia (archivo) | Stars | Último push | Nota |
|------|--------------------|-------|-------------|------|
| [zilliztech/GPTCache](https://github.com/zilliztech/GPTCache) | **MIT** (1067B) | 8235 | **2026-09-22** | El más citado de la categoría. Backends FAISS/Qdrant/Redis/Milvus/Weaviate. **2 meses sin push** |
| [codefuse-ai/ModelCache](https://github.com/codefuse-ai/ModelCache) | **Apache-2.0** (11905B, copyright **Ant Group**) | 934 | **2025-06-30** | ⚠️ **17 meses sin push.** La API de GitHub lo reporta `NOASSERTION`; **el archivo es Apache-2.0 limpio** — el header de copyright antes del texto de Apache es la causa, sexta vez que esta KB mide esa falla |
| [redis/redis-vl-python](https://github.com/redis/redis-vl-python) | **MIT** (1067B) | 436 | 2026-11-23 | Pocas estrellas, **mantenido por Redis y con push de hoy**. Caché semántica como una función de una librería, sin servicio aparte |
| [aurelio-labs/semantic-router](https://github.com/aurelio-labs/semantic-router) | **MIT** (1066B) | 4044 | 2026-11-22 | Ruteo por similitud semántica: manda la pregunta fácil al modelo barato antes de llamar al caro |

**Advertencia de diseño medida, no inferida:** la caché semántica asume un mapeo
*prompt → respuesta* sin estado. **No aplica a tool calls que cambian estado**, que es la mayoría
de lo que hace un coding agent. Por eso la capa 1 (comprimir) tiene cuatro repos de seis cifras
y la capa 3 tiene uno de cuatro cifras con dos meses sin push: **en agentes, comprimir escala y
cachear no.**

### Capa 4 — Medir, atribuir e imputar a una cuenta

| Repo | Licencia (archivo) | Stars | Último push | Rol |
|------|--------------------|-------|-------------|-----|
| [opencost/opencost](https://github.com/opencost/opencost) | **Apache-2.0** (rama `master`) | 6829 | 2026-11-20 | Costo de Kubernetes en tiempo real (CNCF). La base para imputar GPU y pods de inferencia a un equipo |
| [infracost/infracost](https://github.com/infracost/infracost) | **Apache-2.0** (rama `master`) | 12631 | 2026-11-23 | Costo de infra **en el pull request**, antes de aplicar el Terraform. El equivalente FinOps de un test |
| [Helicone/helicone](https://github.com/Helicone/helicone) | **Apache-2.0** (201 líneas) | 6293 | 2026-11-17 | Logging y analítica de costo **por request**. Self-hostable y permisivo |
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | **Apache-2.0** | 2463 | 2026-11-23 | Medición de uso y billing. La pieza para **facturar** tokens a un cliente final, no sólo verlos |
| [hystax/optscale](https://github.com/hystax/optscale) | **Apache-2.0** (`LICENSE.md`, rama `master`) | 2257 | 2026-11-11 | FinOps multi-cloud (AWS/Azure/GCP/Alibaba/K8s). El único de la capa que ya trae el modelo multi-cloud armado |
| [sustainable-computing-io/kepler](https://github.com/sustainable-computing-io/kepler) | **Apache-2.0** | 1606 | 2026-11-23 | Consumo energético por pod. **La única pieza que convierte tokens en kWh** — relevante en EMEA, donde la energía es el costo (ver `intel/market.md`) |
| [openai/tiktoken](https://github.com/openai/tiktoken) | **MIT** | 19713 | 2026-11-08 | Tokenizador BPE. El conteo exacto del que dependen las otras capas |
| [simonw/ttok](https://github.com/simonw/ttok) | **Apache-2.0** | 411 | 2026-10-09 | Contar tokens desde la shell. Chico y suficiente para un pipeline de CI |
| [AgentOps-AI/tokencost](https://github.com/AgentOps-AI/tokencost) | **MIT** (1064B) | 2004 | ⚠️ **2025-09-05** | **No usar para calcular costo.** Es una tabla de precios por modelo **sin push desde hace 14 meses**, y los precios de 2026 se movieron fuerte en los dos sentidos (ver APAC en `intel/market.md`). **Una tabla de precios dormida no es neutra: da un número con cara de exacto y equivocado** |
| [Han-1413141/dsh-cost-meter](https://github.com/Han-1413141/dsh-cost-meter) | **MIT** (1083B, rama `master`) | 751 | 2026-11-23 | Costo por sesión y modelo, uso de tokens, presupuestos y **cuotas de plan de coding** para DeepSeek Harness. UI bilingüe EN/中文. Creado 2026-08-13. **Señal regional: ver APAC** |
| [FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec](https://github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec) | ⚠️ **CC-BY-4.0 — licencia de documento, NO de software** | 332 | 2026-11-23 | El vocabulario estándar de costo (Joint Development Foundation). **No es código: no se "adopta", se implementa.** La licencia vive en `license.md` minúscula y la rama por defecto es `working_draft`, no `main` ni `master` |

## 📥 Contexto: del documento del cliente al agente — **sección nueva (pase 8)**

> **Por qué existe esta sección.** Esta KB pasó siete pases midiendo **con qué** construir un
> agente, **cómo evaluarlo**, **cómo encerrarlo** y **cuánto cuesta**. Nunca midió **cómo entra
> el material del cliente**. Y todo engagement empieza igual: una carpeta de PDFs, un Confluence
> viejo, contratos escaneados, un ERP con 15 años de adjuntos.
>
> La medición de este pase: **30 repos, 1 216 377★ combinadas, cero de ellos listados en esta KB
> antes de hoy.** Es la ausencia más grande registrada en esta KB — el pase 6 encontró 4 agentes
> y el pase 7 unos 380 000★. De esas 30, **21 son MIT o Apache-2.0 (806 539★)**, así que el
> problema no era que no hubiera material permisivo: era que nadie había mirado el plano.
>
> **Dos señales regionales independientes apuntan acá**, y no al modelo: en APAC, 49% de las
> empresas declara que su barrera principal es infraestructura de datos insuficiente en tiempo
> real (Confluent); en EMEA, el estudio de Veeam describe organizaciones desplegando IA rápido
> y **perdiendo visibilidad sobre el dato que está por debajo**. Cuando el cliente dice que "la
> IA no funciona", lo que suele estar roto es esta capa, no el agente.

### Capa 1 — Documento → texto estructurado (lo que el agente va a leer)

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [microsoft/markitdown](https://github.com/microsoft/markitdown) | MIT | 198043 | 2026-11-07 | Convierte Office, PDF, HTML, audio e imágenes a Markdown. **El más grande del plano y el más simple: no trae pesos de modelo**, así que no tiene el problema de licencia de los demás. Es el default para formatos nativos. | Sí — y es el único sin letra chica |
| [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | Apache-2.0 | 93073 | 2026-09-16 | OCR multi-idioma maduro, el más usado del mundo chino. Push a 2 meses: activo pero no frenético. | Sí — la referencia de OCR cuando el documento está escaneado |
| [opendatalab/MinerU](https://github.com/opendatalab/MinerU) | **Apache-2.0 + términos adicionales** | 84208 | 2026-11-22 | Fuerte en papers y tablas complejas. **Leído del archivo (`LICENSE.md`): Apache-2.0 más (1) licencia comercial obligatoria si se superan 100M de MAU **o** USD 20M de ingreso *mensual*, (2) **obligación de atribución visible** si se ofrece un servicio online basado en MinerU, y (3) **terminación automática** si (1) o (2) no se cumplen, sin aviso previo.** Dejó AGPL-3.0 en la 3.1.0. | Sí — los umbrales no molestan a casi nadie, **la atribución visible sí es una obligación de entregable** |
| [docling-project/docling](https://github.com/docling-project/docling) | MIT | 70923 | 2026-11-23 | De IBM. **El mejor en tablas** según las comparaciones de 2026, corre en CPU (importa para air-gapped y para EMEA soberano) y es **el más lento**. Su README avisa: *"for individual model usage, please refer to the model licenses found in the original packages"* — **el código es MIT, los modelos que invoca no son su licencia.** | Sí — el default para air-gapped y CPU, verificando el pack de modelos aparte |
| [datalab-to/marker](https://github.com/datalab-to/marker) | **Apache-2.0 (código) / OpenRAIL-M modificada (pesos)** | 41032 | 2026-11-20 | Rápido y el mejor en matemática y figuras, con GPU. **Ver la trampa de abajo: la API de GitHub dice `Apache-2.0` y es verdad, y al mismo tiempo no se puede usar comercialmente sin pagar.** | **Con reserva** — sólo si el cliente está bajo el umbral o paga los pesos |
| [datalab-to/surya](https://github.com/datalab-to/surya) | **Apache-2.0 (código) / OpenRAIL-M modificada (pesos)** | 21615 | 2026-11-13 | El motor de OCR y layout que usa Marker, del mismo equipo. **Misma estructura de licencia, mismo umbral de USD 5M.** | **Con reserva** — ídem Marker |
| [allenai/olmocr](https://github.com/allenai/olmocr) | Apache-2.0 | 19842 | **2026-03-25** | De Ai2. **La licencia más limpia del plano: Apache-2.0 sin términos adicionales ni pesos restringidos**, y trae su propio benchmark (olmOCR-bench). **Pero lleva 8 meses sin push.** | **Sí con aviso** — es la salida limpia de licencia y está dormido; fijar versión |
| [Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured) | Apache-2.0 | 15775 | 2026-11-19 | Preprocesamiento de 20+ tipos de archivo hacia JSON, con conectores. Menos estrellas que el resto y más integrado a pipelines. | Sí — cuando el problema es la variedad de formatos, no la fidelidad |
| [axa-group/Parsr](https://github.com/axa-group/Parsr) | Apache-2.0 | 6174 | **2026-03-20** | De AXA. Pipeline configurable documento→JSON, pensado para seguros y back-office. **8 meses sin push**: útil como referencia de arquitectura, no como base viva. | **Con reserva** — ritmo bajo |

### ⚠️ Trampa nueva del pase: **la licencia del código no es la licencia que corre**

El pase 7 cambió la regla de esta KB a *"leer la licencia de la raíz no alcanza, hay que mirar los
subdirectorios"* por el caso `rtk`. Este pase encuentra una **tercera forma**, y es peor porque
**no hay ningún archivo mal puesto que delate el problema**:

`datalab-to/marker` y `datalab-to/surya` tienen `LICENSE` de raíz **Apache-2.0 real y completo**
(leído, 200 OK). La API de GitHub reporta `Apache-2.0`. Un escáner de licencias automático —el que
va a correr el cliente— los aprueba. Y el README dice, en una sola línea:

> *"Our code is licensed under **Apache 2.0** (…). Our model weights use a modified AI Pubs Open
> Rail-M license (**free for research, personal use, and startups under $5M funding/revenue**).
> For commercial use of the model weights beyond that, visit our pricing page."*

**Lo que se ejecuta en producción son los pesos.** El código Apache-2.0 sin los pesos no parsea
nada. Así que el repo es, a la vez, genuinamente Apache-2.0 **y** genuinamente no utilizable
comercialmente sin pagar. Los dos badges del README lo dicen explícitamente y por separado —
`Code License: Apache-2.0` y `Model License: OpenRAIL-M`— y **ningún campo de la API refleja el
segundo**.

**Regla nueva de esta KB, y aplica a todo el plano:** *para cualquier repo que traiga o descargue
pesos de modelo, la licencia del código no es la licencia que importa. Hay que buscar la licencia
de los pesos, que vive en el README, en la model card de Hugging Face o en una página de pricing
— nunca en el campo `license` de la API.* Las tres formas medidas hasta ahora:

| Forma | Caso medido | Cómo se detecta |
|-------|-------------|-----------------|
| Licencia en subdirectorio | `rtk` (pase 7): raíz Apache-2.0, `engine/` y `proxy/` **BUSL-1.1** | Listar licencias por subdirectorio |
| Doble licencia código/pesos | `marker`, `surya` (pase 8): Apache-2.0 + **OpenRAIL-M, umbral USD 5M** | Leer la sección de licencia del README y los badges |
| Permisiva + términos adicionales | `MinerU` (pase 8): Apache-2.0 + umbrales + **atribución visible** + terminación automática | Leer el `LICENSE.md` completo, no el SPDX |
| Delegación hacia arriba | `docling` (pase 8): MIT que **remite** a la licencia de cada modelo | Buscar la frase de remisión en el README |

### Capa 2 — Web → texto (cuando la fuente no es un archivo)

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | **AGPL-3.0** | 207629 | 2026-11-23 | **El repo más grande de todo el plano de contexto** y el estándar de facto para convertir sitios en texto para LLM. **AGPL-3.0: para una consultora que entrega software al cliente, es la licencia que hay que escalar a legales antes de prometerla**, no después. Hay servicio gestionado propio si el cliente prefiere no autohospedar. | **Con reserva** — técnicamente el mejor, legalmente el más caro de explicar |
| [firecrawl/pdf-inspector](https://github.com/firecrawl/pdf-inspector) | **MIT** | 20098 | 2026-11-21 | **Hallazgo del pase: la misma organización publica esto bajo MIT.** Inspección y extracción de PDF sin el copyleft del repo principal. **La salida limpia dentro de la misma casa.** | Sí — y es el ejemplo de que conviene mirar la org entera, no sólo el repo estrella |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | Apache-2.0 | 87718 | 2026-11-23 | Crawler pensado para alimentar LLMs, con extracción estructurada y chunking. **Apache-2.0 y 87 718★: es la alternativa permisiva real a Firecrawl**, no un sustituto de juguete. | Sí — **el default recomendado de esta capa** por licencia y tracción |
| [adbar/trafilatura](https://github.com/adbar/trafilatura) | Apache-2.0 | 7164 | 2026-11-22 | Extracción de texto principal, metadatos y comentarios. Académico, muy preciso en boilerplate, sin modelo. Liviano y barato. | Sí — como capa de limpieza antes de tokenizar |

### Capa 3 — Pipeline y grafo de conocimiento

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | Apache-2.0 | 94593 | 2026-11-23 | Motor RAG completo y **desplegable como plataforma**, con parsing profundo propio, UI de citas y gestión de knowledge base. Es "el Odoo de esta capa": se instala y se customiza. Ver `verticals/solutions.md`. | Sí — el punto de partida más rápido para un PoC que el cliente pueda ver |
| [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) | MIT | 40834 | 2026-11-23 | RAG con grafo, más liviano y más barato de indexar que GraphRAG. MIT puro. | Sí |
| [microsoft/graphrag](https://github.com/microsoft/graphrag) | MIT | 36727 | 2026-11-23 | La implementación de referencia de RAG sobre grafo de conocimiento. Indexar es **caro en tokens** — cruzar con el plano de costo del pase 7 antes de proponerlo. | Sí — con el costo de indexación cotizado aparte |
| [topoteretes/cognee](https://github.com/topoteretes/cognee) | Apache-2.0 | 33509 | 2026-11-23 | Memoria y grafo para agentes: ECL (extract-cognify-load) en lugar de ETL. Complementa `mem0` (ya listado) por el lado del dato estructurado. | Sí |
| [deepset-ai/haystack](https://github.com/deepset-ai/haystack) | Apache-2.0 | 27084 | 2026-11-23 | El framework de pipelines de búsqueda más viejo y estable del lote, de una empresa **alemana** — argumento concreto en EMEA cuando el procurement pregunta por proveedores europeos. | Sí — y es la pieza con mejor historia de soporte en EMEA |
| [feyninc/chonkie](https://github.com/feyninc/chonkie) | MIT | 4854 | 2026-11-19 | Librería de chunking dedicada. Chico pero es la pieza que **nadie mide y todos improvisan**, y el chunking define a la vez la calidad de recuperación y el gasto de tokens. **Slug canónico corregido: `feyninc/chonkie`, no `chonkie-inc/chonkie`.** | Sí — pequeño y de alto apalancamiento |
| [SciPhi-AI/R2R](https://github.com/SciPhi-AI/R2R) | MIT | 8107 | **2025-11-07** | RAG con API REST. **Más de 12 meses sin push: dormido.** Se registra para que no se proponga por su reputación de 2025. | **No** — dormido |
| [morphik-org/morphik-core](https://github.com/morphik-org/morphik-core) | **BUSL-1.1** | 3721 | 2026-11-22 | RAG multimodal sobre documentos visuales. **Leído del archivo: BUSL-1.1, Change Date 2029-06-18, y el Additional Use Grant sólo permite uso en producción si el ingreso bruto atribuible es menor a USD 2 000 *por mes*.** Es el umbral más bajo medido en esta KB. | **No para entrega** — el techo de USD 2 000/mes excluye cualquier engagement real |

### Capa 4 — Medir si la recuperación sirve (la capa que cierra el lazo)

> Sin esta capa, "mejoramos el RAG" es una opinión. El pase 7 cerró con la tendencia 20 —*el
> ahorro sin eval de calidad es una hipótesis*— y esta capa es su contraparte del lado del dato.

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | Apache-2.0 | 16406 | 2026-11-14 | La librería canónica de evaluación de RAG: faithfulness, relevancia de contexto, recall. **Slug canónico corregido: `vibrantlabsai/ragas`. `explodinggradients/ragas` ya no es buscable en el índice de GitHub** (ver nota de método abajo). | Sí — es el numerito que convierte "mejoró" en dato |
| [embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb) | Apache-2.0 | 3521 | 2026-11-23 | El benchmark de embeddings. **Clave en LATAM: permite medir en español y portugués en vez de heredar el ranking global** — ver `intel/market.md` → LATAM. | Sí — y es la herramienta que evita el error de embedding más caro de la región |
| [modelscope/evalscope](https://github.com/modelscope/evalscope) | Apache-2.0 | 3724 | 2026-11-23 | Framework de evaluación de ModelScope (Alibaba). **Señal APAC: la rama china de este plano también es propia, no un puerto** — igual que lo medido en el plano de costo del pase 7. | Sí — en engagements APAC |

### Capa 5 — Conectores: mover el dato hasta ahí

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [airbytehq/airbyte](https://github.com/airbytehq/airbyte) | **Elastic License 2.0** | 22435 | 2026-11-23 | ~600 conectores hacia donde vive el dato del cliente. **Leído del archivo: ELv2 — *"You may not provide the software to third parties as a hosted or managed service"*. Es exactamente el modelo de negocio de una consultora que opera la plataforma para el cliente.** Misma forma que el hallazgo `rtk` del pase 7. | **No para oferta gestionada** — sí para que el cliente lo opere él mismo |
| [dlt-hub/dlt](https://github.com/dlt-hub/dlt) | Apache-2.0 | 6125 | 2026-11-23 | Librería de carga de datos en Python, declarativa. **La salida limpia de ELv2 en esta capa**: menos conectores llave en mano, licencia sin restricción de servicio gestionado. | Sí — **el default recomendado** cuando Globant opera la plataforma |

### Muertos y copyleft de este plano — medidos, para no proponerlos

| Repo | Licencia | Stars | Último push | Lectura |
|------|----------|-------|-------------|---------|
| [pymupdf/PyMuPDF](https://github.com/pymupdf/PyMuPDF) | **AGPL-3.0** | 11183 | 2026-11-23 | **Vivo y es la trampa transitiva del plano**: es la dependencia de PDF más usada y es AGPL-3.0. Aparece *por debajo* de otras librerías, así que hay que buscarlo en el árbol de dependencias, no en el repo que se eligió. Hay licencia comercial de Artifex |
| [getomni-ai/zerox](https://github.com/getomni-ai/zerox) | MIT | 12245 | **2025-05-20** | **18 meses sin push.** Muy citado en listados de 2025 por su enfoque "OCR con visión". Muerto |
| [opendatalab/PDF-Extract-Kit](https://github.com/opendatalab/PDF-Extract-Kit) | **AGPL-3.0** | 10081 | **2025-01-03** | **23 meses sin push** y AGPL-3.0. Del mismo grupo que MinerU, que es el proyecto que siguió vivo. Si un listado lo recomienda, el listado es viejo |
| [adithya-s-k/omniparse](https://github.com/adithya-s-k/omniparse) | **GPL-3.0** | 7934 | **2025-12-12** | GPL-3.0 y ~11 meses sin push. Nombre muy parecido a otras cosas vivas: verificar el slug antes de citarlo |

### Nota de método del pase: **`ls-remote` no verifica el slug canónico**

Tres repos de este plano cambiaron de organización: `mendableai/firecrawl` → `firecrawl/firecrawl`,
`explodinggradients/ragas` → `vibrantlabsai/ragas`, `chonkie-inc/chonkie` → `feyninc/chonkie`.

**Los tres slugs viejos siguen respondiendo `LIVE` a `git ls-remote`**, porque GitHub mantiene los
redirects de los renombres para no romper clones. Pero los tres **devuelven 422 "no existe o no
tenés permiso" en el índice de búsqueda**, que es el que refleja el nombre actual.

**Consecuencia para esta KB:** la verificación por `ls-remote` prueba que una URL *funciona*, no
que sea la *canónica*. Un slug viejo escrito en una propuesta funciona hoy y envejece mal. **Para
canonicalidad hay que cruzar con `search/repositories`** — y por eso los redirects no se registran
como "muertes" ni como "hallazgos nuevos", sino como correcciones de slug.

## 🚚 Entrega: del diff del agente al release verificado — **sección nueva (pase 9)**

> **Por qué existe esta sección.** Los pases 6, 7 y 8 midieron tres planos: la **jaula** (dónde
> corre el agente), el **costo** (qué paga por correr) y el **contexto** (qué lee). Faltaba el
> cuarto y es el que el cliente firma: **qué prueba que lo que el agente escribió es seguro de
> desplegar.** Este pase lo midió y encontró **32 repos que esta KB nunca había listado**.
>
> **El dato que ordena el plano:** el estudio de IOActive *The Security Gap in AI-Generated Code*
> (mayo 2026; 27 modelos y herramientas, 730 prompts, 27 lenguajes, 219 categorías de
> vulnerabilidad, prompts deliberadamente *sin* mencionar seguridad) encuentra que la categoría
> **más** vulnerable no es el código de aplicación: es **el código de infraestructura y entrega —
> Dockerfiles, Terraform, pipelines de CI/CD**. Es decir, **el agente escribe peor justamente los
> archivos que controlan cómo llega todo lo demás a producción**.
> ⚠️ **Las cifras de esa categoría están en conflicto entre fuentes y no se resuelven acá:** el
> resumen del propio IOActive cita **70–97%** de tasa de vulnerabilidad y una reseña de DevOps.com
> del mismo whitepaper cita **57,5% promedio** para infraestructura de despliegue. **El PDF
> primario no es alcanzable desde este entorno** (`ioactive.com` no resuelve: fuera de los
> dominios permitidos de la sesión). Se registran las dos cifras y el desacuerdo. **Cualquiera de
> las dos sostiene la decisión de arquitectura; no hace falta elegir para actuar.**
>
> Dos datos que lo acompañan, también de búsqueda y no de fuente primaria: Veracode (informe
> GenAI 2026) reporta **~44% de las tareas de generación de código introducen una vulnerabilidad
> de riesgo** y una tasa de aprobación de seguridad de **56%, contra 55% del informe anterior** —
> **un año sin mejora**; y Cycode reporta que **81% de las organizaciones no tiene visibilidad de
> dónde y cómo se usa IA en su SDLC**, con 97% ya usando o pilotando asistentes.
>
> **Y el hallazgo de forma: este plano NO es pasivo.** Los pases 7 y 8 cerraron con la misma
> conclusión —"la infraestructura parsea, indexa y cobra, pero nada decide"—. Acá eso **no se
> cumple**, y la tendencia 23 queda corregida en `intel/trends.md`: hay agentes reales en el plano
> de entrega, y están en `agents/top.md`.

### Capa 1 — ¿el test prueba algo? (la pregunta que el agente no contesta solo)

> Un agente que escribe código **también escribe los tests**, y un test escrito por quien escribió
> el código tiende a pasar por construcción. **Mutation testing es la única técnica que responde
> "¿este test detectaría un bug?" sin pedirle la respuesta al mismo modelo.** Es la capa barata y
> la más salteada.

| Repo | Licencia (archivo leído) | Stars | Último push | Por qué importa |
|------|--------------------------|-------|-------------|-----------------|
| [keploy/keploy](https://github.com/keploy/keploy) | **Apache-2.0** (11 341B) | 19969 | 2026-11-23 | Sandboxes de producción aislados para tests de API, integración y E2E: **genera el caso de prueba del tráfico real, no del criterio del modelo.** El más grande del plano y de origen **APAC (India)**. |
| [stryker-mutator/stryker-js](https://github.com/stryker-mutator/stryker-js) | **Apache-2.0** (`master`, 11 358B) | 3417 | 2026-11-21 | Mutation testing para JS/TS. El stack donde más código escribe un agente hoy. |
| [infection/infection](https://github.com/infection/infection) | **BSD-3-Clause** (`master`, 1513B) | 2276 | 2026-11-23 | Mutation testing para PHP. La licencia más permisiva de la capa. |
| [hcoles/pitest](https://github.com/hcoles/pitest) | **Apache-2.0** (`master/LICENSE.txt`) | 1893 | 2026-11-16 | Mutation testing para la JVM. **La referencia del campo**: donde está el legacy del cliente bancario. |
| [boxed/mutmut](https://github.com/boxed/mutmut) | **BSD-3-Clause** (1472B) | 1554 | 2026-11-19 | Mutation testing para Python. |
| [sourcefrog/cargo-mutants](https://github.com/sourcefrog/cargo-mutants) | **MIT** (1069B) | 1412 | 2026-10-19 | Mutation testing para Rust. |

> ⚠️ **Trampa de la capa — el único agente de generación de tests del vertical está dormido y es
> copyleft.** [`qodo-ai/qodo-cover`](https://github.com/qodo-ai/qodo-cover) (ex Codium Cover) es
> el proyecto citado en toda lista de "AI test generation": **5691★, pero `AGPL-3.0` (`LICENSE`
> 34 524B leído) y sin push desde 2026-04-05 — siete meses y medio.** Es decir: la pieza que
> debería cerrar esta capa **no se puede incorporar a un entregable sin análisis legal, y además
> no se mantiene.** La capa se cubre con mutation testing clásico, que es permisivo y vivo.

### Capa 2 — ¿la dependencia existe y es legítima?

> El modo de falla propio de esta era: **el agente importa un paquete que no existe**, y alguien
> registra ese nombre después. Tiene nombre —*slopsquatting*— y **no tiene herramienta**: ver
> brechas, el repo más grande que se autodescribe así tiene **34★**.

| Repo | Licencia (archivo leído) | Stars | Último push | Por qué importa |
|------|--------------------------|-------|-------------|-----------------|
| [anchore/grype](https://github.com/anchore/grype) | **Apache-2.0** (11 358B) | 13338 | 2026-11-20 | Escáner de vulnerabilidades sobre el SBOM que genera Syft. **Par natural de la pieza que esta KB ya listaba suelta.** |
| [google/osv-scanner](https://github.com/google/osv-scanner) | **Apache-2.0** (11 359B) | 11603 | 2026-11-22 | Cliente de OSV.dev: cruza el lockfile contra la base de vulnerabilidades open source. **El chequeo más barato que existe contra una dependencia inventada.** |
| [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | **Apache-2.0** (`LICENSE.txt`) | 4507 | 2026-11-23 | Plataforma de inteligencia de componentes: **guarda los SBOM de todas las versiones y avisa cuando una dependencia vieja se vuelve vulnerable.** Es el único de la capa que responde "¿qué desplegamos hace seis meses que hoy es un problema?" — la pregunta exacta del artículo 14 del CRA. |
| [oss-review-toolkit/ort](https://github.com/oss-review-toolkit/ort) | **Apache-2.0** (11 359B) | 2128 | 2026-11-23 | Análisis de **licencias** de toda la cadena de dependencias, con política declarativa. **La automatización de lo que esta KB hace a mano cada pase.** |

> ⚠️ **Trampa de la capa:** [`renovatebot/renovate`](https://github.com/renovatebot/renovate)
> (23 237★) es la herramienta estándar para que las dependencias se actualicen solas, y es
> **AGPL-3.0**. Dos cosas la hacen difícil de ver: **la API la declara bien, pero el archivo de
> licencia se llama `license` en minúsculas** —`LICENSE`, `LICENSE.md` y `COPYING` dan 404— así
> que **la regla que esta KB adoptó en el pase 7 ("la licencia se lee del archivo") devuelve
> "sin licencia" si no resuelve el nombre del archivo.** Ver la nota de método abajo. Como
> servicio separado en CI es usable; **no se incorpora a un producto distribuible.**

### Capa 3 — ¿qué entró al artefacto, y quién lo puso ahí?

> Esta es la capa que la regulación ya toca. **CISA y socios publicaron el 2026-07-29 los
> *2026 Minimum Elements for an SBOM*, que reemplazan la línea base NTIA de 2021** y agregan,
> entre otros campos: **hash del componente, licencia del componente, nombre de la herramienta
> que generó el SBOM y contexto de generación**, más **al menos un identificador procesable por
> máquina por componente**. No es vinculante por sí misma; **la fuerza se la dan el procurement y
> el CRA europeo.** Traducción práctica: **ya no alcanza con tener un SBOM, hay que poder decir
> quién lo generó y en qué contexto** — que es exactamente la pregunta cuando el que escribió el
> código fue un agente.

| Repo | Licencia (archivo leído) | Stars | Último push | Por qué importa |
|------|--------------------------|-------|-------------|-----------------|
| [CycloneDX/cdxgen](https://github.com/CycloneDX/cdxgen) | **Apache-2.0** (`master`, 11 358B) | **excluido de la API de búsqueda** | — | Generador de SBOM CycloneDX multi-lenguaje. La alternativa a Syft cuando el cliente estandarizó en CycloneDX y no en SPDX. **Octava confirmación del falso negativo por repo en `search/repositories`**: vivo por `ls-remote`, licencia leída del archivo, estrellas no medibles desde este entorno y **se declaran no medidas en vez de estimarse**. |
| [guacsec/guac](https://github.com/guacsec/guac) | **Apache-2.0** (11 347B) | 1581 | 2026-11-17 | Agrega SBOMs, attestations y metadatos de seguridad **en un grafo consultable**. Responde "¿qué de lo que corre en producción depende de este paquete?" en una consulta, no en una auditoría. |
| [actions/attest-build-provenance](https://github.com/actions/attest-build-provenance) | **MIT** (1054B) | 1076 | 2026-08-21 | Procedencia de build firmada **desde el propio GitHub Actions**, sin montar infraestructura. **El camino de menor fricción para empezar**: una línea en el workflow. |
| [in-toto/in-toto](https://github.com/in-toto/in-toto) | **Apache-2.0** (nota corta de 561B, © New York University) | 1056 | 2026-08-27 | El marco de integridad de cadena de suministro del que SLSA toma su modelo de attestations. **La API lo reporta `NOASSERTION`**: la licencia está en forma de nota breve, no en el texto completo. |
| **[chainloop-dev/chainloop](https://github.com/chainloop-dev/chainloop)** | **Apache-2.0** (`LICENSE.md`, 11 358B) | **616** | 2026-11-23 | **La pieza del pase.** Se autodescribe como *"Agentic SDLC infrastructure… **signed records of what your AI coding agents and CI/CD pipelines did**, checked against policies as code"*: ingiere **sesiones de IA, SBOMs, VEX, SARIF y procedencia SLSA**, sobre Sigstore. **Es el único proyecto open source medido que trata "lo que hizo el agente" como evidencia firmable, y tiene 616★.** Contra el 81% de organizaciones sin visibilidad del uso de IA en su SDLC, **esta es la respuesta técnica y casi nadie la está mirando.** |
| [slsa-framework/slsa-github-generator](https://github.com/slsa-framework/slsa-github-generator) | **Apache-2.0** (11 358B) | 610 | 2026-08-07 | Workflows reusables para alcanzar **SLSA Build L3** en Actions. 3 meses sin push: estable, no abandonado — el estándar al que sirve tampoco se mueve. |
| [interlynk-io/sbomqs](https://github.com/interlynk-io/sbomqs) | **Apache-2.0** (11 343B) | 334 | 2026-11-09 | **Puntúa la calidad de un SBOM.** Chico y específico, y es el que contesta la pregunta que importa después de julio 2026: *¿nuestro SBOM cumple los mínimos, o es un archivo que existe?* |
| [spdx/tools-python](https://github.com/spdx/tools-python) | **Apache-2.0** (11 357B) | 261 | **2026-03-13** | Tooling de referencia del formato SPDX. **8 meses sin push** — usable, no activo. |
| [bomctl/bomctl](https://github.com/bomctl/bomctl) | **Apache-2.0** (11 358B) | 159 | **2025-11-20** | Operaciones sobre SBOMs (merge, split, diff) agnóstico de formato. **Un año exacto sin push.** Se lista porque cubre un hueco real; **no se propone como dependencia.** |

> Las piezas que esta KB ya tenía y pertenecen a esta capa: **`anchore/syft`** (Apache-2.0, 9955★)
> y **`sigstore/cosign`** (Apache-2.0, 6465★), listadas arriba en la capa transversal de seguridad.
> La diferencia que introduce el pase 9 es que **dejan de ser "herramientas de seguridad" y pasan
> a ser el mecanismo de prueba de un plano completo.**

### Capa 4 — ¿qué está permitido desplegar? (la compuerta, no el consejo)

> Un agente que abre PRs necesita un **no** que no dependa de que un humano esté mirando.
> Las cuatro piezas son Apache-2.0 y las cuatro están vivas: **esta capa no tiene excusa de
> licencia ni de mantenimiento.**

| Repo | Licencia (archivo leído) | Stars | Último push | Por qué importa |
|------|--------------------------|-------|-------------|-----------------|
| [kyverno/kyverno](https://github.com/kyverno/kyverno) | **Apache-2.0** (11 358B) | 8373 | 2026-11-23 | Política para Kubernetes **en YAML, sin lenguaje nuevo**. El camino más corto a "esto no se despliega si no está firmado". |
| [open-policy-agent/gatekeeper](https://github.com/open-policy-agent/gatekeeper) | **Apache-2.0** (`master`, 11 358B) | 4302 | 2026-11-21 | Admission controller de OPA para Kubernetes. Más potente que Kyverno y con la curva de Rego. |
| [open-policy-agent/conftest](https://github.com/open-policy-agent/conftest) | **Apache-2.0** (nota corta de 646B) | 3299 | 2026-11-23 | **Tests de política contra archivos de configuración, en el pipeline, antes del cluster.** Es la compuerta que atrapa el Terraform que escribió el agente — la categoría que IOActive mide como la peor. La API lo reporta `NOASSERTION`. |
| [sigstore/policy-controller](https://github.com/sigstore/policy-controller) | **Apache-2.0** (11 358B, archivo completo) | 183 | 2026-11-23 | Verifica **firmas y attestations** como condición de admisión. **Es el eslabón que convierte la capa 3 en un bloqueo real** y no en un informe. La API lo reporta `NOASSERTION` aunque el archivo es el texto Apache completo. |

### Capa 5 — desplegar sin apostar todo

| Repo | Licencia (archivo leído) | Stars | Último push | Por qué importa |
|------|--------------------------|-------|-------------|-----------------|
| [fluxcd/flagger](https://github.com/fluxcd/flagger) | **Apache-2.0** (11 358B) | 5436 | 2026-11-16 | Entrega progresiva (canary, blue/green, A/B) **con rollback automático por métricas**. CNCF. |
| [argoproj/argo-rollouts](https://github.com/argoproj/argo-rollouts) | **Apache-2.0** (`master`, 11 353B) | 3626 | 2026-11-23 | Lo mismo en el ecosistema Argo, que es donde ya está el cliente si usa Argo CD. |
| [open-feature/flagd](https://github.com/open-feature/flagd) | **Apache-2.0** (11 552B) | 1029 | 2026-11-23 | Evaluador de feature flags del estándar **OpenFeature** (CNCF). **La única pieza de flags del set sin carga de copyleft** — ver trampas. |

> ⚠️ **Las dos plataformas de feature flags más citadas son copyleft, y los listados las presentan
> como "open source" a secas:**
> **[`Unleash/unleash`](https://github.com/Unleash/unleash)** — 14 337★, **AGPL-3.0** (`LICENSE`
> 34 524B leído, "GNU AFFERO GENERAL PUBLIC LICENSE").
> **[`flipt-io/flipt`](https://github.com/flipt-io/flipt)** — 4953★, **el `LICENSE` de `main` es
> el texto completo de la GPL-3.0** (35 150B) y **la API lo reporta `NOASSERTION`**. Se registra
> lo que dice el archivo hoy; el proyecto cambió de licencia más de una vez y **cualquier
> referencia de memoria a su licencia anterior está vencida.**
> Para una oferta gestionada por Globant, **la salida limpia de esta capa es `flagd`** (Apache-2.0,
> estándar CNCF) y, si hace falta UI, construirla encima en vez de adoptar la de Unleash.

### Capa 6 — ¿la entrega mejoró o sólo se aceleró?

> **El hallazgo regulatorio del plano tiene su espejo en la medición.** La investigación de DORA
> asocia mayor adopción de IA con **más throughput y más inestabilidad al mismo tiempo**
> (encuesta *State of AI-assisted Software Development* 2025, ~5000 profesionales; el informe de
> ROI de abril 2026 modela encima de eso, con una curva J y un "impuesto de inestabilidad" que es
> **modelo, no medición**, y conviene no citarlo como dato). **La consecuencia operativa es
> directa: si no hay línea base de las cuatro métricas antes de meter agentes, no hay forma de
> distinguir "entregamos más" de "entregamos más y rompemos más".**

| Repo | Licencia (archivo leído) | Stars | Último push | Por qué importa |
|------|--------------------------|-------|-------------|-----------------|
| [apache/devlake](https://github.com/apache/devlake) | **Apache-2.0** (25 182B) | 3205 | 2026-11-23 | Ingiere Git, Jira, GitHub, GitLab y CI y calcula **las métricas DORA** sobre datos propios. Proyecto **graduado de la ASF**: gobernanza de fundación, no de vendor. **Es la línea base que hay que tomar antes del primer agente, no después.** |
| [dora-team/fourkeys](https://github.com/dora-team/fourkeys) | **Apache-2.0** (11 359B) | 2234 | **2024-01-23 — ARCHIVADO** | La implementación de referencia de las Four Keys, de Google. **`archived: true`, sin push desde enero de 2024.** Se lista para que nadie la proponga: **la referencia canónica para medir performance de entrega lleva casi dos años muerta, justo mientras la industria discute si los agentes la mejoran.** Usar DevLake. |

### Capa 0 — el pipeline mismo, cuando el cliente no puede usar un SaaS

| Repo | Licencia (archivo leído) | Stars | Último push | Por qué importa |
|------|--------------------------|-------|-------------|-----------------|
| [tektoncd/pipeline](https://github.com/tektoncd/pipeline) | **Apache-2.0** (11 359B) | 9113 | 2026-11-23 | CI/CD nativo de Kubernetes, CD Foundation. **Los pasos son contenedores**: es el runner que ya encaja con la jaula del pase 6. |
| [woodpecker-ci/woodpecker](https://github.com/woodpecker-ci/woodpecker) | **Apache-2.0** (11 380B) | 8274 | 2026-11-23 | CI liviano self-hosted. **El par natural de Gitea** cuando el requisito es "el código no sale de acá" — EMEA soberano y cliente regulado. |
| [github/codeql-action](https://github.com/github/codeql-action) | **MIT** (1064B) | 1672 | 2026-11-23 | SAST en el pipeline. **MIT y mantenido por GitHub** — la alternativa permisiva a Semgrep, que es LGPL-2.1 (ver trampa arriba). ⚠️ La Action es MIT; **el motor CodeQL tiene sus propios términos de uso.** |
| [ossf/allstar](https://github.com/ossf/allstar) | **Apache-2.0** (11 358B) | 1467 | 2026-11-23 | Aplica políticas **sobre la configuración del repositorio** (branch protection, permisos de Actions). **La compuerta de la capa 4, pero para el forge en vez del cluster:** es lo que impide que un agente con permisos de admin se desactive sus propios controles. |

### ⚠️ Nota de método del pase: **leer el archivo de licencia exige resolver primero su nombre**

El pase 7 estableció la regla *"la licencia se lee del archivo, no del badge ni del campo de la
API"*. Este pase encontró **dos casos donde la regla, aplicada literalmente, devuelve un falso
"sin licencia"**:

| Repo | `LICENSE` | Nombre real del archivo | Licencia real |
|------|-----------|-------------------------|---------------|
| `renovatebot/renovate` | **404** | **`license`** (minúsculas) | AGPL-3.0 (34 523B) |
| `backnotprop/plannotator` | **404** | **`LICENSE-APACHE` + `LICENSE-MIT`** | **Doble licencia Apache-2.0 **o** MIT** — y **la API sólo reporta `Apache-2.0`**, ocultando que el cliente puede elegir MIT |

**La regla corregida, que esta KB adopta desde este pase:** antes de concluir nada, probar
`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, **`license` en minúsculas** y **`LICENSE-*`**,
**en `main` y en `master`**; y **si aparece más de un archivo `LICENSE-*`, es doble licencia y hay
que decirlo**, porque el campo de la API colapsa la elección a una sola opción.

**Y el contador del pase, que va en la dirección contraria a lo esperado: de 32 repos medidos,
la API `search/repositories` declaró de menos en 4 casos** (`in-toto`, `conftest`,
`sigstore/policy-controller` y `flipt` → `NOASSERTION` con archivo de licencia real) **y de más en
ninguno.** Sumado a `plannotator`, el patrón es consistente: **la API se equivoca por omisión,
no por invención.** Eso importa porque el escáner de licencias del cliente lee ese mismo campo.

## 🧠 Comprensión: del código que nadie escribió este siglo al grafo — **sección nueva (pase 12)**

> **Por qué existe esta sección.** Ocho pases midieron con qué construir un agente, cómo evaluarlo,
> encerrarlo, pagarlo, alimentarlo y entregarlo. Ninguno midió **el código que ya está ahí** —
> COBOL, Java 7, RPG, PL/I— que es el punto de partida real de un engagement de modernización.
> Antes de este pase, `COBOL`, `mainframe`, `tree-sitter`, `joern` y `knowledge graph` tenían
> **cero menciones** en los 9 archivos de esta KB.
>
> **La asimetría que ordena la sección: 152 472★ para *entender* el código legado, 234★ para
> *migrarlo*. 651x.** Y el mercado va para el lado chico: modernización de aplicaciones
> **USD 27 460 M en 2026 → USD 67 910 M en 2031** (Mordor), con **mainframe y mid-range al 43,64%**.

### Capa 1 — El substrato determinista (el que no alucina)

| Repo | Licencia | ★ | Último push | Para qué |
|------|----------|---|-------------|----------|
| [tree-sitter/tree-sitter](https://github.com/tree-sitter/tree-sitter) | **MIT** | 27 554 | 2026-11-23 | Parser incremental. **Todo lo de las capas 2 y 3 lo usa por debajo.** Desde 2013-11-06. |
| [joernio/joern](https://github.com/joernio/joern) | **Apache-2.0** | 3 663 | 2026-11-23 | **Code Property Graph**: AST + CFG + data flow consultable. La capa que hace *verificable* lo que el LLM afirma. Desde 2019-03-14. |

**Asimetría social, otra vez la misma forma:** el grafo con LLM arriba tiene 152 472★; el CPG que
permite probar sus afirmaciones, **3 663★ — 42x**. Es la misma observación que el pase 10 hizo con
`spiffe/spire`: **la capa que vuelve defendible el resultado es la que menos tracción tiene.**

### Capa 2 — Grafo de código a escala (la categoría de un año que ya está en seis cifras)

| Repo | Licencia | ★ | Creado | Para qué |
|------|----------|---|--------|----------|
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | **Apache-2.0** | **152 472** | 2026-04-03 | Código + docs + esquemas SQL + configs + PDFs → **un** grafo consultable, por AST determinista (tree-sitter). **El repo más grande del plano.** Licencia leída del archivo (`master/LICENSE`, 11 358B). |
| [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | **MIT** | **93 776** | 2026-03-15 | Grafo interactivo consumible por Claude Code, Codex y Cursor. |
| [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) | **MIT** | **78 507** | 2026-01-18 | Grafo de código **local** para agentes (sin salida de datos). |
| [vitali87/code-graph-rag](https://github.com/vitali87/code-graph-rag) | **MIT** | 5 402 | 2025-06-16 | RAG sobre grafo de código. El más viejo de la capa y el más chico. |
| [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | **MIT** | 49 079 | 2026-02-24 | Servidor MCP: grafo persistente de funciones, clases, cadenas de llamada y rutas en 158 lenguajes. **Ya estaba en esta KB** (48 956★ en el pase 5 → 49 079★ hoy). ⚠️ El *"−99% de tokens"* es **claim de vendor**, no medición de esta KB. |

**Las cinco son MIT o Apache-2.0 y suman ~379 000★.** Cuatro nacieron en 2026 y **ninguna de las
cuatro estaba listada acá**: van **cuatro pases consecutivos** en que el principal productor de
ausencias de esta KB es el **filtro de categoría**, no la falta de búsqueda.

### Capa 3 — Memoria y consulta del grafo

| Repo | Licencia | ★ | Último push | Para qué |
|------|----------|---|-------------|----------|
| [mnemon-dev/mnemon](https://github.com/mnemon-dev/mnemon) | **Apache-2.0** | 737 | 2026-11-23 | Memoria persistente consultable. Activo hoy. |
| [AtomGraph/LinkedDataHub](https://github.com/AtomGraph/LinkedDataHub) | **Apache-2.0** | 640 | 2026-11-23 | Grafo RDF operable con UI y control de acceso. **Desde 2017 y activo hoy**: el único de la capa con 9 años de historia. |
| [Muvon/octocode](https://github.com/Muvon/octocode) | **Apache-2.0** | 530 | 2026-11-08 | Indexador semántico de código con grafo. |

### Capa 4 — ⚠️ Compiladores y parsers de lenguajes legados: **la licencia está al revés de lo que busca Globant**

**Ninguna pieza que de verdad toca COBOL es MIT ni Apache.** Esto decide arquitectura, no papeleo:

| Repo | Licencia **leída del archivo** | ★ | Estado | Consecuencia |
|------|-------------------------------|---|--------|--------------|
| [OCamlPro/gnucobol](https://github.com/OCamlPro/gnucobol) | **GPL-3.0** (`COPYING`, 35 149B) **+ LGPL-3.0** (`COPYING.LESSER`, 7 652B) **+ GFDL** (`COPYING.DOC`, 22 964B) | 72 | activo 2026-11-23 | **Compilador GPL, runtime LGPL, docs GFDL.** Compilar con él no contamina el COBOL del cliente; **distribuir un compilador modificado sí**. |
| [opensourcecobol/opensourcecobol4j](https://github.com/opensourcecobol/opensourcecobol4j) | **GPL-3.0** (`COPYING`, 35 147B) | 127 | activo 2026-11-17 | **El transpilador COBOL→Java mantenido del ecosistema abierto, y es GPL-3.0.** El Java que emite y el pipeline que lo invoca necesitan análisis legal antes de prometer entrega. |
| [TypeCobolTeam/TypeCobol](https://github.com/TypeCobolTeam/TypeCobol) | **CeCILL-C** (`master/LICENSE.md`, 21 750B) | 86 | activo 2026-08-31 | API: `NOASSERTION`. Licencia libre de **CEA + CNRS + INRIA**, copyleft débil tipo LGPL, **con ley aplicable francesa**. **Primer artefacto jurídico específicamente de EMEA que registra esta KB.** |
| [eclipse-che4z/che-che4z-lsp-for-cobol](https://github.com/eclipse-che4z/che-che4z-lsp-for-cobol) | **EPL-2.0** (`master/LICENSE.md`, 45 989B) | 119 | activo 2026-11-19 | API: `NOASSERTION`. Language Server de COBOL: autocompletado y navegación sobre el fuente del cliente. Copyleft por archivo. |
| [uwol/proleap-cobol](https://github.com/uwol/proleap-cobol) | **AGPL-3.0** (34 522B) | 46 | **dormido desde 2024-03-24** | El parser ANTLR de referencia académica. **AGPL + dormido = no entra a una entrega.** |

**⚠️ Regla nueva, séptima variante de trampa de esta KB: cuando hay tres archivos de licencia, la
API declara uno y elige el menos restrictivo.** GnuCOBOL vía OCamlPro: el campo `license` de la API
dice **`LGPL-3.0`**, que es la del **runtime**; el **compilador es GPL-3.0** y está en `COPYING`.
El pase 9 encontró a la API colapsando `LICENSE-APACHE`+`LICENSE-MIT` y escondiendo la opción
*favorable*; **acá esconde la desfavorable.** Para todo repo de esta capa: listar el directorio raíz
y leer **todos** los `COPYING*` / `LICENSE*`, no el primero.

### Capa 5 — Verificación y benchmark: existe, es permisiva, y la pieza central **está archivada**

| Repo | Licencia | ★ | Estado | Para qué |
|------|----------|---|--------|----------|
| [Factory-AI/legacy-bench](https://github.com/Factory-AI/legacy-bench) | **Apache-2.0** | **21** | activo 2026-07-30 | **El benchmark que define el plano, con 21★.** COBOL 46% / Java 7 32% / BASIC 6% / C89 5% / Fortran 5% / ASM 5%. ⚠️ Sólo **10 de cientos** de tareas son públicas. Slug canónico con mayúsculas: `Factory-AI`. |
| [laude-institute/harbor](https://github.com/laude-institute/harbor) | **Apache-2.0** | — | activo | El runner de tareas sobre el que corre Legacy-Bench. ⚠️ **Falso negativo del índice de búsqueda**: `ls-remote` LIVE y `LICENSE` legible, `search/repositories` no lo devuelve. |
| [QuesmaOrg/CompileBench](https://github.com/QuesmaOrg/CompileBench) | **MIT** | 62 | activo 2026-11-16 | Mide si un agente logra **compilar** software viejo. El complemento práctico del anterior. |
| [zorse-project/COBOLEval](https://github.com/zorse-project/COBOLEval) | **MIT** | 45 | **dormido desde 2024-05-09** | El primer benchmark de COBOL. Histórico: sirve para comparar contra 2024, no para medir hoy. |
| [openmainframeproject/cobol-check](https://github.com/openmainframeproject/cobol-check) | **Apache-2.0** | 107 | ❌ **`archived: true`** (2026-05-28) | **Pruebas unitarias de COBOL: la herramienta con la que se demuestra que el programa migrado hace lo mismo.** Archivada. `cobol unit test stars:>=20` → **2**; los sucesores son repos personales de **0–2★**. |

**El dato de fuente primaria que ordena toda la sección** (README de Legacy-Bench, leído del repo,
no de prensa): **16,9%–42,5%** de pass rate en 12 combinaciones modelo-agente, cuando **los mismos
modelos superan 70% en SWE-bench Verified y Terminal-Bench 2**; **arreglar bugs ≈ 2x implementar
≈ 2x migrar**; de las 44 tareas que ningún modelo resuelve **31 son COBOL**; y
**en el 97% de los fallos el agente cree que resolvió la tarea.**

⚠️ **Conflicto declarado y no resuelto:** la tabla por modelo (Droid+Opus 4.6 34,6%, Claude Code+
Opus 4.6 33%, Droid+GLM-5 32,2% según `docs.factory.ai`; Gemini-3.1-Pro 38,7% "el perfil más
balanceado" según el blog) **no se pudo verificar: `docs.factory.ai` no resuelve desde este
entorno.** El rango y el 97% sí salen del README. Igual que `arxiv.org`, que deja sin verificar el
paper de CI/CD portable para COBOL (`2604.00936`) que apareció en las búsquedas.

**La conclusión de la capa, y es la razón de la receta 22:** hay **20 repos con ≥500★ para
*entender*** el código y **cero con ≥50★ para *probar que la migración preservó el
comportamiento***. La categoría que los modelos hacen peor, con el modo de falla más silencioso,
sin capa de verificación abierta y con la única herramienta de test unitario archivada.
**Eso no es un producto que falta: es servicio, y es exactamente lo que vende una consultora.**

## Brechas medidas, no silenciadas

Consultas corridas sobre `search/repositories` el **2026-11-23**.
Una brecha informada es información; el silencio parece cobertura.

| Consulta | Resultados | Lectura |
|----------|-----------|---------|
| `agente IA seguridad agentes stars:>=20` | **0** | El ecosistema de seguridad de agentes **no habla español**. Tercer pase consecutivo en que una consulta en español sobre este vertical devuelve cero. Ver `intel/market.md` → LATAM. |
| `MCP seguridad escaner stars:>=10` | **0** | Ídem con piso 10★. Cero. **No hay herramienta de auditoría MCP en español, ni una.** |
| `sovereign AI europe stars:>=100` | **0** | **Segunda medición idéntica, 2 días después.** La soberanía europea no es un artefacto de código: es regulación, procurement y datacenters. Ver `intel/market.md` → EMEA. |
| `latam gpt stars:>=50` | **0** | **Latam-GPT no tiene repositorio con tracción.** Es la iniciativa regional más citada de LATAM y no hay código con ≥50★ detrás del nombre. Dato nuevo de este pase y conviene no sobrevenderla en una propuesta. |
| `agent identity authorization open source stars:>=500` | **1** | Un solo repo en todo GitHub: `thunder-id/thunderid` (621★). **La capa de identidad de agentes es un desierto medido, no una impresión.** |
| `agent sandbox isolation stars:>=1000` | **2** | `perplexityai/SPACE` (2152★) y `OpenCoworkAI/open-cowork` (2285★, MIT, push 2026-10-20 — app de cowork, no sandbox: colisión de keyword). **Un solo resultado relevante de dos.** |
| `llm cost budget stars:>=150` | **2** | `Han-1413141/dsh-cost-meter` (751★) y `ravikiranvm/aws-finops-mcp-server` (184★, **sin push desde 2025-06-11**). **Un falso cero por consulta larga:** el plano de costo existe y es enorme, pero no se autodescribe con esas palabras. Las consultas cortas lo devolvieron completo |
| `token counting stars:>=300` | **4** | De los cuatro, `simonw/ttok` (411★) es el único que cuenta tokens como propósito; `code2prompt` (7769★) y `prompt-tower` (395★, **AGPL-3.0**) son empaquetadores de contexto y `claude-counter` (2512★) **no tiene push desde 2026-03-21**. **Contar tokens es una función, no un producto** |
| Tope de gasto duro como repo propio | **ninguno con tracción** | La prensa técnica cita tres proyectos de tope duro de presupuesto: `ytp101/kilovolt` (**2★**, `NOASSERTION`), `llm0ai/llm0` (**7★**, MIT) y un "Tollgate" cuyo slug **no existe** en GitHub. **El tope de gasto duro no es un producto open source: es una feature que vive dentro de litellm, bifrost y new-api.** Cuarta confirmación de la tendencia 12 |
| `document ingestion agent stars:>=1000` | **0** | **Nuevo (pase 8).** El plano de contexto es **todo infraestructura pasiva: parsea, chunkea, indexa. Ningún agente decide qué ingerir, qué re-parsear cuando el parser mejora, ni qué documento quedó mal extraído.** Es la misma forma de brecha que el pase 7 encontró en costo (nada decide "esta tarea no vale lo que cuesta") y **es el lugar natural de un agente propio** |
| `extraccion documentos IA stars:>=20` | **0** | **Nuevo (pase 8).** Quinto pase consecutivo en que una consulta en español sobre este vertical devuelve cero. **El plano de contexto tampoco habla español**, y es el plano donde el idioma del documento es justamente el problema |
| `parser documentos español stars:>=10` | **0** | **Nuevo (pase 8).** Ídem con piso 10★ |
| `OCR español stars:>=50` | **0** | **Nuevo (pase 8).** Cero herramientas de OCR que se autodescriban en español con ≥50★, en una región donde el documento a digitalizar está en español o portugués |
| `pdf extraction stars:>=5000` | **4, uno vivo y permisivo** | **Nuevo (pase 8).** `zerox` (MIT, **muerto 18 meses**), `PDF-Extract-Kit` (**AGPL-3.0, muerto 23 meses**), `Parsr` (Apache-2.0, 8 meses sin push) y `firecrawl/pdf-inspector` (MIT, vivo). **La categoría buscada por su nombre obvio está casi toda muerta o copyleft; el trabajo vivo y permisivo vive bajo otras palabras** (`docling`, `markitdown`, `marker`) |
| `RAG evaluation retrieval quality stars:>=500` | **0 — falso cero** | **Nuevo (pase 8).** La consulta corta `ragas` devuelve `vibrantlabsai/ragas` con 16 406★ y Apache-2.0. **Segunda confirmación de la lección de método del pase 7: las consultas largas y descriptivas producen ceros falsos.** Se registra el falso cero junto con su corrección para que la lección quede en el archivo, no en la memoria del pase |
| Licencia de pesos en algún campo de la API | **ninguno** | **Nuevo (pase 8).** `marker` y `surya` reportan `Apache-2.0` en `license.spdx_id` y sus pesos son OpenRAIL-M con umbral de USD 5M. **No existe campo de API que exponga la licencia de los pesos**, así que ningún escáner automático de licencias —el que va a correr el cliente— la va a ver |
| Columnas de IA en el estándar FOCUS | **abiertas, no liberadas** | Identidad de modelo y consumo de tokens (#2018), tokens cacheados vs no cacheados (#2099) y tiers de procesamiento (#2437) siguen siendo **issues abiertos**; el PR de AI Model Billing (#2605) sigue abierto. **El vocabulario estándar para facturar tokens todavía no existe en una versión liberada** — se registra como brecha del *estándar*, no de los repos |
| `mutation testing agent stars:>=500` | **0** | **Nuevo (pase 9).** Nadie construyó un agente que decida *qué mutar*. La técnica que contesta "¿este test sirve?" existe y es permisiva, pero **la decisión sigue siendo manual** |
| `slopsquatting stars:>=10` | **8, el mayor con 34★** | **Nuevo (pase 9).** El modo de falla con nombre propio de esta era —el agente importa un paquete que no existe y alguien lo registra después— **no tiene herramienta con tracción**: `sloppy-joe` (34★), `slopcop` (16★), `slopcheck` (11★), `deployproof` (13★). **Quinta confirmación de la tendencia 12**: categoría real, vacío de producto, y la prensa lo llena con repos de dos dígitos. El chequeo que sí funciona hoy es `osv-scanner` sobre el lockfile |
| `hallucinated package stars:>=50` | **1** | **Nuevo (pase 9).** `Unclecheng-li/DeepSec` (518★, MIT), y no es específico del problema. Confirma lo anterior por el otro nombre de la misma cosa |
| `CRA cyber resilience act sbom stars:>=50` | **1, y es una awesome-list** | **Nuevo (pase 9).** `cra-compliance-lab/awesome-cra-compliance` (58★, `NOASSERTION`). **Un reglamento europeo con obligaciones de reporte vigentes desde el 2026-09-11 no tiene ni una herramienta open source con ≥50★ que lo nombre.** Es la brecha con fecha de vencimiento más clara que mide esta KB: ver `intel/market.md` → EMEA |
| `entrega continua agente stars:>=20` | **0** | **Nuevo (pase 9).** Sexto pase consecutivo con cero en español |
| `pruebas automaticas IA stars:>=20` | **0** | **Nuevo (pase 9).** Ídem |
| `cadena de suministro software stars:>=10` | **0** | **Nuevo (pase 9).** Ídem, con piso 10★ |
| `agente despliegue stars:>=10` | **0** | **Nuevo (pase 9).** Ídem |
| `SBOM español stars:>=5` | **0** | **Nuevo (pase 9).** Con piso **5★**. **El plano de entrega tampoco habla español, y es el plano donde el auditor del cliente sí lo hace** |
| `release agent stars:>=1000` / `test generation agent stars:>=1000` | **7 y 1 — todos colisión de keyword** | **Nuevo (pase 9).** `release agent` devuelve awesome-lists y un panel de ops; `test generation agent` devuelve **un repo de CAD**. **El falso positivo por colisión es tan peligroso como el falso cero**: una consulta que "devuelve resultados" puede no tener ninguno del dominio buscado |


### Pase 12 — el plano de legado y comprensión

| Consulta (con piso explícito) | Resultado | Lectura |
|---|---|---|
| `code knowledge graph stars:>=500` | **20** | El plano de **entender** está poblado y es nuevo: 9 de los 20 creados en 2026. |
| `legacy code comprehension stars:>=100` | **0** | …pero **no bajo ese nombre**. Misma lección del pase 11: el sustantivo angosto produce falsos ceros. |
| `mainframe modernization stars:>=100` | **2** | |
| `legacy modernization agent stars:>=50` | **2** | |
| `cobol java migration stars:>=50` | **0** | **La consulta literal de lo que el mercado compra: cero.** |
| `business rule extraction stars:>=50` | **0** | Extraer la regla de negocio del COBOL es el 80% del trabajo real. |
| `cobol documentation generator stars:>=10` | **0** | Con piso **10★**. |
| `behavioral equivalence testing migration stars:>=50` | **0** | **La brecha central del pase.** |
| `differential testing migration stars:>=100` | **0** | Segunda formulación, mismo cero. |
| `golden master testing stars:>=50` | **2** | La técnica correcta existe con otro nombre, y con 2 repos. |
| `mainframe agent mcp stars:>=10` | **0** | Nadie expuso el mainframe por MCP. |
| `cobol unit test stars:>=20` | **2** | Y el canónico (`cobol-check`) **está archivado**. |
| `cics jcl stars:>=20` / `rpg as400 stars:>=50` / `pl/i parser stars:>=10` | **3 / 3 / 1** | El resto del mundo legado prácticamente no existe en abierto. |
| `cobol stars:>=500` | **5** | Un curso (CC-BY-4.0), **un Minecraft**, un framework web, un wrapper dormido y una colisión. **Cero herramientas de modernización.** |
| `Legacy-Modernization-Agents` | **151** | Mayor: 234★. Segundo: 21★. **6 de los 20 primeros: 0★.** Un sample con 150 copias. |
| `cobol agente español stars:>=5` | **0** | **Séptimo pase consecutivo con cero en español.** |
| `legacy modernization portugues stars:>=1` | **0** | Con piso **1★**. Y Brasil es donde el problema tiene nombre y edad (ver `intel/market.md` → LATAM). |

---
*Ver también: `verticals/solutions.md` para plataformas verticales completas y
`compose/patterns.md` para las recetas que usan este plano de seguridad.*

## ♿ Accesibilidad: el substrato de motores — **sección nueva (pase 13)**

El plano no tenía ninguna mención en la KB (15 términos → 0 en 6.058 líneas). **16 repos reales,
verificados uno por uno**: existencia por `git ls-remote`, licencia **leída del archivo** en la
rama default correcta, y **último commit de la rama default** (no `pushed_at` — ver la nota de
método al final de esta sección).

### Capa 1 — Los motores de reglas (lo que decide si algo incumple)

| Repo | Licencia (del archivo) | ★ | Rama default, último commit | Rol |
|---|---|---|---|---|
| `dequelabs/axe-core` | **MPL-2.0** (15.920 B) | 7.906 | `develop` 2026-11-23 | El motor de facto. Casi todo lo demás del plano lo envuelve. |
| `dequelabs/axe-core-npm` | **MPL-2.0** | 742 | 2026-11-24 (`pushed_at`) | Integraciones CLI / WebdriverIO / Playwright de axe-core. |
| `IBMa/equal-access` | **Apache-2.0** | 788 | `main-4.x` 2026-11-13 | Checker de IBM con su propio set de reglas. Default branch **no es `main`**. |
| `Siteimprove/alfa` | **MIT** | 135 | `main` 2026-10-29 | Motor construido **sobre las reglas W3C ACT**. La licencia más permisiva de la capa. |
| `squizlabs/HTML_CodeSniffer` | BSD-3-Clause | 1.148 | `master` **2022-08-15** | Motor histórico. **Mainline muerto hace más de 4 años** (`pushed_at` dice 2024-01-07: 17 meses de divergencia). |
| `Asqatasun/Asqatasun` | AGPL-3.0 | 241 | `master` **2022-12-19** | "El líder opensource en a11y desde 2007". **El espejo de GitHub está congelado**; la actividad está en GitLab. Copyleft fuerte: no es base de producto. |
| `qualweb/core` | ISC (735 B) | 12 | `master` 2024-12-30, **ARCHIVADO** | ISC es ideal para Globant y **el repo está archivado**. Útil como referencia de reglas, no como dependencia. |

### Capa 2 — Los runners y los gates de CI (lo que lo corre en el pipeline)

| Repo | Licencia | ★ | Rama default, último commit | Rol |
|---|---|---|---|---|
| `GoogleChrome/lighthouse` | **Apache-2.0** | 31.223 | `main` 2026-11-25 | El más estrellado del plano. En Chrome DevTools y en CI. a11y es una de sus categorías, no toda su superficie. |
| `pa11y/pa11y` | LGPL-3.0 | 4.605 | `main` 2026-11-01 | El runner CLI clásico. **LGPL-3.0: enlazable, pero hay que saberlo antes de empaquetar.** |
| `pa11y/pa11y-ci` | LGPL-3.0 | 649 | `main` 2026-11-01 | Gate multi-URL para CI. |
| `jsx-eslint/eslint-plugin-jsx-a11y` | **MIT** | 3.632 | `main` 2026-01-03 | El turno más a la izquierda que existe: falla en el lint, antes del navegador. 11 meses sin commit en mainline. |
| `microsoft/accessibility-insights-web` | **MIT** | 966 | `main` 2026-11-03 | Assessments **guiados**: ataca justamente la parte que no se automatiza. |

### Capa 3 — El ensamble (la capa que vuelve comparable lo que dicen los motores)

**Es la capa que resuelve el problema real del plano** —cada motor reporta distinto, y un cliente
quiere *un* número— y es **MIT**, y la banca la paga un cliente, no una fundación:

| Repo | Licencia | ★ | Rama default, último commit | Rol |
|---|---|---|---|---|
| `jrpool/testaro` | **MIT** (© 2021–2025 **CVS Health**) | n/d (422 en la API) | `main` **2026-11-28** | **1.300 pruebas de 12 motores, reporte normalizado.** v78.9.0. |
| `jrpool/testilo` | **MIT** (© 2024 **CVS Health**) | 2 | `main` 2026-08-30 | Prepara los jobs y procesa los reportes de Testaro. v52.1.21. |
| `Andersseen/ally` | **Apache-2.0** | 0 | `main` 2026-09-12 | axe-core + Equal Access + Alfa + QualWeb + teclado → normaliza, deduplica, puntúa. |
| `act-rules/act-rules.github.io` | **W3C Software and Document License** | 171 | `develop` 2026-10-26 | Las **reglas ACT**: el denominador común que hace comparables a los motores. |

### Capa 4 — Documentos y el expediente de conformidad (la capa que la EAA activa y que casi nadie mira)

| Repo | Licencia | ★ | Rama default, último commit | Rol |
|---|---|---|---|---|
| `veraPDF/veraPDF-library` | **MPL-2.0 *o* GPL-3.0** (doble, dos archivos) | 353 | `integration` 2026-11-17 | Validación **PDF/UA** 1 y 2. La API reporta sólo GPL-3.0 y **esconde la opción usable**. |
| `GSA/openacr` | **CC0-1.0** + datos W3C (ver abajo) | 130 | `main` **2024-03-12** | Formato abierto de **ACR/VPAT**. **El mainline está muerto hace más de 2 años y medio.** |
| `nvaccess/nvda` | **GPL-2.0-or-later con dos excepciones** (`copying.txt`, 53.407 B) | 2.698 | `master` 2026-11-27 | El lector de pantalla libre. **Es el oráculo contra el que se prueba, no una dependencia que se enlaza** — esa distinción es la que vuelve irrelevante su GPL en un engagement. |

### ⚠️ Nota de método del pase 13 — **tres mediciones que cambian lo que esta KB puede afirmar**

1. **`pushed_at` no es actividad de la rama default, y acá hay un récord.** `GSA/openacr` reporta
   `pushed_at` **2026-05-18** y su rama default tiene el último commit en **2024-03-12**:
   **26 meses de divergencia**, el triple del récord anterior de esta familia de KBs (9 meses,
   pase 8 de `retail-kb`). Es la herramienta **oficial del gobierno de EE.UU.** para el expediente
   de conformidad, y su mainline está muerto. Todas las fechas de esta sección son **de la rama
   default leída en un clon**, salvo `axe-core-npm`, marcada como `pushed_at`.
2. **Una licencia puede ser una *mezcla* declarada, y es una forma nueva.** `GSA/openacr`
   (`LICENSE.md`, 2.628 B) dice textualmente que el proyecto es **una mezcla**: obra del gobierno
   de EE.UU. en **dominio público + CC0 1.0** para todo, **excepto** los archivos de datos de
   **WCAG 2.0 y 2.1 embebidos**, que quedan bajo la **W3C Software and Document Notice and
   License**. **Regla que generaliza a las doce industrias:** toda herramienta que **embebe el texto
   de un estándar** hereda la licencia del cuerpo de estándares **sobre esos datos**, aunque el
   código sea dominio público. Vale igual para GS1 en `retail-kb` y para cualquier KB de
   cumplimiento.
3. **Un `LICENSE` de 83 bytes es un puntero, no una licencia.** `act-rules/act-rules.github.io`
   tiene un `LICENSE.md` de **83 B** cuyo contenido es *"W3C COMMUNITY CONTRIBUTOR LICENSE AGREEMENT
   (CLA) [Learn More](./pages/license.md)"*. El destino (1.911 B) es la **W3C Software and Document
   Notice and License**, que es permisiva. El `NOASSERTION` de la API es aquí **defendible** —no es
   una licencia SPDX estándar— pero **sí existe una licencia y sí es usable**.

---

## Pase 14 (2026-11-29) — fundaciones del **gobierno del dato**

**La estructura de licencia de este plano, medida: el piso es el tramo más limpio que ha medido
esta KB.** Dieciocho piezas de substrato, Apache-2.0 íntegra (11.3 kB) o MIT en casi todas, y
`NOASSERTION` casi siempre falso. El problema no está abajo.

### Linaje y catálogo — el substrato permisivo

| Repo | ★ | Forks | Licencia | Último push | Papel |
|---|---|---|---|---|---|
| [open-metadata/OpenMetadata](https://github.com/open-metadata/OpenMetadata) | 15.903 | 2.551 | Apache-2.0 (11.356 B) | 2026-11-29 | Catálogo + linaje + calidad + glosario en un solo producto. El más completo del plano |
| [datahub-project/datahub](https://github.com/datahub-project/datahub) | 13.035 | 3.757 | Apache-2.0 (11.365 B) | 2026-11-29 | Catálogo de metadatos de origen LinkedIn; el de ecosistema de conectores más grande |
| [unitycatalog/unitycatalog](https://github.com/unitycatalog/unitycatalog) | 3.593 | 711 | Apache-2.0 | 2026-11-26 | Catálogo abierto multiformato (Databricks). Gobierno de tabla **y** de modelo/función |
| [apache/gravitino](https://github.com/apache/gravitino) | 3.443 | 1.006 | Apache-2.0 | 2026-11-29 | "Lago de metadatos" federado; proyecto Apache de alto nivel. Origen APAC (Datastrato) |
| [OpenLineage/OpenLineage](https://github.com/OpenLineage/OpenLineage) | 2.791 | 580 | Apache-2.0 | 2026-11-29 | **El estándar de linaje**, no un producto: spec + integraciones. Proyecto LF AI & Data |
| [MarquezProject/marquez](https://github.com/MarquezProject/marquez) | 2.316 | 415 | Apache-2.0 | 2026-11-23 | Implementación de referencia de OpenLineage (servidor + UI) |
| [apache/atlas](https://github.com/apache/atlas) | 2.164 | 912 | Apache-2.0 | 2026-11-27 | Gobierno del mundo Hadoop. Vivo, pero su gravedad es legado |
| [opendatadiscovery/odd-platform](https://github.com/opendatadiscovery/odd-platform) | 1.442 | 151 | Apache-2.0 | 2026-10-19 | Descubrimiento + linaje, ligero. EMEA |
| [odpi/egeria](https://github.com/odpi/egeria) | 924 | 266 | Apache-2.0 | 2026-11-28 | Metadatos **federados entre organizaciones** — el único del plano pensado para cruzar fronteras de empresa |

> **Baja a registrar: el pionero del tramo está archivado.**
> [amundsen-io/amundsen](https://github.com/amundsen-io/amundsen) — 4.781 ★, 958 forks,
> Apache-2.0 — **ARCHIVADO**, último push 2026-09-10. Fue el catálogo de referencia (origen Lyft).
> Cuarto cadáver de consolidación que anota esta KB, y el primero en el plano del dato. **Un
> encargo que lo encuentre en un stack heredado está ante una migración, no ante una opción.**

### Contrato de dato — el tramo más joven y el más limpio

| Repo | ★ | Licencia | Último push | Papel |
|---|---|---|---|---|
| [bitol-io/open-data-contract-standard](https://github.com/bitol-io/open-data-contract-standard) | 1.255 | Apache-2.0 | 2026-11-17 | **ODCS**, el estándar de contrato de dato de LF AI & Data. La especificación con gobierno neutral |
| [datacontract/datacontract-cli](https://github.com/datacontract/datacontract-cli) | 1.118 | **MIT** | 2026-11-26 | La herramienta: valida, testea y genera desde un contrato. EMEA (Alemania) |
| [paypal/data-contract-template](https://github.com/paypal/data-contract-template) | 493 | Apache-2.0 | — | La plantilla que PayPal liberó; el antecedente corporativo de ODCS |
| [datacontract/datacontract-specification](https://github.com/datacontract/datacontract-specification) | 421 | **MIT** | 2026-10-03 | La especificación que implementa el CLI |

### Calidad y validación

| Repo | ★ | Licencia | Último push | Nota |
|---|---|---|---|---|
| [unionai-oss/pandera](https://github.com/unionai-oss/pandera) | 4.540 | **MIT** (1.071 B) | 2026-11-24 | Validación declarativa de dataframes. **La más permisiva del tramo y está viva** |
| [awslabs/deequ](https://github.com/awslabs/deequ) | 3.663 | Apache-2.0 | 2026-10-20 | Calidad a escala sobre Spark (AWS) |
| [elementary-data/elementary](https://github.com/elementary-data/elementary) | 2.439 | Apache-2.0 | 2026-11-27 | Observabilidad de dato **nativa de dbt** |
| [capitalone/DataProfiler](https://github.com/capitalone/DataProfiler) | 1.601 | Apache-2.0 | 2026-11-17 | Perfilado + detección de PII. Capital One |
| [great-expectations/great_expectations](https://github.com/great-expectations/great_expectations) | n/d | Apache-2.0 (11.357 B, rama `develop`) | — | El framework de expectativas de referencia. **★ no medible: el índice de `search` devuelve 422 para este repo** (ver nota de canal) |
| [ydataai/ydata-profiling](https://github.com/ydataai/ydata-profiling) | n/d | **MIT** (1.133 B, rama `master`) | — | Perfilado automático de dataset. **★ no medible por el mismo 422** |

### Orquestación, transformación y lago (sobre lo que se apoya todo lo anterior)

| Repo | ★ | Licencia | Último push |
|---|---|---|---|
| [apache/airflow](https://github.com/apache/airflow) | 47.735 | Apache-2.0 | 2026-11-29 |
| [PrefectHQ/prefect](https://github.com/PrefectHQ/prefect) | 24.256 | Apache-2.0 | 2026-11-28 |
| [dagster-io/dagster](https://github.com/dagster-io/dagster) | 16.488 | Apache-2.0 | 2026-11-25 |
| [trinodb/trino](https://github.com/trinodb/trino) | 13.554 | Apache-2.0 | 2026-11-28 |
| [apache/iceberg](https://github.com/apache/iceberg) | 9.460 | Apache-2.0 | 2026-11-29 |
| [delta-io/delta](https://github.com/delta-io/delta) | 9.086 | Apache-2.0 | 2026-11-29 |
| [apache/hudi](https://github.com/apache/hudi) | 6.397 | Apache-2.0 | 2026-11-29 |
| [dbt-labs/dbt-core](https://github.com/dbt-labs/dbt-core) | n/d | Apache-2.0 (11.343 B) | — (★ no medible: 422 de índice) |

**Las ocho piezas de orquestación y lago son Apache-2.0 íntegra, sin excepción y sin carve-out.**
Es el tramo sobre el que un encargo puede construir sin preguntar nada a nadie.

### Defecto de canal nuevo, y corrige una regla de esta KB

**Un `422` de `search/repositories` con `repo:owner/name` NO es evidencia de que el repo no exista.**
Tres repos canónicos del plano —`dbt-labs/dbt-core`, `great-expectations/great_expectations`,
`ydataai/ydata-profiling`— devuelven *"the listed users and repositories cannot be searched either
because the resources do not exist or you do not have permission to view them"*, y los tres
**resuelven por `git ls-remote` y sirven su `LICENSE` por `raw.githubusercontent.com`**. Buscarlos
por nombre es peor: `great expectations data quality` devuelve **tutoriales de 23–34 ★ y ningún
repo canónico**. Un censo que tratara el 422 como cero habría declarado vacío el tramo de calidad
de dato, que es justamente el más poblado.

**Y confirma la nota del pase 13 sobre `curl`:** `curl -sI https://github.com/...` devuelve **403
para todos los repos** vía el proxy de esta sesión, así que el verificador que pide el manual no
funciona aquí. Lo que **sí** funciona, y es lo que se usó para las 60 URLs de este pase:
`git ls-remote` para existencia y `raw.githubusercontent.com` para leer licencias por bytes
(HTTP 200 en todos los casos probados).

---

## Pase 15 (2026-11-29) — fundaciones del plano **post-cuántico**: el tier más sano que ha medido esta KB

Todas las filas: existencia confirmada por `git ls-remote`, **fecha = HEAD de la rama por defecto**
(no `pushed_at` — el defecto que `technology-kb` p13 midió en 26 meses), licencia **leída en bytes**
con el clasificador que **prueba Mozilla ANTES que Affero**. **★ = `n/d`** porque `gh api` está
bloqueado para terceros en esta sesión.

### Capa 1 — Algoritmos y librerías (**11 de 13 permisivas, CERO copyleft en el núcleo**)

| Repo | Licencia (bytes leídos) | HEAD rama def. | ★ | Para qué sirve |
|---|---|---|---|---|
| [open-quantum-safe/liboqs](https://github.com/open-quantum-safe/liboqs) | **MIT** (`LICENSE.txt` 1.324 B) | 2026-11-24 | n/d | La librería de referencia del plano, v0.16.0. **Componentes internos con licencia distinta** (`mlkem-native_*` = MIT **o** Apache-2.0 **o** ISC; `falcon/pqclean_*_aarch64` = Apache-2.0): el raíz es MIT, el árbol es mixto. Proyecto de la **PQCA / Linux Foundation** |
| [open-quantum-safe/oqs-provider](https://github.com/open-quantum-safe/oqs-provider) | **MIT** (1.169 B) | 2026-11-24 | n/d | Provider de OpenSSL 3 que mete PQC en TLS sin tocar la app. **Es la pieza que hace el híbrido X25519MLKEM768 sin escribir cripto** |
| [open-quantum-safe/liboqs-python](https://github.com/open-quantum-safe/liboqs-python) | **MIT** (1.079 B) | — | n/d | Binding Python |
| [open-quantum-safe/liboqs-java](https://github.com/open-quantum-safe/liboqs-java) | **MIT** (`LICENSE` 1.072 B) | — | n/d | Binding Java. **Rama por defecto `master`**, no `main` |
| [open-quantum-safe/profiling](https://github.com/open-quantum-safe/profiling) | **MIT** (1.074 B) | — | n/d | Medición de coste: el dato que falta en toda conversación de rendimiento PQC |
| [pq-code-package/mlkem-native](https://github.com/pq-code-package/mlkem-native) | **Apache-2.0** íntegra (16.119 B) | 2026-11-26 | n/d | **ML-KEM (FIPS 203)**. Sucesor designado de PQClean para KEM |
| [pq-code-package/mldsa-native](https://github.com/pq-code-package/mldsa-native) | **Apache-2.0** íntegra (16.152 B) | 2026-11-28 | n/d | **ML-DSA (FIPS 204)**. Sucesor designado para firma |
| [pq-code-package/slhdsa-c](https://github.com/pq-code-package/slhdsa-c) | **Apache-2.0** íntegra (13.441 B) | 2026-11-04 | n/d | **SLH-DSA (FIPS 205, ex-SPHINCS+)**. La firma hash-based, la apuesta conservadora |
| [openssl/openssl](https://github.com/openssl/openssl) | **Apache-2.0** (10.175 B) | 2026-11-26 | n/d | **Fichero CORTO sin `APPENDIX`, NO una Apache recortada**: `grep -c APPENDIX` = 0 y el resto es el texto estándar = **concesión completa**. Es el matiz que `retail-kb` p10 midió en `dpp-core` (10.786 B) — **un Apache corto no es un Apache con alcance limitado**. Rama `master` |
| [bcgit/bc-java](https://github.com/bcgit/bc-java) | **MIT** (`LICENSE.md` 1.171 B) | 2026-11-20 | n/d | Bouncy Castle: la vía PQC del mundo Java/JVM, donde está el backend bancario de LATAM e Iberia |
| [aws/aws-lc](https://github.com/aws/aws-lc) | **Apache-2.0 O ISC** (agregado de 20.338 B) | 2026-11-28 | n/d | **LEER LA NOTA DE ABAJO: el clasificador por palabras clave dice «GPL» y es FALSO.** Fork de BoringSSL ← OpenSSL. Código nuevo Apache-2.0 **o** ISC; integra `mlkem-native`/`mldsa-native` |
| [cloudflare/circl](https://github.com/cloudflare/circl) | **BSD-3** (3.028 B) | 2026-11-16 | n/d | La librería Go del plano |
| [randombit/botan](https://github.com/randombit/botan) | **BSD-2** (`license.txt` **minúscula** 1.311 B) | **2026-11-29 (el día del pase)** | n/d | C++. El nombre del fichero en minúscula es el defecto de grafía que ya quemó a esta KB en NVDA y WordPress: **`raw` distingue mayúsculas** |

### Capa 2 — Inventario criptográfico y **CBOM** (el estándar es Apache-2.0; la herramienta, una)

| Repo | Licencia (bytes leídos) | HEAD rama def. | Ficheros | Para qué sirve |
|---|---|---|---|---|
| [cbomkit/sonar-cryptography](https://github.com/cbomkit/sonar-cryptography) | **Apache-2.0** íntegra (11.365 B) | 2026-11-23 | **1.872** | **El motor real del descubrimiento.** Plugin de Sonar que detecta criptografía en **Java y Python — y SÓLO en esos dos**, lo que define el punto ciego de todo el tier |
| [cbomkit/cbomkit](https://github.com/cbomkit/cbomkit) | **Apache-2.0** íntegra (11.365 B) | 2026-11-20 | 237 | El toolset que envuelve al plugin: escanea repos git y emite **CBOM CycloneDX**, con visor |
| [CycloneDX/specification](https://github.com/CycloneDX/specification) | **Apache-2.0** íntegra (11.341 B) | 2026-11-19 | 1.080 | **El estándar, y es permisivo**: CBOM es extensión de CycloneDX, soporte criptográfico nativo desde **1.6**, publicado como **ECMA-424**. Rama `master` |
| [lashlux96/cbom-scout](https://github.com/lashlux96/cbom-scout) | **MIT** (842 B) | 2026-10-31 | 23 | CLI Python que **siempre** escribe un CBOM CycloneDX. Tiene `--fail-on-vulnerable` (exit 1 ante cripto Shor-vulnerable) = **el gate de CI ya hecho**. Pequeño pero es la pieza de pipeline |

### Capa 3 — Listas y referencia

| Repo | Licencia (bytes leídos) | HEAD rama def. | Nota |
|---|---|---|---|
| [bro256/Awesome-PQC-Resources](https://github.com/bro256/Awesome-PQC-Resources) | **MIT** (1.067 B) | 2026-11-24 | 2 ficheros, pero con licencia explícita |
| [veorq/awesome-post-quantum](https://github.com/veorq/awesome-post-quantum) | **SIN fichero de licencia en la raíz** (`ls-tree` = sólo `README.md`) | 2026-11-01 | La lista más citada, de JP Aumasson. Rastrea migraciones de AWS, Cloudflare, Google Cloud, Meta, Red Hat. **Se cita, no se redistribuye** |

### Capa 0 — **El muerto que dejó mapa**, y es un modelo para toda la red

| Repo | Licencia | HEAD rama def. | Estado |
|---|---|---|---|
| [PQClean/PQClean](https://github.com/PQClean/PQClean) | **SIN licencia en la raíz** (`ls-tree` = `BADGES.md`, `CONTRIBUTING.md`, `README.md`, `SECURITY.md`); el licenciamiento es **por esquema**, en subdirectorios | 2026-08-04, rama `master` | **RETIRADO Y ARCHIVADO EN SÓLO LECTURA** |
| [rustpq/pqcrypto](https://github.com/rustpq/pqcrypto) | **SIN licencia en la raíz** | 2026-09-16 | La vía Rust. Vivo, pero sin concesión declarada en raíz |

> **PQClean es el primer proyecto muerto de esta red que responde él mismo la pregunta
> «¿hay un hermano `-core`/`-native`?».** Su README lleva un **mapa de sucesión por algoritmo**:
> ML-KEM → [`mlkem-native`](https://github.com/pq-code-package/mlkem-native), ML-DSA →
> [`mldsa-native`](https://github.com/pq-code-package/mldsa-native), SLH-DSA →
> [`slhdsa-c`](https://github.com/pq-code-package/slhdsa-c), cobertura amplia →
> [`liboqs`](https://github.com/open-quantum-safe/liboqs), más punteros para Falcon/FN-DSA, HQC y
> Classic McEliece. Y añade el aviso que ningún repo se pone: *«list reflects the landscape at
> archival time and may go stale»*. **Regla: antes de declarar muerto un proyecto, LEER SU README —
> a veces el mapa ya está escrito.**
>
> **Y el defecto que esconde:** PQClean **no tiene licencia en la raíz** porque licencia por esquema.
> Un filtro de licencia-en-raíz puntúa como *sin licencia* **la colección de implementaciones de
> referencia más citada del plano**. Tres repos del plano comparten la forma (PQClean,
> `rustpq/pqcrypto`, `veorq/awesome-post-quantum`).

### ⚠️ OCTAVA FORMA DEL DEFECTO DE LICENCIA — **CEGUERA A LA NEGACIÓN** (`aws/aws-lc`)

El clasificador por bytes de esta KB —el que cinco pases han ido afinando contra el badge y contra
`NOASSERTION`— **clasificó `aws/aws-lc` como GPL**. Es falso, y la causa es nueva: **la única
aparición de GPL en el fichero es la frase que lo RECHAZA.** Líneas 123-126:

> *«The Jitter Entropy library is dual-licensed under a BSD-style license and the GNU General Public
> License Version 2. **Amazon expressly elects to distribute the package under the 3-Clause BSD
> License and NOT under GNU General Public License Version 2.**»*

Las siete formas anteriores eran sobre **dónde vive** el texto (badge que apunta a nada,
`NOASSERTION` que esconde algo permisivo, Apache **modificada**, SPDX **parcial** de un dual,
licencia que **depende de la rama**…). Esta octava es sobre **la polaridad**: el texto nombra una
licencia **para descartarla**, y un matcher de tokens lee el rechazo como adopción.

**REGLA, y hay que copiarla a las doce industrias: UN CLASIFICADOR DE LICENCIAS DEBE LEER LA FRASE,
NO EL TOKEN.** Antes de clasificar cualquier acierto de copyleft, comprobar en ±2 líneas si hay
negación (`NOT under`, `expressly elects`, `except`, `does not apply`, `is not licensed under`).
Sin eso se descarta **una librería que trae ML-KEM y que commiteó el día anterior al pase**.

**Y la causa de fondo, que generaliza:** el `LICENSE` de 20.338 B de `aws-lc` **no es una concesión,
es la NARRATIVA de un linaje de forks** (`aws-lc` ← BoringSSL ← OpenSSL) que nombra ISC, Apache-2.0,
SSLeay, BSD-3, MIT y GPL-2(rechazada), cada una para una parte del árbol. **Un fichero de licencia
largo en un fork es un MAPA, no una concesión: se parsea por secciones, no por palabras clave.**

---

## Pase 16 (2026-11-30) — fundaciones del plano **i18n/l10n**, en cinco capas

**La estructura del plano es la más nítida que ha medido esta KB, y se lee en una frase:** *la capa
que define CÓMO se dice algo es permisiva sin excepción; la capa que un estudio DESPLEGARÍA para un
cliente es la única que no lo es.* 45 slugs resueltos por `ls-remote`, licencia leída de los bytes.

### Capa A — formato de mensaje y datos de locale: **9 repos, 9 permisivos, CERO copyleft**

Es el estándar además del código, igual que CycloneDX en el plano PQC del p15.

| Repo | Licencia (bytes) | ★ | Push | Papel |
|---|---|---|---|---|
| [unicode-org/icu](https://github.com/unicode-org/icu) | **Unicode-3.0** (`SPDX-License-Identifier` **declarado en el propio fichero**, línea 41) | 3.656 | **2026-11-30** | `MessageFormat`, colación, calendarios, transliteración. La base de todo lo demás |
| [unicode-org/cldr](https://github.com/unicode-org/cldr) | **Unicode-3.0** (SPDX en fichero; el cuerpo *parece* MIT y por eso la API lo da `NOASSERTION`) | 1.174 | **2026-11-30** | Reglas de **plural** y de género por idioma. Sin esto, el plural se cablea a mano y se rompe en polaco, árabe y ruso |
| [formatjs/formatjs](https://github.com/formatjs/formatjs) | **MIT POR PAQUETE** — **no hay LICENSE en la raíz**; `packages/intl/LICENSE.md` sí es MIT | **14.757** | **2026-11-30** | El repo más grande del plano. Implementa ICU MessageFormat en JS |
| [i18next/i18next](https://github.com/i18next/i18next) | **MIT** (1.082 B) | 8.668 | 2026-11-27 | El *runtime* de facto en JS |
| [lingui/js-lingui](https://github.com/lingui/js-lingui) | **MIT** (1.109 B) | 5.941 | 2026-11-19 | Extracción de mensajes en tiempo de compilación |
| [intlify/vue-i18n](https://github.com/intlify/vue-i18n) | **MIT** (1.108 B) | 2.721 | **2026-11-30** | i18n de Vue |
| [projectfluent/fluent](https://github.com/projectfluent/fluent) | **Apache-2.0** íntegra (11.358 B) | 1.698 | 2026-03-21 | La alternativa de Mozilla a gettext: la **asimetría** (una lengua necesita 3 formas donde otra necesita 1) es de primera clase |
| [projectfluent/python-fluent](https://github.com/projectfluent/python-fluent) | **Apache-2.0 POR REFERENCIA** — 559 B: es el **AVISO** del APPENDIX usado como LICENSE, no el texto | 246 | 2026-06-01 | Implementación Python de Fluent |
| [python-babel/babel](https://github.com/python-babel/babel) | **BSD-3-Clause** (1.531 B) | 1.472 | 2026-11-29 | gettext + datos CLDR para Python |

### Capa B — filtros, segmentación e intercambio (XLIFF/TMX): **y el incumbente NO está en GitHub**

| Repo | Licencia (bytes) | ★ | Push | Papel |
|---|---|---|---|---|
| **[okapiframework/okapi](https://gitlab.com/okapiframework/okapi)** *(GitLab, **no** GitHub)* | **Apache-2.0** íntegra (11.372 B, con APPENDIX) | 10 ★ / **20 forks** | **2026-11-25** | **La pieza más reutilizable del plano para un estudio**: filtros de ~50 formatos a XLIFF, segmentación SRX, TMX, *pipelines* de conversión. Apache-2.0 y mantenido |
| [translate/translate](https://github.com/translate/translate) *(Translate Toolkit)* | **GPL-3.0** (34.509 B) — **§13 menciona Affero: es cláusula de compatibilidad, NO es AGPL** | 988 | **2026-11-30** | Conversores PO/XLIFF/TS/properties. El *motor* bajo Weblate y Pootle |
| [translate/amagama](https://github.com/translate/amagama) | **GPL-3.0** (35.147 B) | 91 | **2026-11-30** | Servidor de **memoria de traducción** con búsqueda por similitud |

**El hallazgo metodológico de la capa B, y va contra el propio *brief*:** las dos herramientas
históricas del sector **no son repos de GitHub**. Okapi vive en **GitLab** (y ahí sí se obtienen
estrellas y forks). `omegat-org/omegat` —el slug que **Wikidata** publica como repositorio fuente de
OmegaT— **no lo sirve GitHub**; OmegaT se desarrolla en **SourceForge** bajo **GPL-3.0**. Un método
de investigación que busque *«github trending»* **omite la capa incumbente de esta industria por
construcción** (tendencia 65).

**Conflicto resuelto leyendo los bytes:** la página de Okapi declara **LGPL** y su FAQ declara
**Apache-2.0**. El fichero `LICENSE` de la rama `main` es **Apache-2.0 íntegra con APPENDIX
(11.372 B)**: **gana la FAQ, la web está rancia.** No se resolvió por autoridad de la fuente sino
por lectura del artefacto.

### Capa C — motores y modelos de traducción automática: **la capa donde la licencia se parte en dos**

| Repo | Licencia (bytes) del **código** | ★ | Push | Nota |
|---|---|---|---|---|
| [OpenNMT/OpenNMT-py](https://github.com/OpenNMT/OpenNMT-py) | **MIT** (1.071 B) | 7.023 | 2025-10-14 | El *framework* NMT clásico. Sin commits en ~14 meses |
| [argosopentech/argos-translate](https://github.com/argosopentech/argos-translate) | **MIT** (1.085 B) | 6.701 | 2026-11-28 | Traducción offline sobre CTranslate2. **El camino permisivo más corto a MT local** |
| [Helsinki-NLP/Opus-MT](https://github.com/Helsinki-NLP/Opus-MT) | **MIT** (1.064 B) | 882 | 2026-02-23 | >1.500 pares de idiomas. Pesos citados como **CC-BY-4.0** (secundario) |
| [Helsinki-NLP/OPUS-MT-train](https://github.com/Helsinki-NLP/OPUS-MT-train) | **MIT** (1.064 B) | 405 | 2026-01-17 | Recetas de entrenamiento |
| [AI4Bharat/IndicTrans2](https://github.com/AI4Bharat/IndicTrans2) | **MIT** (1.129 B) | 501 | 2025-10-03 | **Las 22 lenguas constitucionales de la India.** Corpus BPCC abierto |
| [aisingapore/sealion](https://github.com/aisingapore/sealion) | **NO HAY FICHERO DE LICENCIA** (8 nombres probados, 404 todos) | 428 | 2026-11-24 | LLM multilingüe del Sudeste Asiático. **Su README dice que la licencia depende del modelo base y que hay que mirar cada model card** — ver tendencia 60 |
| [mozilla/translations](https://github.com/mozilla/translations) | **MPL-2.0** (16.725 B) | 384 | 2026-11-27 | *Pipeline* de los modelos de traducción de Firefox |
| [browsermt/bergamot-translator](https://github.com/browsermt/bergamot-translator) | **MPL-2.0** (16.725 B) | 575 | 2024-05-12 | Motor WASM de traducción **en el navegador** |
| [facebookresearch/stopes](https://github.com/facebookresearch/stopes) | **MIT** (1.070 B) | 316 | 2026-08-16 | *Pipelines* de minería de corpus de NLLB |
| [facebookresearch/fairseq](https://github.com/facebookresearch/fairseq) | **MIT** (1.086 B) — **ARCHIVADO** | 32.209 | 2025-09-30 | El código de entrenamiento de **NLLB-200** vive en un repo **archivado** |
| [nidhaloff/deep-translator](https://github.com/nidhaloff/deep-translator) | **Apache-2.0** (11.350 B) | 2.048 | 2024-07-23 | Fachada sobre traductores de terceros |

### Capa D — evaluación: **la capa que decide si el agente sirve, y es toda Apache-2.0**

| Repo | Licencia (bytes) | ★ | Push | Papel |
|---|---|---|---|---|
| [Unbabel/COMET](https://github.com/Unbabel/COMET) | **Apache-2.0** (9.694 B) | 792 | 2026-04-21 | Estimación de calidad neuronal, estándar de facto. **Con referencia y sin ella (QE)** |
| [mjpost/sacrebleu](https://github.com/mjpost/sacrebleu) | **Apache-2.0** (11.357 B) | 1.266 | 2026-08-20 | BLEU/chrF **reproducible**: existe porque el BLEU casero no era comparable entre papers |
| [google-research/metricx](https://github.com/google-research/metricx) | **Apache-2.0** (11.358 B) | 154 | 2026-07-02 | Métrica aprendida; en estudios de 2026 empata o supera a COMET en correlación con humanos |

### Capa E — la capa muerta, renombrada y fuera de plataforma

| Slug | Estado medido | Lectura |
|---|---|---|
| `omegat-org/omegat` | **No servido por GitHub** (401, igual que el control inexistente) | Lo publica **Wikidata** como repositorio fuente. Una base de datos **legible por máquinas** entrega un slug que no resuelve: peor que el artículo de DEV.to del p15, porque lo consume software |
| [Unbabel/Tower](https://github.com/Unbabel/Tower) | **MIT-0**, **0 ★**, push **2024-10-11** | El «Tower» que citan todos los comparativos **son los pesos en HuggingFace**, no este repo. Quien enlace este slug como *el* proyecto Tower enlaza un cascarón |
| [translate/pootle](https://github.com/translate/pootle) | **GPL-3.0**, 1.501 ★, push **2024-08-26** | **Su propio README lleva el mapa de sucesión**: *«Maintainers needed… Until then, users can use Weblate as an alternative.»* Segunda vez que se cumple la regla de p15: **leer el README antes de declarar muerto un proyecto** |

> **Límite del instrumento, dicho con precisión porque corrige a los pases anteriores:** en esta
> sesión `git ls-remote` devuelve **401 tanto para un repo inexistente como para uno que el proxy no
> sirve** —se comprobó con un control (`gmilano/zzz-does-not-exist-99`) que da el **mismo** 401 que
> `omegat-org/omegat`. Por tanto **«no resuelve» NO equivale a «borrado»**: significa *«no es un
> repo público de GitHub servible desde aquí»*. Los seis «slugs muertos» del p15 y los seis de
> travel p10 **se declararon con este mismo instrumento** y merecen esa matización.

## Pase 17 (2026-11-30) — el plano del aviso: **todo el mundo construyó el LECTOR y el CRA obliga a ESCRIBIR**

**La estructura del plano, medida y no supuesta.** Se resolvieron **43 repositorios** por
`search/repositories` con `q=repo:OWNER/NAME` y se leyó **cada licencia del ARCHIVO en la rama por
defecto real** (no del campo de la API, y no suponiendo `main`). El resultado es una asimetría de dos
órdenes de magnitud entre dos capas que hacen cosas opuestas:

| Capa | Qué hace | Techo de estrellas | Quién la construyó |
|---|---|---|---|
| **PRODUCCIÓN del aviso** (autoría, validación, distribución CSAF) | **Escribir** un aviso legible por máquina | **131 ★** | Gobiernos: BSI alemán, CISA |
| **CONSUMO del aviso** (escáneres, bases de datos) | **Leer** avisos ajenos | **13 378 ★** | Comunidad y grandes plataformas |

> 🔴 **Ratio ≈100:1 a favor del lector.** El reglamento que entró en vigor el **2026-09-11** no pide
> leer: pide **emitir** un aviso y **presentar** un reporte. **La capa que la ley obliga a usar es la
> que el open source no construyó**, y la poca que existe la escribió un Estado.

### Capa A — producción del aviso (CSAF 2.0): permisiva, viva y diminuta

| Repo | Licencia (del archivo, bytes) | ★ | Push | Rol |
|---|---|---|---|---|
| [cisagov/CSAF](https://github.com/cisagov/CSAF) | **sin archivo de licencia** (campo `NOASSERTION`; README no declara términos) | 131 | 2026-11-30 | Avisos IT/OT de CISA publicados en CSAF 2.0. **El más estrellado de la capa, y no declara licencia.** Rama por defecto `develop`, no `main` |
| [gocsaf/csaf](https://github.com/gocsaf/csaf) | **Apache-2.0** (+ MIT en partes) — **declarada por convención REUSE/SPDX**, ver trampa abajo | 73 | 2026-11-30 | *Trusted provider*, *checker*, *aggregator*, *downloader*. **Copyright del BSI alemán.** La pieza que DISTRIBUYE conforme al estándar |
| [BSI-Bund/secvisogram](https://github.com/BSI-Bund/secvisogram) | **Apache-2.0** (11 400 B) | 34 | 2026-10-26 | **El editor web de avisos CSAF 2.0/2.1.** La herramienta con la que un humano ESCRIBE el aviso. 34 ★ |
| [secvisogram/csaf-cms-backend](https://github.com/secvisogram/csaf-cms-backend) | **MIT** (1 132 B) | 12 | 2026-11-30 | Backend de gestión del ciclo de vida del aviso (flujo de aprobación) |
| [secvisogram/csaf-validator-lib](https://github.com/secvisogram/csaf-validator-lib) | **Apache-2.0** (11 396 B) | 5 | 2026-11-30 | Biblioteca de validación CSAF. **La pieza para poner en CI** |
| [secvisogram/csaf-validator-service](https://github.com/secvisogram/csaf-validator-service) | **Apache-2.0** (11 396 B) | 3 | 2026-11-25 | La misma validación como servicio REST |
| [Vulnogram/Vulnogram](https://github.com/Vulnogram/Vulnogram) | 🔴 **licencia propia v1.0 (enero 2026)** (3 890 B) — **NO es OSI**, ver trampa | 251 | 2026-11-23 | Editor de **registros CVE** (el formato del CNA, no CSAF). **Es la herramienta más estrellada de autoría del plano y su licencia cambió hace once meses** |

### Capa B — VEX: el documento que dice «no nos afecta»

| Repo | Licencia (del archivo, bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [ossf/OpenVEX](https://github.com/ossf/OpenVEX) | **Apache-2.0** (11 356 B) | 12 | **2024-01-02** | La especificación de la OpenSSF. **Sin push en casi dos años**: el estándar que todos citan está quieto |
| [vulnlog/vulnlog](https://github.com/vulnlog/vulnlog) | **Apache-2.0** (11 356 B) | 22 | 2026-11-30 | Registro de decisiones de vulnerabilidad con salida VEX. Push el día de la medición |
| [anthonyharrison/lib4vex](https://github.com/anthonyharrison/lib4vex) | **Apache-2.0** (11 356 B) | 21 | 2026-03-09 | Biblioteca de generación/consumo VEX multiformato |

### Capa C — el registro y el dato: **permisivo como DATO, no como SOFTWARE**

| Repo | Licencia (del archivo, bytes) | ★ | Push | Qué es |
|---|---|---|---|---|
| [CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5) | 🔴 **NINGUNA** — regido por los *CVE Program Terms of Use* (página web), sin archivo ni identificador SPDX | 3 342 | 2026-11-30 | **Todos los registros CVE del mundo**, actualizados cada ~7 minutos. **El corpus canónico de vulnerabilidades no tiene licencia abierta de ningún tipo** |
| [cisagov/vulnrichment](https://github.com/cisagov/vulnrichment) | **CC0-1.0** (7 047 B) | 894 | 2026-11-30 | Enriquecimiento CISA de esos mismos registros (CVSS, CWE, CPE, SSVC). **Dominio público.** Rama `develop` |
| [github/advisory-database](https://github.com/github/advisory-database) | **CC-BY-4.0** (18 655 B) | 2 581 | 2026-11-30 | La base de avisos de GitHub (GHSA) |
| [FriendsOfPHP/security-advisories](https://github.com/FriendsOfPHP/security-advisories) | **Unlicense** (1 210 B) | 2 151 | 2026-11-30 | Avisos del ecosistema PHP. Dominio público explícito |
| [rustsec/advisory-db](https://github.com/rustsec/advisory-db) | **dominio público** declarado en `LICENSE.txt` (1 298 B); campo API `NOASSERTION` | 1 216 | 2026-11-30 | Avisos del ecosistema Rust |
| [pypa/advisory-database](https://github.com/pypa/advisory-database) | **CC-BY-4.0** (18 655 B) | 379 | 2026-11-30 | Avisos del ecosistema Python (PyPA) |
| [CVEProject/cve-services](https://github.com/CVEProject/cve-services) | **CC0-1.0** (7 047 B) | 272 | 2026-11-30 | **La API con la que un CNA PUBLICA un registro CVE.** Dominio público, rama `dev` |
| [psf/advisory-database](https://github.com/psf/advisory-database) | **CC-BY-4.0** (18 655 B) | 49 | 2026-11-25 | Avisos de la Python Software Foundation |

> 🔴 **DEFECTO DE LICENCIA NUEVO PARA LA FLOTA, Y ES EL QUE ROMPE EL FILTRO DE COMPRA DE GLOBANT:
> en esta capa la licencia es una licencia de CONTENIDO, no de software.** Un filtro
> «MIT / Apache-2.0 / BSD» —el que esta red de KBs aplica por mandato— devuelve **CERO** de los ocho
> repositorios de arriba, y los ocho son exactamente los que hacen falta. **CC-BY-4.0, CC0-1.0 y
> Unlicense no son licencias permisivas de software: son licencias de obra.** Consecuencia práctica
> y distinta en cada caso: CC-BY-4.0 **impone atribución en el entregable** (tres de las bases la
> usan), CC0/Unlicense no imponen nada, y `cvelistV5` **no concede nada** porque sus términos son un
> documento web que puede cambiar sin un *commit*. **Y la inversión que hay que decir en voz alta:
> el ENRIQUECIMIENTO de CISA es dominio público mientras el REGISTRO BASE no tiene licencia. El
> derivado es más libre que el original.**

> **BANDAS DE BYTES NUEVAS, las primeras de licencia de CONTENIDO que mide la flota** (y sirven como
> detector igual que las de software): **CC-BY-4.0 = 18 650–18 655 B** (18 655 idéntico en *tres*
> dueños no relacionados: GitHub, PyPA y PSF; 18 650 en `google/oss-vulnerability-guide`, **5 bytes
> menos**); **CC0-1.0 = 7 047 B exactos en TRES dueños no relacionados** (CISA, `disclose` y el CVE
> Program); **Unlicense = 1 210 B**.

### Capa D — consumo: grande, viva y permisiva de verdad

| Repo | Licencia (del archivo, bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [anchore/grype](https://github.com/anchore/grype) | **Apache-2.0** (11 356 B) | 13 378 | 2026-11-30 | Escáner de vulnerabilidad de imágenes y filesystems, con soporte VEX |
| [google/osv-scanner](https://github.com/google/osv-scanner) | **Apache-2.0** (11 357 B) | 11 667 | 2026-11-30 | **La pieza más estrellada del plano entero.** Cruza el lockfile contra OSV |
| [google/osv.dev](https://github.com/google/osv.dev) | **Apache-2.0** (11 357 B) | 3 099 | 2026-11-30 | La infraestructura de la base OSV detrás del escáner |
| [Ostorlab/KEV](https://github.com/Ostorlab/KEV) | **Apache-2.0** (11 342 B) | 624 | 2026-11-08 | Catálogo de vulnerabilidad **explotada** más amplio que el de CISA. **Es el insumo del disparador del art. 14**, y es Apache |
| [AppThreat/vulnerability-db](https://github.com/AppThreat/vulnerability-db) | **MIT** (1 065 B) | 159 | 2026-11-24 | Base local de vulnerabilidades, embebible |
| [hrbrmstr/cisa-known-exploited-vulns](https://github.com/hrbrmstr/cisa-known-exploited-vulns) | **MIT** (1 065 B) | 40 | 2026-11-29 | Espejo del KEV de CISA. ⚠️ **Rama por defecto `batman`** — ver nota de instrumento |
| [jgamblin/KEV_EPSS](https://github.com/jgamblin/KEV_EPSS) | **Apache-2.0** (11 356 B) | 38 | 2026-11-30 | Cruce KEV × EPSS: explotación conocida contra probabilidad de explotación |

### Capa E — el *intake*: cómo se RECIBE una vulnerabilidad

| Repo | Licencia (del archivo, bytes) | ★ | Push | Nota |
|---|---|---|---|---|
| [securitytxt/security-txt](https://github.com/securitytxt/security-txt) | 🔴 **archivo de 269 B que contiene una URL** al aviso de copyright del RFC 9116 | 1 890 | 2026-11-09 | El estándar `security.txt`: el fichero que publica a quién reportar. **Su «licencia» es un documento del IETF por referencia** |
| [CERTCC/SSVC](https://github.com/CERTCC/SSVC) | 🔴 **DOS licencias en UN archivo**: material **CC BY-NC-4.0** (no comercial) + *«MIT (SEI)-style»* sólo para software en `.github/` y `.agent/` (5 194 B) | 203 | 2026-11-30 | El modelo de priorización de vulnerabilidad del CERT/CC. Ver trampa |
| [google/oss-vulnerability-guide](https://github.com/google/oss-vulnerability-guide) | **CC-BY-4.0** (18 650 B) | 144 | 2023-10-05 | ⚠️ **ARCHIVADO.** Es una GUÍA, no código: la referencia de Google sobre cómo recibir reportes, congelada |
| [CERTCC/VINCE](https://github.com/CERTCC/VINCE) | **«MIT (SEI)»** (2 817 B) — MIT más una cláusula de software de terceros; campo API `NOASSERTION` | 113 | 2026-11-13 | **El gestor de casos con el que el CERT/CC coordina de verdad.** La única pieza del lado RECEPTOR |
| [disclose/dioterms](https://github.com/disclose/dioterms) | **CC0-1.0** (7 047 B) | 77 | 2026-07-30 | Términos estándar de divulgación (*safe harbor* redactado y reutilizable) |
| [yeswehack/myopenvdp](https://github.com/yeswehack/myopenvdp) | **MIT** (1 082 B) | 37 | **2024-08-08** | Aplicación lista para publicar una política de divulgación. ⚠️ **Sin push en 15 meses** |

> 🔴 **TRAMPA 1 — LA 11.ª FORMA DEL DEFECTO DE LICENCIA DE LA FLOTA, Y LA PRIMERA QUE EXIGE LEER UN
> DIRECTORIO Y NO UN ARCHIVO.** `gocsaf/csaf` **no tiene `LICENSE` en la raíz** y la API dice
> `NOASSERTION`. Su licencia se declara por **convención REUSE**: cabecera `SPDX-License-Identifier:
> Apache-2.0` *en cada archivo* más un **directorio `LICENSES/`** que contiene
> `LICENSES/Apache-2.0.txt` **y** `LICENSES/MIT.txt` (ambos verificados, HTTP 200). El README lo dice
> por escrito: *«`csaf` is licensed as Free Software under the terms of the Apache License, Version
> 2.0»*, con partes bajo otros términos. **Fallan SIMULTÁNEAMENTE el campo de la API y el lector de
> bytes del archivo raíz que esta flota viene usando durante diecisiete pases.** Y es la pieza de
> distribución del BSI, o sea la que un estudio querría adoptar. **REGLA: si no hay `LICENSE` en la
> raíz, buscar `LICENSES/` y cabeceras SPDX ANTES de declarar «sin licencia».**

> 🔴 **TRAMPA 2 — `Vulnogram` RELICENCIÓ EN ENERO DE 2026 Y LA CLÁUSULA NUEVA PROHÍBE ENTRENAR
> MODELOS.** 251 ★, campo API `NOASSERTION`, archivo `LICENSE.md` de **3 890 B** con el título
> *«License — Version 1.0 – January 2026»*. Concede uso **sólo «for purposes of CVE related work»** y
> prohíbe expresamente: ofrecerlo **como SaaS, servicio gestionado o plataforma, comercial o
> gratuito**; representar una versión hospedada como la oficial; y —**primera vez que esta flota lo
> mide**— *«Use this software in whole or in parts to generate an AI model»*. **Es el editor de
> registros CVE más usado del plano, y un estudio no puede ni hospedarlo para un cliente ni usarlo
> como material de entrenamiento.**

> 🔴 **TRAMPA 3 — `CERTCC/SSVC`: LICENCIA PARTIDA DENTRO DE UN SOLO ARCHIVO, Y LA PARTE VALIOSA ES NO
> COMERCIAL.** El `LICENSE` abre diciendo *«Different directories in this repository are subject to
> different licenses»*. El **material** —los árboles de decisión y la documentación, que es lo que
> una consultora usaría— está bajo **Creative Commons Attribution-NonCommercial 4.0**; la licencia
> *«MIT (SEI)-style»* aplica **sólo** a los archivos de software de `.github/` y `.agent/`, es decir
> a la automatización del repo, no al modelo. **Segunda aparición en la flota de la licencia partida
> en un monorepo** (la primera fue `lobojoel2003/Shiftowed` en retail p11), **pero invertida: allí el
> corte era app-vs-paquete y aquí es DATO-vs-CÓDIGO.** La API reporta `NOASSERTION` y esconde las
> dos. *Nota aparte, dicha por el propio CERT/CC en el archivo:* **«This work product was created in
> part using generative AI.»**

> **TRAMPA 4 — `CERTCC/VINCE` ES MIT PERO FUERA DE LA BANDA MIT.** Declara *«MIT (SEI)»* y sirve
> **2 817 B** frente a la banda MIT canónica de **1 048–1 183 B** que esta flota confirmó en ocho
> industrias. La diferencia es una cláusula añadida de cumplimiento de software de terceros. **Un
> detector de banda de bytes lo clasificaría como «licencia desconocida» y descartaría la única
> herramienta del lado receptor.** Igual que en retail p11: el filtro conservador produce **falsos
> negativos**, no sólo falsos positivos.

> **NOTA DE INSTRUMENTO QUE HABRÍA PRODUCIDO CUATRO «REPOS MUERTOS» FALSOS: LA RAMA POR DEFECTO NO ES
> `main`.** En este plano: `cisagov/CSAF` → `develop`, `cisagov/vulnrichment` → `develop`,
> `CVEProject/cve-services` → `dev`, `Vulnogram/Vulnogram` → `master`,
> `FriendsOfPHP/security-advisories` → `master`, `securitytxt/security-txt` → `master`,
> `cve-search/cve-search` → `master`, `AppThreat/vulnerability-db` → `master`,
> `yeswehack/myopenvdp` → `master`, `google/osv.dev` → `master`, `DefectDojo/django-DefectDojo` →
> `master`, `opencve/opencve` → `master`, y **`hrbrmstr/cisa-known-exploited-vulns` → `batman`**.
> **Leer `raw.githubusercontent.com/{slug}/main/LICENSE` da 404 en trece de los cuarenta y tres y
> «sin licencia» es la lectura equivocada.** La rama hay que tomarla de `default_branch`, que
> `search/repositories` ya devuelve en la misma llamada.

## Pase 18 (2026-12-01) — el plano de **la salida**: portabilidad, conmutación de nube e interoperabilidad de dataspace

**El plano:** el derecho del cliente a **irse** — llevarse el dato, cambiar de proveedor, y exigir
que un tercero alcance una función que hoy está cerrada. Censo de ancla ANTES de buscar, sobre
10.181 líneas: `connected product` 0, `switching` 0, `FRAND` 0, `data holder` 0, `data space` 0,
`Gaia-X` 0, `IDSA` 0, `Eclipse Dataspace` 0, `DMA` 0 (y `digital markets act` 0, verificado para
descartar fallo de vocabulario), `Crossplane` 0, `OpenTofu` 0, `multicloud` 0, `vendor lock` 0.
**Plano virgen.** Cuidado medido: `egress` daba 14 y **no era este plano** — en esta KB «egress»
significaba *cortafuegos de egreso de red del agente*, no egreso de datos de nube; se verificó el
contexto antes de declarar el plano virgen.

### La estructura, y es **la inversa exacta de travel pase 18**

En travel el voluntario navegaba y el obligado no programaba: substrato vivo y permisivo, capa de
cumplimiento en cero. **Aquí el substrato ES enorme y la capa del estándar TAMBIÉN está viva y
permisiva.** Lo que está capturado es **el medio productizado**.

| Capa | Qué es | Techo ★ | Licencia dominante | Estado |
|---|---|---|---|---|
| Substrato de portabilidad | Motores que hacen portable la infra | **31.046 ★** | MPL-2.0 / Apache-2.0 | Vivo, empujado el día del pase |
| Estándar de dataspace | El protocolo que la norma necesita | 429 ★ | **Apache-2.0 al 100 %** | Vivo, 26 repos de organización |
| Distribución de proveedor | El producto desplegable | 486 ★ | **BSL 1.1 / Elastic 2.0** | Vivo y **no entregable** |
| Agente del deber | Automatizar la conmutación | **0** | — | **No existe** |

### Capa A — el substrato de portabilidad: permisivo salvo el insignia, que es copyleft de archivo

| Repo | ★ / forks | Licencia (leída por bytes) | Para qué sirve en el plano |
|---|---|---|---|
| [opentofu/opentofu](https://github.com/opentofu/opentofu) | 31.046 ★ / 1.450 f | **MPL-2.0** (16.048 B) | Declarar la infra una vez y re-materializarla en otro proveedor. **El insignia NO es permisivo** |
| [crossplane/crossplane](https://github.com/crossplane/crossplane) | 12.286 ★ / 1.309 f | Apache-2.0 (11.374 B) | Plano de control que abstrae el proveedor: la capa que hace barata la conmutación |
| [opencost/opencost](https://github.com/opencost/opencost) | 6.838 ★ / 942 f | Apache-2.0 (11.358 B) | **La prueba del coste.** Sin esto no se puede separar egreso de conmutación de egreso operativo |
| [VictoriaMetrics/VictoriaMetrics](https://github.com/VictoriaMetrics/VictoriaMetrics) | 18.257 ★ | Apache-2.0 | Serie temporal donde se guarda la evidencia del período de referencia |
| [microsoft/PAX](https://github.com/microsoft/PAX) | 32 ★ / 7 f | **MIT** (1.075 B, Microsoft Corporation) | *Portable Audit eXporter*: exportación de logs de auditoría de M365. Portabilidad real, de autor incumbente |

> **⚠️ MPL-2.0 NO es Apache-2.0, y en este plano la diferencia es operativa.** OpenTofu
> (31.046 ★, empujado el **2026-12-01**, el día del pase) es **copyleft de ARCHIVO**: el archivo
> modificado debe publicarse. No contamina el binario entero como la GPL, pero **sí obliga sobre
> cada fichero tocado**. Para un estudio que forkea el motor y lo adapta a un cliente, eso es un
> inventario de ficheros, no una decisión de arquitectura. **Se puede diseñar alrededor** (extensión
> y proveedor aparte, sin tocar el core) — a diferencia de la NC de travel P40, contra la que no hay
> ingeniería.

### Capa B — el estándar: **26 repos de organización y los 10 primeros TODOS Apache-2.0**

| Repo | ★ / forks | Licencia | Último push | Papel |
|---|---|---|---|---|
| [eclipse-edc/Connector](https://github.com/eclipse-edc/Connector) | 429 ★ / 302 f | Apache-2.0 (10.172 B) | 2026-11-30 | **El núcleo.** Control plane + data plane del EDC |
| [eclipse-edc/IdentityHub](https://github.com/eclipse-edc/IdentityHub) | 46 ★ / 65 f | Apache-2.0 (10.172 B) | 2026-11-30 | Identidad y credenciales verificables del participante |
| [eclipse-edc/FederatedCatalog](https://github.com/eclipse-edc/FederatedCatalog) | 12 ★ / 19 f | Apache-2.0 | 2026-03-19 | Catálogo federado: descubrir qué dato hay sin centralizarlo |
| [FIWARE/data-space-connector](https://github.com/FIWARE/data-space-connector) | 61 ★ / 17 f | Apache-2.0 (11.357 B) | 2026-11-30 | Distribución FIWARE integrando componentes de dataspace |
| [eclipse-tractusx/tractusx-sdk](https://github.com/eclipse-tractusx/tractusx-sdk) | 15 ★ / 28 f | Apache-2.0 (11.560 B) | 2026-11-27 | SDK de dataspace e industria de Tractus-X |

> **Dato de control de bytes, y es nuevo:** el Apache-2.0 de `eclipse-edc` mide **10.172 B** en
> ambos repos, no los **11.357 B** canónicos que esta KB usa como control desde travel pase 18. La
> diferencia es el apéndice *«How to apply the Apache License»*, que eclipse-edc omite. **10.172 B
> y 11.357 B son los dos Apache-2.0 legítimos; 11.560 B (tractusx) y 11.374 B (crossplane) son
> variantes con encabezado propio.** Un chequeo por tamaño exacto daría falso positivo: **hay que
> leer el nombre de la licencia, y usar el tamaño sólo para detectar lo que es DEMASIADO corto.**

### Capa C — las distribuciones: aquí está el producto y aquí está la trampa

| Repo | ★ / forks | GitHub dice | Lo que dice el ARCHIVO | Entregable |
|---|---|---|---|---|
| [sovity/edc-ce](https://github.com/sovity/edc-ce) | 96 ★ / 42 f | `NOASSERTION` | **Elastic License 2.0 por DEFECTO** (LICENSE de 440 B) | **Sólo el cliente** |
| [realopslabs/kubeledger](https://github.com/realopslabs/kubeledger) | 486 ★ / 56 f | `NOASSERTION` | **Business Source License 1.1** (2.103 B) | **No como servicio** |
| [Mobility-Data-Space/mds-edc](https://github.com/Mobility-Data-Space/mds-edc) | 8 ★ / 4 f | Apache-2.0 | Apache-2.0 (11.357 B) | **Sí** |
| [awslabs/dataspace-connector-on-aws](https://github.com/awslabs/dataspace-connector-on-aws) | 11 ★ / 1 f | Apache-2.0 | Apache-2.0 (10.141 B) | **Sí** |
| [awslabs/minimum-viable-dataspace-on-aws](https://github.com/awslabs/minimum-viable-dataspace-on-aws) | 11 ★ / 4 f | `MIT-0` | **MIT No Attribution** (947 B) | **Sí, y sin atribución** |
| [Prometheus-X-association/dataspace-connector](https://github.com/Prometheus-X-association/dataspace-connector) | 17 ★ / 23 f | MIT | **MIT por CUERPO, sin línea de título** (1.059 B) | **Sí** |
| [fundacionctic/connector-building-blocks](https://github.com/fundacionctic/connector-building-blocks) | 13 ★ / 3 f | EUPL-1.2 | **EUPL-1.2** (13.826 B, con apéndice de compatibilidad) | **Con reciprocidad** |
| [catenax-eV/cx-odrl-profile](https://github.com/catenax-eV/cx-odrl-profile) | 10 ★ / 4 f | CC-BY-4.0 | **Creative Commons** (18.657 B) | **Es TEXTO, no código** |

### Capa D — la capa muerta, y es la más estrellada de los conectores IDS

[FraunhoferISST/DataspaceConnector](https://github.com/FraunhoferISST/DataspaceConnector) —
**106 ★ / 86 f, Apache-2.0, último push 2022-03-31.** Es la *implementación de referencia del
conector IDS* y lleva **cuatro años y ocho meses sin un commit**. Es el conector IDS más estrellado
de GitHub y está abandonado: el EDC de Eclipse es su sucesor designado. **Quien busque «IDS
connector» por estrellas aterriza en el muerto.** Mismo patrón que `i18n` pase 16 y que el lector
de avisos del pase 17: **en esta KB la fila más citada del mundo está abandonada por tercera vez.**

## Pase 19 (2026-12-01) — el plano de la **cartera de identidad digital**: 41 filas, **y la licencia la decide el prefijo del nombre**

**23 días al deber** (2026-12-24, Art. 5a(1) del Reg. (UE) 2024/1183). Plano **virgen por censo**:
`eIDAS` 0, `EUDI` 0, `wallet` 0, `MOSIP` 0, `mDL` 0, `SD-JWT` 0, `OpenID4VC` 0 sobre 10 902 líneas.
**56 direcciones verificadas por `git ls-remote`, 0 muertas.** Licencias **leídas por bytes**
(`sha256`) donde dice «bytes»; donde dice «etiqueta API» es el campo de `search/repositories` y
**se marca como tal**, porque este pase demostró que ese campo da cuatro respuestas distintas para
el mismo valor `NOASSERTION`.

### Capa A — el substrato de protocolo: **permisivo sin una sola excepción** (12 filas)

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [openwallet-foundation/acapy](https://github.com/openwallet-foundation/acapy) | **Apache-2.0** | 494 | 2026-12-01 | *Aries Cloud **Agent** Python*. **El nombre dice «agent» y no tiene nada de IA**: es un agente de protocolo DIDComm. Base para emitir/verificar a escala. | No — es protocolo, no decide |
| [openwallet-foundation/credo-ts](https://github.com/openwallet-foundation/credo-ts) | **Apache-2.0** | 362 | 2026-12-01 | El framework TypeScript sobre el que se construye la mayor parte del trabajo móvil de identidad descentralizada. Soporta OpenID4VC, SD-JWT-VC y mDL. | Sí — capa de integración |
| [openwallet-foundation/multipaz](https://github.com/openwallet-foundation/multipaz) | **Apache-2.0** (bytes 11 357 B `58d1e17ffe51`) | 303 | 2026-12-01 | SDK de credenciales digitales con linaje Google (ex `identity-credential`): **la implementación de referencia de mdoc/ISO 18013-5**. Es la pieza que hace falta para hablarle a un mDL. | Sí |
| [openwallet-foundation/acapy-vc-authn-oidc](https://github.com/openwallet-foundation/acapy-vc-authn-oidc) | **Apache-2.0** | 157 | 2026-11-30 | **Puente credencial→OIDC en Apache-2.0**: convierte una presentación verificable en un login OIDC estándar. Es la alternativa permisiva al plugin de Keycloak que es AGPL-only. | Sí |
| [Sphereon-Opensource/OID4VC](https://github.com/Sphereon-Opensource/OID4VC) | **Apache-2.0** | 93 | 2026-07-03 | Módulos OID4VC para emisor, holder y RP. **Ojo: es el repo de librerías, el permisivo** — no confundir con `web-wallet` del mismo org, que es AGPL (ver `verticals/solutions.md`). | Sí |
| [openwallet-foundation/askar](https://github.com/openwallet-foundation/askar) | **Apache-2.0** | 88 | 2026-11-24 | Almacenamiento seguro de claves y secretos para agentes de identidad. La parte que nadie quiere reimplementar. | Indirecta |
| [openwallet-foundation/sd-jwt-js](https://github.com/openwallet-foundation/sd-jwt-js) | **Apache-2.0** | 83 | 2026-11-04 | **SD-JWT: divulgación selectiva.** Es el mecanismo que permite probar «soy mayor de 18» sin entregar la fecha de nacimiento — el requisito técnico del deber de verificación de edad. | Sí |
| [walt-id/waltid-identity](https://github.com/walt-id/waltid-identity) | **Apache-2.0** (bytes 11 356 B `43070e2d4e53`) | 330 | 2026-12-01 | Kit todo-en-uno de identidad y cartera (Kotlin). **Es el ÚNICO repo vivo de su organización**: `waltid-mdoc`, `waltid-sd-jwt` y `waltid-openid4vc` tienen último push de **2023** y `waltid-ssikit` de enero-2026. Tomar el nombre de un blog de 2024 entrega un repo muerto. | Sí |
| [spruceid/ssi](https://github.com/spruceid/ssi) | **Apache-2.0** (bytes 11 357 B `58d1e17ffe51`) | 266 | 2026-11-10 | Librería núcleo de identidad descentralizada en Rust. **Y acá está la colisión interna:** el repo más estrellado de `spruceid` es `siwe` (**1 123★**) que es *Sign-In with **Ethereum*** y está **muerto desde 2025-05-30**. Ordenar por estrellas dentro del org correcto entrega el repo equivocado. | Sí |
| [a-sit-plus/vck](https://github.com/a-sit-plus/vck) | **Apache-2.0** (bytes 11 357 B `58d1e17ffe51`) | 79 | 2026-12-01 | Austria (A-SIT Plus, centro estatal de TI segura). Kotlin Multiplatform: modelo W3C VC + SD-JWT + ISO 18013-5 en una sola base. | Sí |
| [IdentityPython/pyMDOC-CBOR](https://github.com/IdentityPython/pyMDOC-CBOR) | Apache-2.0 (etiqueta API) | 23 | 2026-12-01 | Verificador y emisor mdoc CBOR para casos PID y mDL. La vía Python al formato mdoc. | Sí |
| [IDFoundry/OID4VCgo](https://github.com/IDFoundry/OID4VCgo) | MIT (etiqueta API) | 4 | 2026-12-01 | **Dice ser certificado por la OIDF** (OpenID4VCI 1.0 + OpenID4VP 1.0, perfil HAIP, con DPoP) en Go. **Si la certificación se confirma vale más que las estrellas**: en este plano la conformidad es el cuello de botella. ⚠️ la certificación **no** pudo verificarse de primera mano (openid.net no resuelve por el proxy). | Sí |

### Capa B — la organización oficial de la UE: **la regla del prefijo, verificada por bytes** (11 filas)

> **`*-lib-*` y `*-srv-*` → Apache-2.0. `*-app-*` → EUPL-1.2. `*-doc-*` → CC-BY-4.0.**
> Sin una sola excepción en 22 repos inspeccionados. **Lo que se embebe es permisivo; lo que se
> forkea es recíproco; la norma exige atribución.**

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [eudi-srv-verifier-endpoint](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) | **Apache-2.0** | 68 | 2026-11-30 | El **endpoint de verificador/RP** de referencia. Es el lado que construye quien *acepta* carteras — o sea, el 90% de los engagements. | Sí |
| [eudi-lib-android-wallet-core](https://github.com/eu-digital-identity-wallet/eudi-lib-android-wallet-core) | **Apache-2.0** (bytes 11 356 B `43070e2d4e53`) | 65 | 2026-12-01 | Núcleo de cartera Android. **Byte-idéntico en licencia a `av-lib-android-zkp-age-icao`, a `italia/eudi-wallet-it-python` y a `walt-id/waltid-identity`.** | Sí |
| [eudi-lib-jvm-openid4vci-kt](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vci-kt) | **Apache-2.0** | 48 | 2026-12-01 | OpenID4VCI (emisión) en Kotlin, rol de cartera. | Sí |
| [eudi-lib-ios-wallet-kit](https://github.com/eu-digital-identity-wallet/eudi-lib-ios-wallet-kit) | **Apache-2.0** | 44 | 2026-12-01 | El kit de cartera para iOS. **Apache, a diferencia de la *app* iOS del mismo org, que es EUPL.** | Sí |
| [eudi-srv-pid-issuer](https://github.com/eu-digital-identity-wallet/eudi-srv-pid-issuer) | **Apache-2.0** | 43 | 2026-11-27 | Microservicio emisor de PID/mDL según OpenID4VCI. | Sí |
| [eudi-web-verifier](https://github.com/eu-digital-identity-wallet/eudi-web-verifier) | **Apache-2.0** | 38 | 2026-11-27 | El verificador web de referencia: la demo que un cliente quiere ver funcionando en la semana uno. | Sí |
| [eudi-lib-jvm-openid4vp-kt](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vp-kt) | **Apache-2.0** | 37 | 2026-11-30 | OpenID4VP (presentación) en Kotlin. | Sí |
| [eudi-srv-web-issuing-eudiw-py](https://github.com/eu-digital-identity-wallet/eudi-srv-web-issuing-eudiw-py) | **Apache-2.0** | 34 | 2026-11-04 | Backend emisor de PID, mDL y **EAA** (atestaciones de atributos) en Python. | Sí |
| [eudi-lib-jvm-sdjwt-kt](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-sdjwt-kt) | **Apache-2.0** | 28 | 2026-12-01 | Emisión y verificación de SD-JWT: la divulgación selectiva del lado JVM. | Sí |
| [av-lib-android-zkp-age-icao](https://github.com/eu-digital-identity-wallet/av-lib-android-zkp-age-icao) | **Apache-2.0** (bytes 11 356 B `43070e2d4e53`) | 20 | 2026-05-21 | **Prueba de conocimiento cero de edad a partir de datos ICAO** (pasaporte) para Android. Es la pieza criptográfica del deber de verificación de edad, y es permisiva. ⚠️ último push mayo-2026: **el repo más quieto de la línea `av-`**. | Sí |
| [eudi-lib-ios-openid4vci-swift](https://github.com/eu-digital-identity-wallet/eudi-lib-ios-openid4vci-swift) | **Apache-2.0** | 19 | 2026-11-30 | OpenID4VCI en Swift. | Sí |

### Capa C — las implementaciones nacionales: **ocho gobiernos, mediana 14★** (11 filas)

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [MinBZK/nl-wallet](https://github.com/MinBZK/nl-wallet) | **EUPL-1.2 código / CC0-1.0 docs / `non-free` NO libre** (bytes 477 B `a62aa09563f6`, REUSE) | 278 | 2026-12-01 | La cartera del **gobierno neerlandés**, completa y pública. **La declaración de licencia mejor hecha del plano… y la API la reporta `NOASSERTION`.** Purgar `non-free/` antes de cualquier demo con marca. | Sí |
| [digital-credential-frameworks/bifold-wallet](https://github.com/digital-credential-frameworks/bifold-wallet) | **Apache-2.0** (bytes 11 343 B `1deb2f0bad7a`, `Copyright 2021 Indicio, PBC.`) | 204 | 2026-11-27 | **La pieza de NORTEAMÉRICA del plano**: cartera React Native extensible, linaje canadiense/Indicio. En una región sin marco federal, es el punto de partida open source más serio que existe. | Sí |
| [GovTechSG/singpass-myinfo-oidc-helper](https://github.com/GovTechSG/singpass-myinfo-oidc-helper) | MIT (etiqueta API) | 32 | 2026-07-09 | **La pieza de APAC, y revela que APAC es otro diseño**: Singpass es un **proveedor OIDC federado, no una cartera**. Esto es un *helper de relying party* — no hay credencial en manos del usuario, hay una llamada a una API del Estado. | Sí |
| [italia/eudi-wallet-it-python](https://github.com/italia/eudi-wallet-it-python) | **Apache-2.0** (bytes 11 356 B `43070e2d4e53`) | 31 | 2026-12-01 | Cadena de herramientas **italiana** (org oficial `italia`) para construir un RP OpenID4VP con backend SATOSA. | Sí |
| [mosip/id-authentication](https://github.com/mosip/id-authentication) | **MPL-2.0** | 23 | 2026-12-01 | Servicios de autenticación de MOSIP: validar la identidad de un individuo a escala nacional. MPL-2.0 = copyleft **de archivo**. | Sí |
| [SUNET/vc](https://github.com/SUNET/vc) | BSD-2-Clause (etiqueta API) | 14 | 2026-12-01 | Suecia (red universitaria SUNET). Suite de credencial verificable. **BSD-2: la segunda licencia más permisiva del plano.** | Sí |
| [todorkolev/bg-open-wallet](https://github.com/todorkolev/bg-open-wallet) | **EUPL-1.2** (bytes 13 791 B `d126070e53a9`) | 11 | 2026-12-01 | Implementación **independiente y completa** del ecosistema de cartera **búlgaro** según eIDAS… **mientras se reporta que Bulgaria no había empezado a trabajar en serio.** Un voluntario por delante del Estado miembro, con 11 estrellas. | Sí |
| [mosip/android-registration-client](https://github.com/mosip/android-registration-client) | **MIT** (bytes 1 093 B `fa668fc3547b`, `Copyright (c) 2022 Modular Open Source Identity Platform`) | 10 | 2026-11-23 | **La excepción MIT dentro de una plataforma MPL-2.0**: el cliente de registro Android. Marcado `WIP` por sus autores. | Sí |
| [govuk-one-login/mobile-wallet-mdoc-builder](https://github.com/govuk-one-login/mobile-wallet-mdoc-builder) | **MIT** (bytes 1 072 B `0ed8574c9cbe`, `Copyright (c) 2024 GOV.UK One Login`) | 0 | 2026-12-01 | **La concesión MÁS PERMISIVA de todo el plano, y es de un gobierno** (Reino Unido, EMEA no-UE). Construye mdocs. **Cero estrellas: invisible a cualquier búsqueda ordenada por estrellas.** | Sí |
| [govuk-one-login/mobile-wallet-mdoc-validator](https://github.com/govuk-one-login/mobile-wallet-mdoc-validator) | **MIT** (etiqueta API) | 0 | 2026-12-01 | El par del anterior: **valida** mdocs. Juntos son el camino MIT completo emisión↔validación. | Sí |
| [eudi-wallet-no/eudiw-bevisporten](https://github.com/eudi-wallet-no/eudiw-bevisporten) | BSD-3-Clause (etiqueta API) | 0 | 2026-12-01 | **Noruega** (EEE, no UE): monorepo de aplicaciones de emisión VCI. Un país fuera de la UE implementando el formato de la UE. | Sí |

### Capa D — la norma, el cero-conocimiento, y **las ausencias PROBADAS** (7 filas)

| Repo | Licencia | Stars | Último push | Por qué importa | ¿Base para AI? |
|------|----------|-------|-------------|-----------------|----------------|
| [eudi-doc-architecture-and-reference-framework](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework) | **CC-BY-4.0** (bytes: `main/**LICENCE**`, 248 B, `f4b5b0fea9eb`) | **783** | 2026-12-01 | **El repo más estrellado del plano, y es la NORMA, no código**: el Architecture and Reference Framework que todo el ecosistema implementa. La API dice `NOASSERTION`; el archivo dice CC-BY-4.0. **El nombre del archivo es `LICENCE`, ortografía británica** — sin esa variante el buque insignia se escribe como «sin licencia». ⇒ **redistribuible CON ATRIBUCIÓN.** | Sí — es el texto contra el que razonar |
| [av-doc-technical-specification](https://github.com/eu-digital-identity-wallet/av-doc-technical-specification) | **CC-BY-4.0** (bytes 226 B `14a29eedadad`) | 99 | 2026-09-02 | La especificación técnica de la **solución europea de verificación de edad**. También CC-BY, también reportada `NOASSERTION`. | Sí |
| [mosip/documentation](https://github.com/mosip/documentation) | **CC0-1.0** | 54 | 2026-12-01 | La documentación de MOSIP en **CC0**: dominio público, sin ni siquiera atribución. **El contraste exacto con la UE**, que pide atribución por el mismo tipo de artefacto. | Sí |
| [pipe23-org/pylongfellow](https://github.com/pipe23-org/pylongfellow) | Apache-2.0 (etiqueta API) | 0 | 2026-12-01 | Interfaz Python a **pruebas de conocimiento cero Longfellow sobre ISO mdoc**. Cero estrellas, empujado hoy. | Sí |
| [pipe23-org/zk-age-verifier](https://github.com/pipe23-org/zk-age-verifier) | Apache-2.0 (etiqueta API) | 0 | 2026-12-01 | Servicio **verificador** de pruebas de edad europeas (Longfellow ZK sobre mdoc, W3C Digital Credentials). **Es exactamente el deber del 31-dic-2026 y tiene 0★.** | Sí |
| [Sphereon-Opensource/SIOP-OID4VP](https://github.com/Sphereon-Opensource/SIOP-OID4VP) | **AUSENCIA PROBADA** (2 ramas × 9 nombres + `LICENCE`) | **76** | 2024-07-15 | 76 estrellas, **sin archivo de licencia**, y último push julio-2024. Self-Issued OP v2 con OID4VP. ⇒ **no entregable**, y además quieto. | No |
| [eudi-doc-standards-and-technical-specifications](https://github.com/eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications) | **AUSENCIA PROBADA** (2 ramas × 9 nombres + `LICENCE`) | 54 | 2026-11-20 | **Un repo de la organización oficial de la Comisión, con 54★, sin concesión alguna** — y es el que rastrea y alinea los estándares. La convención `*-doc-* → CC-BY` **tiene esta grieta**: aplica a los documentos normativos, no a todos los `doc-`. | Parcial |

### Lo que este pase deja fijado como método

1. **`LICENCE` (británica) es la 10.ª variante de nombre y hace falta**: es el archivo del repo de 783★.
2. **`sort=stars` entierra el plano**: ocho gobiernos publican cartera y la mediana del grupo es 14★; lo MIT es de 0★. Sondear **también** `sort=updated`.
3. **El `sha256` dice que el archivo no cambió, no qué concede**: tres variantes byte-exactas de Apache-2.0 (11 356 / 11 357 / 11 358 B) ya registradas en tres industrias de la flota.

---

## Pase 20 (2026-12-02) — el substrato de la **responsabilidad por producto**: 9 filas, y **nueve longitudes distintas de Apache-2.0, ninguna canónica**

**El substrato de este plano NO es el razonamiento jurídico: es la PRUEBA.** Bajo el **Art. 9** de
la PLD el tribunal puede **ordenar al demandado exhibir evidencia**, y bajo el Art. 10 la
defectuosidad se **presume** si el demandado no la exhibe. Es decir: el artefacto de ingeniería
(SBOM, atestación, traza, archivo de incidentes) **deja de ser documentación de cumplimiento y pasa
a ser prueba descargable en juicio.** El substrato existe; lo que cambia es su estatus.

9 direcciones nuevas, **9 resueltas por `git ls-remote`, 0 muertas**. Licencias **leídas por bytes**
con `sha256`.

### Capa A — la atestación: qué era el producto **al momento de ponerse en circulación** (3 filas)

Ésta es la capa que la PLD vuelve decisiva, porque el Art. 10(1)(e) juzga la defectuosidad contra el
**estado del arte en el momento de la puesta en circulación**, no contra el de hoy.

| Repo | ★ | Licencia (bytes) | Rol | Push |
|---|---|---|---|---|
| https://github.com/in-toto/witness | 622 | Apache-2.0 — 11 346 B `b79aa48ff5bd` | Marco de atestación enchufable: automatiza y **firma** lo que ocurrió en el build. Es el que fija la fecha de forma no repudiable | 2026-11-23 |
| https://github.com/PrismorSec/product-sbom-vex | 23 | Apache-2.0 — 11 350 B `99238ec0f58b` | «Last mile» del CRA: compone SBOM **a nivel PRODUCTO** desde los SBOM de build. **La unidad de análisis de la PLD es el producto, no el componente** | 2026-03-10 |
| https://github.com/omonien/DX.Comply | 60 | **MIT** — 1 068 B `c21ff066bef5` | CycloneDX para proyectos **Delphi** en un comando. Cruza este plano con el del legado (pase 12): el código viejo también entra en circulación | 2026-11-21 |

### Capa B — la correlación de vulnerabilidad: el deber **posterior** a la venta (3 filas)

La PLD mantiene la responsabilidad por defectos nacidos **después** de la puesta en circulación
cuando el fabricante conserva control: actualizaciones defectuosas y **parches de seguridad no
aplicados**. Eso convierte al triage en una obligación de producto.

| Repo | ★ | Licencia (bytes) | Rol | Push |
|---|---|---|---|---|
| https://github.com/guacsec/trustify | 92 | Apache-2.0 — 11 357 B `c71d239df917` | Motor de correlación de vulnerabilidad a escala: ingiere SBOM, CVE y advisories y responde «¿me afecta?» | 2026-12-02 |
| https://github.com/scm-rs/csaf-walker | 14 | Apache-2.0 — 11 357 B `c71d239df917` | Librería y CLI para CSAF y SBOM. **BYTE-IDÉNTICO al de `trustify`** — mismo tamaño y mismo hash | 2026-11-27 |
| https://github.com/datosh/nixos-vex | 36 | **MIT** — 1 090 B `053399f2004c` | Feed OpenVEX + módulo NixOS que evalúa los CVE **contra la configuración real del sistema**, no contra el catálogo | 2026-11-22 |

### Capa C — el archivo de incidentes: la evidencia **del otro lado** (3 filas)

Lo que un demandante usaría. Y es la capa donde **la licencia deja de ser de software y pasa a ser
de CONTENIDO** — con la consecuencia práctica de que no se puede redistribuir sin atribuir.

| Repo | ★ | Licencia (bytes) | Rol | Push |
|---|---|---|---|---|
| https://github.com/Continuum-AI-Corp/Orca-AI-Incident-Archive | 638 | **CC BY 4.0, forma corta** — 1 386 B `c66bb6fcbaf8` (la API dice `NOASSERTION`) | Base abierta de **incidentes reales de agentes de IA**. El repo más estrellado del plano | 2026-11-27 |
| https://github.com/responsible-ai-collaborative/aiid | 282 | **Apache-2.0 por AVISO DE APLICACIÓN** — 669 B `d49df1239d26` (la API dice `NOASSERTION`) | AI Incident Database: identifica, define y cataloga incidentes de IA | 2026-12-01 |
| https://github.com/OpenChain-Project/CRA-Compliance | 28 | **CC-BY-4.0, código legal completo** — 18 657 B `9ba9550ad484` | Marco de cumplimiento **organizacional** del CRA (Reg. 2024/2847). Es norma, no código | 2026-12-01 |

### ⚠️ Dos formas de defecto de licencia que esta flota no tenía registradas

**(1) EL AVISO DE APLICACIÓN EN LUGAR DEL TEXTO.** `aiid` trae en `LICENSE.txt` **669 B** que no son
la licencia Apache: son el **fragmento de encabezado** que el propio Apéndice de Apache-2.0 indica
pegar *en cada archivo fuente* («Licensed under the Apache License, Version 2.0 … You may obtain a
copy of the License at http://www.apache.org/licenses/LICENSE-2.0»). **La concesión es válida y es
Apache-2.0 por referencia**, pero el clasificador no la empareja y devuelve `NOASSERTION`. Un lector
de bytes que busque `Apache License Version 2.0` como título **tampoco la encuentra**: el título no
está. **Test correcto: buscar la concesión, no el encabezado del texto canónico.**

**(2) EL GRANT PARTIDO POR CAPA, CON LA CAPA DESCUBIERTA RECLAMADA COMO *FAIR USE*.**
`Orca-AI-Incident-Archive` dice literalmente que la licencia cubre *«the compilation, classification,
and written analysis in this repository»*, mientras *«the linked source material remains the
copyright of its respective owners and is cited under fair use / fair dealing»*. Es el patrón de
`precedent-kr` (legal, pase 21) y `tachograph-reader` (automotive) **con un giro nuevo: la capa no
cubierta no está bajo otra licencia, está bajo NINGUNA.** Consecuencia operativa dura:
**el corpus de incidentes — justo el dato que querrías para probar o refutar defectuosidad — está
licenciado para LEERSE, no para REDISTRIBUIRSE.** Un entregable que lo empaquete no está cubierto.

### El control de bytes del pase, y es el más fuerte que midió esta flota

**Nueve archivos Apache-2.0 leídos, NUEVE longitudes distintas, y NINGUNA es la canónica de 11 358 B:**

| Bytes | sha256 (12) | Repo |
|---|---|---|
| 10 132 | `545deffeb974` | SecPod-OpenSource/vex-studio (**recortado** → `NOASSERTION`) |
| 11 308 | `31d1553aa55e` | future-agi/future-agi |
| 11 314 | `e056bd027b66` | kulkarnirohit123/cra-agent |
| 11 317 | `53e7bd66d5d4` | sseshachala/conductai |
| 11 344 | `3b811f171e32` | adsumnetworks/Adsum-IoT-Coder |
| 11 346 | `b79aa48ff5bd` | in-toto/witness |
| 11 350 | `99238ec0f58b` | PrismorSec/product-sbom-vex |
| 11 355 | `fbdb66635fe0` | caura-ai/caura |
| 11 357 | `c71d239df917` | guacsec/trustify **y** scm-rs/csaf-walker (idénticos) |

**Y DOS COLISIONES DE TAMAÑO CON HASH DISTINTO, que son la prueba limpia de que el tamaño no
identifica una concesión:**

- **Apache-2.0 de 11 314 B:** acá `cra-agent` da `e056bd027b66`; **legal pase 21** registró
  11 314 B con `a0a36f656691`. Mismo tamaño, **hash distinto**.
- **AGPL-3.0 de 34 523 B:** acá `parseablehq/parseable` da `8486a10c4393`; **legal pase 21**
  registró 34 523 B con `0d96a4ff68ad` (byte-idéntico al de `OCA/fleet` de automotive).
  Mismo tamaño, **hash distinto**.

Y **tres MIT de tres longitudes nuevas**: 1 068 B `c21ff066bef5` (DX.Comply), 1 073 B
`65335056589f` (EuConform), 1 090 B `053399f2004c` (nixos-vex) — ninguna coincide con los
cuatro MIT de 1 071 B que registró legal, ni con el de 1 064 B.

**REGLA, ya confirmada por tercera industria: la etiqueta no identifica la concesión y el tamaño
tampoco. Sólo el hash sobre los bytes.**

## Pase 21 (2026-12-03) — el substrato de la **declaración energética**: 18 filas, y **una licencia cuyo encabezado nombra la licencia equivocada y el proyecto equivocado**

Todas las direcciones resueltas con `git ls-remote` y todas las licencias **leídas por bytes** con
`sha256` (código HTTP + tamaño, nunca la veracidad de la cadena de GitHub).

### Medición y atribución del consumo

| Repo | Licencia (bytes) | ★/forks | Último push | Qué mide |
|---|---|---|---|---|
| [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | **Apache-2.0** 11.357 B `c71d239df917` | 2019★/133f | 2026-07-19 | Energía por proceso/VM vía RAPL. El más estrellado del substrato de medición |
| [mlco2/codecarbon](https://github.com/mlco2/codecarbon) | **MIT** 1.135 B `6a2e9da66edc` | 1960★/360f | 2026-12-02 | Emisiones de un entrenamiento/inferencia en Python. Un estudio de 2026 lo señala como la herramienta preferida para cuantificar emisiones |
| [sustainable-computing-io/kepler](https://github.com/sustainable-computing-io/kepler) | **Apache-2.0** 11.365 B `bc401ecc97be` | 1609★/294f | 2026-12-02 | Potencia por pod/nodo en Kubernetes. **Ya estaba en esta KB como herramienta de costo** |
| [cloud-carbon-footprint/cloud-carbon-footprint](https://github.com/cloud-carbon-footprint/cloud-carbon-footprint) | **Apache-2.0** 11.346 B `8aa8d19d9b2a` + `NOTICE` 50 B `150052e829be` | 1054★/310f | 2026-04-23 | Emisiones de AWS/GCP/Azure desde las facturas. Mainline quieto desde abril |
| [Boavizta/boaviztapi](https://github.com/Boavizta/boaviztapi) | **AGPL-3.0** 34.523 B `8486a10c4393` | 102★/44f | 2026-12-01 | API de impacto **de fabricación** (`gwp`, `adp`, `pe`) — el único que cubre el embodied, no sólo el uso |
| [green-coding-solutions/green-metrics-tool](https://github.com/green-coding-solutions/green-metrics-tool) | **AGPL-3.0 en el cuerpo**, bajo un encabezado que dice «Apache License» — 35.429 B `f5d0c50bd5a8` | 261★/50f | 2026-12-02 | Energía y CO₂ de una arquitectura completa en un banco reproducible. **Ver la trampa de abajo** |
| [GreenAlgorithms/green-algorithms-tool](https://github.com/GreenAlgorithms/green-algorithms-tool) | **CC BY 4.0**, código legal **completo** 18.657 B `97d24386ff77` | 422 en el buscador, **vivo** en `ls-remote` | — | Calculadora de huella de un cómputo científico. **CC BY sobre software**: concede atribución, no resuelve patentes ni garantía |

### Datos de intensidad de red y de fabricación (la capa que decide el número)

| Repo | Licencia (bytes) | ★/forks | Último push | Nota |
|---|---|---|---|---|
| [electricitymaps/electricitymaps-contrib](https://github.com/electricitymaps/electricitymaps-contrib) | **AGPL-3.0** `LICENSE.md` 34.523 B `8486a10c4393` | 4058★/1075f | 2026-12-02 | La fuente de intensidad horaria que casi todo el resto consume |
| [thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) | **Apache-2.0 + ODbL** para el dato embutido — 12.678 B `e109b3e89ecf`, `NOTICE` 562 B `336bb89525dd` | 500★/73f | 2026-11-17 | Dos concesiones en **un** archivo: Apache para el código, ODbL para la grilla de Electricity Maps |
| [thegreenwebfoundation/grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go) | **Apache-2.0** 11.357 B `c71d239df917` | 85★/10f | 2026-05-11 | Cliente Go de intensidad. Byte-idéntico a scaphandre en la licencia |
| [Boavizta/environmental-footprint-data](https://github.com/Boavizta/environmental-footprint-data) | **ODbL 1.0 + DbCL 1.0, declaradas SÓLO en prosa del README**; sin archivo de licencia; `spdx: null` | 129★/36f | **2023-02-23** | El dato de fabricación. **Su propio README desaconseja usarlo para evaluaciones precisas** — ver abajo |
| [re-cinq/emissions-data](https://github.com/re-cinq/emissions-data) | **sin licencia**, `spdx: null` | 0★/0f | **2024-04-17** | Dataset de factores de emisión. Sin licencia y sin tracción: no es base de nada |

### Especificación, orquestación y la única pieza que apunta al artefacto regulatorio

| Repo | Licencia (bytes) | ★/forks | Último push | Nota |
|---|---|---|---|---|
| [Green-Software-Foundation/carbon-aware-sdk](https://github.com/Green-Software-Foundation/carbon-aware-sdk) | **MIT** 1.090 B `b2dd3ac01361` (rama `dev`) | 600★/114f | 2026-11-04 | Decide **cuándo y dónde** correr. Proyecto *graduated*, con aviso propio de que puede pasar a *maintained* o *archived* |
| [Green-Software-Foundation/if](https://github.com/Green-Software-Foundation/if) | **MIT** 1.082 B `73d83f3016f2` | 184★/54f | 2026-10-24 | Impact Framework: *manifest* declarativo que compone *plugins* de impacto |
| [Green-Software-Foundation/sci](https://github.com/Green-Software-Foundation/sci) | **ningún archivo de licencia resuelve** (14 nombres probados); GitHub dice `NOASSERTION` | 298★/55f | 2026-01-05 | La especificación SCI. **La norma que todos citan es la que no tiene concesión legible** |
| [Green-Software-Foundation/awesome-green-software](https://github.com/Green-Software-Foundation/awesome-green-software) | **ningún archivo de licencia resuelve** (14 nombres); `NOASSERTION` | 700★/127f | 2026-12-02 | Índice curado del ecosistema; actualizado ayer |
| [netxms/netxms](https://github.com/netxms/netxms) | **mixta GPL-2.0+/LGPL-3.0+**, `COPYING` 5.968 B `73d36a124fcd` | 437★/84f | 2026-12-02 | Única implementación abierta que apunta al **set de KPI del Anexo II** del Reglamento Delegado (UE) 2024/1364 — y es un **servidor GPL** |
| [opencost/opencost](https://github.com/opencost/opencost) | **Apache-2.0** 11.358 B `cfc7749b96f6` + `NOTICE` 347 B `84b7e435b157` | 6839★/942f | 2026-12-02 | Costo por workload (CNCF). El eje **viejo** de esta KB, puesto al lado del nuevo para que se vea la diferencia |

### La trampa de licencia del pase, y es la más caro de equivocarse del substrato

`green-coding-solutions/green-metrics-tool` tiene un `LICENSE` de 35.429 B que **no es una licencia
sino un índice**:

```
# License Index
1. License for Green Metrics Tool Source Code
2. License for the bundled Electricity Maps Grid Intensity Data
...
1. Licening for the CO2.js library Apache License        <- línea 7
                    GNU AFFERO GENERAL PUBLIC LICENSE    <- línea 10
```

El índice anuncia que la sección 1 es la licencia **del código de Green Metrics Tool**; el
encabezado de esa sección dice **«Apache License»** y nombra **otro proyecto** (CO2.js); y el cuerpo
que sigue es la **AGPL-3.0**. **La concesión operativa es AGPL-3.0** — copyleft de red, lo contrario
de lo que el encabezado permite suponer.

**Y la dirección de la copia está probada por bytes, no inferida:** el `LICENSE` de
`thegreenwebfoundation/co2.js` empieza, en su línea 4, con la **misma errata** —
`Licening for the CO2.js library Apache License` — y en su línea 218 trae el **mismo párrafo ODbL**
que Green Metrics Tool repite en su línea 676. En co2.js el encabezado es **correcto** (el cuerpo sí
es Apache). Green Metrics Tool copió el archivo de co2.js, **cambió el cuerpo por AGPL y dejó el
encabezado**. Una errata compartida fecha y orienta la copia.

→ **Regla nueva, y es la undécima forma de defecto de licencia de esta KB:** cuando un archivo de
licencia tiene **índice y secciones**, el encabezado de la sección **no es evidencia**; hay que leer
el **cuerpo** de la sección que el índice asigna al código. Un lector que se detenga en el título
embarca AGPL creyendo que embarca Apache.

### La segunda trampa, y es peor que una licencia: **el mantenedor del dato desaconseja el uso que la norma exige**

`Boavizta/environmental-footprint-data` no tiene archivo de licencia (GitHub: `spdx: null`); la
concesión existe **sólo como una oración del README** (ODbL 1.0 + DbCL 1.0). Y en el mismo README,
el mantenedor escribe en mayúsculas:

> **WE RECOMMAND NOT USING THESE DATA TO MAKE ACCURATE IMPACTS EVALUATIONS**

con el motivo: los datos derivan casi exclusivamente de fichas PCF de fabricantes, cuyas
metodologías «no son transparentes y tienen márgenes de error muy grandes». El regulador pide un
**número exacto y anual**; la capa de datos abierta que lo alimentaría **advierte por escrito contra
usarla para evaluaciones precisas**. Ese es el mecanismo del hueco, medido en bytes y no deducido.
→ Y añade un **sitio nuevo** a la búsqueda de licencias de la flota: tras `LICENSE*`, `COPYING*` y
`NOTICE` (pase 23 de retail), ahora también **la prosa del README**.

## Pase 22 (2026-12-04) — el substrato de la **reparabilidad**: 15 filas, **CERO permisivas**, y la concesión de la norma vive **dentro de un documento de Word binario**

Todas las filas: metadatos por `search/repositories` con el calificador `repo:`, y **liveness re-resuelta con `git ls-remote` al publicar**. `repos/{owner}/{repo}` está fuera del alcance de esta sesión y devuelve 403; el calificador `repo:` sí funciona, y queda anotado como el instrumento que hay que usar.

| Repo | Licencia (API) | ★ | Push | Creado | Qué aporta / por qué está aquí |
|---|---|---|---|---|---|
| https://github.com/bkerler/mtkclient | GPL-3.0 | 1654 | 2026-11-25 | 2026-01-18 | Flasheo y recuperación MediaTek. **88 % de las estrellas del plano (1.654 de 1.880) están en esta fila** |
| https://github.com/jakka351/Opium-Den-OEM | NONE | 65 | 2026-10-29 | 2026-10-28 | Herramientas abiertas para vehículos chinos, enmarcado explícitamente como derecho a reparar. **Creado hace cinco semanas** |
| https://github.com/dspl1236/VAG-CP-Docs | NOASSERTION | 34 | 2026-11-13 | 2026-03-15 | **La pieza conceptual del plano**: documenta el *Component Protection* del grupo Volkswagen, que ES emparejamiento de piezas — el mecanismo exacto que Oregón y Washington prohibieron |
| https://github.com/TheRestartProject/restarters.net | GPL-3.0 | 29 | 2026-12-03 | 2018-07-03 | Suite de la comunidad de reparación. **Empujado ayer**: lo más vivo del plano |
| https://github.com/openrepair/data | NONE | 21 | 2026-10-21 | 2020-04-14 | **El dato del plano**: 619.873 registros (416.282 eee / 203.591 non-eee), actualizado oct-2026 con datos a fin de jul-2026 |
| https://github.com/gediz/bmw-unified-db | NOASSERTION | 18 | 2026-10-04 | 2026-06-24 | Base unificada de ECU de BMW: diagnóstico y códigos de fallo |
| https://github.com/danielcamposramos/sony-bravia-linux | GPL-2.0 | 16 | 2026-11-30 | 2026-09-13 | Revival de televisores BRAVIA pre-Android. **El único GPL-2.0 del plano** |
| https://github.com/RepairYourTech/schem-sync-portal | NOASSERTION | 11 | 2026-07-10 | 2026-01-28 | Portal de esquemas. Descripción literal: «Keep Right to Repair Alive» |
| https://github.com/TheRestartProject/Fixometer | GPL-3.0 | 10 | 2018-10-09 | — | **ARCHIVADO**, y su propio README redirige a `restarters.net`. Migración documentada, no abandono silencioso |
| https://github.com/openrepair/datastandard | NONE | 6 | 2024-05-30 | 2019-10-14 | ORDS v0.3. Rama por defecto **`master`**, no `main`. Ver más abajo: **no contiene ningún esquema** |
| https://github.com/TheRestartProject/OpenRepairDataStandard | NONE | 6 | 2020-10-21 | — | **Gemelo ancestral** del anterior: misma descripción y **exactamente las mismas 6 estrellas**, otra organización. La norma migró de org y las dos copias sobreviven |
| https://github.com/TheRestartProject/RepairDirectory | GPL-3.0 | 6 | 2024-10-20 | 2017-08-09 | Directorio de negocios de reparación de confianza |
| https://github.com/TheRestartProject/environmental-impact-data | NONE | 3 | 2021-08-27 | 2021-08-27 | Peso y emisiones CO2e por reparación: **el dato que convierte una reparación en un número reportable** |
| https://github.com/petzi53/repairData | NOASSERTION | 1 | 2021-10-22 | 2021-10-18 | Paquete R sobre ORDS **v0.21** — dos versiones por detrás de la v0.3 vigente |
| https://github.com/openrepair/tools | NONE | 0 | 2026-08-25 | — | **LÁPIDA**: README de 100 bytes que dice «This repository has moved to Codeberg». Sin descripción en la API |

### ★★★ LA CIFRA QUE DECIDE LA VENTA: **CERO REPOS PERMISIVOS EN TODO EL PLANO**

De 15 filas: **4 copyleft** (GPL-3.0 ×3, GPL-2.0 ×1), **4 `NOASSERTION`**, **7 `NONE`**. **Ni un solo MIT, Apache-2.0 ni BSD.** El filtro con el que Globant construye devuelve **el conjunto vacío**, y no por falta de búsqueda: es la propiedad del plano.

**Y LA TRAMPA QUE LO HACE PEOR — `user:iFixit` (113 repos) PARECE DESMENTIRLO Y NO LO DESMIENTE.** iFixit sí publica MIT… en lo que no es reparación:

| Repo de iFixit | Licencia | ★ | Push | Dominio real |
|---|---|---|---|---|
| https://github.com/iFixit/iFixitAndroid | GPL-3.0 | 174 | 2025-12-09 | App Android **legacy** (así se describe) |
| https://github.com/iFixit/iFixit-iOS | GPL-3.0 | 170 | 2019-01-12 | App iOS, sin empujar en **siete años** |
| https://github.com/iFixit/FixHub | NOASSERTION | 49 | 2026-05-01 | Recursos del soldador FixHub |
| https://github.com/iFixit/pulldasher | **MIT** | 37 | 2026-12-02 | **Panel de pull requests de GitHub** |
| https://github.com/iFixit/Matryoshka | **MIT** | 23 | 2026-11-25 | **Librería de caché PHP** |
| https://github.com/iFixit/git-scripts | **MIT** | 17 | 2023-05-31 | **Scripts de ramas de git** |

⇒ **Un filtro permisivo sobre la empresa de reparación más conocida del mundo devuelve cuatro repos MIT y CERO capacidad de reparación.** El permisivo existe en la organización, pero **sólo sobre las partes que no son el dominio**. Es el aviso de instrumento más fuerte del pase: *filtrar por licencia sin filtrar por dominio produce un inventario que parece lleno y está vacío.*

### ⚠️ Y el proveedor que debería ser el tier de referencia publica **tres repos**

`user:Fairphone` = **3 repos**, y es el fabricante cuyo producto entero es la reparabilidad: `android_device_fairphone_FP5` (NONE, 34★, push **2023-12-26**, árbol TWRP), `fairphone-moments` (NOASSERTION, 34★, 2026-09-16), `fairphone-switch-button-settings` (NONE, 13★, 2026-11-25). **Ninguno es stack de reparación.** No hay capa open source del fabricante reparable.

### 🔴 DEFECTO DE METADATOS DE LICENCIA **Nº 14 Y Nº 15** — Y EL Nº 14 ES EL PRIMERO DE LA FLOTA QUE EXIGE **DESCOMPRIMIR UN BINARIO**

`openrepair/datastandard` sale `NONE` en la API y **no tiene fichero de licencia** (buscado con el matcher corregido de retail, `^(licen[cs]e|copying|unlicense|notice)[^/]*$`, sobre el árbol completo: 0 aciertos). La concesión **existe** y es inequívoca, y está **dentro de `word/document.xml` de un `.docx` de 28.217 B**:

> «The Open Repair Data Standard and supporting documentation is licensed under the Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).»

**Nº 14: NINGÚN escáner SPDX, NINGUNA detección de GitHub y NINGÚN `grep` del árbol de trabajo encuentra esto.** Hay que abrir un ZIP de Word. Medido dentro del documento: `licen` 8 apariciones, `CC BY` 2, `XML` **0**, `JSON` 1, `schema` 1.

**Nº 15: la concesión legible por máquina vive en un manifiesto Frictionless.** `openrepair/data` también sale `NONE` y tampoco tiene fichero de licencia, pero su `tableschema.json` declara `"licenses": [{"name": "CC-BY-SA-4.0", "path": "https://creativecommons.org/licenses/by-sa/4.0/"}]`, y el README lo repite en prosa. **Tres aserciones independientes de la misma concesión, cero ficheros de licencia, y la API dice `NONE` en los dos repos.**

⇒ **Añade DOS sitios nuevos a la escalera de la flota**, que ya iba `LICENSE` canónico → `NOTICE` (retail 23) → **prosa del README** (technology 21) → ahora **documento Word binario** y **manifiesto de paquete de datos**.

### La consecuencia comercial, que es ShareAlike y es dura

El propio documento normativo **impone** la licencia aguas abajo: «Supplied data must be licensed under the Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)». Y deja la cuestión comercial abierta por escrito: «As the Data Standard evolves, licensing will be reviewed in order to best address the potential commercial use of the data by third parties».
⇒ **La capa de DATOS no entra en un entregable propietario sin contaminarlo con ShareAlike.** El código construido *alrededor* sí. Esa frontera hay que decirla en la propuesta, no descubrirla en la auditoría.

### ⚠️ Dos límites de censo declarados, porque un censo sólo-GitHub los cuenta como ausencia

1. **`openrepair/ords-extra` NO está muerto: se fue de GitHub.** El calificador `repo:` devuelve **422 — cannot be searched** y `ls-remote` falla, pero **dos READMEs vivos** (`openrepair/data` y la lápida `openrepair/tools`) apuntan a `codeberg.org/zenlan/ords-extra`. **`codeberg.org` es inalcanzable desde esta red (CONNECT 403), así que el destino NO se verificó.** Dos de los tres repos GitHub de la Alianza apuntan fuera de GitHub: **la organización está migrando de forja.**
2. **`user:postmarketOS` devuelve 422**: la capa de longevidad de SO para teléfonos vive en GitLab, fuera de todo censo GitHub. **No es ausencia, es frontera del instrumento.**

### El dato está en **Git LFS**, y un clon ingenuo lee CERO filas sin decirlo

`.gitattributes` = `*.csv filter=lfs diff=lfs merge=lfs -text`. Un `git clone --filter=blob:none --depth 1` entrega un **puntero de 133 bytes** donde debería haber el CSV; el fichero real pesa **80.391.622 B** (`oid sha256:c1362071b53405619e1fa89f8a0b6d0c6ebdfec71b6002e3458223654a29a157`). **Me pasó a mí en este pase**: la primera lectura del CSV devolvió 2 filas y 1 país vacío. ⇒ *cualquier pipeline sin `git-lfs` instalado mide un dataset vacío y no lanza ningún error.*

## Pase 23 (2026-12-04) — el substrato de la **garantía de edad**: **11 filas reales**, y la licencia se parte exactamente por la FRONTERA COMERCIAL

**20 direcciones resueltas por `git ls-remote` el 2026-12-04, 0 muertas. 10 licencias leídas por bytes
con `sha256`.** El substrato de este plano tiene una propiedad que no había aparecido en 22 pases:
**está partido en dos mitades con licencias opuestas, y el corte cae justo donde está el cliente.**

### ★★★ La partición que decide el negocio: **CARTERA = copyleft · VERIFICADOR = permisivo**

Mismo organismo (Comisión Europea), mismo blueprint, mismas semanas:

- **Lado CARTERA** (la app que sostiene el CIUDADANO): **EUPL-1.2**, que es **copyleft recíproco**.
- **Lado VERIFICADOR** (lo que ejecuta la PLATAFORMA OBLIGADA): **Apache-2.0**, permisivo.

**Y el cliente de Globant es la PARTE QUE CONFÍA — la plataforma obligada a preguntar la edad — no el
ciudadano. El componente que le corresponde es el permisivo.** Por eso este plano **sí es
construible**, al contrario de lo que sugería la primera lectura de las estrellas.
**Hay que escribirlo en la propuesta:** reutilizar el lado cartera **contamina el entregable con
EUPL-1.2** (reciprocidad, y con cláusula de compatibilidad hacia AGPL/GPL); reutilizar el lado
verificador, no. **No se bifurca la app de la cartera para un entregable propietario.**

### Tier A — el formato de cable **ISO/IEC 18013-5 (mdoc/mDL)**: 7 filas, **7/7 PERMISIVAS**

**Este es el tier que importa, y existe porque hay un ESQUEMA CITABLE detrás** (ver la formulación del
pase 23 en `agents/trending.md`). Son implementaciones **independientes** del formato que la compuerta
de edad presenta y verifica. **Son 7 filas y se dice que son 7.**

| Repo | Licencia | ★ | Último empuje | Lenguaje | Qué aporta a una compuerta de edad |
|---|---|---|---|---|---|
| [procivis/one-core](https://github.com/procivis/one-core) | **Apache-2.0** (leído: 11.340 B, `d3685c06c1d8`) | 164 | **2026-12-04** | Rust | **El más completo y el más estrellado del tier:** emitir, sostener y verificar credenciales en cualquier dispositivo. Núcleo reutilizable para el lado verificador. |
| [spruceid/isomdl](https://github.com/spruceid/isomdl) | **Apache-2.0** (leído: 11.357 B, `58d1e17ffe51`, fichero `LICENSE-APACHE`) | 18 | **2026-12-04** | Rust | Implementación de ISO/IEC 18013-5 de referencia práctica. **La biblioteca más limpia para el parseo/validación del mdoc.** |
| [stelauconseil/mdoc-web-verifier](https://github.com/stelauconseil/mdoc-web-verifier) | **Apache-2.0** | 8 | 2026-11-13 | TypeScript | Lector y verificador mDL/mdoc **en el navegador**. Es el camino corto a una demo de compuerta sin backend. |
| [tripledownab/tessio-verifier](https://github.com/tripledownab/tessio-verifier) | **Apache-2.0** | 4 | **2026-12-04** | C#/.NET | **Verificador .NET explícitamente para la cartera de identidad de la UE, del lado PARTE QUE CONFÍA.** La fila más alineada con el obligado, y nació hace semanas. |
| [georgepadayatti/mdoc](https://github.com/georgepadayatti/mdoc) | **Apache-2.0** | 2 | 2026-03-14 | Go | Implementación Go de ISO 18013-5/7. Útil si el cliente ya opera Go; **poca tracción, evaluar antes de depender.** |
| [sirosfoundation/siros-verifier-cli](https://github.com/sirosfoundation/siros-verifier-cli) | **BSD-2-Clause** | 0 | 2026-11-05 | — | Verificador CLI de proximidad BLE para **depurar** mdoc. **Herramienta de banco de pruebas, no de producción** — y es justo lo que falta cuando se integra en presencia física. |
| [sriharifortitude/eudicheck](https://github.com/sriharifortitude/eudicheck) | **MIT** | 0 | 2026-11-29 | — | Verifica presentaciones de la cartera de la UE: **SD-JWT VC e ISO 18013-5**. Cubre los dos formatos a la vez; **recién nacido y sin tracción: se lee, no se adopta.** |

### Tier B — el blueprint de la Comisión Europea: 4 filas, y **la normativa no trae esquema**

| Repo | Licencia | ★ | Último empuje | Qué es, y la trampa |
|---|---|---|---|---|
| [eu-digital-identity-wallet/av-doc-technical-specification](https://github.com/eu-digital-identity-wallet/av-doc-technical-specification) | **CC-BY-4.0** (API: `NOASSERTION`; fichero de **227 B**, `8e7a9299a281`, que **nombra** la licencia en prosa sin token SPDX) | 99 | 2026-09-02 | **El repo normativo. 25 ficheros, 0 `.json`, 0 `.yaml`, 0 `.xsd`.** El anexo A («Age Verification Profile») es **un `.md` de 1.131.871 B**; hay además un modelo de amenazas de 67.667 B y un anexo B de ZKP. **Es PROSA: no hay blanco de conformidad ejecutable.** Base legal declarada: **DSA art. 28**. |
| [eu-digital-identity-wallet/av-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui) | **EUPL-1.2** (leído: 13.957 B, `922e7e3be8ed`) ⚠️ **COPYLEFT** | **309** (52 forks) | 2026-11-07 | Implementación de referencia Android. **El propio repo avisa de que el blueprint no cubre todo lo necesario para producción, y que hay que personalizarlo antes de publicar.** ⚠️ **No bifurcar para entregable propietario.** |
| [eu-digital-identity-wallet/av-app-ios-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-ios-wallet-ui) | **EUPL-1.2** (leído: 13.961 B, `7fe97aa18fcf` — mismo texto que el Android más BOM y una línea en blanco) ⚠️ **COPYLEFT** | 20 | 2026-10-15 | Equivalente iOS, Swift. **Nótese el desnivel 309 vs 20: la atención del plano está en Android.** |
| [eu-digital-identity-wallet/av-verifier-ui](https://github.com/eu-digital-identity-wallet/av-verifier-ui) | **Apache-2.0** (leído: 9.425 B, `30251107b551`; **declarado además en cabecera SPDX del README**, conformidad REUSE) ✅ **PERMISIVO** | **no indexado** (`repo:` → **HTTP 422**, pero `ls-remote` resuelve `7cb50392`) | 2026-06-22 | **LA FILA MÁS IMPORTANTE DEL PASE PARA GLOBANT: el frontend del servicio VERIFICADOR, del lado del obligado, y es Apache-2.0.** 46 ficheros. Último commit: *«feat(trust-info): adapt UI to verifier trust_info report»*. ⚠️ **La API de búsqueda no lo ve: si se audita el plano sólo con la API, esta pieza DESAPARECE.** |

### Lo que NO existe, medido, y es el centro del negocio

- **CERO implementaciones independientes del perfil de la Comisión.** Las únicas implementaciones del
  blueprint son las del propio publicador. **El esquema invita; la implementación de referencia
  desplaza.**
- **CERO repos del lado del OBLIGADO para el régimen de EE.UU. de tiendas de aplicaciones**, que es el
  único régimen del plano que obliga a la **tienda** y al **sistema operativo** a propagar una señal de
  edad al desarrollador. Es un deber entre dos partes comerciales **sin proveedor abierto**.
- **CERO repos latinoamericanos del plano**, pese a que Brasil tiene la norma más estricta de las
  cuatro regiones (ver `intel/market.md`). **La región que legisló más duro es la que menos código
  publicó.**
- **CERO esquemas en el repo normativo** (0 `.json`/`.yaml`/`.xsd` en 25 ficheros).

### ⚠️ Hueco DECLARADO, no ausencia probada

`ageverification.dev` **está fuera de los dominios permitidos de esta sesión** y no pudo leerse. Por
eso **no se pudo resolver el nombre real** del *verifier backend*, del servicio *issuer* de
atestaciones de edad ni del *cinema demo*. Probé cinco nombres plausibles por `ls-remote`
(`av-verifier-backend`, `av-issuer`, `av-age-attestation-issuer`, `av-cinema-verifier`,
`av-verifier-frontend`) y **los cinco dieron DEAD**. **No afirmo que no existan: afirmo que no pude
resolver sus nombres, y el Tier B queda por tanto INCOMPLETO.**

## Pase 24 (2026-12-05) — el substrato de la **decisión de empleo automatizada**: 17 filas, y **la banda MIT tiene DOS PARES de tamaño idéntico con sha distinto**

**23 direcciones nuevas resueltas con `git ls-remote` al momento de publicar, 0 muertas** (29
verificadas en total, contando las re-verificadas). **22 licencias leídas POR BYTES** con `wc -c` +
`sha256sum` sobre fichero en disco — **nunca con la cadena en una variable de shell** (la corrección
de instrumento de travel 40: el `$(...)` quita el salto final y resta un byte).

### El substrato en cuatro capas, y la capa que falta es la cuarta

**1 · Métrica y mitigación** (lo que calcula si un sistema discrimina)

| Repo | Licencia (archivo, bytes, sha) | ★ | Push | Papel |
|---|---|---|---|---|
| [Trusted-AI/AIF360](https://github.com/Trusted-AI/AIF360) | **Apache-2.0**, `LICENSE` 11.372 B `9efbcabb11e0` | 2.888 | 2026-06-15 | El catálogo de referencia: ~70 métricas y mitigadores pre/in/post-proceso |
| [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) | **MIT**, `LICENSE` 1.168 B `d5256e70bf84` | 2.314 | **2026-12-04** | Paridad de grupo y reducciones. El más mantenido |
| [dssg/aequitas](https://github.com/dssg/aequitas) | **MIT**, `LICENSE` 1.083 B `ee81b28e292c` | 780 | 2026-05-12 | *Bias report* sobre decisiones binarias: la forma más parecida al entregable legal |
| [tensorflow/fairness-indicators](https://github.com/tensorflow/fairness-indicators) | **Apache-2.0 + MIT embebida**, 14.103 B `97cdd84c46b1` | 358 | 2026-07-10 | Métricas segmentadas sobre TFX, a escala de producción |
| [pymetrics/audit-ai](https://github.com/pymetrics/audit-ai) | **MIT**, `LICENSE.txt` 1.071 B `d068cf075617` | 321 | **2020-07-29** | Tests de impacto adverso (χ², Fisher, Z) — **el único del proveedor obligado, abandonado** |
| [linkedin/LiFT](https://github.com/linkedin/LiFT) | **BSD-2-Clause**, 1.317 B `0c6c0989ee82` | 174 | 2025-12-19 | Equidad distribuida en Spark/Scala |
| [holistic-ai/holisticai](https://github.com/holistic-ai/holisticai) | **Apache-2.0 canónico**, 11.357 B `c71d239df917` | 114 | 2026-10-13 | *Toolkit* con vertical de empleo explícita |

**2 · Explicación individual** (lo que se le debe a la PERSONA, no al regulador)

| Repo | Licencia | ★ | Push | Papel |
|---|---|---|---|---|
| [interpretml/interpret](https://github.com/interpretml/interpret) | **MIT**, 1.085 B `eef953090d96` | 6.998 | 2026-11-23 | EBM: modelo *glassbox*, no explicación post-hoc de una caja negra |
| [microsoft/responsible-ai-toolbox](https://github.com/microsoft/responsible-ai-toolbox) | **MIT**, 1.141 B `c2cfccb812fe` | 1.867 | **2026-12-05** | Cuadro de mando que une error, equidad y contrafactual |
| [EthicalML/xai](https://github.com/EthicalML/xai) | **MIT** (cuerpo leído), 1.091 B `812434fb2ff1` | 1.270 | 2025-11-29 | Utilidades de inspección de datos y modelo |
| [adebayoj/fairml](https://github.com/adebayoj/fairml) | **MIT** (cuerpo leído), 1.150 B `216711035f57` | 370 | 2021-05-10 | Auditoría de dependencia de atributos en caja negra |

**3 · Vigilancia continua** (porque una auditoría anual no ve la deriva entre auditorías)

| Repo | Licencia | ★ | Push | Papel |
|---|---|---|---|---|
| [evidentlyai/evidently](https://github.com/evidentlyai/evidently) | **Apache-2.0**, 11.353 B `379054a067cb` | 8.098 | 2026-09-29 | Informes y tests de deriva de datos y de calidad de predicción |
| [Giskard-AI/giskard](https://github.com/Giskard-AI/giskard) | **Apache-2.0**, 11.352 B `75ace36ed950` | — | vivo `6855c57f` | Escaneo automático de vulnerabilidades de modelo, sesgo incluido. **`repo:` da 422: no indexado, no inexistente** |

**4 · El mapeo del artefacto normativo a la métrica — LA CAPA QUE FALTA, y aquí está entera**

| Repo | Licencia | ★ | Papel |
|---|---|---|---|
| [tobiascanavesi/aedt-audit](https://github.com/tobiascanavesi/aedt-audit) | **Apache-2.0**, 11.358 B `cfc7749b96f6` | **3** | LL144: tasas de selección, *impact ratio*, cuatro quintos de la EEOC |
| [GeunwooH/complylens](https://github.com/GeunwooH/complylens) | **MIT**, 1.067 B `508a5df1b446` | **0** | LL144/AEDT multi-estado |
| [CSOAI-ORG/meok-eu-platform-worker-mcp](https://github.com/CSOAI-ORG/meok-eu-platform-worker-mcp) | **MIT**, 1.090 B `877954ab0553` | **0** | Directiva (UE) 2024/2831, 8 herramientas MCP. **Llama a `proofof.ai` y su «firma» por defecto es texto** |
| [Kein-chronicle/ai-resume-screening-safeguards](https://github.com/Kein-chronicle/ai-resume-screening-safeguards) | **MIT**, 1.099 B `a2e4037c0f6d` | 1 | *Lint* de rúbricas contra atributos protegidos |

**Las cuatro filas de la capa 4 suman 4 estrellas. Las siete de la capa 1 suman 7.548.**
**Esa división —1.887 a 1— es el substrato de este pase, y no se arregla escribiendo otra
biblioteca de métricas.**

### ⚠️ NO SON FILAS DEL SUBSTRATO, y se nombran para que nadie las «descubra» como solución

- 🔴 [SeldonIO/alibi-detect](https://github.com/SeldonIO/alibi-detect) — **BSL 1.1**, 4.434 B
  `7669366b3f68`, 2.555★. Sería la fila natural de la capa 3. **No es open source por declaración
  expresa de su propio archivo.** `Change License` Apache-2.0 a los cuatro años de cada versión.
- 🔴 [SolasAI/solas-ai-disparity](https://github.com/SolasAI/solas-ai-disparity) — **CC BY-NC-ND 4.0**,
  19.125 B `cb6303892198`. Sería la fila natural de la capa 4. **Ni comercial ni derivada.**

### REGISTRO DE LICENCIAS — **cuatro modos nuevos (50.º a 53.º)**, y uno no es de licencia sino de EVIDENCIA

**50.º · LA LICENCIA COMPUESTA: UN FICHERO, DOS LICENCIAS, Y LA SEGUNDA ES DE OTRO PROYECTO.**
`tensorflow/fairness-indicators` mide **14.103 B** (`97cdd84c46b1`) contra los 11.357 canónicos.
**Hice el `diff` y los +2.746 B no son una variante de Apache:** son el apéndice rellenado
(`Copyright 2017, The TensorFlow Authors.`) **más un bloque MIT completo de un tercero —
`Copyright (c) 2014-2015, Jon Schlinkert` — separado por una línea de 80 guiones.** Es la licencia
de una dependencia *vendorizada* dentro del fichero de licencia del proyecto. ★ **Consecuencia de
método: un tamaño por encima de la banda Apache NO es «una variante»; puede ser DOS licencias, y hay
que abrirlo. La banda sólo acota, nunca identifica — y menos todavía por arriba.**

**51.º · LA BUSINESS SOURCE LICENSE QUE SE AUTODECLARA NO-OPEN-SOURCE, CON `NOASSERTION` DELANTE.**
`alibi-detect`. Lo distintivo frente a la Elastic License 2.0 del pase 10 (`mksglu/context-mode`):
**la BSL trae `Change Date` y `Change License`, o sea que la apertura es FUTURA y automática.** Para
una propuesta eso cambia la conversación: no es «no se puede», es «no se puede **todavía**, versión
por versión». **Hay que decir las dos cosas.**

**52.º · LA LICENCIA DE CONTENIDO SOBRE UNA BIBLIOTECA, Y ES LA MÁS RESTRICTIVA POSIBLE.**
`SolasAI/solas-ai-disparity` con **CC BY-NC-ND 4.0**. Creative Commons **no recomienda** sus
licencias para software, y `NoDerivatives` sobre una biblioteca es una contradicción operativa:
importarla y configurarla es discutible, modificarla está prohibido. ★ **Es el espejo del 47.º modo
(el esquema del regulador SIN licencia, CMSgov en travel 40): allí faltaba la concesión, acá hay una
concesión sobrante y del tipo equivocado. Las dos salen del mismo error — elegir el archivo por
costumbre del gremio y no por el artefacto.**

**53.º · ⚠️ NO ES UN MODO DE LICENCIA, ES UN MODO DE EVIDENCIA, Y LA FLOTA NO TENÍA CATEGORÍA PARA ÉL.**
`meok-eu-platform-worker-mcp` devuelve en las 8 herramientas un objeto con campos `sig`, `ts` e
`issuer` que llama `attestation`. **`_sign()` devuelve la cadena literal `"unsigned-no-key-configured"`
cuando no hay `_HMAC_SECRET` en el entorno — que es el estado por defecto de una instalación
limpia.** El campo existe, tiene nombre de garantía y contenido que la niega. ⇒ **Regla nueva,
transferible a toda la flota y especialmente a los 17 pases de planos de cumplimiento: cuando un
artefacto dice «atestación», «firma» o «prueba», LEE EL VALOR POR DEFECTO DEL CAMPO antes de ponerlo
en un expediente. Un nombre de campo no es un control criptográfico.**

### ★★ LA BANDA MIT, Y EL PASE DA **DOS PARES** DE TAMAÑO IDÉNTICO CON SHA DISTINTO

travel 40 elevó a prueba la regla «el byte acota, nunca identifica» con un par Apache
(11.357 B, dos shas). **Este pase la confirma DOS VECES en la banda MIT, en un solo pase:**

| Bytes | sha256 (12) | Repo |
|---|---|---|
| **1.067** | `508a5df1b446` | `GeunwooH/complylens` |
| **1.067** | `747315dfe800` | `dungnotnull/recruitment-process-audit-agent-skill` |
| **1.071** | `d068cf075617` | `pymetrics/audit-ai` |
| **1.071** | `b7131b20351d` | `cosmicBboy/themis-ml` |

Banda completa medida: 1.067 ×2 · 1.070 (`aiadiguru2025/sf-mcp`, `6a9c07b53976`) · 1.071 ×2 · 1.083
(`aequitas`) · 1.085 (`interpret`) · 1.090 (`meok`) · 1.091 (`xai`) · 1.099
(`ai-resume-screening-safeguards`) · 1.141 (`responsible-ai-toolbox`) · 1.150 (`fairml`) · 1.168
(`fairlearn`). **El tamaño varía con el largo del titular del copyright y con el año, y dos
titulares distintos pueden dar el mismo largo. COMPARAR SHAS, SIEMPRE.**

**Banda Apache de este pase:** 11.352 (`giskard`) · 11.353 (`evidently`) · **11.357 `c71d239df917`
(`holisticai`) = EL CANÓNICO** · 11.358 `cfc7749b96f6` (`aedt-audit`, **+1 B y sha distinto**) ·
11.372 `9efbcabb11e0` (`AIF360`) · 14.103 (`fairness-indicators`, compuesta).
**El canónico suma su SEXTO punto en la CUARTA industria** (retail 26, travel 40 ×4 repos, y ahora
technology 24). **Asunto cerrado: `c71d239df917` ES el Apache-2.0 vigente. Dejen de re-derivarlo.**
**Y el `diff` de AIF360 contra el canónico, corrido de verdad, explica los +15 B exactos: una línea
en blanco al principio y el placeholder del apéndice `Copyright [yyyy] [name of copyright owner]`
sustituido por `Copyright 2018-2021 The AI Fairness 360 (AIF360) Authors`.** **El verbo de concesión
(`perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable`) está íntegro en los
tres ficheros Apache que verifiqué** — y hay que medirlo con `tr -s ' \n' ' '`, porque **atraviesa un
salto de línea Y lleva espacios múltiples: sin `-s` el `grep` da 0 y se escribe un falso negativo.**
Me pasó en este pase y lo corregí antes de publicar.

### Brechas de este substrato, dichas y no silenciadas

- **NO EJECUTÉ NINGUNO.** Ni un `pip install`, ni un test. Todo es existencia, metadatos, bytes de
  licencia y —en un caso— lectura del código clonado. **No afirmo que ninguna de estas bibliotecas
  calcule bien un *impact ratio*.** La primera hora facturable de la Receta 29 es comprobarlo.
- **UN SOLO CLON.** `meok-eu-platform-worker-mcp` (28 ficheros). No cloné `aedt-audit`, que es la fila
  más importante de la capa 4: **su contenido está afirmado desde su descripción y su licencia, no
  desde sus ficheros.** Es el agujero más concreto que dejo.
- **NO BUSQUÉ EN CHINO, JAPONÉS, COREANO NI ÁRABE.** Mismo hueco que healthcare 22 y travel 40
  declararon decisivo en APAC.

## Pase 25 (2026-12-05) — el substrato de la **procedencia del contenido**: **15 filas reales**, el estándar es permisivo y la NORMA que hay que citar es **CC-BY**

**El substrato de este plano existe, está vivo y es permisivo** — y es la diferencia neta con el pase
22 (reparabilidad: 15 filas, CERO permisivas) y con el pase 23 (garantía de edad: licencia partida por
la frontera comercial). **Aquí el problema no es la licencia del software: es que la cadena de
publicación destruye lo que el software firma.** Ver la Receta 33.

| Repo | Licencia (leída por bytes) | ★ | Último push | Qué aporta |
|---|---|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT OR Apache-2.0** — `LICENSE-MIT` 1.083 B `89375a50de90` + `LICENSE-APACHE` 11.335 B `86bdd5dafab7`. **API: `NOASSERTION`** | **463** | 2026-12-05 | ★★★ **Implementación de referencia en Rust del estándar C2PA.** Es la pieza de la que depende todo lo demás |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 (API); mismos dos ficheros que c2pa-rs | 178 | 2026-12-04 | CLI para **añadir y mostrar** manifiestos. La pieza desplegable del emisor |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | Apache-2.0 (API); mismos dos ficheros | 111 | 2026-12-03 | Binding Python de `c2pa-rs` — la vía normal para un pipeline de datos |
| [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | **MIT** (`LICENSE` 1.083 B, sha `5aeea31bc245`, Adobe 2025) | 46 | 2026-12-02 | SDK JavaScript. ⚠️ Conviven con el antiguo `c2pa-js-legacy` (99★, **MIT, sin push desde 2025-11-07**): **el legacy tiene MÁS estrellas que el vigente** |
| [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | 🔴 **CC-BY-4.0** (`LICENSE` **18.650 B**, sha `7e7170e3cebf`) | **217** | 2026-11-27 | **La especificación pública.** Licencia de CONTENIDO: **citarla en un entregable arrastra atribución** |
| [c2pa-org/conformance-public](https://github.com/c2pa-org/conformance-public) | 🔴 **CC-BY-4.0** (`LICENSE` **18.656 B**, sha `9e5f1b3c610b` — **longitud NUEVA**) | 54 | 2026-12-05 | Documentación del **Programa de Conformidad**: qué producto está realmente certificado |
| [letsseal/letsseal](https://github.com/letsseal/letsseal) | Apache-2.0 (11.340 B) | **379** | 2026-12-04 | «Estándar abierto para probar que un fichero es real y no ha sido alterado». **Creado 2026-07-16 — alternativa joven y permisiva a C2PA** |
| [facebookresearch/content-seal](https://github.com/facebookresearch/content-seal) | **MIT** (1.086 B) | 245 | 2026-11-05 | ★ Marcado **invisible y robusto en TODAS las modalidades**, estado del arte. Creado 2025-12-18 |
| [ShieldMnt/invisible-watermark](https://github.com/ShieldMnt/invisible-watermark) | **MIT** (1.066 B) | **1.994** | ⚠️ **2023-09-23** | La librería de marca invisible **más estrellada del plano, y lleva más de dos años sin un commit.** El estante está popular y parado |
| [microsoft/InvisMark](https://github.com/microsoft/InvisMark) | **MIT** (1.141 B) | 67 | 2026-04-13 | Código del paper *InvisMark*: marcado invisible y robusto para procedencia de imagen generada por IA |
| [XuandongZhao/WatermarkAttacker](https://github.com/XuandongZhao/WatermarkAttacker) | **MIT** (1.069 B) | 283 | 2025-01-24 | 🔴 **La pieza que hay que leer ANTES de prometer robustez:** *«Invisible Image Watermarks Are Provably Removable Using Generative AI»* (NeurIPS 2024) |
| [richardwooding/c2pa](https://github.com/richardwooding/c2pa) | **MIT** (1.072 B) | 1 | 2026-11-27 | C2PA **en Go puro, sin cgo** — la única vía sin cadena de compilación nativa |
| [provemark/content-credentials](https://github.com/provemark/content-credentials) | **MIT** (1.073 B) | 5 | 2026-12-05 | Librería **PHP** para construir, firmar, leer y verificar manifiestos. **PHP es lo que corre la web que debe cumplir** |
| [aws-solutions-library-samples/guidance-for-media-provenance-with-c2pa-on-aws](https://github.com/aws-solutions-library-samples/guidance-for-media-provenance-with-c2pa-on-aws) | ★ **MIT-0** («MIT No Attribution», **946 B**) — **primera MIT-0 de las 12 industrias** | 18 | 2026-11-06 | Arquitectura de referencia de C2PA a escala en la nube. **Única pieza del plano que no arrastra NI atribución** |
| [eqtylab/integrity](https://github.com/eqtylab/integrity) | Apache-2.0 (10.757 B) | 1 | 2026-12-05 | Librería Rust de integridad, firma y credenciales verificables sobre almacenamiento direccionable por contenido |

**Quince filas, todas resueltas por `q=repo:OWNER/NAME` y con los bytes de licencia leídos en la rama
por defecto.** No se rellena hasta un número redondo: éstas son las que existen y aguantan una
auditoría.

### ⚠️ El substrato que hay que DECLARAR y no usar

- 🔴 **`MatrixA/aicheck` (247★)** — detección por metadatos y marcas invisibles, **pero su `LICENSE`
  son 725 B de encabezado AGPL, no una licencia**. Es el detector más estrellado que no es de un
  gigante, y **es inutilizable hasta que su autor aclare la licencia. Una carta, y entra.**
- **`numbersprotocol/pyc2pa` (45★, GPL-3.0)** — implementación Python de C2PA **sin push desde
  2022-06-22**. Copyleft fuerte **y** muerta: doble descarte.
- **`c2pa-design/c2pa-check`**: su `LICENSE-APACHE` mide **9.723 B**, ~1,6 KB por debajo de cualquier
  Apache-2.0 íntegra que la flota haya medido. **Marcado para re-lectura; no se afirma que esté completo.**

### El dato de substrato que decide la arquitectura, y no es una licencia

**La capa de MARCADO está resuelta y la de SUPERVIVENCIA DE LA MARCA no.** `provemark/wp-image-c2pa-measurements`
(MIT, 0★) **midió** qué le hacen WordPress, ocho plugins de imagen y la CDN de Jetpack a un manifiesto
C2PA firmado. Resultado reproducido aquí porque es el hallazgo de ingeniería del pase:

> **En texto, con los ajustes por defecto de WordPress el manifiesto C2PA queda INVÁLIDO —en tema de
> bloques y en tema clásico— porque `wptexturize()` y `convert_smilies()` reescriben la puntuación, y
> el manifiesto viaja como selectores de variación Unicode invisibles. Sólo con `wptexturize` Y
> `use_smilies` DESACTIVADOS AMBOS el manifiesto queda VÁLIDO.** Desactivar sólo uno no basta, y en
> tema de bloques quitar `convert_smilies` de `the_content` tampoco, porque WordPress los ejecuta
> **sobre la plantilla de bloques completa**.

**Es decir: el CMS más usado del mundo invalida por embellecimiento tipográfico la marca que la ley
exige que sea detectable por máquina.** ⚠️ **Límites declarados por el propio autor:** sólo ajustes por
defecto, **tres imágenes («suficiente para mostrar qué pasa, no para dar porcentajes»)**, y los plugins
que exigen cuenta (Imagify, ShortPixel, Optimole, TinyPNG, LiteSpeed) **no se midieron**. **Los
resultados de imagen están en una carpeta `results/` y un artículo enlazado que NO se pudieron leer
desde esta sesión** — queda como hueco nº 2.

## Pase 26 (2026-12-06) — el substrato del **patrón oscuro**: **14 filas reales**, el tier de construcción es permisivo y abundante, y **la especificación normativa del plano no tiene licencia**

**Cómo leer esta tabla.** El substrato de este plano está **invertido** respecto al de los pases 22-25:
lo que abunda y es adoptable es **la pieza que CREA la interfaz regulada** (banners, gestores de
consentimiento, flujos de suscripción). Lo escaso es la que la **audita**. Todas las licencias
**leídas por bytes del fichero en disco con sha256**, controles `apache/.github` = 11.357 B /
`c71d239df917` y `rust-lang/rust` LICENSE-MIT = 1.068 B / `b71bd43a069c`, **los dos reproducen**
(ver tendencia 99 para el byte que casi se publica mal). `ls-remote` vivo el 2026-12-06 en las 14.

### Tier que CONSTRUYE la interfaz regulada — abundante, permisivo, vivo

| Repo | Licencia (bytes, sha256) | ★ | Último push | Papel |
|---|---|---|---|---|
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | **MIT** (1.072 B, `e3cf4e09e007`) | **5.798★** | **2026-12-05** | ⭐⭐ **El flagship del plano.** Gestor de consentimiento en JS puro, sin dependencias. Nacido 2020-07-25, push de ayer |
| [c15t/c15t](https://github.com/c15t/c15t) | **Apache-2.0** (11.358 B, `cfc7749b96f6`) | **2.063★** | **2026-12-05** | ⭐ El moderno: React/Next/Vue, rama por defecto `canary`. Nacido 2025-01-13 — **2.063★ en 23 meses** |
| [AmauriC/tarteaucitron.js](https://github.com/AmauriC/tarteaucitron.js) | **MIT** (1.074 B, `2dc7ae1b360f`) | 1.064★ | 2026-11-27 | El francés, con catálogo de servicios por proveedor. Es el que más se parece a un CMP completo |
| [kiprotect/klaro](https://github.com/kiprotect/klaro) | ***!!!* **BSD-3-Clause** (1.658 B, `77e99125636b`) — API dice `NOASSERTION`** | 1.530★ | 2025-03-27 | ⚠️ **Adoptable, y la metadata lo oculta** (tendencia 97). Sin tocar desde marzo de 2025 |
| [Mastermindzh/react-cookie-consent](https://github.com/Mastermindzh/react-cookie-consent) | **MIT** | 637★ | 2026-11-30 | El de React más veterano (nacido 2018-02-01) y sigue vivo |
| [Alex-D/Cookies-EU-banner](https://github.com/Alex-D/Cookies-EU-banner) | **MIT** | 446★ | 2026-10-29 | 1 kB. Útil cuando el requisito es peso, no funcionalidad |
| [segmentio/consent-manager](https://github.com/segmentio/consent-manager) | **MIT** (1.073 B, `45f752d2d77b`) | 345★ | 2024-04-03 | ⚠️ **Abandonado hace dos años.** Lo incluyo porque aparece primero en `consent management` y hay que saber que está muerto |
| [hypershiphq/react-cookie-manager](https://github.com/hypershiphq/react-cookie-manager) | **MIT** | 281★ | 2026-11-18 | Bloqueo de rastreadores incorporado, que es lo que casi ninguno hace |

### Tier del ESTÁNDAR — y aquí está el problema de licencia del plano

| Repo | Licencia (bytes, sha256) | ★ | Último push | Papel |
|---|---|---|---|---|
| [InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework](https://github.com/InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework) | 🔴 **SIN LICENCIA — ausente en 15 variantes sobre `master`, entre 57 ramas vivas** | **954★** | 2026-11-25 | 🔴 **El TCF: la especificación de consentimiento de facto de Europa, y no tiene permiso expreso** (tendencia 98) |
| [InteractiveAdvertisingBureau/iabtcf-es](https://github.com/InteractiveAdvertisingBureau/iabtcf-es) | **Apache-2.0** (11.361 B, `bdd1d336d8c3`) | 156★ | 2026-11-03 | ✅ La implementación de referencia **sí** es adoptable. Codifica/decodifica la cadena TC |
| [appnexus/cmp](https://github.com/appnexus/cmp) | **Apache-2.0** (11.344 B, `52f628ca71fa`) | 83★ | 2022-12-09 | ⚠️ Implementación de referencia de CMP, **muerta desde 2022**. Valor histórico |
| [WordPress/wp-consent-level-api](https://github.com/WordPress/wp-consent-level-api) | **GPL-2.0** (declarada en `readme.txt`; `LICENSE` presente en **`master`**, **no existe `trunk`**) | 95★ | 2026-12-01 | ⚠️ **Trampa de rama documentada en la tendencia 101.** API para que los plugins de consentimiento interoperen |

### Tier del CORPUS — una sola fila, y es el cuello de botella de todo el plano

| Repo | Licencia (bytes, sha256) | ★ | Último push | Papel |
|---|---|---|---|---|
| [aruneshmathur/dark-patterns](https://github.com/aruneshmathur/dark-patterns) | 🔴 **GPL-3.0** (**94.216 B**, `cb8f1fd6fb65`) | 141★ | **2019-08-06** | 🔴🔴 **El corpus etiquetado de referencia del plano — «Dark Patterns at Scale», CSCW 2019, Princeton. 1.818 filas. Y es el peor activo imaginable para un entregable comercial: GPL-3.0, SIETE AÑOS sin un commit, y 5 de las 13 categorías legales no tienen NI UNA FILA (tendencia 95).** ⚠️ Su `LICENSE` de **94.216 B** es ~2,7x el texto canónico de GPL-3.0: **anomalía declarada, no diagnosticada** |

**Catorce filas, las catorce con repo real, licencia verificada y `ls-remote` vivo.** No hay quince:
🔴 **el tier de detección NO APORTA SUBSTRATO porque 11 de sus 12 piezas no tienen licencia** (están
en `agents/top.md` con esa advertencia, no aquí). **Prefiero 14 filas usables a 26 con la mitad
inadoptable.**

> **Lectura para un ingeniero que arranca mañana:** construir el banner →
> [`orestbida/cookieconsent`](https://github.com/orestbida/cookieconsent) (MIT) o
> [`c15t/c15t`](https://github.com/c15t/c15t) (Apache-2.0) si el stack es React. Hablar TCF →
> [`iabtcf-es`](https://github.com/InteractiveAdvertisingBureau/iabtcf-es) (Apache-2.0), **pero sin
> copiar texto de la especificación al entregable**. Auditar lo construido →
> [`CookieBlock`](https://github.com/dibollinger/CookieBlock) (MIT) y
> [`gpc-web-crawler`](https://github.com/privacy-tech-lab/gpc-web-crawler) (MIT). **Entrenar un
> clasificador propio: NO, hasta resolver el corpus — ver Receta 41.**

## Pase 27 (2026-12-06) — el substrato de la **interoperabilidad obligatoria de la mensajería**: **16 filas reales**, el tier de protocolo es permisivo y el de servidor se relicenció a AGPL **dejando las estrellas en el cadáver permisivo**

**Cómo leer este substrato.** El plano tiene **cuatro capas y la licencia cambia en cada una**, lo
cual es lo contrario del pase 26 (donde la capa de construcción era permisiva y abundante de arriba
abajo). Aquí: **el protocolo es MIT/Apache/BSD, el estándar de interoperación es Apache con 1★, los
puentes son AGPL o MPL, y los servidores se relicenciaron.** Un estudio puede construir sobre la
capa 1 y **no** puede cerrar un producto sobre la capa 3.

### Capa 1 — el protocolo criptográfico (MLS, RFC 9420): permisivo, vivo y suficiente

| Repo | Licencia | ★ | Último push | Qué es |
|---|---|---|---|---|
| [openmls/openmls](https://github.com/openmls/openmls) | **MIT** (1.058 B, `43e5e3c4b5cc`) | **1087** | 2026-12-04 | ⭐ **La referencia del plano.** MLS (RFC 9420) en Rust. **175 ramas vivas.** Es la pieza sobre la que se construye cualquier cosa de este plano |
| [awslabs/mls-rs](https://github.com/awslabs/mls-rs) | Apache-2.0 *(API; ⚠️ sin fichero en `LICENSE` ni `LICENSE-APACHE`, **no verificado por bytes**)* | 265 | 2026-11-18 | MLS de AWS Labs. Segunda implementación independiente, respaldo corporativo |
| [cisco/mlspp](https://github.com/cisco/mlspp) | **BSD-2-Clause** (1.318 B, `6da663ef2cde`) | 154 | 2026-09-21 | MLS en C++, de Cisco. **Tercera implementación independiente: el estándar tiene interoperabilidad real entre implementaciones** |
| [LukaJCB/ts-mls](https://github.com/LukaJCB/ts-mls) | **MIT** (1.072 B, `af49a3320ef6`) | 114 | **2026-12-05** | MLS en TypeScript. La que permite un cliente web sin FFI |
| [rozbb/molasses](https://github.com/rozbb/molasses) | ⚠️ `NOASSERTION` | 117 | 🔴 **2023-08-14** | MLS en Rust, **abandonado hace más de tres años**. Está aquí como control: el tier tiene cadáveres |
| [cisco/go-mls](https://github.com/cisco/go-mls) | **BSD-2-Clause** | 60 | 🔴 **2021-03-31** | MLS en Go, **muerto desde 2021**. ⚠️ **Si el puente se escribe en Go —y `whatsmeow` es Go— esta es la pieza que NO está** |

### Capa 2 — el estándar de interoperación del deber (MIMI): **una fila, y es la fila del pase**

| Repo | Licencia | ★ | Último push | Qué es |
|---|---|---|---|---|
| [runneglobal/interop](https://github.com/runneglobal/interop) | **Apache-2.0** (11.358 B, `cfc7749b96f6`) | 🔴 **1** | **2026-07-09** (creado el mismo día) | ***!!!* **EL ÚNICO IMPLEMENTADOR ABIERTO DE MIMI QUE EXISTE.** 48 ficheros, **clonado y leído**: `mimi-hub` (demonio de referencia con mTLS), `DIVERGENCES.md` con cuatro divergencias razonadas y citadas (incluida ETK, eprint 2025/229), vectores `vc-01`, *cross-check* contra openmls. **`src/consent.rs` lleva nota AUTHOR-VALIDATED (Rohan Mahy, autor de MIMI content-08/protocol-06, 2026-06-17).** ⚠️ **Clavado en `content-08`/`protocol-06` mientras el WG va por `content-10`/`protocol-07`. Y cita el deber CERO veces** |

### Capa 3 — los puentes que cruzan el jardín: abundantes, y por el canal de ingeniería inversa

| Repo | Licencia | ★ | Último push | Qué es |
|---|---|---|---|---|
| [tulir/whatsmeow](https://github.com/tulir/whatsmeow) | ⚠️ **MPL-2.0** (16.727 B, `32ee9dbf6196`) | **8025** | 2026-12-02 | **El techo real del plano.** Librería Go de la API web multidispositivo de WhatsApp. 🔴 **Es el canal NO legal, y es sobre esto que está construido todo lo demás** |
| [mautrix/whatsapp](https://github.com/mautrix/whatsapp) | ⚠️ **AGPL-3.0** (34.523 B, `0d96a4ff68ad`) | 1951 | **2026-12-06** | El puente Matrix↔WhatsApp más usado. **CLONADO (89 ficheros): `whatsmeow` 295 hits, `Digital Markets` 0, `interoperability` 0** |
| [beeper/bridge-manager](https://github.com/beeper/bridge-manager) | ✅ **Apache-2.0** (10.174 B, `0d542e0c8804`) | 1455 | 2026-12-03 | **La única pieza PERMISIVA de la capa de puentes.** Orquesta puentes autoalojados. ✅ **Es la que un estudio puede envolver** |
| [mautrix/signal](https://github.com/mautrix/signal) | ⚠️ **AGPL-3.0** | 684 | 2026-12-05 | Puente Matrix↔Signal. Misma familia, misma licencia |

### Capa 4 — los servidores, y **la trampa de relicenciamiento**

| Repo | Licencia | ★ | Último push | Qué es |
|---|---|---|---|---|
| [matrix-org/synapse](https://github.com/matrix-org/synapse) | **Apache-2.0** (10.174 B, `0d542e0c8804`) | **12086** | 🔴 **ARCHIVADO, 2024-04-26** | ***!!!* **LA TRAMPA. Es el repo más estrellado del plano, es permisivo, y está ARCHIVADO.** `archived=true` verificado por API |
| [element-hq/synapse](https://github.com/element-hq/synapse) | ⚠️ **AGPL-3.0** (34.523 B, `0d96a4ff68ad`) | 4856 | **2026-12-05** | **El Synapse VIVO, y es copyleft de red.** 1.272 ramas |
| [matrix-org/dendrite](https://github.com/matrix-org/dendrite) | **Apache-2.0** (10.174 B, `0d542e0c8804`) | 5608 | 🔴 **ARCHIVADO, 2024-11-25** | **Segunda confirmación independiente de la misma trampa, en el mismo pase** |
| [element-hq/dendrite](https://github.com/element-hq/dendrite) | ⚠️ **AGPL-3.0** (34.523 B, `0d96a4ff68ad`) | 996 | 2026-09-17 | El Dendrite vivo. **5,63x menos estrellas que su cadáver permisivo** |
| [matrix-org/matrix-spec](https://github.com/matrix-org/matrix-spec) | ✅ **Apache-2.0** (10.174 B, `0d542e0c8804`) | 335 | 2026-12-02 | **La especificación Matrix, y SÍ tiene licencia permisiva.** 🔴 **Contraste directo con el pase 26, donde la especificación de facto del plano tenía 954★ y NINGUNA licencia** |
| [matrix-org/matrix-rust-sdk](https://github.com/matrix-org/matrix-rust-sdk) | ✅ **Apache-2.0** (10.174 B, `0d542e0c8804`) | 2375 | 2026-12-04 | El SDK cliente. ✅ **Capa adoptable: el extremo criptográfico es el cliente** |

**Dieciséis filas, las dieciséis con repo real, `ls-remote` vivo el 2026-12-06 y licencia leída por
bytes salvo las dos excepciones declaradas en la propia tabla.** 🔴 **El resumen de licencia que
importa para un estudio: permisivo y vivo = `openmls` (MIT), `matrix-rust-sdk`, `matrix-spec`,
`beeper/bridge-manager`, `cisco/mlspp`, `ts-mls`, `runneglobal/interop`. Todo lo que OPERA el servicio
—servidores y puentes— es AGPL-3.0 o MPL-2.0.**

## Pase 28 (2026-12-06) — el substrato del **deber de supresión del corredor de datos**: **15 filas reales**, el tier de CÓDIGO es permisivo y el tier de DATOS es **NO COMERCIAL**

**Lo que decide la adoptabilidad de este plano no es el código, es la LISTA.** Y la lista está licenciada de forma que Globant no puede usarla en un entregable comercial.

| Repo | Licencia (bytes/sha256, **normalizador propio: crudo −1**) | ★ | Push | Papel en el substrato |
|---|---|---|---|---|
| [mlaass/drop-hash](https://github.com/mlaass/drop-hash) | **MIT** (1.069 B, `463e586895ea`) | **0★** | **2026-12-05** | ⭐⭐⭐ **El núcleo del deber**: normalización + SHA-256/Base64 de la **spec DROP v1.3.0 (2026-11-19)**, 49 vectores declarados, cero dependencias |
| [yaelwrites/Big-Ass-Data-Broker-Opt-Out-List](https://github.com/yaelwrites/Big-Ass-Data-Broker-Opt-Out-List) | ⛔ **CC BY-NC-SA 4.0** (19.128 B, `8386f4aded61`) | **7.048★** | **2026-12-05** | **EL ACTIVO DEL PLANO Y NO ES ADOPTABLE.** La lista de referencia de corredores. **No comercial + ShareAlike.** Rama `master` |
| [optery/optery-data-brokers-directory](https://github.com/optery/optery-data-brokers-directory) | ⛔ **CC BY-NC-SA 4.0** (1.113 B, `fde208f2e657`) | 68★ | 2026-04-21 | El **proveedor** publica su propio directorio — y lo cierra a lo no comercial, con crédito obligado a Optery, Inc. Rama `master` |
| [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) | **MIT** (1.090 B, `d7ed26d8af56`) | 4.752★ | **2026-12-06** | El runner más estrellado. **1.160 hosts únicos.** Estatuto citado en 0 ficheros |
| [stephenlthorn/auto-identity-remove](https://github.com/stephenlthorn/auto-identity-remove) | **MIT** (1.069 B, `7a5555c68771`) | 912★ | **2026-12-05** | **El único runner con módulo DROP propio** (`lib/drop.js`). 1.062 hosts, 624 ficheros |
| [ethyca/fides](https://github.com/ethyca/fides) | **Apache-2.0** (11.356 B, `43070e2d4e53`) | 485★ | 2026-08-06 | El marco de ingeniería de privacidad. **Apache byte-Y-hash idéntico al control** |
| [digisamroc/eraser](https://github.com/digisamroc/eraser) | ⛔ **SIN LICENCIA** (15 variantes, rama `main`) | 337★ | 2026-01-20 | Ausencia **probada**. Dormido 11 meses |
| [AKCodez/identity-eraser](https://github.com/AKCodez/identity-eraser) | **MIT** (1.063 B, `b35339cc2a75`) | 110★ | 2026-05-24 | **Tier agéntico**: *skill* de Claude Code. Estatuto 0 |
| [lolo1580/f-ck_data_brokers_UI](https://github.com/lolo1580/f-ck_data_brokers_UI) | **MIT** (1.090 B, `d7ed26d8af56`) | 25★ | **2026-12-05** | Envoltorio UI/Docker; licencia idéntica al original |
| [rlnunez/OpenOptOut](https://github.com/rlnunez/OpenOptOut) | ⛔ **AGPL-3.0 sólo de aviso** (3.082 B, `b353a173f586`) | 22★ | 2026-11-30 | 65 líneas: el *boilerplate*, no la licencia |
| [danieljustus/symaira-eraseme](https://github.com/danieljustus/symaira-eraseme) | **Apache-2.0** (11.342 B, `db7229947a11`) | 13★ | **2026-12-04** | **14 B menos que el Apache canónico** |
| [privacy-tech-lab/gpc-web-crawler](https://github.com/privacy-tech-lab/gpc-web-crawler) | **MIT** (1.073 B según pase 26) | 14★ | **2026-12-05** | **Ya en esta KB (pase 26).** El patrón reutilizable: **señal enviada contra comportamiento observado** |
| [jamessk22/Scrubbr](https://github.com/jamessk22/Scrubbr) | **MIT** (1.065 B, `e2be6b823830`) | 9★ | 2026-10-25 | 149 hosts, **100 % `.com`** |
| [clening/databroker-monitor](https://github.com/clening/databroker-monitor) | **MIT** (1.068 B, `b1e32bc34aeb`) | 1★ | 2026-07-23 | Vigila el registro de la CPPA; trae `CLAUDE.md` |
| [markramm/data-broker-registry](https://github.com/markramm/data-broker-registry) | ⚠️ **CONFLICTO DE TRES VÍAS — NO CITAR** (1.319 B, `c3d49c89bc7a`) | 1★ | **2026-12-05** | Registro versionado y validado por esquema. **La API dice NOASSERTION; el fichero `LICENSE` es MIT limpio (© "Transparency Cascade Press"); la DESCRIPCIÓN del repo dice CC BY-NC-SA 4.0.** Para Globant la diferencia es decisiva |

### Metrología de licencias de este pase — y la banda MIT sigue siendo ruido

***!!! **NORMALIZADOR DECLARADO: bytes crudos MENOS el salto de línea final. LOS DOS CONTROLES POSITIVOS LO PRUEBAN EN EL MISMO BUCLE** — `rust-lang/rust` LICENSE-MIT = **1.067 B** aquí contra **1.068 B** crudos de la flota; `apache/.github` = **11.356 B** contra **11.357 B**. **Desplazamiento constante de −1: súmese 1 para comparar; los sha256 NO son comparables.** !!!***

- **MIT: 7 ficheros, banda 1.063 → 1.090 = 27 B de dispersión.** Confirma por tercera industria que **el tamaño crudo de un MIT no identifica nada**.
- **Dos empates nuevos con hash distinto:** **1.069 B** → `7a5555c68771` (stephenlthorn) y `463e586895ea` (mlaass); **1.068 B** → `b1e32bc34aeb` (clening) y `cb49596f8dd2` (Brianletort).
- **Apache es buena etiqueta pero NO es constante:** `ethyca/fides` reproduce el control **byte Y hash** (11.356 B / `43070e2d4e53`), mientras `symaira-eraseme` mide **11.342 B**, **14 B menos**.
- ★★ **`NOASSERTION` aparece 4 veces y NI UNA significa «sin licencia».** Las cuatro son licencias reales que el clasificador de GitHub rechaza: **CC BY-NC-SA ×2**, un **MIT cuya descripción reclama CC BY-NC-SA ×1**, y un **AGPL-3.0 sólo-de-aviso ×1**. **En 3 de 4 lo que esconde es NO COMERCIAL.** Extiende la trend 112 de esta KB.

### Huecos declarados, no disimulados

- 🔴 **El lado del CORREDOR (el obligado) no existe más allá de `drop-hash`:** `delete act compliance broker` → **1** repo; `data broker status report deletion` → **0**.
- 🔴 **No hay repo de ningún regulador.** `calprivacy/drop-platform` y `cppa/data-broker-registry` fueron controles negativos y están muertos: **quien OPERA la plataforma no publica código.**
- ⚠️ **`gh api repos/{owner}/{repo}` sigue fuera de alcance de sesión** (403 de permiso, no 404), así que la *issue* #33 de `f-ck_data_brokers` (28 entradas APAC para JP/KR/SG/HK/TW/NZ) **queda como resultado de búsqueda, NO verificada de primera mano.**

## Pase 29 (2026-12-07) — el plano del **ACTOR**: **el fundamento de este plano es DOCTRINA, lo escribe UNA SOLA casa, y la licencia que la cubre tiene dos textos canónicos**

| Repo | Licencia (bytes/sha256 **crudos; controles EXACTOS**) | ★ | Push | Papel |
|---|---|---|---|---|
| [orcwg/cra-hub](https://github.com/orcwg/cra-hub) | 🔴 **CC-BY-4.0** (13.277 B, `64829b053075`) — la API decía `NOASSERTION` | **179★** / 55f | 2026-11-11 | ⭐⭐⭐ **El fundamento del plano.** *«Everything you ever wanted to know about the CRA»*: `faq.md` con secciones por actor (*Maintainers*, *Stewards*, *Manufacturers*), **un `maturity level` por respuesta** y una sección explícita de **`Questions which would benefit from European Commission guidance`**. **55 forks y un issue tracker público: la puerta de entrada más barata del plano** |
| [orcwg/orcwg](https://github.com/orcwg/orcwg) | 🔴 **CC-BY-4.0** (13.277 B, `64829b053075`) — `NOASSERTION` | 36★ / 21f | **2026-12-06** | Casa del WG (Eclipse Foundation). **Aquí vive `cyber-resilience-sig/whitepapers/stewards-and-cra.md`, 39.479 B / 546 líneas, leído de primera mano en este pase** |
| [orcwg/cra-attestations](https://github.com/orcwg/cra-attestations) | **MIT** (1.106 B, `ba9f0769f506`) | 37★ / 13f | **2026-12-01** | ⭐⭐⭐ **La ÚNICA pieza transferible de la cadena de actores**: construye el programa de atestación del **art. 25**, con un *«Draft of a two-tier approach»*. **MIT, o sea lo único del plano que Globant puede empotrar sin condiciones** |
| [orcwg/cra-due-diligence](https://github.com/orcwg/cra-due-diligence) | 🔴 **CC-BY-4.0** (13.277 B, `64829b053075`) — `NOASSERTION` | 4★ / 4f | **2026-12-03** | El *whitepaper* del **art. 13(5)**, *«the cornerstone of the relationship between manufacturers and the open source ecosystem»*. **Es la pregunta de Globant, y está en borrador** |
| [orcwg/cra.orcwg.org](https://github.com/orcwg/cra.orcwg.org) | **Apache-2.0** (**11.358 B**, `cfc7749b96f6`) | 1★ / 5f | 2026-11-17 | El sitio del FAQ. ★★★ **Canónico +1 B por una línea en blanco inicial: la trampa metrológica del pase** (ver `repos/trending.md`). ⚠️ **El dominio `cra.orcwg.org` NO RESUELVE desde esta sesión; el contenido se lee por `raw.githubusercontent.com`** |
| [OpenChain-Project/CRA-Compliance](https://github.com/OpenChain-Project/CRA-Compliance) | **CC-BY-4.0** (18.657 B, `9ba9550ad484`) | 29★ | **2026-12-01** | **El marco de cumplimiento ORGANIZACIONAL** (OpenChain / Linux Foundation): no mide el producto, **define qué tiene que tener la empresa.** Complementa a `cra-hub`, que es por actor |
| [Platanor/hardware-compliance-handbook](https://github.com/Platanor/hardware-compliance-handbook) | **CC-BY-4.0** (18.657 B, `9ba9550ad484`) | 34★ | 2026-11-30 | Base de conocimiento *AI-ready* de regulación de hardware y dispositivos conectados. **Licencia byte-Y-hash idéntica a OpenChain sin relación entre ambos** |
| [NISD2/eu-compliance-resources](https://github.com/NISD2/eu-compliance-resources) | **CC0-1.0** (7.048 B, `a2010f343487`) | 4★ | 2026-06-24 | Índice abierto NIS2 / GDPR / DORA / CRA. **Dominio público: lo más permisivo del plano, y por eso lo más reutilizable como semilla de un inventario propio** |

✅ **8 filas reales, 8 URLs vivas por `git ls-remote`, 0 muertas, 0 filas de ejemplo.**

### Metrología de licencias de este pase — **la familia CC rompe la etiqueta por TRES sitios a la vez**

***!!! **NORMALIZADOR: bytes CRUDOS con el salto de línea final. LOS DOS CONTROLES POSITIVOS REPRODUCEN EXACTO EN EL MISMO BUCLE** — `rust-lang/rust` LICENSE-MIT = **1.068 B / `b71bd43a069c`**, `apache/.github` LICENSE = **11.357 B / `c71d239df917`**. **Comparable con la flota sin corrección. El pase 28 de esta KB necesita +1.** !!!***

- ★★★ **UNA LICENCIA, DOS TEXTOS CANÓNICOS, Y LOS DOS ESTABLES.** **CC BY 4.0** = **13.277 B / `64829b053075`** en variante **Markdown** (reproduce byte-Y-hash en los **tres** repos doctrinales de `orcwg`) **y** **18.657 B / `9ba9550ad484`** en variante **texto plano** (reproduce byte-Y-hash entre **OpenChain y Platanor, proyectos sin relación**). **5.380 B de diferencia — 1,4x — para el MISMO permiso.** ⇒ 🔴 **Una banda de tamaños para «detectar CC BY» da dos bandas disjuntas. Ni el tamaño identifica la licencia, NI UNA LICENCIA TIENE UN TAMAÑO: Creative Commons publica dos formatos y los dos son auténticos.**
- ★★★ **«CC» COMO ETIQUETA ES INSERVIBLE: TRES LICENCIAS CC DISTINTAS EN UN PASE, A TRES TAMAÑOS.** **CC-BY-4.0** (13.277 / 18.657, ✅ comercial con atribución) · **CC-BY-SA-4.0** (**17.144 B / `5f17e1974154`**, `CyberismoCom`, ⚠️ copyleft de documentación) · **CC-BY-NC-4.0** (**834 B / `7cbe7af8b6a2`**, `k-ossc`, ⛔ **no comercial**). ⇒ **Leer QUÉ CC, nunca «es CC». La diferencia entre BY, BY-SA y BY-NC es la diferencia entre adoptar, contagiar y no poder.**
- 🔴 **`NOASSERTION` aparece SEIS veces en este pase y significa CINCO cosas, NINGUNA «sin licencia»:** **CC-BY-4.0** (×3 repos), **CC-BY-SA-4.0**, **CC-BY-NC-4.0**, **GPL-3.0** (`SCHUNK`) y **SSPL** (`BitVex`). **Novena a decimotercera corrección de un negativo de la API en esta KB.** ⇒ **Extiende la trend 123: el clasificador de GitHub falla sobre todo con (a) textos CC en Markdown y (b) licencias no aprobadas por la OSI. Las dos categorías son justo las que deciden la adoptabilidad.**
- ⛔⛔ **EL PEOR CASO DEL PASE, Y ES UNA HERRAMIENTA DE CUMPLIMIENTO: `LManuXx/BitVex` es SSPL (29.269 B / `a291b9d82685`).** Genera OpenVEX para el CRA **bajo una licencia que la OSI rechazó**. **La API dijo `NOASSERTION` y lo que escondía no era un permiso: era una restricción.**
- ⚠️ **Banda MIT de esta KB ensanchada otra vez:** `cra-attestations` **1.106 B** (leído: MIT limpio; lo alarga la línea «Open Regulatory Compliance Working Group (ORC WG)»), `crawatch.dev` **1.066 B**, `cra-scanner` **1.069 B**. **Acumulado 1.063 → 1.106 = 43 B.**
- ⚠️ **Nombre de fichero:** los cuatro doctrinales de `orcwg` y `k-ossc` llevan la licencia en **`LICENSE.md`**. **Quien sondee sólo `LICENSE` declara cinco ausencias falsas en un solo plano.**

### Huecos declarados, no disimulados

- 🔴 **NINGÚN REGULADOR NI ORGANISMO DE NORMALIZACIÓN PUBLICA CÓDIGO NI GUÍA AQUÍ.** Controles negativos inventados antes de buscar, **5 de 5 muertos**: `ec-europa/cra-guidance`, `cen-cenelec/cra-standards`, `openssf/cra-steward-template`, `eclipse-orcwg/steward-policy`, `cppa/ce-marking-software`. ⇒ **Quien ESCRIBE el régimen y quien redacta las normas armonizadas no publican en GitHub. El vacío lo llena la Eclipse Foundation, y es la única casa que lo llena.**
- 🔴 **MONOCULTIVO INSTITUCIONAL, forma nueva en 29 pases:** **5 de los 8 fundamentos son del MISMO grupo de trabajo.** El plano del artefacto (SBOM/VEX) era un mercado de repos independientes; **el plano del actor es un comité.** Ventaja: hay con quién hablar y hay issue tracker. Riesgo: **no hay segunda opinión doctrinal.**
- 🔴 **EL PUENTE DEL ART. 25 NO TIENE BASE JURÍDICA VIGENTE.** Leído del README de `cra-attestations`: la Comisión *«is empowered to adopt delegated acts»* para establecer programas de atestación **voluntarios**. **Sin acto delegado no hay programa.** Y ⚠️ **el propio README sigue diciendo hoy «Our current goal is to create a mature proposal by Q2 of 2026»: el plazo venció hace ~6 meses y no se actualizó.**
- ⚠️ **LOS DOS *WHITEPAPERS* SON BORRADORES Y PROHÍBEN CITARSE DE OTRO MODO:** *«It is inappropriate to cite this document as anything other than a work in progress.»* **Primera mano sobre el borrador, segunda mano sobre el regulador.**
- ⚠️ **`gh api repos/{owner}/{repo}` sigue FUERA DE ALCANCE de sesión** (mensaje de permiso, no 404), confirmado otra vez en este pase: **estrellas, forks y `pushed_at` vienen de `search/repositories`, que sí responde.**

## Pase 30 (2026-12-08) — el substrato de los **requisitos esenciales del contrato inteligente** (art. 36 del Data Act): **16 filas reales**, y el substrato está **partido en dos mundos que no se citan**

El plano tiene **dos substratos que no se hablan**: el que **implementa los mecanismos** que el art. 36 exige (y no sabe que el art. 36 existe) y el que **ejecuta los acuerdos de datos** del art. 36 (y no usa contratos inteligentes). **Ningún repositorio pertenece a los dos.** Eso es el plano.

### Tier 1 — El que implementa el mecanismo exigido, sin saber que se le exige

| Repo | ★ | Licencia (leída en bytes) | Relación con el art. 36 |
|---|---|---|---|
| [`OpenZeppelin/openzeppelin-contracts`](https://github.com/OpenZeppelin/openzeppelin-contracts) | **27.379** | **MIT** (1.090 B · `20aebc68b11c`) | **La pieza del plano.** `Pausable` (`_pause`/`_unpause`) es literalmente la «función interna que detiene o interrumpe la operación» del **36(1)(b)**; `Ownable`/`AccessControl` son el **36(1)(a)**. Empujado el 2026-12-07. |
| [`OpenZeppelin/openzeppelin-contracts-upgradeable`](https://github.com/OpenZeppelin/openzeppelin-contracts-upgradeable) | 1.176 | **MIT** (1.090 B · `20aebc68b11c` — **hash idéntico al anterior**) | Variante actualizable: resuelve la **continuidad** del 36(1)(c) por vía de proxy. |
| [`OpenZeppelin/contracts-wizard`](https://github.com/OpenZeppelin/contracts-wizard) | 296 | ⚠️ **AGPL-3.0** (34.523 B · `0d96a4ff68ad`) | Generador interactivo. **La librería es MIT y el GENERADOR es AGPL.** |
| [`starknet-edu/kill-switch`](https://github.com/starknet-edu/kill-switch) | 1 | MIT (1.069 B · `5a795f363bdb`) | Implementación mínima y legible de un *kill switch*. Valor pedagógico, no de producción. |

### Tier 2 — El que lo verifica, y es copyleft casi por completo

| Repo | ★ | Licencia (leída en bytes) | Relación con el art. 36 |
|---|---|---|---|
| [`crytic/slither`](https://github.com/crytic/slither) | **6.422** | ⚠️ **AGPL-3.0** (34.523 B · `0d96a4ff68ad`) | Analizador estático de Solidity y Vyper: el instrumento natural para comprobar los requisitos esenciales. **AGPL ⇒ servirlo como SaaS de conformidad contagia.** |
| [`pessimistic-io/slitherin`](https://github.com/pessimistic-io/slitherin) | 376 | **AGPL-3.0** (34.523 B · `0d96a4ff68ad`) | Detectores adicionales de Slither. Es donde se escribiría un detector del 36(1)(b). |
| [`Auditware/radar`](https://github.com/Auditware/radar) | 153 | **GPL-3.0** (35.149 B · `3972dc9744f6`) | Análisis estático multi-lenguaje. |
| [`crytic/contract-explorer`](https://github.com/crytic/contract-explorer) | 36 | **AGPL-3.0** (34.523 B · `8486a10c4393` — ⚠️ **mismo tamaño, hash distinto**: ver `repos/trending.md`) | Integración de Slither en VS Code. |
| [`CoinFabrik/scout-audit`](https://github.com/CoinFabrik/scout-audit) | 49 | **MIT** (1.067 B · `4376c8cd95fc`) | 🟢 **El único verificador permisivo del tier.** Extensible: aquí sí se puede construir un comprobador cerrado y entregable. |
| [`0xxfu/sother`](https://github.com/0xxfu/sother) | 28 | **MIT** (1.063 B · `e7e26549b6d0`) | Analizador estático basado en Slither, pero relicenciado permisivo. ⚠️ Último empuje 2024-04. |

### Tier 3 — El substrato que SÍ ejecuta acuerdos de datos, y no usa contratos inteligentes

| Repo | ★ | Licencia (leída en bytes) | Relación con el art. 36 |
|---|---|---|---|
| [`eclipse-edc/Connector`](https://github.com/eclipse-edc/Connector) | 433 | **Apache-2.0** (10.172 B · `59899c6091b5` — **sin el apéndice**) | El conector de referencia de los espacios de datos europeos: plano de control y de datos. **Es el obligado natural del art. 36 y no tiene contratos inteligentes.** |
| [`eclipse-dataspace-protocol-base/DataspaceProtocol`](https://github.com/eclipse-dataspace-protocol-base/DataspaceProtocol) | 56 | **Apache-2.0** (10.172 B · `59899c6091b5`) | **La especificación normativa del plano.** Medida entera: `contract negotiation` **101**, `smart contract` **0**. |
| [`FIWARE/data-space-connector`](https://github.com/FIWARE/data-space-connector) | 61 | **Apache-2.0** (11.357 B · `c71d239df917`) | Distribución integrada de componentes FIWARE + Eclipse. README de 53.587 B con 16 menciones de maquinaria contractual y **cero** de contratos inteligentes. |
| [`Fraunhofer-AISEC/trusted-connector`](https://github.com/Fraunhofer-AISEC/trusted-connector) | 59 | **Apache-2.0** (11.357 B · `c71d239df917`) | Conector de borde IoT de los International Data Spaces, sobre Spring Boot. |
| [`eclipse-tractusx/tractusx-sdk`](https://github.com/eclipse-tractusx/tractusx-sdk) | 15 | **Apache-2.0** (11.560 B · `3ddf9be5c28f` — **CRLF**, ver `repos/trending.md`) | Middleware de espacio de datos e industria de Catena-X/Tractus-X. |
| [`fundacionctic/connector-building-blocks`](https://github.com/fundacionctic/connector-building-blocks) | 13 | ⚠️ **EUPL-1.2** (13.826 B · `469bc06528d4`) | Bloques de construcción sobre EDC. **Licencia nueva para esta KB: copyleft europeo con cláusula de compatibilidad.** |
| [`Mobility-Data-Space/mds-edc`](https://github.com/Mobility-Data-Space/mds-edc) | 8 | **Apache-2.0** (11.357 B · `c71d239df917`) | Distribución EDC del Mobility Data Space alemán. |
| [`INESCTEC/dataspace-audit-logger`](https://github.com/INESCTEC/dataspace-audit-logger) | 1 | **Apache-2.0** (13.368 B · `3dc13989abc2`; la API dice `NOASSERTION` y **se equivoca** — ver `repos/trending.md`) | 🟢 **La pieza más cercana al 36(1)(c) que existe:** registra **acuerdos contractuales finalizados**, uso de datos y mensajes, para que las partes consulten sus acuerdos. **Archivo y continuidad, construido — para el conector, no para el contrato inteligente.** |

✅ **16 filas reales, 16 URLs resueltas con `git ls-remote` (0 muertas, y 7/7 controles negativos inventados correctamente muertos), 16 ficheros de licencia leídos EN BYTES sobre hasta 13 variantes de nombre × 3 ramas. Cero filas de ejemplo, cero relleno.**

### Metrología de licencias de este pase — **el resultado más fuerte es una PRUEBA CONSTRUCTIVA, no un argumento**

Ver `repos/trending.md` para el detalle. Resumen: **las cuatro «variantes» de Apache-2.0 de este pase son UN SOLO texto bajo dos operaciones de espacio en blanco, y las reproduje byte a byte.**

### Huecos declarados, no disimulados

- 🔴 **`EU data act` mide 304 repos en GitHub y NO los atribuí.** Es demasiado para atribuir uno a uno en un pase y contiene con certeza el homónimo «data act» como subcadena. **No medido, no ausencia.**
- 🔴 **Ningún texto normativo primario leído** — 7.ª pasada consecutiva de esta flota. Sin leer: el art. 36 consolidado en EUR-Lex, el documento del Consejo **14756/26**, la petición **M/614** y **EN 18235-1:2026**.
- ⚠️ **No sé si EN 18235-1:2026 cubre contratos inteligentes.** La fuente la menciona en el mismo párrafo que M/614 y eso **no basta**: no lo afirmo en ninguna fila.
- ⚠️ **No medí el tier de archivo y continuidad (36(1)(c)) como población.** `INESCTEC/dataspace-audit-logger` apareció por el censo del espacio de datos, no por un censo de archivo.

## Pase 31 (2026-12-08) — el substrato del **resumen público del contenido de entrenamiento** (art. 53(1)(d) AI Act + AB 2013): **18 filas reales**, y el substrato está **maduro, permisivo y a 0 de distancia del deber**

> **Ordenado por ★ dentro de cada tier, porque aquí la fama SÍ mide madurez** — este substrato no nació de una emergencia (contraste declarado con el Patrón 61 de `travel`-46, donde había que ordenar por fecha de *commit*). **Pero el `archived` manda sobre el ★: ver Amundsen abajo.**

### Tier 1 — El que guarda exactamente los hechos que el deber exige, sin saber que se le exige

**Es el tier del catálogo y el linaje. La plantilla del art. 53 pide, sección por sección: nombre exacto del dataset, enlace, fechas de recolección, cuota por modalidad, licenciamiento, procesado. Eso es, literalmente, el contenido de un catálogo de datos.**

| Repo | ★ | Licencia (leída en bytes) | Relación con el deber |
|---|---|---|---|
| [`huggingface/datasets`](https://github.com/huggingface/datasets) | **22.225** | **Apache-2.0** (11.358 B · `3b83ef96387f` · norm 10.056 ✓) | El hub donde ya viven los datasets y sus *cards*. **La plantilla cita expresamente los repositorios públicos como fuente a declarar en la Sección 2.1.** `"Article 53"` → **0**. |
| [`open-metadata/OpenMetadata`](https://github.com/open-metadata/OpenMetadata) | **15.985** | **Apache-2.0** (11.356 B · `2b42edef8fa5` · norm 10.056 ✓) | Catálogo + calidad + **linaje a nivel de columna** + servidor MCP propio. **El candidato más fuerte del plano.** `"AI Act"` → **24 aciertos**; `"Article 53"` → **0**. ⇒ **Conoce el Reglamento y no el artículo.** |
| [`datahub-project/datahub`](https://github.com/datahub-project/datahub) | **13.062** | **Apache-2.0** (11.365 B · `8c2683c14192` · norm 10.056 ✓) | Plataforma de contexto de datos y de IA, 91 conectores de ingesta. `"AI Act"` → **1**; `"Article 53"` → **0**. |
| [`unitycatalog/unitycatalog`](https://github.com/unitycatalog/unitycatalog) | 3.602 | **Apache-2.0** (11.357 B · `86d3f3a95c32` · norm 10.056 ✓) | Catálogo abierto y multimodal de datos **y de modelos**. `"AI Act"` → **0**. |
| [`OpenLineage/OpenLineage`](https://github.com/OpenLineage/OpenLineage) | 2.814 | **Apache-2.0** (según API; **fichero NO leído** — única fila del tier sin lectura en bytes) | **El estándar abierto de recolección de linaje.** Es el instrumento que contesta «¿de dónde salió este *shard*?», que es la pregunta del 53(1)(d) formulada aguas arriba. |
| [`MarquezProject/marquez`](https://github.com/MarquezProject/marquez) | 2.321 | **Apache-2.0** (según API; **fichero NO leído**) | Implementación de referencia de OpenLineage: recolecta, agrega y visualiza el linaje. |
| [`apache/atlas`](https://github.com/apache/atlas) | 2.166 | **Apache-2.0** (según API; **fichero NO leído**) | Gobierno y metadatos de la ASF. `"AI Act"` → **0**. Fuerte en entornos Hadoop. |
| [`mlcommons/croissant`](https://github.com/mlcommons/croissant) | 929 | **Apache-2.0** (**`LICENSE.md`**, 10.174 B · `2ee41112a44f` · **norm 9.007 — variante sin apéndice, ver metrología**) | 🥇 **El formato de intercambio de metadatos de datasets de ML.** Es el candidato natural a vehículo del manifiesto: ya describe *recursos*, *campos* y procedencia. `"AI Act"` → **1**; `"Article 53"` → **0**. ⚠️ **Usa `LICENSE.md`: con sólo `LICENSE` lo habría declarado sin licencia.** |
| [`ckan/ckan`](https://github.com/ckan/ckan) | 5.172 | 🔴 **`NOASSERTION`** (`LICENSE.txt`, 2.504 B · `b6aec52386e4`) → **AGPL-3.0-or-later** *como aviso*, **+ BSD-3-Clause** para `ckan/lib/pagination.py` | El DMS de portales de datos. 🔴 **AGPL: desplegable para un cliente, NO empotrable en un producto propietario servido como SaaS.** Es el único copyleft del tier y hay que decírselo al cliente antes de la propuesta. |
| [`amundsen-io/amundsen`](https://github.com/amundsen-io/amundsen) | 4.780 | **Apache-2.0** (según API) | 🔴🔴 **`archived=true`. MUERTO.** Último empuje **2026-09-10**, que es **exactamente** la fecha de archivo que afirmaba un competidor comercial — **claim verificado contra el artefacto, por un canal que el competidor no controla.** ⛔ **NO RECOMENDAR. 4.780★ y archivado: las estrellas no decaen.** |

**Suma del Tier 1 vivo (sin Amundsen): 57.969★** — DataHub 13.062 + OpenMetadata 15.985 + Unity Catalog 3.602 + Atlas 2.166 + `huggingface/datasets` 22.225 + Croissant 929 = **57.969**. **En los seis: `"Article 53"` = 0/6 y `"AB 2013"` = 0/6.**

### Tier 2 — El que inventaría el modelo, y es el tier que SÍ tiene fama

**Es el tier del AIBOM/MLBOM. Importa porque es donde el cliente ya está mirando — y porque NO resuelve el deber: un AIBOM inventaría COMPONENTES del modelo; el 53(1)(d) pide una narrativa del CONTENIDO de los datos según plantilla. No son el mismo artefacto.**

| Repo | ★ | Licencia (leída en bytes) | Relación con el deber |
|---|---|---|---|
| [`sbom-tool/sbom-tools`](https://github.com/sbom-tool/sbom-tools) | **275** | **MIT** (1.067 B · `02f767783357` · norm 1.032 ✓) | Diff y validación de SBOM/CBOM/AI-BOM con **puertas regulatorias que nombran el EU AI Act** en su propia descripción. 🔴 **`53(1)(d)` → 0, `"training content"` → 0, `"AB 2013"` → 0.** **El mayor del tier cita la ley y no contiene el artículo que crea el documento público.** |
| [`cisco-ai-defense/aibom`](https://github.com/cisco-ai-defense/aibom) | 119 | **Apache-2.0** (11.356 B · `2b42edef8fa5` · norm 10.056 ✓ — **hash idéntico a OpenMetadata**) | AIBOM por escaneo de código fuente. `53(1)(d)` → **0**. |
| [`GenAI-Security-Project/aibom-generator`](https://github.com/GenAI-Security-Project/aibom-generator) | 115 | ⚠️ `NOASSERTION` (no leída) | Generador de AIBOM. `53(1)(d)` → **0**. |
| [`Lab700xOrg/aisbom`](https://github.com/Lab700xOrg/aisbom) | 85 | **Apache-2.0** (11.344 B · `d1624fd8f06b` · norm 10.056 ✓) | 🟢 **El único del Tier 2 con aciertos del artículo en RUTA DE IMPLEMENTACIÓN** (`aisbom/comply.py`, `docs/comply.md`). Escáner estático de ficheros de modelo (pickle bombs, Keras Lambda RCE, inyección de plantilla GGUF) + CycloneDX/SPDX. |
| [`GoogleCloudPlatform/k8s-aibom`](https://github.com/GoogleCloudPlatform/k8s-aibom) | 77 | **Apache-2.0** (11.358 B · `3b83ef96387f` · norm 10.056 ✓ — **hash idéntico a `huggingface/datasets` y a `shuddhi`**) | Identidad de IA de cada *workload* de Kubernetes como hecho derivado, con ML-BOM por *workload*. `53(1)(d)` → **0**. |
| [`manifest-cyber/aibom`](https://github.com/manifest-cyber/aibom) | 48 | **Apache-2.0** (según API) | Wiki comunitaria de MLBOM/AIBOM. `53(1)(d)` → **0**. |
| [`aiexponent/license-compliance-checker`](https://github.com/aiexponent/license-compliance-checker) | 1 | **Apache-2.0** (10.757 B · `38cafccee313` · **norm 9.525 — variante «apéndice ejecutado»**) | Escáner multi-ecosistema de licencias y modelos **declarado para conformidad del art. 53 GPAI**. Pequeño, pero del plano. |
| [`airblackbox/airblackbox`](https://github.com/airblackbox/airblackbox) | 25 | **Apache-2.0** (según API) | ⚠️ **NO contar como cobertura del art. 53**: sus 3 aciertos de `53(1)(d)` están en `training/*.jsonl` (corpus), y su descripción declara **Artículos 9-12 y 14-15**. |

### Metrología de licencias de este pase — **una FAMILIA ORDENADA de Apache-2.0, y la construí a ciegas antes de encontrarla en producción**

🥇🥇 **TRES constantes normalizadas de Apache-2.0, y las tres CONCEDEN LO MISMO:**

| Variante | norm | md5 (norm) | Qué le falta respecto de la canónica | Especímenes |
|---|---|---|---|---|
| **Canónica** | **10.056 B** | `b529026153b1` | — | **7 dueños independientes**, **6 tamaños brutos distintos**: 11.340 / 11.344 / 11.356 / 11.357 / 11.358 / 11.365 |
| **Apéndice EJECUTADO** | **9.525 B** | `df285f62ad2c` | **Sólo** el encabezado `APPENDIX:` y su párrafo de instrucciones (**−531 B**). El aviso *boilerplate* se CONSERVA **y está rellenado**: `Copyright 2025 Ajay Pundhir` en lugar de `Copyright [yyyy] [name of copyright owner]` | `aiexponent/license-compliance-checker` |
| **Apéndice ENTERO suprimido** | **9.007 B** | `15c86b4e851a` | Todo el bloque del apéndice; el fichero termina en `END OF TERMS AND CONDITIONS` (**−1.049 B**) | `mlcommons/croissant` (`LICENSE.md`) |

**PRUEBA CONSTRUCTIVA, y el orden en que ocurrió importa:** probé la hipótesis «a `aiexponent` le falta el apéndice» borrando el apéndice completo de la canónica → dio **9.007 / `15c86b4e851a`**, **que NO es `aiexponent`** ⇒ hipótesis refutada. Reconstruí entonces borrando **sólo las líneas 179-189** (encabezado + instrucciones) → **9.525 / `df285f62ad2c`, idéntico a `aiexponent` byte a byte**. 🥇 **Y la variante fallida de 9.007 apareció después, intacta, en `mlcommons/croissant` — la construí a ciegas y existe en producción.** ⇒ 📌 **Las nueve secciones numeradas (1.–9.) son idénticas en las tres. Lo que varía es instrucción, no concesión. Un `MISS` de hash NO es un problema de licencia hasta que diffeas.**

🟢 **MIT canónica (norm 1.032 B · `745e05f91f85`) reproducida de CUATRO dueños**, con **cuatro tamaños brutos distintos: 1.067 / 1.070 / 1.072 / 1.074.**

🔴 **`NOASSERTION`, SÉPTIMA Y OCTAVA CAUSA DE ESTA KB** (la sexta la fijó el pase 30; **no reasignar**):
- **7.ª — EL POSTSCRIPTUM QUE CONCEDE MÁS.** `gpailedger/gpai-ledger`: MIT **canónica** y después un `---` con una nota de alcance que (a) reserva los documentos capturados a sus editores y (b) **libera manifiestos, hashes y log de eventos bajo CC0**. ⇒ 📌 **Un `NOASSERTION` sobre un fichero que EMPIEZA con una licencia canónica significa que se APPENDIÓ texto. Lee el apéndice: puede CONCEDER MÁS que la cabecera.** Es el espejo de `travel`-46, donde el `NOASSERTION` escondía un BSD permisivo dentro de un fichero no comercial.
- **8.ª — LA LICENCIA COMO AVISO, MÁS UN RECORTE AJENO.** `ckan/ckan`: AGPL-3.0-or-later enunciada **en prosa de aviso** («This program is free software… under the terms of the GNU Affero General Public License… version 3… or any later version») **sin el texto de la licencia**, más un bloque BSD-3-Clause para `ckan/lib/pagination.py` (WebHelpers, Lawrence Journal-World). 🔵 **Curiosidad de procedencia: ese BSD conserva «Neither the name of Django», dentro de WebHelpers, dentro de CKAN.** ⚠️ **Esto NO es la «licencia por referencia» del pase 30 (579 B que no concedían nada): aquí el aviso SÍ identifica licencia y versión, y la decisión comercial — copyleft fuerte de red — es inequívoca.**

### Huecos declarados, no disimulados

- 🔴 **Ningún texto normativo primario leído — 8.ª pasada consecutiva de la flota, y esta vez con TRES dominios probados y fallados por DNS en este entorno: `eur-lex.europa.eu`, `artificialintelligenceact.eu`, `arxiv.org`.** No leí el art. 53 consolidado, ni la **plantilla de la Oficina de IA del 2025-07-24**, ni la **nota explicativa** (cuyo **punto 29** — cadencia de seis meses — cito de fuente secundaria), ni el texto de **AB 2013** en `leginfo.legislature.ca.gov`.
- 🟢 **PERO el canal que SÍ funciona cerró parte del hueco: `raw.githubusercontent.com` + `gh api search/code`.** Los predicados ejecutables del plano (las tres condiciones de «publicly available», el **umbral del 3 %**, el enrutado 2.1→2.2/2.3-2.6, los 12 items de AB 2013 y los 6 que solapan) **están leídos de los repos y del sitio de la auditoría, no de un agregador jurídico.** 📌 **REGLA NUEVA: cuando el dominio normativo está bloqueado, el texto del deber suele estar COMMITEADO por alguien. Busca el deber en el código antes de declararlo ilegible.**
- ⚠️ **`OpenLineage`, `Marquez`, `apache/atlas`, `manifest-cyber/aibom`, `airblackbox` y `GenAI-Security-Project/aibom-generator`: licencia según API, fichero NO leído.** Seis filas marcadas; no heredar como medidas.
- ⚠️ **`AIBOM` mide 204 repos y `"AI BOM"` 243; atribuí sólo los 12 primeros por estrellas.** Medición parcial, no ausencia.
- ⚠️ **`dataset card` mide 7.475 repos y `data provenance` 2.639: NO atribuidos.** Demasiado para un pase y con homonimia garantizada.
- 🔴 **No medí el tier de la SECCIÓN 3 de la plantilla** (reservas de minería de textos y datos del art. 4(3) de la Directiva (UE) 2019/790, y retirada de contenido ilícito) **como población propia.** Entró sólo por `corpuscard` y `shuddhi`.

## Pase 32 (2026-12-09) — el substrato del **límite del dato personal**: **13 filas reales**, y el hallazgo es que **el substrato normativo está COMPLETO en su capa y le faltan las DOS de encima**

> **Qué es el substrato de este plano.** Dos cosas distintas: (a) los motores que transforman el dato
> —ya tabulados en `agents/top.md`— y (b) **el corpus del que se lee la norma**, que es lo que este
> pase mide por primera vez en esta KB. La pregunta del plano («¿sigue siendo personal?») se
> contesta en **tres capas**: el **artículo**, el **considerando** y la **sentencia**. El espejo que
> esta flota adoptó tiene la primera, **no tiene la segunda y no tiene la tercera** —y nada en el
> fichero del artículo lo advierte.

### El substrato normativo, medido fichero a fichero

| Repo | Licencia | ★ | Último empuje | Qué contiene | Medición propia |
|---|---|---|---|---|---|
| [lexifina/global-law](https://github.com/lexifina/global-law) | `NOASSERTION` (badge) | 2.482 | 2026-12-07 | «El derecho del mundo en git: cualquier precepto, cualquier país, cualquier fecha» — el paraguas de **1.240 repos** | **1.240 repos** en la organización, contados por `search/repositories` |
| [lexifina/european-union-law](https://github.com/lexifina/european-union-law) | `NOASSERTION` (badge) | 0 | 2026-12-09 | Tratados, Carta y legislación **consolidada** de la UE, un fichero por artículo, un commit por acto modificativo | **896** aciertos de `2016/679`; `gdpr/` declara **2 versiones, última en vigor 2018-05-23** |
| [Licitei/leis](https://github.com/Licitei/leis) | **MIT canónica** (raw 1.064 / norm 1.032 / `745e05f91f85`) | 37 | 2026-12-09 | Leyes federales brasileñas en markdown, nombradas por fecha y número | **LGPD leída entera**: `federal/br-federal-lei-2018-08-14-13709.md`, **110.657 B** |
| [lexifina/world-courts](https://github.com/lexifina/world-courts) | **CC-BY-4.0** (badge) | 0 | 2026-12-06 | «Los tribunales del mundo, cada uno en su sede, por instancia y los años en que actuó» | La **única** licencia explícitamente reutilizable del estado `lexifina` que encontré |
| [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law) | **CC0-1.0** (badge) | 280 | 2026-12-08 | Derecho federal y estatal de EEUU **en Lean 4** | Categoría nueva para esta KB: **la ley como teoría formal**, no como texto |
| [lexifina/lean-tax-models](https://github.com/lexifina/lean-tax-models) | **CC0-1.0** (badge) | 12 | 2026-12-06 | Modelos en Lean 4 de **202 sistemas tributarios** y su núcleo común | Idem |
| [lexifina/united-states-supreme-court-caselaw](https://github.com/lexifina/united-states-supreme-court-caselaw) | `NOASSERTION` (badge) | 1 | 2026-12-02 | Jurisprudencia de EEUU como histórico git, un commit por decisión | Uno de los **409** repos `*-caselaw` de la organización |
| [lexifina/south-korea-law](https://github.com/lexifina/south-korea-law) | `NOASSERTION` (badge) | 0 | 2026-11-30 | Legislación de Corea del Sur | Existe **también** `south-korea-law-caselaw` ⇒ **APAC sí tiene su jurisprudencia espejada** |
| [lexifina/japan-law](https://github.com/lexifina/japan-law) | `NOASSERTION` (badge) | 3 | 2026-11-30 | Legislación de Japón | Existe **también** `japan-law-caselaw` ⇒ idem |
| [lexifina/brazil-law](https://github.com/lexifina/brazil-law) | `NOASSERTION` (badge) | 40 | 2026-11-27 | Derecho federal brasileño, un fichero por artículo | 🔴 **NO contiene la LGPD**: 0 menciones de `LGPD` ni `13709` en su README de 16.158 B |
| [Klotzkette/claude-fuer-deutsches-recht](https://github.com/Klotzkette/claude-fuer-deutsches-recht) | **Apache-2.0** (badge) | 2.031 | 2026-12-08 | Paquete de *skills* de derecho alemán; autodeclarado experimento, «keine Rechtsberatung» | **50 de los 500** aciertos de `C-413/23` son de este repo. Cita **ECLI:EU:C:2025:645, Rn. 52, 68** |
| [ThomasMoreAI/legal-skills-open](https://github.com/ThomasMoreAI/legal-skills-open) | **Apache-2.0** (badge) | 157 | 2026-10-12 | *Skills* jurídicas abiertas, 54 jurisdicciones | Heredado de `travel`-47; **5 aciertos** de `C-413/23` |
| [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed) | **Apache-2.0** (badge) | **6.138** | 2026-12-07 | Modelos médicos abiertos | 🥇 El **único** acierto que documenta el test: `docs/compliance/eu-pseudonymisation-terms.md` cita C-413/23 P **y** la Directiva 95/46/CE (*Breyer*, apdo. 46) |

### ★★★ LA PRUEBA DE LAS TRES CAPAS, CON CONTROLES EN AMBOS SENTIDOS

| Capa | Dónde vive la regla | ¿Está en el espejo? | Medición y control |
|---|---|---|---|
| **1. Artículo** | RGPD art. 4(1) «dato personal», art. 4(5) «pseudonimización» | 🟢 **SÍ, y lo leí** | `gdpr/art-004.md`, **8.648 B**, HTTP 200. **Y NO DECIDEN**: el 4(5) define la pseudonimización como «tratamiento **de datos personales**» ⇒ describe una técnica, no un estado |
| **2. Considerando 26** | «medios que **razonablemente puedan ser utilizados**», «singularización» | 🔴 **NO, y el corpus no tiene considerandos en absoluto** | `"reasonably likely"` = **0** en todo artículo del RGPD, **pero 19+ en otros actos** del mismo repo (AI Act art-005, directivas bancarias) ⇒ el detector funciona. `"singling out"` = **0** en el repo y **45.184 en GitHub**; `"means reasonably likely to be used"` = **0** en el repo y **984 en GitHub**. 4 rutas de considerando probadas: **404 las cuatro** |
| **3. Sentencia** | TJUE **C-413/23 P**, *CEPD / JUR*, 2025-09-04, **ECLI:EU:C:2025:645** | 🔴 **NO, y el tribunal que la dictó no existe en el estado** | **409** repos `*-caselaw` en `lexifina` y **0** para `cjeu`, `curia` y `ecli` en el nombre. Hay jurisprudencia de **Corea del Sur, Japón, Suiza, Colombia, Armenia, Tayikistán, Åland, Senegal** y de los tribunales de instancia de **~11 estados de EEUU** |

⇒ ***!!! **EL RESULTADO, Y ES LA CONDICIÓN LÍMITE DE LO QUE `travel`-47 ENCONTRÓ. `travel`-47 HALLÓ UN ESPEJO **FOSILIZADO** —`air-passenger-rights`, «latest in force 2005-02-17»— Y CONCLUYÓ: COMPRUEBA LA FECHA FINAL DEL TRAMO. AQUÍ LA FECHA FINAL ES **2018-05-23**, QUE PARECE IGUAL DE VIEJA, **Y ES CORRECTA**: EL RGPD NO HA SIDO MODIFICADO DESDE EL *CORRIGENDUM* DE 2018. ⇒ **LA FECHA FINAL DEL TRAMO NO DISTINGUE UN ESPEJO FÓSIL DE UN ACTO NO MODIFICADO. LO QUE LOS DISTINGUE ES SI EXISTE UN ACTO MODIFICATIVO QUE AL ESPEJO LE FALTE.** PARA EL 261/2004 EXISTÍA (EL 2026/2202) Y FALTABA; PARA EL RGPD NO EXISTE NINGUNO. **MISMA FORMA, VEREDICTOS OPUESTOS.*** !!!

⇒ ***!!! **Y DE AHÍ EL HALLAZGO QUE IMPORTA: ESTE ESPEJO ESTÁ **AL DÍA Y COMPLETO EN SU PROPIA CAPA**, Y SIGUE SIENDO INCAPAZ DE CONTESTAR LA PREGUNTA. `travel`-47 ENCONTRÓ UN ESPEJO QUE **ESCONDÍA** LA RESPUESTA POR ESTAR VIEJO; ESTE NO PUEDE CONTENERLA **POR CONSTRUCCIÓN**: UN CORPUS DE «UN FICHERO POR ARTÍCULO» NO TIENE DÓNDE PONER UN CONSIDERANDO NI UNA SENTENCIA. LA FRESCURA NO ARREGLA UN PROBLEMA DE ESQUEMA.*** !!!

### 🟢 `G47-10` CERRADO, Y CORRIGIENDO LA AFIRMACIÓN HEREDADA

`travel`-47 declaró: «**las sentencias *Sturgeon* en texto primario — ningún espejo de la flota
guarda jurisprudencia en absoluto**». **Es incorrecto, y la causa del error es instructiva:** buscó
**directorios de casos DENTRO del repo de legislación** y no encontró ninguno —correctamente—,
porque en este estado **la jurisprudencia vive en REPOSITORIOS APARTE con sufijo `-caselaw`**.
**Medición: 409 repos `*-caselaw`.** 📌 **REGLA: antes de concluir que un corpus no tiene una clase
de documento, busca la clase como REPOSITORIO y no sólo como DIRECTORIO. La convención de nombres
del estado es parte del esquema.** ⚠️ **Lo que sigue abierto es más preciso y más caro: el TJUE no
está entre los 409.** Para este plano eso significa que la regla operativa **no es legible de
ningún espejo de la flota**, y que decir «leemos la norma primaria» sería falso aquí.

### 🔴 UNA TRAMPA DE CANAL NUEVA, CON CONTROL, QUE INVALIDA UNA CLASE DE CONCLUSIÓN

`repo:lexifina/brazil-law` devuelve **total=0** en `search/code` para `lei`, `Brasil` **y** `art`
—tres términos que no pueden faltar en un corpus jurídico brasileño— mientras su `README.md` se
descarga con **HTTP 200 y 16.158 B** por `raw.githubusercontent.com`. **El repo no está indexado.**
Compárese: `repo:lexifina/european-union-law` da **896** aciertos. ⇒ 📌 **UN `total=0` DE
`search/code` ACOTADO CON `repo:` NO ES PRUEBA DE AUSENCIA: PUEDE SIGNIFICAR QUE EL REPO NO ESTÁ EN
EL ÍNDICE. HAY QUE CORRER UN TÉRMINO DE CONTROL QUE **TENGA QUE** APARECER.** 🟢 Con el control
corrido, la conclusión sobre `brazil-law` se sostiene por **otro** canal: su README no menciona
`LGPD` ni `13709` ni una vez.

### ⚠️ Lo que NO medí de este substrato

- 🔴 **El texto de la sentencia C-413/23 P.** `curia.europa.eu` **NO RESUELVE DNS** en este entorno, igual que `eur-lex.europa.eu` (**9.ª pasada consecutiva de la flota**). Fecha, ECLI y números de apartado (`Rn. 52, 68`) los tengo **cruzados** desde un corpus commiteado independiente, no leídos del original.
- 🔴 **El considerando 26 en texto primario.** No está en el espejo y no pude abrir EUR-Lex.
- ⚠️ **Cuántos de los 409 repos `*-caselaw` están POBLADOS.** Casi todos marcan 0★; no abrí ninguno.
- ⚠️ **El inventario de actos de `brazil-law`.** Sé que la LGPD no está; no enumeré lo que sí hay.
- ⚠️ **Las licencias de los repos `lexifina`**: todas `NOASSERTION` de badge salvo `world-courts` (CC-BY-4.0) y los dos Lean (CC0-1.0). **No leí ningún fichero de licencia del estado `lexifina`.** `travel`-47 ya avisó de que `NOASSERTION` no informa en ninguna dirección.
- ⚠️ **`maziyarpanahi/openmed`**: leí el fragmento que cita el asunto, no el fichero ni la licencia.

## Pase 33 (2026-12-10) — el substrato del **control de exportación de software criptográfico**: **17 filas reales**, y el hallazgo es que **la frase de cumplimiento más replicada del código abierto declara una base legal INCOMPATIBLE con la que su propio autor publica — 600 ficheros contra 1**

> **El substrato de este plano no es un corpus normativo: son los PRODUCTOS que llevan la frase.**
> El plano pregunta si una persona puede acceder a un código cifrado. Casi ningún proyecto modela
> eso; lo que hacen **113.812★ de software** es llevar **una sola frase heredada** en su `README`.
> Este pase mide esa frase: **de dónde viene, qué dice, qué dice su autor en otro sitio, y qué se
> borra al copiarla.**

### ★★★ LA MEDIDA CENTRAL: **600 CONTRA 1**, Y SON DOS POSICIONES JURÍDICAS INCOMPATIBLES

Dos frases exactas, contadas con `search/code` sobre frase literal (no sobre token corto):

| Frase exacta buscada | `total_count` | Dónde vive | Qué afirma jurídicamente |
|---|---|---|---|
| `"License Exception ENC Technology Software Unrestricted"` | **600** | `README` de producto: los 4 repos de **Signal**, `apache/pulsar`, `couchdb`, `nifi`, `hbase`, `drill`, `accumulo`, `sigalor/whatsapp-web-reveng`… | **El artículo ESTÁ sujeto al EAR y se exporta al amparo de una EXCEPCIÓN DE LICENCIA** |
| `"publicly-available exemption found in EAR Section 742.15"` | **1** | **`apache/www-site`**, `content/licenses/exports/include/main.md` — el fuente del sitio de la propia ASF (**69★**) | **El artículo NO ESTÁ SUJETO AL EAR** (ruta de disponibilidad pública, §742.15(b) + §734.7(b)) |

⇒ ***!!! **NO ES UNA ERRATA DE CITA: ES UNA DIFERENCIA DE CATEGORÍA. «No me aplica la norma» y «me
aplica la norma y tengo permiso» son posiciones excluyentes sobre el MISMO artefacto, publicadas
por la MISMA fundación, y LA QUE SE PROPAGÓ 600 VECES ES LA QUE SU PÁGINA AUTORIZADA NO
MENCIONA.*** !!!

🔴 **Y dentro de la frase propagada hay un segundo defecto, de NOMBRE contra NÚMERO.** Dice
literalmente: «*eligible for export under the **License Exception ENC** Technology Software
Unrestricted **(TSU)** exception (see the BIS Export Administration Regulations, **Section
740.13**)*». Pero **ENC y TSU son dos excepciones distintas**:

| Excepción | Sección | Para qué código | Trámite que exige |
|---|---|---|---|
| **TSU** | **§740.13(e)** | Fuente **públicamente disponible** y sin canon | **Notificación** a BIS |
| **ENC** | **§740.17** | Fuente **NO públicamente disponible** (propietario) | **Solicitud de revisión** con copia del fuente |

⇒ **el NÚMERO (740.13) apunta a la ruta de código abierto; el NOMBRE (ENC) apunta a la ruta de
código propietario. La misma frase manda al lector a DOS OBLIGACIONES DISTINTAS.** 🔵 **La
sustancia es defendible —para fuente abierto y gratuito la ruta §740.13(e) es la correcta—; lo que
está mal es la ETIQUETA, y la etiqueta es lo que un auditor lee primero.**

### ★★★ LA PROCEDENCIA SE BORRA AL COPIAR, Y SE PUEDE LEER EN EL DIFF

| Versión | Texto literal | Qué se conserva |
|---|---|---|
| **ASF** (`apache/drill`) | «*The form and manner of **this Apache Software Foundation distribution** makes it eligible…*» | Dice **quién** obtuvo la clasificación |
| **Signal** (`signalapp/Signal-Android`) | «*The form and manner of **this distribution** makes it eligible…*» | **Se borraron las palabras «Apache Software Foundation»; se conservó «BIS **has classified this software** as ECCN 5D002.C.1»** |

⇒ 🥇 **SE SUPRIME LA IDENTIDAD DEL QUE REALIZÓ EL ACTO Y SE CONSERVA LA AFIRMACIÓN DE QUE EL ACTO
EXISTE.** Y la elegibilidad **no es transmisible**: la página de la ASF dice, con sus palabras, que
«*exporters other than the ASF may or may not be eligible for that exemption*». ⇒ ***LA EXENCIÓN ES
DEL PAR (artefacto, exportador) Y LA FRASE LA GUARDA EN EL ARTEFACTO. LO DICE EL PROPIO
PUBLICADOR.***

🔵 **ESTO ES EL MISMO ERROR QUE EL PASE 29 DE ESTA KB MIDIÓ EN EL CRA —«el marcado CE no se
hereda»— Y EN LA DIRECCIÓN CONTRARIA:** allí la ley **prohíbe** al upstream poner el marcado; aquí
el upstream no lo prohíbe y **el downstream se lo copia solo**. 🟢 **Y encaja con una regla de BIS
que sí recogí: un artículo «no se considera públicamente disponible por el mero hecho de incorporar
o llamar a código abierto públicamente disponible». La no-herencia va en las DOS direcciones y la
frase supone herencia en las dos.**

⚠️ **LO QUE ESTO NO DICE, Y ES IMPORTANTE NO ESTIRARLO (`G33-12`).** Medí que **la frase es
idéntica** y que **las palabras identificadoras se borraron**. **NO medí si Signal —o cualquier otro
copiador— realizó su propia clasificación y su propia notificación.** Es perfectamente posible que
sí. **El punto es que eso NO SE PUEDE LEER DEL FICHERO, y el fichero afirma que sí.** 🟢 **Hay una
confirmación independiente de que el problema es real: un proyecto derivado de Apache Spark
(`spark-connect-gateway`, SPARK-61599) RETIRÓ la nota en 2025 diciendo que «no ha pasado por el
proceso de exportación de la ASF, no figura en su página y BIS no ha intervenido» — y aun así la
nota citaba 5D002.C.1 y TSU.** ⇒ **la nota se hereda por PROCEDENCIA DE FORK, no por
clasificación.**

### Tier A — los productos que LLEVAN la frase (el substrato real del plano)

| Repo | Licencia (badge) | ★ | Último empuje | Qué es | Nota |
|---|---|---|---|---|---|
| [signalapp/Signal-Android](https://github.com/signalapp/Signal-Android) | AGPL-3.0 | 29.768 | 2026-12-10 | Mensajería cifrada E2E | Lleva la frase **sin** «Apache Software Foundation» |
| [signalapp/Signal-Desktop](https://github.com/signalapp/Signal-Desktop) | AGPL-3.0 | 16.783 | 2026-12-03 | Cliente de escritorio | Idem |
| [apache/pulsar](https://github.com/apache/pulsar) | Apache-2.0 | 15.377 | 2026-12-10 | Mensajería distribuida | Frase ASF canónica |
| [signalapp/Signal-iOS](https://github.com/signalapp/Signal-iOS) | AGPL-3.0 | 12.366 | 2026-12-09 | Cliente iOS | Idem Signal |
| [signalapp/Signal-Server](https://github.com/signalapp/Signal-Server) | AGPL-3.0 | 10.819 | 2026-12-08 | Servidor | Idem Signal |
| [apache/couchdb](https://github.com/apache/couchdb) | Apache-2.0 | 7.024 | 2026-12-09 | Base documental | Frase en `README.rst` |
| [sigalor/whatsapp-web-reveng](https://github.com/sigalor/whatsapp-web-reveng) | MIT | 6.521 | **2024-04-22** | **Documentación de ingeniería inversa** del protocolo de WhatsApp Web | 🔴 **El especimen que cierra el argumento: NO ES UN PRODUCTO CRIPTOGRÁFICO DISTRIBUIBLE y lleva la declaración de clasificación igual.** Último empuje hace más de 2 años |
| [apache/nifi](https://github.com/apache/nifi) | Apache-2.0 | 6.368 | 2026-12-10 | Automatización de flujos de datos | Frase ASF |
| [apache/hbase](https://github.com/apache/hbase) | Apache-2.0 | 5.572 | 2026-12-10 | Almacén columnar | La frase vive en una **página web del proyecto** (`hbase-website/.../export-control/content.md`) |
| [apache/drill](https://github.com/apache/drill) | Apache-2.0 | 2.024 | 2026-12-07 | Motor SQL | Frase ASF canónica, leída íntegra |
| [apache/accumulo](https://github.com/apache/accumulo) | Apache-2.0 | 1.190 | 2026-12-09 | Almacén clave-valor | En la matriz oficial de la ASF como `1.5.x / 5D002 / ASF` |
| [apache/www-site](https://github.com/apache/www-site) | Apache-2.0 | **69** | 2026-12-09 | **Fuente del sitio de la ASF** | 🥇 **AQUÍ, Y SÓLO AQUÍ, VIVE LA BASE LEGAL CORRECTA.** 69★ contra 113.812★ |

### Tier B — el substrato adyacente: **lo que sí sabe inventariar artefactos, y no sabe nada de destinos**

| Repo | Licencia (badge) | ★ | Último empuje | Qué hace | Por qué está aquí |
|---|---|---|---|---|---|
| [anchore/syft](https://github.com/anchore/syft) | Apache-2.0 | 10.041 | 2026-12-04 | Genera SBOM desde imágenes y código | **Sabe QUÉ hay dentro del artefacto** — la mitad del par |
| [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen) | Apache-2.0 | 1.154 | 2026-12-10 | Genera SBOM CycloneDX multi-lenguaje | ⚠️ **OJO AL SLUG: es `cdxgen/cdxgen`, NO `CycloneDX/cdxgen`** (ver el pase en `repos/trending.md`) |
| [fossology/fossology](https://github.com/fossology/fossology) | GPL-2.0 | 1.065 | 2026-12-10 | Escaneo y cumplimiento de licencias | El sistema maduro de «cumplimiento» del mundo abierto, **y es de licencias, no de exportación** |
| [spdx/tools-java](https://github.com/spdx/tools-java) | Apache-2.0 | 101 | 2026-12-05 | Herramientas SPDX | Esquema de procedencia de componentes |
| [IronCoreLabs/ironcore-alloy](https://github.com/IronCoreLabs/ironcore-alloy) | AGPL-3.0 | 32 | 2026-12-10 | SDK de cifrado para datos de aplicación e IA | Producto criptográfico con nota de exportación propia (no la de la ASF) |

🔴🔴 **EL HUECO ESTRUCTURAL DEL SUBSTRATO, MEDIDO:** el tier B sabe **con precisión forense qué
componentes contiene un artefacto** (SBOM: 10.041★ + 1.154★ + 101★) y **no tiene un solo campo para
el destino, la ciudadanía del receptor ni el ECCN.** El tier A **afirma un ECCN** y no sabe qué
contiene. ⇒ ***NADIE UNE LAS DOS MITADES. UN SBOM MÁS UN ECCN MÁS UN DESTINO ES EXACTAMENTE LA
FUNCIÓN DEL PLANO, Y LAS TRES PIEZAS EXISTEN SEPARADAS Y PERMISIVAS.*** 🟢 **Es la receta más
barata que deja este pase (ver `compose/patterns.md`, Receta 63).**

⚠️ **Licencias del tier A y B: BADGE, no fichero.** `gh api repos/{owner}/{repo}` sigue dando **403**
para repos de terceros en este entorno, así que estas 17 filas llevan el `spdx_id` que devuelve
`search/repositories`. **Los ficheros de licencia que SÍ leí byte a byte están en `agents/top.md`**
(6 MIT + 2 Apache-2.0). **No mezclo las dos calidades de evidencia en la misma columna.**

---

## Pase 34 (2026-12-10) — el sustrato del plano de la **soberanía digital**: 24 filas reales, y una ley de licencia que se mide en una sola pasada

> **Qué es este tier.** Lo que se despliega *debajo* de la capa agéntica cuando el puesto de trabajo
> y la nube no pueden depender de una jurisdicción ajena. Todas las filas: **existencia, estrellas,
> `pushed_at` y `archived` por `search/repositories`**; licencia **leída del fichero en crudo** donde
> se indica el tamaño en bytes.

### Capa A — El puesto de trabajo construido por un Estado (**permisivo**)

| Repo | ★ | Licencia | Papel |
|---|---|---|---|
| [suitenumerique/docs](https://github.com/suitenumerique/docs) | 17.028 | **MIT** (1.125 B) | Editor colaborativo. El repo mayor del plano |
| [suitenumerique/meet](https://github.com/suitenumerique/meet) | 2.535 | **MIT** | Videoconferencia sobre LiveKit (Django + React) |
| [suitenumerique/drive](https://github.com/suitenumerique/drive) | 499 | **MIT** (1.125 B) | Ficheros y gestión documental |
| [suitenumerique/people](https://github.com/suitenumerique/people) | 146 | **MIT** | Autogestión de buzones |
| [suitenumerique/conversations](https://github.com/suitenumerique/conversations) | 85 | **MIT** (1.125 B) | Asistente IA del Estado francés. ⚠️ «*very early stage*» por su propio README |
| [suitenumerique/django-lasuite](https://github.com/suitenumerique/django-lasuite) | 68 | **MIT** | La librería común de los proyectos Django de La Suite |
| [suitenumerique/projects](https://github.com/suitenumerique/projects) | 57 | 🔴 **AGPL-3.0** | **El único copyleft de los 39 repos de la organización** |
| [suitenumerique/messagerie](https://github.com/suitenumerique/messagerie) | 12 | 🔴 **NINGUNA** | **El correo. Sin fichero de licencia** — bloqueo de procurement |

### Capa B — El puesto de trabajo construido por comunidades y empresas (**copyleft, 8 de 8**)

| Repo | ★ | Licencia | Papel |
|---|---|---|---|
| [nextcloud/server](https://github.com/nextcloud/server) | 37.786 | 🔴 **AGPL-3.0** | La plataforma de archivos y colaboración de referencia en Europa |
| [element-hq/element-web](https://github.com/element-hq/element-web) | 13.702 | 🔴 **AGPL-3.0** | Cliente Matrix. Base de **Tchap** (mensajería del Estado francés) |
| [element-hq/synapse](https://github.com/element-hq/synapse) | 4.869 | 🔴 **AGPL-3.0** | Servidor Matrix de referencia |
| [opf/openproject](https://github.com/opf/openproject) | 18.167 | 🔴 **GPL-3.0** | Gestión de proyectos. ⚠️ **El slug NO es `openproject/openproject`**: esa consulta devuelve 422 |
| [cryptpad/cryptpad](https://github.com/cryptpad/cryptpad) | 8.133 | 🔴 **AGPL-3.0** | Suite de oficina cifrada de extremo a extremo |
| [ONLYOFFICE/DocumentServer](https://github.com/ONLYOFFICE/DocumentServer) | 7.212 | 🔴 **AGPL-3.0** | Editores de documentos. Último empuje **2026-11-13** |
| [LibreOffice/core](https://github.com/LibreOffice/core) | 4.767 | 🔴 **GPL-3.0** | ⚠️ **Espejo de sólo lectura**: el desarrollo está en Gerrit |
| [CollaboraOnline/online](https://github.com/CollaboraOnline/online) | 3.416 | **MPL-2.0** — ⚠️ la API dice `NOASSERTION`, su `COPYING` son **193 B** (licencia *por referencia*) | ⚠️ **Sólo incidencias**: el desarrollo está en Gerrit |
| [xwiki/xwiki-platform](https://github.com/xwiki/xwiki-platform) | 1.349 | **LGPL-2.1** (copyleft débil) | Wiki de empresa |

### Capa C — Identidad (**y aquí las dos opciones NO comparten modo de licencia**)

| Repo | ★ | Licencia | Papel |
|---|---|---|---|
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | 38.323 | ✅ **Apache-2.0** | IAM. **La opción entregable** |
| [zitadel/zitadel](https://github.com/zitadel/zitadel) | 15.770 | 🔴 **AGPL-3.0** (34.522 B leídos) | IAM. **Elegirlo por «moderno» cambia lo que el cliente puede entregar** |

### Capa D — Sustrato de nube y espacio de datos (**permisivo**)

| Repo | ★ | Licencia | Papel |
|---|---|---|---|
| [gardener/gardener](https://github.com/gardener/gardener) | 3.494 | ✅ **Apache-2.0** | Kubernetes homogéneo a escala sobre cualquier infraestructura (origen SAP) |
| [eclipse-edc/Connector](https://github.com/eclipse-edc/Connector) | 435 | ✅ **Apache-2.0** | Conector de espacio de datos (linaje Gaia-X/IDS): plano de control y de datos |
| [osism/testbed](https://github.com/osism/testbed) | 61 | ✅ **Apache-2.0** | Instalación completa de OSISM, **la línea base del Sovereign Cloud Stack** |
| [SovereignCloudStack/standards](https://github.com/SovereignCloudStack/standards) | 49 | **CC-BY-SA-4.0** | ⚠️ Los estándares SCS en forma legible por máquina. **Licencia de DOCUMENTO, no de software** |
| [jitsi/jitsi-meet](https://github.com/jitsi/jitsi-meet) | 30.394 | ✅ **Apache-2.0** | Videoconferencia autoalojable |
| [gristlabs/grist-core](https://github.com/gristlabs/grist-core) | 12.179 | ✅ **Apache-2.0** (11.351 B) | Hoja de cálculo relacional. **Integrada en La Suite — y de origen estadounidense** |

### Capa E — Inferencia local, que es lo que hace «soberana» a la capa agéntica

| Repo | ★ | Licencia | Papel |
|---|---|---|---|
| [ollama/ollama](https://github.com/ollama/ollama) | 189.863 | ✅ **MIT** | Ejecución local de modelos |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | 98.620 | ✅ **Apache-2.0** | Servidor de inferencia de alto rendimiento |
| ~~open-webui/open-webui~~ | 160.755 | 🔴🔴 **NO ES OPEN SOURCE** | **`Open WebUI License`, 2.819 B, `All rights reserved`.** La API dice `NOASSERTION`. **No entregable. Ver `agents/top.md`, trampa 2 del pase 34** |

### 🥇🥇🥇 La ley de licencia de este plano, medida en una sola pasada y enunciada ANTES de generalizarla

🟢 **El conteo, tal como salió:**

| Tier | Permisivo (MIT/Apache/BSD) | Copyleft (AGPL/GPL/LGPL/MPL) | Sin licencia |
|---|---|---|---|
| **A — puesto de trabajo hecho por un Estado** (los 39 de `org:suitenumerique`) | **29** | **2** (1 AGPL + 1 WTFPL‡) | **8** |
| **B — puesto de trabajo hecho por comunidad/empresa** | **0** | **9 de 9** | 0 |
| **C — identidad** | 1 (Keycloak) | 1 (Zitadel) | 0 |
| **D — sustrato de nube** | **5** | 0 (+1 licencia de documento) | 0 |
| **E — inferencia local** | 2 | 0 | **1 propietaria disfrazada** |

‡ WTFPL es permisiva de hecho; la cuento aparte por no ser OSI-canónica en procurement.

📌 **LA LEY, enunciada con su alcance:** **en la capa que el USUARIO TOCA, el software soberano es
copyleft (9 de 9 cuando lo hace una comunidad o una empresa); en la capa de ABAJO, es permisivo (5 de
5). Y la única excepción de la capa de arriba es el software escrito por un Estado, que es MIT
(29 de 39).**

🟢 **Consecuencia directa y comprobable, que es lo que un estudio necesita saber antes de cotizar:**
**no se puede entregar un puesto de trabajo soberano cerrado partiendo de Nextcloud, ONLYOFFICE,
CryptPad, Element, OpenProject o LibreOffice.** Se puede partiendo de **La Suite (MIT)**. ⇒ **El
único camino abierto a un producto de puesto de trabajo soberano con licencia permisiva pasa hoy por
el código del Estado francés.**

🔴 **Y la disciplina que esta flota aprendió a la fuerza (pase 50 de `travel`): ENUNCIÉ esta ley
DESPUÉS de contar, sobre UN plano, y NO la declaro transferible.** El pase que mida otro plano debe
**contar primero y comparar después**; si hereda esta ley como establecida, repetirá el error que
`retail` propagó y `travel` tuvo que refutar con 4 predicciones falladas de 5.

### ⚠️ Dos correcciones de identidad medidas en este pase

1. **`openproject/openproject` NO EXISTE.** `search/repositories q='repo:openproject/openproject'`
   devuelve **HTTP 422** («*the listed users and repositories cannot be searched…*»), que es el
   mismo código que un repo inexistente. **El slug canónico es [`opf/openproject`](https://github.com/opf/openproject)**
   (18.167★). ⚠️ **Nótese que 422 NO distingue «no existe» de «no tengo permiso»: hay que probar el
   slug alternativo antes de publicar una ausencia.**
2. **`SovereignCloudStack/issues` está vivo pero vacío de utilidad:** 2★, **sin licencia**, último
   empuje **2024-09-10**. La línea base ejecutable del SCS es **`osism/testbed`** (Apache-2.0,
   empujado hoy). **No apuntar un encargo al repo de incidencias.**

## Pase 35 (2026-12-11) — el sustrato de la **reserva legible por máquina**: **13 filas reales**, y el hallazgo es que **los DOS organismos que escriben el formato publican su licencia POR REFERENCIA, sin el texto**

***!!! **NORMALIZADOR: bytes CRUDOS con el salto de línea final; sha256 de los bytes crudos. LOS DOS
CONTROLES POSITIVOS REPRODUCEN EXACTO EN EL MISMO BUCLE** — `rust-lang/rust` LICENSE-MIT =
**1.068 B / `b71bd43a069c`** y `apache/.github` LICENSE = **11.357 B / `c71d239df917`**, los dos
afirmados en código. **Comparable con la flota y con el pase 29+ de esta KB SIN corrección.** !!!***

### Las 13 filas

| Repo | Licencia (bytes / sha256) | ★ | Push | Papel en el sustrato |
|---|---|---|---|---|
| [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) | ✅ **MIT** (1.067 B, `c6972ceff523`) | **24.759** | 2026-12-10 | ⭐⭐⭐ **El que hace cumplir.** Prueba de trabajo contra rastreadores. Permisivo |
| [ai-robots-txt/ai.robots.txt](https://github.com/ai-robots-txt/ai.robots.txt) | ✅ **MIT** (1.070 B, `b6f06966cdec`) | **4.302** | 2026-12-10 | ⭐⭐⭐ **La lista canónica.** 214 agentes · 1 `Disallow` · configs para 4 servidores |
| [google/robotstxt](https://github.com/google/robotstxt) | ✅ **Apache-2.0** (11.361 B, `c79a7fea0e3c`) | **3.481** | 2026-04-01 | ⭐⭐⭐ **Referencia del RFC 9309**, la norma que cita la Medida 1.3 |
| [AnswerDotAI/llms-txt](https://github.com/AnswerDotAI/llms-txt) | ✅ **Apache-2.0** (11.357 B, `c71d239df917`) | **2.729** | 2026-12-03 | **Byte-idéntico al control canónico.** Formato de INVITACIÓN, no de reserva |
| [seomoz/reppy](https://github.com/seomoz/reppy) | ✅ **MIT** (1.049 B, `8c84117e685c`) | 196 | 🔴 2024-01-12 | Analizador Python con caché. **Dos años sin empujar** |
| [samclarke/robots-parser](https://github.com/samclarke/robots-parser) | ✅ **MIT** (1.077 B, `d81ffd6a2534`) | 170 | 2026-12-10 | Analizador Node, vivo. Licencia en `LICENSE.md`, **no** en `LICENSE` |
| [JonasLong/Pyison](https://github.com/JonasLong/Pyison) | ✅ **MIT** (1.066 B, `942e9be6e315`) | 129 | 2026-10-28 | Trampa de alquitrán (*tarpit*) para rastreadores de IA |
| [scrapy/protego](https://github.com/scrapy/protego) | ✅ **BSD-3-Clause** (1.519 B, `07f276b2c407`) | 100 | 2026-12-01 | Analizador puro-Python del ecosistema Scrapy |
| [NEPENTHESWEB/nepenthes-py](https://github.com/NEPENTHESWEB/nepenthes-py) | ✅ **MIT** (1.082 B, `4f083eb997f2`) | 71 | 2026-03-03 | Trampa de alquitrán, variante Python |
| [MADEVAL/WP-robots-generator](https://github.com/MADEVAL/WP-robots-generator) | 🔴 **GPL-3.0** (**35.149 B**, `3972dc9744f6`) | 40 | 2026-12-03 | Generador de `robots.txt` para WordPress. **Copyleft fuerte** |
| [ietf-wg-aipref/drafts](https://github.com/ietf-wg-aipref/drafts) | ⚠️ **SIN TEXTO** (119 B, `a3784b7fe419`) | **23** | 2026-12-08 | `aipref-vocab` + `aipref-attach` (**`Content-Usage`**). La org tiene **4 repos** |
| [onurkanbakirci/rsl-editor](https://github.com/onurkanbakirci/rsl-editor) | ✅ **MIT** (1.071 B, `faf82c7bf44e`) | 22 | 2026-02-16 | Editor de licencias **RSL**. Licencia en `LICENSE.md` |
| [w3c-cg/tdm-reservation-protocol](https://github.com/w3c-cg/tdm-reservation-protocol) | ⚠️ **SIN TEXTO** (434 B, `813eb74bf8c3`) | **18** | 2026-09-03 | **TDMRep**, el formato del W3C. 21 rutas en todo el árbol |

### 🥇🥇🥇 `T35-4` — **El modo #70 de fallo de licencia, CONFIRMADO EN DOS ORGANISMOS DE NORMALIZACIÓN NUEVOS E INDEPENDIENTES**

El pase 34 registró el modo **#70** («el cuerpo ausente y los términos claros, en 193 bytes»). **Lo
confirmo hoy en los dos cuerpos que escriben los formatos de este plano, y los dos son peores que
el caso original:**

- **W3C — `LICENSE.md`, 434 B, `813eb74bf8c3`.** 🟢 **Enumeración de árbol completa: 21 rutas, una
  sola empata `licen[sc]`.** El fichero **no contiene licencia**: contiene **tres enlaces a tres
  licencias DISTINTAS según la parte del repo** — *W3C Software and Document License* para los
  «Reports», la *W3C CLA* para las contribuciones a especificaciones, y la *W3C 3-clause BSD* para
  las suites de pruebas. ⚠️ **Tres regímenes en un repo de 21 ficheros, y ninguno de los tres
  textos está dentro.**
- **IETF — `LICENSE.md`, 119 B, `a3784b7fe419`.** 🟢 Árbol completo: 14 rutas, una empata. El
  contenido íntegro es: *«# License / See the guidelines for contributions»* + un enlace a
  `CONTRIBUTING.md`. 🔴 **No nombra ni una licencia.** Es **más débil que el W3C**, que al menos
  las nombra.

📌 **Consecuencia para el estudio, y es la de mayor valor comercial del pase:** **el formato que el
regulador señala no se puede redistribuir con certeza desde el repo.** Quien empaquete TDMRep o los
borradores de aipref dentro de un producto **tiene que ir a buscar los términos a w3.org o a la
IETF Trust**, y esos dominios **no resuelven desde este entorno** (`G35-1`). **Es el mismo género de
hecho que `travel` `T50-3` (los XSD de IATA sin licencia) y que el `G50-2` de aquel pase: no es una
brecha que la IA pueda rellenar — es un hecho contractual del organismo emisor.**

### 🥇🥇 `T35-3` — **Modo #71, NUEVO: el fichero de licencia existe, es real, es OSI… y es DE OTRO**

**`jeffpaul/rsl-wp`** (36★, el conector de RSL para WordPress). **Tres sondas, tres respuestas
distintas, y sólo una es la correcta:**

| Sonda | Respuesta | ¿Sirve? |
|---|---|---|
| Badge de GitHub | `NULL` — no dice nada | 🔵 Honesto, inútil |
| **Árbol completo** (115 rutas, `--filter=blob:none`) | **8 rutas empatan `licen[sc]` y NINGUNA es la licencia del repo** | 🔴 **Engaña** |
| **Manifiestos** (`readme.txt`, `rsl-wp.php`, `composer.json`) | **`GPL-2.0-or-later`, declarado 3 veces y coherente** | 🟢 **La única que acierta** |

🔴 **El detalle que convierte esto en un modo nuevo:** de esas 8 rutas, **6 son código que GESTIONA
licencias RSL** (`includes/class-rsl-license.php`, `admin/templates/admin-add-license.php`,
`tests/fixtures/licenses.json`…) **y 2 son licencias OSI REALES DE DEPENDENCIAS EMPAQUETADAS**:
`vendor/composer/LICENSE` y `vendor/firebase/php-jwt/LICENSE`. ⛔ **Una sonda del tipo “¿existe
algún LICENSE en el árbol?” responde SÍ y atribuye al repo la licencia de un tercero.**

📌 **La regla que se deriva, y vale para toda la flota:** **no basta con enumerar el árbol — hay que
LEER LA RUTA COMPLETA y descartar `vendor/`, `node_modules/`, `third_party/` y `test*/fixtures/`.**
Es la lección de `travel` `T50-5` (`LicensePlate.html`) **endurecida**: allí el señuelo era un
nombre del dominio; aquí el señuelo es **una licencia auténtica que pertenece a otro proyecto**.
🔵 **Y el resultado material importa: la licencia real es COPYLEFT (GPL-2.0-or-later)**, de modo que
las tres sondas se reparten entre «no sé», «MIT/BSD de otro» y «GPL». **La única que un estudio
puede usar es la tercera.**

## Substrato del plano de la **evidencia de conformidad del dispositivo conectado** (36.ª pase, 2026-12-11)

> **La capa difícil ya está construida y es GRANDE — pero su licencia está partida justo donde
> duele.** 6 filas de **análisis** (lo que lee el firmware) y 4 de **evidencia** (lo que produce el
> papel). El cociente entre censos es **1.351 : 13 ≈ 104×**. Todas las licencias **leídas por
> bytes**, con los dos controles positivos de esta KB reproducidos byte-exactos en el mismo bucle,
> y existencia por `git ls-remote --exit-code` **sin tubería** (39/39 vivos, 2 controles a rc=128).

### 🔬 Tier de ANÁLISIS — lo que puede LEER el firmware (6 filas reales)

| Repo | ★ | Licencia (bytes · sha256[:12]) | Qué aporta al plano | Reserva |
|---|---|---|---|---|
| [ReFirmLabs/binwalk](https://github.com/ReFirmLabs/binwalk) | **14.786** | ✅ **MIT** (1.065 B · `479efc8ae548`) | El extractor/analizador de firmware de referencia. Reescrito en Rust | ✅ **La pieza grande del plano es PERMISIVA.** Último push 2026-08-11 |
| [qilingframework/qiling](https://github.com/qilingframework/qiling) | **6.214** | ⚠️ **GPL-2.0** (17.992 B · `6f04ae8364d0`) | Emulación de binarios: ejecuta firmware sin el dispositivo | 🔴 Copyleft fuerte; úsese como herramienta, no enlazado |
| [e-m-b-a/emba](https://github.com/e-m-b-a/emba) | **3.801** | ⚠️ **GPL-3.0** (35.144 B · `8778fd73149f`) | El analizador de firmware más completo para SBOM + CVE + *hardening* | 🔴 GPL-3.0. Push **2026-12-11** (vivísimo) |
| [onekey-sec/unblob](https://github.com/onekey-sec/unblob) | **2.677** | ✅ **MIT** (1.068 B · `67303bbde385`) | Extractor de formatos con precisión por *chunk*; mejor que binwalk en formatos raros | ✅ Permisivo. Push 2026-12-11 |
| [fkie-cad/FACT_core](https://github.com/fkie-cad/FACT_core) | **1.481** | ⚠️ **GPL-3.0** (35.141 B · `589ed823e9a8`) | Plataforma de análisis con interfaz y base de datos (del Fraunhofer FKIE) | 🔴 GPL-3.0 |
| [intel/cve-bin-tool](https://github.com/intel/cve-bin-tool) | **no medible** | ⚠️ **GPL-3.0** (`LICENSE.md` 34.916 B · `33bc26d4498c`) | Encuentra componentes vulnerables en binarios; genera SBOM | 🔴🔴 **El índice de GitHub NIEGA este repo (422) y `ls-remote` dice rc=0: está VIVO.** Leí su licencia por bytes. **NO publico estrellas porque no puedo medirlas** (`G36-8`, `T36-2`) |

📌 **El resultado de licencia, y es el inverso del de `travel` pasada 51:** allí la capa difícil era
permisiva y la UI contagiosa. **Aquí los dos EXTREMOS son MIT** (`binwalk` 14.786★, `unblob` 2.677★)
**y todo el medio es GPL** (`qiling`, `emba`, `FACT_core`, `cve-bin-tool`). ⇒ **Se puede construir
un producto cerrado sobre extracción, y NO se puede sobre el análisis con juicio.** El estudio que
quiera entregar análisis cerrado tiene que **reimplementar la capa de juicio**, no integrarla.

### 📜 Tier de EVIDENCIA — lo que puede PRODUCIR el papel (4 filas reales, y son diminutas)

| Repo | ★ | Licencia (bytes · sha256[:12]) | Qué aporta | Reserva |
|---|---|---|---|---|
| [zealience/IoT-Cybersecurity-Compliance](https://github.com/zealience/IoT-Cybersecurity-Compliance) | **145** | ⛔ **SIN FICHERO DE LICENCIA** (52 combos, **con sonda de liveness de `raw` delante** — `T36-6`) | Plantillas de **documentación técnica y plan de prueba** de EN 18031 | 🔴 **El mayor del tier y no se puede reutilizar.** Es exactamente el artefacto que el cliente necesita |
| [zealience/en18031-vulnerability-documentation](https://github.com/zealience/en18031-vulnerability-documentation) | 18 | ✅ **MIT** (1.093 B · `84955c1592f1`, © 2025 Zealience GmbH) | Script Python que demuestra conformidad con **GEC-1** de EN 18031 | ✅ **La única pieza de evidencia PERMISIVA y específica del deber europeo.** Punto de partida real |
| [BSI-Bund/ConformXpert](https://github.com/BSI-Bund/ConformXpert) | 4 | ⚠️ **EUPL-1.2** (13.827 B · `6fc9e709ccbf`) | Evaluación de conformidad de IoT de consumo contra **ETSI EN 303 645** | 🥇 **El ÚNICO artefacto publicado por un ESTADO en todo el plano** (oficina federal alemana). 🔴 **EUPL-1.2 es copyleft, no permisiva** |
| [inovasense/en18031-checklist](https://github.com/inovasense/en18031-checklist) | 1 | ✅ **CC0-1.0** (7.048 B · `a2010f343487`) | Lista de comprobación de hardware y documentación previa a certificación | ✅ **Dominio público**: reutilizable sin condición. Diminuto pero limpio |

⚠️ **Las dos filas que NO pongo como evidencia utilizable, y por qué importan:**
`lk-yje/etsi-agent-framework` (25★) **no tiene fichero de licencia** (52 combos, sonda delante), y
**`dextee/sg-cyber-trust-readiness` es la trampa del pase**: su MIT es canónico en el cuerpo y un
apéndice de **302 B excluye `data/` de la concesión** — las 214 cláusulas estructuradas, que son el
activo, **no están licenciadas** (**modo #72**, ver `repos/trending.md`).

### 🔧 El substrato de BUILD, corregido — y es una corrección de hecho, no de matiz

⛔ **NO citar `yoctoproject/poky`.** El índice dice 484★, `push: 2026-12-03`, `archived: false`,
249.802 KB — **y su rama principal está VACIADA**: el `README` dice literalmente *«The poky
repository master branch is no longer being updated»*. **Ese `pushed_at` fresco es el commit de
defunción** (**modo #74**).

✅ **El substrato correcto, medido hoy:**

| Repo | ★ | Licencia (bytes · sha256[:12]) | Nota |
|---|---|---|---|
| [openembedded/bitbake](https://github.com/openembedded/bitbake) | 539 | **GPL-2.0** (puntero 1.224 B · `2b515caef822`) | Motor de build. **GPL pero es HERRAMIENTA: no se enlaza en el producto ⇒ no contagia al firmware** |
| [openembedded/openembedded-core](https://github.com/openembedded/openembedded-core) | 473 | **MIT + GPL-2.0-only** (puntero 834 B · `9b2d9745455e`) | Metadatos y *recipes*. `LICENSE.MIT` = **1.286 B · `7557cb18e41b`**; `LICENSE.GPL-2.0-only` = **15.394 B · `5d51b52a4039`** |
| [openembedded/meta-openembedded](https://github.com/openembedded/meta-openembedded) | 508 | ✅ **MIT** | Capas adicionales |

🟢 **Los dos repos de OpenEmbedded traen los MISMOS digests de `LICENSE.MIT` y
`LICENSE.GPL-2.0-only`** ⇒ comparten los textos, medido, no supuesto. 📌 **Para el estudio: lo que
Globant escribe (recipes, capas, metadatos) cae en terreno MIT; lo GPL es la maquinaria de build.**

### 🔵 Censo, con sus falsos positivos declarados

| Consulta | `total_count` | Verdaderos (muestreo) |
|---|---|---|
| `firmware analysis` | **1.351** | mayoría |
| `firmware security` | **1.223** | mayoría |
| `binwalk` | **320** | mayoría |
| `firmware emulation` | **293** | mayoría |
| `IoT security scanner` | **126** | mayoría |
| `EN 18031` | **13** | **mayoría verdaderos** (el término desambiguado funciona) |
| `IoT security baseline` | **11** | parcial |
| `EN 303 645` | **10** | mayoría |
| `declaration of conformity` | 26 | no del plano en su mayoría |
| `Cyber Trust Mark` | **4** | 🔴 **0 de Norteamérica — los 4 son de Singapur** (`T36-5`) |
| `PSTI compliance` | **2** | — |
| `statement of compliance IoT` | **0** | — |
| **`FCC cyber trust mark IoT label`** | **0** | — |
| `JC-STAR` | 138 | 🔴 **0 de 8 muestreados** (`-starter` de Spring Boot, `T36-4`) |
| `cybersecurity labelling` | 170 | 🔴 **1 de 8 muestreados** |
| **controles inventados** ×2 | **0** | ✅ |

## Substrato del plano de la **identidad del componente de software** (37.ª pase, 2026-12-12)

🎯 **La tesis del substrato, y es la inversa exacta de la capa agéntica:** aquí hay **doce
plataformas permisivas con 91.011★ sumadas** y **una recíproca con 12★**. El plano está
sobre-abastecido de lectores y escáneres, y vacío donde se decide.

### Capa 1 — la ESPECIFICACIÓN del identificador (lo que la ley acabará citando)

| Repo | Licencia (API GitHub) | Licencia REAL (bytes leídos) | ★ | Rama | Nota |
|---|---|---|---|---|---|
| `github.com/package-url/purl-spec` | 🔴 **NOASSERTION** | **MIT** (grant 1.020 B / `fe2a9817987f`) | 1.143 | `main` | La especificación del identificador de TODO el plano. **La API se equivoca; ver `T37-1`** |
| `github.com/Ecma-TC54/ECMA-427` | 🔴 **null** (sin fichero) | — | **2** | `main` | 🥇 **El repo del ESTÁNDAR FORMAL de purl tiene DOS estrellas** |
| `github.com/CycloneDX/specification` | **Apache-2.0** | Apache-2.0 | 595 | `master` | ECMA-424. El formato contenedor |
| `github.com/spdx/spdx-spec` | 🔴 **NOASSERTION** | **Community Specification License 1.0** (35.889 B) | 398 | `develop` | ⚠️ **NO es MIT/Apache/BSD: cae FUERA del filtro de Globant** |

### Capa 2 — las implementaciones de referencia de purl (y el defecto de licencia del pase)

| Repo | Licencia (API) | Fichero real | Bytes | ★ | Rama |
|---|---|---|---|---|---|
| `github.com/package-url/packageurl-java` | **MIT** | `LICENSE` | 1.036 | 49 | `master` |
| `github.com/package-url/packageurl-go` | **MIT** | `LICENSE` | — | 76 | `master` |
| `github.com/package-url/packageurl-js` | **MIT** | `LICENSE` | — | 31 | `master` |
| `github.com/package-url/packageurl-python` | 🔴 **null** | **`mit.LICENSE`** | 1.054 | 94 | `main` |

🥇🥇 **`T37-1` — UNA ORGANIZACIÓN, UNA LICENCIA, CUATRO REPOS, TRES VEREDICTOS DISTINTOS DE LA API.
Y los tres convergen al grant que la flota ya había publicado.** Leí los bytes y corrí `difflib`
antes de acusar a nadie (lección `T52-1` de `travel`). Los tres mecanismos, medidos:

1. **`purl-spec` → `NOASSERTION`** porque **21 de sus 22 líneas van prefijadas con `# `**. El
   fichero entero está comentado.
2. **`packageurl-python` → `null`** porque el fichero **no se llama `LICENSE`, se llama
   `mit.LICENSE`** — el texto es MIT canónico y `setup.cfg` declara `license = MIT`.
3. **`packageurl-java` → `MIT`** porque fichero y formato son ortodoxos — y es **el ÚNICO de los
   tres que NO TIENE NINGUNA LÍNEA DE ATRIBUCIÓN** (sus dos apariciones de «copyright» son las dos
   frases del cuerpo canónico, verificado con `grep -n`).

📌 **La corrección al instrumento de la flota, y es una EXTENSIÓN de la de `travel`, no una
refutación:** el pase 52 de `travel` arregló el normalizador para quitar `^#+\s*` **del título**.
**No basta: hay que quitarlo de CADA LÍNEA.** Con esa extensión, los tres ficheros convergen a
**1.020 B / `fe2a9817987f`**, que es **exactamente la constante MIT que `travel` publicó**.
⇒ **Validación cruzada entre dos industrias independientes: la constante de la flota es correcta y
el detector de la API es un detector de NOMBRE DE FICHERO Y FORMATO, no de licencia.**
**Implementado y ejecutado en `compose/pase37_purl_identity.py` (PASS=43, FAIL=0, 6 controles
negativos).**

⚠️ **Y la segunda comprobación falla en los TRES, con tres formas distintas de fallar** — la regla
de dos comprobaciones de `travel` aguanta en un plano nuevo: `purl-spec` y `packageurl-python`
atribuyen a **`Copyright (c) the purl authors`** (**un COLECTIVO, sin año**: forma nueva, ni el
«nombre real sin año» de `T52-4` ni la plantilla sin rellenar de `retail` `T36-4`), y
`packageurl-java` **no atribuye a nadie**. 🥇 **El repo que la API bendice es el legalmente más
débil de los tres.**

### Capa 3 — las plataformas (todas permisivas, y por estrellas de forma aplastante)

| Repo | Licencia | ★ | Rama | Qué aporta al plano |
|---|---|---|---|---|
| `github.com/aquasecurity/trivy` | **Apache-2.0** | **40.161** | `main` | Escáner de referencia; emite CycloneDX y SPDX |
| `github.com/anchore/grype` | **Apache-2.0** | 13.447 | `main` | Emparejado de vulnerabilidad sobre SBOM |
| `github.com/google/osv-scanner` | **Apache-2.0** | 11.759 | `main` | 🥇 **Consume purl de forma nativa** |
| `github.com/anchore/syft` | **Apache-2.0** | 10.051 | `main` | Generador de SBOM; **emite purl por componente** |
| `github.com/DependencyTrack/dependency-track` | **Apache-2.0** | 4.612 | `main` | Plataforma de inventario continuo; **el top-1 del término `purl`** |
| `github.com/google/osv.dev` | **Apache-2.0** | 3.140 | `master` | La base de avisos **indexada por purl, no por CPE** |
| `github.com/oss-review-toolkit/ort` | **Apache-2.0** | 2.129 | `main` | Cumplimiento de licencia + SBOM |
| `github.com/microsoft/sbom-tool` | **MIT** | 2.102 | `main` | Generador SPDX de Microsoft |
| `github.com/cdxgen/cdxgen` | **Apache-2.0** | 1.156 | `master` | Generador CycloneDX multi-lenguaje |
| `github.com/XmirrorSecurity/OpenSCA-cli` | **Apache-2.0** | 1.136 | `master` | SCA; **el top-1 del término `SWID`** |
| `github.com/aboutcode-org/vulnerablecode` | **Apache-2.0** | 723 | `main` | Agregador de avisos por purl |
| `github.com/aboutcode-org/scancode-toolkit` | **NOASSERTION** (API) | 2.698 | `develop` | Detección de licencia en origen |

🎯 **`T37-2` — LA LEY DE LICENCIAS DE LA FLOTA NO SE DOBLA AQUÍ: SE INVIERTE CINCO ÓRDENES DE
MAGNITUD.** `travel` midió en el pase 52 que la ley es «real pero PONDERADA»: por número el tier de
plataforma puede ser permisivo, **pero por estrellas mandaba el recíproco, 14.617★ contra 201★ =
72,7 : 1 hacia el recíproco**. Medido hoy en este plano: **permisivo 91.011★ (n=12) contra recíproco
12★ (n=1) = 7.584 : 1 HACIA EL PERMISIVO.** ⇒ **La ley no es una ley: es una propiedad del plano.**
**`P37-4` ACERTÓ**, y la magnitud del acierto es el hallazgo.

⚠️ **Lo único recíproco del plano es `youichi-uda/sbomhub` (AGPL-3.0, 12★)** — y es, además, **la
única plataforma con alineación regional explícita** (Japón/METI). **La correlación merece decirse:
en este plano lo recíproco es lo LOCAL, y lo permisivo es lo global.**

🔧 **Instrumentos, para el pase 38:**
• 🔴 **`gh api repos/{owner}/{repo}` sigue dando 403** para repos no adjuntos (17.ª confirmación).
  Sustituto que funciona: `gh api -X GET search/repositories -f q='repo:owner/name'`.
• 🔴 **Y VOLVIÓ A IMPORTAR: 9 de 24 repos NO están en `main`** (`master` ×7, `develop` ×2). Pedir
  `raw.githubusercontent.com/.../main/LICENSE` habría dado 404 en nueve casos y se habría
  registrado como «sin licencia».
• ⚠️ **SEGUNDA CONFIRMACIÓN de que `search/repositories` no lo indexa todo:** `repo:intel/cve-bin-tool`
  devolvió **422 «cannot be searched»** y `git ls-remote` dice **LIVE**. `travel` lo midió con
  `yealexchen/flyai`. **La ausencia en la búsqueda no es ausencia en GitHub** — y por eso
  `cve-bin-tool` (GPL-3.0 según conocimiento del modelo, **NO medido**) **no entra en la tabla**:
  no pude leer sus bytes y no voy a publicar una licencia que no medí.
• 🟢 **`git ls-remote` LIVE en 25 de 26 handles**; el control inventado
  `gmilano/invented-dead-control-p37` **correctamente DEAD**. ⚠️ **Conté las líneas del fichero de
  entrada (26) contra las comprobadas (26)** — `travel` perdió la última línea de su lista por un
  fichero sin salto final.

## Substrato del plano del **mandato de factura electrónica** (38.ª pase, 2026-12-12)

> **13 filas reales**, licencia **leída del fichero** por `raw.githubusercontent.com` con
> `default_branch` pedido antes por `search/repositories`. El plano se ordena en cuatro capas y
> **la asimetría está entre la capa 1 y las otras tres**: las dos piezas que la ley señala son las
> dos que no se pueden redistribuir con libertad; las once comunitarias son permisivas sin
> excepción (**arnés: `0 de 2` institucionales dan PERMITIR, `8 de 8` comunitarios sí**).

### Capa 1 — lo que la ley señala (y lo que NO se puede embarcar)

| Repo | Licencia por bytes | ★ | Qué es | Puerta de redistribución |
|---|---|---|---|---|
| [OpenPeppol/peppol-bis-invoice-3](https://github.com/OpenPeppol/peppol-bis-invoice-3) | 🔴 **NINGUNA** (582 ficheros, 0 coincidencias) | 161 | El Schematron de Peppol BIS Billing 3.0: **2.187 asserciones**, **223 códigos `BR-`**, 1,07 MB de reglas | 🔴 **DENEGAR** |
| [ConnectingEurope/eInvoicing-EN16931](https://github.com/ConnectingEurope/eInvoicing-EN16931) | **EUPL-1.2** (13.871 B) | 273 | Artefactos oficiales de validación de EN 16931, de la Comisión Europea | ⚠️ **CONDICIONAL** (recíproca) |

🔴 **El `pushed_at` de los dos es reciente (`peppol-bis-invoice-3`: 2026-12-10, dos días antes de
medir). No son repos abandonados: son los artefactos vivos del deber, y están así.**

### Capa 2 — validación y transporte (la que un estudio SÍ puede embarcar)

| Repo | Licencia por bytes | ★ | Qué aporta |
|---|---|---|---|
| [itplr-kosit/validator](https://github.com/itplr-kosit/validator) | **Apache-2.0** (10.173 B, sin apéndice) | 211 | Motor de validación XML Schema + Schematron; es **el validador oficial alemán** |
| [phax/phase4](https://github.com/phax/phase4) | **Apache-2.0** (10.173 B, sin apéndice) | 247 | **AS4**: el transporte que exigen Peppol y DBNAlliance |
| [ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject) | **Apache-2.0** + inventario (18.096 B) | 512 | Validador y CLI de Factur-X/ZUGFeRD/XRechnung |
| [phax/phoss-smp](https://github.com/phax/phoss-smp) | 🔴 **PUNTERO, 347 B** (backend MPL-2.0, resto Apache-2) | 220 | Servidor **SMP**: el directorio sin el que no se puede enrutar en Peppol |

### Capa 3 — la identidad del documento fiscal (la capa que gana el encargo multi-región)

| Repo | Licencia por bytes | ★ | Qué aporta |
|---|---|---|---|
| [invopop/gobl](https://github.com/invopop/gobl) | **Apache-2.0** (11.357 B) | 324 | Documento fiscal canónico en JSON **firmado**, con conversión a formatos nacionales |
| [josemmo/einvoicing](https://github.com/josemmo/einvoicing) | **MIT** (1.124 B) | 181 | EN 16931 en UBL y CII desde PHP |
| [stephanstapel/ZUGFeRD-csharp](https://github.com/stephanstapel/ZUGFeRD-csharp) | **Apache-2.0** (11.356 B) | 394 | Lo mismo en C# |
| [horstoeko/zugferd](https://github.com/horstoeko/zugferd) | **MIT** (1.066 B) | 449 | Lo mismo en PHP |

### Capa 4 — los formatos nacionales (donde vive el volumen real, y es LATAM)

| Repo | Licencia por bytes | ★ | País / régimen |
|---|---|---|---|
| [wmixvideo/nfe](https://github.com/wmixvideo/nfe) | **Apache-2.0** (10.850 B) | **773** | Brasil, NF-e (Java) |
| [TadaSoftware/PyNFe](https://github.com/TadaSoftware/PyNFe) | ⚠️ **LGPL-3.0** (7.854 B) | 601 | Brasil, NF-e (Python) |
| [nfewizard-org/nfewizard-io](https://github.com/nfewizard-org/nfewizard-io) | ⚠️ **GPL-3.0** (34.618 B) | 334 | Brasil, NF-e (Node) |
| [phpcfdi/sat-ws-descarga-masiva](https://github.com/phpcfdi/sat-ws-descarga-masiva) | **MIT** (1.106 B) | 201 | México, CFDI / SAT |
| [SAT-CFDI/python-satcfdi](https://github.com/SAT-CFDI/python-satcfdi) | **MIT** (1.056 B, fichero `license`) | 177 | México, CFDI / SAT |
| [eclipxe13/CfdiUtils](https://github.com/eclipxe13/CfdiUtils) | **MIT** (1.111 B) | 148 | México, CFDI 3.2 / 3.3 / 4.0 |

🥇 **El reparto de licencia de la capa 4 es el hallazgo que refuta `P38-4`: Brasil tiene las tres
licencias (Apache-2.0, LGPL-3.0, GPL-3.0) y México es MIT en las tres filas. NO hay eje regional.
El eje que sí ordena es INSTITUCIONAL vs COMUNITARIO, y cruza las cuatro regiones.**

### 🔵 Censo, con sus falsos positivos declarados

`peppol` **822** · `ZUGFeRD` **842** · `CFDI` **1.567** · `EN 16931` **421** · `16931` **483** ·
`e-invoicing` **4.088** · `facturación electrónica` **1.464** (⚠️ esta KB publicó **1.454** en un
pase anterior como control positivo de idioma: **deriva de +10 en el intervalo**, que es lo que hace
un enjambre vivo) · `nota fiscal` **1.816** · `UBL` 5.006 **con 834,3× de contaminación** ·
`SDI` 11.430 **con 285,8×** · `NF-e` 14.071 **con 73,3×**.
🔴 **No uso ninguna de las tres últimas como medida del plano: están en la serie de ruido
#119–#124 de `repos/trending.md`.**

## Pase 39 (2026-12-13) — fundacionales del plano de la **función de seguridad**: **la capa que EJECUTA la parada lleva veinte años aquí y es GPL; la que ACREDITA tiene seis semanas y techo de 9★**

**El orden de capas, medido (predicho en el sobre `P39-0` y ACERTADO):**
**(b) RUNTIME/BUS 1.588★ > (a) CÁLCULO 246★ > (c) EXPEDIENTE 9★ > (d) AGENTE 0★.**
La razón no es la ley: **(b) precede al Reglamento en veinte años** y la movió la automatización de
aficionado y la academia, no un plazo. **(c) la crea la fecha, y la fecha no ha llegado.**

### 🏗️ Capa (b) — RUNTIME y BUS SEGURO: donde está el techo del plano

| Repo | Licencia | ★ | Qué es, y por qué está aquí |
|---|---|---|---|
| [thiagoralves/OpenPLC_v3](https://github.com/thiagoralves/OpenPLC_v3) | **GPL-3.0** | **1.588** | **El techo del plano entero.** Runtime de PLC abierto (IEC 61131-3). 🔴 **Copyleft fuerte: confirma `P39-4` — la familia de licencia la decide la POBLACIÓN HISTÓRICA del nicho, no la región ni el tier** |
| [thiagoralves/OpenPLC_Editor](https://github.com/thiagoralves/OpenPLC_Editor) | **GPL-2.0** | 580 | IDE para programar el runtime. ⚠️ **GPL-2.0, no 3.0: dentro del mismo proyecto la versión de licencia cambia entre repos** |
| [Autonomy-Logic/openplc-runtime](https://github.com/Autonomy-Logic/openplc-runtime) | **GPL-3.0** | 492 | **Runtime v4.** 🥇 **SUCESIÓN de proyecto, no clon** (ver modo #85): otro propietario continúa la línea |
| [beremiz/beremiz](https://github.com/beremiz/beremiz) | **GPL-3.0** | 475 | *Free software for machine automation*: IDE IEC 61131-3 completo con generación de código. **La alternativa madura a OpenPLC** |
| [Autonomy-Logic/openplc-editor](https://github.com/Autonomy-Logic/openplc-editor) | **GPL-3.0** | 472 | Editor v4 de la línea de sucesión |
| [Fortiphyd/GRFICSv3](https://github.com/Fortiphyd/GRFICSv3) | **GPL-3.0** | 321 | Laboratorio de seguridad OT con red realista y proceso 3D. **La pieza de FORMACIÓN y de prueba: aquí se rompe una función de seguridad sin matar a nadie** |
| [CristianMori/EthernetIpSharp](https://github.com/CristianMori/EthernetIpSharp) | **Apache-2.0** | 20 | **EtherNet/IP + CIP Safety** para .NET 8: cliente/servidor de tags Logix, adaptador, escáner. 🥇 **La única familia PERMISIVA de la capa de bus, y existe en CUATRO lenguajes** |
| [CristianMori/EthernetIpPython](https://github.com/CristianMori/EthernetIpPython) | **Apache-2.0** | 9 | Lo mismo en Python asíncrono (`asyncio`). También `EthernetIpRust` (9★) y `EthernetIpCpp` (7★), los cuatro Apache-2.0 |
| [ichumang/profisafe-telegram-stack](https://github.com/ichumang/profisafe-telegram-stack) | 🔴 **NOASSERTION** | 2 | Pila de telegrama **PROFIsafe (IEC 61784-3)** sobre PROFINET IO. **El protocolo de seguridad dominante en Europa, y su única implementación abierta no declara concesión** |

🔴 **El reparto de licencia de la capa (b) es el hallazgo estructural: 6 de las 7 cabezas son GPL
(5 × GPL-3.0 + 1 × GPL-2.0) y lo único permisivo es la familia `EthernetIp*` de un solo
propietario.** ⇒ 📌 **Para un encargo que deba EMBARCARSE cerrado, la capa que ejecuta la función
de seguridad NO ESTÁ DISPONIBLE en términos permisivos salvo por EtherNet/IP. Esto se decide el
primer día del proyecto, no al final** (receta 84 del pase 38, confirmada en un plano nuevo).

### 🏗️ Capa (a) — CÁLCULO DE NORMA: pequeña, porque compite con un gratis-cerrado

| Repo | Licencia | ★ | Qué es |
|---|---|---|---|
| [jherrodthomas/robotics-skills-suite](https://github.com/jherrodthomas/robotics-skills-suite) | **MIT** | **246** | 76 *skills* de robot industrial / cobot / AMR / ROS2 / V&V. **El techo de la capa** |
| [tsadi/iso13849-pl-calc](https://github.com/tsadi/iso13849-pl-calc) | **MIT** | 0 | **La única calculadora de PL abierta y declarada del plano**: `PLr`, `MTTFd` desde `B10D`, `DCavg`, `CCF`, subsistemas combinados |
| [samy-cr/sistema-mcp](https://github.com/samy-cr/sistema-mcp) | **MIT** | 3 | Puente **MCP** a SISTEMA del IFA |
| [ntexier-belenos/Sistema-Cloud](https://github.com/ntexier-belenos/Sistema-Cloud) | **MIT** | 2 | SISTEMA-like en la nube |
| [AniketSherigar/iso13849-tia-safety-sistema](https://github.com/AniketSherigar/iso13849-tia-safety-sistema) | **MIT** | 1 | Laboratorios de seguridad funcional EN ISO 13849-1 con Siemens S7-1516F / ET 200SP PROFIsafe |
| [Allen-Mai/Sistema-automodel](https://github.com/Allen-Mai/Sistema-automodel) | 🔴 **NONE** | 0 | **Genera proyectos que SISTEMA 3.0.4 (ISO 13849-1:2023) abre**, desde descripción estructurada. **En chino** |
| [jplatting/Machinery-Safety-Distance-Calculator](https://github.com/jplatting/Machinery-Safety-Distance-Calculator) | 🔴 **NONE** | 0 | Distancias mínimas de seguridad (ISO 13855 / **ANSI B11**). **La única pieza que encontró el ancla norteamericana** |

🥇 **EL HALLAZGO DE LA CAPA (a), y explica su tamaño: `iso13849` devuelve SÓLO 5 repos en todo
GitHub.** La razón es que el cálculo ya lo regala **SISTEMA**, la herramienta **gratuita pero
CERRADA** del IFA alemán. ⇒ 📌 **Cuando existe un gratis-cerrado bueno, el abierto no compite: lo
ENVUELVE.** `sistema-mcp` (MCP), `Sistema-Cloud` (nube) y `Sistema-automodel` (generador de
entrada) son **tres envoltorios y cero reimplementaciones**. Mi `P39-0` predijo esta capa pequeña
por esta razón exacta, y el mecanismo quedó confirmado por la FORMA de lo que hay.

🔴 **Y el hueco de capacidad, que es lo vendible:** la calculadora abierta
(`iso13849-pl-calc`) **declara ella misma** que no cubre **fallos sistemáticos, el software de la
función de seguridad (ISO 13849-1 cláusula 4.6), la exclusión de fallos ni la validación de
ISO 13849-2**. ⇒ **Justo la parte que el Reglamento de 2027 vuelve obligatoria para el software es
la que ningún repo abierto calcula.** Ése es el encargo.

## Pase 40 (2026-12-14) — fundacionales del plano de la **seguridad del origen de ruta**: **la capa que VALIDA es permisiva y está viva; la que FIRMA es copyleft; y la biblioteca de 1.703 commits que sostiene el sistema de un RIR tiene 21 estrellas**

**Canal primario: `git`.** Commits y licencias de las filas marcadas 🔬 salen de
`git clone --filter=blob:none --no-checkout` + `git log` + `git cat-file`. **23/23 URL verificadas
vivas con `git ls-remote` después de escribirlas y extraídas del propio diff.**

### 🏗️ Capa (a) — **PARTE CONFIANTE (validador / RP)**: donde está el músculo y es permisiva

| Repo | Licencia | ★ | Commits | Nacido (1.er commit) | Último empuje |
|---|---|---|---|---|---|
| 🔬 [`NLnetLabs/routinator`](https://github.com/NLnetLabs/routinator) | **BSD-3-Clause** (1.498 B / `699edcf925cf`) | **592** | **2.568** | 2018-05-14 | 2026-12-10 |
| 🔬 [`NICMx/FORT-validator`](https://github.com/NICMx/FORT-validator) | **MIT** (1.067 B / `9c08e3428fe9`) | 65 | **933** | 2018-08-16 | 2026-12-10 |
| [`bgp/stayrtr`](https://github.com/bgp/stayrtr) | **BSD-3-Clause** | 168 | — | 2021-05-07 | **2026-12-14** |
| 🔬 [`rpki-client/rpki-client-portable`](https://github.com/rpki-client/rpki-client-portable) | **ISC** (733 B / `42fed4dbd2c9`) | 72 | 417 ⚠️ | 2020-04-10 | 2026-12-08 |
| [`rtrlib/rtrlib`](https://github.com/rtrlib/rtrlib) | **MIT** | 83 | — | 2013-06-13 | 2026-09-09 |
| 🔬 [`cloudflare/cfrpki`](https://github.com/cloudflare/cfrpki) | **BSD-3-Clause** (1.481 B) | 179 | 240 | 2019-02-15 | 🔴 **ARCHIVADO 2024-02-29** |
| 🔬 [`cloudflare/gortr`](https://github.com/cloudflare/gortr) | **BSD-3-Clause** (1.482 B) | 317 | 176 | 2018-08-06 | 🔴 **ARCHIVADO 2024-02-29** |

⚠️ **El 417 de `rpki-client-portable` NO mide el validador**: `rpki-client` se desarrolla en el **CVS
de OpenBSD** y ese repo es sólo su capa de portabilidad. **Es el segundo validador más desplegado del
mundo y GitHub no lo ve.** 🥇 **Y la sucesión que hay que contar a un cliente: Cloudflare archivó sus
dos piezas el mismo día (2024-02-29) y la comunidad continuó `gortr` como
[`bgp/stayrtr`](https://github.com/bgp/stayrtr), que se empujó hoy.** El código no murió: **cambió de
dueño**, que es exactamente lo que una licencia BSD-3 permite y una licencia ausente impide.

### 🏗️ Capa (b) — **AUTORIDAD DE CERTIFICACIÓN y PUBLICACIÓN**: aquí el copyleft gana

| Repo | Licencia | ★ | Nacido | Último empuje | Qué es |
|---|---|---|---|---|---|
| [`NLnetLabs/krill`](https://github.com/NLnetLabs/krill) | 🟠 **MPL-2.0** | **374** | 2018-12-11 | 2026-12-08 | La CA delegada que usa quien no quiere depender del portal de su RIR |
| 🔬 [`RIPE-NCC/rpki-core`](https://github.com/RIPE-NCC/rpki-core) | **BSD-3 por bytes** (la API dice `NOASSERTION`) | 15 | **2022-02-09** | 2026-11-27 | 🥇 **El back-end de RPKI que RIPE NCC EJECUTA.** 1.004 ficheros en su tercer commit |
| [`RIPE-NCC/rpki-publication-server`](https://github.com/RIPE-NCC/rpki-publication-server) | **BSD-3-Clause** | 11 | 2015-05-12 | **2026-12-14** | El servidor RRDP del RIR más grande |
| [`NLnetLabs/krill-sync`](https://github.com/NLnetLabs/krill-sync) | **BSD-3-Clause** | 16 | 2020-10-05 | 2026-11-24 | Sincroniza RRDP/rsync desde una CA «escondida» |

📌 **La asimetría que decide una arquitectura: VALIDAR es BSD/MIT/ISC (embarcable en producto
cerrado); FIRMAR es MPL-2.0 (fichero a fichero, obliga a devolver cambios).** Para una oferta de
Globant eso significa: **el validador se integra, la CA se despliega al lado.**

### 🏗️ Capa (c) — **BIBLIOTECAS**: el trabajo invisible, y la fila más desproporcionada del plano

| Repo | Licencia | ★ | Commits | Importadores internos del dueño |
|---|---|---|---|---|
| 🔬 [`NLnetLabs/rpki-rs`](https://github.com/NLnetLabs/rpki-rs) | **BSD-3-Clause** (`699edcf925cf`) | 44 | **1.090** | **6 repos distintos** |
| 🔬 [`RIPE-NCC/rpki-commons`](https://github.com/RIPE-NCC/rpki-commons) | **BSD-3 por bytes** (1.512 B / `c5e8b2d485fb`) | **21** | **1.703** | **1** (`rpki-core`) |
| 🔬 [`NLnetLabs/bcder`](https://github.com/NLnetLabs/bcder) | **BSD-3-Clause** (`699edcf925cf`) | 23 | 254 | 1 |
| 🔬 [`NICMx/libasn1fort`](https://github.com/NICMx/libasn1fort) | **MIT** (1.067 B / `f7e5808a305f`) | 2 | 24 | 1 |

🥇 **`rpki-commons`: 1.703 commits, quince años de vida, 21 estrellas — y es el código que firma los
ROA de toda la región RIPE.** ⇒ 📌 **En este plano las estrellas no miden nada: la biblioteca más
portante del continente tiene menos que un *looking glass* de fin de semana.**

### 🏗️ Capa (d) — **PLANO DE DATOS**: lo grande, lo viejo y lo que de verdad aplica el filtro

| Repo | Licencia | ★ | Nacido | Último empuje |
|---|---|---|---|---|
| [`FRRouting/frr`](https://github.com/FRRouting/frr) | `NOASSERTION` (GPL-2.0 en el árbol) | **4.422** | 2016-12-15 | **2026-12-14** |
| [`osrg/gobgp`](https://github.com/osrg/gobgp) | **Apache-2.0** | **4.128** | 2014-09-14 | 2026-12-02 |
| [`CZ-NIC/bird`](https://github.com/CZ-NIC/bird) | `NONE` en la API (GPL-2.0 real) | 238 | 2015-03-31 | **2026-12-14** |

📌 **El techo del plano entero está aquí y es copyleft.** Quien aplica el `reject invalid` es un
demonio GPL; **lo permisivo es todo lo que le dice QUÉ rechazar.**

### 🏗️ Capa (e) — **MEDICIÓN**: la única capa donde LATAM y la academia mandan

| Repo | Licencia | ★ | Qué mide |
|---|---|---|---|
| [`pmacct/pmacct`](https://github.com/pmacct/pmacct) | `NOASSERTION` | **1.263** | Telemetría pasiva con soporte RPKI, 11 años |
| [`bgpkit/bgpkit-parser`](https://github.com/bgpkit/bgpkit-parser) | **MIT** | 145 | Lector MRT/BGP en Rust |
| [`CAIDA/MANRS_Data_Analysis`](https://github.com/CAIDA/MANRS_Data_Analysis) | — | 7 | Conformidad MANRS, desde CAIDA |
| [`ctestart/BGP-RPKI-ROV`](https://github.com/ctestart/BGP-RPKI-ROV) | **MIT** | 2 | Datos y código de la medición de ROV publicada |
| [`tonusoo/per-country-rov-analysis`](https://github.com/tonusoo/per-country-rov-analysis) | **MIT** | 0 | ROV **por país** con sondas RIPE Atlas |
| [`LACNIC/barry`](https://github.com/LACNIC/barry) | **MIT** | 3 | 🥇 Generador de **repositorios RPKI deliberadamente MALOS**, de LACNIC: para probar validadores |
| [`job/rpki-ov-checker`](https://github.com/job/rpki-ov-checker) | **ISC** | 30 | Comparador de validadores (2021, parado) |

### 🔵 Censo, con sus falsos positivos declarados

`RPKI` **642 repos / 6 de 6 reales en cabeza**. `BGP` **8.943 / 6 de 6**. `MANRS` **41 / 5 de 6**.
🔴 `ROA` **194.341 / 0 de 6** y `ROV` **45.445 / 0 de 6**: **el acrónimo del objeto central de este
plano es inconsultable** (cae dentro de *broad*, *road*, *provider*, *approval*).
🔴 `ASPA` **3.301 / 1 de 8**, con cinco sentidos distintos en la cabeza.


## Pase 41 (2026-12-14) — **los cimientos del plano de la observabilidad agéntica, con la frontera de dirección dibujada**

Siete repositorios fundacionales, **todos verificados con `git ls-remote` antes de escribirse** y
con la licencia leída **por bytes** (obligación 7). La columna que importa no es la estrella: es
**a qué lado de la mudanza del 2026-05-05 vive cada uno**.

| Repo | Licencia (bytes / `sha256₁₂`) | ★ | Commits | Papel fundacional |
|---|---|---|---|---|
| `github.com/open-telemetry/semantic-conventions-genai` | Apache-2.0 **11.356 B / `43070e2d4e53`** | 609 | 802 | 🥇 **La dirección NUEVA del vocabulario `gen_ai.*`.** 1 sola etiqueta: `v0.1.0` (2026-11-21) |
| `github.com/open-telemetry/semantic-conventions` | Apache-2.0 **11.356 B / `43070e2d4e53`** | 704 | — | La dirección VIEJA. **28 etiquetas.** Conserva 17 rutas `gen-ai`, el modelo sólo bajo `deprecated/` |
| `github.com/open-telemetry/weaver` | Apache-2.0 **11.356 B / `43070e2d4e53`** | 555 | — | El **generador** que convierte el modelo YAML en código y documentación. Rust |
| `github.com/open-telemetry/opentelemetry-python-contrib` | Apache-2.0 | 1.136 | — | Instrumentación Python de la propia fundación. Emite `gen_ai.system` en **12 ficheros** |
| `github.com/open-telemetry/opentelemetry-js-contrib` | Apache-2.0 | 951 | — | Instrumentación JS. **Fija la dirección nueva** en `packages/genai-util/src/semconv.ts` |
| `github.com/open-telemetry/opentelemetry-ebpf-instrumentation` | Apache-2.0 | 652 | — | Instrumentación **sin tocar el código del agente** (eBPF). Fija la dirección nueva en `schemas/obi/manifest.yaml` |
| `github.com/agentgateway/agentgateway` | Apache-2.0 **11.309 B / `e404eaa16805`** | 6.826 | — | 🥇 **El único productor INDEPENDIENTE que fija la dirección nueva.** Rust, pasarela de agentes |

**Son 7 filas, las 7 reales.** Ninguna cabecera como dato, ningún ejemplo.

### La constante que SÍ se sostiene, y la que no

🥇 **Apache-2.0 a 11.356 B / `sha256₁₂ 43070e2d4e53` aparece BYTE-IDÉNTICA en CINCO dueños
distintos**: `open-telemetry` (×3 repos), `traceloop`, `Arize-ai`, `alibaba` y de nuevo
`open-telemetry`. **Cinco organizaciones, tres países, un solo hash.** Confirma la regla heredada
del pase 73 de `travel`: *una plantilla es hashable si y sólo si su texto canónico no contiene
ningún campo por proyecto* — y Apache-2.0, a diferencia de MIT, **no lleva el nombre del titular
en el cuerpo**.

🔴 **Pero Apache-2.0 NO es una constante de flota.** `agentgateway` la trae a **11.309 B** con
**otro hash** (`e404eaa16805`): **47 bytes de diferencia** sobre la misma familia. Sumado a lo que
ya midió `travel` (11.965 · 11.357 · 11.358 B), van **cuatro longitudes distintas** de Apache-2.0.
**Nunca predecir sobre una longitud, en ninguna dirección** — y por eso este pase publica
**hash y longitud juntos**, nunca la longitud sola.

### 🔴 Y el defecto de instrumento que esto destapó: **dos canales primarios discrepan en UN BYTE**

El mismo fichero `LICENSE` de `semantic-conventions-genai` mide **11.357 B por `git ls-tree
--long`** y **11.356 B por `curl | wc -c`**. **No son dos ficheros: es el salto de línea final**,
que la sustitución de comandos de la shell elimina antes de contar.

🔴🔴 **Y lo que de verdad muerde: NO SÓLO DISCREPA LA LONGITUD, DISCREPA EL HASH.** Medido por los
dos canales sobre los mismos ficheros:

| Canal | Longitud | `sha256₁₂` | ¿Constante entre dueños? |
|---|---|---|---|
| `git cat-file -p HEAD:LICENSE` | **11.357 B** | **`c71d239df917`** | **Sí**, idéntico en los 3 medidos por este canal |
| `curl raw.githubusercontent.com \| sha256sum` | **11.356 B** | **`43070e2d4e53`** | **Sí**, idéntico en los 5 medidos por este canal |

🥇 **La constante es REAL y es DEPENDIENTE DEL CANAL.** Las dos filas son correctas y mutuamente
inconsistentes, y un lector que compare el hash de esta KB con el suyo **concluirá que tiene otro
fichero cuando tiene el mismo**.
🔧 **Obligación nueva (17), en su forma fuerte: al publicar la longitud O EL HASH de un fichero,
declarar POR QUÉ CANAL se midió — un hash sin canal no es verificable.** La puerta lo comprueba
como código (`bytes_concordantes()`), y por eso este pase publica **los dos pares**.

## Pase 42 (2026-12-15) — **los cimientos del plano del remitente autenticado: la biblioteca es permisiva, el servidor es copyleft, y la API miente sobre ambos**

**8 fundacionales, todas con URL verificada por `git ls-remote` y licencia leída por BYTES
(canal `git cat-file`, declarado según la obligación 17 — nunca por HTTP, nunca por la API).**

| Nº | Repo | ★ | Licencia por BYTES | Long. / `sha256₁₂` | Qué sostiene |
|---|---|---|---|---|---|
| 1 | [`trusteddomainproject/OpenDMARC`](https://github.com/trusteddomainproject/OpenDMARC) | 139 | **BSD-style** (concesión «Redistribution and use in source») | 2.238 B / `fe8cfca2e2e1` | La implementación de referencia del protocolo DMARC; 1.332 commits |
| 2 | [`trusteddomainproject/OpenDKIM`](https://github.com/trusteddomainproject/OpenDKIM) | — | **BSD-style**, **BYTE-IDÉNTICA a la anterior** | 2.238 B / `fe8cfca2e2e1` | El firmador/verificador DKIM histórico; 3.970 commits, **muerto desde 2018-02-25** |
| 3 | [`domainaware/parsedmarc`](https://github.com/domainaware/parsedmarc) | 1.327 | Apache-2.0 | — | El techo de adopción del plano: convierte el informe RUA en datos |
| 4 | [`stalwartlabs/mail-auth`](https://github.com/stalwartlabs/mail-auth) | 131 | **Apache-2.0 OR MIT** (`LICENSES/`, REUSE) | 10.847 B / `a60eea817514` | Verificación DKIM/SPF/DMARC en Rust, sin runtime |
| 5 | [`emersion/go-msgauth`](https://github.com/emersion/go-msgauth) | 231 | MIT | — | La capa DKIM/DMARC de Go; **absorbió a `go-dkim`** |
| 6 | [`fastmail/authentication_milter`](https://github.com/fastmail/authentication_milter) | 144 | **GPL** (concesión «GNU General Public») | 19.655 B / `552d3be9cbea` | El milter que **un operador real (Fastmail) ejecuta** en producción |
| 7 | [`internetstandards/Internet.nl`](https://github.com/internetstandards/Internet.nl) | 249 | **Apache-2.0 + CC-BY-4.0 + `LICENSE.spdx`** | 10.987 B / `2bd0c79ba5f6` | El banco de pruebas que **opera** el Estado neerlandés |
| 8 | [`CERT-Polska/mailgoose`](https://github.com/CERT-Polska/mailgoose) | 212 | BSD-3-Clause | — | El comprobador de un **CERT nacional** de la UE |

🥇 **LA CONSTANTE, replicada en un plano nuevo: `OpenDMARC` y `OpenDKIM` comparten licencia
BYTE-IDÉNTICA (2.238 B, `sha256₁₂ fe8cfca2e2e1`) entre dos repositorios distintos del mismo
dueño.** Y `cisagov` lo hace **por triplicado**: `trustymail`, `trustymail_reporter` y
`cyhy-mailer` llevan la MISMA **CC0-1.0 de 6.555 B / `sha256₁₂ 36ffd9dc085d`**.
🔧 **Confirma la regla del pase 73 de `travel`: una plantilla es HASHEABLE si y sólo si su texto
canónico no contiene NINGÚN campo por proyecto.** CC0 y la BSD de Sendmail no lo tienen ⇒
constantes. 🔴 **Y la contraparte, medida DENTRO DE UN SOLO DUEÑO: en `EFForg` la misma familia
NO es constante — GPL de 35.368 B y 35.377 B (9 bytes de diferencia, hashes distintos) y Apache
de 10.789 B y 10.363 B (426 bytes).** **Nunca se predice sobre una longitud, ni siquiera dentro
de un mismo dueño.**

🥇🥇 **EL CIMIENTO QUE LA API NO VE.** De 6 repositorios que la API informa como `NONE` o
`NOASSERTION`, **6 de 6 resultan licencias libres identificables al abrir el fichero**, y **3 de
los 6 lo son por ser MÁS cuidadosos que la media**: llevan un directorio `LICENSES/` conforme a
**REUSE/SPDX** porque son multilicencia. **La API no sabe leer un directorio de licencias.**
⚠️ **Por eso `license=NONE` NO es un filtro de riesgo: en este plano es un filtro de calidad
invertido.** Instrumentado en `pase42_unidad_del_destino_gate.py::licencia_plural()`, con control
asertado antes del corpus.

🔴 **G42: lo que falta y no voy a inventar.** **Cero** de los 8 cimientos implementa **DANE para
SMTP** como pieza aislada y embarcable; `dane` como token devuelve **9.537 repositorios con 2/6
en plano** (`DANet`, `Danet`, `daneden.me` —el sitio personal de una persona llamada Dan Eden—,
`autoDANE`), de modo que **la capacidad puede existir y ser ILOCALIZABLE por su nombre**.
**Unidad: repositorios; denominador: 9.537; canal: `search/repositories` con `sort=stars`,
cabeza de 6.**

## Pase 43 (2026-12-15) — **los cimientos del autenticador registrado: diez piezas reales, nueve permisivas, y la especificación NO es software libre**

**Cohorte medida por canal `git` (nacimiento y último commit por `git log`, licencia por
`git cat-file -p | wc -c`, NUNCA por la API), hoy = 2026-12-15. 32 repositorios clonados,
50/50 URLs verificadas vivas por `git ls-remote`.**

| Pieza | Repo | Licencia (canal: bytes) | Nacimiento (git) | Último commit | Commits | Nota |
|---|---|---|---|---|---|---|
| SimpleWebAuthn | `github.com/MasterKale/SimpleWebAuthn` | **MIT** (1.071 B / `bd9e3f456964`) | 2020-05-17 | **hace 1 d** | 2.600 | La pieza TS/JS de referencia; droppable en producto cerrado |
| go-webauthn | `github.com/go-webauthn/webauthn` | **BSD-3** (1.501 B / `5e0435d30b06`) | 2017-10-26 | **hace 1 d** | 862 | **12.960 ficheros la importan**; sucesor de `duo-labs/webauthn` |
| webauthn4j | `github.com/webauthn4j/webauthn4j` | **Apache-2.0** (11.358 B / `cfc7749b96f6`) | 2018-03-10 | **hace 1 d** | 3.467 | La pieza Java; origen APAC |
| python-fido2 | `github.com/Yubico/python-fido2` | **BSD-2** (1.304 B / `3f32bbc57de1`) | 2018-03-02 | hace 7 d | 928 | Cliente y servidor FIDO2 en Python |
| libfido2 | `github.com/Yubico/libfido2` | **BSD-2** (1.361 B / `4aad6cad5e57`) | 2018-04-19 | hace 4 d | 2.168 | C; 🔴 la API dice `NOASSERTION` sobre un SPDX en la línea 1 |
| webauthn-ruby | `github.com/cedarcode/webauthn-ruby` | **MIT** (1.074 B / `323d7fd50b81`) | 2018-05-09 | hace 14 d | 1.121 | 🥇 **mantenida desde Uruguay** (`cedarcode.com`, 183 commits) |
| py_webauthn | `github.com/duo-labs/py_webauthn` | **BSD-3** (1.506 B / `5922ad23a214`) | 2017-11-10 | hace 6 d | 666 | La pieza Python del lado RP |
| webauthn-rs | `github.com/kanidm/webauthn-rs` | **MPL-2.0** (16.725 B / `c76f740d1521`) | 2019-04-10 | hace 3 d | 475 | Rust; copyleft POR FICHERO, no por producto |
| fido2-net-lib | `github.com/passwordless-lib/fido2-net-lib` | **MIT** (1.104 B / `4193122fd733`) | 2018-05-31 | hace 34 d | 723 | La pieza .NET |
| OpenSK | `github.com/google/OpenSK` | **Apache-2.0** (11.358 B / `cfc7749b96f6`) | 2020-01-28 | hace 4 d | 1.397 | Firmware de llave de seguridad en Rust |

### 🔴 La pieza que NO es software libre, y es la especificación

`w3c/webauthn` — **2.919 commits, último hace 4 días, vivísima** — lleva un `LICENSE.md` de
**152 B** (`sha256₁₂ 6bb0235e84e1`) que **no contiene texto de licencia alguno**: es un enlace, **en
HTTP plano**, a la *W3C Document License*, **que prohíbe modificar el documento.**
⇒ 🔧 **Un cliente puede IMPLEMENTAR la especificación; no puede publicar una obra derivada de su
texto.** Denominador: **1 de 1** repositorios de estándar del plano.
🥇 **Y el `git` dio aquí lo que ninguna fuente web tenía:** las etiquetas se detienen en
**`PR-L2-2021-04-08`** (quien lea etiquetas creerá que el estándar está parado desde 2021, **y es
falso**), mientras que las **ramas** dicen `L3-CR`, **`L3-REC` (fusionada 2026-09-09)** y
**`L4-FPWD`** ⇒ **Level 4 ya está en borrador.** 🔧 **Leer ramas, no sólo etiquetas.**

### ⚠️ No importar — y el motivo exacto, medido

- `duo-labs/webauthn` — **archivado 2022-12-05**, 1.471 días sin commit. **Pero 97 ficheros
  `go.mod` siguen dependiendo de él.** Su propio último commit se titula *«Emphasize deprecated
  status»*. **Migración: misma historia (raíz compartida `795027627813`), misma licencia salvo la
  línea de titularidad, misma API.**
- `duo-labs/webauthn.io` — **sin fichero de licencia en todo el árbol** (lo tenía el día 1).
- `solokeys/solo1` (1.742 d) · `fido-alliance/webauthn-demo` (2.128 d) ·
  `google/CTAP2-test-tool` (1.253 d, archivado) · `Yubico/webauthn-recovery-extension` (1.117 d,
  sin licencia) — **todos muertos y así etiquetados.**

## Pase 44 (2026-12-15) — **los cimientos del plano OSCAL: diez piezas reales, nueve libres, y el repositorio OFICIAL es el descendiente MENOS desarrollado de su propia raíz**

Todo medido por canal `git`. **Obligación 29 de este pase: `commits` y `último commit` son de la
RAMA POR DEFECTO y así se declara**, porque el `pushed_at` de la API informa de *cualquier* rama y
las dos cifras llegan a distar **1.046 días** en este mismo plano.

| Pieza | Repo | Licencia (por bytes) | Commits | Primer → último commit (rama por defecto) | Para qué sirve |
|---|---|---|---|---|---|
| **OSCAL** (los modelos) | [usnistgov/OSCAL](https://github.com/usnistgov/OSCAL) | **CC0-1.0 + obra del gobierno de EE. UU.** (`LICENSE.md` 5.255 B; la API dice `NOASSERTION`) | 1.587 | 2016-09-16 → 2026-12-01 | La definición de los seis modelos. **El plano entero cuelga de aquí: 991★.** |
| **oscal-content** | [usnistgov/oscal-content](https://github.com/usnistgov/oscal-content) | **CC0-1.0 + obra del gobierno** (2.106 B) | 444 | 2020-08-05 → 2026-10-22 | **NIST SP 800-53 ya serializado.** El catálogo que no hay que teclear. |
| **metaschema** | [usnistgov/metaschema](https://github.com/usnistgov/metaschema) | **CC0-1.0 + obra del gobierno** (2.087 B) | 624 | 2019-09-19 → 2026-10-27 | La capa bajo OSCAL: un modelo se declara una vez y salen XML, JSON y YAML. **Invisible al censo de nombre; sólo el censo de código la encuentra.** |
| **compliance-trestle** | [oscal-compass/compliance-trestle](https://github.com/oscal-compass/compliance-trestle) | **Apache-2.0** (11.358 B) | 1.683 | 2020-08-30 → 2026-12-14 | La plataforma de *compliance as code* de referencia. **Rama por defecto `develop`.** 🥇 **228 de sus commits vienen de `au1.ibm.com` — IBM AUSTRALIA, el mayor dominio IBM del plano, por encima de `ibm.com` (55).** |
| **go-oscal** | [defenseunicorns/go-oscal](https://github.com/defenseunicorns/go-oscal) | **Apache-2.0** (11.346 B) | 673 | 2023-01-04 → 2026-11-30 | Tipos de datos OSCAL generados para Go. El cimiento de cualquier servicio Go del plano. |
| **oscal-react-library** | [EasyDynamics/oscal-react-library](https://github.com/EasyDynamics/oscal-react-library) | **MIT** (1.065 B) | 1.821 | 2020-12-18 → 2026-03-05 | Componentes React para leer y editar OSCAL. **El mayor número de commits del plano fuera de NIST.** |
| **oscal-cli** (el vivo) | [metaschema-framework/oscal-cli](https://github.com/metaschema-framework/oscal-cli) | **CC0-1.0 + obra del gobierno** (`LICENSE.md` 2.249 B) | 412 | 2018-04-19 → 2026-05-14 | Validación y conversión desde la línea de órdenes. **2,7× los commits del repo oficial del que desciende.** |
| **oscal-hub** | [RegScale/oscal-hub](https://github.com/RegScale/oscal-hub) | **MIT** (1.067 B) | 956 | 2018-04-19 → 2026-12-13 | Interfaz visual sobre OSCAL, de un proveedor comercial. **6,2× los commits del repo oficial, desde la MISMA raíz.** |
| **oscal-vault-core** | [GSA-TTS/oscal-vault-core](https://github.com/GSA-TTS/oscal-vault-core) | **CC0-1.0** (`LICENSE` 7.048 B, blob `0e259d42c996`) | 192 | 2026-10-19 → 2026-12-11 | Almacén de artefactos OSCAL de la unidad digital de la GSA. **192 commits en menos de dos meses: lo más acelerado del plano.** |
| **oscal** (Ruby) | [lutaml/oscal](https://github.com/lutaml/oscal) | **BSD-2-Clause** (1.311 B) | 82 | 2023-03-20 → 2026-12-11 | *Gem* para leer y escribir OSCAL. La única vía Ruby del plano. |

### 🥇🥇 `R44-1` — **LA FAMILIA DE TRES QUE COMPARTE RAÍZ, Y EL OFICIAL ES EL ÚLTIMO**

**Tres repositorios de tres dueños de naturaleza distinta comparten su CONJUNTO COMPLETO de raíces**
— las dos, `bd109cf0eefe` y `20f1dc0f9e4a`, primer commit **2018-04-19**:

| Repo | Dueño | Commits | Último commit (rama por defecto) |
|---|---|---|---|
| [usnistgov/oscal-cli](https://github.com/usnistgov/oscal-cli) | organismo de normalización | **154** | 🔴 **2024-02-02** |
| [metaschema-framework/oscal-cli](https://github.com/metaschema-framework/oscal-cli) | organización desgajada | **412** | 2026-05-14 |
| [RegScale/oscal-hub](https://github.com/RegScale/oscal-hub) | **proveedor comercial** | **956** | **2026-12-13** |

🥇 **Desde el mismo primer commit, el espacio OFICIAL tiene 154 commits y el COMERCIAL 956: 6,2×.**
**Frase que viaja a una propuesta: «el `oscal-cli` de NIST lleva sin tocar su rama por defecto desde
febrero de 2024; el descendiente comercial de su misma raíz committeó anteayer».**
⚠️ **Y la coexistencia está comprobada (obligación 3): los tres estuvieron vivos a la vez entre 2018
y 2024, así que aquí la comparación SÍ mide apparatus y no época.**

### 🔧 `D44-2` — **MI PROPIO INSTRUMENTO ESTABA ROTO Y LO CACÉ ANTES DE PUBLICAR**

Medí «la raíz» con `git log --reverse --format=%H | head -1`. **Los tres repos de arriba tienen DOS
raíces cada uno, y ese comando sólo enseña UNA.** El instrumento correcto es
`git rev-list --max-parents=0 HEAD`, que devuelve el **conjunto**.
🔧 **Obligación 30, ya como código** (`raices()` lanza `TypeError` si se le pasa un escalar):
**la raíz de un repositorio es un CONJUNTO, nunca un escalar.**

### 🥇 `R44-2` — **EL CONTROL QUE REFUTA EL NOMBRE: «-gsa» NO ES UN DESCENDIENTE**

`GSA-TTS/compliance-trestle-gsa` **parece** un *fork* de `oscal-compass/compliance-trestle`. **No lo
es:** raíz `53c5871cfffd` contra `59e4db084e169`, **conjuntos disjuntos**. 27 commits propios.
🥇 **Y el espejo exacto, en la misma pasada: `GoComply/oscalkit` NO parece pariente de
`docker-archive/oscalkit` y comparte raíz `da53371e3482` byte por byte.**
⇒ 🔧 **El nombre afirma linajes que no existen y calla los que sí. Sólo el hash decide.**

## Pase 45 (2026-12-15) — **los cimientos del plano OCSF: once piezas reales, y la licencia Apache-2.0 tiene SIETE longitudes distintas — cuatro de ellas DENTRO DE UNA MISMA ORGANIZACIÓN**

**Todo medido por bytes** (`git cat-file blob | wc -c` sobre el blob resuelto con
`git rev-parse HEAD:<fichero>`), **nunca por la API**. Fechas = último commit en la rama por
defecto resuelta con `git ls-remote --symref`.

| Pieza | Repo | Licencia (bytes + `sha256₁₂`) | Último commit | Para qué sirve de cimiento |
|---|---|---|---|---|
| Esquema normativo | `github.com/ocsf/ocsf-schema` | Apache-2.0, 10.174 B / `0d542e0c8804` | 2026-12-14 | El vocabulario; 3.546 commits desde 2021-04-01 |
| Documentación | `github.com/ocsf/ocsf-docs` | Apache-2.0, 11.357 B / `c71d239df917` | 2026-10-22 | Semántica de clases y perfiles |
| Servidor/navegador | `github.com/ocsf/ocsf-server` | Apache-2.0, 10.173 B / `0cec06e0e55f` | 2026-11-03 | Explorar y validar el esquema |
| Validador | `github.com/ocsf/ocsf-validator` | Apache-2.0, 10.173 B / `0cec06e0e55f` | 2026-11-02 | Puerta de conformidad de extensiones |
| Compilador | `github.com/ocsf/ocsf-schema-compiler` | Apache-2.0, 11.358 B / `cfc7749b96f6` | 2026-09-08 | Derivar artefactos del esquema |
| Herramientas Java | `github.com/ocsf/ocsf-java-tools` | Apache-2.0, 10.173 B / `0cec06e0e55f` | 2026-04-23 | Puerto JVM |
| Conectores a fuentes | `github.com/opencybersecurityalliance/stix-shifter` | OASIS Open Project, 12.786 B / `b2c18428c556` | 2026-10-16 | 1.450 commits; `ibm.com` ×204 |
| Almacén de tabla | `github.com/apache/iceberg` | Apache-2.0, 16.738 B / `d1294cc8a1bb` | 2026-12-14 | Capa de tabla del lago de seguridad |
| Motor de consulta | `github.com/trinodb/trino` | Apache-2.0, 11.358 B / `cfc7749b96f6` | 2026-12-14 | Consulta federada sobre el lago |
| Transporte de telemetría | `github.com/fluent/fluent-bit` | Apache-2.0, 10.174 B / `0d542e0c8804` | 2026-12-14 | Recolección y reenvío |
| Tubería de normalización | `github.com/vectordotdev/vector` | ⚠️ **MPL-2.0**, 15.922 B / `60222c28c1a7` | 2026-12-14 | Transformación a OCSF — **copyleft de fichero, no permisiva** |

**Son ONCE filas reales y están contadas.** 11 de 11 con URL verificada por `git ls-remote`.
⚠️ **`vector` es la única no permisiva de las once y por eso lleva la marca:** MPL-2.0 obliga a
devolver los ficheros modificados. **No es un impedimento de entrega, es una obligación que hay que
escribir en la propuesta.**

### 🥇🥇 `R45-1`: la longitud de Apache-2.0 NO es una constante, y la dispersión es INTRA-ORGANIZACIÓN

Siete longitudes distintas de Apache-2.0 en un solo plano: **10.173 · 10.174 · 11.345 · 11.357 ·
11.358 · 11.359 · 11.372 B**, más 16.738 B en `apache/iceberg` y 12.786 B del envoltorio OASIS.

🔴 **Y lo que de verdad rompe la intuición: la organización `ocsf` mantiene CUATRO ficheros Apache
distintos entre sus 7 repositorios licenciados** — `10.173` (×3: `ocsf-server`, `ocsf-validator`,
`ocsf-java-tools`), `10.174` (×1: `ocsf-schema`), `11.357` (×1: `ocsf-docs`), `11.358` (×1:
`ocsf-schema-compiler`) — **y un octavo repositorio, `ocsf/examples`, sin fichero ninguno.**
**Un organismo de estandarización no consigue mantener su propio fichero de licencia estable
byte a byte entre sus propios repositorios.**

🥇 **Y el espejo: entre dueños SIN relación, el fichero sí es byte-idéntico.**
- **`10.174 B / 0d542e0c8804`**: `ocsf/ocsf-schema` ⟷ **`fluent/fluent-bit`**.
- **`11.357 B / c71d239df917`**: `ocsf/ocsf-docs` ⟷ `ocsf/ocsf-lib-py` ⟷ `supermhel/fengarde` ⟷
  `olegzhr/altprobe` ⟷ `query-ai/query_open_pipeline_for_crowdstrike_falcon_data_replicator`
  — **cinco dueños sin parentesco, un solo hash.**
- **`11.358 B / cfc7749b96f6`**: `ocsf/ocsf-schema-compiler` ⟷ **`trinodb/trino`**.

⇒ 🔧 **La identidad de la plantilla NO sigue al dueño ni a la organización: sigue a la HERRAMIENTA
que generó el fichero.** Por eso un mismo org tiene cuatro, y cinco orgs distintos tienen uno.
🔴 **Nunca se predice una licencia por su longitud, en ninguna de las dos direcciones** — y este
pase añade el caso límite: **`crowdalert/ocsf-vrl` (1.067 B / `222ebe670318`) y
`langchain-ai/langchain` (1.067 B / `4ec67e4ca6e6`) tienen EXACTAMENTE la misma longitud y hashes
distintos.** La longitud colisiona.

### 🔴🔴 `R45-2`: la plantilla MIT clasificada por el TÍTULO se equivoca en 3 de 10

Tres ficheros MIT de este plano **no contienen la cadena «MIT License»**:
`SigmaHQ/pySigma-pipeline-ocsf` (1.064 B / `6f9dda61ffb4`), `crewAIInc/crewAI` (1.055 B /
`28868731966f`) y `aws-samples/ocsf-for-opensearch` (947 B / `7cb750713252`). **Los tres conceden**
(«Permission is hereby granted»). 🔧 **Se clasifica por la CONCESIÓN, nunca por el título** —
confirmación independiente de la regla que dejó `travel`, en un plano que no la conocía.

🥇 **Y la medida que vende: MIT contra MIT-0, en bytes.** `telophasehq/go-ocsf` = **1.076 B** (MIT);
`aws-samples/ocsf-for-opensearch` = **947 B** y `aws-samples/amazon-security-lake-ocsf-validation`
= **926 B** (MIT-0). **La diferencia, ~130–150 B, ES LA CLÁUSULA DE ATRIBUCIÓN.** La obligación de
entrega se puede medir en bytes. ⚠️ **Y MIT-0 tampoco es constante: 926 contra 947, 21 B de
diferencia entre dos repos del MISMO dueño `aws-samples`.**

## 🧱 Fundacionales del plano de la atestación remota — **pase 46 (2026-12-15)**

**Qué es «fundacional» aquí:** la pieza sobre la que se montan las demás, no la más estrellada.
Todas las URL verificadas por `git ls-remote --symref` y **con su rama por defecto escrita**,
porque en este plano **la rama por defecto separa gremios y hay un tercer valor** (abajo).

| Repo | ★ | Licencia real | Rama por defecto | Nacimiento | Último commit | Por qué es fundacional |
|---|---|---|---|---|---|---|
| `github.com/kata-containers/kata-containers` | 9.335 | Apache-2.0 | `main` | 2017-12-07 | 2026-12-14 | La VM ligera sobre la que corre el contenedor confidencial; **sin esto no hay plano** |
| `github.com/enarx/enarx` | 1.430 | Apache-2.0 | `main` | 2019-09-04 | 2026-12-03 | Despliegue de WebAssembly en TEE **agnóstico de fabricante**: la única pieza que abstrae SGX/SEV/TDX a la vez |
| `github.com/occlum/occlum` | 1.533 | 🔴 `NOASSERTION` | `master` | 2018-11-13 | 2026-02-05 | LibOS para SGX; **el más estrellado del plano entero** y el de mayor riesgo de licencia |
| `github.com/gramineproject/gramine` | 777 | **LGPL-3.0** | `master` | 2021-09-04 | 2026-12-15 | LibOS de referencia para SGX; ⚠️ **copyleft débil: enlazar sí, embeber en binario cerrado NO sin análisis** |
| `github.com/keylime/keylime` | 581 | Apache-2.0 | `master` | 2016-10-19 | 2026-12-12 | Atestación continua por TPM a escala de flota; **el más veterano del plano, 10 años** |
| `github.com/confidential-containers/trustee` | 210 | Apache-2.0 11.357 B / `261eeb9e9f8b` | `main` | 2022-04-25 | 2026-12-14 | El servicio de atestación y entrega de secretos; 2.134 commits |
| `github.com/veraison/services` | 54 | Apache-2.0 11.371 B / `1f29a643c7b6` | `main` | 2022-07-21 | 2026-12-10 | El verificador de referencia del CCC; **lo que Oracle Cloud embarca en su *shape* de VM confidencial** |
| `github.com/veraison/corim` | 28 | Apache-2.0 11.374 B / `636580f77fa2` | `main` | 2021-07-05 | 2026-12-14 | CoRIM/CoMID: el formato en que se expresan los **valores de referencia**; sin él la evidencia no se puede comparar con nada |
| `github.com/islet-project/islet` | 142 | Apache-2.0 | `main` | 2022-06-22 | 2026-11-25 | Arm CCA en Rust (Samsung Research): **la única implementación abierta de Realms** |
| `github.com/bpradipt/awesome-confidential-computing` | 38 | Apache-2.0 | `main` | 2022-08-08 | 2026-12-11 | El índice vivo; **el punto de entrada barato antes de gastar un clon** |

🔴🔴 **EL AGUJERO DE LICENCIA DE ESTE PLANO ES GRANDE Y ESTÁ EN LA CABEZA, NO EN LA COLA.** Los
dos repositorios **más estrellados del brazo de producto** son `occlum/occlum` (**1.533★**) y
`edgelesssys/constellation` (**1.090★**), **y los dos son `NOASSERTION`**. El mismo dueño alemán
`edgelesssys` suma **tres**: `constellation` (1.090★), `contrast` (330★) y `marblerun` (286★),
**`NOASSERTION` los tres**, contra **`ego` (601★) que sí es MPL-2.0.** 🥇 **Una sola empresa
concentra 1.706★ sin licencia resuelta por la API en un plano cuyo argumento de venta es la
CONFIANZA VERIFICABLE.** **Para una propuesta: estas piezas se citan, se piden por escrito y no
entran en un entregable cerrado hasta que alguien lea los bytes.**

🥇 **Y LA MEDIDA QUE VENDE, OTRA VEZ EN BYTES: Apache-2.0 NO ES UNA CONSTANTE, Y EN ESTA COHORTE
TIENE SIETE LONGITUDES DISTINTAS.** `11.356` (`integritee-node`) · **`11.357`** (el canónico,
`261eeb9e9f8b`) · `11.358` (`ANSSI-FR/ultrablue`) · `11.359` (`Fraunhofer-AISEC/cmc`) · `11.371`
(`veraison/services`) · `11.374` (`veraison/corim`) · `11.495` (`trusted-connector/examples`).
⚠️ **`11.356` contra `11.357` es UN BYTE de diferencia con hash distinto. NUNCA se predice sobre
una longitud, en ningún sentido** — y `P46-7` (predije ≥ 3 longitudes) **sale acertada por más
del doble**.
🥇🥇 **Y la contrapartida, que es la regla de la plantilla hashable confirmada por cuarta vez:
`261eeb9e9f8b` / 11.357 B es BYTE-IDÉNTICO en SIETE repositorios de CUATRO dueños distintos** —
AMD, el proyecto CNCF (×4), una persona física (`salrashid123`) y Fraunhofer. **Una plantilla es
hashable si y sólo si su texto canónico no lleva ningún campo por proyecto; Apache-2.0 no lo
lleva en el cuerpo, y las siete longitudes de arriba son APÉNDICES, no el texto.**

🔵 **Un detalle para cualquier lector automático: la rama por defecto de este plano tiene TRES
valores, no dos.** `main` en el gremio normativo (veraison ×7, confidential-containers ×6, islet,
enarx, kata, constellation), `master` en el gremio de sistemas en C/Rust (occlum,
inclavare-containers, gramine, keylime, marblerun, ego) **y `unionfs` en `occlum/sefs`.**
**Quien asuma dos valores lee mal un repositorio de cada veinte de los que medí.**

## 🧱 Fundacionales de la RAN abierta y la nube de telco — **pase 47 (2026-12-15): el repositorio que más trabaja del plano es invisible al censo de nombre, y el único MIT está en el puesto 102**

**Censo declarado ANTES de contar** (obligación (f)): organizaciones `o-ran-sc` (**151
repositorios**), `tmforum-apis` (**96**) y `nephio-project` (**16**) = **263 repositorios,
unidad REPOSITORIOS**, recogidos con `search/repositories -f q="user:<org>" sort=stars`.
Cohorte medida por canal `git`: **25 clones de historia COMPLETA, 4.549 commits**
(🔴 `--depth` **prohibido como fuente**, obligación 33). **Todas las URL verificadas con
`git ls-remote` antes de escribirse: 44 vivas / 44; 2 controles inventados, 2 muertos.**

| Repo | Licencia POR BYTES | Commits | Último commit (`git`) | Para qué sirve |
|---|---|---|---|---|
| [`o-ran-sc/nonrtric`](https://github.com/o-ran-sc/nonrtric) | **Apache-2.0** (11.358 B / `d0ec83212b0f`) | **1.316** | 2026-10-21 | El RIC no-tiempo-real completo: donde viven los rApps. **El repo que más trabaja de todo el plano** |
| [`o-ran-sc/o-du-l2`](https://github.com/o-ran-sc/o-du-l2) | **Apache-2.0** (1.363 B) 🔴 API dice `None` | **746** | 2026-10-21 | La capa 2 de la unidad distribuida: MAC, RLC y la pila que habla F1 con la CU |
| [`o-ran-sc/it-dep`](https://github.com/o-ran-sc/it-dep) | **Apache-2.0** (1.364 B) 🔴 API dice `None` | **647** | 2026-10-21 | El despliegue de referencia (Helm/Kubernetes) de la plataforma entera, SMO incluido |
| [`nephio-project/nephio`](https://github.com/nephio-project/nephio) | **Apache-2.0** (11.357 B / `c71d239df917`) | **486** | 2026-09-17 | Automatización GitOps nativa de Kubernetes para funciones de red; **185★, el más estrellado** |
| [`nephio-project/docs`](https://github.com/nephio-project/docs) | **CC-BY-4.0** (18.657 B) | **344** | 2026-09-10 | ⚠️ Documentación bajo licencia de CONTENIDO, no de software: **no es sustrato de producto** |
| [`o-ran-sc/ric-plt-ric-dep`](https://github.com/o-ran-sc/ric-plt-ric-dep) | **Apache-2.0** (1.603 B) 🔴 API dice `NOASSERTION` | **260** | 2026-10-21 | Despliegue del RIC de tiempo casi real (near-RT), que es quien ejecuta los xApps |
| [`nephio-project/api`](https://github.com/nephio-project/api) | **Apache-2.0** (11.357 B / `c71d239df917`) | **114** | 2026-09-10 | Los CRD: el contrato de datos que hace componible todo lo de Nephio |
| [`o-ran-sc/o-du-phy`](https://github.com/o-ran-sc/o-du-phy) | **Apache-2.0** (1.383 B) 🔴 API dice `None` | **45** | 2026-10-21 | Capa física y la biblioteca de *fronthaul* (O-RAN 7.2x). Fichero `Licenses.txt`, **con minúscula** |
| [`tmforum-apis/TMF620_ProductCatalog`](https://github.com/tmforum-apis/TMF620_ProductCatalog) | **Apache-2.0** (11.663 B) | **16** | 2026-08-07 | El catálogo de producto de TM Forum: la API de BSS que todo operador pide primero |
| [`tmforum-apis/TMF641_ServiceOrder`](https://github.com/tmforum-apis/TMF641_ServiceOrder) | **Apache-2.0** (11.667 B) | **20** | 2026-08-15 | Pedido de servicio: el otro extremo del contrato, el que dispara el aprovisionamiento |

### 🔴 Las dos piezas que PARECEN cimiento y no lo son — y ambas se descubren por el árbol

| Repo | Qué dice la portada | Qué dicen los bytes |
|---|---|---|
| [`tmforum-apis/Open_Api_And_Data_Model`](https://github.com/tmforum-apis/Open_Api_And_Data_Model) | **85★, el 2.º más estrellado del plano**, el repositorio «Open API and Data Model» del TM Forum | 🔴 **NO TIENE LICENCIA DE SOFTWARE.** El único fichero con forma de licencia es `schemas/Common/License.schema.json`, **376 B**, que es **un esquema JSON para un campo «licencia» de producto, no una licencia**. Y **28 commits, el último el 2023-04-28**: tres años y medio parado, mientras la API lo anuncia como `pushed_at 2024-03-14` |
| [`o-ran-sc/test`](https://github.com/o-ran-sc/test) | existe, aparece en el censo, tiene `pushed_at 2020-10-07` | **0 commits y 0 KB.** No es un repositorio muerto: **es un repositorio VACÍO**, y el error de cualquier instrumento sobre él no es cero, **es indefinido** |

### 🥇 `R47-2` — **la pregunta de EXISTENCIA que ninguna cabeza contesta**

Pregunta de cliente: *«¿hay en este plano algo con licencia MIT, que es la que puedo cerrar sin
discusión?»*. Medido sobre las 263 filas ordenadas por estrellas:

| Cabeza leída | Repos MIT encontrados |
|---|---|
| 10 | **0** |
| 20 | **0** |
| 30 | **0** |
| 50 | **0** |
| 100 | **0** |
| **263 (población exhausta)** | **1** |

🔴 **El único MIT del plano es [`tmforum-apis/APITestEngineStaticCTK`](https://github.com/tmforum-apis/APITestEngineStaticCTK)
(MIT por bytes, 1.075 B), y ocupa el puesto #102 de 263 con 2★.** Una cabeza de 100 —cuatro veces
la que esta flota usa por defecto— responde **«no hay MIT en este plano»**, y es **FALSO**.
⚠️ **Y la honestidad que acompaña al hallazgo: ese MIT tiene 8 commits y su último commit es del
2021-09-06. Existe, es permisivo y está muerto.** Las dos cosas hay que decirlas juntas.

> **Obligación 4 de `travel`, reproducida en otra industria y endurecida: una cabeza fija no puede
> responder una pregunta de EXISTENCIA, y el precio de creerla aquí habría sido afirmar un cero
> sobre la única clase de licencia que el cliente pregunta por su nombre.**

## Añadido pase 48 (2026-12-15) — **la capa de silicio abierto: 12 repos fundacionales, con la licencia leída por BYTES y la trampa de cada uno**

> Base sobre la que construir cuando el encargo toca hardware, aceleradores, verificación RTL o
> soberanía de cómputo. **Todas las filas con historia COMPLETA clonada** (`--depth` prohibido
> como fuente, obligación 33) y **licencia leída del fichero, nunca del badge ni del campo de la
> API**: en esta cohorte **la API dejó de ver 12 licencias permisivas de 30**, y el signo del
> error fue **NEGATIVO PURO (0 falsos positivos)**.

| # | Repo | Licencia **por bytes** | ★ | Commits · *committers* | Último commit | Capa | Qué resuelve · trampa declarada |
|---|---|---|---|---|---|---|---|
| 1 | `github.com/chipsalliance/rocket-chip` | **BSD-3 (Berkeley) + Apache-2.0 (SiFive) + chisel-jtag** | 3.925 | 9.100 · 155 | 2026-11-24 | núcleo | El núcleo fundacional del plano. 🔴 **No tiene ningún fichero llamado `LICENSE`: son tres, y hay que leer los tres** |
| 2 | `github.com/ucb-bar/chipyard` | **BSD-3-Clause** (1.566 B / `251d54f64481`) | 2.496 | 5.688 · 104 | 2026-11-10 | integración | El *framework* de SoC con el que se compone todo lo de Berkeley. Trae `LICENSE.SiFive` aparte, **byte-idéntica a la de rocket-chip y CVA6** |
| 3 | `github.com/openhwfoundation/cva6` | **Solderpad SHL v0.51** (10.397 B / `3a2b87e2d69e`) | 3.247 | 8.247 · 89 | 2026-12-14 | núcleo | Núcleo de aplicación de 64 bits, grado industrial. ⚠️ **SHL v0.51 NO está aprobada por OSI ni FSF; lo que lo hace embarcable es la opción explícita de tratarlo bajo Apache-2.0, y eso está en el párrafo 3 del fichero, no en ninguna etiqueta** |
| 4 | `github.com/lowRISC/ibex` | **Apache-2.0** (11.358 B / `d64569567334`) | 2.229 | 3.083 · 66 | 2026-12-14 | núcleo | Núcleo embebido de 32 bits, verificado de verdad (`core-v-verif`). Licencia limpia: **la mejor relación garantía/fricción legal del plano** |
| 5 | `github.com/lowRISC/opentitan` | **Apache-2.0** (11.358 B / `d64569567334`, byte-idéntica a Ibex) | 3.852 | **33.648** · 89 | **2026-12-15** | raíz de confianza | *Silicon root of trust* abierto. Es el repositorio de hardware **más activo del plano después de OpenROAD** |
| 6 | `github.com/OpenXiangShan/XiangShan` | **Mulan PSL v2** (9.617 B / `f167963277e8`) | **7.470** | 12.690 · 62 | **2026-12-15** | núcleo | Núcleo de alto rendimiento *out-of-order*. 🔴 **Es el repo más estrellado de la cohorte y su licencia —permisiva, lo dice en el título, en chino— no está en ninguna lista blanca habitual.** Rama por defecto **`kunminghu-v3`**, el nombre de la generación de silicio |
| 7 | `github.com/stnolting/neorv32` | **BSD-3-Clause** (1.565 B / `c3b08050705c`) | 2.335 | 11.257 · 75 | 2026-12-14 | SoC embebido | SoC completo en VHDL, documentadísimo. **La vía más corta de cero a FPGA** |
| 8 | `github.com/SpinalHDL/VexRiscv` | **MIT** (1.079 B / `0675e4424ff9`) | 3.321 | 1.645 · 52 | 2026-09-24 | núcleo | Núcleo configurable en SpinalHDL. **La única MIT pura entre los núcleos** |
| 9 | `github.com/riscv-software-src/opensbi` | **BSD-2-Clause** (`COPYING.BSD`, 1.396 B) | 1.578 | 2.343 · 8 | 2026-12-14 | firmware | **Todo Linux sobre RISC-V arranca por aquí.** 🔴 **Riesgo de bus: 2.256 de 2.343 commits (96,3 %) son de UNA persona** |
| 10 | `github.com/riscv/sail-riscv` | **BSD-2-Clause** (3.363 B / `9e69defbd704`) | 829 | 2.220 · 43 | 2026-12-11 | modelo formal | **El modelo formal normativo de la ISA**: lo que dirime qué es conforme. ⚠️ El fichero se llama **`LICENCE`**, no `LICENSE` |
| 11 | `github.com/YosysHQ/yosys` | **ISC** (`COPYING`, 777 B / `a3ca45b42e35`) | 4.983 | 18.801 · **350** | 2026-12-14 | EDA / síntesis | El sintetizador abierto. **350 *committers*: el repo con más gente de toda la cohorte** |
| 12 | `github.com/The-OpenROAD-Project/OpenROAD` | **BSD-3-Clause** (1.542 B / `6a5783c72834`) | 3.393 | **48.448** · **303** | **2026-12-15** | EDA / RTL-a-GDS | El flujo físico abierto. **El repositorio que más trabaja del plano.** 🔴 **Su flujo de referencia `OpenROAD-flow-scripts` lleva la licencia en `LICENSE_BUILD_RUN_SCRIPTS` y está ACOTADA POR ÁMBITO: cubre los scripts, no las herramientas ni los diseños que ensambla** |

🔴🔴 **LA FRONTERA DE LICENCIA DE ESTE PLANO NO ES REGIONAL, ES POR CAPA — y es el dato que
cambia una arquitectura:**

| Capa | Familia dominante | ¿Embarcable en producto cerrado? |
|---|---|---|
| **núcleos y RTL** | MIT · BSD-2/3 · Apache-2.0 · **Solderpad SHL** · **Mulan PSL v2** | ✅ **sí**, todas permisivas |
| **herramientas EDA** | ISC (`yosys`) · BSD-3 (`OpenROAD`) · 🔴 **LGPL-3.0 (`verilator`, 42.098 B)** | ⚠️ **el simulador más usado del plano es COPYLEFT** |

🥇 **La consecuencia práctica, en una frase:** *puedes meter el núcleo en tu chip sin fricción
legal; no puedes meter Verilator en tu producto sin mirar la LGPL. En este plano se hereda el
hardware, no las herramientas.*

## Pase 49 (2026-12-16) — fundaciones del plano del certificado: **el sustrato del OBLIGADO, y los dos únicos permisivos del lado EMISOR**

**Denominador declarado: 8 filas fundacionales, las 8 con licencia leída POR BYTES.** La frase que
ordena la tabla es que **el lado del obligado y el lado del emisor no se parecen en licencia**.

| Repo | Licencia (bytes) | ★ | Push | Por qué es fundacional |
|---|---|---|---|---|
| [letsencrypt/boulder](https://github.com/letsencrypt/boulder) | 🔴 **MPL-2.0** (16.770 B) | 5.809 | 2026-12-16 | **El software de CA que emite la mayor parte de los certificados TLS del planeta.** MPL es copyleft **POR FICHERO**, no por obra |
| [cabforum/servercert](https://github.com/cabforum/servercert) | 🔴 **SIN FICHERO DE LICENCIA** (6 nombres probados en `main`) | 243 | 2026-12-10 | **El texto normativo que crea el deber, como repositorio git** |
| [ietf-wg-acme/acme](https://github.com/ietf-wg-acme/acme) | (no leída: repo de borrador del WG) | 937 | — | El protocolo **RFC 8555** que todo el plano implementa |
| [letsencrypt/acme-spec](https://github.com/letsencrypt/acme-spec) | (no leída) | 1.126 | — | La especificación histórica de la que salió RFC 8555 |
| [smallstep/certificates](https://github.com/smallstep/certificates) | **Apache-2.0** (11.351 B) | 9.154 | 2026-12-16 | CA privada nativa ACME: **uno de los dos únicos permisivos del lado emisor** |
| [cloudflare/cfssl](https://github.com/cloudflare/cfssl) | **BSD-2-Clause** (1.266 B) | 9.542 | 2026-11-19 | Caja de herramientas de PKI y firma: **el otro permisivo del lado emisor** |
| [cert-manager/cert-manager](https://github.com/cert-manager/cert-manager) | **Apache-2.0** (11.357 B) | 14.213 | 2026-12-16 | El punto de indirección entre aplicación y emisor en Kubernetes |
| [spiffe/spire](https://github.com/spiffe/spire) | Apache-2.0 (**API**) | 2.668 | 2026-12-15 | Identidad de *workload*; **ya censado por esta KB en el plano PQC** — se declara el solapamiento |

🔴 **EL SOLAPAMIENTO DE CENSO ESTABA PRE-DECLARADO EN EL SOBRE, ANTES DE BUSCAR, Y SE CUMPLE.**
`cert-manager` (13 apariciones previas), `SPIFFE` (15), `step-ca` (6) e `ICP-Brasil` (9) **ya
estaban en esta KB** — censados por el **pase 15 (post-cuántico)** con perfiles de emisión ML-DSA /
ML-KEM. ⇒ **El plano es virgen y el censo NO LO ES: los mismos repositorios sirven a DOS DEBERES
DISTINTOS** (migración post-cuántica y colapso de vida útil). 📌 **Y eso es una propiedad vendible,
no un defecto del censo: la pieza que se toca para una cosa ya está tocada para la otra, así que el
segundo proyecto cuesta menos que el primero si se secuencian bien — y cuesta el doble si no.**

### 🔴 Tercer estado de licencia, otra vez, y esta vez sin resolver — se publica SIN RESOLVER

**[`shred/acme4j`](https://github.com/shred/acme4j)** (594★, cliente ACME para Java): la **API dice
`Apache-2.0`**, y **`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`, `LICENCE` y `license.txt`
devuelven 404 en `master`** (que es su rama por defecto, comprobada). ⇒ **No se escribe
«Apache-2.0» (sería creer a la etiqueta) y no se escribe «sin licencia» (sería la conclusión que
`healthcare` c44 demostró FALSA con `cerr/CT_SwallowingAndChewing_DeepLabV3`).** Se escribe lo
medido: **discrepancia etiqueta/ficheros no resuelta; el término estará en un subdirectorio o en el
`pom.xml`, y para un encargo Java **hay que leerlo antes de empotrarlo**.

## Pase 50 (2026-12-17) — fundaciones del pasaporte digital de producto: **12 repos, y el ancla Apache de la flota se reproduce en OCHO dueños distintos**

**Regla de licencia de este pase, declarada con su control (obligación 18):** *colapsar TODO el
espacio en blanco a UN solo espacio y después `strip()`*. **Control publicable:**
`eclipse-aas4j/aas4j/LICENSE@main`, **11.357 B crudos → 10.221 B / `0ffddef9e48f`**.
🔴 **Esta regla NO es la que `travel` p76 publicó junto a ese mismo valor** — véase
`intel/trends.md` §351.

| # | Repo | ★ | Licencia por BYTES | Papel en el cimiento |
|---|---|---|---|---|
| 1 | [eclipse-tractusx/tractusx-edc](https://github.com/eclipse-tractusx/tractusx-edc) | 96 | **Apache-2.0** 11.357 → `10.221 B / 0ffddef9e48f` | Conector de espacio de datos. Es el que mueve el dato entre empresas; sin él el pasaporte no cruza una frontera de compañía. |
| 2 | [eclipse-tractusx/digital-product-pass](https://github.com/eclipse-tractusx/digital-product-pass) | 50 | **Apache-2.0** 11.505 → `10.359 B / 6eb517768019` ⚠️ divergente, **byte leído** | **La implementación de referencia del DPP.** Divergencia = el APÉNDICE relleno con BMW AG, Henkel AG, CGI Deutschland y Eclipse Foundation. **Inerte jurídicamente.** |
| 3 | [eclipse-basyx/basyx-python-sdk](https://github.com/eclipse-basyx/basyx-python-sdk) | 108 | **MIT** 1.087 → cuerpo `1.020 B / fe2a9817987f` (**ancla MIT sin título**) | El AAS en Python. El más estrellado de BaSyx. *Push* 2026-12-17. |
| 4 | [eclipse-basyx/basyx-java-server-sdk](https://github.com/eclipse-basyx/basyx-java-server-sdk) | 86 | **MIT** 1.025 → `1.020 B / fe2a9817987f` (**ancla exacta, fichero COMPLETO**) | Servidor AAS de referencia en Java. |
| 5 | [eclipse-aas4j/aas4j](https://github.com/eclipse-aas4j/aas4j) | 51 | **Apache-2.0** 11.357 → `10.221 B / 0ffddef9e48f` | El modelo del AAS en Java. **Es el FICHERO DE CONTROL de la regla de este pase.** |
| 6 | [eclipse-aascw/aas-core-codegen](https://github.com/eclipse-aascw/aas-core-codegen) | 23 | **MIT** por bytes · 🔴 **la API dice `NOASSERTION`** | Genera implementaciones y esquemas desde el meta-modelo AAS. Cabeza de la familia de las 9 discrepancias (§349). |
| 7 | [eclipse-aascw/aas-core-meta](https://github.com/eclipse-aascw/aas-core-meta) | 9 | **MIT** por bytes · 🔴 **API `NOASSERTION`** | El meta-modelo formalizado del AAS. *Push* 2026-12-14. |
| 8 | [gs1/GS1_DigitalLink_Resolver_CE](https://github.com/gs1/GS1_DigitalLink_Resolver_CE) | 67 | **Apache-2.0** 11.357 → `10.221 B / 0ffddef9e48f` | **El resolutor.** Es la pieza que convierte el QR del producto en datos. Publicada por el propio organismo de estándares. |
| 9 | [openepcis/epcis-repository-ce](https://github.com/openepcis/epcis-repository-ce) | 18 | **Apache-2.0** 11.357 → `10.221 B / 0ffddef9e48f` | Repositorio EPCIS 2.0: los EVENTOS de ciclo de vida que el pasaporte referencia. |
| 10 | [JaewookByun/epcis](https://github.com/JaewookByun/epcis) | 51 | **Apache-2.0** 11.348 → `10.211 B / 3f59744f0215` ⚠️ divergente, **byte leído** | Oliot EPCIS (GS1 EPCIS/CBV 2.0.0). Divergencia = apéndice con `Copyright 2012-2013 Aurelius LLC`. **Inerte.** |
| 11 | [uncefact/spec-untp](https://github.com/uncefact/spec-untp) | 33 | **GPL-3.0** 35.149 → `34.283 B / 972a178adada` | UN Transparency Protocol. **Único artefacto NORMATIVO del plano que es `git clone`-able** ⚠️ pero su descripción dice *«Moved to GitLab»*. |
| 12 | [shlee1223/untp4j](https://github.com/shlee1223/untp4j) | 1 | **Apache-2.0** 11.358 → `10.221 B / 0ffddef9e48f` (**ancla exacta**) | SDK Java del UNTP: pasaportes como credenciales verificables W3C. ★1 y en plano. |

### 🔴 El ancla Apache de la flota, reproducida por OCHO dueños y CUATRO longitudes crudas

`10.221 B / 0ffddef9e48f` sale de **11.357 B** (tractusx-edc, aas4j, GS1 resolver, openepcis,
SAP, DIKWP), de **11.358 B** (sldt-digital-twin-registry, untp4j) y de **11.560 B**
(industry-core-hub, tractusx-sdk). 📌 **La longitud cruda NO identifica la licencia —
confirmado en la dirección contraria al pase 48, que lo probó con dos hashes a la misma
longitud; aquí son tres longitudes a un solo hash.**

### 🔴 Tercer estado de licencia, y esta vez el organismo lo hace A PROPÓSITO

[`gs1/EPCIS`](https://github.com/gs1/EPCIS) tiene un fichero **llamado `LICENSE`** de
**2.349 B** que **empieza con la palabra `DISCLAIMER`** y **no concede nada**: remite a la
*GS1 IP Policy*, que obliga a los participantes del grupo de trabajo a conceder licencia de
*Necessary Claims* **a los MIEMBROS de GS1** — no al público — y sólo sobre **patentes**, no
sobre el copyright de los ficheros. **Para un consumidor de código abierto NO HAY concesión de
copyright.** 📌 **No es descuido, es política: el MISMO dueño publica su RESOLUTOR bajo
Apache-2.0 canónico y su NORMA bajo política de patentes.**

### 🔴 Y una concesión de 560 bytes que es válida — la trampa de longitud, al revés

[`louisaxel-ambroise/epcis`](https://github.com/louisaxel-ambroise/epcis) (36★): su `LICENSE`
son **560 B** y la API dice `NOASSERTION`. Leído: es el **AVISO CORTO de Apache-2.0**, que
concede **POR REFERENCIA** (*«Licensed under the Apache License, Version 2.0 … You may obtain a
copy of the License at …»*). **Es una concesión Apache-2.0 completa que no contiene ni una línea
del texto de la licencia.** 📌 **Mata cualquier regla de la forma «menos de X bytes ⇒ no es una
licencia», y esta flota lleva varios pases apoyándose en longitudes.**

## Pase 51 (2026-12-17) — fundaciones del plano de la **custodia de la clave**: **tres escalones, 43 repos leídos, y el ancla MIT de la flota por fin con un control que la genera**

**El eje de este pase no es un protocolo, es QUIÉN TIENE LA CLAVE.** Los tres escalones se
definen por **construcción** (se sabe el día cero, sin medir nada): **T1** la trama va en claro
por diseño · **T2** va cifrada y la clave vive en el hub del propietario · **T3** va cifrada y la
clave se le niega al propietario del aparato.

### T1 — aire claro (ISM 433/868 MHz). **10 repos, 18.019★, 9 de 10 son clase aficionada**

| Repo | Licencia (POR BYTES) | ★ | Para qué sirve en un encargo |
|---|---|---|---|
| [merbanan/rtl_433](https://github.com/merbanan/rtl_433) | GPL-2.0 (`COPYING`, 17.987 B) | 8.026 | **El decodificador de referencia.** Centenares de protocolos de sensores comerciales ya escritos |
| [1technophile/OpenMQTTGateway](https://github.com/1technophile/OpenMQTTGateway) | GPL-3.0 | 4.137 | Pasarela 433/315/868 MHz + BLE + IR hacia MQTT, sobre ESP32 |
| [DSheirer/sdrtrunk](https://github.com/DSheirer/sdrtrunk) | GPL-3.0 | 2.272 | Decodificación y grabación de troncales (la parte NO cifrada) |
| [ninjablocks/433Utils](https://github.com/ninjablocks/433Utils) | MIT | 930 | Utilidades de un fabricante; **archivado en 2022**, se cita como base, no como dependencia |
| [NorthernMan54/rtl_433_ESP](https://github.com/NorthernMan54/rtl_433_ESP) | GPL-3.0 | 752 | Lleva `rtl_433` a un ESP32 + CC1101: receptor de ~15 € |
| [milaq/rpi-rf](https://github.com/milaq/rpi-rf) | BSD-3-Clause | 529 | Emitir y recibir 433 MHz con GPIO baratos en Raspberry Pi |
| [windytan/redsea](https://github.com/windytan/redsea) | MIT | 447 | FM-RDS a JSON; el caso limpio de «señal pública, salida estructurada» |

### T2 — cifrado, la clave la tiene el dueño. **19 repos, 52.768★ — el escalón con MÁS masa**

| Repo | Licencia (POR BYTES) | ★ | Para qué sirve en un encargo |
|---|---|---|---|
| [Koenkk/zigbee2mqtt](https://github.com/Koenkk/zigbee2mqtt) | GPL-3.0 | 15.936 | **El puente Zigbee de referencia.** Copyleft: envuélvelo por proceso, no por enlace |
| [esphome/esphome](https://github.com/esphome/esphome) | **DUAL: GPL-3.0 el C/C++, MIT el python y el resto** | 12.301 | Firmware declarativo para ESP32/ESP8266/BK72xx. **Ver el aviso de abajo: la parte que va EN EL APARATO es la copyleft** |
| [project-chip/connectedhomeip](https://github.com/project-chip/connectedhomeip) | Apache-2.0 | 9.034 | SDK oficial de **Matter** (CSA). Permisivo y con certificación detrás |
| [openthread/openthread](https://github.com/openthread/openthread) | BSD-3-Clause | 4.077 | Pila **Thread** de Google, con `ot-br-posix` (588★, BSD-3) como router de frontera |
| [AlexxIT/XiaomiGateway3](https://github.com/AlexxIT/XiaomiGateway3) | MIT | 2.822 | Ingeniería inversa de una pasarela comercial — **y es MIT, no copyleft** |
| [zwave-js/zwave-js](https://github.com/zwave-js/zwave-js) | MIT | 900 | Driver Z-Wave moderno; con `zwave-js-ui` (1.271★, MIT) encima |
| [Luligu/matterbridge](https://github.com/Luligu/matterbridge) | Apache-2.0 | 1.030 | Gestor de plugins Matter: la vía corta para exponer lo que ya tienes como dispositivo Matter |

### T3 — cifrado, la clave NEGADA al dueño. **14 repos, 10.023★ — y NO está vacío**

| Repo | Licencia (POR BYTES) | ★ | Qué es realmente |
|---|---|---|---|
| [shaka-project/shaka-packager](https://github.com/shaka-project/shaka-packager) | **BSD-3-Clause** (la API decía `NOASSERTION`) | 2.683 | **El lado que CIFRA.** Empaquetador DASH/HLS de Google: la pieza del obligado, no del aficionado |
| [tomer8007/widevine-l3-decryptor](https://github.com/tomer8007/widevine-l3-decryptor) | MIT | 1.248 | Demuestra el bypass de Widevine L3 |
| [hyugogirubato/KeyDive](https://github.com/hyugogirubato/KeyDive) | MIT | 1.167 | **Extracción de claves** desde dispositivos Android |
| [devine-dl/pywidevine](https://github.com/devine-dl/pywidevine) | GPL-3.0 | 977 | CDM de Widevine en Python. Su GPL **reproduce el ancla de la flota EXACTA** |
| [tchebb/openwv](https://github.com/tchebb/openwv) | LGPL-3.0 | 304 | Reimplementación abierta del CDM: **la ruta protegida, pero copyleft** |
| [intel/hdcp](https://github.com/intel/hdcp) | **MIT** (la API decía `NOASSERTION`) | 54 | Demonio HDCP de Intel. **Permisivo Y ruta protegida — y Intel lo ABANDONÓ** |

### 🥇 El ancla MIT de la flota queda por fin VERIFICABLE — y el defecto era el CONTROL, no el valor

`travel` p76 publicó **dos** anclas MIT y la obligación 18 («toda ancla se publica con su regla
**y** su fichero de control») **la escribió ese mismo pase**. Re-derivadas aquí contra sus
controles, antes de usarlas:

| Ancla | Valor | Regla que LA GENERA | Fichero de control | Reproducciones fuera de muestra |
|---|---|---|---|---|
| Apache-2.0 | **10.221 B / `0ffddef9e48f`** | Colapsar **todo** el espacio en blanco, saltos incluidos | `eclipse-aas4j/aas4j@main` (11.357 B) | `project-chip/connectedhomeip@master` 11.357 B · `Luligu/matterbridge@main` 11.358 B |
| MIT-cuerpo | **1.020 B / `fe2a9817987f`** | Colapso total **+ quitar copyright + quitar título** | `eclipse-basyx/basyx-java-server-sdk@main` (1.025 B) | `rust-lang/rust@master LICENSE-MIT` 1.068 B |
| **MIT-con-título** | **1.032 B / `7c9b48b52dec`** | Colapso total **+ quitar copyright, CONSERVANDO el título** | 🔴 **NUEVO EN ESTE PASE — p76 no tenía ninguno válido** | `widevine-l3-decryptor` 1.062 B · `XiaomiGateway3` 1.064 B · `KeyDive` 1.070 B · `zwave-js` 1.071 B |
| GPL-3.0 | **34.283 B / `972a178adada`** | Colapsar todo el espacio en blanco | `uncefact/spec-untp@main` (35.149 B) | `devine-dl/pywidevine@master` 35.149 B, **exacto** |

🔴 **El defecto concreto: p76 dio como control del ancla «con título» el fichero
`rust-lang/rust/LICENSE-MIT`, que NO LLEVA LÍNEA DE TÍTULO.** Ese control **no puede generar** el
valor que acompaña: medido aquí, ninguna de las cuatro reglas lo reproduce desde ese fichero.
🥇 **El VALOR era correcto** — lo reproducen **cuatro controles nuevos de este plano sobre cuatro
longitudes crudas distintas**. Hicieron falta **tres pases** para que una sola ancla fuese
heredable: p76 la publicó, el pase 50 corrigió **la regla**, el 51 aporta **el control**.
📌 **Un par (longitud, hash) sin un fichero que lo genere no es un ancla: es una cifra.**

### ✅ Cuatro divergencias GPL, LEÍDAS, y las cuatro INERTES — cero anomalías jurídicas

Obligación 7 aplicada **antes** de gritar. `difflib` sobre el texto normalizado:

- `Koenkk/zigbee2mqtt` (−8 B) y `1technophile/OpenMQTTGateway` (−2 B): la diferencia es **la `s`
  de `https` en la URL de la FSF** y, en Z2M, los **marcadores `{…}` en vez de `<…>`** del
  apéndice «How to Apply These Terms». El apéndice **no forma parte de la concesión**.
- `esphome/esphome` (+1.505 B): **un preámbulo de 1.507 B** delante de un GPL-3.0 **byte a byte
  idéntico al ancla**.

📌 **Sin leer el byte divergente, estas cuatro filas se habrían publicado como «GPL divergente» —
cuatro acusaciones contra repos limpios. 20.º pase consecutivo en que leer el blob caza algo.**

### 🔴 El aviso que cambia una decisión de ingeniería: **ESPHome está al revés de lo que parece**

Su `LICENSE` dice, con estas palabras: *«The C++/runtime codebase of the ESPHome project (file
extensions .c, .cpp, .h, .hpp, .tcc, .ino) are published under the GPLv3 license. The python
codebase and all other parts of this codebase are published under the MIT license.»*

⚠️ **Es decir: lo que se COMPILA Y SE EMBARCA EN EL APARATO es GPL-3.0, y lo que se queda en tu
máquina de construcción (el python) es MIT.** Para un estudio que quiera vender firmware cerrado,
eso es exactamente la mitad incómoda. 🥇 **Y la trampa de lectura: la primera frase del fichero
nombra el par («two base licenses: MIT and the GNU GENERAL PUBLIC LICENSE») en el orden
CONTRARIO al que luego ASIGNA.** Quien pare en la primera frase se lleva la impresión opuesta a
la verdad. **`NOASSERTION` de la API es, aquí, CORRECTO: no hay un único valor SPDX que decir.**

### 🔴 Dos ficheros llamados `LICENSE` que no conceden nada — y uno es un fork de vendor

- **[SiliconLabsSoftware/matter_sdk](https://github.com/SiliconLabsSoftware/matter_sdk)** (7★):
  **fork de vendor del SDK Matter Apache-2.0 de la CSA, re-licenciado bajo la MSLA de Silicon
  Labs** («Master Software License Agreement … applies unless otherwise noted»), con Zlib para
  algunos ficheros y las bibliotecas en forma de objeto **bajo MSLA**. 📌 **El upstream es
  permisivo y el fork que hace falta para ese silicio NO LO ES.** Es la trampa de suministro de
  este plano: se elige el fork por el chip, no por la licencia.
- **[Matter-Utilities/matter-utilities-release](https://github.com/Matter-Utilities/matter-utilities-release)**
  (18★): *«Matter Utilities Proprietary Distribution License … limited, non-exclusive,
  non-transferable, **revocable** license to download, install, and use … in **object-code
  form**»*. **La presencia de un fichero llamado `LICENSE` no es una concesión.**

**En los dos casos `NOASSERTION` ACIERTA.** 📌 **La etiqueta de la API dejó de ser árbitro en el
pase 50; sigue siendo canal, y aquí gana dos de dos.**

## Substrato del pase 52 (2026-12-17) — **la patente publicada**: el cimiento lo pone **quien recibe el canal de la oficina**, y el canal cambia por región

**Cota declarada de todo este bloque:** la licencia va **leída en bytes** sobre la rama que la API
declara `default_branch` (obligación (j)); `gh api repos/{owner}/{repo}` y `users/{login}` siguen
**DENEGADOS** para terceros, así que **ninguna región se atribuye por perfil del dueño**.

### Cimientos del plano — 10 repos, licencia por BYTES

| Repo | ★ | Licencia (bytes) | Región (base de la atribución) | Para qué sirve |
|---|---|---|---|---|
| [PatentsView/PatentsView-DB](https://github.com/PatentsView/PatentsView-DB) | 46 | GPL-3.0 (`master`) | North America (programa del USPTO) | **El esquema relacional** de la patente estadounidense: la base sobre la que se monta cualquier analítica propia |
| [google/patents-public-data](https://github.com/google/patents-public-data) | 694 | Apache-2.0 (11.359 B, **§3 presente**) | North America | Analítica sobre los **Google Patents Public Datasets** en BigQuery — el camino sin ETL propio |
| [ip-tools/python-epo-ops-client](https://github.com/ip-tools/python-epo-ops-client) | 199 | Apache-2.0 (**10.173 B**, §3 presente, **sin apéndice**) | **EMEA** (cliente del EPO; afiliación no escrita en prosa) | Cliente Python del **EPO OPS** — el canal lícito a los datos europeos |
| [parkerhancock/patent_client](https://github.com/parkerhancock/patent_client) | 127 | NOASSERTION ⚠️ | North America | Clientes estilo ORM contra **varias** oficinas: la capa de abstracción del plano |
| [CNIPA/PatentDatabases](https://github.com/CNIPA/PatentDatabases) | 472 | GPL-3.0 | **APAC** (la propia oficina china) | Censo de URLs de bases de datos de patentes **de todo el mundo**, publicado por el regulador |
| [PatentsView/PatentsView-Disambiguation](https://github.com/PatentsView/PatentsView-Disambiguation) | 40 | GPL-3.0 | North America | **Desambiguación de inventores** — el problema duro y resuelto de este plano |
| [AI-Growth-Lab/PatentSBERTa](https://github.com/AI-Growth-Lab/PatentSBERTa) | 124 | ⚠️ API dice MIT, **CERO bytes** en 7 nombres | Sin afiliación escrita ⇒ **no atribuida** | Modelo híbrido de NLP para **distancia y clasificación** de patentes |
| [dan2097/patent-reaction-extraction](https://github.com/dan2097/patent-reaction-extraction) | 116 | MIT | **No atribuida** (cita USPTO y EPO como **entrada de datos**, no como afiliación) | Minería de **reacciones químicas** del texto de patentes |
| [patent-dev/epo-ops](https://github.com/patent-dev/epo-ops) · [epo-bdds](https://github.com/patent-dev/epo-bdds) | 10 · 5 | MIT (1.102 B) | **EMEA** — 🥇 atribuida por **la línea de copyright del propio LICENSE**: `Funktionslust GmbH` | Clientes Go del **EPO OPS** y del servicio de **datos masivos** (BDDS) |
| [fwupd/fwupd](https://github.com/fwupd/fwupd) | 4.268 | LGPL-2.1 | EMEA/Global (proyecto freedesktop) | **Pata 2 del pase:** el demonio que entrega firmware *redistribuible pero no libre* |

### 🥇🥇 EL ANCLA DE LICENCIA QUE ESTE PLANO EXIGE, CON SU REGLA Y SU FICHERO DE CONTROL (obligación 18)

🔴 **En el único plano de la flota donde la patente ES el objeto, «MIT / Apache-2.0» DEJA DE SER
UNA LISTA INTERCAMBIABLE.** Medido en bytes, no en etiquetas, sobre **15 ficheros de licencia**:

- **Apache-2.0: 7 de 7 contienen la sección «3. Grant of Patent License»** (6 apariciones de la
  palabra `patent` cada uno).
- **MIT: 0 de 8 contienen cláusula de patente alguna.** MIT concede **copyright y nada más**.

**ANCLA, REGLA Y CONTROL, los tres publicados:**
- **Ancla Apache-2.0 canónica de GitHub: 11.357 B / `sha256 c71d239df917`.**
  **Regla: bytes crudos tal y como los sirve `raw.githubusercontent.com`, sin normalizar nada.**
  **Ficheros de control: [`patsnap/patent-literature-search-mcp`](https://github.com/patsnap/patent-literature-search-mcp)
  y [`JIBSN/epo-ops-mcp-server`](https://github.com/JIBSN/epo-ops-mcp-server) — dos dueños
  independientes, hash IDÉNTICO.** (La flota heredaba el par 11.357 B pero **sin fichero de
  control nombrado**; aquí quedan dos.)

### ✅ Dos divergencias Apache LEÍDAS antes de acusar, y las dos INERTES (obligación 7)

1. **11.357 B con DOS hashes distintos.** `Awakeniing/espacenet-cli` (`0cff1a8ac2a3`) vs el ancla
   (`c71d239df917`): **27 bytes, posición 10773, dentro del APÉNDICE.** Uno rellenó el hueco
   (`Copyright [2026] [HKUDS CLI-Anything Team]`) y el otro dejó la plantilla
   (`[yyyy] [name of copyright owner]`) — **y por casualidad miden exactamente lo mismo.**
   🥇 El apéndice *«How to apply the License»* **NO forma parte de la concesión** ⇒ 2 hashes,
   **0 anomalías jurídicas**.
2. **10.173 B en `python-epo-ops-client`:** le falta el apéndice entero. **§3 sigue presente** ⇒
   la concesión de patente está intacta.

🔴 **Y la longitud no identifica nada, por si quedaba duda (pase 48, T9, confirmado aquí):**
Apache-2.0 aparece con **5 longitudes** (10.173 · 11.327 · 11.357 · 11.358 · 11.359) y **6 hashes**
sobre 7 ficheros; MIT, con **8 longitudes distintas sobre 8 ficheros** (1.056 … 1.102).

### 🔴 El aviso que cambia una decisión de ingeniería: **`MIT OR Apache-2.0` DEBILITA la patente**

[`r14dd/patent`](https://github.com/r14dd/patent) (572★) es **dual de verdad**: `Cargo.toml` dice
`license = "MIT OR Apache-2.0"` y están **los dos** ficheros (`LICENSE-MIT` 1.071 B,
`LICENSE-APACHE` 11.358 B con §3). 🔴 **En `OR` elige el RECEPTOR**, así que un cliente puede tomar
la rama MIT y quedarse **sin concesión de patente ninguna**. En este plano eso no es un detalle.
⚠️ **Mi primer lector paró en `LICENSE-MIT` y habría publicado «etiqueta Apache, bytes MIT»: una
acusación falsa contra un repo limpio.** La salvó mirar el **segundo locus** (obligación 7).

### 🔴 Dos ficheros que la API llama licencia y no conceden nada

- [`AI-Growth-Lab/PatentSBERTa`](https://github.com/AI-Growth-Lab/PatentSBERTa) (124★): la API
  dice **MIT**; **fichero 404 en 7 nombres, manifiesto 404 en 7, README con 1 sola mención**.
  Desacuerdo API-vs-bytes en la dirección **PERMISIVA**, que es la peligrosa.
- [`cverluise/patentcity`](https://github.com/cverluise/patentcity) (75★): su rama por defecto es
  **`nightly`**. 🔴 **Leer `main` habría devuelto un falso «sin licencia»** — el `LICENSE.md`
  (1.075 B, MIT) sólo existe en `nightly`. **Tercer caso de la flota y la obligación (j) paga.**

## Substrato del pase 53 (2026-12-19) — **la delegación**: el cimiento NO lo pone nada agéntico, lo pone la identidad de carga de trabajo que ya existía, y la trampa de licencia está en el motor, no en el agente

**Trece repos, los trece verificados con DOS instrumentos** (`git ls-remote` **y** `repo:` en el
índice; ver §375). **Nada de esto se predijo: se ejecutó.**

### Capa 0 — identidad de carga de trabajo (el cimiento real del plano)

| Repo | ★ | Licencia | Papel |
|---|---|---|---|
| [spiffe/spire](https://github.com/spiffe/spire) | 2.675 | Apache-2.0 | Entorno de ejecución SPIFFE: emite **X.509-SVID de vida corta**; es el emisor que el resto da por supuesto |
| [spiffe/spiffe](https://github.com/spiffe/spiffe) | 1.936 | Apache-2.0 | La especificación SPIFFE |
| [spiffe/go-spiffe](https://github.com/spiffe/go-spiffe) | 227 | Apache-2.0 | Biblioteca Go; la que enlaza `atlas` con SPIRE |

**Subtotal 4.838★, Apache-2.0 en los tres, un solo dueño (CNCF).**

### Capa 1 — motores de identidad y autorización que un encargo envuelve

| Repo | ★ | Licencia | ⚠️ Riesgo para producto cerrado |
|---|---|---|---|
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | 38.453 | Apache-2.0 | Ninguno. **Es la ruta por defecto**: ya trae *token exchange* (RFC 8693) |
| [goauthentik/authentik](https://github.com/goauthentik/authentik) | 26.704 | **NOASSERTION** | 🔴 La etiqueta no resuelve; **hay que leer los bytes antes de prometerlo** |
| [zitadel/zitadel](https://github.com/zitadel/zitadel) | 15.859 | **AGPL-3.0** | 🔴🔴 **Copyleft fuerte de red**: ofrecerlo como servicio **arrastra el servicio entero**. La trampa más cara del plano |
| [casdoor/casdoor](https://github.com/casdoor/casdoor) | 15.127 | Apache-2.0 | Ninguno |
| [ory/hydra](https://github.com/ory/hydra) | 17.732 | Apache-2.0 | Ninguno; ⚠️ última escritura **2026-07-29** |
| [openbao/openbao](https://github.com/openbao/openbao) | 9.728 | **MPL-2.0** | Copyleft **por fichero**: tolerable, pero no es MIT |
| [openfga/openfga](https://github.com/openfga/openfga) | 6.295 | Apache-2.0 | Ninguno. Autorización de grano fino (estilo Zanzibar) |
| [cerbos/cerbos](https://github.com/cerbos/cerbos) | 4.696 | Apache-2.0 | Ninguno. Autorización desacoplada por política |

### Capa 2 — plataforma agéntica con identidad de carga como objetivo declarado

| Repo | ★ | Licencia | Nota |
|---|---|---|---|
| [rossoctl/rossoctl](https://github.com/rossoctl/rossoctl) | 307 | Apache-2.0 | 🔴 **ANTES SE LLAMABA `kagenti/kagenti`** (§375). `MAINTAINERS.md` asigna explícitamente «**Workload Identity & Security**» y «AuthBridge & Rosso Cortex» a un líder técnico |
| [rossoctl/cortex](https://github.com/rossoctl/cortex) | 38 | Apache-2.0 | *Proxy* programable para agentes: «ve, asegura y optimiza todo lo que tu agente toca» |
| [aws/eks-pod-identity-agent](https://github.com/aws/eks-pod-identity-agent) | 100 | Apache-2.0 | Identidad de *pod* en EKS; el equivalente propietario-pero-abierto del escalón 0 |

### 🥇 La ley del substrato de este plano

**El cimiento es Apache-2.0 y NO es agéntico.** De los 13 repos: **Apache-2.0 = 9**, y las tres
excepciones (`authentik` NOASSERTION, `zitadel` AGPL-3.0, `openbao` MPL-2.0) **están todas en la
capa de MOTOR, ninguna en la capa de agente**. ⇒ 📌 **`53-L1`: en este plano el riesgo de licencia
NO vive donde el cliente lo busca.** Mira el agente (100 % permisivo, §agents/top) y se tranquiliza;
el que le puede arrastrar el servicio entero es **el IdP que ya tenía instalado**.

### 🔴 Un dato de fuente secundaria que la medición DESMIENTE

Una búsqueda web de este mismo pase afirmó que **Huly Platform es Apache-2.0**. Medido:
[`hcengineering/platform`](https://github.com/hcengineering/platform) = **EPL-2.0** (28.357★).
**No es Apache y no es equivalente** (EPL-2.0 es copyleft débil con cláusula de patente propia).
⇒ **Ninguna licencia de esta KB procede de un listado de blog; todas salen de `search/repositories`
o de los bytes.** Mismo aviso para [`odoo/odoo`](https://github.com/odoo/odoo) (56.576★), que el
blog da como LGPL-3.0 y la API devuelve **`NOASSERTION`**: el desacuerdo **localiza el error**, no
lo resuelve, y aquí se publica el desacuerdo.

## Substrato del pase 54 (2026-12-19) — **el pago agéntico**: el cimiento NO lo pone nada agéntico, lo pone la **plataforma de pagos que ya existía** — y el riesgo de licencia está en la PLATAFORMA, no en el protocolo

**Regla que sale de medir este plano:** los protocolos de pago agéntico son **ligeros y permisivos**
(Apache-2.0 / MIT, 22 meses de vida). Lo que de verdad sostiene un encargo es la **plataforma de
pagos o de comercio** sobre la que se montan, y **ahí es donde aparece la cláusula que muerde**.

| Repo | Licencia | ★ | Lenguaje | Qué aporta al plano |
|---|---|---|---|---|
| [juspay/hyperswitch](https://github.com/juspay/hyperswitch) | **Apache-2.0** | 47.056 | Rust | 🥇 **El cimiento más grande del plano.** Pasarela componible, **PCI**, auto-hospedable. Empujada **2026-12-19** (hoy) |
| [medusajs/medusa](https://github.com/medusajs/medusa) | 🔴 **NOASSERTION** | 37.768 | TypeScript | Plataforma de comercio que **se anuncia «for agents»**. ⚠️ **MIT con EXCLUSIÓN operativa** — ver abajo |
| [saleor/saleor](https://github.com/saleor/saleor) | **BSD-3-Clause** | 23.672 | Python | API de comercio *headless*, componible. Permisiva limpia |
| [spree/spree](https://github.com/spree/spree) | **BSD-3-Clause** | 15.896 | Ruby | DTC / B2B / *marketplace* con APIs REST y SDK TypeScript. Empujada 2026-12-19 |
| [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** | 5.900 | Java | Facturación por suscripción y pagos: **el lado del cobro recurrente**, que ningún protocolo cubre |
| [x402-foundation/x402](https://github.com/x402-foundation/x402) | **Apache-2.0** | 6.877 | TypeScript | El protocolo. Se lista aquí porque **es sustrato de los otros cuatro**, no competencia |

**Seis repos reales y se dicen seis.** Todos verificados `VIGENTE` con la puerta de dos instrumentos.

### 🔴 La cláusula que decide si Globant puede construir encima — **medida, no inferida**

`medusajs/medusa` sale `NOASSERTION` a 37.768★. **Clasificado POR EL VERBO**, que es la ley que
dejó el pase 80 de `travel`:

> «Except for the Enterprise Edition materials identified in ENTERPRISE-LICENSE.md, the repository
> is licensed under the MIT License below. The Enterprise Edition materials **are not licensed
> under the MIT License and are governed by** ENTERPRISE-LICENSE.md…»

⚖️ **El verbo es `are not licensed` + `are governed by`: EXCLUYENTE Y OPERATIVO.** No es el caso de
`LetsFG` en `travel` 80 («we ask that you contact us» ⇒ MIT intacta): aquí **se recorta un
subconjunto del repositorio fuera de la concesión MIT**. ⇒ 📌 **La desviación SÍ es operativa, y hay
que saber qué ficheros son «Enterprise» antes de prometer nada.**

🔑 **Y la magnitud lo adelantó, ejecutando y sin predecir** (prohibición vigente): **214 palabras
normalizadas** frente a **168–169 del MIT limpio bajo ESTE normalizador** ⇒ **+45/+46 = TEXTO
AÑADIDO**, que es exactamente lo que resultó ser. **`80-L3` reproduce en una tercera industria.**
⚠️ **Pero la CONSTANTE no reproduce: aquí el MIT limpio da 168 · 169 · 169, no los 165 de `travel`.**
⇒ **`80-L4` confirmado: la constante es propiedad del PAR (licencia, normalizador), no de la
licencia.** 🥇 **Lo fuerte es que la ESPECIE sobrevive al cambio de normalizador aunque la CONSTANTE
no**: con 165 o con 168, `+45` sigue diciendo «texto añadido». **El diagnóstico es robusto; el número no.**

### Dónde NO está el cimiento

- **No hay fundación agéntica propia del pago.** Las seis piezas de arriba son **preexistentes** al
  plano o son el protocolo mismo. **Quinta vez en seis pases** que el sustrato lo pone algo que ya
  estaba, y ningún pase ha encontrado todavía lo contrario.
- 🔴 **`vendure-ecommerce/vendure` NO se lista aunque sea una plataforma real del sector**: la
  puerta lo marca **`NOMBRE_CADUCADO`** (vivo por `git`, ausente del índice). **No se publica un
  nombre que la puerta no aprueba**, por conocido que sea.

## Substrato del pase 55 (2026-12-19) — **el modelo firmado**: el cimiento NO lo pone nada de IA, lo pone la **infraestructura de firma de software que ya existía** — y la trampa de licencia está en la NORMA, no en el código

**El patrón se repite por tercer pase consecutivo** (53: la identidad de carga de trabajo; 54: la
plataforma de pagos; 55: la firma de software). **Nada de lo que sostiene este plano nació para
modelos.** `sigstore/model-transparency` es **una capa de 253★ encima de Sigstore**, y Sigstore
existía para firmar contenedores y paquetes.

### Lo que hay que instalar, y qué aporta cada pieza

| Repo | Licencia | Papel en el plano | Nota medida |
|---|---|---|---|
| [safetensors/safetensors](https://github.com/safetensors/safetensors) | **Apache-2.0** | **Formato de pesos que no ejecuta código al cargar** | **4.086★.** 🔴 Se citaba como `huggingface/safetensors`: ese nombre es **`NOMBRE_CADUCADO`** |
| [sigstore/cosign](https://github.com/sigstore/cosign) | **Apache-2.0** | Firma y verificación de artefactos OCI | Ya medido en pases anteriores; **es el que sabe hablar con el registro** |
| [sigstore/model-transparency](https://github.com/sigstore/model-transparency) | **Apache-2.0** | **Firma el MANIFIESTO del árbol del modelo** | **La pieza específica.** Hashea fichero a fichero, no el blob entero |
| [in-toto/in-toto](https://github.com/in-toto/in-toto) | **Apache-2.0** | El sobre **DSSE** y la declaración que viaja firmada | El formato del enunciado, no de la clave |
| [slsa-framework/slsa](https://github.com/slsa-framework/slsa) | **CC-BY-4.0** ⚠️ | Los niveles de procedencia de la construcción | ⚠️ **Es DOCUMENTO, no código: `CC-BY-4.0`** |
| [protectai/modelscan](https://github.com/protectai/modelscan) | **Apache-2.0** | Escaneo del artefacto antes de admitirlo | **817★**, el que de verdad corre hoy en los *pipelines* |
| [mmaitre314/picklescan](https://github.com/mmaitre314/picklescan) | **MIT** | Detección de `pickle` malicioso | **439★ y de autor único** |
| [OWASP/AISVS](https://github.com/OWASP/AISVS) | 🔴 **CC-BY-SA-4.0** | **La norma de verificación** (cap. C03-01) | ⚠️ **Ver la trampa abajo** |

### 🔴 La trampa de licencia de este plano NO está en el código: está en la NORMA

**Las ocho piezas de código son Apache-2.0 o MIT. Sin excepción. Lo que NO es permisivo es el texto
que te dice QUÉ verificar:** `OWASP/AISVS` es **`CC-BY-SA-4.0`** y `slsa-framework/slsa` es
**`CC-BY-4.0`**.

⇒ 📌 **Cuarto plano consecutivo de la flota en que el DATO es más restrictivo que el código que lo
sirve** —tras `purldb` (pase 37, `Apache-2.0 AND CC-BY-SA-4.0`), GS1 en `retail` y la WASG en
`travel`. **`CC-BY-SA-4.0` es *share-alike*: el requisito se puede CITAR y SEGUIR, y un entregable
cerrado que **incorpore** el articulado de AISVS hereda la reciprocidad.** **Se consulta en runtime
y se cita; no se empotra en el anexo de un contrato sin leer la licencia.**

### 🔴 El hueco real del substrato, y es de DISEÑO, no de madurez

**Lo que la pila firma no es lo que la pila ejecuta.** La librería firma el árbol de pesos tal y
como lo publicó el autor; en producción ese árbol se **cuantiza** (GGUF, AWQ, GPTQ) y el fichero que
carga el servidor **ya no es el que se firmó**. La investigación de 2026 lo nombra explícitamente
(*«What You Sign Is Not What You Run: The Verifiability Gap in Quantized LLM Supply Chains»*,
arXiv **2610.19498**). ⇒ **Ninguna de las ocho piezas cubre el salto cuantización→carga**, y ése es
el punto donde un encargo real se rompe. **Se declara como `G55-5`, no se disimula.**

## Substrato del pase 56 (2026-12-19) — **la revocación**: el cimiento NO lo pone nada agéntico, lo pone la **gestión de secretos y la PKI que ya existían** — y la trampa de licencia está en el **LÍDER del mercado**, no en la cola

**Cuarto pase consecutivo en que el substrato NO es de IA.** El plano agéntico de la revocación pesa
**5★ sobre 12 filas**; lo que de verdad revoca algo en producción es infraestructura de identidad y
secretos anterior a los agentes. **Las 10 filas pasaron `git ls-remote` = VIVO** y sus metadatos
salen de `search/repositories` (**`gh api repos/` está denegado**, ver `repos/trending.md`).

| Repo | ★ | Licencia | Dueño | Push | Qué revoca, exactamente |
|---|---|---|---|---|---|
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | 38.454 | ✅ `Apache-2.0` | Organization | 2026-12-19 | IdP completo: *backchannel logout*, revocación de sesión y de *refresh token*. **La pieza más grande y permisiva del substrato** |
| 🔴 [hashicorp/vault](https://github.com/hashicorp/vault) | 36.647 | 🔴 `NOASSERTION` (**BUSL-1.1**) | Organization | 2026-12-08 | `lease revoke`: revocación de **arriendo** en cascada — el modelo correcto. 🔴 **Licencia NO-OSI: uso competitivo en producción prohibido hasta la *change date*** |
| [ory/hydra](https://github.com/ory/hydra) | 17.732 | ✅ `Apache-2.0` | Organization | 2026-07-29 | Servidor OAuth2/OIDC con *endpoint* de revocación **RFC 7009**. ⚠️ **Push más antiguo del substrato (jul-2026)** |
| [cert-manager/cert-manager](https://github.com/cert-manager/cert-manager) | 14.215 | ✅ `Apache-2.0` | Organization | 2026-12-19 | Ciclo de vida de certificado en Kubernetes: **rotación**, que es la revocación que sí funciona a escala |
| [openbao/openbao](https://github.com/openbao/openbao) | 9.728 | ⚠️ `MPL-2.0` | Organization | 2026-12-19 | **El relevo abierto de Vault.** Mismo modelo de arriendo y revocación en cascada. ⚠️ **MPL-2.0 es copyleft POR FICHERO**: se puede construir encima, pero lo que se modifique de sus ficheros se publica |
| [smallstep/certificates](https://github.com/smallstep/certificates) | 9.163 | ✅ `Apache-2.0` | Organization | 2026-12-17 | `step-ca`: autoridad certificadora propia **con CRL y revocación activa**, certificados de vida corta |
| [openfga/openfga](https://github.com/openfga/openfga) | 6.295 | ✅ `Apache-2.0` | Organization | 2026-12-18 | Autorización relacional (Zanzibar): **revocar = borrar una tupla**, y la propagación es el problema |
| [cerbos/cerbos](https://github.com/cerbos/cerbos) | 4.696 | ✅ `Apache-2.0` | Organization | 2026-12-16 | Motor de política desacoplado: la revocación es **cambio de política**, evaluado por petición |
| [openziti/ziti](https://github.com/openziti/ziti) | 4.555 | ✅ `Apache-2.0` | Organization | 2026-12-19 | Red de confianza cero: **revocar la identidad corta el transporte**, no sólo el token |
| [spiffe/spire](https://github.com/spiffe/spire) | 2.675 | ✅ `Apache-2.0` | Organization | 2026-12-17 | Identidad de carga de trabajo con **SVID de vida corta**: la revocación se logra por **expiración**, no por lista |

🥇 **El reparto de licencias del substrato, con su denominador: 8 de 10 permisivas (80,0 %) · 1
`MPL-2.0` · 1 NO-OSI.** 🔴 **Y la NO-OSI es la fila de 36.647★, es decir el LÍDER por estrellas de
todo el substrato.** ⇒ 📌 **`56-L3`: en este plano la trampa de licencia no está en la cola
descuidada sino en la CABEZA comercial.** Es el inverso del pase 55 (donde la trampa estaba en la
NORMA) y del 54 (donde estaba en la PLATAFORMA de pagos). **Para un encargo: si el diseño dice
"Vault", el sustituto permisivo-compatible es `openbao` — mismo modelo de arriendo, y hay que decir
que MPL-2.0 obliga a devolver lo que se modifique de sus ficheros.**

🥇🥇 **La asimetría que DECIDE la arquitectura, y es la lección estructural del pase.** Las diez
filas se parten en **dos familias que resuelven la revocación de maneras incompatibles**:

- **Por LISTA** (`vault`, `openbao`, `hydra`, `step-ca`, `keycloak`): existe un registro de lo
  revocado, y **alguien tiene que ir a consultarlo**. ⇒ El problema se traslada a la **caché**.
- **Por EXPIRACIÓN** (`spire`, `cert-manager`, y las credenciales de vida corta): no hay lista, la
  autoridad **muere sola**. ⇒ El problema se traslada al **plazo**.

⇒ 📌 **No se puede "revocar rápido" por lista sin pagar una consulta por petición, ni "revocar
seguro" por expiración sin aceptar una ventana igual a la vida del credencial.** **Las dos familias
están en el substrato, ninguna pieza del plano agéntico elige entre ellas explícitamente**, y esa
elección es **lo primero** que hay que escribir en una propuesta.

## 2026-12-19 — pase 57: **el substrato donde ira el registro del art. 19, y su patologia de licencia**

**7 filas nuevas**, licencia **leida del fichero**. La pregunta que contestan: *si hay que conservar
seis meses de log probatorio, ¿sobre que se apoya, y que arrastra esa eleccion al expediente del
cliente?*

| Repo | Licencia (FICHERO) | ★ | Capa | Lo que arrastra |
|---|---|---|---|---|
| [elastic/elasticsearch](https://github.com/elastic/elasticsearch) | **AGPL-3.0 / SSPL-1 / Elastic-2.0** (triple, 669 B) | 79.605 | Indice y busqueda del log | 🟢 **Abierto por la via AGPL.** La API dice `NOASSERTION` y **concede**: hay opcion OSI. El `x-pack` es **solo Elastic-2.0** |
| [grafana/grafana](https://github.com/grafana/grafana) | **AGPL-3.0** (34.523 B) | 78.620 | Consulta y panel | 🔴 Copyleft de **red**: el panel de cumplimiento queda alcanzado |
| [grafana/loki](https://github.com/grafana/loki) | **AGPL-3.0** (34.523 B) | 29.623 | Almacen de log | 🔴 Igual que arriba, **y es la eleccion por defecto de la industria** |
| [openobserve/openobserve](https://github.com/openobserve/openobserve) | **AGPL-3.0** (34.523 B) | 23.458 | Almacen todo-en-uno | 🔴 Tercer AGPL de la capa |
| [vectordotdev/vector](https://github.com/vectordotdev/vector) | **MPL-2.0** (15.922 B) | 23.141 | Transporte y transformacion | 🟡 Copyleft **debil por fichero**: tocar sus fuentes obliga, envolverlo no |
| [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | **Apache-2.0** (11.358 B) | 7.893 | Recoleccion y esquema | 🟢 **La salida permisiva de la capa.** Concesion de patente explicita |
| [fluent/fluentd](https://github.com/fluent/fluentd) | **Apache-2.0** (11.351 B) | 13.646 | Recoleccion | 🟢 Permisiva, **CNCF graduado** |

**Reparto por masa de estrellas: AGPL-3.0 = 131.701★ de 275.206 (47,9 %)**; sumando el triple de
Elastic por su opcion por defecto, **el 76,8 % de las estrellas del substrato es copyleft de red**.
**Permisivo: 21.539★ = 7,8 %.**

⇒ 📌 **`57-L2` — LA ELECCION DE SUBSTRATO ES UNA DECISION DE LICENCIA DEL EXPEDIENTE, NO DE
INGENIERIA.** El art. 19 obliga a conservar el log; el log vive en el almacen; **y el almacen que la
industria elige por defecto (Loki) es AGPL.** Si el cliente quiere el expediente de cumplimiento
cerrado, **la unica ruta limpia de esta tabla es `opentelemetry-collector` + `fluentd` + un almacen
que no sea de los cuatro AGPL** — y esa ruta hay que escribirla en la propuesta **antes** de la
primera iteracion, no despues.
⚠️ **Matiz honesto:** AGPL alcanza a quien **distribuye o sirve** el software modificado. Un
despliegue interno del cliente, sin servicio a terceros y sin modificar Loki, **no dispara** la
reciprocidad. **La tabla marca el riesgo, no lo sentencia**; quien decide es el abogado del cliente
sobre la arquitectura concreta.

## Pase 58 (2026-12-19) — **el sustrato que hay DEBAJO del servidor de inferencia: 7 filas reales**

> Frontera declarada: `repos/foundations.md` ya cubre **el servidor** (vLLM, llama.cpp). Esto es la
> capa de **abajo**: el compilador y el *runtime* que deciden sobre qué silicio corre el peso.
> **7 filas reales, cero de ejemplo.** Licencias **leídas del fichero**; bytes, palabras y hash en
> `compose/pase58_snapshot_portabilidad.json`.

| Capa | Repo | ★ | Licencia **del fichero** | Por qué está aquí |
|---|---|---|---|---|
| **Compilador — el sustrato común** | [llvm/llvm-project](https://github.com/llvm/llvm-project) | **41.880** | 🥇 **Apache-2.0 WITH LLVM-exception** (15.141 B, `8d85c1057d74`) — **la API dice `NOASSERTION`** | **La pieza MÁS GRANDE del plano, y es neutral.** 3,9× el runtime del fabricante dominante. Los tres fabricantes construyen encima |
| **Compilador — fork de fabricante** | [intel/llvm](https://github.com/intel/llvm) | **1.566** | **Mismo fichero BYTE A BYTE** (`8d85c1057d74`) | El compilador SYCL de Intel es un fork de LLVM que **hereda el fichero de licencia sin tocar una coma** |
| **Compilador de ML** | [apache/tvm](https://github.com/apache/tvm) | **13.966** | **Apache-2.0** (11.940 B / 1.626 pal) | Compila un modelo hacia varios destinos. Fundación, no fabricante |
| **Compilador de ML** | [openxla/xla](https://github.com/openxla/xla) | **4.730** | **Apache-2.0** (11.356 B / 1.581 pal) | El backend que comparten los marcos grandes. Empujado 2026-12-19 |
| **Runtime portable** | [iree-org/iree](https://github.com/iree-org/iree) | **4.059** | **Apache-2.0** (12.719 B / 1.763 pal) | MLIR de extremo a extremo: compila una vez, despliega en CPU/GPU/NPU. Empujado 2026-12-19 |
| **Prueba de equivalencia** | [KhronosGroup/OpenCL-CTS](https://github.com/KhronosGroup/OpenCL-CTS) | **237** | **Apache-2.0** (11.358 B / 1.581 pal) | 🥇 **La pieza que hace CONTRATABLE la palabra «portable».** Viva (2026-12-17) y **descapitalizada: 237★** |
| **Prueba de equivalencia** | [KhronosGroup/SYCL-CTS](https://github.com/KhronosGroup/SYCL-CTS) | **76** | **Apache-2.0** (11.357 B / 1.581 pal) | Idem para SYCL. **76★ contra 41.880★ del compilador: tres órdenes de magnitud** |

⚠️ **Lectura de licencias que decide proyectos, y que el badge NO da:**
**Apache-2.0 NO tiene constante bajo este normalizador** — 11.356 · 11.357 · 11.358 · 11.940 ·
12.719 B en cinco ficheros, con **1.581 · 1.581 · 1.581 · 1.626 · 1.763 palabras** ⇒ **tres valores
de palabra, cinco de byte**. **MIT tampoco la tiene en crudo** (169–180 palabras en 7 ficheros).
**La constante de 165 de la flota es propiedad del PAR (licencia, normalizador)**, y lo que el
recuento crudo añade es **la longitud del nombre del titular**, que no forma parte de la concesión.
🔴 **Y la excepción que hay que leer antes de firmar:** `Apache-2.0 WITH LLVM-exception` **no es
Apache-2.0 a secas**. La excepción releva al usuario de las obligaciones de aviso del §4 sobre los
binarios enlazados — **es más permisiva, no menos**, y **el campo de la API no sabe decirlo**: lo
publica como `NOASSERTION`, que un comprador corporativo lee como «sin licencia».

## Pase 59 (2026-12-19) — **el sustrato de la reescritura determinista: 22 filas reales, y la fractura de licencia parte el espacio de nombres DEL PROPIO FABRICANTE en tres**

**Lo que hay DEBAJO de cualquier promesa de modernización**: el motor que parsea, el que empareja y el
que reescribe. **Todas las filas verificadas con `git ls-remote` (VIVO), licencia leída del fichero
cuando la API dice `NOASSERTION`, y fecha de último push de `search/repositories`.**

| Repo | Licencia (fuente) | ★ | Último push | Papel en el plano |
|---|---|---|---|---|
| [semgrep/semgrep](https://github.com/semgrep/semgrep) | **LGPL-2.1** | 18.389 | 2026-12-18 | Analizador estructural multi-lenguaje. **Cabeza del plano por estrellas, y NO es un reescritor** |
| [ast-grep/ast-grep](https://github.com/ast-grep/ast-grep) | **MIT** | 17.141 | 2026-12-19 | Búsqueda, *lint* y reescritura sobre AST vía `tree-sitter`. **La pieza permisiva más capaz del plano** |
| [rectorphp/rector](https://github.com/rectorphp/rector) | **MIT** | 10.534 | 2026-12-19 | Reescritor de PHP con *rule sets* de actualización de versión y de framework |
| [meta/jscodeshift](https://github.com/meta/jscodeshift) | **MIT** | 10.056 | 2026-12-16 | Corredor de *codemods* de JavaScript. 🔴 **`facebook/jscodeshift` es REDIRECCIONAMIENTO** (misma `HEAD` `e44815232acb`) |
| [google/error-prone](https://github.com/google/error-prone) | **Apache-2.0** | 7.292 | 2026-12-19 | Analizador de Java con parches sugeridos; incluye **Refaster**, plantillas de reescritura antes/después |
| [dsherret/ts-morph](https://github.com/dsherret/ts-morph) | **MIT** | 6.240 | 2026-12-19 | API navegable sobre el compilador de TypeScript. El sustrato de casi todo *codemod* de TS |
| [biomejs/gritql](https://github.com/biomejs/gritql) | **MIT** | 4.638 | 2026-12-17 | Lenguaje de consulta y reescritura. 🔴 **`getgrit/gritql` es REDIRECCIONAMIENTO** (`b9e923aa431c`) y ⚠️ **`gritql/gritql` (5★) es OTRO repositorio distinto** (`9080a2889d27`) que ocupa el nombre limpio |
| [reactjs/react-codemod](https://github.com/reactjs/react-codemod) | **MIT** | 4.403 | 2026-02-22 | El juego de *codemods* de referencia: cómo se empaqueta una migración de API |
| [facebookarchive/codemod](https://github.com/facebookarchive/codemod) | **Apache-2.0** | 4.131 | 2020-11-28 | 🔴 **ARCHIVADO (`archived: true`) desde hace seis años** y aun así **3,6× más estrellado que el `codemod` VIVO** |
| [openrewrite/rewrite](https://github.com/openrewrite/rewrite) | **Apache-2.0** | 4.045 | 2026-12-19 | **El motor.** Árbol sin pérdidas (LST) + ejecución de recetas. La mitad del plano que SÍ se puede usar en un servicio |
| [comby-tools/comby](https://github.com/comby-tools/comby) | **Apache-2.0** | 2.701 | 2026-11-06 | Emparejamiento estructural agnóstico de lenguaje. Útil donde no hay gramática |
| [uber/piranha](https://github.com/uber/piranha) | **Apache-2.0** | 2.553 | 2026-10-20 | Borra código muerto de *feature flags*. **El caso de uso más vendible y el menos glamuroso** |
| [Instagram/LibCST](https://github.com/Instagram/LibCST) | **MIT + PSF** (fichero `LICENSE`; API dice `NOASSERTION`) | 1.979 | 2026-12-18 | CST de Python que conserva comentarios y formato. ⚠️ `NOASSERTION` aquí es **fichero COMPUESTO, no concesión recortada** |
| [INRIA/spoon](https://github.com/INRIA/spoon) | **CeCILL-C + MIT** (`LICENSE-CECILL-C.txt`; API dice `NOASSERTION`) | 1.968 | 2026-12-19 | Metamodelo de Java para analizar y transformar. **Segundo artefacto jurídico específicamente EMEA de esta KB tras TypeCobol** |
| [codemod/codemod](https://github.com/codemod/codemod) | **Apache-2.0** | 1.149 | 2026-12-15 | Plataforma de *codemods* viva. 🔴 **`codemod-com/codemod` es REDIRECCIONAMIENTO** (`ae5f2a011b79`) |
| [coccinelle/coccinelle](https://github.com/coccinelle/coccinelle) | **GPL-2.0** | 832 | 2026-09-02 | Parche semántico (SmPL) para C. **El abuelo del plano**, usado en el kernel de Linux |
| [openrewrite/rewrite-spring](https://github.com/openrewrite/rewrite-spring) | 🔴 **Moderne Source Available** (`LICENSE/moderne-source-available-license.md`) | 407 | 2026-12-19 | **Las recetas de Spring. ASF Category X.** Spring Tools 5.0 dejó de incluirlo |
| [openrewrite/rewrite-maven-plugin](https://github.com/openrewrite/rewrite-maven-plugin) | ⚠️ **SIN FICHERO DE LICENCIA** (probados: `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE`) | 188 | 2026-12-19 | **El plugin con el que se EJECUTAN las recetas en un build Maven, y no declara licencia** |
| [openrewrite/rewrite-migrate-java](https://github.com/openrewrite/rewrite-migrate-java) | 🔴 **Moderne Source Available** | 167 | 2026-12-19 | **Las recetas de «súbeme a Java 21». La pieza exacta que un cliente cree estar comprando** |
| [SpoonLabs/astor](https://github.com/SpoonLabs/astor) | **GPL-2.0** | 214 | 2026-05-19 | Reparación automática de programas sobre Spoon. Investigación EMEA aplicada |
| [openrewrite/rewrite-static-analysis](https://github.com/openrewrite/rewrite-static-analysis) | 🔴 **Moderne Source Available** | 63 | 2026-12-19 | Recetas de limpieza estática |
| [erfan-arvan/reu-equivalence-verifier](https://github.com/erfan-arvan/reu-equivalence-verifier) | ⚠️ **SIN FICHERO DE LICENCIA** (mismos cinco nombres probados) | **0** | 2026-12-17 | 🥇 **La pieza que PRUEBA que la reescritura no cambió el comportamiento. Cero estrellas, viva hace dos días, sin licencia** |

**22 filas, 22 `git ls-remote` VIVO, 18 dueños distintos ⇒ dueños/filas = 0,818.**

🥇🥇🥇 **EL HALLAZGO DEL SUSTRATO: LA FRACTURA NO ESTÁ ENTRE FABRICANTES, ESTÁ DENTRO DE UNO.**
Censo del espacio de nombres del fabricante, **con su total sin filtrar al lado** (obligación 66):
**`org:openrewrite` = 73 repositorios** ⇒ **33 Apache-2.0 · 23 `NOASSERTION` · 17 `NONE`.**
⇒ **Sólo el 45 % del espacio de nombres del propio fabricante está limpiamente bajo Apache-2.0.**
**Las 23 `NOASSERTION` son Moderne Source Available** (comprobado por fichero en las tres mayores) y
**las 17 `NONE` no tienen fichero de licencia en absoluto** — entre ellas
`rewrite-maven-plugin` (188★) y `rewrite-gradle-plugin` (89★), **es decir, los dos plugins con los que
se ejecuta cualquier receta en un build real**.

📌 **Regla de compra que sale de aquí, y es accionable el lunes:** *el motor se puede adoptar; el
CATÁLOGO no.* Un estudio puede construir sobre `openrewrite/rewrite` (Apache-2.0) y **escribir sus
propias recetas**; lo que no puede es **facturar la ejecución del catálogo de Moderne**, ni asumir que
los plugins de build vienen con permiso explícito, **porque no declaran ninguno**.

## Pase 60 (2026-12-19) — **el sustrato del olvido en los pesos: 9 filas reales, y la trampa de licencia la ponen DOS piezas de 17.000★ y 24.000★ que GitHub marca `NOASSERTION`**

**El cimiento de este plano NO lo pone nada del plano.** Lo que un equipo ya opera cuando llega la
petición de supresión es **el almacén vectorial, el registro de modelos y la biblioteca de privacidad**
— y ahí es donde está la licencia que decide el encargo.

| Pieza | Repo | Licencia | ★ | `archived` | `pushed_at` | Papel en el borrado |
|---|---|---|---|---|---|---|
| Milvus | [milvus-io/milvus](https://github.com/milvus-io/milvus) | Apache-2.0 | **46.910** | false | 2026-12-19 | Almacén vectorial: borrado del índice, la capa donde de verdad se ejecuta la supresión |
| Qdrant | [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 | **36.096** | false | 2026-12-19 | Ídem, con filtrado por *payload* para localizar al titular |
| Chroma | [chroma-core/chroma](https://github.com/chroma-core/chroma) | Apache-2.0 | **29.911** | false | 2026-12-18 | Índice embebido: el que más aparece en pilotos de RAG |
| MLflow | [mlflow/mlflow](https://github.com/mlflow/mlflow) | Apache-2.0 | **29.298** | false | 2026-12-19 | Registro de modelos y linaje: **sin él no se sabe QUÉ modelo vio el dato** |
| pgvector | [pgvector/pgvector](https://github.com/pgvector/pgvector) | 🔴 **NOASSERTION** | **24.065** | false | 2026-12-19 | Vector dentro de Postgres: el borrado es un `DELETE` transaccional |
| Weaviate | [weaviate/weaviate](https://github.com/weaviate/weaviate) | 🔴 **NOASSERTION** | **17.002** | false | 2026-12-19 | Almacén vectorial con esquema |
| Kubeflow | [kubeflow/kubeflow](https://github.com/kubeflow/kubeflow) | Apache-2.0 | **16.009** | false | 2026-09-30 | Donde corre el reentrenamiento si el borrado exacto obliga a repetirlo |
| OpenSearch | [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) | Apache-2.0 | **14.167** | false | 2026-12-18 | Búsqueda híbrida: el mismo dato, otra copia que también hay que borrar |
| Opacus | [meta-pytorch/opacus](https://github.com/meta-pytorch/opacus) | Apache-2.0 | **1.977** | false | 2026-09-24 | Entrenamiento con privacidad diferencial: **la alternativa PREVENTIVA al borrado posterior** |

### 🔴 Las dos `NOASSERTION` del sustrato, abiertas y clasificadas — **y no son la misma especie**

**`weaviate/weaviate` (17.002★) — el fichero de licencia es un ENRUTADOR, no una licencia.** 789 B /
**117 palabras normalizadas**, y abre literalmente con *«Source code in this repository is variously
licensed under the BSD-3-Clause License, or the Weaviate License»* seguido de un **mapa de rutas**.
**Cero verbos imperativos** (`must`/`cannot`/`may not`/`shall not` = 0) ⇒ **la prueba del VERBO da
NEGATIVO y aun así la concesión está recortada**, porque parte del árbol es licencia propietaria.
⇒ 🔑 **Para Globant: un fork de Weaviate obliga a auditar POR DIRECTORIO antes de prometer nada.**

**`pgvector/pgvector` (24.065★) — falso positivo puro.** 1.104 B / **162 palabras**, y es la
**licencia de PostgreSQL** íntegra (`Portions Copyright (c) 1996-2026, PostgreSQL Global Development
Group`), permisiva de cabo a rabo. **`NOASSERTION` aquí no señala ningún recorte: señala que el
detector de GitHub no tiene esa licencia en su tabla.**

📌 **`60-L1`: `NOASSERTION` no es una clase, son al menos CUATRO.** (1) concesión recortada por verbo
imperativo (`opensourcepos`, `retail` 62) · (2) petición cortés que **no** recorta (`LetsFG`,
`travel` 80) · (3) **licencia canónica + EXCLUSIÓN POR LISTA DE FICHEROS** (nuevo, abajo) ·
(4) **licencia enrutadora o licencia válida fuera de la tabla del detector** (nuevo: Weaviate,
pgvector). **La prueba del verbo que fijó `travel` sólo discrimina (1) de (2) y da FALSO NEGATIVO en
(3) y (4).**

### 🥇 La tercera especie, medida en un repo del propio plano

[dTsitsigkos/Amnesia](https://github.com/dTsitsigkos/Amnesia) (**176★**, `NOASSERTION`, *push*
2025-12-25) —anonimizador de datos del ATHENA Research Center— lleva una **BSD-3-Clause canónica**
y, al pie, esto:

> `THIS LICENSE IS VALID FOR ALL SOFTWARE FILES EXCEPT FOR 4 FILES:` … `WHICH HAVE ADDITIONAL LICENSE
> RESTRICTIONS FROM http://www.apache.org/licenses/LICENSE-2.0`

**Verbos imperativos: `must` ×2 y `SHALL` ×1 — exactamente los de la propia BSD-3, ninguno añadido.**
⇒ **El discriminador no es el verbo: es la presencia de una ENUMERACIÓN DE RUTAS.** Y es operativo,
porque un fork que borre esos cuatro `.java` queda BSD-3 limpio.

### 📏 Las constantes de palabras, re-medidas — y **el número de `travel` y el mío NO son comparables**

Normalizador publicado **en código**, no descrito en prosa:
`grep -vi '^copyright' | grep -vi '^all rights' | tr -s '[:space:]' '\n' | grep -c .`

| Licencia | Ficheros | Tamaño crudo | Palabras (normalizador crudo) | Palabras (excluyendo título y copyright) |
|---|---|---|---|---|
| MIT | 4 | 1.063 · 1.068 · 1.070 · 1.115 B | 168 · 169 · 169 · **175** | **162 · 162 · 162 · 162** |
| BSD-3-Clause | 1 | 1.447 B | 217 | **208** |
| BSD-3 + exclusión (`Amnesia`) | 1 | 1.871 B | 253 | **243** |
| Apache-2.0 | 3 | 10.241 · 11.357 · 12.551 B | 1.579 · 1.581 · **1.753** | — |

🔑 **MIT = 162 palabras en 4 de 4, sobre cuatro tamaños crudos distintos.** Y el *spread* de 7 del
split crudo (168→175) **es exactamente la longitud del nombre del titular**: `tamlhp` (1 token) frente
a `Data Privacy and Trustworthy Machine Learning Research Lab` (8 tokens).
📌 **`60-L2`: `travel` 80 publicó «MIT = 165» sin publicar su CONJUNTO DE EXCLUSIÓN, y por eso su 165
y mi 162 no se pueden reconciliar ni refutar. La constante es propiedad del TRÍO (licencia,
normalizador, conjunto de exclusión) — y el conjunto de exclusión hay que PUBLICARLO, no describirlo.**
🔴 **Y la constante NO identifica la licencia: `pgvector` da 162, el MISMO número que MIT, con la
licencia de PostgreSQL.** Sirve para detectar desviación dentro de una licencia ya conocida; **no para
averiguar cuál es.**
✅ **Apache-2.0 reproduce EXACTAMENTE dos valores de `travel` 80 (1.579 y 1.581) en otra industria y
otra sesión**, y añade un tercero (1.753, `tensorflow/privacy`) ⇒ **sigue sin tener constante.**

## Pase 61 (2026-12-19) — **el sustrato de la clase de apertura: 13 filas reales, y la trampa la ponen las DOS familias más estrelladas del mundo — 105.050★ y 41.298★ — leyendo el campo que la plataforma publica**

**Lo que este pase añade al sustrato** no es una pieza nueva: es **el método para saber si el campo
de licencia que ves es citable**. Las cifras de bytes y palabras están **medidas sobre el fichero**
(obligación 73: normalizador `re.findall(r'[A-Za-z0-9]+')`, **conjunto de exclusión VACÍO**,
publicado y ejecutable en `compose/pase61_clase_de_apertura_gate.py`).

### Los pesos — lo que el campo DICE y lo que el fichero DICE

| Repo | ★ | Campo `license.spdx_id` | Lo que hay REALMENTE, leído por bytes | `pushed_at` | Veredicto para Globant |
|---|---|---|---|---|---|
| [deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) | **105.050** | 🔴 **`MIT`** | **DOS ficheros**: `LICENSE-CODE` = MIT (**1.064 B / 169 palabras**) y `LICENSE-MODEL` = **`DEEPSEEK LICENSE AGREEMENT` (13.759 B / 2.140 palabras)** ⇒ **el de modelo es 12,9× más largo y la plataforma NO LO VE** | 2025-08-28 | ⚠️ **El código es MIT; los PESOS no.** Leer `LICENSE-MODEL` antes de prometer nada |
| [datalab-to/marker](https://github.com/datalab-to/marker) | **41.298** | 🔴 **`Apache-2.0`** | Apache-2.0 en el código; **pesos OpenRAIL-M modificada, gratis sólo bajo USD 5M de ingreso** (medido en el pase 8) | **2026-12-17** | 🔴 **SIGUE MINTIENDO 53 PASES DESPUÉS.** Sólo si el cliente está bajo el umbral |
| [meta-llama/llama3](https://github.com/meta-llama/llama3) | **29.108** | **`NOASSERTION`** | — | 2025-01-26 | La plataforma **no sabe** clasificar la licencia de Llama |
| [meta-llama/llama-models](https://github.com/meta-llama/llama-models) | 7.744 | **`NOASSERTION`** | `models/llama3_1/LICENSE` = **`LLAMA 3.1 COMMUNITY LICENSE AGREEMENT` (7.680 B / 1.232 palabras)**, presente en el repo | 2026-02-11 | 🔴 **El fichero SÍ está y aun así el campo dice `NOASSERTION`** |
| [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3) | **27.823** | 🔴 **`NONE`** | Sin fichero de licencia en la raíz del repo de código | 2026-01-09 | ⚠️ **El campo INFRA-declara**: los pesos de Qwen3 en el *hub* van bajo Apache-2.0, el repo de código no dice nada |
| [google-deepmind/gemma](https://github.com/google-deepmind/gemma) | 5.950 | **`Apache-2.0`** | `LICENSE` = **Apache-2.0 íntegra (11.358 B / 1.608 palabras)** — **y los términos de los PESOS no están en el repo** | **2026-12-19** | ⚠️ El código es Apache-2.0 de verdad; **la política de uso prohibido de Gemma vive fuera** |
| [mistralai/mistral-inference](https://github.com/mistralai/mistral-inference) | 10.821 | **`Apache-2.0`** | Código de inferencia Apache-2.0 | 2026-06-16 | ✅ **El código sí.** Cada peso de Mistral lleva su propia licencia, y varias no son abiertas |
| [pfnet/plamo-translate-cli](https://github.com/pfnet/plamo-translate-cli) | 368 | **`Apache-2.0`** | Apache-2.0 íntegra en el código; **pesos bajo *PLaMo Community License*** (medido en pases anteriores) | 2026-11-30 | ⚠️ **APAC.** Mismo patrón que DeepSeek y `marker` |
| [allenai/OLMo](https://github.com/allenai/OLMo) | **6.780** | ✅ **`Apache-2.0`** | Apache-2.0 | 2025-11-24 | 🥇 **Familia VALIDADA por la OSI en fase de validación de la OSAID.** Parado desde 2025-11-24 |
| [EleutherAI/pythia](https://github.com/EleutherAI/pythia) | 3.033 | ✅ **`Apache-2.0`** | Apache-2.0 | 2025-11-15 | 🥇 **La otra familia validada por la OSI.** También parada |

**10 filas de pesos. Las dos últimas son las ÚNICAS de la tabla que un abogado puede aprobar sin
leer un segundo fichero — y las dos llevan más de un año paradas.**

### El sustrato que LEE esas licencias

| Repo | ★ | Licencia | `pushed_at` | Para qué sirve en un encargo |
|---|---|---|---|---|
| [aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit) | 2.703 | `NOASSERTION` (Apache-2.0 en `apache-2.0.LICENSE`, **11.357 B / 1.608 palabras**) | **2026-12-16** | El escáner con el mejor corpus de detección. **Es el que SÍ lee ficheros que no se llaman `LICENSE`** |
| [fossology/fossology](https://github.com/fossology/fossology) | 1.069 | **GPL-2.0** | **2026-12-18** | Flujo de cumplimiento con revisión humana. **Copyleft** |
| [licensee/licensee](https://github.com/licensee/licensee) | 922 | MIT | **2026-12-14** | **Reproducir EXACTAMENTE lo que GitHub va a decir** — útil para predecir cómo verá al cliente un comprador |

🔑 **LA ASIMETRÍA QUE DECIDE EL ENCARGO, Y ESTÁ MEDIDA EN PALABRAS:** bajo **mi** normalizador
**Apache-2.0 ES CONSTANTE (1.608 palabras en dos ficheros distintos, de 11.357 B y 11.358 B)** y
**MIT NO LO ES (169 · 170 · 174 en tres ficheros)**. 🔴 **La pasada 80 de `travel` midió lo
CONTRARIO** —MIT constante en 165, Apache con seis valores— ⇒ 📌 **confirma `80-L4` en su forma
FUERTE: no es sólo que la constante pertenezca al par (licencia, normalizador); es que CUÁL de las
dos licencias parece constante SE INVIERTE al cambiar de normalizador.** La diferencia está
localizada y se dice: **mi normalizador no excluye la línea de copyright, y es ahí donde MIT varía**
(`Copyright (c) 2023 DeepSeek` frente a `Copyright 2024 The Model Openness Tool Authors`).

## Pase 62 (2026-12-19) — **el sustrato de la instrucción de agente: el «estándar» que gobierna 1.421.312 ficheros son 323 palabras SIN UNA SOLA palabra normativa, y su copyright es de UN fabricante**

**El sustrato de este plano no es una biblioteca: es un NOMBRE DE FICHERO.** Eso no es una metáfora,
es el resultado de abrir el repositorio canónico y buscar dentro.

| Pieza | Repo | ★ | Licencia | `archived` | `pushed_at` | Dueño | Papel en el sustrato |
|---|---|---|---|---|---|---|---|
| **La «especificación»** | [agentsmd/agents.md](https://github.com/agentsmd/agents.md) | 26.120 | MIT | `false` | 2026-09-10 | `Organization` | Repositorio canónico de `agents.md`. **Contiene un `README.md` de 323 palabras, un sitio Next.js y un `Technical_Charter.pdf` de 229.296 B. NO contiene fichero de especificación, ni esquema, ni documento de conformidad.** |
| El conversor | [dyoshikawa/rulesync](https://github.com/dyoshikawa/rulesync) | 1.744 | MIT | `false` | 2026-12-19 | `User` | La pieza que de verdad interopera: 15 formatos de fabricante. |
| La gramática | [sno-ai/mda](https://github.com/sno-ai/mda) | 618 | Apache-2.0 | `false` | 2026-05-26 | `Organization` | El único intento de superconjunto formal de Markdown para agentes. |
| El *linter* + LSP | [agent-sh/agnix](https://github.com/agent-sh/agnix) | 524 | Apache-2.0 | `false` | 2026-12-19 | `Organization` | 7 formatos validados; integración de editor. |
| El comprobador | [itsthecsguy/ratchet](https://github.com/itsthecsguy/ratchet) | 588 | MIT | `false` | 2026-12-19 | `User` | Barandillas → comprobaciones deterministas. |
| La colección de referencia | [ciembor/agent-rules-books](https://github.com/ciembor/agent-rules-books) | 3.527 | MIT | `false` | 2026-09-10 | `User` | Reglas/skills de `AGENTS.md` para Codex, Cursor y Claude Code. **La pieza más estrellada del plano después del propio estándar, y es una COLECCIÓN, no un programa.** |
| El esqueleto | [dustinlyons/nixos-config](https://github.com/dustinlyons/nixos-config) | 3.661 | BSD-3-Clause | `false` | 2026-12-19 | `User` | Plantilla NixOS/nix-darwin *agent-ready*. **Única BSD-3 del plano.** |
| La cabeza del `topic` | [deusyu/harness-engineering](https://github.com/deusyu/harness-engineering) | 6.364 | MIT | `false` | 2026-12-19 | `User` | **El repositorio nº 1 de `topic:agents-md` por estrellas, y su descripción está en chino.** Archivo de estudio de *harness engineering*. |

### 🔴 Lo que se encontró al ABRIR el repositorio canónico, y es el hallazgo del pase

Se clonó `agentsmd/agents.md` y se midió dentro. **No se infirió de un blog.**

| Medición | Resultado | Cómo se midió |
|---|---|---|
| Ficheros en la raíz | **16** | `ls -A` sobre el clon |
| ¿Fichero de especificación? | **NINGUNO** | `find -iname '*spec*' -o -iname '*schema*' -o -iname '*conform*'` ⇒ **vacío** |
| Palabras del `README.md` | **323** | `wc -w` |
| Palabras del `AGENTS.md` del propio repo | **289** | `wc -w` |
| `MUST` en el README | **0** | `grep -cw MUST` |
| `SHALL` / `REQUIRED` / `MUST NOT` | **0 / 0 / 0** | `grep -cw` |
| `SHOULD` / `RECOMMENDED` / `OPTIONAL` | **0 / 0 / 0** | `grep -cw` |
| Titular del copyright | 🔴 **`Copyright (c) 2025 OpenAI`** | `head -3 LICENSE` |
| Gobernanza | **Linux Foundation / Agentic AI Foundation**, vía `LF Projects` | `components/AboutSection.tsx` y `components/Footer.tsx` del propio repo |

🥇 **El censo RFC 2119 completo da CERO sobre las siete palabras clave.** Un documento que no dice
`MUST` ni `SHOULD` ni una sola vez **no es una especificación: es una convención de nombre de
fichero.** Y aun así gobierna **1.421.312 ficheros** (`filename:AGENTS.md` en `search/code`,
2026-12-19).

⚠️ **La asimetría de gobernanza, dicha con sus dos piezas:** el proyecto está **donado a una
fundación neutral** (Linux Foundation / Agentic AI Foundation, con *Technical Charter* firmado)
**y a la vez el fichero `LICENSE` sigue diciendo `Copyright (c) 2025 OpenAI`.** Las dos cosas son
compatibles y las dos son ciertas; **para un encargo lo que importa es que la concesión es MIT, y
eso no lo cambia quién sea el titular.**

### Censo de licencia del plano — **pagado con el instrumento que SÍ discrimina (obligación 67)**

🔴 **Primero el defecto, porque sin él las cifras de abajo serían inventadas.** El instrumento
obvio —`gh api repos/{owner}/{repo}/contents/{nombre} --jq '.name'`— **fabricó un censo
completo y falso**: para repositorios fuera del ámbito de la sesión devuelve el **cuerpo de
rechazo** con `exit 0`, y en bash `[ -n "$cuerpo" ]` es **verdadero** ⇒ informó que **los 11
nombres de licencia existían en los 4 repositorios probados**, incluyendo `LICENSE` *y* `LICENCE`
*y* `UNLICENSE` a la vez. **Falla en dirección PERMISIVA: publicaría «tiene licencia» sobre
repositorios que no la tienen.** Ver §460.

**El instrumento que discrimina es `git clone --depth 1` + listar la raíz.** Resultado real:

| Repo | ★ | Campo de la plataforma | Fichero de licencia EN EL CLON |
|---|---|---|---|
| `agentsmd/agents.md` | 26.120 | `MIT` | **`LICENSE`** ✅ |
| `Ischca/awesome-agents-md` | 97 | 🔴 `NOASSERTION` | **`LICENSE`** ✅ — *y resulta ser **CC0 1.0**, ver §461* |
| `gakeez/agents_md_collection` | 177 | `NONE` | **NINGUNO** |
| `Austin1serb/agents-md` | 174 | `NONE` | **NINGUNO** |
| `SteinsHead/agents-md` | 133 | `NONE` | **NINGUNO** |
| `Da1sypetals/AGENTS.md` | 120 | `NONE` | **NINGUNO** |
| `lordon1a/agents.md` | 94 | `NONE` | **NINGUNO** |
| `golbin/AGENTS.md` | 82 | `NONE` | **NINGUNO** |

**Nombres probados, en inglés y grafía ASCII, insensible a la caja (obligación 60):**
`LICENSE` · `LICENSE.md` · `LICENSE.txt` · `LICENCE` · `LICENCE.md` · `COPYING` · `COPYING.txt` ·
`UNLICENSE` · `LICENSE-MIT` · `LICENSE-APACHE` · `license` · `license.md`
⇒ en código: `licen[cs]e* | copying* | unlicense*`.

📌 **6 de 8 del censo de CONTENIDO no tienen fichero de licencia (75 %)**, mientras que **9 de 9 de
la capa de HERRAMIENTA sí la tienen y todas son permisivas.** ⇒ **La patología de licencia de este
plano está en las COLECCIONES, no en los programas.** Para Globant eso es una buena noticia con
filo: **se puede construir sobre las herramientas, y NO se puede reutilizar el contenido de las
colecciones** — que es justo lo que un consultor tendería a copiar en una plantilla de cliente.

## Pase 63 (2026-12-23) — **el sustrato de la densidad normativa: 8 documentos canónicos medidos palabra por palabra, y DOS de los ocho tienen un `LICENSE` QUE NO ES UNA LICENCIA**

> **Qué es este censo:** los documentos canónicos de ocho planos que esta KB ya midió, con su
> **densidad normativa contada en código** (`grep -ow 'MUST'`, mayúsculas, palabra completa — sin
> `-i`, para no contar `must` en prosa) frente a la **adopción de su artefacto**
> (`search/code`, `filename:`, pre-registrada en el sobre). **Los dos textos RFC se tomaron de DOS
> espejos independientes de GitHub y se comprobó que son BYTE-IDÉNTICOS** (`rfc-editor.org`,
> `ietf.org` y `datatracker.ietf.org` están **bloqueados por la política de red de esta sesión**,
> así que no hay fuente primaria directa y se dice).

| Documento canónico | Repo | ★ | Licencia **leída del fichero** | `MUST` | Palabras | Artefacto | Adopción (`filename:`) |
|---|---|---|---|---|---|---|---|
| MCP, revisión `2026-07-28` | https://github.com/modelcontextprotocol/modelcontextprotocol | 9988 | 🔴 **NO ES UNA CONCESIÓN** — aviso de transición (ver abajo) | **437** | 75.206 | `mcp.json` + `.mcp.json` | 287.744 + 109.312 |
| RFC 9116 (`security.txt`) | https://github.com/securitytxt/security-txt | 1892 | 🔴 **NO ES UNA CONCESIÓN** — 270 B por referencia (ver abajo) | **41** | 5.639 | `security.txt` | 37.632 |
| RFC 9309 (`robots.txt`) | https://github.com/google/robotstxt | 3482 | Apache-2.0 | **23** | 2.964 | `robots.txt` | 1.095.680 |
| EditorConfig specification | https://github.com/editorconfig/specification | 101 | BSD-2-Clause | **2** | 2.747 | `.editorconfig` | 2.699.264 |
| Citation File Format (guía de esquema) | https://github.com/citation-file-format/citation-file-format | 571 | CC-BY-4.0 | **0** | 10.487 | `CITATION.cff` | 135.680 |
| CodeMeta | https://github.com/codemeta/codemeta | 357 | Apache-2.0 | **0** | 790 | `codemeta.json` | 5.048 |
| llms.txt | https://github.com/AnswerDotAI/llms-txt | 2749 | Apache-2.0 | **0** | 1.896 | `llms.txt` | 238.592 |
| AGENTS.md | https://github.com/agentsmd/agents.md | 26183 | **MIT** | **0** | **323** | `AGENTS.md` | **1.460.224** |

**Las 8 filas existen por `ls-remote` Y están confirmadas por `search/repositories`** (los dos
canales, por la razón de `63-R1`). **Controles negativos muertos 4/4:** `agentsmd/agents-md`,
`google/robots-txt`, `citation-file-format/cff-convert`, `editorconfig/spec`.

### 🔴 Los dos `LICENSE` que no conceden nada — y los dos `NOASSERTION` de la API son CORRECTOS

**1. `modelcontextprotocol` — UN FICHERO, TRES LICENCIAS, Y LA DEL FICHERO CONCRETO NO ESTÁ EN EL
ÁRBOL.** Su `LICENSE` (12.227 B) es un **aviso de transición**, no una concesión. Literal: el
proyecto pasa de MIT a Apache-2.0; el código y las **especificaciones** nuevas son Apache-2.0; la
**documentación que no sea especificación** es CC-BY-4.0; y **las aportaciones cuyos autores no han
dado permiso de relicencia SIGUEN SIENDO MIT**. ⇒ **La licencia de una frase `MUST` concreta del
spec depende de QUIÉN la escribió y de si ha consentido — dato que NO está en el repositorio.**
Su `package.json` dice `"license": "SEE LICENSE IN LICENSE"`, que es **por qué** la API reporta
`NOASSERTION`. **La API acierta.** Para Globant: **este spec no se puede vendorizar bajo una sola
licencia**, y ningún escáner lo dirá.

**2. `securitytxt/security-txt` — 270 BYTES QUE NO CONCEDEN NADA, Y SUS TÉRMINOS SON ILEGIBLES DESDE
AQUÍ.** El fichero entero remite a los términos IPR del IETF en **tres URLs**. Anclado por palabra:
`Permission is hereby granted` **0**, `Apache License` **0**, `redistribut*` **0**,
`Creative Commons` **0**, `WITHOUT WARRANTY` **0**. 🔴 **Y dos de esas tres URLs están en
`rfc-editor.org` y `trustee.ietf.org`, que esta sesión NO puede abrir** ⇒ el texto operativo no es
sólo externo, es **inalcanzable desde el entorno que tiene que cumplirlo**. Es la **quinta especie de
licencia** que `retail` nombró en su pase 63 (instrumento vinculante que no es licencia),
**REPRODUCIDA AQUÍ EN UNA SEGUNDA INDUSTRIA Y SOBRE UN RFC.**

📌 **El número que importa: un chequeo de «¿existe `LICENSE`?» da 8/8 LIMPIO. Las concesiones
realmente usables son 6/8 = 75 %.** Presencia del fichero: 100 %. Concesión utilizable: 75 %.
**El 25 % de diferencia es invisible a cualquier auditoría que cuente ficheros.**

---

## Pase 64 (2026-12-23) — el plano de la **IDENTIDAD Y VIGENCIA DE UNA RUTA**: 6 filas nuevas, y la herramienta que faltaba NO EXISTE

> **Por qué este plano y no otro.** La nominación de §472 obligaba a re-auditar los 1.707 slugs ya
> publicados. Al hacerlo quedó claro que esta KB —y cualquier KB de ingeniería— depende de un
> artefacto que **nunca había censado: la herramienta que comprueba que una URL publicada sigue
> siendo la casa del proyecto.** Se censó, y el resultado es un cero con cola.

| Repo | Licencia (leída del FICHERO, con su RUTA) | ★ | `pushed_at` | Para qué sirve en este plano |
|---|---|---|---|---|
| [lycheeverse/lychee](https://github.com/lycheeverse/lychee) | **Apache-2.0** — `master/LICENSE-APACHE`, **10.842 B** | 4.237 | 2026-12-21 | Verificador de enlaces rápido en Rust. **El más capaz del censo**; acepta Markdown, HTML y texto |
| [raviqqe/muffet](https://github.com/raviqqe/muffet) | **MIT** — `main/LICENSE`, 1.063 B | 2.618 | 2026-12-23 | Rastreador de enlaces rotos paralelo, un binario Go. Bueno para CI |
| [tcort/markdown-link-check](https://github.com/tcort/markdown-link-check) | **ISC** — `master/LICENSE.md`, **753 B**, **sin línea de título** | 722 | 2026-10-22 | Comprueba enlaces **dentro de Markdown**, que es el formato de esta KB |
| [filiph/linkcheck](https://github.com/filiph/linkcheck) | **MIT** — `master/LICENSE`, 1.068 B | 468 | 2026-02-16 | Verificador de sitios en Dart. **El único del censo cuyo `pushed_at` tiene 10 meses** |
| [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen) | **Apache-2.0** — `master/LICENSE`, **11.357 B** | 1.165 | 2026-12-23 | Generador de SBOM multi-lenguaje. **Casa actual de `CycloneDX/cdxgen`** |
| [digital-credential-frameworks/askar](https://github.com/digital-credential-frameworks/askar) | **Apache-2.0** — `main/LICENSE`, **10.776 B** | 89 | 2026-12-18 | Almacén cifrado de secretos de credenciales. **Casa actual de `openwallet-foundation/askar`** |

⚠️ **UNA PIEZA DEL CENSO QUE NO SE PUBLICA COMO FILA USABLE:** `thp/urlwatch` (3.153★) — su fichero
es `master/COPYING` (1.408 B) y **empieza por `Copyright (c) 2008-2026 … All rights reserved`, sin
nombre de licencia en la primera línea**; la API dice `NOASSERTION`. **Vivo y popular, pero la
concesión no se leyó con certeza ⇒ no se promete.** (Mismo criterio que aplicó el pase 12 con
`editorconfig-checker.python`.)

### 🔬 La huella de Apache-2.0 tiene COLA, no cuatro valores — y el nombre del fichero lo decide

`travel` (pase 82) midió **cuatro** pesos distintos de Apache-2.0 (11.358 · 11.357 · 11.340 · 10.769)
y propuso un tercer eje («si el apéndice se ejecutó»). **Este pase añade dos valores más, de una
industria distinta:**

| Fichero | Ruta | Bytes | Nota |
|---|---|---|---|
| `cdxgen/cdxgen` | `master/LICENSE` | **11.357** | **reproduce el canónico de `travel` al byte** |
| `digital-credential-frameworks/askar` | `main/LICENSE` | **10.776** | **a 7 B** del 10.769 de `eudi-dev` |
| `lycheeverse/lychee` | **`master/LICENSE-APACHE`** | **10.842** | 🔴 **no existe `LICENSE` a secas: `LICENSE` da 404** |

🥇 **Lo que esto cambia: la huella de Apache-2.0 no es un conjunto de cuatro valores, es una
DISTRIBUCIÓN CON COLA**, y dos ficheros que difieren en **7 B** conceden exactamente lo mismo.
⇒ **El peso no es un identificador de licencia.** Sirve para detectar *modificación*, nunca para
decidir *qué licencia es*.

🔑 **Y `lychee` re-confirma la nota de método del pase 9 fuera de muestra: hay que RESOLVER EL NOMBRE
DEL FICHERO ANTES de leerlo.** Un auditor que pruebe sólo `LICENSE` concluye «sin licencia» sobre un
repo de 4.237★ **que es Apache-2.0 perfectamente concedido**. **Presencia de `LICENSE` ≠ concesión;
ausencia de `LICENSE` ≠ ausencia de concesión.** Esto completa por el otro extremo el `75 %` que
midió el pase 63 (presencia 100 %, concesión utilizable 75 %).

### 🥇 EL CERO QUE ORDENA ESTE PLANO

| Sonda (`search/repositories`) | `total_count` | Cabeza |
|---|---|---|
| **`stale github url checker`** | 🔴 **0** | — |
| `link rot checker` | **12** | `Protocol-zero-0/link-rot-scanner`, **2★** |
| `canonical repository url` | **11** | `alferov/get-github-url`, **3★** |
| `repository transferred redirect` | **5** | `ellenhamaker/RI-CLPM`, 13★ (**ruido: es estadística**) |
| `repo moved notice` | **17** | `nolanlawson/pouchdb-find`, 431★ (**ruido: es una BD**) |
| `ls-remote` | **122** | `npm/npm-remote-ls`, 91★ |

**Hay verificadores de ENLACES (miles de estrellas) y no hay ni uno de IDENTIDAD DE REPOSITORIO.**
La diferencia no es cosmética: `lychee` y `muffet` preguntan *¿responde esta URL?*, y **las cuatro
transferencias de este pase responden 200 en ambos canales HTTP**. Un verificador de enlaces las
habría dado **todas por buenas**. ⇒ La pregunta *¿sigue siendo esta ruta la casa del proyecto?*
**no tiene herramienta**, y su respuesta requiere **comparar HEADs entre dos rutas**, que es
justo lo que ningún link-checker hace.

📌 **Consecuencia para Globant, cuantificada sobre esta KB:** 5 discordantes en una muestra de 200
⇒ **~2,5 %**, que escalado a los 1.696 slugs vivos son **≈ 42 rutas rancias publicadas**. En el
repositorio de un cliente con 400 repos y un `AGENTS.md` por repo, **ese 2,5 % es IP de verificación,
no una tarea de limpieza.** Receta ejecutable: **`Receta 148`**.


## Pase 65 (2026-12-24) — **el sustrato de la ceguera de índice: 6 filas nuevas, y 77 rutas ARCHIVADAS que esta KB publica como si fueran de partida, encabezadas por un framework de 62.042★**

### Altas fundacionales — concesión leída del fichero por el canal `git`, no del badge

| Repo | ★ | Concesión (bytes leídos) | `pushed_at` | Papel |
|---|---|---|---|---|
| [`openclaw/openclaw`](https://github.com/openclaw/openclaw) | 396.699 | **MIT** 1.076 B → **1.020** | 2026-12-24 | Asistente agéntico de propósito general |
| [`deepseek-ai/deepseek-harness`](https://github.com/deepseek-ai/deepseek-harness) | 299.597 | **MIT** 1.065 B → **1.020** | 2026-12-23 | Harness de ejecución de agentes |
| [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | 96.249 | **MIT** 1.096 B → **1.028** ⚠ | 2026-12-24 | Agente de ingeniería de software |
| [`bytedance/deer-flow`](https://github.com/bytedance/deer-flow) | 86.753 | **MIT** 1.134 B → **1.020** | 2026-12-24 | Orquestación de investigación multi-agente |
| [`bojieli/ai-agent-book`](https://github.com/bojieli/ai-agent-book) | 62.062 | **Apache-2.0** 11.338 B → **10.056** | 2026-12-16 | Currículo ejecutable de agentes |
| [`perplexityai/bumblebee`](https://github.com/perplexityai/bumblebee) | 5.215 | **Apache-2.0** 11.357 B → **10.056** | 2026-12-22 | Escáner de suministro para servidores MCP |

⚠ `OpenHands/OpenHands` es el **único** de los cinco MIT que no casa con el ancla: **+8 B por cuatro
comillas curvas**. Se publica el fallo junto al acierto.

🥇 **DOS ANCLAS, no una.** El ancla **MIT** heredada del pase 39 (**1.020 B / `fe2a9817987f`**) se
reprodujo en 4 repos sin relación entre sí. Y nace el **ancla Apache-2.0: 10.056 B / `bc84cb6435e7`**,
reproducida en dos repos tan distintos como un libro de texto chino y el escáner de Perplexity.
**Ambas se obtuvieron corriendo `pase39_censo_instrument_gate.py` SIN PARCHEARLO.**

### 🔴 Las 77 rutas ARCHIVADAS que esta KB publica — **4,50 % del censo de 1.713**

`archived` es el tercer estado que el pase 64 nombró y no censó. Censado aquí **entero**. Las 12 de
más estrellas:

| Repo archivado | ★ | Concesión | último `push` |
|---|---|---|---|
| [`microsoft/autogen`](https://github.com/microsoft/autogen) | **62.042** | 🔴 **CC-BY-4.0** | 2026-11-12 |
| [`facebookresearch/fairseq`](https://github.com/facebookresearch/fairseq) | 32.198 | MIT | 2025-09-30 |
| [`meta-llama/llama3`](https://github.com/meta-llama/llama3) | 29.105 | 🔴 NOASSERTION | 2025-01-26 |
| [`vanna-ai/vanna`](https://github.com/vanna-ai/vanna) | 23.768 | MIT | 2026-02-02 |
| [`matrix-org/synapse`](https://github.com/matrix-org/synapse) | 12.085 | Apache-2.0 | 2024-04-26 |
| [`tensorzero/tensorzero`](https://github.com/tensorzero/tensorzero) | 11.704 | Apache-2.0 | 2026-06-11 |
| [`mistralai/mistral-inference`](https://github.com/mistralai/mistral-inference) | 10.826 | Apache-2.0 | 2026-06-16 |
| [`ROCm/legacy-rocm-build`](https://github.com/ROCm/legacy-rocm-build) | 6.796 | MIT | 2026-10-14 |
| [`microsoft/TaskWeaver`](https://github.com/microsoft/TaskWeaver) | 6.152 | MIT | 2026-03-23 |
| [`matrix-org/dendrite`](https://github.com/matrix-org/dendrite) | 5.604 | Apache-2.0 | 2024-11-25 |
| [`amundsen-io/amundsen`](https://github.com/amundsen-io/amundsen) | 4.778 | Apache-2.0 | 2026-09-10 |
| [`YosysHQ/picorv32`](https://github.com/YosysHQ/picorv32) | 4.397 | ISC | 2026-09-07 |

🥇 **`microsoft/autogen`, uno de los frameworks de agentes más citados del mundo, está ARCHIVADO y su
concesión es `CC-BY-4.0`** — una licencia de **documentación** sobre un repositorio de **código**, que
no concede patente ni permiso de obra derivada en los términos que un cliente espera de un
«Apache-2.0». **Dos trampas en la misma fila.**
**Mediana de estrellas de los 77 archivados: 216** ⇒ la cola es pequeña; **el daño está en la cabeza.**

### 🔴 La cota de concesión del censo entero
De los **1.679** slugs que el índice sí tiene: **Apache-2.0 547 · MIT 454 · NOASSERTION 243 · sin
fichero 143 · AGPL-3.0 64 · GPL-3.0 59 · BSD-3-Clause 45 · CC-BY-4.0 18.**
⇒ **386 de 1.679 = 23,0 % de lo que esta KB publica NO TIENE CONCESIÓN LEGIBLE** por el canal que la
plataforma expone. **No se afirma que no tengan licencia: se afirma que el campo no la da**, y el pase
63 ya midió dos casos de `LICENSE` que no es una licencia.

## Pase 66 (2026-12-24) — **el sustrato del alias: 6 repos fundacionales con nombre canónico verificado, y la tabla de corrección de las 10 rutas rancias que esta KB y el resto del mundo publicaban**

**Las seis filas pasaron la puerta `pase66_alias_canonico_gate.py` como `CANONICO`, con HEAD SHA registrado.**
Ninguna es un alias; ninguna está archivada.

| Repo (canónico) | ★ | Licencia | HEAD SHA | Para qué es el cimiento |
|---|---|---|---|---|
| [ollama/ollama](https://github.com/ollama/ollama) | 191.252 | **MIT** | `e26e8ad74e54` | Servir modelos locales con una API estable; el camino corto a un despliegue soberano |
| [huggingface/transformers](https://github.com/huggingface/transformers) | 170.190 | **Apache-2.0** | `c23aa74ff043` | La capa de modelos; Apache-2.0 con patente expresa, que es lo que un cliente corporativo pide |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | 140.479 | **MIT** | `0e0a8c2e4f41` | Inferencia en CPU/edge; la pieza cuando el dato no puede salir del país |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | 99.506 | **Apache-2.0** | `2ba22bad3798` | Servido de alto rendimiento; el estándar de facto para producción con GPU |
| [apache/airflow](https://github.com/apache/airflow) | 48.062 | **Apache-2.0** | `a9da6a0c2e9f` | Orquestación de datos sobre la que se cuelga todo lo agentic que deba ser auditable |
| [GovTechSG/oobee](https://github.com/GovTechSG/oobee) | 175 | **MIT** | `17f2f0a0bc86` | Accesibilidad automatizada publicada por un organismo PÚBLICO de APAC; raro y reutilizable |

**Son 6 filas reales y se dice que son 6.**

### 🥇 Tabla de corrección de rutas — **lo que esta KB publicaba y dónde vive de verdad**

**Producida en UNA ejecución de `pase66_alias_canonico_gate.py` sobre 10 rutas. La prueba de identidad es el
MISMO HEAD SHA en las dos rutas, no el parecido del nombre.**

| Ruta publicada (RANCIA) | Clase | Nombre canónico hoy | ★ del destino | Licencia del destino |
|---|---|---|---|---|
| `facebook/react` | **ALIAS** | [react/react](https://github.com/react/react) | 251.514 | MIT (`LICENSE` 1.088 B) |
| `All-Hands-AI/OpenHands` | **ALIAS** | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96.256 | MIT |
| `block/goose` | **ALIAS** | [aaif-goose/goose](https://github.com/aaif-goose/goose) | 58.161 | Apache-2.0 |
| `great-expectations/great_expectations` | **ALIAS** | [fivetran/great_expectations](https://github.com/fivetran/great_expectations) | 12.008 | — |
| `SciPhi-AI/R2R` | **ALIAS** | [ehl-markets/R2R](https://github.com/ehl-markets/R2R) | 8.152 | — |
| `intel/cve-bin-tool` | **ALIAS** | [ossf/cve-bin-tool](https://github.com/ossf/cve-bin-tool) | 1.834 | GPL-3.0 |
| `horilla-opensource/horilla` | **ALIAS** | [horilla/horilla-hr](https://github.com/horilla/horilla-hr) | 1.577 | — |
| `dbt-labs/dbt-core` | **`VIVO_SIN_RESOLVER`** | **`dbt-labs/dbt` (14.343★), resuelto A MANO por SHA `93b0767d112d`** | 14.343 | — |
| `mistralai/mistral-inference` | CANÓNICO | se confirma la ruta; **sigue archivado** (pase 65) | — | — |
| `matrix-org/synapse` | CANÓNICO | se confirma la ruta; **sigue archivado** desde 2024-04-26 | 12.085 | Apache-2.0 |

🔴 **El fallo de la fila 8 es del INSTRUMENTO y se declara en vez de parchearse.** La puerta busca candidatos
por **el último segmento del nombre** (`dbt-core`), y el renombrado **cambió el nombre además del dueño**
(`dbt-core` → `dbt`), así que ningún candidato casaba. **La puerta devolvió `VIVO_SIN_RESOLVER`, que es
exactamente lo que debe devolver cuando no sabe: no adivinó.** El destino se halló comparando SHA a mano.
⇒ **`G66-3`: la puerta SUBESTIMA los alias, y el sesgo tiene una forma conocida — sólo ve los renombrados que
conservan el nombre del repo.**

⚠️ **Y lo que NO se afirma:** esta tabla cubre **10 de las 33 rutas** que el pase 65 declaró ciegas. **De las
23 restantes no se afirma nada** — ni muerte, ni alias, ni vigencia. Es `G66-5`.
