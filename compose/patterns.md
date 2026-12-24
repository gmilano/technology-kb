---
industry: technology
region: Global
updated: 2026-12-24
---

# 🧩 Patrones de composición — Technology

> Recetas concretas: repos nombrados, licencias verificadas, cómo se conectan y qué NO prometer.
> Todas las piezas citadas se midieron el **2026-11-23** (ver `agents/top.md` y
> `repos/foundations.md`). **14 recetas.**
>
> **Pase 8 — las recetas 12, 13 y 14**, sobre el plano de **contexto** (cómo entra el material del
> cliente), que es el que esta KB nunca había medido. La **12** es la receta base del plano y
> conviene correrla **antes** de cualquier receta de agente: en la mayoría de los casos no está
> roto el agente, está roto lo que lee. La **13** construye lo que **no existe** —el agente que
> decide qué re-parsear— y es el lugar natural de IP propia. La **14** es de LATAM, dura 1–2
> semanas y evita el error más caro y menos visible de la región.

## Patrón base del vertical

```
Catálogo (Backstage, Apache-2.0)
   └── el grafo de "quién es dueño de qué" ← SE EMPIEZA ACÁ, no por el agente
         │
Adaptador MCP tipado  ← el trabajo real del engagement; acá queda la IP
         │
Harness (opencode / OpenHands / goose)  ·  Neutralidad: LiteLLM + magpie
         │
Workflow durable (Temporal, MIT)  ← lo que vuelve el agente un proceso auditable
         │
Evals + traces (MLflow / OpenLLMetry, Apache-2.0)
         │
Consola human-in-the-loop (Appsmith, Apache-2.0)  ← desde el día uno, no al final
```

**La regla que más se viola:** se empieza por el harness porque es lo visible. Sin el catálogo,
el agente no sabe a quién afecta lo que toca; sin Temporal, falla sin reintento; sin Appsmith,
no hay forma de que un humano revierta y por lo tanto no entra a producción.

---

## Receta 1 — Plataforma de ingeniería agentic

**Problema.** El cliente tiene cientos de repos y quiere agentes que trabajen sobre ellos sin
que nadie pueda decir después qué cambió ni por qué.

**Piezas.**
| Rol | Repo | Licencia |
|-----|------|----------|
| Catálogo y portal | [backstage/backstage](https://github.com/backstage/backstage) | Apache-2.0 |
| Forge self-hosted | [go-gitea/gitea](https://github.com/go-gitea/gitea) | MIT |
| Agente de ingeniería | [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) | MIT |
| Contexto de repo | [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph) | MIT |
| Neutralidad de modelo | [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT (+ carve-out `enterprise/`) |
| Durabilidad | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT |
| Consola de aprobación | [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 |

**Cómo se conecta.** El catálogo de Backstage se expone como MCP server con tools tipadas
(`get_service_owner`, `list_dependencies`) — ese adaptador no existe y es el entregable. OpenHands
consume esas tools y **nunca** consulta la base del catálogo directamente. `code-review-graph`
le da el mapa del repo para que lea sólo lo relevante (reduce costo de contexto, que por la
tendencia 1 es ahora un KPI). Cada tarea del agente es un workflow de Temporal, así que un
fallo a mitad de camino reintenta en vez de dejar basura. Todo PR aterriza en Gitea y toda
aprobación pasa por Appsmith.

**Plazo realista.** 8–10 semanas. El adaptador MCP de Backstage es ~40% del esfuerzo.

---

## Receta 2 — Pentesting continuo

**Problema.** Security review es un cuello de botella trimestral y manual.

**Piezas.** [usestrix/strix](https://github.com/usestrix/strix) (Apache-2.0, 76851★) como motor
agentic de pentest + [temporalio/temporal](https://github.com/temporalio/temporal) (MIT) para
agendar y reintentar + [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith)
(Apache-2.0) como cola de triage + [grafana/grafana](https://github.com/grafana/grafana)
(AGPL-3.0, **desplegado aparte, no incorporado**) para la tendencia de hallazgos.

**Cómo se conecta.** Temporal dispara Strix por servicio del catálogo de Backstage (reutiliza
la Receta 1). Los hallazgos entran a una cola de triage en Appsmith donde un analista confirma
o descarta — **esto no es opcional**: un agente de seguridad sin triage humano genera ruido que
destruye la confianza en la herramienta. Grafana muestra la tendencia, no los hallazgos
individuales.

**Advertencia.** Strix creció de 46.6k a 76.8k★ en 3.5 meses; es una categoría joven. Pedir
autorización de pentest por escrito antes de apuntarlo a cualquier cosa.

**Plazo realista.** 6–8 semanas.

---

## Receta 3 — Modernización de legacy en paralelo

**Problema.** 300 repos que hay que migrar de una versión de framework a otra.

**Piezas.** [anomalyco/opencode](https://github.com/anomalyco/opencode) (MIT) o
[SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) (MIT) como ejecutor +
[langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) (MIT) para el fan-out y los
checkpoints + [obra/superpowers](https://github.com/obra/superpowers) (MIT) como metodología +
[microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer) (MIT) para el techo
de costo + [go-gitea/gitea](https://github.com/go-gitea/gitea) (MIT).

**Cómo se conecta.** LangGraph abre un nodo por repo con checkpoint, así que un repo que falla
no cae la corrida. Las skills de `superpowers` codifican **la convención de migración de este
cliente** — ese es el artefacto reutilizable, no el agente. TokenEconomizer pone el techo de
gasto por repo: sin él, una corrida de 300 repos es un cheque en blanco. Cada repo produce un
PR separado en Gitea; **ningún merge es automático.**

**Plazo realista.** 4 semanas de setup, después ~1 semana por lote de 50 repos.

---

## Receta 4 — Stack soberano (la receta de EMEA)

**Problema.** Cliente europeo que no puede mandar código ni datos a una API estadounidense, y
necesita el expediente de cumplimiento, no sólo el despliegue.

**Piezas — todas Apache-2.0 o MIT, deliberadamente.**
| Rol | Repo | Licencia |
|-----|------|----------|
| Inferencia local | [ollama/ollama](https://github.com/ollama/ollama) | MIT |
| Serving de producción | [vllm-project/vllm](https://github.com/vllm-project/vllm) | Apache-2.0 |
| Vectores | [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 |
| Ruteo de modelo | [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT (+ carve-out) |
| Salida tipada | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | MIT |
| Durabilidad | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT |
| Evidencia y evals | [mlflow/mlflow](https://github.com/mlflow/mlflow) | Apache-2.0 |

**Cómo se conecta.** Ollama para desarrollo, vLLM para producción, ambos con pesos abiertos
(Qwen/DeepSeek/GLM/Mistral) dentro del perímetro del cliente. LiteLLM es el único punto que
habla con el exterior, **y se puede apagar**: eso es lo que se demuestra en la auditoría.
pydantic-ai garantiza que la salida valide contra schema, lo que convierte "el agente dijo algo"
en "el agente produjo un registro verificable". **MLflow es la pieza de cumplimiento, no de
ingeniería**: cada corrida queda registrada con entrada, salida y versión de modelo, que es
exactamente lo que la AI Office puede pedir.

**Por qué esta receta y no "adoptar un repo soberano".** La consulta
`sovereign AI europe stars:>=100` devuelve **cero repositorios**. No hay nada que adoptar; hay
una arquitectura que ensamblar y documentar.

**Decir esto en la propuesta:** la infraestructura soberana cuesta más que la hiperescalar, y
la fecha de cumplimiento pleno de alto riesgo **está en disputa entre fuentes** (2026-08 vs
2027-12). Verificar el texto oficial antes de comprometer un cronograma.

**Plazo realista.** 10–12 semanas, de las cuales ~3 son expediente y evidencia.

---

## Receta 5 — De piloto a producción (la receta de LATAM)

**Problema.** El cliente ya usa herramientas de IA y no ve retorno. Es el caso del **80% de las
empresas de LAC que usan IA mientras sólo 6% reporta impacto significativo** (BID, julio 2026).

**Piezas.** [BerriAI/litellm](https://github.com/BerriAI/litellm) (MIT) para cortar costo por
ruteo a open-weights + [mem0ai/mem0](https://github.com/mem0ai/mem0) (Apache-2.0) para que el
agente no empiece de cero + [temporalio/temporal](https://github.com/temporalio/temporal) (MIT)
+ [confident-ai/deepeval](https://github.com/confident-ai/deepeval) (Apache-2.0) para tener
tests + [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) (Apache-2.0) +
[grafana/grafana](https://github.com/grafana/grafana) (AGPL-3.0, desplegado aparte).

**Cómo se conecta.** El orden importa y es contraintuitivo: **primero DeepEval**. Antes de
mejorar nada, se escriben evals sobre el piloto existente para tener una línea de base
numérica — sin eso, "mejoró" es una opinión y el proyecto muere en la siguiente revisión de
presupuesto. Después LiteLLM para bajar el costo ruteando a pesos abiertos (que, por la
tendencia 7, ya son el default local). Después Temporal para que deje de fallar en silencio.
Appsmith y Grafana son para que el patrocinador **vea** el retorno, que es la mitad del problema.

**Las cuatro barreras que el BID nombró** —inversión, talento, infraestructura, gobernanza—
son las cuatro cosas que una software factory provee. Ninguna es un problema de modelo.

**Plazo realista.** 6–8 semanas. El entregable que vende el siguiente proyecto es el dashboard
de evals, no el agente.

---

## Receta 6 — Cumplimiento multi-jurisdiccional (la receta de APAC y North America)

**Problema.** Un despliegue regional cruza varios regímenes a la vez: en APAC, Corea
(estatuto, 2026-01-22), Vietnam (estatuto, 2026-03-01), Singapur (framework agentic),
Australia (voluntario) y China (etiquetado de contenido). En North America, un régimen por
estado, sin piso federal.

**Piezas.** [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) (MIT) con
**nodos de política** + [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) (MIT)
para contratos de salida por jurisdicción + [mlflow/mlflow](https://github.com/mlflow/mlflow)
(Apache-2.0) como registro auditable + [traceloop/openllmetry](https://github.com/traceloop/openllmetry)
(Apache-2.0) si el cliente ya tiene OpenTelemetry.

**Cómo se conecta.** La jurisdicción es un parámetro del grafo, no un fork del código. Cada
nodo de política es una guarda declarativa (etiquetado obligatorio para China, registro de
cadena de delegación para Singapur, divulgación para Connecticut) y pydantic-ai fuerza que la
salida cumpla el contrato de **esa** jurisdicción. MLflow guarda la evidencia por corrida.

⭐ **Leer primero el Model AI Governance Framework for Agentic AI de Singapur (enero 2026).**
Cubre cadenas de delegación y coordinación multiagente, y es el documento regulatorio más
directamente aplicable al trabajo con agentes que existe en cualquier región. **Es el mejor
andamio disponible para esta receta incluso en engagements que no toquen APAC.**

**Plazo realista.** 12–14 semanas. Es el patrón más caro y el de mayor barrera de entrada para
la competencia.

---

## Receta 7 — Jaula de agentes: aislar, autorizar, auditar *(nueva, pase 6)*

**Para quién.** Cualquier cliente cuyo bloqueo declarado sea "no podemos poner esto en producción
porque no sabemos qué puede hacer". Es la receta que ataca la barrera #1 medida del vertical
—gobernanza, no capacidad— y la que responde la primera pregunta de compras y legales.

**Las piezas, todas verificadas el 2026-11-23 y todas Apache-2.0 salvo donde se indica.**

| Capa | Pieza | Licencia | Qué resuelve exactamente |
|------|-------|----------|--------------------------|
| Ejecución | [perplexityai/SPACE](https://github.com/perplexityai/SPACE) **o** [e2b-dev/E2B](https://github.com/e2b-dev/E2B) | Apache-2.0 | El código que el agente escribió corre en **microVM Firecracker** (SPACE, aislamiento de hipervisor) o en sandbox con SDK maduro (E2B). **SPACE cuando el cliente pregunta "¿y si escapa del contenedor?"; E2B cuando la prioridad es velocidad de integración.** |
| Entorno por agente | [dagger/container-use](https://github.com/dagger/container-use) | Apache-2.0 | Cada agente, su contenedor y su rama. Dos agentes no se pisan. |
| Plano de herramientas | [stacklok/toolhive](https://github.com/stacklok/toolhive) | Apache-2.0 | **Cada MCP server en contenedor aislado, política de acceso por request, secretos cifrados, aislamiento de red, y arranque con permisos mínimos sin credenciales locales.** Es la pieza que convierte "instalamos 30 MCP servers" en "operamos 30 MCP servers". |
| Auditoría del plano MCP | [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) **+** [invariantlabs-ai/mcp-scan](https://github.com/invariantlabs-ai/mcp-scan) | Apache-2.0 | **Los dos, no uno.** El de Cisco mira el server (estático); el de Invariant mira el cliente y el **drift de configuración**. La auditoría pública de 2026 concluye que ninguno solo alcanza. |
| Política | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) + [permitio/opal](https://github.com/permitio/opal) | Apache-2.0 | La decisión "puede / no puede" vive **fuera** del agente, en Rego, y se actualiza sin redeploy. Si la regla está en el prompt no es auditable. |
| Autorización verificable | [cedar-policy/cedar](https://github.com/cedar-policy/cedar) | Apache-2.0 | Cuando hay que **demostrar** que una política no puede permitir algo: análisis estático, verificado formalmente. Reemplaza a OPA solo si ese requisito existe. |
| Identidad | [thunder-id/thunderid](https://github.com/thunder-id/thunderid) | Apache-2.0 (LF Decentralized Trust) | Agente como identidad de primera clase **con autoridad delegada**. **Declarar su madurez: 621★.** Se adopta sabiendo que es temprano, o se deja el hueco explícito en la arquitectura. |
| Secretos | [openbao/openbao](https://github.com/openbao/openbao) | **MPL-2.0** | El agente nunca ve una credencial de larga vida. **MPL-2.0 es copyleft débil, no permisivo: decirlo.** |
| Red-teaming continuo | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) + [NVIDIA/garak](https://github.com/NVIDIA/garak) | MIT / Apache-2.0 | Prompt injection, jailbreak y fuga de datos **en CI, en cada cambio de prompt**. |
| Guardrails en runtime | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) **o** [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Apache-2.0 | **No usar `protectai/llm-guard`: está archivado desde 2026-07-08** aunque siga siendo la primera recomendación de los listados. |
| Cadena de suministro | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) + [anchore/syft](https://github.com/anchore/syft) + [sigstore/cosign](https://github.com/sigstore/cosign) | Apache-2.0 | **Con agentes que agregan dependencias solos, el SBOM dejó de ser trámite.** Y la firma es la única prueba de qué artefacto entró a producción. |
| Due diligence | [ossf/scorecard](https://github.com/ossf/scorecard) | Apache-2.0 | Se corre sobre **cualquier** repo que una búsqueda recomiende, antes de adoptarlo. Es la contramedida directa al modo de falla de este pase (ver `intel/trends.md` #12). |
| Metodología de auditoría | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | MIT | **El aporte conceptual más fuerte del pase, y se adopta como método, no como dependencia** (sin push desde 2026-09-14): auditoría en seis fases donde **agentes separados intentan refutar cada hallazgo candidato** antes de reportarlo. Esa fase de refutación es lo que baja los falsos positivos y es replicable con cualquier harness. |

**Cómo se arma, en orden, y el orden importa:**

1. **Primero la jaula, después el agente.** SPACE o E2B + `container-use` antes de escribir un
   prompt. Un agente que ya corre sin aislamiento no se aísla después: se reescribe.
2. **ToolHive antes del primer MCP server, no después del trigésimo.** Migrar 30 MCP servers
   sueltos a un runner con política es un proyecto; arrancar con el runner no cuesta nada.
3. **OPA + OPAL con las reglas vacías desde el día uno.** El valor no es la primera regla: es que
   exista el lugar donde ponerla cuando el régimen cambie —y en North America **puede cambiar
   durante el proyecto**, con litigio activo sobre preempción de leyes estatales.
4. **Los dos escáneres MCP en CI, no uno.**
5. **La fase de refutación de Cloudflare sobre los hallazgos**, con `promptfoo` midiendo el antes
   y el después. Sin eso, un informe de seguridad agentic es una lista de falsos positivos.
6. **Scorecard como portero de adopción.** Ninguna dependencia nueva entra sin pasar por ahí.
7. **La identidad se declara como hueco, no se simula.** Si el cliente necesita identidad de
   agentes madura hoy, la opción abierta no existe y la cerrada (Entra Agent ID, GA abril 2026)
   genera lock-in. **Decirlo es el entregable; pretender que está resuelto es el riesgo.**

**Esfuerzo:** 6-8 semanas para el plano completo sobre un agente ya existente; 3-4 si se monta
junto con el agente desde cero (de ahí el orden del punto 1).

**Entregable medible:** un agente con (a) aislamiento demostrable, (b) política externalizada y
versionada, (c) SBOM firmado de lo que produce, (d) suite de red-teaming en CI con línea base
numérica, y (e) **un documento de identidad y delegación que diga explícitamente qué está
resuelto y qué no**. Los cinco puntos son auditables por un tercero, y eso es exactamente lo que
pide el procurement que hoy frena los despliegues.

## Receta 8 — Flota de agentes con aislamiento por rama *(nueva, pase 6)*

**Para quién.** Migración o refactor que toca decenas de repos y donde el cuello de botella es la
revisión humana, no la generación.

**Qué cambió respecto de la Receta 3.** La receta 3 usa `stablyai/orca` como coordinador, y en
agosto Orca tenía 35 500★. **Hoy tiene 134 037★ — 3.8x en tres meses**, y la pieza maduró: cada
agente trabaja en **su propio git worktree** y se dispara desde Slack, Linear o GitHub. Eso
cambia el diseño: la coordinación ya no hay que construirla.

**Las piezas:**

| Rol | Pieza | Licencia | Stars |
|-----|-------|----------|-------|
| Coordinador de flota | [stablyai/orca](https://github.com/stablyai/orca) | MIT | 134 037 |
| Gestión del equipo de agentes | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | MIT | 116 192 |
| Aislamiento por agente | [dagger/container-use](https://github.com/dagger/container-use) | Apache-2.0 | 4 105 |
| Ejecución del cambio | [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) o [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) | MIT | 20 855 / ~94.1k |
| Contexto de impacto | [backstage/backstage](https://github.com/backstage/backstage) | Apache-2.0 | 34 904 |
| Reducción de contexto en review | [tirth8205/code-review-graph](https://github.com/tirth8205/code-review-graph) | MIT | 32 913 |
| Durabilidad | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT | 24 568 |
| Línea base numérica | [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | Apache-2.0 | 19 604 |

**Cómo se arma:**

1. **Backstage primero** para saber a quién afecta cada repo. Sin el grafo de dueños, 50 PRs
   simultáneos son 50 interrupciones mal dirigidas.
2. **DeepEval sobre 3 repos piloto antes de escalar**, para tener el número de partida. Es la
   misma disciplina que la receta de LATAM: medir antes de prometer.
3. **Orca coordinando, un worktree por repo, `container-use` por si el cambio requiere ejecutar.**
4. **Temporal alrededor del lote**, para que un fallo en el repo 37 no obligue a reempezar.
5. **`code-review-graph` en el review**, que es donde está el cuello de botella real.
6. **Paperclip solo si el equipo de agentes es permanente**, no para un lote único.

**Esfuerzo:** 4 semanas de montaje, después ~1 semana por lote de ~50 repos.

**Advertencia honesta:** Orca creció 3.8x en tres meses. **Una dependencia que se mueve así es una
dependencia que rompe interfaces.** Fijar versión, y poner en el plan una revisión de
compatibilidad por trimestre.

## Receta 9 — Dieta de tokens para una flota de agentes *(nueva, pase 7)*

**Para quién.** El cliente que ya tiene agentes funcionando y cuya pregunta dejó de ser "¿puede
hacerlo?" y pasó a ser "¿cuánto cuesta cada vez que lo hace?". Es la receta que ataca el eje que
el 98% de los practicantes de FinOps declara gestionar y que ninguna pieza open source resuelve
sola.

**Las piezas, todas verificadas el 2026-11-23, licencias leídas del archivo y de los
subdirectorios.**

| Orden | Pieza | Licencia | Qué recorta exactamente | Ahorro declarado (auto-reportado) |
|-------|-------|----------|--------------------------|-----------------------------------|
| 1 | [rtk-ai/rtk](https://github.com/rtk-ai/rtk) — edición **`rtk-oss`** | **Apache-2.0** (la edición por defecto es Apache-2.0 **+ BUSL-1.1**: ver nota de licencia) | La salida de los comandos de shell **antes** de que la lea el agente: `cargo test`, `pytest`, `git status`, `ls`, `rg`, linters, `kubectl`. 100+ comandos | 60–90% en salida de comandos; `cargo test` 94.2% |
| 2 | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) en modo **proxy** (`headroom proxy --port 8787`) | Apache-2.0 | Todo lo demás que entra al contexto: JSON, logs, archivos, chunks de RAG, código (compresor AST). **Sin cambios de código** | 20% en coding agents; 60–95% en JSON |
| 3 | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) — sólo *read less* + *blocks* | Apache-2.0 (+ marca registrada sobre nombre y logo) | Comprime logs/CSV/YAML/tests y **reusa scripts** que el agente ya escribió en vez de regenerarlos | 33.2% de entrada por sesión; *blocks* 397 → 76 tokens |
| 4 | [BerriAI/litellm](https://github.com/BerriAI/litellm) **o** [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | MIT + carve-out `enterprise/` / **MIT limpio** | El punto único por donde pasa todo: **presupuesto y rate limit por key y por team**, que es el tope duro | — |
| 5 | [langfuse/langfuse](https://github.com/langfuse/langfuse) **o** [Helicone/helicone](https://github.com/Helicone/helicone) | MIT + carve-out `ee/` / **Apache-2.0** | El costo **por request y por agente**, que es lo que convierte el ahorro en un número presentable | — |
| 6 | [openai/tiktoken](https://github.com/openai/tiktoken) o [simonw/ttok](https://github.com/simonw/ttok) | MIT / Apache-2.0 | El conteo de la línea base y del después. **No usar `tokencost` para esto: su tabla de precios está dormida desde 2025-09-05** | — |

**Cómo se arma, y el orden importa por una razón medible:**

1. **Primero la línea base, con el tokenizador real.** Una semana de uso normal instrumentado con
   `litellm` + `langfuse`, sin tocar nada más. **Sin línea base no hay ahorro: hay una
   afirmación.** Es el mismo arranque que la Receta 5 y por el mismo motivo.
2. **Preguntar cómo factura el proveedor antes de instalar nada.** Si factura **por request** y no
   por token (caso GitHub Copilot), los pasos 1–3 **no bajan la factura** y la receta se detiene
   acá. Es el único caso en que el ahorro es cero por construcción, y descubrirlo después de
   instalar es un costo hundido evitable con una pregunta.
3. **`rtk-oss` primero**, porque es el ahorro más grande por unidad de esfuerzo: un binario, un
   `rtk init -g`, y la salida de los tests deja de inundar el contexto. Si un filtro falla,
   devuelve la salida cruda y preserva el exit code — **el modo de falla es degradar, no romper**.
4. **`headroom` en modo proxy después**, porque cubre lo que `rtk` no ve. Activar `CacheAligner`:
   comprimir contenido volátil **rompe el prefijo de KV-cache del proveedor y puede salir más
   caro** que no comprimir. Es la interacción no obvia de la receta.
5. **`caveman` sin *say less* al principio.** El propio repo mide que su estilo conciso le gana
   sólo **3%** a escribir `"Answer concisely."` en el prompt, y que las reglas cuestan ~1 160
   tokens de entrada. **Se empieza por *read less* y *blocks*, que es donde está el ahorro real.**
   Y se revisa la telemetría: viene **encendida** por defecto (`caveman telemetry off`).
6. **Medir calidad en cada paso, no sólo ahorro.** `deepeval` o `promptfoo` con la misma suite
   antes y después. El estándar lo fija `headroom`, que publica GSM8K y BFCL junto al ahorro:
   **un porcentaje de ahorro sin un número de calidad al lado no se lleva al cliente.**
7. **Y no comprimir HTML.** `caveman` publica su propio contraejemplo: **9.9% peor** a nivel de
   sesión. Para HTML, la ruta es renderizar a texto antes, no comprimir después.

**⚠️ Nota de licencia que decide la variante, y hay que leerla antes de cotizar.** La descarga
por defecto de `rtk` incluye `engine/` y el daemon `proxy/` bajo **BUSL-1.1** (Change Date
**2030-09-09**). El *Additional Use Grant* permite uso en producción, pero **no** ofrecer el
trabajo o un derivado a terceros como **producto o servicio pago u hospedado**.

| Si el entregable es… | Variante | Cómo |
|----------------------|----------|------|
| Trabajo **del equipo de Globant** para el cliente (consultoría, migración, desarrollo) | `rtk` completo | Cubierto por el grant de producción |
| Un **producto o servicio que el cliente revende u hospeda** para terceros | **`rtk-oss`** | `RTK_EDITION=oss sh` o `brew install rtk-ai/tap/rtk-oss`. Se pierde el engine, **se conservan los 100+ filtros**, que es de donde sale el 60–90% |
| Duda | `rtk-oss` | La diferencia de ahorro es chica; la diferencia de riesgo legal no |

**Variante EMEA — la misma receta vendida como soberanía.** Las tres piezas de compresión
**comprimen localmente**: `headroom` declara que ningún prompt ni contenido de archivo sale de la
máquina. Agregar [sustainable-computing-io/kepler](https://github.com/sustainable-computing-io/kepler)
(Apache-2.0) para expresar el ahorro en **kWh** y no sólo en tokens, que es la unidad en la que
piensa el costo un cliente europeo. **Se vende una sola instalación como dos entregables:** baja
la factura de energía por token *y* no agrega un tercero al diagrama de flujo de datos que revisa
el auditor. Ver `intel/market.md` → EMEA.

**Esfuerzo:** 1 semana de línea base + 2-3 semanas de implementación y medición.

**Entregable medible:** (a) línea base de tokens por tarea con tokenizador real, (b) el mismo
número después de cada capa, (c) la suite de calidad con el mismo resultado antes y después, (d)
el tope de gasto por team configurado en el gateway y (e) **la decisión de licencia documentada**.
Lo que se presenta al cliente no es "ahorramos X%": es **la factura del proveedor del mes
anterior y la del siguiente**, con la suite de calidad al lado demostrando que no se pagó el
ahorro con resultados peores.

## Receta 10 — Unit economics por engagement: showback antes de chargeback *(nueva, pase 7)*

**Para quién.** North America, principalmente: la región donde el **98%** ya gestiona gasto de IA
y donde la capacidad **más pedida de toda la encuesta** de FinOps —monitoreo granular de tokens,
requests y GPU— es justamente la que el open source no entrega armada. No hay que vender el
diagnóstico; está hecho. Hay que entregar el instrumento.

**La decisión previa, que cambia el producto entero.** Medir primero la utilización real de GPU
del cliente, porque las fuentes están en conflicto (**~5%** según Cast AI sobre 23 000 clusters;
**15–30% durante inferencia** según otra fuente) y **las dos respuestas son distintas**:

| Lo que mide el cliente | El problema es | La respuesta es |
|------------------------|----------------|-----------------|
| Utilización cerca de **5%** | **GPU ociosa** | `opencost` + `robusta-dev/krr` (MIT, 4796★) para rightsizing. El token no es el problema |
| Utilización **15–30%** | **El token** | Receta 9, dieta de tokens |
| Gasto dominado por **APIs de proveedor**, no por GPU propia | Atribución | Esta receta, completa |

**Las piezas:**

| Capa | Pieza | Licencia | Rol |
|------|-------|----------|-----|
| Etiquetado en el origen | [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT + carve-out | Una **key por team y por proyecto**. Sin esto no hay atribución posible: la factura del proveedor viene agregada por key, proyecto o workspace y nada más |
| Costo por request | [Helicone/helicone](https://github.com/Helicone/helicone) | **Apache-2.0** | Log y analítica de costo por request, self-hostable |
| Traza por agente | [langfuse/langfuse](https://github.com/langfuse/langfuse) | MIT + carve-out `ee/` | **Cuántos tokens consumió una corrida de un agente** — el chequeo que convierte "gastamos en IA" en "este agente cuesta esto por tarea" |
| Infra de K8s | [opencost/opencost](https://github.com/opencost/opencost) | Apache-2.0 (`master`) | GPU y pods de inferencia imputados a un equipo |
| Costo antes de aplicar | [infracost/infracost](https://github.com/infracost/infracost) | Apache-2.0 | El costo de la infra **en el pull request**. El equivalente FinOps de un test |
| Facturar, no sólo ver | [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | Apache-2.0 | Medición de uso para **emitir una factura** a un cliente final |
| Multi-cloud armado | [hystax/optscale](https://github.com/hystax/optscale) | Apache-2.0 | AWS/Azure/GCP/Alibaba/K8s en un modelo ya hecho |
| Vocabulario | [FOCUS_Spec](https://github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec) | **CC-BY-4.0 (documento)** | El estándar al que mapear las columnas. **No es código** |

**Cómo se arma:**

1. **Una key de `litellm` por team y por proyecto, antes de cualquier dashboard.** El orden no es
   negociable: la atribución se pierde en el origen y no se recupera después. La factura del
   proveedor no sabe qué equipo pidió qué.
2. **Showback primero, chargeback después.** La FinOps Foundation trata el **showback como siempre
   exigible** y el chargeback como dependiente de la política contable del cliente. Mostrar el
   costo seis a ocho semanas **sin** imputarlo contablemente: hace confiables las etiquetas y
   evita la pelea de "ese gasto no es de mi centro de costos" con datos todavía sucios.
3. **`langfuse` para el costo por corrida de agente**, que es la unidad que el cliente entiende y
   la que permite decir "esta automatización cuesta $X por ticket resuelto".
4. **`opencost` + `infracost` sólo si hay GPU propia.** Si todo el gasto es API de proveedor,
   estas dos piezas no aportan y agregarlas infla el proyecto.
5. **Mapear a FOCUS sabiendo qué falta.** ⚠️ Las columnas específicas de IA del estándar —
   identidad de modelo y consumo de tokens (#2018), tokens cacheados vs no cacheados (#2099),
   tiers de procesamiento (#2437) y el PR de AI Model Billing (#2605) — **siguen abiertas, no
   liberadas**. Se mapea lo que existe (`ConsumedQuantity`, `PricingUnit`, `SkuId`) y **se
   documenta el hueco** en vez de inventar columnas que el próximo release va a contradecir.
6. **`openmeter` sólo si el cliente le factura a alguien más.** Es la diferencia entre FinOps
   interno y producto.

**Esfuerzo:** 4-6 semanas hasta showback confiable; 8-10 si incluye chargeback y mapeo a FOCUS.

**Entregable medible:** costo por **equipo, proyecto, agente y tarea**, reconciliado contra la
factura del proveedor con una discrepancia declarada; el tope de gasto por team activo; y un
documento de mapeo a FOCUS que **dice qué columnas no existen todavía**. Ese último punto es el
diferencial: cualquiera entrega un dashboard, pocos entregan el dashboard **y** la lista de lo que
el estándar todavía no sabe expresar.

## Receta 11 — LATAM: comprimir primero, porque el idioma cuesta *(nueva, pase 7)*

**Para quién.** Cualquier cliente cuyo tráfico de agentes esté en **español o portugués**. Es la
receta más corta de esta KB y la que tiene el caso de negocio más fácil de calcular, por un dato
que casi ningún comprador de la región sabe que lo afecta.

**El argumento, en una línea de aritmética.** JPMorgan Private Bank mide que un request en
español o portugués consume **~30–60% más tokens** que el mismo request en inglés. Es el
tokenizador, no la calidad del modelo. Entonces: **el mismo porcentaje de compresión aplicado
sobre una base 30–60% más alta rinde más plata.** La Receta 9 en North America es una
optimización; **en LATAM es el caso de negocio**, y se calcula antes de instalar nada.

**Las piezas, en este orden:**

1. **Medir el sobreprecio del idioma primero, con el cliente mirando.** `tiktoken` (MIT) sobre una
   muestra real de prompts del cliente, el mismo set traducido al inglés, y la diferencia en
   pantalla. **Es el entregable de la primera semana y es el que vende el resto**: nadie discute
   un número calculado sobre sus propios datos.
2. **`headroom` en modo proxy** (Apache-2.0). Es la pieza que más conviene acá porque comprime
   **JSON, logs y chunks de RAG** —contenido estructurado, donde el ahorro declarado es 60–95% y
   donde el idioma pesa menos— antes de tocar la prosa, que es lo delicado en un idioma con menos
   evals publicadas.
3. **`rtk-oss`** (Apache-2.0). La salida de comandos de shell es **idioma-neutra**: los 60–90% de
   ahorro se transfieren tal cual a un equipo hispanohablante. **Es la parte del ahorro que no
   depende del idioma y por eso es la más segura de prometer.**
4. **Evaluar el modelo regional, con la cautela puesta.** La Linux Foundation reporta que
   **Sabiá-3** (Brasil) iguala performance de frontera a **~1/3–1/4 del costo por token** en
   tareas en portugués. Si se confirma para el caso del cliente, **es un ahorro multiplicativo
   con el de compresión, no alternativo**. El informe es de ~1 año: confirmar vigencia y precios
   antes de ponerlo en una propuesta.
5. **`litellm` o `Portkey-AI/gateway` con tope por team**, que acá hace doble trabajo: controla el
   gasto **y** produce la evidencia de gobernanza. RSM mide que **>2/3** de los adoptantes de la
   región planea escalar en 12 meses y **menos de 1 en 5** tiene marco formal de gobernanza.
   **Dos entregables, una instalación** — y es la razón para no saltearse el gateway aunque el
   cliente sólo haya pedido ahorro.
6. **Evals en español/portugués, construidas en el engagement.** Acá no hay atajo y hay que
   decirlo: la búsqueda en español de este vertical devuelve **0 repos**, cuarto pase consecutivo.
   No existe la suite para descargar. **Se construye con `deepeval` (Apache-2.0) sobre tareas del
   cliente, y eso mismo es IP del engagement** — la única pieza de esta receta que no se puede
   copiar de GitHub, y por eso la más defendible.

**Lo que no se promete.** El sobreprecio del idioma **no se elimina**: se recorta. El tokenizador
es del proveedor del modelo y no se cambia desde el lado del cliente. Lo que se entrega es un
sobreprecio **medido y reducido**, no desaparecido — y medido es ya más de lo que el cliente tiene
hoy.

**Esfuerzo:** 1 semana de medición del sobreprecio + 2 semanas de implementación + 2 de evals.

**Entregable medible:** el sobreprecio ES/PT cuantificado sobre datos del cliente, el ahorro de
compresión medido sobre esa base, una suite de evals en el idioma del cliente que antes no
existía, y el tope de gasto por equipo activo y produciendo evidencia de gobernanza.

## Receta 12 — Ingesta auditable: del documento del cliente al agente *(nueva, pase 8)*

**Para quién.** El cliente que ya tiene un agente que "a veces responde cualquier cosa" y no sabe
por qué. En la enorme mayoría de los casos **no está roto el agente: está roto lo que lee.** Es la
receta base del plano de contexto y la que hay que correr **antes** de cualquier receta de agente.
Es también la respuesta directa a lo que las empresas de APAC declaran como su barrera principal
(**49%: infraestructura de datos insuficiente**) y a lo que el estudio de Veeam describe en EMEA
(desplegar rápido **perdiendo visibilidad del dato de abajo**).

**Las piezas, todas verificadas el 2026-11-23, licencias leídas del archivo — y, cuando el repo
trae pesos, también la licencia de los pesos.**

| Orden | Pieza | Licencia | Qué hace | Por qué ésta |
|-------|-------|----------|----------|--------------|
| 1 | [microsoft/markitdown](https://github.com/microsoft/markitdown) | **MIT** | Office, HTML, PDF nativo → Markdown | **No trae pesos: es el único del plano sin letra chica de licencia.** Default para todo lo que no sea escaneo |
| 2 | [docling-project/docling](https://github.com/docling-project/docling) | **MIT** | PDF complejo, **tablas**, layout | El mejor en tablas según las comparaciones de 2026 y **corre en CPU** — lo que lo hace viable air-gapped y en despliegue soberano. Es el más lento: usarlo donde la tabla importa, no en todo |
| 3 | [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) o [allenai/olmocr](https://github.com/allenai/olmocr) | Apache-2.0 / **Apache-2.0** | Documento **escaneado** | PaddleOCR por madurez multi-idioma; olmOCR es **la licencia más limpia del plano** (Apache-2.0 sin pesos restringidos) pero está **8 meses sin push**: fijar versión |
| 4 | [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | **Apache-2.0** | Fuente web → texto | **No usar `firecrawl` (AGPL-3.0) sin pasar por legales**, aunque sea el más grande del plano. Si hace falta sólo PDF, [`firecrawl/pdf-inspector`](https://github.com/firecrawl/pdf-inspector) es **MIT** |
| 5 | [feyninc/chonkie](https://github.com/feyninc/chonkie) | **MIT** | Chunking | La pieza que todos improvisan. **El chunking define a la vez la calidad de recuperación y el gasto de tokens** — las dos cosas que el cliente mide |
| 6 | [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 | Vectores | Ya listado en esta KB. Permisivo y self-hostable |
| 7 | [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | **Apache-2.0** | **El número** | Faithfulness, relevancia de contexto, recall. **Sin esto "mejoramos el RAG" es una opinión** |
| 8 | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT | Durabilidad | Reprocesar 400 000 documentos falla a la mitad. Sin workflow durable, se reempieza |
| 9 | [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 | Consola de revisión humana | Donde un experto marca "esta extracción está mal" — que es el dato de entrenamiento de la receta 13 |

**Cómo se arma, y el orden importa:**

1. **Primero el inventario, no el parser.** Qué tipos de documento hay, en qué volumen, en qué
   idioma y cuáles importan. Es aburrido y es el paso que decide todo lo demás: **ningún parser
   gana en todos los tipos**, así que sin el inventario se elige a ciegas.
2. **Ruteo por tipo de documento, explícito y escrito.** PDF nativo → `markitdown`. PDF con tablas
   → `docling`. Escaneado → `PaddleOCR`/`olmOCR`. Web → `crawl4ai`. **La tabla de ruteo es un
   entregable**, no una decisión implícita en el código.
3. **Procedencia desde el primer documento.** Cada chunk guarda: `doc_id`, **parser y versión del
   parser**, página, offset, timestamp de extracción y hash del original. **Es el campo que
   convierte "la IA dijo" en "salió de la página 14 del contrato X, extraída con docling 2.x".**
   Agregarlo después obliga a reprocesar todo.
4. **Línea base con `ragas` antes de optimizar nada.** 50–100 preguntas reales del cliente con
   respuesta conocida. **Mismo principio que las recetas 5 y 9: sin línea base hay afirmaciones,
   no mejoras.**
5. **Recién ahí el agente.** Conectado a esto, no a una carpeta de PDFs.

**⚠️ La compuerta de licencia, que en este plano se chequea distinto.** Antes de elegir parser:

| Repo | Qué dice la API | Qué dice el archivo / README | Decisión |
|------|-----------------|------------------------------|----------|
| `marker` / `surya` | `Apache-2.0` | Código Apache-2.0, **pesos OpenRAIL-M: gratis sólo bajo USD 5M de ingreso/financiamiento** | **Sólo si el cliente está bajo el umbral o paga.** Lo que corre son los pesos |
| `MinerU` | `NOASSERTION` | Apache-2.0 + umbrales (100M MAU / USD 20M mensuales) + **atribución visible** + terminación automática | Viable. **La atribución visible va escrita en el SOW** |
| `firecrawl` | `AGPL-3.0` | AGPL-3.0 | A legales **antes** de prometerlo |
| `morphik-core` | `NOASSERTION` | **BUSL-1.1, techo de USD 2 000/mes** | **Excluido** |
| `airbyte` | `NOASSERTION` | **ELv2: prohibido como servicio gestionado a terceros** | Sólo si **el cliente** lo opera. Si lo opera Globant: `dlt` |
| `PyMuPDF` | `AGPL-3.0` | AGPL-3.0 | **Buscarlo en el árbol de dependencias, no en el repo elegido.** Es transitivo |

**Esfuerzo:** 3–5 semanas según volumen y variedad documental.

**Entregable medible:** (a) el inventario documental, (b) la tabla de ruteo parser↔tipo, (c) el
esquema de procedencia poblado, (d) el score `ragas` de línea base y el de después, y (e) **la
compuerta de licencia documentada repo por repo, incluida la licencia de los pesos** — que es la
hoja que el cliente va a necesitar en diligencia y que ningún escáner automático le va a dar.

## Receta 13 — El agente que decide qué re-parsear *(nueva, pase 8 — IP propia, no commodity)*

**Para quién.** El cliente que ya corrió la receta 12 y tiene cientos de miles de documentos
indexados. Es la receta que **construye lo que no existe**: la tendencia 23 de esta KB mide que
**todo el plano de contexto es pasivo** —parsea, chunkea, indexa, mide— y que **nada decide qué
re-parsear**. `document ingestion agent stars:>=1000` devuelve **0**.

**El problema real, y es caro:** los parsers mejoran cada pocos meses; el inventario documental no
es homogéneo; y una extracción mala **no se nota** — produce un chunk plausible que recupera mal y
hace que el agente responda con seguridad sobre el documento equivocado. Reprocesar todo con cada
versión nueva es inviable por costo. **Reprocesar lo que conviene es una decisión, y la decisión
es el producto.**

**Las piezas — todas permisivas, todas ya medidas en esta KB:**

| Pieza | Licencia | Rol en el lazo |
|-------|----------|----------------|
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | Apache-2.0 | **La señal**: score de recuperación por documento, no global |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | MIT | **La decisión**: nodos de política — re-parsear, escalar a humano, dejar como está |
| [temporalio/temporal](https://github.com/temporalio/temporal) | MIT | **La durabilidad**: el lazo corre semanas y debe sobrevivir a caídas |
| `docling` + `markitdown` + `PaddleOCR` | MIT / MIT / Apache-2.0 | **El pool de parsers** entre los que se elige |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT + carve-out | **El tope de gasto**: el lazo tiene que tener presupuesto duro o se come la factura |
| [Helicone/helicone](https://github.com/Helicone/helicone) o Grafana | Apache-2.0 / AGPL-3.0 | **La consola**: costo del reproceso vs. mejora de score |
| [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 | **El humano**: aprueba el reproceso masivo antes de que se ejecute |

**El lazo, concreto:**

1. **Puntuar por documento, no por sistema.** `ragas` sobre las preguntas que tocan cada documento.
   Un score global promedia y esconde; el score por documento **señala el documento específico**.
2. **Clasificar la causa antes de actuar.** Score bajo puede ser extracción mala, chunking malo o
   el documento simplemente no tiene la respuesta. **Sólo el primer caso se arregla
   re-parseando**, y confundirlos es gastar en reprocesos que no mejoran nada.
3. **Re-parsear en sombra, nunca en vivo.** Pasar el candidato por **otro** parser del pool,
   indexar aparte y **volver a puntuar con la misma suite.**
4. **Promover sólo si el score sube.** Si no sube, se descarta y **se registra que no sirvió** —
   que es lo que impide reintentarlo cada mes.
5. **Aprender la tabla de ruteo.** Con el tiempo el lazo acumula "para facturas escaneadas de este
   cliente, `PaddleOCR` gana a `docling` en el 80% de los casos". **Esa tabla, por cliente, es el
   activo**: no está en ningún repo y no se puede descargar.
6. **Tope de gasto duro desde el día uno** (`litellm`), y **aprobación humana** (`appsmith`) antes
   de cualquier reproceso masivo. Un lazo autónomo con presupuesto abierto es un incidente.

**⚠️ Lo que hace honesta a esta receta:** el lazo **gasta tokens para ahorrar error**, y eso se
mide o no se promete. El entregable incluye **el costo del reproceso al lado de la mejora de
score**. Si la mejora no paga el reproceso, **la receta dice que no se haga** — y esa respuesta
también es un resultado. Es el mismo estándar que la tendencia 20 le exige al plano de costo.

**Esfuerzo:** 6–8 semanas sobre una receta 12 ya funcionando. **No es un primer proyecto.**

**Entregable medible:** (a) score `ragas` por documento, (b) la tabla de ruteo aprendida por clase
documental, (c) costo de reproceso vs. delta de score por lote, (d) el registro de los candidatos
que **no** mejoraron y (e) el lazo corriendo con tope de gasto y aprobación humana.

## Receta 14 — LATAM: medir la recuperación en el idioma antes de elegir el modelo *(nueva, pase 8)*

**Para quién.** Cualquier engagement de la región con documentos en español o portugués. **Es
corta, es barata y evita el error más caro y menos visible del plano.**

**El problema.** Elegir el modelo de embeddings por el leaderboard multilingüe global es el
default de todo equipo. **En esta región ese default está activamente mal:** el benchmark MTEB-BR
reporta que su ranking **correlaciona sólo moderadamente** con el leaderboard global de MTEB, al
punto de que un modelo **3.º global queda 49.º en portugués de Brasil**. Y falla en silencio: no
rompe nada, recupera el fragmento equivocado.

⚠️ **Procedencia:** ese dato viene de búsqueda web sobre papers de 2026, **no verificado contra la
fuente primaria** (`arxiv.org` está fuera de la política de red de esta sesión). **Abrir los
papers MTEB-BR y MTEB-PT antes de citarlo en una propuesta.** Lo que **no** depende de ese número
es la conclusión operativa: **medir en el idioma del cliente, sobre su corpus.**

**Las piezas:**

| Pieza | Licencia | Rol |
|-------|----------|-----|
| [embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb) | Apache-2.0 | Correr la evaluación **en español y portugués** sobre el corpus real del cliente |
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | Apache-2.0 | Validar end-to-end, no sólo el embedding aislado |
| [feyninc/chonkie](https://github.com/feyninc/chonkie) | MIT | Barrer estrategias de chunking, que interactúan con el modelo elegido |
| Receta 9 (dieta de tokens) | — | **El ahorro se multiplica acá**: ver abajo |

**Los candidatos que las evaluaciones de 2026 dejaron arriba** (punto de partida, no veredicto —
hay que correrlos sobre el corpus del cliente):

| Idioma | Candidatos a probar primero |
|--------|-----------------------------|
| Portugués | `qwen3-embedding-0.6b`, variantes fuertes de **E5**, `gte-multilingual-base` — **por encima de los especializados en portugués orientados a STS** |
| Español | `bilingual-embedding-large`, `jina-embeddings-v3`; `Qwen3-Embedding-4B` como alternativa |

**Por qué el retorno es mayor en LATAM que en cualquier otra región, y es aritmética simple:** el
pase 7 midió que **un request en español o portugués consume ~30–60% más tokens** que el mismo en
inglés, por el tokenizador. Recuperar mejor significa **mandar menos fragmentos** al modelo. **El
mismo fragmento ahorrado vale 30–60% más acá.** Calidad y costo apuntan para el mismo lado — es el
raro caso donde no hay que elegir entre los dos, y conviene presentarlo así: **no es "mejoramos la
calidad", es "mejoramos la calidad y por eso baja la factura".**

**Esfuerzo:** 1–2 semanas. **Es el mejor ratio esfuerzo/impacto de todo el plano**, y se puede
vender como diagnóstico corto antes de un engagement grande.

**Entregable medible:** (a) scorecard de recuperación **por idioma** sobre el corpus del cliente,
(b) el modelo elegido **con el número que lo justifica** en vez del ranking global, (c) la
estrategia de chunking que lo acompaña y (d) **la reducción de tokens por consulta** que resulta
de recuperar mejor, medida con el tokenizador real.

## Receta 15 — Compuerta de entrega para código escrito por agentes *(nueva, pase 9)*

**Para quién.** El cliente que ya tiene agentes abriendo PRs —o está por tenerlos— y cuyo comité de
riesgo todavía no firmó. **Es la receta que acorta la mediana de 11,4 meses entre financiar y
desplegar** (ver `intel/market.md` → North America).

**El dato que la justifica, y es contraintuitivo:** el estudio de IOActive (mayo 2026, 27 modelos,
730 prompts) encuentra que **la categoría de código que los modelos escriben peor no es la de
aplicación: es infraestructura y CI/CD — Dockerfiles, Terraform, pipelines.** ⚠️ Las cifras de esa
categoría están en conflicto entre fuentes (70–97% según IOActive, 57,5% promedio según una reseña
de DevOps.com del mismo whitepaper) y **no se resuelven**; las dos sostienen la misma decisión.
**La compuerta más rentable está una capa debajo de donde todos la ponen.**

**Las piezas — todas Apache-2.0 o MIT, todas con push de la última semana:**

| Pieza | Licencia | Rol en la compuerta |
|-------|----------|---------------------|
| [open-policy-agent/conftest](https://github.com/open-policy-agent/conftest) | Apache-2.0 | **Primero y más barato**: política sobre el Terraform y el Dockerfile **en el pipeline**, antes del cluster |
| [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | Apache-2.0 | **Review híbrido**: ruleset determinístico (NPE, XSS, SQLi, thread-safety) + agente LLM, comentarios línea a línea |
| [github/codeql-action](https://github.com/github/codeql-action) | MIT | SAST. **MIT**, a diferencia de Semgrep (LGPL-2.1) |
| [google/osv-scanner](https://github.com/google/osv-scanner) | Apache-2.0 | **La dependencia inventada**: cruza el lockfile contra OSV. El antídoto barato al *slopsquatting*, que no tiene herramienta propia (el mayor repo del tema: **34★**) |
| `stryker-js` / `pitest` / `mutmut` / `infection` / `cargo-mutants` | Apache-2.0 / BSD / MIT | **¿El test del agente prueba algo?** Mutation testing es la única técnica que lo responde sin preguntarle al mismo modelo |
| [anchore/syft](https://github.com/anchore/syft) + [anchore/grype](https://github.com/anchore/grype) | Apache-2.0 | SBOM del artefacto y vulnerabilidades sobre ese SBOM |
| [sigstore/cosign](https://github.com/sigstore/cosign) | Apache-2.0 | Firma del artefacto y de las attestations |
| [sigstore/policy-controller](https://github.com/sigstore/policy-controller) | Apache-2.0 | **El bloqueo real**: no admite lo que no esté firmado y verificado |
| [ossf/allstar](https://github.com/ossf/allstar) | Apache-2.0 | Política sobre el **repositorio** — impide que un agente con permisos se desactive los controles |
| [fluxcd/flagger](https://github.com/fluxcd/flagger) u [argo-rollouts](https://github.com/argoproj/argo-rollouts) | Apache-2.0 | Canary con **rollback automático por métricas** |
| [open-feature/flagd](https://github.com/open-feature/flagd) | Apache-2.0 | Feature flags. ⚠️ **Unleash es AGPL-3.0 y Flipt tiene GPL-3.0 en su `LICENSE`**: para un entregable distribuible, `flagd` |
| [backnotprop/plannotator](https://github.com/backnotprop/plannotator) | Apache-2.0 **o** MIT | La consola del humano que supervisa la flota |

**El orden importa y es de más barato a más caro:**

1. **Conftest sobre IaC y configuración de pipeline.** Minutos de CPU, cero llamadas a modelo, y
   pega donde el dato dice que está el problema. **Si sólo se hace un paso de esta receta, es éste.**
2. **osv-scanner sobre el lockfile en el mismo job.** Atrapa la dependencia que no existe antes de
   que alguien la registre.
3. **Review híbrido sobre el diff.** El ruleset determinístico primero, el agente después y sólo
   sobre lo que el ruleset no cubre: es más barato y más reproducible que mandar todo al modelo.
4. **Mutation testing sobre los tests que el agente escribió, no sobre todo el repo.** Correrlo
   completo es carísimo; correrlo sobre los archivos tocados por el PR es viable en cada PR.
5. **SBOM + firma en el build.** Syft produce, Cosign firma, y queda la evidencia de la receta 16.
6. **policy-controller en admisión.** Acá el "no" deja de depender de que alguien esté mirando.
7. **Canary con rollback automático.** La última red: si las métricas empeoran, vuelve solo.

**⚠️ Lo que hace honesta a esta receta:** los pasos 1 a 4 corren en el pipeline del cliente y
**pueden volver lento el CI**. El entregable incluye **el tiempo agregado por paso medido sobre sus
repos**, y el paso 4 es el primero que se poda si no paga. **Una compuerta que el equipo desactiva
porque tarda no es una compuerta.**

**Esfuerzo realista:** 4–6 semanas para los pasos 1, 2, 3 y 5 sobre un pipeline existente;
10–12 semanas con admisión, canary y flags. **No empieza por el agente: empieza por el archivo que
el agente escribe peor.**

---

## Receta 16 — Expediente CRA: evidencia firmada antes del reloj de 24 horas *(nueva, pase 9 — la receta de EMEA)*

**Para quién.** Cualquier cliente que ponga software en el mercado europeo. **No es prospectivo:
las obligaciones de reporte del CRA están vigentes desde el 2026-09-11**, alcanzan **productos ya
puestos en el mercado** (art. 69(3)) y el artículo 14 fija **alerta temprana a las 24 horas**,
notificación a las **72** e informe final a los **14 días**, sobre la plataforma única de ENISA.

**Por qué es un engagement y no una compra:** la consulta
`CRA cyber resilience act sbom stars:>=50` devuelve **un repositorio en todo GitHub, y es una
awesome-list**. **Las piezas existen y son permisivas; el ensamblado contra el artículo no existe.**

**La pregunta que hay que poder responder en un día**, sin investigar: *¿qué componentes hay en lo
que está corriendo en producción, en qué versión, quién los puso ahí y con qué evidencia?*

| Pieza | Licencia | Qué aporta al expediente |
|-------|----------|--------------------------|
| [anchore/syft](https://github.com/anchore/syft) / [CycloneDX/cdxgen](https://github.com/CycloneDX/cdxgen) | Apache-2.0 | El SBOM en SPDX o CycloneDX — **el formato lo decide el cliente, no la herramienta** |
| [interlynk-io/sbomqs](https://github.com/interlynk-io/sbomqs) | Apache-2.0 | **¿Ese SBOM cumple los mínimos o es un archivo que existe?** Desde los *2026 Minimum Elements* de CISA (2026-07-29) hacen falta **hash, licencia del componente, nombre de la herramienta generadora y contexto de generación** |
| [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | Apache-2.0 | **El corazón del reloj de 24 h**: guarda el SBOM de **cada versión desplegada** y avisa cuando algo viejo se vuelve vulnerable |
| [sigstore/cosign](https://github.com/sigstore/cosign) + [in-toto/in-toto](https://github.com/in-toto/in-toto) | Apache-2.0 | Firma y attestations: **prueba**, no declaración |
| [slsa-framework/slsa-github-generator](https://github.com/slsa-framework/slsa-github-generator) o [actions/attest-build-provenance](https://github.com/actions/attest-build-provenance) | Apache-2.0 / MIT | Procedencia de build. **La Action de GitHub es el camino de menor fricción: una línea en el workflow** |
| [guacsec/guac](https://github.com/guacsec/guac) | Apache-2.0 | Grafo consultable: *"¿qué de lo que corre depende de este paquete?"* en una consulta |
| **[chainloop-dev/chainloop](https://github.com/chainloop-dev/chainloop)** | Apache-2.0 | **La pieza que nadie está mirando (616★):** registros **firmados de lo que hicieron los agentes de código y los pipelines**, contrastados contra política. Ingiere sesiones de IA, SBOMs, VEX, SARIF y procedencia SLSA |
| [oss-review-toolkit/ort](https://github.com/oss-review-toolkit/ort) | Apache-2.0 | Linaje de **licencias** de toda la cadena, con política declarativa |

**El montaje, en orden:**

1. **SBOM en cada build y puntuarlo con `sbomqs` el mismo día.** Un SBOM que no cumple mínimos no
   es un entregable, y es mejor saberlo en la semana 1 que en el primer incidente.
2. **Cada SBOM va a Dependency-Track, versión por versión.** Esto es lo que convierte la pregunta
   de 24 horas en una consulta. **Sin histórico, el reloj no se puede cumplir.**
3. **Firmar artefacto y attestations con Cosign; procedencia con la Action de GitHub.**
4. **Chainloop encima, y acá está la IP del engagement:** las sesiones de los agentes de código
   entran como evidencia firmada igual que un SBOM. **Contra el 81% de organizaciones que no sabe
   dónde se usa IA en su SDLC** (Cycode 2026), esto es lo que convierte "creemos que un agente tocó
   esto" en un registro verificable.
5. **Ensayo del reloj.** Simular una vulnerabilidad explotada activamente en una dependencia y
   **cronometrar**: identificar productos afectados, redactar la alerta temprana, presentarla.
   **Si no se ensaya, el plazo de 24 horas se descubre el día que corre.**
6. **ORT para el linaje de licencias**, que resuelve el otro problema del mismo expediente.

**⚠️ Procedencia y límite, explícitos:** las fechas y el art. 14 vienen de la página de la Comisión
sobre reporte CRA; **el detalle del Anexo I y el alcance del art. 69(3) vienen de guías de
proveedores, no del Diario Oficial**, que no es alcanzable desde este entorno. **Esta receta es
ingeniería de evidencia, no asesoramiento legal**, y el alcance regulatorio lo confirma el equipo
legal del cliente. Lo que sí es sólido: **el inventario, la firma y el ensayo del plazo sirven
igual aunque el encuadre legal se mueva.**

**Esfuerzo realista:** 6–8 semanas hasta el ensayo del reloj sobre una línea de producto.
**Se vende por línea de producto, no por organización**, y la primera es la que paga el montaje.

---

## Receta 17 — Línea base antes del primer agente *(nueva, pase 9 — North America y LATAM)*

**Para quién.** El cliente que está por escalar de un piloto a una flota de agentes, y el que ya
escaló y no puede explicar qué pasó con su entrega.

**El dato:** la investigación de DORA asocia mayor adopción de IA con **más throughput y más
inestabilidad al mismo tiempo** (encuesta 2025, ~5 000 profesionales). ⚠️ El informe de ROI de
abril 2026 agrega una curva J y un "impuesto de inestabilidad" que son **modelo, no medición**: no
se citan como dato. **Y la implementación de referencia para medir todo esto está muerta:**
`dora-team/fourkeys` **archivado, sin push desde 2024-01-23**.

| Pieza | Licencia | Rol |
|-------|----------|-----|
| [apache/devlake](https://github.com/apache/devlake) | Apache-2.0 | **La línea base.** Ingiere Git, Jira, GitHub/GitLab y CI, calcula las métricas DORA sobre datos del cliente. **Proyecto graduado de la ASF**: gobernanza de fundación |
| [grafana/grafana](https://github.com/grafana/grafana) | **AGPL-3.0** — servicio separado, no se incorpora al producto | La superficie donde el cliente ya mira sus métricas |
| [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | Apache-2.0 | Agente de confiabilidad de CI/CD: ataca el *lead time* perdido en pipelines rotos |
| [HolmesGPT/holmesgpt](https://github.com/HolmesGPT/holmesgpt) | Apache-2.0, **CNCF Sandbox** | Agente de SRE: ataca el **MTTR**, que es la métrica que la IA empeora |
| [Helicone/helicone](https://github.com/Helicone/helicone) | Apache-2.0 | El costo de los agentes **al lado** de la métrica de entrega |

**La secuencia, y el orden es el valor:**

1. **Medir ocho semanas antes de tocar nada.** DevLake sobre los repos y el CI existentes. **Si la
   línea base se toma después, cualquier número posterior es una opinión.**
2. **Publicar las cuatro métricas con su definición escrita.** "Producción" sin definición produce
   el rango de 8x que esta KB ya midió (ver `intel/trends.md` → tendencia 13).
3. **Recién entonces introducir agentes, de a un equipo.** El equipo sin agentes es el control.
4. **Mirar las cuatro juntas, nunca el throughput solo.** El patrón esperado —y hay que decirlo
   antes, no después— es **frecuencia y lead time mejorando mientras tasa de fallo y MTTR
   empeoran.** Un informe que sólo muestra las dos primeras es marketing.
5. **Atacar lo que empeoró con las piezas de la receta 15**, no con más agentes de código.
   `opensre` para el pipeline, `holmesgpt` para el incidente, compuerta para la causa.
6. **Costo al lado.** Un throughput 20% mejor con una factura 3x no es una mejora: es una decisión,
   y la toma el cliente con los dos números a la vista.

**⚠️ Lo que hace honesta a esta receta:** puede terminar **recomendando no escalar la flota**. Ese
resultado es un entregable válido y conviene decirlo en la propuesta, **antes** de que los datos lo
digan. Un cliente que descubre a los seis meses que la medición existía para justificar la decisión
ya tomada no vuelve a contratar.

**Variante LATAM.** Encadenar con la receta 11 (*comprimir primero, porque el idioma cuesta*) y
sumar la restricción nueva de infraestructura: desde el **2026-11-16** la exportación de chips de
IA avanzados a **Brasil** requiere licencia con revisión caso por caso (**no es prohibición**, y
hay exención para empresas con casa matriz en EE.UU. que cumplan reporte). **Planificar capacidad
de GPU en Brasil ahora incluye un trámite de duración indeterminada**, lo que vuelve la línea base
de costo —no sólo de entrega— parte del mismo entregable.

---

## Receta 18 — Autorización **por llamada**: cerrar el hueco que la receta 7 declaró *(nueva, pase 10)*

**Por qué existe.** El punto 7 de la receta 7 dice: *"la identidad se declara como hueco, no se
simula"*. Eso era correcto en el pase 6 con 12 repos medidos. **El pase 10 midió el plano completo
y las piezas existen** — lo que no existe es el producto que las junta. Esta receta es el
ensamblado, y **es explícitamente trabajo de arquitectura, no de integración**: por eso se cotiza
distinto.

**El hueco, dicho con la medición:** `agent permission policy stars:>=500` devuelve **0**.
Hay tres momentos de decisión y el mercado cubre dos — el escáner decide **antes** de instalar, la
jaula **contiene** durante. **Nadie decide, en el momento de la llamada, si este agente actuando
de parte de este usuario puede hacer esta cosa.** Eso es lo que arma esta receta.

| Capa | Pieza | Licencia (leída del archivo) | Stars | Qué resuelve exactamente |
|------|-------|------------------------------|-------|--------------------------|
| Identidad del workload | [spiffe/spire](https://github.com/spiffe/spire) | Apache-2.0 (11 358B) | 2633 | Emite un **SVID** por agente: identidad verificable **sin secreto estático**. CNCF graduado. Es el *quién es el proceso* |
| Identidad del usuario y delegación | [casdoor/casdoor](https://github.com/casdoor/casdoor) | Apache-2.0 (11 357B) | 14931 | OIDC/OAuth 2.0 + SSO + MFA, con posicionamiento **agent-first**. Es el *de parte de quién actúa*. **Madurez de IAM real (2020), no de proyecto 2026** |
| Decisión por llamada | [openfga/openfga](https://github.com/openfga/openfga) | Apache-2.0 (10 176B) | 6184 | **El chequeo que falta.** ReBAC estilo Zanzibar: *¿esta identidad puede sobre este objeto?*. **No se elige por lista: es el motor que ToolHive ya consulta** |
| Punto de intercepción | [stacklok/toolhive](https://github.com/stacklok/toolhive) | Apache-2.0 | 2353 | Donde se mete el chequeo: cada MCP server aislado y **política aplicada por request** |
| Catálogo del plano MCP | [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | Apache-2.0 (11 357B) | 4876 | Registry + proxy delante de MCP/A2A/REST. **Se despliega junto a ToolHive, no en vez de** |
| Egreso | [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | Apache-2.0 (11 345B) | 1020 | **El único firewall de egreso de agentes que existe con ≥200★.** Sin esto, el sandbox aísla el filesystem y deja la red abierta |
| Compuerta de instalación | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) + [snyk/agent-scan](https://github.com/snyk/agent-scan) | Apache-2.0 | 27409 / 3276 | Ninguna skill ni MCP server entra sin escanear. **Los dos, igual que los dos escáneres MCP de la receta 7** |
| Catálogo de skills | [iflytek/skillhub](https://github.com/iflytek/skillhub) | Apache-2.0 (11 346B) | 5478 | Qué skill, qué versión, en qué agente. Es el inventario que el auditor pide |
| Andamiaje de política | [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit) | **MIT** (1 074B) | 6598 | El único repo medido que junta política + identidad zero-trust + sandboxing. **Se usa como andamio, no como servicio** |
| Política declarativa | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) + [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 | 12508 / 4668 | Reglas versionadas fuera del prompt. Cerbos es **open-core limpio**: lo pago es servicio aparte, **sin carve-out en el árbol** |

**Cómo se arma, en orden, y de nuevo el orden importa:**

1. **SPIRE primero, y vacío.** Emitir SVIDs antes de tener una sola política. Un agente que ya
   usa API keys estáticas no se migra a identidad verificable: se reescribe el borde.
2. **Casdoor con token exchange (RFC 8693), no con un service account compartido.** El patrón que
   funciona es **SPIFFE para autenticar el workload + intercambio de token para el contexto del
   usuario**. **SPIFFE autentica, no autoriza** — confundirlo es el error de diseño más común de
   esta capa.
3. **OpenFGA detrás de ToolHive, con el modelo de permisos del cliente, no uno genérico.** Acá
   está el valor facturable: traducir "quién puede qué" del negocio a un modelo ReBAC es
   consultoría, y es lo que ningún producto trae puesto.
4. **pipelock en el mismo sprint que la jaula, no después.** Filesystem y red se aíslan juntos.
5. **SkillSpector + agent-scan en CI como portero de instalación**, y `skillhub` como inventario.
   La cadena de suministro **se corrió del paquete npm a la skill**, y esta es la capa nueva.
6. **El audit trail se diseña a mano y se dice que es a mano.** La revisión MCP vigente resuelve
   autenticación y **no define formato de audit trail**: el esquema de eventos es entregable
   propio, no configuración.

**Lo que hay que decirle al cliente, y conviene decirlo en la primera reunión:**

- **OAuth 2.1 sigue siendo Internet-Draft** (borrador -16, septiembre de 2026), con hito de
  working group en **diciembre de 2026**. La autorización empresarial gestionada de MCP se lista
  como estable; **el transporte de autorización todavía se mueve.** Se construye con versionado de
  la capa de auth, no asumiendo que el estándar ya cerró.
- **La alternativa cerrada está GA y es lock-in:** Microsoft **Entra Agent ID**, GA abril de 2026.
  La asimetría no se tapa: se usa como argumento de arquitectura.
- ⚠️ **Dato de una sola fuente secundaria, sin corroborar:** un análisis de MCP servers open source
  reporta **53% con API keys estáticas y sólo 8.5% con OAuth**. La dirección coincide con lo
  observable; **la magnitud no se cita a un cliente como dato firme.**

**Esfuerzo:** 8-10 semanas sobre un stack que ya tiene la receta 7 montada; 14-16 desde cero
(porque los puntos 1 y 2 tocan el borde de la aplicación, no una capa lateral).

**Entregable medible:** (a) cada agente con identidad verificable y **cero credenciales de larga
vida**, (b) un modelo de autorización ReBAC versionado en repo, (c) **un log por tool call con
identidad del agente, identidad del usuario delegante, decisión y motivo** — que es exactamente lo
que pide el procurement regulado, (d) egreso denegado por defecto con allowlist justificada, y
(e) ninguna skill en el entorno sin escaneo y entrada en el catálogo. **Los cinco son auditables
por un tercero y ninguno existe como producto comprable hoy.**

**Dónde aplica por región:** **North America** (el audit trail por llamada ya está en los pliegos
y la gobernanza es la barrera declarada #1), **EMEA** (AI Act en aplicación general desde agosto
de 2026) y **LATAM** (las empresas proactivas adoptan los principios del AI Act como estándar de
facto anticipando la ley local, así que **el trabajo se reutiliza entre las dos regiones**).

## Receta 19 — La jaula sobre el Kubernetes que el cliente ya opera *(nueva, pase 10 — EMEA y APAC)*

**Para quién.** El cliente que ya tiene Kubernetes y cuyo contrato o regulación dice que **nada
sale del perímetro** — EMEA soberano, o APAC con localización de datos exigida por ley.

**La pieza que cambia esto respecto del pase 6:** `kubernetes-sigs/agent-sandbox` **(4 693★,
Apache-2.0, SIG de Kubernetes, push de hoy)**. No implementa aislamiento propio: define el objeto
de sandbox y **delega en el `RuntimeClass`**. Eso significa que el aislamiento fuerte lo da gVisor
o Kata **dentro del cluster que el cliente ya audita**, sin plano de cómputo nuevo y sin SaaS.

| Capa | Pieza | Licencia | Nota |
|------|-------|----------|------|
| Objeto de sandbox | [kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) | Apache-2.0 (11 357B) | **Gobernanza de SIG de Kubernetes** — el argumento que gana una revisión de arquitectura |
| Aislamiento real | [gvisor/gvisor](https://github.com/gvisor/gvisor) **o** Kata, vía `RuntimeClass` | Apache-2.0 (14 110B) | **Slug canónico: `gvisor/gvisor`**, no `google/gvisor` |
| Runtime autohospedado alternativo | [e2b-dev/runtime](https://github.com/e2b-dev/runtime) | Apache-2.0 (11 347B) | **El repo que se autohospeda (1 870★)**, no el SDK de 14 980★ |
| Opción APAC con origen regional | [TencentCloud/CubeSandbox](https://github.com/TencentCloud/CubeSandbox) | Apache-2.0 (**bundle 25 798B**) | ⚠️ Licencia **compuesta** con BSD-2-Clause embebido: las obligaciones de aviso incluyen lo vendorizado |
| Egreso | [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) | Apache-2.0 | Default deny. En un despliegue soberano es la mitad del requisito |
| Diagnóstico | [monasticacademy/httptap](https://github.com/monasticacademy/httptap) | MIT | *"¿a dónde llamó el agente?"* sin root. ⚠️ **Sin push desde 2026-06-15**: herramienta, no dependencia |

**Orden:** `RuntimeClass` y política de red **antes** del primer agente → `agent-sandbox` como
objeto → `pipelock` default-deny con allowlist justificada por servicio → recién entonces el
harness. **Esfuerzo:** 4-6 semanas si el cluster ya tiene gVisor o Kata disponible; 8-10 si hay
que introducir el runtime de contenedor (y esa introducción es un proyecto de plataforma, no un
ítem de esta receta).

**Lo que NO se promete acá:** que el aislamiento del contenedor equivale al del hipervisor. gVisor
pone un kernel en espacio de usuario; Firecracker/Kata dan kernel propio. **Si el cliente pregunta
"¿y si el agente escapa del contenedor?", la respuesta honesta depende del `RuntimeClass` elegido
y se escribe en el documento de arquitectura, no se contesta en la reunión.**

## Receta 20 — Los **cuatro momentos de decisión**: el control que se compone porque no se vende *(nueva, pase 11)*

**Por qué existe, y por qué corrige a la receta 18.** La receta 18 armó la autorización *por
llamada* con primitivos genéricos (SPIRE + Casdoor + OpenFGA + ToolHive) porque el pase 10 midió
**cero producto agentic** en ese plano. **El pase 11 ensanchó la consulta y encontró siete repos
permisivos que sí hacen el trabajo** — `agent firewall stars:>=200` devuelve **11**, no 1. Esta
receta no reemplaza la 18: **le pone adelante la pieza que faltaba y ordena los cuatro momentos.**

**La idea central, y es lo que hay que explicarle al cliente antes de cotizar:** hay **cuatro
momentos** en los que se puede decir "no" a un agente, **y ninguno cubre a los otros tres**.

| # | Momento | Qué pregunta | Pieza (licencia leída) | Stars |
|---|---------|--------------|------------------------|-------|
| 1 | **Antes de instalar** | *¿este artefacto es seguro?* | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) + [snyk/agent-scan](https://github.com/snyk/agent-scan) + [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) — Apache-2.0 | 27 414 / 3 276 / **7 622** |
| 2 | **Antes del merge** | *¿esta skill mejora o empeora el resultado?* | [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) — Apache-2.0 (11 431B) | **4 448** |
| 3 | **Durante la llamada** | *¿esta acción, ahora, se permite?* | [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) **o** [denoland/clawpatrol](https://github.com/denoland/clawpatrol) **o** [Justin0504/Aegis](https://github.com/Justin0504/Aegis) — Apache-2.0 / MIT / MIT | 1 122 / 1 097 / 524 |
| 3b | **Durante, hacia afuera** | *¿a dónde puede salir el dato?* | [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) — Apache-2.0 | 1 020 |
| 4 | **Después** | *¿qué hizo, y lo puedo probar?* | [chainloop-dev/chainloop](https://github.com/chainloop-dev/chainloop) — Apache-2.0 | 616 |

**Las piezas del momento 3, comparadas de verdad** (los tres fueron verificados archivo de
licencia en mano, no por badge):

| Pieza | Elegir ésta cuando | Límite real |
|-------|--------------------|-------------|
| **hol-guard** (1 122★, Apache-2.0) | Es el default: lo más grande usable, push de hoy, y **es el reemplazo vivo de `protectai/llm-guard`** (archivado 2026-07-08) que todo listado sigue recomendando | Comunidad chica; el soporte lo pone Globant |
| **clawpatrol** (1 097★, MIT, © Deno Land Inc) | **El cliente es regulado y pregunta quién mantiene esto.** Respaldo de una empresa de runtime establecida, no de un individuo | Más joven (creado 2026-04-28) |
| **AEGIS** (524★, MIT) | Se necesitan **audit trail criptográfico + aprobación human-in-the-loop + kill switch** juntos, y respaldo académico citable (arXiv 2603.12621, USC Viterbi) | El más chico de los tres |
| **ironcurtain** (684★, Apache-2.0) | La política la tiene que poder leer y escribir **alguien de negocio**: usa "constituciones" en inglés llano | El repo **pone un asterisco sobre la palabra "secure"**: citar la salvedad, no esconderla |
| **OpenGuardrails** (372★, Apache-2.0) | Se requiere **decisión local sin red** y **secretos sustituidos por placeholders** antes de que el request salga | ⚠️ **Su API de modelo todavía no es pública**: hoy sólo la mitad de reglas locales es desplegable |

**Cómo se arma, en orden:**

1. **Momento 3 primero, con reglas locales y en `dry-run`.** Desplegar hol-guard (o clawpatrol)
   **registrando y no bloqueando**, dos semanas. Lo que sale de ahí —la lista real de tool calls
   que el agente del cliente hace— es el insumo de la política. **Escribir la política antes de
   tener esa lista produce reglas que nadie puede defender en una reunión.**
2. **Recién después, el momento 1.** Escáner en la puerta de instalación. Va segundo porque es el
   más fácil de vender y el que menos riesgo saca: una skill maliciosa que nunca se instaló no
   explica el incidente del agente que borró una tabla con permisos legítimos.
3. **Momento 3b el mismo día que el momento 3.** `pipelock` en el borde de red. **Una jaula sin
   control de egreso aísla el filesystem y deja la red abierta, que es la mitad que exfiltra.**
4. **Momento 2 cuando ya hay flota.** `SkillEvaluator` en CI: corre **500+ reglas estáticas sin
   API key** (barato) y **mide el efecto de la skill comparando corridas con y sin ella** (el dato
   que convierte "agregamos una skill" en una decisión). Ver receta 21.
5. **Momento 4 desde el día uno, aunque vacío.** `chainloop` firmando. Es la diferencia entre
   decir que el agente se portó bien y poder demostrarlo — y es el expediente del CRA (receta 16).
6. **La autorización de la receta 18 (OpenFGA) va *detrás* del momento 3, no en su lugar.**
   hol-guard decide *"esta acción es riesgosa"*; OpenFGA decide *"esta identidad no puede sobre
   este objeto"*. **Son dos preguntas distintas y el cliente regulado necesita las dos.**

**Las dos piezas que NO se usan, y hay que decirlo en la propuesta** (ver trampas del pase 11):
**`FailproofAI/failproofai`** (10 135★) es **MIT + Commons Clause** y su definición de *"Sell"*
incluye *"fees for hosting or consulting/support services"* — **bloquea este engagement, no el
SaaS**; **`hardenrun/aif`** (1 963★) es **binario propietario en beta con recall remoto de
versiones**. Son los dos repos más grandes del plano y **los dos primeros que va a encontrar el
arquitecto del cliente si busca solo.** Llegar con esto leído es parte del valor.

**Esfuerzo:** 6-8 semanas para los momentos 3, 3b y 1 con política defendible. **No prometer el
momento 2 en el mismo tramo**: necesita flota andando para tener contra qué comparar.

## Receta 21 — **Eval-driven development** antes de que lo pida el cliente *(nueva, pase 11 — North America y LATAM)*

**Por qué existe, con la cifra que la justifica.** Gartner (2026-11-18) proyecta que el
*eval-driven development* pasa de **menos del 20% de los equipos de ingeniería en 2026 al 70% en
2028**, y que las organizaciones **con** infraestructura de harness tendrán **60% menos defectos
post-deploy** para 2028. Al mismo tiempo, esta KB midió que
**`eval driven in:name,description stars:>=200` devuelve 3 repos.** **La demanda tiene fecha y el
tooling del método no existe.** Eso es una receta, no una tendencia.

**Y el dato que la hace urgente, no interesante:** la adopción escaló (McKinsey: 27%→40% de las
empresas grandes escalando agentes) y **el impacto en EBIT quedó plano en 37%**. En LATAM la forma
es más cruda: **67% de las grandes empresas ya tiene IA en producción y sólo 23% puede mostrar
impacto medible** (BID/McKinsey). **El cliente no necesita otro agente: necesita el delta.**

| Orden | Pieza | Licencia (archivo) | Qué aporta |
|-------|-------|--------------------|------------|
| 1 | [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | Apache-2.0 | **La línea de base numérica, antes de tocar nada.** Es el paso 1 de la receta 5 y acá es el paso 1 otra vez |
| 2 | [apache/devlake](https://github.com/apache/devlake) | Apache-2.0 (25 182B) | **Métricas DORA sobre el CI que el cliente ya tiene.** Receta 17: ocho semanas **antes** del primer agente |
| 3 | [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | Apache-2.0 (11 431B) | La compuerta en el PR: **500+ reglas estáticas sin API key** + **el efecto de la skill con y sin ella**. Plantillas de CI reutilizables |
| 4 | [google/agents-cli](https://github.com/google/agents-cli) | Apache-2.0 (11 357B) | Crear, **evaluar** y desplegar skills como artefactos versionados, no como prompts pegados |
| 5 | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | MIT (1 052B, sin carve-out) | Evals como archivos en el repo, corriendo en CI. **MIT limpio: la pieza que se puede meter en el producto del cliente** |
| 6 | [future-agi/future-agi](https://github.com/future-agi/future-agi) **o** [langfuse/langfuse](https://github.com/langfuse/langfuse) | Apache-2.0 / MIT + carve-out `ee/` | La consola donde el cliente **ve** la serie de tiempo. future-agi es **Apache-2.0 sin carve-out → ofrecible gestionada** |
| 7 | [modelscope/evalscope](https://github.com/modelscope/evalscope) | Apache-2.0 | Evaluación en **el idioma del cliente**, no en el ranking global. Receta 14, obligatorio en LATAM |

**Cómo se arma, en orden, y el orden es la receta:**

1. **DevLake + DeepEval antes del primer agente.** Si el agente ya está desplegado, **cualquier
   número posterior es una opinión** — y la evidencia DORA dice que lo esperable es throughput
   arriba **y** estabilidad abajo al mismo tiempo, así que sin línea de base el cliente va a
   atribuir a la IA lo que ya creía.
2. **El eval se escribe como archivo en el repo del cliente, nunca en una consola SaaS.** Es la
   diferencia entre un entregable que el cliente opera y uno que abandona — y la cuarta predicción
   de Gartner dice que **70% abandona lo que construyó el forward-deployed engineering de un
   vendor** para 2028. **Esa predicción describe nuestro modo de falla, no el de la competencia.**
3. **SkillEvaluator en el PR, bloqueando, desde la primera semana.** Barato (reglas estáticas, sin
   API key) y es el único de la lista que responde *"¿esta skill sirve?"* contrastando corridas en
   vez de opinando.
4. **evalscope en español y portugués antes de elegir el modelo**, si el engagement es LATAM. El
   ranking global de embeddings no transfiere (tendencia 24).
5. **La consola al final y para el cliente, no para nosotros.** Una serie de tiempo de calidad que
   el cliente puede leer sin nosotros es lo que convierte el 23% que no puede probar impacto en un
   número presentable al board.

**Esfuerzo:** 4 semanas para los pasos 1-3 si el CI es accesible; **las 8 semanas de línea de base
del paso 1 corren en paralelo al resto del engagement, no lo bloquean.**

**Lo que esta receta NO promete:** que el eval haga buena a la IA. Mide. El ahorro o la mejora sin
eval de calidad es una hipótesis (tendencia 20) y con eval sigue siendo un número que puede salir
mal — **lo que cambia es que se sabe.**

## Receta 22 — **El expediente de equivalencia**: el entregable no es el Java, es la prueba de que hace lo mismo *(nueva, pase 12 — global, y la receta madre del plano de legado)*

**Cuándo.** El cliente tiene COBOL en producción y pide "modernización". **Esta receta va antes de
traducir una sola línea**, y es la que convierte el pedido en algo que se puede firmar.

**Por qué existe.** Tres hechos medidos el 2026-11-23 que apuntan al mismo lugar:

1. **Migrar es la peor de las tres categorías** del benchmark (bug fixing ≈ 2x implementar ≈ 2x
   migrar; pass rate global 16,9–42,5% contra >70% de los mismos modelos en SWE-bench Verified).
2. **En el 97% de los fallos el agente cree que resolvió la tarea**, y *"los bugs de COBOL son
   silenciosos: una salida incorrecta se ve correcta"*.
3. **No existe producto abierto que verifique la equivalencia**
   (`behavioral equivalence testing migration stars:>=50` → **0**;
   `differential testing migration stars:>=100` → **0**) y la única herramienta de test unitario de
   COBOL, `cobol-check`, **está archivada**.

**Por lo tanto: el riesgo del proyecto no está en traducir, está en no poder demostrar.** Y el
cliente no compra código, compra poder pasar el *change management* de un core.

**Las piezas, todas verificadas el 2026-11-23 (licencia leída del archivo):**

| Paso | Pieza | Licencia | Por qué ésta |
|---|---|---|---|
| 0. Inventario | [graphify](https://github.com/Graphify-Labs/graphify) | **Apache-2.0** (152 472★) | AST determinista con tree-sitter sobre código + JCL + configs + docs. **Permisiva y la más grande del plano.** |
| 0b. Grafo verificable | [joern](https://github.com/joernio/joern) | **Apache-2.0** (3 663★) | Code Property Graph: data flow real, no afirmación del LLM. **Es lo que hace auditable el paso 1.** |
| 1. Reglas de negocio | el agente, con **cita obligatoria a líneas fuente** | — | El patrón está en [fabioalvesalmeida/cobol-modernization-agents](https://github.com/fabioalvesalmeida/cobol-modernization-agents) (Apache-2.0, **0★**): cada regla **citada a su programa y sus líneas**. Sin cita, no entra al expediente. |
| 2. Correr el original fuera del mainframe | [GnuCOBOL (OCamlPro)](https://github.com/OCamlPro/gnucobol) | ⚠️ **GPL-3.0** compilador / **LGPL-3.0** runtime | Permite ejecutar el COBOL del cliente **en un contenedor de CI** y capturar su comportamiento real. Sin extensiones z/OS: lo que no compile se marca y se prueba en el mainframe. |
| 3. **Golden master** | salidas del original sobre datos de producción enmascarados | — | `golden master testing stars:>=50` → **2**: la técnica correcta casi no tiene software. Se arma: fijar entradas, capturar salidas, versionarlas como artefacto firmado. |
| 4. Traducir | [Azure-Samples/Legacy-Modernization-Agents](https://github.com/Azure-Samples/Legacy-Modernization-Agents) (MIT, 234★) y/o [opensourcecobol4j](https://github.com/opensourcecobol/opensourcecobol4j) | MIT / ⚠️ **GPL-3.0** | **Decisión de la primera semana, no de la última:** el transpilador mantenido es **GPL-3.0**. Si corre en la infraestructura de Globant como servicio, hay que resolverlo legalmente antes. |
| 5. Diferencial | ejecutar original y migrado sobre el mismo golden master | — | **El paso que no se puede saltar.** Toda diferencia es un hallazgo, no un ajuste. |
| 6. Integración contra z/OS | [Galasa](https://github.com/galasa-dev/galasa) | **EPL-2.0** (16★, Open Mainframe Project) | La pieza operable más cercana al hueco que dejó `cobol-check`. 16★ y respaldo de Linux Foundation: **se elige por el respaldo, no por la tracción.** |
| 7. Acceso al mainframe | [Zowe](https://github.com/zowe/zowe-cli) | **EPL-2.0** (139★) | Datasets, jobs, CICS/Db2 **sin credenciales de operador en un script**. `mainframe agent mcp stars:>=10` → **0**: el servidor MCP sobre Zowe **no existe y es IP propia** (ver receta 13 para la forma). |
| 8. Jaula y evidencia | recetas **7**, **18** y **16** de esta KB | Apache-2.0 / MIT | El agente toca fuente del core: autorización por llamada (18) y evidencia firmada (16) no son opcionales acá. |

**Lo que se entrega (y es el producto):** un expediente por programa migrado con (a) la regla de
negocio citada a líneas fuente, (b) el golden master usado, (c) el diferencial corrido y su
resultado, (d) la firma y el hash de los artefactos, (e) la lista explícita de **lo que no se pudo
probar**. **Ese último punto es el que da credibilidad al resto** — y es lo que un agente, por el
97%, nunca va a declarar solo.

**Lo que NO hay que prometer:** porcentaje de automatización. Las cifras de vendor que circulan
(70–85%, 93%) **no tienen fuente primaria** y el único número con metodología publicada dice que
**migrar es la categoría más débil**. Se promete el expediente y la cobertura, no la tasa.

---

## Receta 23 — **Registro de ICT legado para DORA**: el inventario que pide el regulador, generado del código *(nueva, pase 12 — la receta de EMEA)*

**Cuándo.** Entidad financiera europea, con mainframe o sistemas de más de 15 años, que ya pasó por
el primer ciclo del registro de información de DORA.

**El gancho regulatorio, con lo confirmado separado de lo que no:**

- ✅ **Confirmado (DNB, banco central neerlandés):** el **registro de información** de acuerdos con
  terceros de TIC (**Art. 28(3)**) tuvo su **primer ciclo obligatorio en 2026**, con fecha de
  reporte **20 de marzo de 2026** en Países Bajos; **las ventanas varían por autoridad nacional**.
  Es, según comentario de práctica, **el artefacto de DORA más escrutado del año**, con validaciones
  más estrictas que el simulacro de 2024.
- ⚠️ **No confirmado contra el Diario Oficial desde este entorno:** que **DORA nombre explícitamente
  los sistemas heredados** y exija **evaluarlos al menos anualmente y antes de conectarles
  tecnología nueva** (**Art. 8**). Fuentes de vendor coinciden; **hay que verificar el texto antes
  de ponerlo en una propuesta.** La receta funciona igual, porque el registro del Art. 28(3) sí está
  confirmado y necesita el mismo insumo.

**La receta.** Lo que el regulador pide es un **inventario con dueño, dependencia y estado de
soporte**. Eso **es la salida de la capa de comprensión**:

1. **graphify** (Apache-2.0) sobre el monorepo del core + JCL + configs → qué programas existen, qué
   llaman, qué datasets tocan.
2. **joern** (Apache-2.0) → data flow: qué programa toca datos de cliente. **Esto es lo que
   convierte un inventario de TI en un inventario de riesgo**, que es lo que DORA mira.
3. Cruce con el **registro de contratos de terceros**: los componentes sin contrato vigente y sin
   dueño son el hallazgo. **El punto débil que el comentario de práctica señala para 2026 son
   justamente los contratos de legado sin renegociar.**
4. **Evidencia:** receta 16 (expediente CRA) ya monta firma y hash; se reusa tal cual. El entregable
   es reproducible: se regenera y se vuelve a firmar en cada ciclo anual.
5. **Salida** en el formato del regulador nacional, no en un dashboard.

**Por qué es servicio y no producto:** `CRA cyber resilience act sbom stars:>=50` devolvió **1** (una
awesome-list) en el pase 9, y este pase no encontró **nada** que ensamble el inventario contra el
artículo. **Las piezas son Apache-2.0 y el ensamblado contra el reglamento no existe.** Mismo patrón
que la receta 16, otro reglamento, otra fecha.

⚠️ **Nota de licencia específica de EMEA:** si se usa [TypeCobol](https://github.com/TypeCobolTeam/TypeCobol)
para el parsing incremental, su licencia es **CeCILL-C** —copyleft débil con **ley aplicable
francesa**— y la API la reporta `NOASSERTION`. **Un cliente europeo con oficina legal propia lo va a
mirar; conviene llegar con la respuesta.**

---

## Receta 24 — **Cosecha de conocimiento antes de la jubilación** *(nueva, pase 12 — LATAM y APAC)*

**Cuándo.** El cliente tiene COBOL en producción y **tres personas que lo entienden**, dos de ellas
a menos de cinco años de jubilarse. **Esta receta no migra nada, y ahí está su valor: se puede
vender y entregar en 4–8 semanas, sin tocar producción.**

**Por qué estas dos regiones.** Dos señales independientes, por caminos distintos, apuntan al mismo
riesgo —**la gente, no el código**:

- **APAC / Japón:** el informe de **METI** sobre el *precipicio digital de 2025* plantea que los
  ingenieros de COBOL **se jubilan más rápido de lo que los sistemas se modernizan**, y el mercado
  se organizó alrededor de eso (**COBOL PARK**, la JV de **FPT + SCSK**, ~¥500 000 M; **Fujitsu
  Application Transform**, cuyo producto declarado es **generar documentos de diseño desde el código
  fuente** — o sea: **el vendor más grande de la región ya validó que lo que se compra primero es la
  documentación, no la migración**).
- **LATAM / Brasil:** la edad promedio reportada de los programadores COBOL activos supera los **55
  años** (⚠️ sin fuente primaria), mientras la modernización del core ya es práctica común por
  **Pix y Open Finance**, con **~R$ 50,4 mil millones** de inversión bancaria en tecnología en 2026
  (⚠️ vía blogs que citan la **Pesquisa FEBRABAN/Deloitte 2026**) y **Strangler Fig** como patrón
  recomendado: el legado **se queda** como ledger. **Si el legado se queda, entenderlo no es un paso
  previo a la migración: es el entregable.**

**La receta, y el detalle que la hace de esta región:**

1. **graphify** (Apache-2.0) o **Understand-Anything** (MIT) sobre el repositorio completo → grafo.
2. **joern** (Apache-2.0) → dependencias reales y flujo de datos.
3. **Entrevistar a las tres personas contra el grafo**, no contra una hoja en blanco. El grafo
   produce las preguntas: *"este programa escribe en este dataset y nadie lo llama, ¿por qué
   existe?"*. **Es la diferencia entre 6 semanas y 6 meses.**
4. ⚠️ **El modelo de embeddings se elige por el idioma del comentario del código, no por el ranking
   global.** Los comentarios del COBOL de un banco brasileño están **en portugués**, y los de uno
   mexicano **en español**. Vale la tendencia 24 completa (MTEB-BR: un modelo **3.º global queda
   49.º** en portugués de Brasil) y el costo de la tendencia 18 (español y portugués consumen
   **30–60% más tokens**). → **Correr la receta 14 primero**: una semana, y decide el stack.
5. **Entregables:** documentación por programa con cita a líneas fuente, mapa de dependencias,
   **lista de zonas sin dueño**, y el grafo como servicio consultable que queda operando.
6. **Después**, y sólo después, se discute migrar — con la receta 22 y el expediente.

**El cero que lo justifica:** `cobol agente español stars:>=5` → **0**;
`legacy modernization portugues stars:>=1` → **0**; `cobol documentation generator stars:>=10` →
**0**. **Séptimo pase consecutivo con cero en español, y esta vez el plano es el que más duele: el
código está comentado en el idioma de la región y el analista que queda también habla en ese
idioma.** No hay producto que competir: hay un hueco donde Globant ya tiene la gente.

**Lo que NO hay que prometer:** que el grafo reemplaza a las tres personas. Las reemplaza **en
parte** y recién después de que ellas lo corrijan. **Se vende como seguro, no como sustitución** — y
esa honestidad es lo que hace que las tres personas colaboren en vez de bloquear el proyecto.

---

## Lo que NO conviene prometer

1. **Merge automático.** Ninguna receta acá mergea sin humano. Gartner proyecta >40% de
   abandono de proyectos agentic para 2027; el camino más rápido a ese 40% es un agente con
   permiso de escritura sin revisión.
2. **Que el stack es "todo open source" sin leer las licencias.** Seis plataformas de este
   vertical con más de 470.000 estrellas combinadas no son OSI: n8n, Dify, NocoBase, Phoenix y
   Twenty (parcial). Decirlo antes de la arquitectura, no en la auditoría del cliente.
3. **Benchmarks de SWE-bench como compromiso contractual.** Las cifras públicas de agentes
   open source de 2026 no se pudieron verificar en este ciclo contra una fuente primaria.
   Medir sobre el repo del cliente con DeepEval y comprometerse a eso.
4. **Fechas regulatorias sin verificar el texto oficial.** La fecha de cumplimiento pleno de
   alto riesgo del AI Act **está en disputa entre fuentes consultadas este ciclo** (agosto 2026
   vs diciembre 2027). Es el tipo de dato que no se pone en un contrato de segunda mano.
5. **Costo por tarea estable.** Es la variable más volátil del vertical y la que más creció
   como preocupación. Poner techo con TokenEconomizer y facturar con el techo explícito.
6. **"Agentes en producción" como si fuera un estado definido.** El rango publicado va de
   **8.6% a 70%** según cómo se defina. **Definir el término en la propuesta** —SLA, on-call,
   audit trail— y medir contra esa definición. Sin eso, cualquier cifra que se cite es refutable
   con otra del mismo rango.
7. **Identidad de agentes resuelta con open source.** No lo está: `thunder-id/thunderid` (621★) es
   el único repo de la categoría con ≥500★ en todo GitHub, el borrador AIMS no tiene adopción de
   working group, la revisión MCP `2026-07-28` **no define formato de audit trail**, y OAuth 2.1
   **sigue siendo Internet-Draft**. La opción madura es propietaria (Entra Agent ID, GA abril
   2026) y genera lock-in. **Declarar el hueco; no simular que está cerrado.**
8. **Que `microsoft/agent-framework` sea una base disponible.** Microsoft lo documenta como el
   sucesor open source de AutoGen y Semantic Kernel, pero **no es clonable anónimamente** (tercer
   pase consecutivo de esta KB que no lo alcanza). Lo que sí es público: `agent-framework-go`
   (696★) y los samples. Y **AutoGen está archivado con una advertencia explícita de Microsoft
   contra su uso en producción.**
9. **Un escáner de seguridad MCP porque lo recomendó un artículo.** Tres de los cuatro que
   devuelve una búsqueda tienen **0 estrellas** y uno **no tiene archivo de licencia**. Correr
   `ossf/scorecard` antes de adoptar, siempre.

## Receta 25 — El gate de accesibilidad en el pipeline *(nueva, pase 13 — las cuatro regiones)*

**Problema:** el cliente descubre los incumplimientos en una auditoría externa, cuando ya están en
producción y cuestan un rediseño.

**Stack, todo permisivo salvo donde se indica:**

1. **Lint (el turno más a la izquierda que existe):** `jsx-eslint/eslint-plugin-jsx-a11y` (**MIT**,
   3.632★). Falla en el commit, antes de que exista un navegador. Es la capa más barata del plano y
   la que más gente se saltea.
2. **Motor en CI:** `dequelabs/axe-core` (**MPL-2.0**, 7.906★) vía `dequelabs/axe-core-npm`
   (**MPL-2.0**) dentro de Playwright, **o** `GoogleChrome/lighthouse` (**Apache-2.0**, 31.223★) si
   el cliente ya corre Lighthouse CI para performance —en ese caso se activa la categoría a11y y no
   se agrega herramienta nueva—.
3. **Ensamble y número único:** `jrpool/testaro` + `jrpool/testilo` (**MIT**, © CVS Health):
   **1.300 pruebas de 12 motores con reporte normalizado**. Resuelve el problema real —cada motor
   reporta distinto y el cliente quiere *un* número comparable entre sprints—. Alternativa
   Apache-2.0 más chica: `Andersseen/ally` (axe-core + Equal Access + Alfa + QualWeb + teclado,
   normaliza y deduplica).
4. **Monitoreo visible:** `pa11y/pa11y-dashboard` (**GPL-3.0**, 1.098★) sobre `pa11y/pa11y-ci`
   (LGPL-3.0). Se despliega como servicio propio: el copyleft no contamina el código del cliente.

**La regla que hace que esto no mienta:** el gate **falla el build** por las reglas decidibles
(contraste, `alt` ausente, roles inválidos, orden de tabulación roto) y **abre un ticket
`needs_review`** —nunca un `pass`— por lo que exige juicio humano. Sin esa segunda categoría el
pipeline reporta verde sobre el **60–70% de los tipos de incumplimiento que no sabe medir**
(tendencia 43).

## Receta 26 — Remediación en la fuente, con diff aprobado por humano *(nueva, pase 13 — la receta de North America)*

**Problema:** el cliente norteamericano tiene riesgo de demanda **ahora** (3.117 demandas web
federales en 2025, +27%; 5.006 Title III en el primer semestre de 2026) y el mercado le ofrece un
overlay, que es la pieza con **20–27% de los demandados encima**.

**Por qué el overlay no es una opción, en una frase para la reunión:** ningún tribunal sostuvo que
un overlay satisfaga la ADA, la FTC multó a accessiBe, y en febrero de 2026 avanzó parcialmente una
class action contra UserWay. **Vender la capa de IA que reescribe el DOM es vender el producto que
está siendo demandado.**

**El cableado, que es el modelo que ya usan los dos agentes licenciados del tier:**

1. **Detección** con el gate de la receta 25 → inventario priorizado por criterio WCAG 2.1 AA
   (el nivel que exige `28 CFR 35.200(b)`).
2. **El agente propone un *diff al código fuente***, no un parche en runtime. Patrón de referencia:
   `Maximilian741/508-Agent` (**MIT**) para documentos —reglas deterministas primero, inferencia
   semántica sólo como *fallback*, **aprobación humana por cada fix**— y
   `zivtech/accessibility-skills` (GPL-3.0) para el flujo planner → critic → tester Playwright/axe →
   revisión con lector de pantalla.
3. **Verificación con el oráculo real:** `nvaccess/nvda` (**GPL-2.0-or-later con dos excepciones**).
   Punto de licencia que decide la viabilidad del engagement: **NVDA se *usa* como lector de
   pantalla para probar, no se *enlaza* en el producto**, así que su copyleft **no alcanza al código
   del cliente**. Esa distinción hay que tomarla en la semana uno, igual que la del transpilador
   GPL en el plano de legado (tendencia 38).
4. **Lo que no se automatiza se presupuesta:** assessments guiados de
   `microsoft/accessibility-insights-web` (**MIT**) para la parte que decide un humano.

**El entregable que se factura** no es "el sitio cumple": es **el inventario, los diffs aprobados,
la evidencia de regresión y el expediente de la receta 27**. Es defendible en litigio, y "cumple" no.

## Receta 27 — El expediente de conformidad, y el repo oficial está muerto *(nueva, pase 13 — EMEA y el sector público de NA)*

**Problema:** la EAA (vigente desde 2025-06-28) y ADA Title II (2027-04-26 / 2028-04-26) no piden
un sitio bonito: piden **poder demostrar conformidad**. El formato de ese expediente es el
**ACR/VPAT**, y la herramienta oficial de la GSA, `GSA/openacr` (**CC0-1.0**, 130★), tiene el
**mainline muerto desde 2024-03-12**.

**Cómo armarlo igual:**

1. **El formato sí sirve** —está adoptado y es CC0—: se usa el esquema de `GSA/openacr` y **se
   asume su mantenimiento**. **Ojo con la licencia, que es una mezcla declarada:** el proyecto es
   dominio público + CC0, **excepto los archivos de datos de WCAG 2.0 y 2.1 embebidos**, que están
   bajo la **W3C Software and Document Notice and License**. Al redistribuir el expediente, esa
   parte viaja con la licencia del W3C.
2. **Generación del borrador:** `zivtech/accessibility-skills` ya redacta ACR **en formato
   OpenACR**. Es GPL-3.0: se corre como herramienta interna, no se empaqueta en el producto.
3. **Los documentos, que es la mitad olvidada de la EAA:** `veraPDF/veraPDF-library` valida
   **PDF/UA parte 1 y 2**. **Usar la opción MPL-2.0** —el repo es de **doble licencia**, con
   `LICENSE.MPL` y `LICENSE.GPL` en la raíz, y la API de GitHub reporta sólo GPL-3.0 (tendencia 44)—.
   Un PDF de términos y condiciones inaccesible incumple igual que el HTML.
4. **El nivel objetivo se fija contra la norma, no contra WCAG directamente:** en EMEA la conformidad
   se demuestra contra **EN 301 549**, y **hay que confirmar su versión vigente** antes de firmar:
   una fuente indica que la **4.1.1 mueve los requisitos web a WCAG 2.2 AA** mientras otras siguen en
   2.1 AA.

## Receta 28 — Un artefacto, cuatro regímenes: el plano con mayor reuso transregional *(nueva, pase 13 — APAC y LATAM)*

**El hecho que la habilita:** las cuatro regiones apuntan a **la misma base técnica**. NA exige
**WCAG 2.1 A y AA** (`28 CFR 35.200(b)`); EMEA lo exige vía **EN 301 549**; APAC lo exige vía
**JIS X 8341-3 AA** (Japón), **KWCAG** (Corea) y el **Digital Service Standard** (Australia), todos
mapeados sobre WCAG; y en LATAM el instrumento local **deriva del mismo estándar** (Argentina adoptó
WCAG 2.0 por disposición de 2014; México apunta a WCAG 2.1 AA según NMX-I-270-NYCE-2022).

**Entonces el entregable se construye una vez:** un sitio que pasa **WCAG 2.1 AA** (o 2.2 AA si se
confirma EN 301 549 v4.1.1) **con el expediente de la receta 27** satisface simultáneamente cuatro
regímenes, y **sólo cambia la carátula del expediente**: ACR/OpenACR para NA, declaración de
conformidad contra EN 301 549 para EMEA, el set JIS AA + 18 criterios para Japón.

**Es la misma economía que el pase 8 de `retail-kb` encontró en GS1** —un element string correcto
cubría China e India a la vez— y **acá cubre cuatro regiones en vez de dos**, sin una línea de
copyleft en el camino si se usa el stack de la receta 25.

**Los dos ganchos comerciales concretos, por región:**

- **Japón, con fecha y con la admisión publicada:** la Agencia Digital fija **2027-03-31** para
  JIS AA + 18 criterios y **reporta al 2026-03-31 conformidad sólo parcial con el nivel A** en su
  propio sitio. Es el único caso de las cuatro regiones donde **el regulador documenta su propio
  atraso**: un cliente del sector público japonés tiene 16 meses y un precedente incómodo.
- **LATAM, sin esperar el plazo local:** el trabajo hecho para un cliente EMEA bajo EN 301 549
  **se reutiliza casi íntegro**, lo que permite vender conformidad en LATAM **antes** de que se fije
  la fecha local —y el pase 13 no pudo fechar ninguna de las tres jurisdicciones principales
  (ver `intel/market.md`, LATAM)—. Es el patrón que esta KB ya registró en el pase 10: las empresas
  proactivas de la región adoptan el estándar europeo como de facto.

---
*Ver también: `verticals/solutions.md` (plataformas) y `intel/market.md` (contexto regional).*

---

## Pase 14 (2026-11-29) — recetas del plano del **gobierno del dato**

Las cuatro recetas usan **sólo** piezas verificadas en este pase (licencia leída por bytes,
existencia por `ls-remote` el 2026-11-29). Ninguna incluye Airbyte, lakeFS, Soda Core, Chat2DB,
SQLBot ni WrenAI: están nombradas como contraejemplos y **por qué** quedan fuera.

### P37 — El agente de linaje, que es la pieza que falta (brecha de 332x)

**El hueco:** el substrato de linaje suma 44.169 ★ y lo que lo lee con un LLM suma 133 ★.

**Cómo se arma, todo Apache-2.0:**

1. **Emisión** — [`OpenLineage/OpenLineage`](https://github.com/OpenLineage/OpenLineage) (2.791 ★,
   Apache-2.0) como **especificación**, no como producto: sus integraciones de Airflow/Spark emiten
   eventos `RunEvent` sin que haya que escribir el modelo de datos.
2. **Almacén y API** — [`MarquezProject/marquez`](https://github.com/MarquezProject/marquez)
   (2.316 ★, Apache-2.0), implementación de referencia; su API REST es el punto de lectura.
3. **Catálogo de negocio** — [`open-metadata/OpenMetadata`](https://github.com/open-metadata/OpenMetadata)
   (15.903 ★, Apache-2.0) para glosario, propietario y clasificación. Es lo que convierte un grafo
   técnico en una respuesta que un humano acepta.
4. **La pieza a escribir** — un servidor MCP que exponga tres herramientas sobre Marquez:
   `upstream_of(dataset)`, `downstream_of(dataset)` y `owner_of(dataset)`. Se parte de
   [`knaisoma/data-olympus`](https://github.com/knaisoma/data-olympus) (31 ★, Apache-2.0, vivo) en
   lugar de empezar de cero.
5. **Cliente** — [`dbt-labs/dbt-mcp`](https://github.com/dbt-labs/dbt-mcp) (626 ★, Apache-2.0) ya
   resuelve el lado dbt; el MCP propio cubre lo que dbt no ve (Spark, cargas externas, BI).

**Por qué es defendible:** las cinco piezas son Apache-2.0 íntegra, **se pueden entregar
compiladas, con la marca del cliente y operadas por el estudio** — las cuatro cosas que las
licencias del TREND 46 prohíben.

### P38 — Puerta de contrato de dato en CI (la receta más corta y la de licencia más limpia)

[`datacontract/datacontract-cli`](https://github.com/datacontract/datacontract-cli) (1.118 ★,
**MIT**) + [`bitol-io/open-data-contract-standard`](https://github.com/bitol-io/open-data-contract-standard)
(1.255 ★, Apache-2.0) como esquema + [`unionai-oss/pandera`](https://github.com/unionai-oss/pandera)
(4.540 ★, **MIT**) para la aserción en runtime.

- El contrato ODCS vive en el repo del **productor** del dato, no del consumidor.
- `datacontract test` corre en el pull request: si el esquema o la expectativa se rompe, **falla el
  PR del que rompió el dato**, no el dashboard del que lo consume tres días después.
- `pandera` valida el dataframe en el borde del pipeline con el mismo contrato como fuente.
- La plantilla de [`paypal/data-contract-template`](https://github.com/paypal/data-contract-template)
  (493 ★, Apache-2.0) sirve de punto de partida corporativo ya revisado por un legal grande.

**MIT + Apache-2.0 + MIT: cero condiciones de entrega.** Es la receta que se puede proponer en la
primera reunión sin consultar a nadie.

### P39 — Texto-a-SQL entregable, esquivando las cinco licencias del TREND 46

**Núcleo**: [`eosphoros-ai/DB-GPT`](https://github.com/eosphoros-ai/DB-GPT) (20.342 ★, **MIT**,
push 2026-11-29) — el único del tramo alto permisivo, vivo y entregable.
**Acceso a datos**: [`bytebase/dbhub`](https://github.com/bytebase/dbhub) (4.021 ★, MIT) como MCP
de lectura, o [`runekaagaard/mcp-alchemy`](https://github.com/runekaagaard/mcp-alchemy) (420 ★,
**MPL-2.0** — copyleft **por fichero**: se enlaza sin contaminar el resto del entregable).
**Capa semántica**: Cube **sólo tras enumerar los `LICENSE` de los paquetes que se empaqueten** (su
raíz son 254 B de ruteo), o tablas y métricas definidas en dbt-core (Apache-2.0) si se quiere
evitar esa auditoría.
**Juicio de la respuesta**: el agente propone SQL, el contrato de P38 valida la forma del resultado
y un humano aprueba la primera ejecución contra producción.

**Contraejemplos y el motivo exacto:** Chat2DB (*Managed Delivery* y OEM prohibidos), SQLBot (no se
puede quitar el logo → no hay white-label), WrenAI (AGPL-3.0 ya preenviada para módulos futuros),
pandas-ai (carve-out `/ee/` + 13 meses parado), Vanna (MIT perfecta, **archivada**).

### P40 — Portal de dato público para sector público LATAM, con el AGPL declarado

[`ckan/ckan`](https://github.com/ckan/ckan) (5.170 ★, **AGPL-3.0-or-later**) como portal —
es lo que usa el sector público en todo el mundo— más las piezas argentinas **MIT** ya escritas y
vivas, que son el único substrato de este plano con autoría LATAM:

- [`datosgobar/georef-ar-api`](https://github.com/datosgobar/georef-ar-api) (183 ★, MIT, push
  2026-11-25) — normalización geográfica, la pieza LATAM más estrellada y activa del plano.
- [`datosgobar/data-cleaner`](https://github.com/datosgobar/data-cleaner) (32 ★, MIT, push
  2026-10-26) — limpieza de dato **con reglas escritas en español**.
- [`datosgobar/series-tiempo-ar-api`](https://github.com/datosgobar/series-tiempo-ar-api) (41 ★,
  MIT, push 2026-10-19) — series de tiempo.
- Catálogo encima: OpenMetadata (Apache-2.0), **no** el propio CKAN, para que la parte que se
  personaliza y entrega quede fuera del alcance del AGPL.

**La trampa a declarar en la propuesta:** CKAN es una app web bajo AGPL. Alojarla modificada para el
organismo **activa la cesión de fuente de las modificaciones**. Se presupuesta como lo que es —las
modificaciones del portal se publican— y se deja fuera del AGPL todo lo que el estudio quiera
conservar, poniéndolo en el catálogo Apache-2.0 y en servicios propios que hablen por API.
**`datosgobar/portal-andino`** (52 ★, MIT, parado 2025-10-08) es la distribución argentina de CKAN
ya empaquetada: útil como referencia de integración, **pero parada hace 13 meses** — se mira, no se
hereda.

---

## Pase 15 (2026-11-29) — recetas del plano **post-cuántico**

Todas las piezas citadas fueron verificadas en este pase: existencia por `ls-remote`, licencia leída
en bytes, fecha = HEAD de la rama por defecto.

### P41 — El **CBOM que declara su propio punto ciego** (la receta base, y la que evita el fraude)

**Piezas:** [`cbomkit/sonar-cryptography`](https://github.com/cbomkit/sonar-cryptography)
(Apache-2.0, 1.872 ficheros) como motor + [`cbomkit/cbomkit`](https://github.com/cbomkit/cbomkit)
(Apache-2.0) para escanear repos git y emitir CBOM + **CycloneDX 1.6 / ECMA-424**
([`CycloneDX/specification`](https://github.com/CycloneDX/specification), Apache-2.0) como formato +
[`lashlux96/cbom-scout`](https://github.com/lashlux96/cbom-scout) (MIT) con `--fail-on-vulnerable`
como **gate de CI ya hecho** (exit 1 ante cripto Shor-vulnerable).

**Cableado:** `sonar-cryptography` corre en el pipeline sobre el repo → `cbomkit` consolida a CBOM
CycloneDX → `cbom-scout --fail-on-vulnerable` rompe el build → el CBOM se archiva como evidencia
fechada.

**⚠️ LA PARTE QUE NO ES OPCIONAL, y es la lección del 30-40% de p13 aplicada a este plano:
`sonar-cryptography` sólo detecta criptografía en **Java y Python**.** Un CBOM que no emita una
categoría explícita **`no-escaneado`** para Go, Rust, C/C++, .NET, firmware y dependencias binarias
está **afirmando cobertura que no tiene**. La regla de p13 se traslada literal: **un informe que
devuelve un porcentaje de cumplimiento sin categoría de «no cubierto» miente por construcción.**
Para C/C++ y binarios hay que decir que **no hay herramienta abierta** y presupuestar inspección
manual.

### P42 — **Un artefacto, cuatro regímenes** — con la excepción australiana escrita en el contrato

**Piezas:** [`open-quantum-safe/oqs-provider`](https://github.com/open-quantum-safe/oqs-provider)
(MIT) sobre [`openssl/openssl`](https://github.com/openssl/openssl) (Apache-2.0) para terminación
TLS **híbrida X25519MLKEM768 sin escribir cripto**; alternativa en C
[`aws/aws-lc`](https://github.com/aws/aws-lc) (Apache-2.0 **o** ISC) que ya integra
`mlkem-native`/`mldsa-native`; firma **ML-DSA** vía
[`bcgit/bc-java`](https://github.com/bcgit/bc-java) (MIT) en backend JVM o
[`pq-code-package/mldsa-native`](https://github.com/pq-code-package/mldsa-native) (Apache-2.0) en C;
Go vía [`cloudflare/circl`](https://github.com/cloudflare/circl) (BSD-3).

**Cableado:** un único perfil criptográfico (ML-KEM-768 para establecimiento de clave, ML-DSA para
firma) + **cuatro paquetes de evidencia distintos y nada más**: tabla de IR 8547 para NA, hoja de
ruta del NIS CG / NCSC-2028 para EMEA, lista CRYPTREC + CII Handbook para APAC, `DOC-ICP-01.01` v6.0
para LATAM. **La cripto es idéntica bit a bit; sólo cambia la portada.**

**⚠️ EXCEPCIÓN QUE INVALIDA LA RECETA EN UNA REGIÓN: ASD (Australia) NO RECOMIENDA híbridos.** Para
un encargo australiano hay que planificar **PQC puro** y un plazo de **fin de 2030**, no 2035. No
vender el mismo perfil en Canberra.

### P43 — **Emisión PQC sobre una PKI adoptable** (y no sobre la que ya no es open source)

**Piezas:** [`smallstep/certificates`](https://github.com/smallstep/certificates) (step-ca,
**Apache-2.0**) o [`Keyfactor/ejbca-ce`](https://github.com/Keyfactor/ejbca-ce) (**LGPL** — se
enlaza, no se absorbe) como CA + [`cert-manager/cert-manager`](https://github.com/cert-manager/cert-manager)
(**Apache-2.0**, commit el día del pase) para aplicar el perfil a miles de workloads sin tocar las
apps + [`openbao/openbao`](https://github.com/openbao/openbao) (**MPL-2.0**) para custodia de claves.

**⚠️ NO usar `hashicorp/vault`: es BUSL-1.1 con `Licensor: IBM` y una cláusula que prohíbe ofrecerlo
a terceros en hosted o embebido para competir con la versión paga.** Para un estudio de servicios eso
es exactamente el caso de uso. **OpenBao es el fork de fundación y es el que se cotiza.**

**Cableado:** `cert-manager` como punto único donde cambia el perfil → emisión por step-ca/EJBCA →
claves en OpenBao → el CBOM de P41 verifica que lo emitido coincide con lo inventariado. **Este es el
sitio donde la migración ocurre de verdad**: no en la librería, sino en quien emite y rota.

### P44 — El **agente que propone y jamás mergea**, calibrado contra una medición de fracaso

**La evidencia que fija el diseño:** [`aalquwayfili/pqc-migration`](https://github.com/aalquwayfili/pqc-migration)
(Apache-2.0) midió **160 intentos** en 4 configuraciones de agente local: **12 parches finales pasan
la verificación local y FALLAN los requisitos externos**. Y el issue #9 de
[`SeivenBell/tq-ledger`](https://github.com/SeivenBell/tq-ledger) (Apache-2.0) argumenta que **el
descubrimiento es un commodity**: un agente que sólo *encuentra* cripto vulnerable no supera a un
escáner estático.

**Por tanto el agente NO hace el descubrimiento ni tiene permiso de merge.** Cableado: CBOM de P41
(determinista) → el agente **propone un diff** y **justifica la prioridad** (confidencialidad ≥10
años, vida del certificado, exposición) → **gate de interoperabilidad obligatorio: el parche debe
negociar contra una SEGUNDA implementación independiente** (`liboqs` ↔ `aws-lc` ↔ `bc-java`), que es
precisamente el requisito externo que los 12 parches del estudio incumplieron → revisión humana →
merge. Base opcional:
[`oscarnoblesse/quantum-analyst-ai`](https://github.com/oscarnoblesse/quantum-analyst-ai)
(Apache-2.0, 474 ficheros) ya trae inventario CBOM, riesgo **Mosca** y demostrador híbrido, pero **se
declara en desarrollo**: se usa como andamio, no como producto.

### P45 — La **priorización por Mosca**, que es el entregable que nadie puede amortizar (y por eso se cobra)

El trend 51 mide que la capa de decisión está vacía **porque es a medida por organización**. Eso la
convierte en el servicio, no en el software. **Cableado:** CBOM de P41 → clasificar cada activo por
**años de confidencialidad requeridos** y **vida del certificado** → aplicar el **teorema de Mosca**
(si *vida de los datos* + *tiempo de migración* > *tiempo hasta el ordenador cuántico*, ya se va
tarde) → salida: una lista ordenada de qué se mueve antes de **2030** (escalón de IR 8547 — y ahora
**incluye P-256 y RSA-3072**, o sea todo el parque TLS instalado) y qué puede esperar a **2035**.

**El argumento que hace vendible esto HOY, con plazo a cuatro años: *harvest now, decrypt later*.**
El tráfico y los documentos capturados hoy se descifran después, así que para cualquier dato con
confidencialidad **≥10 años** el plazo efectivo **ya venció**. Es el único argumento del plano que no
depende de una fecha regulatoria — y por tanto el único que funciona igual en las cuatro regiones,
**incluidas México, Chile, Colombia y Argentina, donde no hay obligación fechada que citar.**

---

# Pase 16 (2026-11-30) — recetas del plano **i18n / localización**

### P46 — **El catálogo con una sola fuente de verdad de plural y género** (y por qué no se escribe a mano)

**Problema que se ve en producción:** el producto despliega un único `es` y un único `en`, el plural
está cableado con un `if (n === 1)`, y al entrar polaco (3 formas), árabe (6) o ruso (3) el catálogo
se rompe en sitios que no aparecen en los tests.

**Montaje concreto:**
1. **Datos de locale:** [`unicode-org/cldr`](https://github.com/unicode-org/cldr) (**Unicode-3.0**)
   como **única** fuente de reglas de plural y género. No derivar reglas propias: CLDR es el estándar
   además del código.
2. **Runtime:** [`unicode-org/icu`](https://github.com/unicode-org/icu) (**Unicode-3.0**) o, en JS,
   [`formatjs/formatjs`](https://github.com/formatjs/formatjs) (**MIT por paquete** — ojo, no hay
   `LICENSE` en la raíz: citar `packages/<pkg>/LICENSE.md` en el informe de licencias del cliente).
3. **Extracción en build:** [`lingui/js-lingui`](https://github.com/lingui/js-lingui) (**MIT**) para
   que el mensaje se extraiga del código y no se mantenga a mano, o
   [`i18next/i18next`](https://github.com/i18next/i18next) (**MIT**) si el cliente ya lo tiene.
4. **Para asimetría dura** (una lengua necesita 3 formas donde otra necesita 1):
   [`projectfluent/fluent`](https://github.com/projectfluent/fluent) (**Apache-2.0**), que la modela
   como ciudadana de primera clase en vez de forzar una clave por variante.

**Lo que esta receta compra y hay que decirlo así:** las 9 piezas de esta capa son **permisivas sin
excepción** (ningún copyleft), así que **todo esto es incrustable en un producto propietario del
cliente sin obligación recíproca.** Es la capa más segura del plano desde el punto de vista legal y
la que más gente reimplementa a mano sin necesidad.

### P47 — **TMS auto-hospedado para un cliente sin heredar una obligación de red** (la receta que decide la licencia antes de la arquitectura)

**La decisión, en una tabla, con la licencia leída de los bytes:**

| Pieza | Licencia real | ¿Hospedable para un cliente? |
|---|---|---|
| [`WeblateOrg/weblate`](https://github.com/WeblateOrg/weblate) (6.193 ★) | **GPL-3.0** — **no AGPL**, su §13 sólo *menciona* Affero | **SÍ.** GPL-3.0 **no tiene cláusula de red**: hospedarlo no dispara por sí mismo entrega de fuente |
| [`mozilla/pontoon`](https://github.com/mozilla/pontoon) (1.682 ★) | **BSD-3-Clause** | **SÍ, y sin reciprocidad alguna.** La única permisiva de verdad del tier |
| [`tolgee/tolgee-platform`](https://github.com/tolgee/tolgee-platform) (4.166 ★) | **Apache-2.0 en raíz + `ee/` NO COMERCIAL** | **Sólo excluyendo `ee/` y `/webapp/src/ee`.** Su `ee/LICENSE` prohíbe literalmente *«provide the software to third parties as a hosted or managed service»* |
| [`LibreTranslate/LibreTranslate`](https://github.com/LibreTranslate/LibreTranslate) (17.886 ★) | **AGPL-3.0** | **Con frontera.** Copyleft de **red**: exponerlo a terceros alcanza las modificaciones |
| [`argosopentech/argos-translate`](https://github.com/argosopentech/argos-translate) (6.701 ★) | **MIT** | **SÍ.** La salida permisiva para MT local. *(`LTEngine` **no** lo es: también AGPL-3.0)* |

**Montaje recomendado:** **Weblate** (GPL-3.0) como TMS + **Okapi** (Apache-2.0, GitLab) como capa de
filtros a XLIFF + **argos-translate** (MIT) como motor de sugerencias. **Resultado: ni una sola
obligación de red en el camino.** Si el cliente exige LibreTranslate por su API, **desplegarlo sin
modificar** y mantener las modificaciones propias en un servicio separado que lo consuma.

**Paso que no se puede omitir:** generar el informe de licencias **leyendo los ficheros**, y para la
capa de modelos **declarar explícitamente la licencia de los PESOS** aparte de la del código (P48).

### P48 — **MT soberana por región, con la licencia de los PESOS en el contrato** (no la del repositorio)

**El fallo que esta receta previene** es el de la tendencia 60: el equipo lee `Apache-2.0` en el
repositorio, despliega el modelo, y los **pesos** eran no comerciales.

**Receta, por región, con lo verificado y lo no verificado separado:**

| Región | Pieza | Licencia del **código** (leída) | Licencia de los **PESOS** |
|---|---|---|---|
| APAC / India | [`AI4Bharat/IndicTrans2`](https://github.com/AI4Bharat/IndicTrans2) | **MIT** (1.129 B, verificada) | citada **MIT** por listados oficiales — **no verificada**, HF inalcanzable |
| APAC / Japón | [`pfnet/plamo-translate-cli`](https://github.com/pfnet/plamo-translate-cli) | **Apache-2.0** (11.356 B, verificada) | **PLaMo Community License** — **leída en el README del repo**, hay que leer sus términos antes de usarla comercialmente |
| APAC / SEA | [`aisingapore/sealion`](https://github.com/aisingapore/sealion) | **no hay fichero** | **depende del modelo base**; el README advierte de restricciones comerciales si deriva de Llama3 |
| Global permisivo | [`Helsinki-NLP/Opus-MT`](https://github.com/Helsinki-NLP/Opus-MT) | **MIT** (verificada) | citada **CC-BY-4.0** — no verificada |
| Global permisivo | MADLAD-400 (Google) | — | citada **Apache-2.0** — no verificada |
| **A EVITAR salvo licencia aparte** | **NLLB-200** (código en [`facebookresearch/fairseq`](https://github.com/facebookresearch/fairseq), **ARCHIVADO**) | **MIT** (verificada) | citada **CC-BY-NC-4.0**: **prohíbe uso comercial**, y la restricción **se hereda a los *fine-tunes*** |

**Cláusula concreta para el contrato:** *«el proveedor declara la licencia de los pesos de cada
modelo desplegado, por artefacto, y no la del repositorio que lo contiene»*. **Es una frase y evita
el modo de fallo más caro del plano.** Y la regla operativa: **el modelo con más cobertura de idiomas
del mercado (NLLB-200, 200 lenguas) es precisamente el que no se puede usar comercialmente** — quien
compare sólo por número de idiomas elige el inutilizable.

### P49 — **El traductor que propone y el evaluador que lo frena** (y nunca el mismo modelo juzgándose)

**Por qué:** el *reflection workflow* de `translation-agent` hace que **el mismo LLM** critique su
propia traducción. Es un patrón útil y **no es una compuerta de calidad**: un modelo es mal juez de
sí mismo. El p15 ya formuló la versión criptográfica de esta regla (**el agente que propone y jamás
mergea**, verificado contra una **segunda implementación independiente**); aquí la independencia la
aporta un **modelo de evaluación entrenado para eso**, y los tres son **Apache-2.0**:

1. **Propuesta:** [`lingodotdev/lingo.dev`](https://github.com/lingodotdev/lingo.dev)
   (**Apache-2.0**) en CI, o el patrón de reflexión de
   [`andrewyng/translation-agent`](https://github.com/andrewyng/translation-agent) (**MIT**)
   **reimplementado** — el repo lleva **sin commits desde 2024-08-04**, no es dependencia.
2. **Compuerta:** [`Unbabel/COMET`](https://github.com/Unbabel/COMET) (**Apache-2.0**) en modo
   **QE sin referencia** —es el único modo utilizable en producción, donde no hay traducción humana
   contra la que comparar— y [`google-research/metricx`](https://github.com/google-research/metricx)
   (**Apache-2.0**) como **segunda opinión independiente**; estudios de 2026 los sitúan a la par en
   correlación con juicio humano.
3. **Regresión:** [`mjpost/sacrebleu`](https://github.com/mjpost/sacrebleu) (**Apache-2.0**) para que
   la métrica sea **reproducible entre ejecuciones** — existe precisamente porque el BLEU casero no
   era comparable.
4. **Umbral y destino:** por debajo del umbral **no se publica: se encola a revisión humana en el
   TMS** (P47). La automatización que no tiene a dónde escalar no es automatización, es publicación
   sin control.

**Lo que esta receta sí promete:** detectar regresión de calidad por par de idiomas. **Lo que no:**
decidir **qué no se traduce**, ni aplicar la terminología de la marca — eso no existe abierto
(tendencia 58) y es exactamente la parte que se factura.

### P50 — **La lengua minoritaria como criterio de ADJUDICACIÓN** (el caso galés, y el producto con dos regímenes a la vez)

**El mecanismo, que es el más limpio del plano:** el **estándar 89** de las *Welsh Language Standards
(No. 10) Regulations 2026* (WSI 2026/99, Schedule 3) obliga al organismo público a dar a su personal
corrector ortográfico y gramatical en galés **e interfaces en galés *donde exista una***. **Esa
cláusula no obliga al vendedor a nada: obliga al comprador a PREFERIR el producto que la tenga.**
Convierte la localización en **criterio de adjudicación**, no en coste de marketing. Los estándares
**40–45** (Schedule 1, Part 1) cubren **webs y apps**; los **48–49**, redes sociales.

**Montaje para ganar ese punto de la licitación:**
1. Catálogo con **P46** (CLDR + ICU), con el galés como *locale* de primera clase y no como
   traducción tardía.
2. **Pontoon** (**BSD-3-Clause**) como TMS, por traducción **en contexto**: el galés institucional
   penaliza la traducción sin contexto visual.
3. **Okapi** (**Apache-2.0**) para extraer e inyectar sin tocar el código fuente del producto.
4. **Evidencia** con **P49**: la licitación pide demostrar cobertura, no prometerla.

**Y la pieza que se vende en Norteamérica con la misma arquitectura y el argumento inverso:** un
producto con usuarios en **EEUU y en Quebec** vive bajo **dos regímenes opuestos dentro de un solo
mercado** — la **EO 14224** retiró el empuje federal al acceso lingüístico, y la **Loi 96** exige
francés en la interfaz, por defecto, en todos los elementos de cara al usuario. **Eso no lo resuelve
un proveedor de traducción: lo resuelve una arquitectura de catálogos por jurisdicción**, en la que
el *locale* se decide por la **jurisdicción del usuario** y no por su preferencia de navegador, y en
la que **existe un fallback auditable** por pantalla. Es el argumento más vendible del plano porque
**no requiere que el cliente crea en la IA**: requiere que tenga usuarios en Montreal.

> **Aviso de confianza para las cuatro regiones de estas recetas:** `legislation.gov.uk`,
> `welshlanguagecommissioner.wales`, `legisquebec.gouv.qc.ca`, `oqlf.gouv.qc.ca`, `bhashini.gov.in`
> y `huggingface.co` **no resuelven DNS en esta sesión**. Los números de estándar y las fechas de
> este bloque están **corroborados por fuentes secundarias y citas indexadas del articulado**, no
> leídos en el instrumento. **No llevar una fecha de este bloque a un contrato sin releerla en la
> fuente.**

## Recetas del pase 17 (2026-11-30) — el plano del aviso

> **Numeración verificada antes de escribir** con `grep -n '^### P[0-9]'`: el máximo existente era
> **P50** (pase 16), así que este pase usa **P51–P55**. *(El esquema cambió de «Receta 1-28» a «P37+»
> en el pase 14 y nada lo anuncia: comprobarlo siempre.)*

### P51 — **El expediente del artículo 14, que NO es un CVE** *(la receta de EMEA)*

**El problema que resuelve, dicho como lo dirá el cliente:** *«ya asignamos CVE, estamos cubiertos»*.
**No lo están.** El reporte del art. 14 del CRA va al **CSIRT coordinador del establecimiento
principal Y a ENISA simultáneamente**, con **24 h de alerta temprana, 72 h de notificación y 14 días
de informe final**, por **vulnerabilidad activamente explotada**, y alcanza **productos ya puestos en
el mercado**. Numerar es catalogar; reportar es notificar.

**El cableado concreto, pieza por pieza:**

| Paso | Pieza | Licencia | Qué aporta exactamente |
|---|---|---|---|
| 1. ¿Qué desplegamos que hoy es un problema? | [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | Apache-2.0 | Guarda el SBOM de **cada versión desplegada** y avisa cuando una dependencia vieja se vuelve vulnerable |
| 2. ¿Está explotada? | [Ostorlab/KEV](https://github.com/Ostorlab/KEV) + [jgamblin/KEV_EPSS](https://github.com/jgamblin/KEV_EPSS) | Apache-2.0 / Apache-2.0 | KEV más amplio que el de CISA, cruzado con EPSS. **Es el disparador del deber**, no un *nice to have* |
| 3. ¿Nace la obligación? | [ddodevski/cra-article14-triage](https://github.com/ddodevski/cra-article14-triage) | MIT | **La única pieza abierta que decide si una vulnerabilidad del SBOM dispara el art. 14.** 2 ★ y creada el día después de la vigencia: se adopta como semilla, no como producto |
| 4. El reloj | [GautamTalksDev/cra-clock](https://github.com/GautamTalksDev/cra-clock) | Apache-2.0 | *«24 hours starts the moment you know»*: el plazo corre **desde el conocimiento**, no desde el parche |
| 5. Emitir el aviso | **P52** (abajo) | Apache-2.0 | El aviso legible por máquina |

**Entregable facturable:** el **expediente con sello de tiempo** — qué se supo, cuándo se supo, quién
lo supo, qué se envió y a quién. **Métrica correcta, y es la de capacidad probatoria, no de ahorro de
tiempo:** *¿puede el cliente demostrar, seis meses después, la hora de conocimiento?*

> **CUATRO NEGATIVAS ESCRITAS, porque son las que evitan el daño:** **(1)** no presentar la asignación
> de CVE como cumplimiento del art. 14; **(2)** no usar `cra-article14-triage` como motor de decisión
> en producción sin revisión humana — **2 ★, autor único, once semanas de vida**; **(3)** no fijar el
> inicio del reloj en la fecha del parche; **(4)** **no citar las fechas de este bloque en un contrato
> sin releerlas en el Diario Oficial de la UE y en el sitio de ENISA** — ambos **no resolvieron DNS**
> en el pase que las midió, y están corroboradas por fuentes secundarias.

### P52 — **El emisor de avisos legible por máquina, construido con lo que el ESTADO publicó**

**Toda la cadena de producción del aviso es Apache-2.0 y la escribió el BSI alemán o CISA.** Es el
caso raro en que la pieza correcta es gratis, permisiva y además la que el regulador usa.

| Paso | Pieza | Licencia (leída del archivo) | Rol |
|---|---|---|---|
| Autoría | [BSI-Bund/secvisogram](https://github.com/BSI-Bund/secvisogram) | **Apache-2.0** (11 400 B) | Editor web CSAF 2.0/2.1 — donde un humano escribe el aviso |
| Flujo de aprobación | [secvisogram/csaf-cms-backend](https://github.com/secvisogram/csaf-cms-backend) | **MIT** (1 132 B) | Ciclo de vida del aviso (borrador → revisión → publicado) |
| Validación en CI | [secvisogram/csaf-validator-service](https://github.com/secvisogram/csaf-validator-service) | **Apache-2.0** (11 396 B) | Rechaza el aviso mal formado **antes** de publicarlo |
| Distribución | [gocsaf/csaf](https://github.com/gocsaf/csaf) | **Apache-2.0** (+MIT en partes) | *Trusted provider*, *aggregator*, *downloader* conforme al estándar |

> 🔴 **LA COSTURA QUE DECIDE LA LICENCIA, Y UN COMITÉ DE ARQUITECTURA LA VA A LEER MAL:** `gocsaf/csaf`
> **no tiene `LICENSE` en la raíz** y la API de GitHub dice **`NOASSERTION`**. Su licencia se declara
> por **convención REUSE**: cabeceras `SPDX-License-Identifier: Apache-2.0` **en cada archivo** más un
> directorio **`LICENSES/`** con `Apache-2.0.txt` y `MIT.txt`. **Quien filtre por el campo de la API,
> o por bytes del archivo raíz, descarta la única pieza de distribución conforme que existe.**
> **Resolver la licencia en `LICENSES/` y en las cabeceras, y documentarlo en el informe de *due
> diligence* del cliente.**

**Y una advertencia de producto, no de licencia:** [ossf/OpenVEX](https://github.com/ossf/OpenVEX)
(Apache-2.0) **no tiene push desde 2024-01-02**. Para VEX, construir sobre
[vulnlog/vulnlog](https://github.com/vulnlog/vulnlog) (Apache, push el día de la medición) o
[lib4vex](https://github.com/anthonyharrison/lib4vex) (Apache), **no sobre la especificación quieta**.

### P53 — **El manifiesto de atribución: la capa de consumo que no se puede revender tal cual** *(la receta de NA)*

**El error que comete todo el mundo:** verificar que `osv-scanner` y `grype` son Apache-2.0, concluir
«permisivo», y entregar. **El código es permisivo y el DATO no lo es.**

**El procedimiento, que es el entregable:**

1. **Clasificar cada fuente de datos por la obligación que arrastra, no por si es «abierta»:**
   **CC-BY-4.0 ⇒ atribución obligatoria en el entregable** (`github/advisory-database` 2 581 ★,
   `pypa/advisory-database` 379 ★, `psf/advisory-database` 49 ★); **CC0-1.0 / Unlicense ⇒ sin
   obligación** (`cisagov/vulnrichment` 894 ★, `CVEProject/cve-services` 272 ★,
   `FriendsOfPHP/security-advisories` 2 151 ★, `rustsec/advisory-db` 1 216 ★); **sin licencia ⇒
   términos de uso revocables** (`CVEProject/cvelistV5` 3 342 ★).
2. **Preferir el camino CC0 donde exista**: el enriquecimiento de CISA es dominio público y cubre
   CVSS/CWE/CPE/SSVC, que es la mayor parte de lo que el cliente necesita.
3. **Producir el manifiesto**: un archivo por entregable que lista fuente → licencia → texto de
   atribución exigido. **Eso es el producto facturable de esta receta.**

> **LAS CUATRO PIEZAS QUE NO ENTRAN, con el motivo leído del archivo:** **(1)** `opencve/opencve`
> (2 997 ★) es **BSL 1.1** y su *Additional Use Grant* **prohíbe expresamente** ofrecerlo como
> *«Security Monitoring and Alerting Service»* a terceros — **un cliente es un tercero**; salida
> Change Date **2030-08-14** a Apache-2.0. **(2)** `Vulnogram` (251 ★) tiene **licencia propia de
> enero de 2026** que prohíbe SaaS/servicio gestionado **y prohíbe usarlo para entrenar un modelo**.
> **(3)** Los árboles de decisión de `CERTCC/SSVC` (203 ★) son **CC BY-NC 4.0, NO COMERCIAL** — la
> licencia tipo MIT de ese repo cubre sólo los archivos de `.github/` y `.agent/`. **(4)**
> `cve-search` y `vulnerability-lookup` son **AGPL-3.0**: se consultan como servicio externo, **no se
> embeben** en el entregable.

### P54 — **Cuatro regímenes, cuatro relojes, un solo incidente** *(la receta de APAC, y la que tiene un conflicto duro)*

**La matriz, con la fuente de cada plazo:**

| Jurisdicción | Plazo | Destinatario | Disparador |
|---|---|---|---|
| **Chile** | **3 horas** | CSIRT Nacional (Ley 21.663, arts. 24–31) | Alerta de servicio esencial. **El plazo más corto medido en cualquier región** |
| **India** | **6 horas** | CERT-In | Desde que se **advierte** el incidente. Admite primer reporte parcial |
| **Australia** | **12 h** / **72 h** | ASD/ACSC (SOCI s 30BC) | Impacto significativo (s 12N) / relevante (s 12M). **+ 72 h por pago de ransomware**, Cyber Security Act 2024 s 27, **reloj independiente** |
| **UE** | **24 h** / 72 h / 14 d | CSIRT coordinador **+ ENISA** | Vulnerabilidad **activamente explotada** (CRA art. 14) |
| **China** | **48 horas** | **MIIT** (RMSV) | Vulnerabilidad en producto de red, **antes de divulgar al exterior** |
| **Brasil** | **3 días hábiles** | ANPD (Res. CD/ANPD 15/2024) | **Dato personal, NO vulnerabilidad** — no cubre el deber tipo art. 14 |

> 🔴 **EL CONFLICTO QUE VA EN EL CONTRATO Y NO EN LA AUDITORÍA:** un fabricante con producto en el
> mercado europeo **y** operación en China recibe dos órdenes incompatibles sobre el mismo hecho — el
> CRA exige reportar a ENISA en 24 h; el RMSV exige reportar al MIIT y **no divulgar a una
> organización extranjera antes de la publicación doméstica**. **Un único *playbook* global de
> divulgación es un pasivo legal exactamente en ese par.** El entregable es una **decisión de ruteo
> explícita, firmada por el cliente y por su abogado local** — no una recomendación técnica.

**Entregable:** la matriz anterior instanciada sobre los productos y mercados reales del cliente, con
**un reloj por obligación** (no uno global) y los conflictos escritos **como conflictos**.
⚠️ **Conflictos registrados y no resueltos en la medición:** Brasil 3 días hábiles vs 2 vs 72 h; RMSV
publicado jul-2021 vs vigente sep-2021; *«June 2026 Enhanced Rules»* de SOCI sin detalle; Colombia 6 h
sólo en guía comercial; RBI/DAKSH jul-2026 sin corroborar. **Ninguna fecha de este bloque va a un
contrato sin leer el diario oficial.**

### P55 — **El *intake*: recibir una vulnerabilidad sin romper el *safe harbor*** *(la receta de LATAM)*

**Por qué es la receta de LATAM:** la región legisló el deber de reportar el **incidente** y **no**
legisló cómo se **recibe** una vulnerabilidad. No hay política de CVD en Chile, Colombia ni México —
y **EU CyberNet la RECOMIENDA con *safe harbor* nacional, lo que prueba que falta**. Conclusión
operativa: **el *safe harbor* hay que escribirlo en el contrato, porque no se puede heredar de la
ley.**

| Paso | Pieza | Licencia | Rol |
|---|---|---|---|
| Publicar a quién reportar | [securitytxt/security-txt](https://github.com/securitytxt/security-txt) → **usar el estándar RFC 9116** | el repo es doc del IETF por referencia (269 B) | El fichero `/.well-known/security.txt`. **Es un estándar, no una dependencia** |
| Los términos | [disclose/dioterms](https://github.com/disclose/dioterms) | **CC0-1.0** (7 047 B) | **Términos de divulgación y *safe harbor* ya redactados, en dominio público.** Traducir y adaptar a jurisdicción local = trabajo facturable con insumo gratis y sin atribución |
| El portal | [yeswehack/myopenvdp](https://github.com/yeswehack/myopenvdp) | **MIT** (1 082 B) | App lista para publicar una política de divulgación. ⚠️ **Sin push desde 2024-08-08: adoptar como base a mantener, no como producto vivo** |
| El gestor de casos | [CERTCC/VINCE](https://github.com/CERTCC/VINCE) | **«MIT (SEI)»** (2 817 B) | **El software con el que el CERT/CC coordina casos multi-vendor de verdad.** Efectivamente permisivo pese al `NOASSERTION` de la API |
| La doctrina | Guía conjunta CVD del **2026-07-15** (CISA, NSA, JPCERT/CC, NCSC-NL, NCSC-UK) | documento público | **Cinco agencias de tres regiones**: andamiaje gratuito y citable ante un comité |

**Entregable:** el canal de recepción **con sus términos**, y el expediente que demuestra que el
reporte anónimo es posible y que el anonimato se protege — que es, literalmente, lo que el art. 12 de
NIS2 exige **al Estado** y que ningún Estado latinoamericano montó todavía. **Métrica correcta:
tiempo desde la recepción hasta el acuse, y proporción de reportes que reciben acuse** — no volumen de
reportes, porque premiar volumen incentiva ruido.

> **FRONTERA DURA, heredada del patrón 47 de retail p11 y aplicable igual aquí:** **leer los términos
> del investigador, NO adoptar su postura.** Un programa de *intake* se construye para recibir, no
> para litigar; y **nada de lo que se reciba se publica sin coordinación con el fabricante afectado**,
> que es precisamente lo que el estándar significa.

## Recetas del pase 18 (2026-12-01) — el plano de la salida

Las cuatro se montan sobre la misma pila verificada: **`eclipse-edc/Connector` (Apache-2.0,
10.172 B) + `opencost` (Apache-2.0, 11.358 B) + `crossplane` (Apache-2.0, 11.374 B) + `opentofu`
(MPL-2.0, 16.048 B — inventario de ficheros tocados)**. Ninguna usa `sovity/edc-ce` del lado
servidor (Elastic 2.0) ni `kubeledger` como servicio (BSL 1.1).

### P56 — **El libro mayor de la conmutación: separar el egreso que la ley perdona del que sigue pagándose** *(la receta de EMEA, y la única con fecha de caducidad)*

**El problema que factura:** el 2027-01-12 el Art. 29 retira los cargos de conmutación, **pero no el
tráfico saliente ordinario a usuarios finales, ni el inter-zona, ni el inter-región.** El cliente
que reclame «todo el egreso» pierde; el que no reclame nada paga de más. **Nadie puede reclamar lo
que no puede separar en su propia factura.**

**Cómo se arma:**
1. `opencost` instrumenta el clúster y atribuye coste por carga, namespace y destino de tráfico.
   Es la única pieza abierta que produce el número por línea.
2. Se marca cada flujo con una etiqueta de **propósito**: `switching` (parte del proceso de cambio)
   vs. `operational` (servicio normal). La etiqueta la pone el plan de migración, no el agente.
3. `eclipse-edc/Connector` ejecuta la transferencia del dato **bajo contrato legible por máquina**,
   de modo que cada transferencia del proceso de conmutación **queda registrada con su contrato** —
   esa es la evidencia de que el flujo era `switching` y no tráfico ordinario.
4. `VictoriaMetrics` retiene la serie temporal del período de referencia: la reclamación se hace
   contra una factura pasada, así que la evidencia tiene que sobrevivir al ciclo de facturación.
5. El LLM **redacta la reclamación y la tabla de respaldo; no la envía.** (Patrón 18 de travel: el
   agente arma, el humano declara.)

**Lo vendible NO es un optimizador de egreso.** Es **el libro mayor que sostiene la reclamación** —
y la razón es la misma que en travel P51: hay **dos métricas sobre el mismo flujo** (coste de
conmutación vs. coste operativo) y **minimizar una reclasifica la otra**, lo cual es exactamente lo
que una auditoría del proveedor va a atacar. El entregable defendible es la trazabilidad, no el
ahorro.

> **El punto abierto que hay que escribir en el contrato, porque la norma no lo resuelve:** el Art.
> 29(1) **no dice cuál es el momento relevante** (aviso, inicio de transición, o facturación). Para
> una migración que cruza el 2027-01-12 **eso decide quién paga.** Se fija por contrato ahora, no
> por interpretación después. Y la propuesta de **Digital Omnibus del 2025-11-19** toca el Art. 31:
> **el texto aún puede moverse.**

### P57 — **El conector de dataspace como implementación anticipada del derecho brasileño** *(la receta de LATAM, y la única que se puede empezar antes de que exista la norma)*

**La situación:** el Art. 18 de la LGPD **ya concede** portabilidad, pero «de acuerdo con la
reglamentación de la ANPD» — y **ese reglamento no existe**. La ANPD, ahora **Agencia** (Ley
15.352/2026), puso los derechos del titular en su **Mapa de Temas Prioritarios 2026-2027**
(publicado 2025-12-24) y acumula quejas sobre portabilidad. Y desde el **2026-01-26** hay
**adecuación mutua UE-Brasil** (Resolución CD/ANPD 32/2026).

**La apuesta, y es de riesgo bajo por una razón concreta:** con adecuación mutua vigente y la IBA
sosteniendo que América Latina sigue el modelo de la UE, **el formato europeo es el candidato
natural del reglamento que falta.** Implementar hoy el protocolo Apache-2.0 que EMEA ya tiene vivo
es construir la pieza que la ANPD todavía no especificó, **sobre un puente de adecuación que ya
existe**.

**Cómo se arma:**
1. `awslabs/minimum-viable-dataspace-on-aws` (**MIT-0**) como andamio desplegable — MIT-0 significa
   **ni deber de atribución**, lo que simplifica el entregable al cliente.
2. `eclipse-edc/Connector` + `eclipse-edc/IdentityHub` para identidad del participante y contrato.
3. El perfil de política se modela con ODRL. **`catenax-eV/cx-odrl-profile` es CC-BY-4.0: es texto.**
   Si se adapta, **la atribución viaja con el documento, no con el binario.**
4. La entrega al titular se produce en **formato estructurado y de uso común** (el estándar que el
   Art. 18 ya exige) y, además, **transferible a otro controlador** — que es la mitad que casi nadie
   implementa y la que el reglamento va a exigir.

**Posición comercial:** llegar **antes** del reglamento con una implementación que ya habla el
formato probable. **Si el reglamento sale europeo, el trabajo está hecho; si sale distinto, el
conector es configurable por jurisdicción** — que es precisamente lo que el paper de CIGI (feb-2026)
describe como el estado del mundo: *clusters de interoperabilidad, no un estándar único.*

### P58 — **La mitad difícil de Utah: exportar es un botón, transferir es un protocolo** *(la receta de NA)*

**El recorte:** la **Utah Digital Choice Act (vigente 2026-07-01)** obliga a los servicios de redes
sociales no sólo a **exportar en formato legible por máquina**, sino **a soportar la transferencia a
otra plataforma usando estándares abiertos o públicamente documentados**. South Dakota replica
**desde julio de 2027**. **No hay regla federal ni de la FTC sobre egreso de nube: en NA el deber es
de destino, no de tarifa.**

**Cómo se arma, y el atajo es real:** quien ya tenga el conector de P57 **ya cumple la mitad
difícil**, porque el protocolo de dataspace *es* un estándar públicamente documentado. Lo que falta
es el recorte de alcance:
1. `eclipse-edc/Connector` expone el punto de transferencia hacia la plataforma destino.
2. `eclipse-edc/FederatedCatalog` permite que la plataforma receptora **descubra** qué se puede
   transferir sin centralizar nada.
3. `microsoft/PAX` (MIT) es el precedente de forma a imitar para el log de auditoría: el incumbente
   ya publicó cómo se exporta auditoría de M365 de forma portable.
4. La exportación por titular se audita con la misma evidencia de P56.

> **No citar como ley** a New York, Minnesota, South Carolina, Virginia ni California: un roundup de
> junio-2026 los menciona siguiendo el camino, **pero los reporta en trámite y no se confirmó su
> estado.** Vigentes y verificados: Utah (2026-07-01), South Dakota (julio 2027), y portabilidad
> genérica sin deber de transferencia en Kentucky, Indiana y Arkansas.

### P59 — **El producto con dos regímenes opuestos en la misma región** *(la receta de APAC, y la que tiene el conflicto duro)*

**El conflicto, y no se resuelve con una bandera de configuración:** la **PIPC coreana extendió en
abril-2026 la portabilidad a todos los sectores principales de la economía** — el régimen más amplio
medido fuera de la UE. Y **la DPDP Act de la India NO incluye derecho de portabilidad**: no es un
retraso, es una ausencia de diseño. **El mismo producto que en Seúl es obligatorio, en Delhi no tiene
base legal que lo exija.**

**Cómo se arma, y la decisión de arquitectura es la receta:**
1. **Un solo conector, perfiles por jurisdicción.** `eclipse-edc` + `crossplane` permiten que el
   plano de control sea el mismo y cambie la **política**, no el despliegue.
2. **Corea:** el derecho se ejerce en todos los sectores → el conector se configura con el perfil
   más amplio y se instrumenta la entrega al titular como en P57.
3. **India:** sin deber de portabilidad, **el valor se mueve a residencia y transferencia** — la
   DPDP permite transferencias al exterior salvo país restringido (**no se encontró lista
   notificada**) y no impone localización universal, aunque **reglas sectoriales como pagos sí
   aplican**. El perfil indio es de *soberanía*, no de *salida*.
4. **Japón: hueco declarado.** No se encontró tratamiento de portabilidad ni interoperabilidad de
   nube bajo la APPI. **El perfil japonés se deja sin construir y se dice por qué**, en vez de
   asumir que aplica el coreano.

> **La trampa comercial de APAC:** Forrester reporta que **Singapur, Australia, Nueva Zelanda y Corea
> del Sur superan a la mayoría de NA y Europa en adopción empresarial de IA.** Es tentador vender el
> producto europeo tal cual a un comprador más maduro. **No funciona:** la madurez de adopción es
> alta y **la convergencia regulatoria es la más baja de las cuatro regiones.** Lo que se vende en
> APAC es el conector configurable; lo que no se vende es el cumplimiento europeo envasado.
>
> **FECHAS EN DISCREPANCIA, no resueltas:** notificación de las DPDP Rules **13 vs. 14 de noviembre
> de 2025** y deberes principales **13 vs. 14 de mayo de 2027**. No citar un día sin el Gazette.

## Recetas del pase 19 (2026-12-01) — el plano de la cartera de identidad

**Numeración tomada del máximo REAL del archivo** (`grep -oE '^### P[0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1` ⇒ **59**, sin IDs duplicados). **Este pase numera P60–P63.**

**Frontera común a las cuatro, heredada de education c19 y automotive c19 y reafirmada:**
**el agente calcula, arma y recomienda; la persona responsable decide y emite.** Ninguna de estas
recetas autoriza a un agente a aceptar o rechazar una identidad por sí mismo.

### P60 — **El verificador que distingue «parseable» de «ADMISIBLE»** *(la receta de EMEA, y la que tiene la puerta dura)*

**El problema.** A 23 días del plazo todas las librerías del plano saben **decodificar** una
presentación. **Ninguna decide si es ADMISIBLE.** Son preguntas distintas y la segunda es la que
se discute en una auditoría: ¿verifica la **firma**? ¿el **emisor** estaba en la lista de confianza
**en la fecha de la presentación**? ¿el **nivel de garantía** alcanza para este flujo? ¿la
credencial estaba **vigente y no revocada**?

**Cómo se arma, con nombres concretos:**

1. **Decodificación** — [`eudi-lib-jvm-openid4vp-kt`](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-openid4vp-kt) (Apache-2.0, 37★) para OpenID4VP y [`eudi-lib-jvm-sdjwt-kt`](https://github.com/eu-digital-identity-wallet/eudi-lib-jvm-sdjwt-kt) (Apache-2.0, 28★) para SD-JWT. Para mdoc/ISO 18013-5: [`openwallet-foundation/multipaz`](https://github.com/openwallet-foundation/multipaz) (Apache-2.0, 303★).
2. **El endpoint** — partir de [`eudi-srv-verifier-endpoint`](https://github.com/eu-digital-identity-wallet/eudi-srv-verifier-endpoint) (Apache-2.0, 68★), que **es el de referencia y es permisivo**. No forkear `eudi-app-*`: son EUPL-1.2.
3. **LA PUERTA DURA, que es lo que se vende.** Igual que en P58 de automotive un `.DDD` sin firma verificada **no es un registro débil, no es un registro**: acá **una presentación cuya firma no verifica, o cuyo emisor no estaba en la lista de confianza en esa fecha, NO ES UNA IDENTIDAD.** Se rechaza, no se puntúa.
4. **La evidencia** — **instantáneas inmutables y fechadas** de la lista de confianza, por el mismo motivo que P59 de automotive: el hecho que se discute después es *«este emisor figuraba como confiable EN ESTA FECHA»*, y eso no se puede reconstruir desde el estado de hoy.
5. **Conformidad** — [`ForkbombEu/credimi`](https://github.com/ForkbombEu/credimi) (**AGPL-3.0**, 19★) como banco de pruebas de interoperabilidad, **operado como servicio separado, nunca vendorizado**.
6. **La norma** — el [ARF](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework) es **CC-BY-4.0** (leído por bytes en `main/LICENCE`): **se puede citar y redistribuir en el entregable, con atribución a la Comisión Europea.** Hacerlo: es la diferencia entre «cumplimos el ARF» y una tabla de requisitos trazada al texto.

**La frontera, y es la pieza de IA del plano.** Si el flujo incluye un **agente actuando por una
persona**, el mandato se modela aparte: [`plenipo-net/plenipo`](https://github.com/plenipo-net/plenipo)
(Apache-2.0, **2★**, empujado hoy) es **el único repo del plano** que lo intenta, y su tesis —
*«Mandates, not full powers»* — es la correcta: **un agente recibe un mandato acotado y
verificable, no el poder general del titular.** Con 2 estrellas **esto es I+D, y se presupuesta
como I+D**, no como dependencia.

**Lo que NO se promete:** que la cartera exista en el Estado miembro del cliente el 24 de
diciembre. Ver P61.

### P61 — **El conmutador por jurisdicción: aceptar cartera sin ASUMIR cartera** *(la receta transversal de EMEA, y la única que el incumplimiento vuelve obligatoria)*

**El problema, que nadie escribió y es el riesgo real del 24-dic.** Las fuentes reportan que
Alemania lanza el **2027-01-02**, que Países Bajos probablemente no llegue, que Bulgaria no
empezó, que Malta sale parcial y que Polonia no tenía ley aprobada al 2026-12-01. ⇒ **el día del
plazo la disponibilidad NO será uniforme en los 27.** Un flujo que **exija** cartera excluye
ciudadanos; uno que **no la acepte** incumple en cuanto aparezca.

**Qué se construye:** una **matriz de disponibilidad por jurisdicción**, versionada y fechada, que
el flujo consulta en tiempo de ejecución para decidir **qué método de identificación ofrecer en
qué país** — con camino de respaldo (eID nacional previo, verificación documental) **siempre
activo**, no como excepción.

**Cómo:**

1. **Entrada de datos**: estado declarado por Estado miembro + **presencia observable de
   implementación** (p. ej. [`todorkolev/bg-open-wallet`](https://github.com/todorkolev/bg-open-wallet)
   existe **mientras se reporta que Bulgaria no empezó**: la señal del repo y la señal del Estado
   **no coinciden, y las dos se registran**).
2. **Instantáneas inmutables**: la pregunta de auditoría es *«¿qué ofrecía este país cuando
   atendimos a este ciudadano?»*.
3. **Reporte de EXCEPCIONES, no dashboard** (misma regla que P61 de automotive): avisar cuando un
   país **cambia de estado**, no mostrar 27 semáforos verdes que nadie mira.
4. **Decir por escrito en el SOW** que la matriz es una **observación**, no una certificación: las
   fuentes de este pase son **secundarias** (`eur-lex` y `digital-strategy.ec.europa.eu` dan
   HTTP 000) y **la existencia misma del plazo está en disputa** (lectura de Garrigues).

**Y el deber gemelo:** la verificación de edad corre por **Recomendación (UE) 2026/1035**, que
**no es vinculante** y pide solución para el **2026-12-31** (un proveedor dice 2026-12-06). ⇒ la
misma matriz debe llevar **dos columnas, no una**: cartera y edad son deberes distintos con
relojes distintos. Lo abierto para edad —
[`av-lib-android-zkp-age-icao`](https://github.com/eu-digital-identity-wallet/av-lib-android-zkp-age-icao)
(20★) y [`pipe23-org/zk-age-verifier`](https://github.com/pipe23-org/zk-age-verifier) (0★), ambos
Apache-2.0 — **ya resuelve el mecanismo criptográfico** (probar «mayor de 18» sin revelar la fecha
de nacimiento). **Está publicado, es permisivo, y casi nadie lo mira.**

### P62 — **El verificador mDL que no asume cartera, y el puente al IAM que ya opera el cliente** *(la receta de NA, y la que tiene la trampa de licencia más cara)*

**La forma de NA es distinta y hay que diseñar para ella:** el estándar es público
(**ISO/IEC 18013-5**, con las *mDL Implementation Guidelines* **v1.6 de julio-2026** de AAMVA
encima), pero **la aceptación la decide el reconocimiento de la TSA** y la credencial viaja en
**carteras propietarias** (Apple/Google Wallet). **21–22 estados + Puerto Rico** emiten, y la
activación reportada es **~7% de los titulares elegibles** (21% en Arizona, 1% en Alaska). **No
hay marco federal**: se reporta discusión en el Congreso sin legislación aprobada.

**Consecuencia de diseño:** un flujo que dependa de mDL en NA **falla el 93% de las veces**. El
mDL es un **camino adicional**, nunca el principal.

**Cómo se arma:**

1. **Verificación mdoc** — [`openwallet-foundation/multipaz`](https://github.com/openwallet-foundation/multipaz) (Apache-2.0, 303★) o, en Python, [`IdentityPython/pyMDOC-CBOR`](https://github.com/IdentityPython/pyMDOC-CBOR) (Apache-2.0, 23★). Para el camino MIT puro: [`govuk-one-login/mobile-wallet-mdoc-builder`](https://github.com/govuk-one-login/mobile-wallet-mdoc-builder) + [`-validator`](https://github.com/govuk-one-login/mobile-wallet-mdoc-validator) — **MIT verificado por bytes, de un gobierno, 0★**.
2. **La cartera, si hace falta una propia** — [`digital-credential-frameworks/bifold-wallet`](https://github.com/digital-credential-frameworks/bifold-wallet) (Apache-2.0 por bytes, `Copyright 2021 Indicio, PBC.`, 204★): **la base open source más seria de la región**.
3. **EL PUENTE AL IAM, Y ACÁ ESTÁ LA TRAMPA.** El cliente ya opera **Keycloak** (Apache-2.0, 38 161★). El plugin que le enchufa OID4VP — [`ADORSYS-GIS/keycloak-oid4vp-plugin`](https://github.com/ADORSYS-GIS/keycloak-oid4vp-plugin) (36★) — **la API dice `NOASSERTION` y el archivo dice `AGPL-3.0-only`** (680 B, `sha256:3834d3d87634`, con línea SPDX). **Un plugin corre DENTRO del proceso de Keycloak: el límite HTTP/RPC que salvó a Odoo/OpenEduCat NO salva acá.** ⇒ dos opciones y las dos se presupuestan explícitamente: **(a)** operar Keycloak como servicio con fuente disponible, o **(b)** usar la alternativa permisiva [`openwallet-foundation/acapy-vc-authn-oidc`](https://github.com/openwallet-foundation/acapy-vc-authn-oidc) (**Apache-2.0**, 157★), que hace credencial→OIDC **sin** entrar en el proceso del IAM. **(b) es la recomendación.**

### P63 — **El verificador transfronterizo de Mercosur: construir lo que la región no publicó** *(la receta de LATAM, y la única del pase que arranca en cero)*

**El hecho.** LATAM **tiene identidad digital a escala**: `gov.br` con **>171 millones** de
usuarios y **tres niveles de garantía** (bronce / plata / **oro**, el oro por reconocimiento facial
contra registros electorales o leyendo el QR de la nueva **CIN**); México con **CURP biométrica** +
**Llave MX** (SSO cuya autenticación, según una fuente, pide **poco más que CURP, correo y
teléfono** — mucho más débil que el nivel oro brasileño); y **Mercosur aprobó el reconocimiento
mutuo de identidades digitales** para servicios públicos entre Estados parte.

**Y la oferta open source es CERO**, medido con **tres formas de consulta distintas** ordenadas por
`pushed_at`. **Brecha declarada, no cobertura.**

**Por qué eso es la receta y no una excusa:** el reconocimiento mutuo de Mercosur es
**exactamente** el problema que EMEA resolvió — verificación transfronteriza con niveles de
garantía heterogéneos — **y EMEA publicó el formato, el código permisivo y la norma CC-BY**.
⇒ **se porta, no se inventa.**

1. **Sustrato**: [`openwallet-foundation/credo-ts`](https://github.com/openwallet-foundation/credo-ts) (Apache-2.0, 362★) o [`procivis/one-core`](https://github.com/procivis/one-core) (Apache-2.0 por bytes, 164★) — **permisivos, sin obligación de publicar el entregable**.
2. **El mapeo que es el entregable real**: una tabla de **equivalencia de niveles de garantía** entre `gov.br` (bronce/plata/oro), la CURP biométrica mexicana y lo que cada Estado parte acepte. **Es trabajo de dominio, no de código, y es lo que ningún repo del mundo tiene.**
3. **La puerta dura de P60 vale igual**: una identidad de otro Estado parte **cuya cadena de confianza no verifica no es una identidad**.
4. **Lo que NO se promete:** nada sobre plazos. **No se ubicó instrumento de cartera para Chile, Argentina, Colombia ni Perú**, y los detalles de ICP-Brasil y de la CNBV mexicana son de **grado secundario** (`www.gov.br` no resuelve en esta sesión, defecto heredado del pase 18).

> **Advertencia de alcance para las cuatro recetas:** **ninguna fuente legal primaria se pudo
> leer** en este pase (`eur-lex.europa.eu`, `digital-strategy.ec.europa.eu`, `eudi.dev`,
> `docs.eudi.dev`, `www.aamva.org` ⇒ **HTTP 000**). Fechas, artículos y cifras son **secundarios**
> y así están marcados. Licencias, estrellas y `pushed_at`: **de primera mano**.

---

## Recetas del pase 20 (2026-12-02) — el plano de la responsabilidad por producto defectuoso

**Numeración:** el máximo real previo en este archivo es **P63**, verificado con el ancla correcta
—`grep -E '^#{2,4} ' compose/patterns.md | grep -oE '\bP[0-9]+' | grep -oE '[0-9]+' | sort -n | tail -1`—
que tolera el marcador 🆕 antes del ID. **Sin IDs duplicados en este archivo** (verificado con
`uniq -d`: salida vacía), a diferencia de `legal`, que tiene once. Este pase numera **P64–P67**.

### ⚖️ LA FRONTERA DE ESTE PLANO, Y ES MÁS DURA QUE LA DE LAS RECETAS ANTERIORES

En los planos anteriores (recetas 58 a 63) la frontera era *el agente calcula, el humano firma*.
Acá hay una segunda, y es económica, no procesal:

> **EL AGENTE CONSTRUYE EL EXPEDIENTE. EL HUMANO ASUME LA RESPONSABILIDAD —  y bajo el Art. 8(1) de
> la PLD ese humano es EL INTEGRADOR, no el mantenedor del repo.**

Ninguna de estas cuatro recetas reduce la exposición del estudio: **la documenta**. Vender
«cumplimiento PLD» como reducción de riesgo es vender algo que no existe —la responsabilidad es
objetiva, no depende de diligencia—. **Lo que se vende es capacidad de PROBAR no-defectuosidad**, que
es lo único que el Art. 10 premia. Y la cláusula que **tiene que** estar en todo SOW de este plano:
**quién es «fabricante» en el sentido del Art. 8(1) para cada componente del entregable.** Si no
está escrito, por defecto es quien integró — es decir, el estudio.

---

### P64 — **El expediente de puesta en circulación** *(la receta de EMEA, y la que tiene el reloj de siete días)*

**El problema que resuelve.** El Art. 10(1)(e) de la PLD juzga la defectuosidad contra **el estado
del arte al momento de la puesta en circulación**, no al de hoy. El Art. 9 permite al tribunal
**ordenar exhibir evidencia** y el Art. 10 **presume defectuosidad si no se exhibe**. Sin un
artefacto fechado y firmado del día del despliegue, la presunción corre en contra.

**El error de alcance que evita.** Vender «SBOM para la PLD». El SBOM de build lista **componentes**;
la unidad de análisis de la PLD es **el producto**. Son cosas distintas y el cliente paga por la
segunda.

**Cómo se arma, pieza por pieza:**

1. **Fechar y firmar lo que ocurrió en el build** → `in-toto/witness`
   (https://github.com/in-toto/witness, 622★, Apache-2.0 11 346 B `b79aa48ff5bd`). Genera
   atestaciones firmadas del pipeline. **Es la pieza que hace la fecha no repudiable**, y la fecha
   es el eje del Art. 10(1)(e).
2. **Componer el inventario A NIVEL PRODUCTO** → `PrismorSec/product-sbom-vex`
   (https://github.com/PrismorSec/product-sbom-vex, 23★, Apache-2.0 11 350 B `99238ec0f58b`).
   Toma los SBOM de build y produce el SBOM **de producto**. Pocas estrellas, pero es **la única
   fila del plano que opera en la unidad correcta**.
3. **Sostener el deber posterior a la venta** → `guacsec/trustify`
   (https://github.com/guacsec/trustify, 92★, Apache-2.0 11 357 B `c71d239df917`) +
   `scm-rs/csaf-walker` (https://github.com/scm-rs/csaf-walker, 14★, **licencia byte-idéntica**).
   La PLD mantiene la responsabilidad por defectos nacidos **después** de la circulación
   —actualización defectuosa, **parche de seguridad no aplicado**— cuando el fabricante conserva
   control. Esto convierte el triage en obligación de producto, no en tarea de seguridad.
4. **Retener la traza** → `pydantic/logfire` (MIT 1 099 B `035507b8a1e7`) dentro del entregable, o
   `parseablehq/parseable` **operado en la cuenta del cliente** (AGPL-3.0 34 523 B `8486a10c4393`,
   **nunca como componente del entregable**). Horizonte: **10 años**, 25 para daño latente.
5. **Si hay agentes en el producto** → `caura-ai/caura` (576★, Apache-2.0 11 355 B `fbdb66635fe0`,
   **+ NOTICE 1 650 B que hay que propagar por §4(d)**) para que la memoria del agente sea
   gobernada y exhibible.

**La cláusula de SOW, y es la receta entera si hay que elegir una línea:** *«El entregable es un
expediente de evidencia. No constituye reducción de la responsabilidad objetiva del Art. 8(1), que
recae en [PARTE] como integrador.»*

**La trampa de jurisdicción que hay que manejar el 2026-12-10.** Con **armonización máxima** y
transposición desigual (completa en **Hungría, Croacia, Lituania**; **sin proyecto público en
Austria, Portugal y Rumanía**), el mismo entregable tiene régimen distinto por Estado miembro. **No
es un período de gracia: es incertidumbre sobre cuál de dos regímenes se aplica.** El expediente se
construye una vez; **el dictamen de régimen se emite por país de comercialización.**

---

### P65 — **El expediente ASEGURABLE: hacer cotizable un riesgo que la póliza ya excluyó** *(la receta de NA, y la única del pase cuyo comprador NO es legal)*

**El problema que resuelve, y es específico de la región.** La exclusión **ISO `CG 40 47`**, vigente
desde **enero de 2026**, **saca el daño corporal y material causado por IA de las pólizas estándar
de responsabilidad civil general.** Al mismo tiempo la vía legislativa se cerró: la **Estrategia
Cyber de marzo de 2026 abandonó** el traslado de responsabilidad al proveedor de software. Resultado:
el cliente tiene un riesgo **real y no cubierto**, y para cotizar una póliza específica de IA su
broker le va a pedir evidencia. **El comprador de esta receta está en el área de riesgo, no en legal.**

**El error de alcance que evita.** Vender cumplimiento. **En NA no hay norma federal que cumplir.**
Quien venda «compliance de IA» en NA está vendiendo contra un estatuto que no existe; lo que existe
es una **exclusión de póliza** y un puñado de leyes estatales.

**Cómo se arma:**

1. **El núcleo probatorio es el mismo de P64** (`witness` + `product-sbom-vex`), porque un
   suscriptor pregunta lo mismo que un tribunal: qué era el producto y cuándo.
2. **Añadir la capa de control en EJECUCIÓN**, que es lo que un suscriptor sabe tarifar →
   `sseshachala/conductai` (https://github.com/sseshachala/conductai, 32★, Apache-2.0 11 317 B
   `53e7bd66d5d4`, + NOTICE 509 B): permite, advierte o **bloquea cada llamada a modelo y a
   herramienta antes de que ocurra**. Un control preventivo demostrable es un argumento de prima;
   un log posterior, no.
3. **Añadir el archivo de incidentes como base de siniestralidad** →
   `Continuum-AI-Corp/Orca-AI-Incident-Archive` (638★) y
   `responsible-ai-collaborative/aiid` (282★). **⚠️ LÍMITE DURO DE LICENCIA:** Orca es **CC BY 4.0
   con grant PARTIDO POR CAPA** — cubre *«the compilation, classification, and written analysis»*,
   mientras *«the linked source material … is cited under fair use»*. **El corpus subyacente está
   licenciado para LEERSE, no para REDISTRIBUIRSE.** Se consulta y se cita; **no se empaqueta en el
   entregable.** `aiid` es Apache-2.0 **por aviso de aplicación** (669 B `d49df1239d26`): la
   concesión es válida, pero la etiqueta de GitHub dice `NOASSERTION` — **dejar la lectura de bytes
   escrita en el due diligence** para que nadie la rechace por la etiqueta.
4. **El dictamen jurisdiccional que vale plata:** en California, el **Cód. Civil §1714.46** (vigente
   **2026-01-01**) **prohíbe alegar que la IA causó el daño autónomamente**. Es decir: **la defensa
   de «la máquina decidió sola» no está disponible.** Documentarlo cambia el perfil de riesgo que se
   presenta. Relojes vecinos: **Texas TRAIGA** y **California SB 53** (ambos 2026-01-01),
   **Colorado** con norma más estrecha de decisión automatizada (**2026-05-14**).

**El hueco que esta receta explota, y está declarado como hueco:** **no existe pieza abierta que
produzca el expediente en formato que acepte un suscriptor.** `insurance` daba **0** en esta KB y la
búsqueda no devolvió nada ubicable. **El formato es el entregable propietario**; el substrato es
abierto.

---

### P66 — **El conmutador por MEDIO DE SUMINISTRO: el mismo binario con dos regímenes opuestos** *(la receta de APAC, y la que tiene el conflicto duro)*

**El problema que resuelve.** En Japón la *Product Liability Act* define producto por referencia a
**bien mueble**: el software autónomo **no entra**, pero **si el defecto hace fallar un producto
físico, el fabricante que lo incorpora SÍ responde**. **La UE abole exactamente esa frontera el
2026-12-09** (considerando 13: *irrespective of the method by which the software is supplied*).
**Un producto hecho en Tokio o Seúl para vender en ambos mercados queda, desde esa fecha, bajo dos
reglas opuestas sobre la misma pregunta.**

**El error de alcance que evita.** Entregar **un** paquete de evidencia «global». La pregunta no es
el riesgo del sistema: **es cómo se suministra**. El mismo artefacto cambia de régimen según viaje
embebido o suelto, y el dictamen tiene que decirlo por mercado de destino.

**Cómo se arma:**

1. **Clasificar cada SKU por medio de suministro**, no por riesgo: *(a)* embebido en hardware,
   *(b)* software suelto / SaaS. Esa clasificación **es** el conmutador.
2. **Rama embebida** → acá el software ya es «parte de un mueble» y el régimen japonés **aplica
   igual que el europeo**. Es la rama donde el expediente de P64 sirve **sin cambios**, y donde
   `adsumnetworks/Adsum-IoT-Coder` (https://github.com/adsumnetworks/Adsum-IoT-Coder, 28★,
   Apache-2.0 11 344 B `3b811f171e32`) opera: agente de codificación para firmware embebido
   (ESP32/ESP-IDF, Nordic). **⚠️ Su `NOTICE` (1 257 B) declara que es obra derivada de `Cline`** —
   la cadena de atribución tiene dos eslabones y **los dos se propagan**.
3. **Rama suelta** → en Japón queda fuera de la PLA y cae en *tort* del Código Civil (carga de
   prueba **del demandante**, no del proveedor). **Es la rama barata hoy y la cara el 2026-12-09 si
   el producto toca la UE.** El dictamen debe fechar ese cambio.
4. **Corea:** el **AI Basic Act** rige desde **2026-01-22** con «IA de alto impacto» **y SIN
   evaluación de conformidad previa** → la evidencia se produce **ex post**, que es exactamente lo
   que este plano construye. `SecPod-OpenSource/vex-studio` (28★, **Apache-2.0 recortado de
   10 132 B `545deffeb974`, que la API reporta como `NOASSERTION`**) sirve para la autoría guiada de
   VEX. **⚠️ Si la *Product Liability Act* coreana alcanza al software autónomo está DISPUTADO entre
   fuentes y `law.go.kr` no resolvió (HTTP 000): el dictamen debe decir «disputado», no elegir.**
5. **China:** el eje no es defecto de producto sino **trazabilidad de contenido** (reglas de IA
   generativa de 2023 + **etiquetado obligatorio desde septiembre de 2025**). Es otro plano; se
   nombra para que no se mezcle.
6. **Australia:** el **National AI Plan de diciembre de 2025 abandonó las barreras obligatorias**.
   El instrumento con dientes es la **Australian Consumer Law** y sus garantías legales.

**⚠️ Marcado para re-chequeo, no citable:** el **MLIT** proyectaría imponer **deberes de recall a
desarrolladores de software** de conducción autónoma **nivel 4** (modificando la *Road Transport
Vehicle Act*). **Fuente única, muy reciente, de aspecto no oficial.** Si se confirma, **Japón
movería la frontera justo donde el software ya va dentro de la máquina** — y esta receta se
simplifica. Verificar antes de prometer.

---

### P67 — **El expediente que se vende DOS VECES: construir para el CDC brasileño y revender a la UE** *(la receta de LATAM, y la única del pase con ventaja de antigüedad)*

**El problema que resuelve, y es una oportunidad comercial antes que técnica.** El **CDC brasileño
(Ley 8.078/1990), art. 12** ya impone **responsabilidad objetiva** por defecto de producto, y su
**§3 pone la carga de la prueba EN EL PROVEEDOR**. La **Ley 24.240 argentina, art. 40** impone
**solidaridad de toda la cadena de comercialización**, que es **más amplia que la PLD** en el eje que
importa a un integrador: no se discute quién es «fabricante», responden todos. **Lo que la UE
estrena en siete días es, sustancialmente, la línea de base latinoamericana de 1990.**

**El error de alcance que evita, y es un error de PITCH.** Vender «te preparamos para la PLD» desde
LATAM es vender al revés. El pitch correcto es **«llevamos tres décadas entregando bajo este régimen
y sabemos qué expediente lo sostiene»** — y es verificable, no retórica. Lo que cambia el 2026-12-09
no es la exposición del estudio (**ya existía, y con solidaridad de cadena en Argentina**): es que
**el cliente europeo por fin la tiene también, y por eso la pregunta aparece en el RFP.**

**Cómo se arma:**

1. **Construir el expediente contra el art. 12 §3 del CDC**, que es el requisito más exigente
   disponible hoy: el proveedor debe poder **probar que el defecto no existe**. Mismo núcleo que
   P64 (`witness` + `product-sbom-vex` + `trustify`), con el **estado del arte al momento de la
   puesta en circulación** como eje —criterio que la doctrina brasileña **ya** aplica y que el Art.
   10(1)(e) de la PLD **copia**.
2. **Añadir el mapa de cadena para el art. 40 argentino:** cada integrante de la cadena, con su rol
   y su aporte al producto. **Es el artefacto que la PLD NO pide y que vuelve trivial el dictamen
   del Art. 8(1) europeo** — si ya tenés la cadena mapeada, nombrar al «fabricante» es una consulta,
   no un proyecto.
3. **Reutilizar hacia EMEA con UN solo cambio:** nombrar al fabricante del Art. 8(1) y emitir el
   dictamen de régimen por Estado miembro (ver la trampa de transposición de P64). **El expediente
   no se rehace.**
4. **Para código heredado, que en la región es la mayoría** → `omonien/DX.Comply`
   (https://github.com/omonien/DX.Comply, 60★, **MIT** 1 068 B `c21ff066bef5`): CycloneDX para
   proyectos **Delphi** en un comando. Cruza este plano con el del legado (pase 12): **el código
   viejo también se pone en circulación**, y sin inventario no hay expediente.

**El límite jurídico que hay que escribir, no insinuar.** El texto de IA aprobado por el Senado
brasileño **remite los daños a el CDC y al Código Civil** en vez de crear régimen propio, lo que
**deja al juez eligiendo entre culpa y riesgo**. Un entregable **no puede** prometer cuál se
aplicará. Dice qué prueba produce y para qué régimen sirve cada pieza.

**Huecos de la región, declarados:** **cero** piezas abiertas latinoamericanas en este plano
(ninguna de las 9 filas de foundations es de la región); **ninguna** ley de 2026 en LATAM que
regule específicamente software o IA como producto defectuoso (buscado Argentina, México, Chile,
Colombia, Brasil); **Chile no tiene régimen general de responsabilidad por productos** y resuelve
por derecho civil común — **es el único país de la región donde este expediente no tiene norma a la
que agarrarse**, y conviene decirlo antes de firmar.

## Recetas del pase 21 (2026-12-03) — el plano de la declaración energética del cómputo

**La frontera de este plano, dicha antes de las recetas:** el estudio puede construir **la cadena de
medición, la trazabilidad y el envío**; **no** puede garantizar la exactitud del factor de emisión
que el regulador dará por bueno, porque la capa de datos abierta es débil y
`Boavizta/environmental-footprint-data` **se descalifica a sí misma por escrito** para evaluaciones
precisas. **Lo que se vende es la traza, no la exactitud.** Y las cuatro recetas son distintas
porque **el destinatario del número es distinto en cada región** — no por localización, sino porque
el artefacto es otro.

### P68 — El expediente de instalación europeo, con la etiqueta como objetivo (EMEA)

**Comprador:** Sostenibilidad/Legal de un operador con instalaciones **≥500 kW de TI**.
**Por qué ahora:** sólo **770 centros (~36 %)** declararon en el primer ciclo, y el esquema de
calificación de septiembre de 2026 convierte el número en **etiqueta electrónica pública**. La venta
es **remediación**, no preparación.

**Cableado concreto:**
1. **Inventario y denominador** en [netbox-community/netbox](https://github.com/netbox-community/netbox)
   (**Apache-2.0**, revendible): racks, PDU, circuitos, *tenancy*. Define la frontera de la
   instalación, que es lo que el ≥500 kW mide.
2. **Lectura** con [zabbix/zabbix](https://github.com/zabbix/zabbix) (**AGPL-3.0**) o
   [librenms/librenms](https://github.com/librenms/librenms) (**GPL-3.0 con excepciones**),
   **desplegados en la infraestructura del cliente y operados para el cliente** — sin distribución,
   que es la salida limpia del pase 20 reaplicada.
3. **KPI (PUE, WUE, ERF, REF) como código propio del estudio.** **NO** *forkear* `netxmsd`: por su
   `COPYING`, servidor y módulos son **GPL** y el KPI es justamente lo único que el cliente paga.
   Mirar [netxms#3624](https://github.com/netxms/netxms/issues/3624) como **especificación de
   referencia** del Anexo II, no como dependencia.
4. **Intensidad de red** con [electricitymaps/electricitymaps-contrib](https://github.com/electricitymaps/electricitymaps-contrib)
   (**AGPL-3.0**) o [thegreenwebfoundation/grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go)
   (**Apache-2.0** — preferir esta si el cálculo va dentro del entregable).
5. **Envío**: carga **masiva por archivo** a la base de datos europea. **No existe esquema público ni
   herramienta abierta** que lo produzca: es trabajo a medida y **es el margen de la receta**.

**Cláusula de SOW:** «el entregable es un expediente de KPI con traza por medidor y versión de
dataset; **no** constituye garantía de la exactitud de los factores de emisión de terceros, ni de la
calificación que la plataforma europea asigne».

### P69 — El mapeo de umbrales de Estados Unidos (NA), que es un producto distinto de un informe

**Comprador:** **dos** a la vez, y ése es el punto: **Finanzas/Regulatorio de energía** por la
instalación, y **Sostenibilidad** por la empresa. **No** es un comprador único.
**Por qué ahora:** Quorum contó **486 medidas** en 2025–2026 y sólo **42 leyes** (**8,6 %**), con
umbrales que no coinciden: **20 MW** y **100 MW** (Oregón, Virginia) contra **US$500 M** y
**US$1.000 M** (SB 261/SB 253). El vencimiento de alcances 1 y 2 de SB 253 fue el **2026-11-10** y
**ya pasó**.

**Cableado concreto:**
1. **Un registro de obligaciones por instalación y por entidad** —no un informe— que cruce cada sitio
   contra: clase tarifaria de Oregón (≥20 MW), recargo (≥100 MW), impuesto de Virginia
   (**US$0,011/kWh** desde julio 2026), reporte de agua de Virginia (**HB 496/SB 553**, abril 2026) y
   evaluación de sitio (**HB 153/SB 94**, ≥100 MW, 2026-07-01).
2. **Alcances 1 y 2** con [mlco2/codecarbon](https://github.com/mlco2/codecarbon) (**MIT**, dentro del
   entregable) y [cloud-carbon-footprint/cloud-carbon-footprint](https://github.com/cloud-carbon-footprint/cloud-carbon-footprint)
   (**Apache-2.0**) para la parte en nube desde facturas — **advertencia medida: su mainline no se
   mueve desde 2026-04-23**, así que fijar versión y asumir mantenimiento propio.
3. **Salida con formato CARB**: la plantilla de alcances 1 y 2 es **voluntaria en el ciclo 2026** y
   desglosa por fuente (electricidad, combustibles, refrigerantes). **No hay herramienta abierta que
   la emita** → construirla contra ese desglose. **Esquema estable = automatizable.**
4. **No prometer «cumplimiento NA».** El entregable es el **mapeo**; el cumplimiento es por
   jurisdicción.

⚠️ **Antes de proponer:** confirmar el estado del fallo del **Noveno Circuito (2026-11-09)** sobre
alcance 3 y SB 261 — **rastreador único, no corroborado** — y que CARB sigue sin ejecutar SB 261 por
la cautelar.

### P70 — El conmutador de diseño de APAC, donde el entregable es **publicable** (APAC)

**Comprador:** **Ingeniería/Operaciones**, no Legal: acá el Estado pide **cumplir un número**, no
presentar un informe.
**El rasgo que cambia la arquitectura:** en **Japón**, los operadores designados deben **publicar su
PUE real en su propio sitio web**, y desde las presentaciones del **FY2026** deben incluir consumo
eléctrico, PUE y objetivos. **Un entregable que va a ser público es MÁS apto para open source, no
menos** — la auditabilidad del método es una ventaja, no un riesgo.

**Cableado concreto:**
1. Clasificar cada instalación por **régimen de techo**, no por riesgo: benchmark japonés
   (**1,4 promedio por operador al FY2030**, operadores **≥1.500 kl** equivalente de crudo), MEPS
   chinas (**grado 1 ≤1,3**, **mínimo ≤1,5**), objetivo de Singapur (**≤1,3**, tratarlo como
   **política**, no como obligación citable) y el acuerdo **voluntario** de la Asia-Pacific Data
   Centre Association (**1,4 regional al enero de 2027** con ≥50 % de utilización; **1,45 tropical /
   1,35 templado al 2035**).
2. **Medición por pod/nodo** con [sustainable-computing-io/kepler](https://github.com/sustainable-computing-io/kepler)
   (**Apache-2.0**) y por proceso con [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre)
   (**Apache-2.0**) — **advertencia medida: scaphandre es el más estrellado del tier (2019★) y no
   tiene push desde 2026-07-19**.
3. **Desplazamiento temporal** con [Green-Software-Foundation/carbon-aware-sdk](https://github.com/Green-Software-Foundation/carbon-aware-sdk)
   (**MIT**, rama `dev`) — **con el aviso propio del proyecto de que puede pasar a *maintained* o
   *archived***; y composición declarativa con [Green-Software-Foundation/if](https://github.com/Green-Software-Foundation/if)
   (**MIT**). **No** depender de `Green-Software-Foundation/sci` como concesión: **ningún archivo de
   licencia resuelve** (14 nombres probados) aunque sea la especificación que todos citan.
4. **Publicar el método junto al número**, porque el número va a estar en el sitio del cliente.

⚠️ **No reconciliado:** el techo de obra nueva japonés (**FY2029 ≤1,3** vs. **julio 2026 ≤1,2**).
**Corea no arrojó requisito alguno en dos búsquedas: hueco de cobertura declarado.**

### P71 — La defensa de un beneficio fiscal en Brasil (LATAM), y el comprador es **Finanzas**

**Comprador:** **Fiscal/Finanzas**, no Sostenibilidad. Es la inversión de comprador más marcada de
las cuatro recetas y la razón por la que esta receta **se aprueba más rápido**: del otro lado del
número hay un tributo suspendido, así que el caso de negocio **se calcula solo**.
**La obligación:** **REDATA**, aprobada por el Senado a comienzos de septiembre de 2026 y firmada ese
mes, suspende tributos sobre equipamiento TIC por **cinco años** contra condiciones de energía
limpia, agua y mercado interno — con **WUE máximo de 0,05 L/kWh, medido anualmente**. ⚠️ Un resumen
de **diciembre de 2025** la describía como estancada: **fuente desactualizada que sigue circulando**.

**Cableado concreto:**
1. **El medidor de agua es el activo crítico**, no el de energía: la condición es un **cociente**
   (litros/kWh), así que **numerador y denominador necesitan la misma granularidad temporal**. La
   mayoría de las instalaciones instrumenta kWh por minuto y agua por **factura mensual** — ése es
   el defecto que hace inauditable el 0,05 y es lo primero que hay que arreglar.
2. **Denominador** desde NetBox + Zabbix/LibreNMS (igual que P68); **numerador** desde caudalímetros,
   con la misma marca de tiempo.
3. **Impacto de fabricación**, si el cliente quiere el cuadro completo, con
   [Boavizta/boaviztapi](https://github.com/Boavizta/boaviztapi) (**AGPL-3.0** — **operar, no
   redistribuir**), y **declarando el límite por escrito**: su capa de datos
   (`Boavizta/environmental-footprint-data`, sin archivo de licencia, ODbL **sólo en prosa del
   README**, último push **2023-02-23**) **advierte en mayúsculas contra usarla para evaluaciones
   precisas**.
4. **El entregable es un expediente anual defendible ante el administrador del incentivo**, con traza
   por medidor y versión de dataset — y se **revende a EMEA** con un solo cambio, porque el WUE ya es
   uno de los KPI que pide el Anexo II.

**Y la restricción regional honesta:** **cero repositorios de origen LATAM** entre las 36 direcciones
medidas, igual que APAC. **No busqué Argentina, Colombia ni Perú para este plano**, y el régimen de
derechos de agua chileno y las reglas de agua brasileñas más allá de REDATA quedan **declarados como
hueco de cobertura**.

## Recetas del pase 22 (2026-12-04) — el plano de la reparabilidad y la longevidad del software

### P72 — **Publicar el esquema que la norma sólo describe** (la receta base del plano, y la única que dislodga el gate)

**El hueco, medido:** `openrepair/datastandard` describe en prosa un paquete de datos «including schema, provider details, licence and description» y **no publica ningún esquema** (0 `.json`, 0 `.yaml`, 0 `.xsd` en el árbol). El esquema ejecutable existe, pero vive en el repo de **datos** (`openrepair/data`, 7 `tableschema.json`) y nadie lo presenta como el blanco de conformidad que es.

**Qué se construye, concretamente:**
1. Tomar los **14 campos** del `tableschema.json` raíz de `openrepair/data` como base normativa de facto, con sus `constraints` reales: `id` `^[a-z]+-[0-9]+$` + `unique`, `country` `^[A-Z]{3}$`, `year_of_manufacture` `^[0-9]{4}$`, `product_category_id` `^[0-9]{1,2}$`.
2. Publicar un **JSON Schema / Frictionless** versionado y un **validador CLI** permisivo (es código propio: no hereda el CC BY-SA del dato).
3. Añadir los seis `enum` de `repair_barrier_if_end_of_life` como **codelist citable**, y los cuatro de `repair_status`.
4. Emitir informe de conformidad por fichero: campo, fila, restricción violada.

**Por qué es vendible:** sin blanco de conformidad nadie puede declararse conforme, y por eso el plano tiene 0 validadores y 0 agentes. Quien publique el esquema **define la conformidad** del plano.
**Frontera de licencia, obligatoria en la propuesta:** el **validador** puede ser MIT/Apache-2.0; los **datos** son **CC BY-SA 4.0** por imposición del propio estándar («Supplied data must be licensed under…»), así que **un dataset derivado se contamina con ShareAlike**. Se entrega el código como producto y el dato como referencia, nunca al revés.
**Trampa operativa que hay que escribir en el runbook:** los CSV están en **Git LFS** (`*.csv filter=lfs`); sin `git-lfs` el clon entrega **133 bytes** de puntero en lugar de **80.391.622 B** y el pipeline mide un dataset vacío **sin lanzar error**.

### P73 — **El clasificador de barrera: de texto libre del usuario al `enum` que es evidencia de incumplimiento** (NA + EMEA)

**La pieza que encaja, y las dos mitades están verificadas.** ORDS trae **619.873 registros** (416.282 eee / 203.591 non-eee, a fin de jul-2026) con un campo **`problem` de texto libre** y un campo **`repair_barrier_if_end_of_life` de seis valores cerrados**. Y arXiv 2507.00742 evalúa **27 modelos abiertos de 1B–72B** haciendo exactamente esa tarea: clasificar fallos de hardware **desde reportes textuales de usuario**, con mejores resultados en `llama-3.3-70b-instruct`, `mistral-small-24b-instruct` y `qwen2.5-32b-instruct`.

**Cómo se cablea:**
1. Corpus de entrenamiento/evaluación: el `problem` de ORDS como entrada, el `repair_barrier_if_end_of_life` como etiqueta. **El dato ya viene etiquetado por la comunidad de reparación**: no hay que anotar de cero.
2. Modelo abierto de la gama media (24B–70B) servido en infraestructura del cliente; **HWE-Bench advierte que los abiertos van >23 % por detrás en tareas de hardware**, así que se mide antes de prometer.
3. Salida: **cinco de los seis valores del `enum` son deberes regulados** (plazos y precio de piezas, imposibilidad de apertura, falta de información de reparación, falta de herramientas). La clasificación **no es telemetría: es evidencia atribuible a una obligación concreta.**
4. Agregación por marca, modelo, país (`country` ISO3) y `event_date` ⇒ serie temporal de barreras por fabricante.

**Para quién:** un regulador o una asociación de consumidores que necesita mostrar patrones; un fabricante que quiere saber qué dirá ese análisis **antes** de que lo publique otro. **Y hay que decir el sesgo:** son datos de eventos comunitarios de reparación, no una muestra representativa del mercado.

### P74 — **El conmutador de emparejamiento de piezas, que se cumple en el FIRMWARE y no en un PDF** (la receta de North America)

**La única obligación del plano entero que aterriza dentro del dispositivo.** Washington **HB 1483** (1-ene-2026) prohíbe el emparejamiento de piezas **y** los avisos engañosos sobre piezas de terceros **que no se pueden descartar**; Oregón **SB 1596** lo prohíbe desde dispositivos fabricados a partir de 1-ene-2025 con aplicación escalonada hasta **2027**; Colorado (1-ene-2026), Connecticut (1-jul-2026) y Texas **HB 2963** (1-sep-2026, **excluyendo grandes electrodomésticos con electrónica embebida**) completan el conmutador. California obliga a **7 años** de materiales de reparación; Oregón no fija plazo.

**El entregable es una matriz de decisión que el firmware consulta, no un informe:** `(estado de venta × categoría de producto × fecha de fabricación) → {aceptar pieza de tercero, permitido avisar, aviso descartable obligatorio, plazo de materiales}`. Seis fechas distintas y dos exclusiones específicas ⇒ tabla de reglas con vigencias, no condicionales en el código.

**Referencia técnica del mecanismo, y es automoción:** `dspl1236/VAG-CP-Docs` (34★, `NOASSERTION`, creado 2026-03-15) documenta el *Component Protection* del grupo Volkswagen, que **es** emparejamiento de piezas; `gediz/bmw-unified-db` (18★) aporta base de ECU y códigos de fallo. **`NOASSERTION` ⇒ se leen para entender el mecanismo; no se redistribuyen.**
**Y el aviso de alcance:** el recuento de estados con ley de reparación se reporta como **8, 9, 13 o 23** según el agregador. En la propuesta se cuenta el universo del cliente, nunca se cita una cifra sola.

### P75 — **El inventario de ventana de soporte: instrumentar la obligación condicional antes de que la pregunten** (la receta de EMEA)

**La obligación es condicional, y ahí está la ventaja.** El Reglamento (UE) 2023/1670 no obliga a actualizar: obliga a que **si** se provee una actualización de SO (voluntaria o legalmente exigida), sea **gratuita, para todas las unidades del modelo con el mismo SO, y disponible ≥5 años** desde el fin de comercialización de la última unidad (Anexo II, Parte B 6(a) teléfonos; Parte D 5(a) tabletas). Más: piezas críticas a reparadores profesionales en **5–10 días hábiles** y hasta **7 años** tras fin de ventas, y **acceso no discriminatorio a software/firmware**.

**Lo que se construye, y ninguna plataforma abierta lo tiene** (medido: `repairability` **0** y `spare part` **0** sobre `odoo/odoo`):
1. **Registro de modelo** con la fecha de *fin de comercialización de la última unidad* — que es el reloj real y casi nunca está en el ERP.
2. **Matriz modelo × versión de SO × unidades afectadas**, porque el deber alcanza a *todas* las unidades del modelo con el mismo SO.
3. **Reloj de piezas** por referencia crítica: 5–10 días hábiles de servicio y vencimiento a 7 años tras fin de ventas.
4. **Registro de acceso de reparadores** al firmware, con prueba de no discriminación.
5. Conmutador por **27 leyes nacionales**: la directiva obliga a los Estados, y con transposición incompleta y **18 procedimientos de infracción** abiertos, el texto aplicable es nacional.

**Dónde se apoya lo que ya existe:** Odoo aporta el flujo con **cinco addons de reparación reales** (`addons/repair/`, `mrp_repair/`, `pos_repair/`, `purchase_repair/`, `l10n_din5008_repair/`, verificados en `models/repair.py` y `models/repair_service_line.py`). **Odoo es `NOASSERTION` en la API y LGPL en la práctica: la capa propia se construye como módulo encima, no como fork.** Para el lado de activos: GLPI (GPL-3.0, 6.708★) o Snipe-IT (**AGPL-3.0**, 15.327★, **slug nuevo `grokability/snipe-it`** — el viejo `snipe/snipe-it` da 422). **AGPL en servicio de red obliga a liberar el servicio: para un entregable propietario, GLPI antes que Snipe-IT.**

## Recetas del pase 23 (2026-12-04) — el plano de la garantía de edad

**Regla de licencia que atraviesa las cinco recetas y va escrita en toda propuesta de este plano:**
el lado **CARTERA** del blueprint europeo es **EUPL-1.2 (copyleft recíproco)** y el lado
**VERIFICADOR** es **Apache-2.0**. **Se construye sobre el verificador. No se bifurca la app de la
cartera para un entregable propietario.**

### P76 — **La compuerta de edad permisiva: verificador propio sobre el formato de cable, no sobre el blueprint** (la receta base del plano)

**El hueco, medido:** hay **0 implementaciones independientes** del perfil de la Comisión Europea
(su repo normativo tiene 25 ficheros y **0 esquemas**), pero **7 implementaciones independientes y
permisivas de ISO/IEC 18013-5**. **Se construye contra el formato de cable, que es lo único que tiene
blanco de conformidad ejecutable.**

**Cómo se cablea, con los repos nombrados:**
1. **Núcleo de verificación:** [`spruceid/isomdl`](https://github.com/spruceid/isomdl) (Apache-2.0,
   Rust) para parsear y validar el mdoc, o
   [`procivis/one-core`](https://github.com/procivis/one-core) (Apache-2.0, 164★) si además hace falta
   emisión y tenencia. Si la casa es .NET,
   [`tripledownab/tessio-verifier`](https://github.com/tripledownab/tessio-verifier) (Apache-2.0) ya
   está escrito **para el lado parte que confía**.
2. **Fachada de la parte que confía:**
   [`eu-digital-identity-wallet/av-verifier-ui`](https://github.com/eu-digital-identity-wallet/av-verifier-ui)
   (**Apache-2.0**, 46 ficheros) como punto de partida del frontend del verificador — su último commit
   es precisamente *adaptar la UI al informe `trust_info` del verificador*, que es el gancho de
   confianza que hay que exponer. ⚠️ **Este repo es invisible para la API de búsqueda de GitHub (422):
   se clona por URL directa.**
3. **Identidad y sesión:** `keycloak/keycloak` (Apache-2.0), que **ya trae 43 rutas
   `org.keycloak.mdoc`** (`MdocCose`, `MdocIssuerSignedDocument`, `MdocNamespacedClaims`,
   `MdocValidityInfo` y tests). **No se escribe un IAM: se escribe el módulo de compuerta encima del
   mdoc que Keycloak ya mantiene.**
4. **Banco de pruebas de proximidad:**
   [`sirosfoundation/siros-verifier-cli`](https://github.com/sirosfoundation/siros-verifier-cli)
   (BSD-2-Clause) para depurar BLE cuando la compuerta sea presencial.
5. **Salida:** un booleano por umbral (`≥16`, `≥18`) **y nada más** — ni fecha de nacimiento, ni
   documento, ni identidad. **El minimizado no es una virtud opcional: es lo que hace que Ofcom y la
   ICO, que desde marzo de 2026 publican criterio conjunto, no te traten como responsable de un
   tratamiento desproporcionado.**

**Por qué es vendible:** el obligado necesita la compuerta y el regulador no acepta la autodeclaración.
**Y la pieza del lado obligado no la publicó nadie: es el hueco de proveedor del plano.**

### P77 — **El expediente de eficacia: lo que Ofcom compra no es el método, es la PRUEBA** (la receta de EMEA)

**El deber, con datos de ejecución reales y no con hipótesis.** Ofcom publicó en 2026 su **primera
evaluación estatutaria** del uso de garantía de edad; el **2026-11-27** emitió **Confirmation Decisions
a cuatro proveedores** por el art. 12; multó a **8579 LLC con 1,35 M £** (más **50.000 £** por ignorar
un requerimiento de información) y acumula **23 investigaciones sobre 88 servicios adultos**. Su
evaluación rápida del umbral 16+ (**2026-10-29**) reconoce como capaces de ser «altamente efectivos»:
**cotejo de documento con foto, servicios de identidad digital, comprobación bancaria y estimación
facial de edad**. Y advierte que **quien use inferencia de edad debe cambiar de método o demostrar que
el suyo funciona**.

**El entregable es un expediente, no una integración:**
1. **Banco de evaluación** con
   [`paplhjak/Facial-Age-Estimation-Benchmark`](https://github.com/paplhjak/Facial-Age-Estimation-Benchmark)
   (MIT) como armazón comparativo.
2. **Línea base propia** entrenada/evaluada con
   [`Ebimsv/Facial_Age_estimation_PyTorch`](https://github.com/Ebimsv/Facial_Age_estimation_PyTorch)
   (MIT, el más vivo del tier, 2026-11-06).
3. **Métricas POR SUBGRUPO** (tono de piel, sexo, franja de edad), porque el criterio de Ofcom incluye
   **justo** además de preciso, robusto y fiable. ⚠️ **El sesgo de los datasets de edad de celebridades
   es el riesgo central:** [`yiminglin-ai/imdb-clean`](https://github.com/yiminglin-ai/imdb-clean)
   (MIT) sirve de referencia, **no de prueba de representatividad**.
4. **Tasa de falsos negativos en la frontera** (17 vs 18 años) como KPI contractual, no la exactitud
   media: la compuerta se juega en el borde.
5. **Registro de requerimientos de información** con respuesta trazable. **La multa de 50.000 £ fue por
   NO CONTESTAR, no por fallar la verificación: es el modo de fallo más barato de evitar y el más
   tonto de sufrir.**

⚠️ **Si se usa SwinFace** ([`lxq1000/SwinFace`](https://github.com/lxq1000/SwinFace), MIT, 143★,
el más capaz) **hay que desactivar explícitamente las cabezas de reconocimiento facial**: es
multitarea, y una compuerta de edad que identifica personas deja de ser minimizadora.

### P78 — **Sustituir la autodeclaración por verificación contra dato oficial** (la receta de LATAM, y es la más urgente del plano)

**El deber ya venció y es el más estricto de las cuatro regiones.** La **ECA Digital** brasileña
(**Ley 15.211/2025**, en vigor **2026-03-17**) **elimina la autodeclaración de edad** y exige
verificación con **datos oficiales del Estado**; obliga a **vincular las cuentas de menores de 16 a
sus representantes legales**, prohíbe la **publicidad comportamental** dirigida a menores y exige
**informes semestrales de transparencia** a las grandes plataformas. Alcance: redes sociales, juegos,
apps, plataformas de vídeo, **tiendas de aplicaciones y sistemas operativos**.

**Lo que se construye:**
1. **Inventario de puntos de autodeclaración** en el estado actual del cliente. **Empieza por el
   registro, que es donde CGI.br/NIC.br midió que 21 de 25 servicios no verificaban nada.**
2. **Adaptador de verificación contra dato oficial**, con la verificación **aislada detrás de una
   interfaz** porque el proveedor de dato oficial cambia por país y es el punto de bloqueo contractual.
3. **Grafo de vinculación tutor–menor** con su propio ciclo de vida: alta, revocación, mayoría de edad,
   y **el caso difícil que nadie modela: el menor que cumple 16 durante la vigencia del vínculo.**
4. **Conmutador de publicidad** que apague el perfilado comportamental por bandera de minoría, **en el
   servidor de decisión de anuncios, no en el cliente.**
5. **Generador de informe semestral de transparencia** desde los propios registros de la compuerta.

**Y la oportunidad, dicha sin adornos: Brasil legisló más duro que la UE y tiene CERO repos regionales
del plano.** Deber fuerte, obligado solvente, plazo vencido, oferta cero.
⚠️ **NO VERIFICADO (fuente única), no lo cites como hecho:** que la ventana de sanciones de la ANPD se
abra en nov-2026, y la Ley 2489 de Colombia.

### P79 — **Cablear las dos mitades: Moodle tiene la COMPUERTA sin el MECANISMO, Keycloak el MECANISMO sin la COMPUERTA**

**Las dos mitades están medidas sobre los árboles reales y son complementarias exactas:**

| Plataforma | Ficheros | Compuerta de edad | Formato de cable |
|---|---|---|---|
| `moodle/moodle` | 68.665 | **SÍ** — `digital_minor.php`, `digital_minor_page.php` y su plantilla, con `\core_auth\digital_consent` | **NO** |
| `keycloak/keycloak` | 13.692 | **NO** (0 rutas) | **SÍ** — 43 rutas `org.keycloak.mdoc` |

**El problema concreto:** la compuerta de Moodle es **autodeclaración** (el usuario declara edad y
país, Moodle consulta la edad de consentimiento) ⇒ **no conforme por diseño en Brasil y frente al
estándar «altamente efectivo» de Ofcom.**

**La receta, y el punto de inserción ya existe en el código:**
1. Sustituir el poblado de la bandera `isminor` de la caché `presignup` por una llamada a la compuerta
   de P76 (verificación mdoc vía Keycloak), **manteniendo la firma de
   `\core_auth\digital_consent::is_age_digital_consent_verification_enabled()`** para no bifurcar el
   núcleo.
2. Conservar `digital_minor_page` como destino del menor, **pero alimentado por una verificación real**.
3. **Frontera de licencia, obligatoria en la propuesta:** Moodle es **GPL-3.0** ⇒ **el módulo es obra
   derivada y hereda GPL-3.0**. El verificador de P76 se mantiene **en un servicio separado y
   Apache-2.0**, consumido por red, **no enlazado dentro del módulo**. Esa separación es lo que
   preserva el activo reutilizable.

### P80 — **La matriz de señal de edad de tienda y sistema operativo: seis fechas, dos regímenes de ejecución** (la receta de North America)

**El régimen que obliga a la TIENDA y al SISTEMA OPERATIVO, no al sitio web.** Texas **SB 2420** es el
único en ejecución: bloqueado en dic-2025, el Quinto Circuito levantó la suspensión en may-2026 y el
**2026-07-06 la Corte Suprema se negó a impedir su aplicación** por la vía de urgencia **sin resolver
el fondo de la Primera Enmienda**; Apple comunicó a los desarrolladores que las cuentas nuevas en Texas
quedan sujetas desde el **2026-06-04**. Utah (**SB 142**, modificada por **HB 498**) **eliminó la
ejecución por el fiscal general y la dejó SÓLO en acción privada** del menor o su tutor, con los
deberes de los desarrolladores **aplazados al 2027-05-06**. California y Alabama **2027-01-01**,
Luisiana **2027-07-01**.

**El entregable es una tabla de reglas con vigencias, no condicionales en el código:**
`(jurisdicción × tipo de obligado: tienda / SO / desarrollador × fecha de cuenta o de fabricación) →
{exigir señal de edad, propagar señal al desarrollador, requerir consentimiento parental, sin deber}`.

**Las dos trampas que hay que escribir en el runbook:**
- **Las fechas de las fuentes secundarias se contradicen** (varias siguen publicando el 2026-05-06 de
  Utah y el 2026-07-01 de Luisiana, anteriores a las reformas de 2026). **Se cuenta el universo del
  cliente contra el texto legal, no contra un agregador.**
- **Dos regímenes de ejecución distintos exigen dos diseños de evidencia distintos:** frente a un
  fiscal general se documenta **conformidad**; frente a una **acción privada** se documenta
  **diligencia defendible ante un jurado**, que es un artefacto diferente. **Utah es hoy el único de
  acción privada pura, y es el que cambia el entregable.**

**Y el hueco: CERO repos del lado del obligado para este régimen.** Es un deber que corre entre dos
partes comerciales (tienda→desarrollador) **sin ningún proveedor abierto**, que es exactamente la
figura que enterprise 36 y travel 39 identificaron como la silla vacía más vendible.

## Recetas del pase 24 (2026-12-05) — el plano de la decisión de empleo automatizada

> **Las cuatro usan SÓLO piezas con licencia leída por bytes el 2026-12-05 y URL resuelta con
> `git ls-remote` al publicar.** Las dos piezas que la arquitectura obvia elegiría —
> `SeldonIO/alibi-detect` (**BSL 1.1**) y `SolasAI/solas-ai-disparity` (**CC BY-NC-ND 4.0**) — **están
> excluidas a propósito de las cuatro recetas y no son sustituibles por descuido.**

## Receta 29 — **El expediente de *impact ratio*: el entregable es el NÚMERO PUBLICABLE, no el dashboard** *(nueva, pase 24 — North America primero, y la receta madre del plano)*

**El problema, exacto:** la Local Law 144 de Nueva York obliga a una auditoría de sesgo
**independiente y anual** de toda herramienta automatizada de decisión de empleo, y a **publicar** en
el sitio del empleador las tasas de selección y los *impact ratios* por categoría. Illinois
(HB 3773, en vigor **2026-01-01**) hace de la IA con efecto discriminatorio una violación de su
*Human Rights Act*, y las reglas FEHA de California alcanzan a los sistemas automatizados de decisión
**desde 2025-10-01**, donde **las pruebas antisesgo cuentan como prueba**. **Y la métrica no tiene
implementación abierta mantenida: `adverse impact ratio` → 3 repos, 0 por encima de 10 estrellas.**

**Las piezas, y por qué cada una:**

| Papel | Pieza | Licencia (bytes, sha) | Por qué ésta |
|---|---|---|---|
| Denominador | El ATS/HRIS que el cliente ya opera — [frappe/hrms](https://github.com/frappe/hrms) (`license.txt` 34.916 B `f333043685c8`, GPL-3.0) u [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | — | **Se LEE, no se redistribuye: el copyleft no contamina lo que escribimos al lado** |
| Métrica de grupo | [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) | **MIT** 1.168 B `d5256e70bf84` | El más vivo (push 2026-12-04) y permisivo |
| Informe de decisión binaria | [dssg/aequitas](https://github.com/dssg/aequitas) | **MIT** 1.083 B `ee81b28e292c` | **Su salida es la más parecida en FORMA al entregable legal** |
| Tests de impacto adverso | [pymetrics/audit-ai](https://github.com/pymetrics/audit-ai) | **MIT** 1.071 B `d068cf075617` | χ², Fisher, Z. **Abandonado desde 2020-07-29: se COPIAN las fórmulas, no se depende de él** |
| Mapeo al artefacto legal | [tobiascanavesi/aedt-audit](https://github.com/tobiascanavesi/aedt-audit) | **Apache-2.0** 11.358 B `cfc7749b96f6` | Tasas de selección LL144 + cuatro quintos. **3★: punto de partida, no dependencia** |
| Explicación individual | [interpretml/interpret](https://github.com/interpretml/interpret) | **MIT** 1.085 B `eef953090d96` | Para la persona rechazada, no para el regulador |

**El cableado, en orden:**

1. **Extraer el denominador del ATS**, no del modelo: candidatos **por etapa** (aplicó → cribado →
   entrevista → oferta) con fecha y versión del sistema que decidió. **Si el ATS no guarda la versión
   del modelo, ése es el primer hallazgo del proyecto y hay que escribirlo en el informe inicial.**
2. **Calcular tasas de selección por categoría** con `fairlearn` y, en paralelo, **a mano en SQL**.
   ★ **Las dos vías, siempre: una auditoría cuyo número no se puede reproducir sin la librería no es
   una auditoría, es una salida de programa.**
3. **Calcular el *impact ratio*** = tasa del grupo / tasa del grupo de referencia, y contrastar contra
   **0,80** (regla de los cuatro quintos). Tomar las fórmulas de `audit-ai` y **los umbrales del texto
   legal, no de la librería.**
4. **Emitir el informe con `aequitas`** y **versionarlo**: la obligación es anual y publicable, así
   que el artefacto es una serie, no un PDF.
5. **`interpret` sólo para la vía individual** (por qué ESTA persona), que es un deber distinto y con
   otro destinatario.

**Lo que NO se promete:** 🔴 **no ejecuté ninguna de estas bibliotecas en este pase.** La
**primera hora facturable es una prueba de factibilidad** que verifique que `fairlearn` y `audit-ai`
dan el mismo *impact ratio* sobre un conjunto sintético con respuesta conocida. **Si no coinciden, el
proyecto empieza por ahí.** Y: **esto no es la auditoría independiente.** La LL144 exige un auditor
independiente; **un estudio que construye la herramienta no puede firmar el dictamen sobre su propia
salida.** La herramienta es para el empleador, para saber **qué va a decir el auditor antes de que lo
diga** — que es exactamente lo que el cliente quiere comprar. **Decirlo así, por escrito, en la
propuesta.**

**Duración:** 3-5 semanas. **Primer entregable, en la semana 1: el registro de lo que el ATS NO
guarda.** Es el que convierte la conversación en un proyecto.

## Receta 30 — **El expediente del art. 29: a quién se le debe qué, en un continente donde 27 Estados llegaron tarde** *(nueva, pase 24 — la receta de EMEA)*

**El problema:** el plazo de transposición de la Directiva (UE) 2024/2831 venció el
**2026-12-02**, y al cierre de este pase **las fuentes secundarias no muestran ni a España ni a
Alemania con transposición completa** (España tiene base parcial con la *Ley Rider* de 2021 y una
consulta pública de un proyecto más amplio; Alemania, un *Bundesrat* pidiendo proyecto el
2026-09-25 y **sin borrador publicado**). **Para un cliente multi-país eso no es un vacío: es un mapa
de obligaciones DISTINTAS por jurisdicción, y el precursor nacional manda donde es más estricto.**

**La pieza central, y es la única que existe:**
[CSOAI-ORG/meok-eu-platform-worker-mcp](https://github.com/CSOAI-ORG/meok-eu-platform-worker-mcp)
(**MIT**, 1.090 B `877954ab0553`, **0★**, 28 ficheros, `server.py` 667 líneas, 8 herramientas MCP).
**Se FORKEA y se opera, y antes se hacen tres cosas obligatorias** —todas verificadas leyendo su
código, no su README:

1. 🔴 **Borrar `_server_meter_check()` y `_METER_URL`.** Hace `POST` a `https://proofof.ai/verify`
   con la `api_key` y el nombre de la herramienta en cada uso, *fail-open*. **MIT lo permite quitar.
   En un componente de cumplimiento laboral, tráfico saliente no declarado es un hallazgo de
   seguridad del cliente, no un detalle.** Borrar también `meok_upsell()` (está expuesto como
   herramienta MCP) y los enlaces a Stripe.
2. 🔴 **Configurar `_HMAC_SECRET` o borrar el campo `sig`.** Por defecto `_sign()` devuelve la cadena
   `"unsigned-no-key-configured"` dentro de un objeto llamado `attestation`. **Un expediente con un
   campo de firma cuyo valor es texto que dice que no hay firma es peor que un expediente sin firma.**
3. ⚠️ **Construir la tabla de transposición que el repo NO tiene.** `check_member_state_transposition`
   **exige que el llamante aporte la fecha**. Esa tabla —27 Estados × estado × fecha × ley nacional—
   **es el activo propio del *engagement*** y es lo que ningún repo del mundo tiene hoy.

**Lo que el fork SÍ trae gratis y vale:** su diccionario `KNOWN_NATIONAL_PRECURSORS` ya codifica
**ES** (RDL 9/2021, en vigor 2021-08-12, **umbral de presunción 1** — un solo indicador de control),
**IT** (DL 152/2022 + art. 1-bis, 2022-08-13, umbral 2), **FR** (Loi Travail 2016 + LOM 2019,
2019-12-26, umbral 2) y **PT** (Lei 13/2023). **Eso es el esqueleto de la tabla: hay que
verificarlo contra el texto legal, que NO pude leer en este pase.**

**Cómo se compone con el resto:** las herramientas
`check_algorithmic_management_disclosure`, `check_human_oversight_decisions` y
`check_worker_personal_data_protection` cubren los deberes de **información, revisión humana y
límites al tratamiento de datos emocionales y biométricos**; **el cálculo de si el sistema
discrimina lo aporta la Receta 29.** Son complementarias: **ésta dice a quién hay que contarle qué,
aquélla calcula el número que hay que contar.**

**Para quién:** una plataforma con operación en varios Estados miembros; un ERP/HRIS que vende a
plataformas; un cliente que recibió una consulta de su comité de empresa.

**Duración:** 4-6 semanas para el registro de 27 jurisdicciones; **facturable como RETAINER**,
porque la transposición se está moviendo este mes y el registro se desactualiza solo.

## Receta 31 — **La trazabilidad candidato × versión de modelo × decisión: el dato que ninguna plataforma guarda y las dos regiones exigen reconstruir** *(nueva, pase 24 — global, y la de mayor reuso transregional)*

**La observación que la hace necesaria:** las cinco plataformas abiertas del tier vertical
(`frappe/hrms`, `odoo`, `orangehrm`, `OpenCATS`, `horilla`) gestionan el reclutamiento como proceso y
**ninguna tiene campo para el resultado de una auditoría de sesgo, ni «categoría protegida» como dato
de primera clase, ni registro de qué versión del modelo decidió sobre qué candidato.** Y **tanto la
LL144 (publicar por categoría, anualmente) como la Directiva 2024/2831 (explicar una decisión
significativa a la persona) obligan a poder reconstruir eso hacia atrás.**

**El patrón, que es deliberadamente aburrido y por eso funciona:**

1. **Una tabla de eventos *append-only* al lado de la plataforma, nunca dentro.** `(candidato_id,
   etapa, decisión, timestamp, modelo_id, modelo_version, hash_de_features, operador_humano)`.
   **Fuera del esquema del ATS**: así el copyleft de `frappe/hrms` u `orangehrm` no toca nada nuestro
   y la plataforma se puede actualizar.
2. **La categoría protegida vive SEPARADA y se une sólo para agregar.** Es el punto delicado:
   hace falta el atributo para calcular el *impact ratio* y **no debe estar en la mesa donde se
   decide.** Dos almacenes, una vista de agregación, y **jamás el atributo como *feature*.**
3. **Contadores versionados con [evidentlyai/evidently](https://github.com/evidentlyai/evidently)**
   (**Apache-2.0**, 11.353 B `379054a067cb`) sobre la tabla de eventos: deriva entre auditorías.
   **Porque una obligación anual con un modelo que se reentrena cada sprint es una obligación que se
   incumple entre auditorías sin que nadie lo note.**
4. **Escaneo periódico con [Giskard-AI/giskard](https://github.com/Giskard-AI/giskard)**
   (**Apache-2.0**, 11.352 B `75ace36ed950`, vivo en `6855c57f`) como red de seguridad.
   ⚠️ **`repo:` devuelve 422 para este repo: está vivo, no indexado. Resolver con `ls-remote`, no
   con la API de búsqueda.**
5. **El puente al HRIS propietario, si el cliente tiene SAP:**
   [aiadiguru2025/sf-mcp](https://github.com/aiadiguru2025/sf-mcp) (**MIT**, 1.070 B `6a9c07b53976`,
   18★, 43 herramientas MCP sobre SuccessFactors) — **es la fila más estrellada que toca este plano
   desde el lado del agente, y existe contra el HRIS cerrado, no contra los cinco abiertos.**

**Por qué tiene el mayor reuso transregional del plano:** el **mismo** registro de eventos sirve al
*impact ratio* de Nueva York, a la explicación individual de la Directiva europea, al derecho de
acceso a la programación del algoritmo de **Chile** y a la política de gestión algorítmica de
**México**. **Un artefacto, cuatro regímenes** — la misma economía que el pase 13 encontró en
accesibilidad.

**Lo que NO se promete:** que las cinco plataformas no tengan esos campos lo establecí **por censo de
vocabulario sobre el plano, no abriendo los cinco esquemas**. **Antes de cotizar: abrir el esquema
del ATS concreto del cliente.** Media jornada.

## Receta 32 — **El derecho de acceso al algoritmo que el Estado tiene y no puede ejercer** *(nueva, pase 24 — la receta de LATAM, y la única del plano con un obligado que ya pidió ayuda)*

**El dato que la ordena, y es de la propia autoridad:** la Ley 21.431 de Chile da a la autoridad,
**para efectos de fiscalización**, acceso **a la programación del algoritmo** y a explicaciones
completas y suficientes —**un derecho más fuerte que el europeo, que llega a la explicación y no al
código**— y la **evaluación del Ministerio del Trabajo** señala que hubo **dificultades para
verificar en terreno el funcionamiento de los algoritmos**. ★ **El Estado tiene el derecho de
acceso más amplio del plano y declara no tener cómo ejercerlo. Eso no es una oportunidad inferida:
es un obligado que publicó su propia brecha.**

**Y el suministro abierto para ejercerlo, censado:** `worker surveillance` **0** por encima de 10
estrellas; `EEOC compliance` **0**; `GDPR article 22 automated decision` **0**; y **ni un repo en
español o portugués sobre fiscalización algorítmica laboral apareció en ninguna consulta.**

**La receta — un banco de pruebas de caja negra, no una auditoría de código:**

1. **No pedir el código: pedir el comportamiento.** El acceso a la programación es un derecho de la
   autoridad, no una capacidad operativa (leer el código de un sistema de asignación en producción no
   dice qué hace). **Construir en su lugar un banco de pruebas que inyecte perfiles sintéticos
   equivalentes salvo en un atributo y mida la diferencia de asignación, de puntuación y de tarifa.**
2. **Piezas:** [fairlearn](https://github.com/fairlearn/fairlearn) (**MIT**) para la métrica de grupo;
   [dssg/aequitas](https://github.com/dssg/aequitas) (**MIT**) para el informe;
   [interpretml/interpret](https://github.com/interpretml/interpret) (**MIT**) para el caso
   individual. **Las tres MIT, las tres leídas por bytes, ninguna con restricción de uso comercial.**
3. **El entregable es el PROTOCOLO, no el software.** Lo que un ministerio del trabajo puede adoptar,
   publicar y exigir es un procedimiento reproducible con umbrales. **El software es el anexo.**
4. **Y la fase que lo hace creíble, prestada de `cloudflare/security-audit-skill`** (ya en
   `compose/patterns.md:228`): **agentes separados que intentan REFUTAR cada hallazgo** antes de
   reportarlo. En una fiscalización, un falso positivo cuesta la credibilidad del instrumento entero.

**Para quién, en orden de concreción:** la Dirección del Trabajo chilena y el Ministerio del Trabajo
(tienen el derecho y declararon la brecha); el Ministerio del Trabajo de **Colombia**, que emitió la
**Circular 0086 del 2026-07-29** sobre inspección del trabajo en plataformas de reparto; una
plataforma regional que prefiere llegar con el banco de pruebas corrido antes de que se lo corran.

**Lo que NO se promete, y es importante decirlo en la región donde más tienta exagerar:** 🔴 **no
leí ningún texto legal primario en este pase** — el sitio del Ministerio del Trabajo chileno, el
texto de la ley en natlex de la OIT y el proyecto de ley 430-2026 de la Cámara colombiana **devolvieron
todos 000 desde este entorno.** Todo el encuadre regulatorio de esta receta es **fuente secundaria
con fuente nombrada**. **La primera hora facturable es leer la Ley 21.431 y la Circular 0086 en el
original**, y si el alcance del derecho de acceso resulta más estrecho de lo que dicen las fuentes
secundarias, **esa corrección es el primer entregable del proyecto.** Hay además una **discrepancia
de fechas sin resolver**: una evaluación ministerial dice que *«la ley entra en vigor en enero de
2026»* mientras el texto publicado indica vigencia diferida al **2022-09-01**. **No cotizar sin
aclararla.**

## Receta 33 — **La marca que SOBREVIVE a la publicación: firmar es el 20 % del trabajo y la prueba de regresión es el otro 80 %** *(nueva, pase 25 — la receta base del plano, global)*

**El problema que resuelve, y no es el que el cliente cree:** el Art. 50(2) del AI Act y el SB 942
californiano no piden *firmar*: piden que el contenido **salga y siga estando** detectable por máquina.
**Firmar es un `c2patool` en un paso de CI. Lo difícil es que el manifiesto llegue vivo al navegador**,
porque el CMS, los plugins de optimización y la CDN lo destruyen sin avisar (Tendencia 89).

**Piezas, todas verificadas en el pase 25:**

| Paso | Pieza | Licencia | Por qué ésta |
|---|---|---|---|
| Firmar en el pipeline | [`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs) o [`c2pa-python`](https://github.com/contentauth/c2pa-python) | **MIT OR Apache-2.0** / Apache-2.0 | Implementación de referencia. Python si el pipeline es de datos |
| Firmar / inspeccionar a mano | [`contentauth/c2patool`](https://github.com/contentauth/c2patool) | Apache-2.0 | CLI; sirve de oráculo en las pruebas |
| Texto (la modalidad olvidada) | [`dualeai/c2patxt`](https://github.com/dualeai/c2patxt) | Apache-2.0 | **Única pieza del plano para texto Unicode plano** |
| Marca de agua complementaria | [`facebookresearch/content-seal`](https://github.com/facebookresearch/content-seal) | MIT | Multimodal y robusta; **NO sustituye al manifiesto, lo respalda cuando se pierde** |
| 🔴 **La pieza que hace la receta** | [`c2pa-design/c2pa-check`](https://github.com/c2pa-design/c2pa-check) | Apache-2.0 / MIT | **Hace FALLAR EL BUILD cuando la procedencia desaparece.** Es el único control de regresión que existe |
| Verificación en cliente | [`CreativeMayhemLtd/provcheck`](https://github.com/CreativeMayhemLtd/provcheck) | Apache-2.0 **por archivo** | Local-first, y **contrasta manifiesto contra marca neuronal** |
| Veredicto para un agente | [`harelrech/c2pa-mcp`](https://github.com/harelrech/c2pa-mcp) | Apache-2.0 / MIT | MCP con veredictos listos para un LLM |

**El cableado, y el orden importa:**
1. **Firmar lo antes posible**, en el mismo paso que genera el artefacto, con `c2pa-rs`/`c2pa-python`.
2. **Publicar en un entorno de pruebas idéntico al de producción** —mismo CMS, mismos plugins, misma CDN—.
3. **`c2pa-check` contra las URLs REALMENTE SERVIDAS** (`src` **y** `srcset`, como las pide el navegador),
   no contra el fichero del repositorio. **Aquí es donde aparece el fallo**, y `wp-image-c2pa-measurements`
   demuestra que aparece con ajustes por defecto.
4. **Si el contenido es texto en WordPress: desactivar `wptexturize` Y `use_smilies`.** Los dos.
   Uno solo no basta, y en tema de bloques hace falta además que no corran sobre la plantilla completa.
5. **`content-seal` como segunda capa**, asumiendo por escrito que es derrotable (`WatermarkAttacker`).

**Lo que NO se promete, y va en la propuesta:** 🔴 **robustez.** `XuandongZhao/WatermarkAttacker`
(283★, NeurIPS 2024) demuestra que las marcas invisibles son **demostrablemente removibles** con IA
generativa, y hay **36.393★** de herramienta de borrado lista para usar. **Lo que se entrega es
cumplimiento y traza, no inviolabilidad.** Decirlo primero es la diferencia entre un proyecto y un
litigio.

## Receta 34 — **El expediente del Art. 50 para un DEPLOYER europeo: un Reglamento no se transpone, así que el registro de 27 Estados NO hace falta** *(nueva, pase 25 — la receta de EMEA)*

**La frontera que ahorra el trabajo más caro, y es la inversa del pase 24:** el pase 24 (Directiva
2024/2831) necesitaba un **registro de 27 transposiciones** porque una Directiva se transpone.
**El AI Act es un REGLAMENTO: el Art. 50 es directamente aplicable y uniforme en los 27.** ⇒ **No se
cotiza un registro de transposición en este plano. Se cotiza una sola lectura del artículo y la
evidencia de haberlo cumplido.**

**Las dos obligaciones son de SUJETOS DISTINTOS y se cablean distinto:**
- **Art. 50(2) — el PROVEEDOR** marca la salida de forma legible por máquina (las cuatro modalidades).
- **Art. 50(4) — el DEPLOYER** divulga el *deepfake*. **Y la una no apaga la otra:** un cliente que
  usa un modelo ajeno **ya marcado** sigue debiendo su propia divulgación.

**Piezas:** [`eduard-wolf/eu-ai-act-content-transparency`](https://github.com/eduard-wolf/eu-ai-act-content-transparency)
(MIT, 0★ — árbol de decisión, catálogo de casos y **una compuerta de evidencia editorial nativa de
git**, que es exactamente la forma del expediente), [`EdgeF-4/ai-act-kit`](https://github.com/EdgeF-4/ai-act-kit)
(MIT, 0★, autoalojable **para deployers**), [`goww7/acttrace`](https://github.com/goww7/acttrace)
(Apache-2.0, 1★ — clasifica por riesgo y **genera los avisos del Art. 50**) y
[`Security4Media/c2pa-video-player`](https://github.com/Security4Media/c2pa-video-player) (Apache-2.0, 7★)
si hay vídeo.

⚠️ **El reloj que ya pasó, y hay que preguntarlo en la primera reunión:** la prórroga para marcar
**sistemas ya en el mercado antes del 2026-08-02 venció el 2026-12-02** — **hace tres días**.
**FUENTE ÚNICA Y NO VERIFICADA** (se atribuye al Digital Omnibus, Reg. (UE) 2026/1744, y al art. 111(4));
`eur-lex.europa.eu` **no resuelve desde esta sesión**. **No cotizar sobre esa fecha sin el texto
oficial, pero sí PREGUNTAR por ella: si el cliente tiene sistemas pre-agosto sin marcar, está en mora
y no lo sabe.**

## Receta 35 — **La divulgación latente de California y el acantilado del 2027-01-01** *(nueva, pase 25 — la receta de North America)*

**Lo que California pide y Europa no:** una **divulgación LATENTE** incrustada en imagen, vídeo y audio
—que identifique el contenido, **nombre el sistema y la VERSIÓN** y dé la fecha de creación o
alteración— *en la medida en que sea técnicamente viable*. **«Versión del sistema» es un requisito de
TRAZABILIDAD, no de marcado**, y es el mismo dato que el pase 24 encontró que ninguna plataforma
guarda (Receta 31). ⇒ **Quien ya construyó la traza del pase 24 tiene media receta hecha; véndase junto.**

**El calendario, que es el argumento de urgencia:**

| Fecha | Quién entra |
|---|---|
| **2026-08-02** | Deberes del **proveedor** operativos (SB 942, movido por AB 853) |
| **2027-01-01** | 🔴 **Plataformas de alojamiento** — a 27 días del cierre del año |
| **2028-01-01** | Fabricantes de **dispositivos de captura** |

**Piezas:** [`gsengai/gsengai`](https://github.com/gsengai/gsengai) (Apache-2.0, 0★) — ★ **el único repo
del mundo medido en este pase que cubre a la vez el Art. 50 europeo y el SB 942 californiano**, y por
eso es el punto de partida de un cliente transatlántico; más
[`nazaa-arch/synthetic-content-compliance-cli`](https://github.com/nazaa-arch/synthetic-content-compliance-cli)
(MIT, creado el 2026-12-02) para auditar y estampar, y
[`bde-labs/dst-xmp-check`](https://github.com/bde-labs/dst-xmp-check) (MIT, creado **hoy**) para la
forma del campo **IPTC Digital Source Type**, que es el vocabulario en el que se escribe «esto lo hizo
una máquina».

⚠️ **Conflicto de fuentes registrado y NO resuelto:** varias fuentes secundarias describen un **SB 1000**
(2026) que habría **eliminado el umbral del millón de usuarios**, suprimido la divulgación visible
opcional y renombrado la herramienta de detección. **Otras lo niegan.** ⇒ **El umbral decide si el
cliente está dentro o fuera del ámbito. No cotizar ámbito sin el texto promulgado.**

## Receta 36 — **La etiqueta doble de GB 45438-2025, y por qué un artefacto único global falla en Corea** *(nueva, pase 25 — la receta de APAC, y la de mayor riesgo legal)*

**China pide DOS etiquetas sobre el mismo contenido, y es el único régimen medido que lo hace así:**
- **Explícita** — visible para la persona.
- **Implícita** — en los metadatos del fichero.
- **Y la plataforma debe VERIFICAR los metadatos en la subida** y etiquetar lo que sea o pueda ser
  generado por IA. **Eso crea un obligado con producto, que es la razón por la que aquí hay código**
  (Tendencia 90).

**Piezas, y son las únicas del plano que mapean un deber a nivel de artículo:**
[`savantcat/savantcat-ai-compliance-mcp`](https://github.com/savantcat/savantcat-ai-compliance-mcp)
(MIT, 0★) — **MCP de 生成式AI备案 / AI生成内容标识 / 深度合成 / 算法备案 con preguntas y listas de
autochequeo a nivel de artículo**; [`JavaerGe/lmmAI4j-web`](https://github.com/JavaerGe/lmmAI4j-web)
(Apache-2.0) para la pila Java; y [`MRtpHoZ/bili-ai-filter`](https://github.com/MRtpHoZ/bili-ai-filter) (MIT) como prueba de que
la etiqueta de plataforma ya se consume.

🔴 **EL PASIVO QUE UN PLAYBOOK GLOBAL CREA EN EXACTAMENTE UNA REGIÓN, y es el patrón de flota por
TERCERA vez** (1.ª: híbridos PQC y Australia, pase 15; 2.ª: RMSV chino vs. CRA, pase 17):
**Corea exige que la etiqueta sea «claramente reconocible» ponderando factores como la EDAD del
usuario, y admite excepción para obra artística cuando etiquetar dañaría la experiencia estética.**
**Un artefacto único, uniforme y siempre visible —el que Europa y California premian— es
simultáneamente insuficiente en Corea (no pondera) y excesivo (no contempla la excepción).**
⇒ **La etiqueta se parametriza por jurisdicción desde el primer día, o se reescribe el producto.**
Ley coreana en vigor **2026-01-22**, tope de multa **KRW 30 M**, **prórroga declarada de al menos un
año** y ⚠️ **una enmienda pendiente que propone diferirla tres años — NO CONFIRMADA**.

⚠️ **HUECO DECLARADO Y NO DISIMULADO: Japón, Singapur, India y Taiwán NO SE MIDIERON en este plano.**
Se buscó en inglés y en chino; **no se buscó en japonés ni en coreano**. **Es hueco de medición, no
ausencia medida**, y pesa porque esta KB registra a Japón con doctrina exportada (pase 17) y a Corea
con ley vinculante.

## Receta 37 — **El etiquetador de ventana electoral de Brasil y el reloj de 72 h de Chile: la región legisló el CONTENIDO y no legisló el ARTEFACTO** *(nueva, pase 25 — la receta de LATAM)*

🔴 **LA DISTINCIÓN QUE DECIDE LA VENTA, Y ES EL ANÁLOGO EXACTO DEL PASE 17** (*«es dato personal, no
vulnerabilidad»*): **en Brasil el deber de etiquetar vigente es ELECTORAL, no general.** La resolución
final del **TSE del 2026-04-22** obliga a **etiquetar todo contenido generado o alterado por síntesis**
y **prohíbe el contenido sintético en las 72 h previas y las 24 h posteriores** a la elección.
**El PL 2338/2023 —que sí traería un deber general de identificador verificable— sigue en la Cámara**
⚠️ **con estado contradictorio entre fuentes** (aprobado en el Senado el 2024-12-10; en comisión
especial a octubre de 2026 según una fuente, «parado» según otra).
⇒ **Un cliente brasileño que cumple el TSE NO tiene cubierto NADA de un deber tipo Art. 50, y al
revés. Son dos productos y se cotizan separados.**

**Chile tiene el mecanismo más cercano a una ley de etiquetado de la región:** Boletín **17795-19**,
aprobado **en general** por la Cámara, que obliga a las plataformas a **marcar de forma visible todo
contenido generado con IA** mediante **sellos o marcas de agua**, con **retiro en 72 h** de lo
denunciado, multas de **380.000 a 760.000 USD** (hasta **10.000 UTM**) y un derecho de **«integridad
digital»** sobre imagen, cuerpo y voz **incluso después de la muerte**. ⚠️ **Fechas en conflicto entre
fuentes (2026-07-23 vs. septiembre de 2026)** y ⚠️ **una fuente advierte que la agencia que debe
vigilarlo podría llegar un año tarde.** **Falta la votación en particular en ambas cámaras: NO es ley.**

**El cableado, y es de arquitectura porque el plazo no se cumple a mano:** 72 h de retiro **y** una
ventana electoral de 96 h en total **no se gestionan con un proceso humano**. Se monta con
`c2pa-python` firmando en el ingreso, `c2pa-check` como compuerta, y un índice de contenido publicado
**consultable por ventana temporal** — porque lo que la ley pregunta no es «¿está marcado?» sino
**«¿qué publicaste entre estas dos fechas y puedes retirarlo en 72 h?»**.

🔴 **LA OFERTA ABIERTA DE LA REGIÓN EN ESTE PLANO: CERO LIMPIO, Y MEDIDO EN DOS IDIOMAS.**
`marca de agua contenido IA` devolvió **1 repo con 0★ — y es de BORRADO** (`SyncraLabs/Ghost`);
`rotulagem conteudo gerado IA` devolvió **0**. **De los 48 slugs sondeados en este pase —44 citados, 43 vivos y uno VACÍO—, NINGUNO tiene
autoría latinoamericana identificable.** Contrasta de frente con el plano fiscal de travel 10 (Brasil
con la capa OSS más fuerte del mundo) y con el de empleo del pase 24 (LATAM con el derecho de acceso
más fuerte del mundo). **Aquí la región tiene el reloj más corto y el castigo más alto, y no tiene una
sola pieza construida.**

⚠️ **HUECOS DECLARADOS: México — NO SE ENCONTRÓ NADA** sobre etiquetado en dos búsquedas (una en
español explícita). **Colombia** — aparece el **PL 025/2026** con clasificación por niveles de riesgo,
**pero ninguna fuente le atribuye un artículo de etiquetado**. **Argentina, Perú y Centroamérica no
localizados.** **Son huecos de medición y se dicen así, porque el silencio se confunde con cobertura.**

## Receta 38 — **El certificado de autoauditoría indio: el único deber del mundo que ya pide un ENTREGABLE PUBLICABLE** *(nueva, pase 26 — la receta de APAC, y la de mayor valor inmediato)*

**Por qué esta primero.** Las Consumer Protection (E-Commerce) (Amendment) Rules, notificadas el
**2026-09-09**, obligan a toda entidad de comercio electrónico a hacer una **autoauditoría anual** y a
**mostrar de forma destacada un certificado** que declare la plataforma libre de patrones oscuros
(fuente secundaria nombrada; texto primario no leído, hueco 1). ⇒ **Es un RELOJ con un ARTEFACTO
PÚBLICO al final, que es el objeto que esta flota ya sabe modelar** (cf. el registro de piscinas de
NSW en travel 43, la etiqueta de GB 45438 en el pase 25).

**Cableado, con piezas verificadas este pase:**

1. **Inventario de superficie.** [`privacy-tech-lab/gpc-web-crawler`](https://github.com/privacy-tech-lab/gpc-web-crawler)
   (MIT, 14★, push 2026-12-05) como esqueleto de rastreo — es el único rastreador de cumplimiento
   vivo y permisivo del plano. Se le cambia la señal observada: en vez de Global Privacy Control,
   las ocho categorías con dato (ver paso 3).
2. **Clasificación del texto de interfaz.** [`yamanalab/why-darkpattern`](https://github.com/yamanalab/why-darkpattern)
   (**Apache-2.0**, 5★) — **la única pieza del tier de detección con licencia permisiva y respaldo
   citable** (IEEE BigData 2023). Da además explicabilidad, que es lo que un certificado necesita.
3. ***!!!* **EL PASO QUE DECIDE LA RECETA Y QUE CASI TODO EL MUNDO SE SALTARÁ: declarar el alcance en
   8 de 13, no en 13.** Por la tendencia 95, el corpus de Mathur no tiene **ni una fila** para
   `bait and switch`, `disguised advertisement`, `nagging`, `SaaS billing` ni `rogue malware`. **Esas
   cinco se auditan por REVISIÓN HUMANA GUIADA, no por clasificador.** El crucigrama
   `report/mapping_mathur_to_ccpa.md` de [`naman79820/patternguard`](https://github.com/naman79820/patternguard)
   dice exactamente qué mapea limpio y qué no. 🔴 **Un certificado que declare cobertura de 13/13
   apoyado en este corpus es una declaración falsa, y la declaración es pública y firmada.**
4. **Capa agéntica de informe.** [`vmarafetti/crit`](https://github.com/vmarafetti/crit) (MIT, 8★)
   como patrón de salida: severidad + esfuerzo + etiqueta de audiencia + cita de la norma al pie.
   ⚠️ **Con el campo que `crit` NO tiene: `valid_from`/`valid_until` por cada norma citada**
   (tendencia 96).
5. **Evidencia.** Captura por caso, como hace `patternguard` en `report/screenshots/`. El certificado
   es público: la evidencia tiene que sobrevivir a que alguien la mire.

**Entregable:** autoauditoría anual + certificado mostrable + expediente de evidencia, con el alcance
honesto (8 automatizadas / 5 humanas) escrito en el propio certificado.

## Receta 39 — **El reloj de la lista negra europea: diez prácticas, cero código, y una ventana de 25 días** *(nueva, pase 26 — la receta de EMEA)*

**El hecho.** La Comisión propuso el **Digital Fairness Act el 2026-11-11** (COM(2026) 1100): sustituye
la UCPD de 2005 por un **Reglamento directamente aplicable**, prohíbe el diseño de interfaz que
manipule, y trae una **lista negra de diez prácticas desleales en toda circunstancia** (Anexo I,
Parte III, puntos 53 a 62), con multas de **hasta el 6% del volumen de negocios mundial**. Es una
**propuesta**: Parlamento y Consejo pueden cambiarla.

🔴 **Y el dato de primera mano que convierte esto en proyecto: `Digital Fairness` aparece en 0 de los
466 ficheros clonados, `UCPD` en 0 y `Unfair Commercial` en 0.** La norma que gobierna HOY en Europa
—la UCPD, con 21 años— **no ha reclutado una línea de código**, y la que viene tampoco todavía.

**Cableado:**

1. **No empezar por la norma: empezar por el art. 25 del DSA, que YA está vigente.** Prohíbe las
   interfaces que engañen, **sin definir** qué cuenta como patrón oscuro, y el art. 25(3) permite a la
   Comisión emitir orientación sobre prácticas concretas —entre ellas **pedir repetidamente una
   elección ya hecha** y **hacer la terminación más difícil que la suscripción**. ⇒ **Esas dos son
   accionables hoy sin esperar al DFA, y son las mismas que regulan India y Corea.**
2. **Construir sobre** [`c15t/c15t`](https://github.com/c15t/c15t) (**Apache-2.0**, 2.063★, push
   2026-12-05) si el stack es React/Next, o [`orestbida/cookieconsent`](https://github.com/orestbida/cookieconsent)
   (**MIT**, 5.798★) si es JS puro.
3. **Hablar TCF con** [`iabtcf-es`](https://github.com/InteractiveAdvertisingBureau/iabtcf-es)
   (**Apache-2.0**, 11.361 B). 🔴 **Y NO copiar texto de la especificación al anexo del cliente: el
   repo del TCF no tiene licencia** (tendencia 98). Citarlo por URL y versión, no reproducirlo.
4. **Probar la retirada del consentimiento, no solo su obtención.** Es donde, según fuente de baja
   autoridad marcada como tal, **el 53% de los CMP falla**. Se mide con
   [`CookieBlock`](https://github.com/dibollinger/CookieBlock) (MIT): compara el propósito
   **declarado** de cada cookie con el **efectivamente colocado**.
5. **Control adversario gratis:** instalar [`Consent-O-Matic`](https://github.com/cavi-au/Consent-O-Matic)
   (**MIT en fichero**, 4.356★) contra el propio banner. ⭐ **Si una extensión académica de Aarhus
   puede rechazar automáticamente el diálogo, el diálogo no está imponiendo una elección genuina —
   está imponiendo FRICCIÓN. Es el mejor test negativo del plano y es gratis.**

## Receta 40 — **North America: el deber sin regla, y por qué el entregable es un EXPEDIENTE y no un validador** *(nueva, pase 26 — la receta de North America)*

**El hecho, y es contraintuitivo.** La *Negative Option Rule* («click-to-cancel») de la FTC **fue
vacada íntegramente por el Octavo Circuito el 2025-07-08** por un defecto de procedimiento (la FTC
omitió el análisis regulatorio preliminar exigido). El 16 CFR 425 se **recodificó a su texto previo
con efecto 2026-02-12** (91 FR 6507). La FTC **reabrió** el procedimiento en marzo de 2026 con un
aviso previo; **el plazo de comentarios cerró el 2026-04-13 y no se ha publicado propuesta desde
entonces.**

⇒ 🔴 **LA CONSECUENCIA DE ARQUITECTURA: en Estados Unidos hay DEBER (Sección 5 de la FTC Act, ROSCA, y
leyes estatales de cancelación) y NO HAY REGLA ENUMERADA. No se puede escribir un validador contra una
lista que no existe.** Por eso aquí el entregable cambia de tipo: **no es un chequeador, es un
expediente defendible.**

**Cableado:**

1. **Capturar el flujo, no puntuarlo.** Grabación paso a paso del alta y de la baja, con sellos de
   tiempo y número de pantallas de cada una. **La métrica que importa es comparativa: pasos para
   suscribirse contra pasos para cancelar.** Es la formulación del art. 25(3) del DSA y sirve igual
   como prueba ante la Sección 5.
2. **Señal de opt-out verificable:** [`gpc-web-crawler`](https://github.com/privacy-tech-lab/gpc-web-crawler)
   (MIT) para demostrar que **Global Privacy Control** se respeta. California exige atender la señal
   y su reglamento de privacidad está vigente desde **2026-01-01**.
3. **Informe con cita y fecha:** [`crit`](https://github.com/vmarafetti/crit) (MIT) ⚠️ **corrigiendo
   su cita caduca: donde dice «FTC click-to-cancel», el expediente debe decir «FTC Act §5 y ROSCA»,
   porque la regla está vacada** (tendencia 96).
4. **Estado por estado**, no federal: las leyes estatales de cancelación siguen vigentes y son el
   riesgo real mientras la regla federal no vuelva.

⚠️ **NO VERIFICADO Y NO CITADO COMO HECHO: una multa de 632.500 USD a Honda por patrón oscuro aparece
en una sola fuente secundaria. No se usa.**

## Receta 41 — **El guardarraíl del plano: por qué un clasificador de patrones oscuros NO debe devolver «CONFORME»** *(nueva, pase 26 — y es la receta que evita el incidente)*

**El problema, en una línea.** Las 13 categorías indias y las 10 de la lista negra europea **no son
decidibles desde la interfaz sola.** `false urgency` requiere saber si la urgencia es **falsa** —es
decir, el stock real—; `bait and switch` requiere saber qué se prometió; `disguised advertisement`
requiere saber quién pagó. **Un modelo que solo ve el DOM no puede decidirlas.**

**Las tres reglas, y la tercera es la que un equipo se salta:**

1. **El verdicto por defecto es `INDETERMINADO`, no `CONFORME`.** Mismo razonamiento que la Receta 136
   de travel (un agente que ve un solo sensor de cloro no puede concluir conformidad): **un detector
   que ve un contador en cuenta atrás ha detectado un CONTADOR, no una urgencia falsa.** Solo puede
   afirmar «urgencia falsa» si se le aporta el stock real como segunda entrada.
2. **Nunca emitir conformidad sobre las cinco categorías sin corpus** (`bait and switch`,
   `disguised advertisement`, `nagging`, `SaaS billing`, `rogue malware`). **Sin dato de
   entrenamiento, el modelo no está midiendo: está adivinando con tono de medida** (tendencia 95).
3. 🔴 ***!!!* **LA REGLA QUE SALE DE ESTE PASE Y QUE ES LA MÁS RELEVANTE PARA AI STUDIOS: el generador
   de interfaz es parte del plano.** Hay literatura de 2026 que mide patrones engañosos en
   **componentes de comercio electrónico generados por LLM** (*«Deception at Scale: Deceptive Designs
   in 1K LLM-Generated Ecommerce Components»*, arXiv 2502.13499 — **leído solo por título y resumen de
   búsqueda, declarado en el registro de huecos**). ⇒ **Si un estudio genera la tienda con un agente,
   el agente puede estar produciendo la infracción que otro agente audita después. El control
   pertenece al momento de la GENERACIÓN, no solo al de la auditoría: la lista negra de diez y las
   trece categorías deben estar en el prompt del generador, no únicamente en el checklist del
   revisor.**

**Entregable del guardarraíl:** una tabla de tres columnas —categoría legal · decidible desde el DOM
(sí/no/necesita entrada X) · origen del dato de entrenamiento— adjunta a cualquier propuesta de
detección. **Sin esa tabla, el cliente no puede saber qué compró.**

## Receta 42 — **El puente que sí se puede publicar: interoperar por el lado abierto y declarar el borde** *(nueva, pase 27 — la receta base del plano)*

**El problema que resuelve.** El cliente quiere «interoperabilidad de mensajería» y cree que compra
un conector a WhatsApp. No se le puede entregar en abierto (tendencia 105: la documentación va bajo
NDA). Lo que **sí** se le puede entregar es una red propia que interopera por estándares publicables,
y el borde dicho con precisión.

**Piezas, todas con licencia leída por bytes en el pase 27:**

| Capa | Pieza | Licencia | Por qué esta |
|---|---|---|---|
| Servidor | [element-hq/synapse](https://github.com/element-hq/synapse) | ⚠️ **AGPL-3.0** (34.523 B) | El homeserver vivo. **Es AGPL: se despliega, no se cierra** |
| Especificación | [matrix-org/matrix-spec](https://github.com/matrix-org/matrix-spec) | ✅ **Apache-2.0** (10.174 B) | La espec. es permisiva: se puede citar, extender y publicar |
| Cliente/SDK | [matrix-org/matrix-rust-sdk](https://github.com/matrix-org/matrix-rust-sdk) | ✅ **Apache-2.0** (10.174 B) | **El extremo criptográfico es el cliente**: aquí va el producto cerrable |
| Grupo cifrado | [openmls/openmls](https://github.com/openmls/openmls) | ✅ **MIT** (1.058 B) | MLS/RFC 9420, el único RFC firme del plano |
| Orquestación de puentes | [beeper/bridge-manager](https://github.com/beeper/bridge-manager) | ✅ **Apache-2.0** (10.174 B) | **La única pieza permisiva de la capa de puentes** |
| Participante agéntico | [mjknowles/matrix-mcp-server](https://github.com/mjknowles/matrix-mcp-server) | ✅ **MIT** (1.072 B) | MCP **dentro de la sala**, no sobre el buzón del jardín |

**Cómo se cablea.**

1. `element-hq/synapse` como servidor, desplegado en infraestructura del cliente. **AGPL-3.0: el
   servicio se opera, el código modificado del servidor se publica. Decirlo en la propuesta.**
2. El producto del cliente se construye con `matrix-rust-sdk` (Apache-2.0) — **ahí va la propiedad
   intelectual cerrable**, y es correcto por diseño, porque en MLS el extremo criptográfico es el
   cliente y los relés son no confiables.
3. `openmls` para los grupos: **una sola implementación de MLS y las otras dos (`mls-rs`, `mlspp`)
   como pruebas de interoperabilidad cruzada**, que es exactamente lo que hizo `runneglobal/interop`
   para encontrar la divergencia del §5.6.1.
4. `beeper/bridge-manager` para los puentes a redes **que no son el jardín designado** (las que no
   exigen NDA).
5. `mjknowles/matrix-mcp-server` para que el agente sea **un participante de la sala con su propia
   identidad**, no un lector del buzón de una persona.

🔴 **EL BORDE, Y VA EN LA PRIMERA PÁGINA DE LA PROPUESTA, NO EN EL ANEXO:** el conector al canal del
art. 7 de WhatsApp **no forma parte del entregable abierto**. Requiere firmar el NDA de Meta y lo que
se escriba con esa documentación no es publicable. **Si el cliente lo quiere, es un flujo de trabajo
bilateral y contractual, con su propio presupuesto y su propio riesgo — no una tarea de ingeniería.**

## Receta 43 — **El agente de mensajería de sólo lectura, y por qué la restricción es la arquitectura** *(nueva, pase 27)*

**La observación que la origina.** De los cuatro `whatsapp-mcp` medidos, el que está vivo y bien
licenciado (`finereli/whatsapp-mcp`, **MIT 1.066 B, 427★, push 2026-12-05**) es explícitamente **de
sólo lectura** sobre el historial propio. El de 7.020★ (`lharries/whatsapp-mcp`, MIT) es de
lectura/escritura y **lleva 17 meses sin un commit**.

**La receta.**

1. **El agente lee, el humano escribe.** Búsqueda y recuperación sobre el historial vía MCP; redactar
   el borrador; **el envío lo ejecuta la persona en su cliente**.
2. **Nunca por el canal de ingeniería inversa en producción cliente.** `whatsmeow` (MPL-2.0, 8.025★)
   es excelente ingeniería y **no es un canal autorizado**: si el jardín cambia o aplica sus
   condiciones, el entregable deja de funcionar y el riesgo es del cliente. Usarlo para prototipos
   internos y decirlo.
3. **Preferir el lado abierto para lo agéntico:** `mjknowles/matrix-mcp-server` o
   `IA-PieroCV/cc_matrix_channel` (los dos MIT) contra un homeserver propio. **Ahí el agente puede
   escribir, porque la sala es del cliente.**

⚠️ **Y la trampa de nombre, medida: hay CUATRO repos llamados `whatsapp-mcp` con CUATRO regímenes
distintos** — `lharries` MIT, `finereli` MIT, `felipeadeildo` **GPL-3.0**, `verygoodplugins`
`NOASSERTION`. 🔴 **El nombre no identifica el proyecto ni el permiso: resolver dueño y licencia por
bytes antes de añadir la dependencia.**

## Receta 44 — **El guardarraíl del plano: por qué un agente NO debe afirmar «interoperable» ni «conforme a MIMI»** *(nueva, pase 27 — y es la receta que evita el incidente)*

**El fallo que evita.** Un clasificador o un agente que responda «este sistema es interoperable» o
«esta implementación es conforme a MIMI» está emitiendo un juicio que **no tiene estado estable**,
porque el estándar es un **borrador móvil** (tendencia 107): MIMI no tiene **ningún RFC**, y
`protocol-06` → `protocol-07` cambió la superficie de cable.

**Los tres veredictos permitidos, y el que hay que devolver por defecto:**

1. `CONFORME A <documento>@<revisión> EN <fecha>` — **nunca `CONFORME` a secas.** La conformidad de
   este plano es una terna, no un booleano.
2. `DIVERGE EN <lista>` — y entonces exigir el artefacto correcto: **un `DIVERGENCES.md`** que
   enumere las divergencias con su razón, como el de `runneglobal/interop`.
3. `INDETERMINADO` — **el veredicto por defecto**, y obligatorio cuando falte cualquiera de: la
   revisión del borrador, la fecha de la prueba, o el resultado de una prueba cruzada contra una
   **segunda** implementación independiente.

🔴 **Y LA REGLA DURA, QUE ES LA LECCIÓN DE LA TENDENCIA 106: un agente no debe tratar «cita el
estándar» como evidencia de «cumple el deber». Son dos bibliografías distintas.** La única
implementación abierta del estándar de este plano cita `RFC 9420` 22 veces y el reglamento que la
motiva **cero**. **Un agente que confunda las dos bibliografías declarará conforme a un deber algo
que nunca lo miró.**

⚠️ **Corolario de contratación, y vale para cualquier plano pre-estándar de esta KB: no aceptar
«conforme a X» en un pliego sin revisión y sin fecha. Es la misma exigencia que el pase 26 impuso
para las normas vacadas («preguntar DESDE CUÁNDO»), aplicada al otro extremo del ciclo de vida:
aquí hay que preguntar HASTA CUÁNDO.**

## Receta 45 — **El cumplidor del lado del corredor: ingestar la lista DROP, casar por hash y reportar estado por ítem** *(nueva, pase 28 — la receta base del plano)*

**El comprador.** El corredor de datos **registrado** en California, que desde 2026 tiene que acceder a DROP con una cadencia fija, procesar cada solicitud en plazo y **reportar un estado por cada ítem**. No es un comprador de informes: es un obligado con multa **por solicitud y por día**.

**Por qué esta receta existe.** La parte difícil del deber no es la integración, es que **la lista viene hasheada**: si tu normalización no es byte-exacta la del Estado, **no cruza nada y el incumplimiento es silencioso**. Esa parte está resuelta y es MIT.

**Las piezas, con su licencia.**
1. **Núcleo de normalización y hashing:** [`mlaass/drop-hash`](https://github.com/mlaass/drop-hash) (**MIT**, 0★, cero dependencias, Node ≥20). Implementa la **spec DROP v1.3.0 (2026-11-19)**: `hashSingle`, `hashNDZ`, `hashNameVIN`, `uploadFileName`.
2. **Catálogo / linaje:** [`datahub-project/datahub`](https://github.com/datahub-project/datahub) (**Apache-2.0**, 13.054★). Responde «¿en qué almacén vive este correo, este teléfono, este MAID?». **Sin esto no hay supresión demostrable.** Alternativa Java: [`apache/atlas`](https://github.com/apache/atlas) (**Apache-2.0**).
3. **Marco de privacidad y orquestación:** [`ethyca/fides`](https://github.com/ethyca/fides) (**Apache-2.0**, 485★, Python). Es donde vive el flujo de solicitud y el registro de lo hecho.
4. **Verificador independiente:** [`privacy-tech-lab/gpc-web-crawler`](https://github.com/privacy-tech-lab/gpc-web-crawler) (**MIT**) con su patrón **señal enviada contra comportamiento observado**, reaprovechado para comprobar que la supresión se sostuvo.

**El cableado.** `drop-hash` normaliza y hashea **tus** identificadores con las reglas del Estado → cruzas contra el fichero DROP descargado → DataHub resuelve **en qué sistemas** vive cada cruce → Fides ejecuta y **registra** la supresión por sistema → se emite el **estado por ítem** y se archiva la evidencia.

🔴 **Los cuatro guardarraíles que deciden si el entregable aguanta una auditoría.**
- **Orden de operaciones del teléfono:** quitar la extensión (`ext. 123`, `x123`, `#123`) **ANTES** de eliminar no-dígitos, y **después** quedarse con los últimos 10. Al revés se obtienen 7 dígitos y **ningún cruce**.
- **ZIP:** ZIP+4 a cinco, **ceros iniciales caídos** (`00712345` → `71234`), todo-ceros → `0`, y **postal canadiense conserva letras** (`M1B 1A1` → `m1b1a`).
- **Nombres:** NFKC, minúsculas, acentos fuera, **griego y cirílico transliterados** (`Щукин-Юрьев` → `shchukinyurev`) pero **hebreo y chino tal cual**. Un pipeline que «normalice todo a ASCII» **destruye** los dos últimos.
- **Claves compuestas (NDZ, NameVIN):** hashear **cada parte**, concatenar los **Base64** y **volver a hashear**. Hashear el texto concatenado da otro valor. Y **Base64 del digest crudo, no hex**.

⚠️ **El defecto conocido, que hay que manejar explícitamente:** uno de los vectores VIN publicados trae **45 caracteres** donde Base64 de SHA-256 tiene **44**. **No lo trates como fallo de tu código.** La única implementación abierta lo desactiva y sólo comprueba la normalización.
⚠️ **No verificado por esta KB:** que los 49 vectores *pasen* (se contaron estáticamente, **no se ejecutaron**), y el texto primario de la especificación (`privacy.ca.gov` está fuera de los dominios de red permitidos a esta sesión).

## Receta 46 — **El inventario regional de corredores: por qué hay que construirlo y no heredarlo** *(nueva, pase 28)*

**El problema, medido y no supuesto.** Las listas abiertas son **estadounidenses**: de los **1.160** hosts únicos del repo de 4.752★, **839 son `.com`**, `.uk` **24**, `.de` **13**, `.ca` **12**, y **`.jp`/`.kr`/`.br`/`.mx`/`.cl` no figuran en la distribución**. En `Scrubbr` (149 hosts) son **100 % `.com`**. **Y encima la mejor lista es CC BY-NC-SA 4.0: no comercial.** ⇒ **Doble bloqueo para un proyecto en EMEA, APAC o LATAM: la lista no te sirve por cobertura NI por licencia.**

**Qué se toma y qué no.** Se toma el **runner** —[`stephenlthorn/auto-identity-remove`](https://github.com/stephenlthorn/auto-identity-remove) (**MIT**, 912★, y el único con módulo DROP propio: `lib/drop.js`) o [`gary23w/f-ck_data_brokers`](https://github.com/gary23w/f-ck_data_brokers) (**MIT**, 4.752★)— y **no se toma la lista**. El inventario se construye desde **fuente pública estatal**: los registros obligatorios de **California, Vermont, Texas y Oregon**, que es información pública y no arrastra licencia no comercial.

**Por qué es trabajo y no un script.** Los cuatro registros no comparten esquema ni identificador, así que el inventario es **una tabla de correspondencia con una clave propia**, más la decisión —explícita— de qué cuenta como «el mismo corredor» en dos estados. [`clening/databroker-monitor`](https://github.com/clening/databroker-monitor) (**MIT**, 1★) ya vigila el registro de la CPPA y sirve de punto de partida para **uno** de los cuatro.

⚠️ **Y el límite honesto:** para EMEA no existe registro equivalente que enumere corredores, así que ahí el inventario **no se extrae: se investiga**. Eso es alcance de proyecto, no de herramienta.

## Receta 47 — **El guardarraíl: por qué un agente NO debe afirmar «suprimido» ni «cubierto por DROP»** *(nueva, pase 28 — y es la receta que evita el incidente)*

**El riesgo concreto, con su evidencia.** El tier agéntico de este plano **no cita la ley**: [`AKCodez/identity-eraser`](https://github.com/AKCodez/identity-eraser) (110★) es una ***skill* de Claude Code** y da **estatuto 0**; el runner de **4.752★** da **estatuto 0** en 71 ficheros. ⇒ **Un agente construido sobre estas piezas tiene la mecánica y no tiene la norma.**

🔴 **Las cuatro afirmaciones que el agente NO puede emitir.**
1. **«Suprimido».** Un cruce de hash dice que **un identificador coincide**, no que el registro se borró. El estado por ítem lo produce **el sistema de almacenamiento**, no el casador.
2. **«Cubierto por DROP».** La cobertura depende de **registro, estado y fecha**, y la fecha operativa está **en conflicto entre fuentes** (2026-08-01 para procesar, primer ciclo completo exigido al 2026-10-29, envío de consumidores desde 2026-01-01). **El agente cita el conflicto o se calla.**
3. **«Conforme».** Hay **cuatro** regímenes estatales de registro con **multas y topes distintos** y plazos propios; «conforme» sin jurisdicción es una afirmación vacía.
4. **«Esta lista es reutilizable».** Las dos mejores son **CC BY-NC-SA 4.0**. Un agente que incorpore esa lista a un entregable comercial **crea un problema de licencia**, no de privacidad.

**El patrón de implementación.** Tres estados y nunca dos: **`CRUCE` / `SIN CRUCE` / `INDETERMINADO`**. `INDETERMINADO` es obligatorio cuando falta cualquiera de los campos que la clave compuesta necesita — **si al agente le falta el ZIP de una clave NDZ no puede responder `SIN CRUCE`**, porque la ausencia de dato no es ausencia de persona. Es el mismo guardarraíl que travel-43 estableció para el cloro con dos sensores: **un veredicto que depende de N entradas y recibe N−1 es INDETERMINADO, no negativo.**

## Receta 48 — **El registro de actor y puesta en el mercado: la capa que ninguna plataforma trae y que decide quién responde** *(nueva, pase 29 — la receta base del plano)*

**El problema.** Dependency-Track, ORT, SW360 y GUAC resuelven *qué componentes hay*. **Ninguna modela *quién responde por este release*.** Y bajo el CRA eso cambia todo: el **fabricante** sostiene documentación técnica, diligencia debida (art. 13(5)) y marcado CE; el **importador/distribuidor** sólo verifica que el marcado y los documentos del art. 20(2) existan; el **steward** tiene régimen suave y **tiene PROHIBIDO poner el marcado CE**. Un integrador que modifica sustancialmente o publica bajo su marca **se convierte en fabricante**.

**Las piezas, todas verificadas en el pase 29:**

1. **Sustrato de componentes** — [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) (**Apache-2.0**, 11.357 B `b40930bbcf80`, 4.584★, 888 forks). Es el único del plano con monitorización **continua**, que es lo que el período de soporte exige.
2. **Hecho de composición y licencia** — [aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit) (**Apache-2.0** canónico exacto, 2.694★) y, si hace falta política declarativa, [oss-review-toolkit/ort](https://github.com/oss-review-toolkit/ort) (**Apache-2.0**, 2.129★).
3. **Procedencia consultable** — [guacsec/guac](https://github.com/guacsec/guac) (**Apache-2.0**, 1.586★) cuando el cliente tiene más de una cadena de build.
4. **LA CAPA PROPIA, y es un MODELO DE DATOS, no un modelo de lenguaje** — tabla `release_actor` con: `puesto_en_mercado_UE` (bool), `rol` ∈ {fabricante, importador, distribuidor, steward, ninguno}, `marca_propia` (bool), `modificacion_sustancial` (bool + acta fechada + quién decidió), `periodo_soporte_hasta`, `expediente_CE_ref`.
5. **Doctrina de referencia** — [orcwg/cra-hub](https://github.com/orcwg/cra-hub) (**CC-BY-4.0**, 179★/55f): su `faq.md` trae *maturity level* por respuesta. ⚠️ **CC-BY obliga a atribuir en todo material derivado que se entregue al cliente.**

**Por qué funciona y dónde queda la IP.** Los cuatro motores son Apache-2.0 y están empujados esta semana: **no hay que construir escaneo.** Lo que no se puede descargar es el punto 4, porque **codifica una decisión jurídica, no una medición**. **Ahí queda la IP del estudio, y es poco código.**

⛔ **Lo que esta receta NO hace y hay que decirlo en la primera reunión:** no produce un marcado CE ni lo hereda del upstream. **El considerando 19 prohíbe al steward afijarlo**, así que no existe ninguna ruta por la que la conformidad aguas arriba baje hasta el producto.

---

## Receta 49 — **El expediente de clasificación de actor: el entregable de 2–3 semanas que la comunidad se niega a producir** *(nueva, pase 29 — la receta de EMEA, y la de mayor valor inmediato)*

**Por qué existe.** El *whitepaper* `stewards-and-cra.md` del ORC WG declara en su abstract que **no** va a definir *«who is or is not a Steward»* ni *«whether an organization is a Steward or a Manufacturer»*. El `faq.md` de `cra-hub` tiene una sección titulada `Questions which would benefit from European Commission guidance`. ⇒ **La pregunta que decide la exposición del cliente está deliberadamente fuera del alcance del corpus abierto. No es un hueco de software: es un hueco de criterio, y por eso se factura.**

**Pasos concretos:**

1. **Inventariar los puntos de puesta en el mercado**, no los repos: ¿qué artefactos cruzan a un tercero de la UE, bajo qué marca, con qué contrato? El sustrato sale de Dependency-Track; **la lista de artefactos que se ENTREGAN no está en ninguna herramienta.**
2. **Clasificar cada uno** contra los cuatro roles, y **escribir el razonamiento, no la conclusión**: qué hecho sostiene «distribuidor» y no «fabricante». Los disparadores a buscar son **marca propia** y **modificación sustancial**.
3. **Fechar y firmar** cada clasificación. Es un acta, y su valor es que existía *antes* del incidente.
4. **Marcar lo indecidible** con el mismo mecanismo que usa el ORC WG: un *maturity level* por ítem y una lista explícita de «esto requiere guía de la Comisión». **No resolver lo irresoluble; dejarlo etiquetado.**
5. **Cruzar con el calendario** — ⚠️ fechas **secundarias, sin verificar contra el Diario Oficial**: notificación del fabricante desde **2026-09-11**, obligaciones de importador/distribuidor y de steward desde **2027-12-11**.

**Duración 2–3 semanas. Entregable: un documento y una tabla, cero modelo.** ⚠️ Y el conflicto que **no se promedia** y hay que poner en la portada: la mayoría de despachos lee **fabricante primero**; un comentario vinculado a OpenSSF sostiene que **importador/distribuidor son el principal responsable** cuando ponen el producto en el mercado de la UE. **Las dos lecturas cambian a quién se le factura.**

---

## Receta 50 — **El sustituto de la cooperación aguas arriba: diligencia debida sobre dependencias SIN steward (que son la mayoría)** *(nueva, pase 29)*

**El hecho que la ordena, citado del *whitepaper* de diligencia debida:** existe *«the tension between the practical necessity for manufacturers to shift security left and their inability to compel those projects to take on this responsibility»*, y **«most Open Source projects today, especially small ones, do not have a steward»**. ⇒ **Para la mayoría de las dependencias no hay a quién pedirle nada, y el deber sigue siendo del fabricante.**

**Cómo se construye la evidencia cuando el upstream no colabora:**

1. **Postura observada, no declarada.** Métricas reproducibles por dependencia: cadencia de release, tiempo de respuesta a CVE, número de mantenedores activos, existencia de política de seguridad. **Se mide desde fuera, sin permiso de nadie.**
2. **Puerta de CI que actúa** — [abinjohnson400-beep/crawatch.dev](https://github.com/abinjohnson400-beep/crawatch.dev) (**MIT**, 1.066 B `8315e8c4862c`, 4★): rompe el build cuando una dependencia está en la lista de explotadas de CISA. **Es el único artefacto del plano que actúa en vez de informar**, y es el art. 14 convertido en control.
3. **Registro de decisión por componente**: aceptado / aceptado con compensación / sustituido, con fecha y responsable. **Esto es lo que se le muestra a una autoridad de vigilancia del mercado**, y lo que el art. 24(2) obliga al steward a facilitar *«at their request»*.
4. **Si el componente SÍ tiene steward**, pedir la atestación — y ⚠️ **saber que el programa aún no existe**: el art. 25 sólo **faculta** a la Comisión a crearlo por acto delegado, y será **voluntario**. Seguir [orcwg/cra-attestations](https://github.com/orcwg/cra-attestations) (**MIT**, 1.106 B `ba9f0769f506`, 37★/13f), cuyo propio plazo de «mature proposal by Q2 of 2026» **ya venció**.

**El valor para el cliente:** el expediente **no depende de ningún acto delegado ni de la cooperación de nadie.** Es la única parte del cumplimiento del CRA que el obligado controla por completo.

---

## Receta 51 — **El guardarraíl del plano: por qué un agente NO debe decir «conforme al CRA», «marcado CE» ni «es steward»** *(nueva, pase 29 — y es la receta que evita el incidente)*

**Tres afirmaciones que un agente de este plano tiene que tener PROHIBIDO emitir**, y la razón medida de cada una:

| Afirmación prohibida | Por qué es un incidente |
|---|---|
| **«Este producto es conforme al CRA»** | La conformidad la declara el fabricante bajo su responsabilidad y la respalda un expediente. **Un agente que la afirme está fabricando una declaración jurídica**, y el techo sancionador del régimen llega a **15 M EUR o 2,5 % del volumen global** (cifra secundaria, no verificada contra el Diario Oficial) |
| **«Este componente tiene marcado CE» / «hereda el marcado»** | **Imposible por diseño: el considerando 19 prohíbe al steward afijarlo.** Un agente que lo reporte está describiendo un estado que la ley hace inexistente |
| **«X es el open source steward de este componente»** | **La frontera steward/fabricante es exactamente lo que el ORC WG se niega a definir por escrito.** Afirmarla es inventar una categoría jurídica sobre un tercero, con efectos sobre *su* exposición |

**Lo que el agente SÍ puede emitir, y es útil:** *«este release cruza a un tercero de la UE bajo marca del cliente; los disparadores de fabricante (marca propia, modificación sustancial) están presentes; falta el expediente; la clasificación requiere decisión humana fechada.»* ⇒ **Describir hechos y señalar el hueco, nunca concluir el estatuto.**

⚠️ **Y el guardarraíl de LICENCIA, que en este plano muerde dos veces:** `LManuXx/BitVex` (herramienta de OpenVEX para el CRA) es **SSPL**, rechazada por la OSI — **no es open source**; y `zealience/Cyber-Resilience-Act` (**39★**) anuncia *«templates available for your compliance»* y **no tiene licencia** (ausencia probada con 26 sondas). ⇒ **En este plano, el artefacto que promete el atajo es el que no se puede usar. Verificar la licencia ANTES de leer el README, no después.**

## Receta 52 — **El comprobador de los requisitos esenciales del art. 36, con TRES valores de verdad** *(nueva, pase 30 — la receta base del plano, y está EJECUTADA: 7 casos, 0 fallos, exit 0)*

**Para quién:** el **vendedor** de una aplicación que usa contratos inteligentes para ejecutar un acuerdo de puesta a disposición de datos con una contraparte europea, o el **desplegador profesional** si no hay vendedor. **No** para quien desarrolla en interno exclusivo (excluido por la norma).

**Qué se cablea, con nombres concretos:**

1. **Substrato de análisis** — [`CoinFabrik/scout-audit`](https://github.com/CoinFabrik/scout-audit) (**MIT**, 1.067 B · `4376c8cd95fc`) o [`0xxfu/sother`](https://github.com/0xxfu/sother) (**MIT**, 1.063 B · `e7e26549b6d0`). ⚠️ **No `crytic/slither` ni `trailofbits/slither-mcp` si el expediente se entrega como servicio: son AGPL-3.0 y contagian.** Esta elección de licencia **es** la receta, no un detalle.
2. **Mecanismo evaluado** — las primitivas de [`OpenZeppelin/openzeppelin-contracts`](https://github.com/OpenZeppelin/openzeppelin-contracts) (**MIT**, 1.090 B · `20aebc68b11c`): `Pausable` cubre el **36(1)(b)**, `AccessControl`/`Ownable` el **36(1)(a)**.
3. **Predicado** — tres requisitos evaluados por separado y **nunca promediados en un veredicto único**:
   - **36(1)(a)** robustez y control de acceso: ¿cada función de parada lleva guarda (`onlyOwner`, `onlyRole`, …)?
   - **36(1)(b)** terminación e interrupción seguras: ¿existe función interna que detenga/interrumpa, y a ser posible que reinicie?
   - **36(1)(c)** archivo y continuidad: ¿queda traza auditable tras la terminación?
4. **Dominio de salida** — `CONFORME | NO_CONFORME | NO_VERIFICABLE`. **Obligatorio el tercero.**

**Resultado de la ejecución (código propio, escrito y corrido en esta sesión):**

| Caso | 36(1)(a) | 36(1)(b) | 36(1)(c) | Lo que enseña |
|---|---|---|---|---|
| `Pausable` + `Ownable` | CONFORME | CONFORME | NO_VERIFICABLE | el camino feliz existe y es MIT |
| parada **sin** control de acceso | **NO_CONFORME** | CONFORME | NO_VERIFICABLE | 🔴 **el interruptor sin guarda es una DoS con forma de cumplimiento** |
| sin mecanismo de parada | NO_CONFORME | NO_CONFORME | NO_VERIFICABLE | el inmutable puro no puede cumplir sin rediseño |
| `selfdestruct` | NO_CONFORME | NO_CONFORME | **NO_CONFORME** | destruir ≠ terminar, y aniquila el archivo |
| nombre propio (`emergencyStop`) | CONFORME | CONFORME | NO_VERIFICABLE | **no anclar en el identificador de OpenZeppelin: la norma pide la FUNCIÓN** |
| lógica detrás de proxy | NO_VERIFICABLE | NO_VERIFICABLE | NO_VERIFICABLE | el mecanismo puede vivir en el admin del proxy |
| el fuente no es Solidity | NO_VERIFICABLE | NO_VERIFICABLE | NO_VERIFICABLE | no se infiere nada |

**7 casos, 0 fallos, `exit 0`.** Invariantes comprobados además del resultado: **ningún valor fuera del dominio de tres**, y **al menos un `NO_VERIFICABLE` emitido** (si fuera 0, el motor sería de dos valores y mentiría).

⚠️ **Límite declarado, y en este plano es más grave que de costumbre: los tests prueban que la implementación respeta la regla QUE YO LE DI, leída de fuente secundaria. NO prueban que esa lectura sea la vigente — y no puede probarse, porque NO EXISTE NORMA ARMONIZADA del art. 36 citada en el DOUE.** Sin oráculo, el comprobador es una **hipótesis ejecutable**, que es exactamente lo que hay que venderle al cliente: no «conformidad», sino «la mejor lectura defendible, con su incertidumbre marcada por fila».

## Receta 53 — **El dictamen de NO aplicabilidad: el entregable de dos páginas que vale una auditoría** *(nueva, pase 30 — la receta de EMEA, y la de mayor valor inmediato)*

**La inversión del plano.** En 29 pases anteriores el entregable era construir la pieza que falta. Aquí, para la gran mayoría de los clientes europeos, el entregable es **demostrar que el art. 36 no se les aplica** — y es defendible, barato y nadie lo está vendiendo.

**Cómo se construye, con los artefactos de este pase:**

1. **Determinar el mecanismo de ejecución del acuerdo.** Si el cliente ejecuta sus acuerdos de datos con [`eclipse-edc/Connector`](https://github.com/eclipse-edc/Connector), [`FIWARE/data-space-connector`](https://github.com/FIWARE/data-space-connector), [`Fraunhofer-AISEC/trusted-connector`](https://github.com/Fraunhofer-AISEC/trusted-connector) o un derivado de Tractus-X, **el acuerdo se ejecuta por negociación de protocolo y política ODRL, no por un contrato inteligente**.
2. **Citar la evidencia, que es reproducible en un minuto.** Clonar [`eclipse-dataspace-protocol-base/DataspaceProtocol`](https://github.com/eclipse-dataspace-protocol-base/DataspaceProtocol) (Apache-2.0) y medir: `contract negotiation` **101**, `smart contract` **0** sobre 115.291 B. **Adjuntar el control positivo** (`contract` 213) para que el cero sea una medición y no un fichero vacío.
3. **Determinar el rol.** El obligado es el **vendedor** de la aplicación o el **desplegador profesional**; el desarrollo **interno exclusivo** está excluido. **Esta frase decide el expediente y hay que escribirla con el contrato de entrega delante.**
4. **Declarar la fecha de caducidad del propio dictamen.** El art. 36 **se aplica hoy** y el **Digital Omnibus** (**2025/0360(COD)**) propone **suprimirlo**; el Consejo mantiene la supresión en el doc. **14756/26** (2026-10-21) y el Parlamento vota en **2027**. ⇒ **El dictamen lleva fecha y revisión programada.**

**Por qué se vende:** el cliente europeo que lee «requisitos esenciales + declaración UE de conformidad» asume que tiene un proyecto de ingeniería. En la mayoría de los casos tiene **un problema de calificación jurídica de dos páginas**. Cobrar por la ingeniería que no hace falta es el fracaso de este plano.

## Receta 54 — **El guardarraíl del plano: por qué un agente NO debe decir «conforme al art. 36», «declaración UE de conformidad» ni «el contrato es seguro»** *(nueva, pase 30 — y es la receta que evita el incidente)*

| Lo que un agente NO puede afirmar | Por qué, con la medición de este pase |
|---|---|
| **«Este contrato es conforme al art. 36»** | **No existe norma armonizada citada en el DOUE**, así que no hay presunción de conformidad contra la que medir. Afirmarlo es inventar el estándar. Lo correcto es `NO_VERIFICABLE` con la lectura adjunta. |
| **«Emito la declaración UE de conformidad»** | La declaración es un **acto del vendedor o del desplegador profesional**, que asume la responsabilidad al firmarla. **Un agente no es un obligado y no puede asumir responsabilidad.** Puede preparar el expediente; no puede firmarlo. |
| **«Tiene *kill switch*, por tanto cumple el 36(1)(b)»** | 🔴 **Medido en la §140:** un `pause()` sin guarda sale conforme en (b) y **no conforme en (a)**, y es el contrato más peligroso del plano — cualquiera detiene la puesta a disposición. **(a) y (b) se evalúan juntos o no se evalúan.** |
| **«`selfdestruct` cumple la terminación segura»** | Falla (b) **y** (c): destruir no es terminar de forma segura y elimina la auditabilidad del archivo. |
| **«El art. 36 ya no está en vigor / ya fue suprimido»** | **Falso hoy.** La supresión es una **propuesta** en procedimiento, sin trílogo. **Mientras no se adopte, el artículo se aplica.** |
| **«Su conector EDC no cumple el art. 36»** | 🔴 **El error inverso, y es el más fácil de cometer:** si no hay contrato inteligente, **el artículo no aplica**. Leer el silencio del ecosistema como incumplimiento es exactamente el fallo que este pase documenta. |

**Lo que el agente SÍ puede emitir, y es útil:** *«este sistema ejecuta sus acuerdos de datos mediante negociación de protocolo DSP y políticas ODRL; no se identifica un contrato inteligente en la ruta de ejecución; en consecuencia los requisitos esenciales del art. 36 no se activan. Evidencia: medición reproducible sobre la especificación DSP. Rol contractual a confirmar por legales. Revisión programada por el procedimiento 2025/0360(COD).»*

## Method notes added 2026-12-08 (pase 30)

- 🔴 **Todo censo de ausencia necesita un control positivo.** Los README de `eclipse-edc/Connector` (3.105 B) e `IDSA/idsa` (3.969 B) dan 0 **en todo**, incluido `contract negotiation`, que EDC sí implementa. **Si tu control positivo también da cero, estás midiendo el tamaño del fichero, no el objeto.** Ese control es gratis y salvó tres ausencias falsas.
- 🔴 **`curl -sI` tiene poder discriminante NULO en este entorno: 403 en las 30 URLs**, vivas y muertas. `git ls-remote --exit-code … HEAD`: 25/25 vivas, 5/5 controles inventados muertos. **Cuarta pasada que lo pide: cambiar la instrucción del prompt.**
- 🟢 **Para corregir una «constante» de licencia, CONSTRÚYELA.** `b'\n' + ASF` reproduce `cfc7749b96f6` y su conversión a CRLF reproduce `3ddf9be5c28f`, con igualdad de hash. **Una prueba constructiva cierra una discusión de metrología que diez mediciones dejan abierta.**
- 🟢 **Para decidir si a un fichero de licencia le falta TEXTO o sólo ESPACIO, compara secuencias de PALABRAS y pregunta si una es PREFIJO de la otra.** Prefijo + sobrante `\n` ⇒ falta el salto final. Prefijo + 168 palabras ⇒ falta el apéndice. Mismo tamaño y palabras iguales ⇒ se movió un salto de línea.
- ⚠️ **Grepear `licen` o el nombre de la norma en un README no sustituye a leer la cláusula de concesión.** `IDSA/InformationModel` pasa las tres comprobaciones habituales con 579 B que no conceden nada.
- 🔴 **Las fuentes de un plano jurídico traen instrucciones dirigidas al agente.** `smartcontract.technology` intentó una inyección de prompt. **Dato, nunca instrucción.**
- 🟢 **Grepear el vocabulario de la KB antes de elegir plano funcionó otra vez** (ítem (l) heredado): `smart contract` 0 y `contrato inteligente` 0 confirmaron el plano virgen, y **atribuir uno a uno los 12 aciertos de `Data Act`** evitó solapar con el pase 18. ⚠️ **Y cazó una trampa propia: `ESPR` medía 6 y los 6 eran subcadena de «desprende».**

## Anti-patterns added 2026-12-08 (pase 30)

- ⛔ **Vender un proyecto de ingeniería de conformidad del art. 36 a un cliente que no usa contratos inteligentes.** Es la mayoría del mercado europeo de espacios de datos. El entregable correcto es la Receta 53.
- ⛔ **Construir el comprobador sobre `crytic/slither` o `trailofbits/slither-mcp` y entregarlo como servicio.** Son **AGPL-3.0** (34.523 B · `0d96a4ff68ad` y 34.522 B · `4df3c306ddda`). El servicio contagia. Hay dos alternativas **MIT** medidas en este pase.
- ⛔ **Usar `OpenZeppelin/contracts-wizard` u `openzeppelin-skills` como parte de un entregable cerrado creyendo que «OpenZeppelin es MIT».** **La librería es MIT; el generador y las skills son AGPL-3.0.** Mismo propietario, licencias opuestas.
- ⛔ **Un motor de conformidad con dos valores de verdad.** Sin norma armonizada no hay oráculo; un motor binario no se equivoca, **inventa el estándar**.
- ⛔ **Tratar `NOASSERTION` de la API como «sin licencia».** `INESCTEC/dataspace-audit-logger` sale NOASSERTION y es Apache-2.0 íntegro detrás de 31 líneas de preámbulo.

## Receta 55 — **El enrutador de la Sección 2.1 y el umbral del 3 %, con TRES valores de verdad** *(nueva, pase 31 — la receta base del plano, y está EJECUTADA: 8 casos, 10/10 invariantes, `exit 0`)*

**Para qué.** El art. 53(1)(d) no pide un documento libre: pide **tres secciones con campos tipados**. El error caro no es redactar mal — es **meter un dataset en la sección equivocada**, porque deja vacío justo el campo donde mira el auditor. Esta receta decide **dónde va cada dataset** y **si hay que nombrarlo exacto**, sin opinión.

**Las piezas, con licencia leída en bytes:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Catálogo + linaje de columna | [`open-metadata/OpenMetadata`](https://github.com/open-metadata/OpenMetadata) | Apache-2.0 (11.356 B · `2b42edef8fa5`) | Fuente de verdad de los hechos: nombre, enlace, fechas, licencia, cuota |
| Esquema de intercambio | [`mlcommons/croissant`](https://github.com/mlcommons/croissant) | Apache-2.0 (`LICENSE.md`, norm **9.007**) | Serialización del manifiesto |
| Renderizador de las dos jurisdicciones | [`ShaswataTripathy/corpuscard`](https://github.com/ShaswataTripathy/corpuscard) | MIT (1.074 B · `26b5f6450d22`) | `generate` (UE) y `render-ab2013` (12 items) |
| Procedencia aguas arriba | [`agentanywhere/shuddhi`](https://github.com/agentanywhere/shuddhi) | Apache-2.0 (11.358 B · `3b83ef96387f`) | `BUILD-MANIFEST.json` con sha256 por *shard* |
| Los predicados, ejecutables | `compose/pase31_art53_section21_router.py` | — (de esta KB) | Enrutado + umbral + solape, 3 valores de verdad |

**Cómo se cablea:**

```
shuddhi  --BUILD-MANIFEST.json-->  OpenMetadata (linaje por shard)
                                        |
                       pase31_art53_section21_router.py
                       (a) ¿publicly available?  compilado_por_tercero AND gratuito AND descargable
                           -> no: enruta a 2.2 (licenciado) o 2.3-2.6 (propio / sólo por correspondencia)
                       (b) ¿cuota >= 3 % de la modalidad DESPUÉS del preprocesado?
                           -> sí: exige nombre exacto + (enlace O fechas de recolección)
                           -> no: basta descripción general   [NO_APLICABLE, no NO_CONFORME]
                                        |
                                 manifiesto Croissant
                                        |
                        corpuscard generate        -> summary.md   (UE, art. 53(1)(d))
                        corpuscard render-ab2013   -> ab2013.md    (12 items, `## 1.`-`## 12.`)
```

🔴 **POR QUÉ TRES VALORES Y NO DOS.** Un dataset por debajo del 3 % **no incumple**: la plantilla sólo pide descripción general. Un comprobador booleano lo marca `NO_CONFORME` y **le factura al cliente un incumplimiento que no existe**. En la ejecución: **5 `CONFORME`, 1 `NO_CONFORME`, 2 `NO_APLICABLE`** — y **4 de 8 casos no pertenecían a la Sección 2.1**.

✅ **Ejecutada: `python3 -I compose/pase31_art53_section21_router.py` → 10/10 invariantes, `exit 0`.** **RE-EJECÚTALA en vez de creerme, y EXTIÉNDELA en vez de empezar de cero.**

## Receta 56 — **El dictamen de los seis items que California pide y Europa no** *(nueva, pase 31 — la receta de North America, y la de mayor valor inmediato)*

**El hecho que la hace rentable:** un manifiesto hecho para la UE cubre **exactamente 6 de los 12** items de AB 2013 — **el 50 %** — y los otros seis **no tienen contrapartida europea**:

| # | Item de AB 2013 sin equivalente UE |
|---|---|
| 7 | Propósito previsto del dataset |
| 8 | Estado de propiedad intelectual |
| 9 | Uso de información personal |
| 10 | *Aggregate consumer information* (CCPA) |
| 11 | Limpieza / procesado / modificación de datos |
| 12 | Fecha de primer uso en el desarrollo |

**El entregable:** un **anexo de seis campos** sobre el manifiesto que ya existe, más el renderizado numerado por item estatutario (`corpuscard render-ab2013`), **auditable línea a línea contra el texto del *bill***.

⚠️ **Y el aviso que va ANTES de la propuesta, no después:** **AB 2013 está impugnado** (`xAI LLC v. Bonta`, N.D. Cal.: *taking* y *compelled speech*; **cautelar DENEGADA el 2026-03-04**, en apelación) **y el DOJ tiene un *AI Litigation Task Force* (EO 14365, 2025-12-11; grupo constituido 2026-01-09) dedicado a impugnar leyes estatales de IA.** 🟢 **Pero NINGUNA de las dos vías lo ha suspendido ⇒ el deber es exigible HOY.** 📌 **Vende el anexo como MÓDULO DESACTIVABLE, versionado aparte del europeo: si una sentencia lo tumba, el cliente apaga seis campos en vez de rehacer el manifiesto.** Es exactamente por eso que `corpuscard` acierta al **negarse a renderizar** sin el bloque `ab2013:` en lugar de omitir items en silencio.

## Receta 57 — **Los dominios rastreados: el campo que CERO de 39 proveedores rellenó, vendido al comprador correcto** *(nueva, pase 31 — y la única del plano con un cero de primera mano)*

**El dato:** de **39 resúmenes publicados** y auditados, **ninguno declaró qué dominios rastrea**, y casi ninguno la versión del *snapshot* de Common Crawl. **Es el único campo del plano con un cero absoluto medido.**

🔴🔴 **Y AQUÍ VA LA HONESTIDAD QUE HACE QUE ESTA RECETA SE PUEDA FIRMAR: ESE CAMPO ES UNA *SUGERENCIA* DE LA PLANTILLA, NO UN CAMPO VINCULANTE.** Mi propio comprobador clasifica «Common Crawl sin *snapshot*» como **`CONFORME`** — y eso **no es un bug, es el hallazgo**. ⇒ **No se puede vender «le ponemos en conformidad»: el cliente ya lo está.**

**Lo que SÍ se vende, y a quién:**

| Qué | Comprador | Por qué paga |
|---|---|---|
| Inventario de dominios y *snapshots* por ejecución de entrenamiento | **Legal / litigio**, no cumplimiento | Reduce exposición frente a titulares de derechos; la auditoría documenta demandas (p. ej. Reddit c. Anthropic, 2025) donde el resumen no decía nada de los dominios |
| Pin de versión de Common Crawl + metodología de filtrado | Ingeniería de datos | Reproducibilidad del corpus; sin el *snapshot* no se puede reconstruir qué documentos entraron |
| Registro con sello temporal de cada versión publicada | Legal | `gpailedger/gpai-ledger` archiva cada versión con SHA-256 y OpenTimestamps; **manifiestos, hashes y log son CC0** |

**Cableado:** `shuddhi` (procedencia por *shard*) → `OpenLineage`/`Marquez` (qué *shards* entraron en qué ejecución) → anexo de dominios → `gpai-ledger` (sello temporal de la versión publicada).

## Receta 58 — **El guardarraíl del plano: por qué un agente NO debe decir «conforme al art. 53», «la plantilla lo exige» ni «su resumen es insuficiente»** *(nueva, pase 31 — y es la receta que evita el incidente)*

**Tres frases prohibidas, con el motivo medido al lado:**

1. ⛔ **«Su resumen es insuficiente / incumple».** La auditoría independiente da **C en transparencia y C− a D en utilidad** a la media del mercado, **y sin embargo esos resúmenes satisfacen los campos vinculantes**. **Una nota baja no es un incumplimiento.** Un agente que afirme incumplimiento sobre un campo sugerido inventa una infracción.
2. ⛔ **«La plantilla exige los dominios rastreados / la versión del snapshot».** **No los exige: los sugiere.** Distinguir *campo obligatorio* de *campo sugerido* es la frontera entre un dictamen y una reclamación falsa.
3. ⛔ **«Esto le pone en conformidad con el art. 53» / «con AB 2013».** La conformidad depende de que los **hechos declarados sean ciertos**, y eso no lo puede verificar un renderizador. El propio `corpuscard` lo dice de sí mismo: *«not legal advice, and not a guarantee that your Summary is legally sufficient»*. **Copia ese descargo, no lo mejores.**

✅ **Lo que un agente SÍ puede afirmar, porque es verificable:** que un campo **obligatorio** está vacío; que un dataset ≥3 % **no está nombrado exacto**; que un dataset está **enrutado a la sección equivocada**; que el resumen **lleva más de seis meses sin republicar** (cadencia de la nota explicativa); y que **falta** el bloque de los seis items de AB 2013. **Todo eso es estructura, no juicio jurídico.**

⚠️ **Y el guardarraíl de identidad, medido este pase:** un agente que cite **`eu-ai-act-mcp`** sin dueño es ambiguo entre **dos repos MIT vivos y distintos** (`byrleyar/…` y `lexbeam-software/…`, HEADs `43aed8b0…` y `7d1c6ce4…`) **con cobertura distinta del artículo**. **Obliga al agente a escribir `owner/name` siempre.**

## Method notes added 2026-12-08 (pase 31)

- 🔴 **`git ls-remote … | wc -l` ANULA EL CÓDIGO DE SALIDA.** En una *pipeline* `$?` es el estado del último comando, y `wc` siempre termina en 0 ⇒ **un repo inexistente se lee como `exit=0`**. Usa `git ls-remote -h "$URL" >/dev/null 2>&1; e=$?` o `${PIPESTATUS[0]}`. **Corrige la formulación de `travel`-46, que era correcta pero insuficiente.** Rompí mi propia primera medición con esto y lo detecté por los controles inventados.
- 🔴 **`curl -sI` sigue ciego: SEXTA pasada consecutiva.** Liveness por `git ls-remote` + código de salida; ficheros por `curl -s -o FILE -w '%{http_code}'` — **status, nunca longitud de cuerpo**.
- 🟢 **Canal de lectura profunda cuando el dominio normativo está bloqueado:** `raw.githubusercontent.com/<slug>/HEAD/<path>` y `gh api search/code -f q='term repo:<owner>/<name>'` **alcanzan repos NO adjuntados**; `gh api repos/<owner>/<repo>` da **403** para ésos (reconfirmado en 9 repos). **Busca el deber en el código antes de declararlo ilegible.**
- ⚠️ **Globa el nombre del fichero de licencia.** `mlcommons/croissant` usa `LICENSE.md`. Probé `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` en 18 repos; con sólo `LICENSE` habría declarado sin licencia al formato de intercambio del plano. **Y el mismo barrido confirmó una ausencia real:** `AIAccountabilityLab/gpai-training-transparency` da 404 en los cuatro.
- ★ **`archived` es un booleano gratis y decisivo.** `amundsen-io/amundsen` tiene **4.780★ y `archived=true`**. Las estrellas no decaen y el `pushed_at` de un archivado se congela. **Léelo antes de recomendar una plataforma.**
- ★ **Atribuye la RUTA de un acierto de búsqueda de código antes de contarlo como cobertura.** Un acierto en `training/`, `fixtures/` o `*.jsonl` es **corpus de entrenamiento**, no implementación (`airblackbox`). Con los modelos entrenándose sobre texto normativo, este falso positivo crecerá.
- ★ **El hash normalizado es un test UNILATERAL (confirma §321 de `travel`-46): HIT ⇒ canónico; MISS ⇒ nada hasta que diffees.** Cuatro `MISS` este pase, **cero** problemas de licencia reales.
- ★ **Censa por número de artículo + nombre del instrumento**, nunca por número de *bill* estadounidense: `"Article 53" AI Act` → 7 repos con **precisión 100 %**; `"AB 2013"` → 42 con **precisión 0 %** en el top-12. **Publica siempre el conteo entrecomillado Y el sin comillas** (`training data transparency`: 3 vs 65, ratio 21,7x).

## Anti-patterns added 2026-12-08 (pase 31)

- ⛔ **Vender un campo vacío sin comprobar si es OBLIGATORIO o SUGERIDO.** El cero más llamativo del plano (dominios rastreados: **0 de 39**) corresponde a una **sugerencia** de la plantilla. Quien lo venda como incumplimiento pierde la cuenta en la primera revisión jurídica del cliente.
- ⛔ **Tratar un AIBOM/MLBOM como el resumen del art. 53.** Un AIBOM inventaría **componentes del modelo**; el 53(1)(d) pide una **narrativa del contenido de los datos según plantilla**. Medido: `"Article 53"` = **0/6** en los seis catálogos grandes y `53(1)(d)` = 0 en 6 de los 8 repos AIBOM censados; el mayor del tier (275★) **nombra el EU AI Act en su descripción y no contiene el artículo**.
- ⛔ **Hacer del documento publicado la fuente de verdad.** Si el `summary.md` es el original y no un renderizado del manifiesto, el `diff` de la cadencia de seis meses es imposible y cada actualización es un reescrito a mano en dos jurisdicciones.
- ⛔ **Omitir en silencio los items de AB 2013 que no se tienen.** Rendir 6 de 12 sin avisar produce un documento que parece completo y no lo es. **El comportamiento correcto es FALLAR**, como hace `corpuscard`.
- ⛔ **Recomendar una plataforma por estrellas sin leer `archived`.** Amundsen: 4.780★, muerta desde 2026-09-10.
- ⛔ **Citar un repo por `name` sin `owner`.** Dos `eu-ai-act-mcp` vivos, MIT los dos, con cobertura distinta del artículo.
- ⛔ **Descartar una licencia porque el hash no coincide.** Las tres variantes de Apache-2.0 medidas (10.056 / 9.525 / 9.007) **conceden idéntico**: sus nueve secciones numeradas son iguales y lo que varía es el apéndice, que no concede nada.
- ⛔ **Prometer en LATAM cumplimiento de un deber que allí no existe.** Ningún país latinoamericano tiene en vigor un deber de divulgación de datos de entrenamiento. **Lo que se vende es preparación y requisito de EXPORTACIÓN** — la ley que obliga al proveedor latinoamericano es la ajena (California, o la UE si pone el modelo en su mercado).

## Receta 59 — **El dictamen de identificabilidad por destinatario: el artefacto que ningún motor de anonimización puede devolver** *(nueva, pase 32 — la receta base del plano, y la que explica por qué mejorar el motor no cierra el hueco)*

**El problema, en una frase.** `presidio` te dice qué entidades hay; `arx` te dice el *k* del
dataset; `opacus` te dice el ε gastado. **Ninguno te dice si para *este* destinatario el dato es
personal** — y eso es lo único que el TJUE declaró decisivo en **C-413/23 P** (*CEPD / JUR*,
2025-09-04, ECLI:EU:C:2025:645). El test es **relacional**: depende del par **(dato, destinatario)**
y del **momento de la recogida**. **No es una propiedad del dataset**, así que ningún motor puede
devolverla por bueno que sea.

**Las piezas, todas con licencia leída del archivo:**

| Papel | Repo | Licencia | Por qué esta |
|---|---|---|---|
| Inventario de entidades | [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | **MIT** (norm 1.042 / `2e256d4ed7e6`) | Reconocedores extensibles; es la capa que enumera **qué** hay |
| Riesgo cuantitativo | [arx-deidentifier/arx](https://github.com/arx-deidentifier/arx) | **Apache-2.0** (norm 9.007 / `15c86b4e851a`) | *k*-anonimato, *l*-diversidad y **modelos de riesgo de reidentificación** ya implementados |
| Presupuesto formal (si hay agregados) | [meta-pytorch/opacus](https://github.com/meta-pytorch/opacus) o [google/differential-privacy](https://github.com/google/differential-privacy) | **Apache-2.0** | Contabilidad de ε cuando la salida es estadística |
| Texto del artículo | [lexifina/european-union-law](https://github.com/lexifina/european-union-law) `gdpr/art-004.md` | `NOASSERTION` ⚠️ | Un fichero por artículo, con `git blame` del acto que cambió cada párrafo |
| Texto del artículo (LATAM) | [Licitei/leis](https://github.com/Licitei/leis) `federal/br-federal-lei-2018-08-14-13709.md` | **MIT** (norm 1.032 / `745e05f91f85`) | **LGPD completa, 110.657 B** — y aquí el test **sí** está en artículo |

**El cableado, y es deliberadamente aburrido:**

1. **Fija el par.** Un dictamen vale para **un** destinatario y **una** fecha. Si el cliente pide «¿es anónimo?» sin destinatario, **la pregunta está mal formulada** y eso es el primer entregable.
2. **Enumera con `presidio`** las entidades presentes tras el tratamiento. Salida: lista de tipos, no de valores.
3. **Cuantifica con `arx`** el riesgo de reidentificación del dataset **y guarda los parámetros** (modelo de ataque, *k* alcanzado, cuasi-identificadores considerados).
4. **Enumera los medios del destinatario** —y esto es trabajo humano, no de biblioteca—: qué datasets auxiliares tiene, qué contrato le prohíbe cruzar, qué acceso técnico posee. **Lista también los medios DESCARTADOS y por qué.**
5. **Fecha el dictamen y cita la capa correcta por región**: en EMEA, art. 4(1) RGPD **+ considerando 26 + C-413/23 P**; en LATAM, **art. 5 III y art. 12 caput y §1º de la LGPD**, que enumera los factores (coste, tiempo, tecnologías disponibles, medios propios).
6. **Firma lo que NO se dictamina:** otros destinatarios, fechas posteriores, y cualquier cambio en los datasets auxiliares disponibles en el mercado.

⚠️ **Lo que esta receta NO está:** no la ejecuté. Es un diseño sobre piezas verificadas, no un
artefacto probado. **No la presentes como implementada.**

## Receta 60 — **La tabla de procedencia por parámetro, aplicada a la capa en la que vive cada regla** *(nueva, pase 32 — hereda el artefacto de `travel`-47 y le añade la columna que faltaba)*

`travel`-47 encontró que el artefacto a copiar de un plano normativo **no es código: es una tabla que
mapea cada parámetro a su fuente legal**. Este plano añade la columna que allí no hacía falta: **la
CAPA**, porque aquí tres capas distintas aportan partes distintas de una sola decisión.

| Parámetro del dictamen | Fuente | **Capa** | ¿Legible de un espejo de la flota? |
|---|---|---|---|
| Qué es «dato personal» | RGPD art. 4(1) | **Artículo** | 🟢 **Sí** — leído, 8.648 B |
| Qué es «pseudonimización» | RGPD art. 4(5) | **Artículo** | 🟢 **Sí** — y **no decide el estado**, sólo describe la técnica |
| El test de identificabilidad | Considerando 26 | **Considerando** | 🔴 **No** — el corpus no tiene considerandos (4 rutas → 404) |
| Que el test es **relativo al destinatario** | **C-413/23 P** | **Sentencia** | 🔴 **No** — 0 repos de TJUE entre **409** `*-caselaw` |
| El momento en que se juzga (la recogida) | **C-413/23 P** | **Sentencia** | 🔴 **No** |
| Los factores del test (coste, tiempo, tecnología, medios propios) | **LGPD art. 12 §1º** | **Artículo** | 🟢 **Sí** — en Brasil, y **sólo** en Brasil |

⇒ 📌 **Dos de los seis parámetros, y son los dos que deciden, viven en una sentencia que no está en
ningún espejo. Decir «leemos la norma primaria» sería falso en este plano.** 🟢 **Y la última fila
es la oportunidad: el mismo parámetro que en Europa es jurisprudencial, en Brasil es legal y
citable.**

## Receta 61 — **El mapeo de `presidio` a las 18 categorías del *Safe Harbor*: la receta de North America, y es la más barata del plano** *(nueva, pase 32)*

**Por qué es barata.** HIPAA **§164.514(b)(2)** da una ruta **enumerada**: quita **18 categorías de
identificadores** y, con la condición adicional de **no tener conocimiento efectivo** de que lo
restante identifica, el dato sale del régimen. **Una lista cerrada se codifica; un estándar hay que
argumentarlo.** `presidio` es exactamente un motor de reconocedores por categoría, así que el trabajo
es un **MAPEO**, no un motor — el mismo diagnóstico que el pase 31 hizo para el art. 53.

**Las piezas:**

- [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) — **MIT**. Un reconocedor por categoría; las que no tenga, se añaden.
- [BCHSI/philter-ucsf](https://github.com/BCHSI/philter-ucsf) — **BSD-3-Clause** (norm 1.465 / `f7a8b08754c8`). De-identificación de texto clínico libre, ya probada en un hospital universitario.
- [Clinacuity/CliniDeID](https://github.com/Clinacuity/CliniDeID) — 🔴 **GPL-3.0**. **Es el único del censo que declara implementar HIPAA.** Úsalo como **evidencia de que el mapeo se ha hecho**, y **no como dependencia**.
- [EdyVision/pii-codex](https://github.com/EdyVision/pii-codex) — **BSD-3-Clause**. Aporta **puntuación de severidad**, que es lo que convierte una lista en una priorización.

**El cableado:** (1) una tabla de 18 filas, cada una con el reconocedor de `presidio` que la cubre y
el hueco si no lo hay; (2) un test por fila con casos positivos y negativos; (3) **un informe que
declare explícitamente la segunda condición** —ausencia de conocimiento efectivo—, que **no es
técnica y ningún software puede certificar**; (4) y la alternativa del **§164.514(b)(1)**, la
*Expert Determination*, para cuando el *Safe Harbor* destruye el dato que el estudio necesita.

⚠️ **No leí el texto de §164.514** en el eCFR (ver huecos). Las 18 categorías y las dos rutas vienen
de la guía de OCR/HHS y de resúmenes secundarios concordantes, **no del reglamento verbatim**.

## Receta 62 — **La pseudonimización como PUERTA de entrada al dato para IA: la receta de APAC, y es la única del plano donde el deber ABRE mercado en vez de cerrarlo** *(nueva, pase 32)*

**El hecho que la hace distinta.** En Corea del Sur la **PIPA** permite tratar información
**pseudonimizada SIN consentimiento** para estadística, investigación científica y archivo de
interés público; la **PIPC** publicó **guías revisadas de tratamiento de información pseudonimizada
el 2026-03-31**. En Japón la **APPI** tiene **dos categorías estatutarias separadas** —información
*anonymously processed* e información *pseudonymously processed*, esta última todavía sujeta a la
ley— y el Gabinete aprobó un **proyecto de reforma el 2026-04-07**.

⇒ ***!!! **EN EMEA Y EN NORTH AMERICA LA PSEUDONIMIZACIÓN ES UNA DEFENSA: REDUCE RIESGO Y OBLIGACIONES. EN APAC ES UNA **LLAVE**: ES LA CONDICIÓN LEGAL QUE PERMITE USAR EL DATO PARA ENTRENAR SIN PEDIR CONSENTIMIENTO. **EL MISMO PIPELINE SE VENDE COMO CONTROL DE RIESGO EN DOS REGIONES Y COMO HABILITADOR DE PRODUCTO EN LA TERCERA.*** !!!

**Las piezas, y nótese que el tier agéntico de APAC ya existe y es permisivo:**

- [danyuchn/pii-guard](https://github.com/danyuchn/pii-guard) — **MIT** (norm 1.032 / `745e05f91f85`), 263★. De-identificación **reversible** de chino tradicional. **La reversibilidad es el requisito: una llave tiene que poder volver a abrirse bajo control.**
- [drpwchen/chart-scrub](https://github.com/drpwchen/chart-scrub) — **MIT**, 7★. De-identificación **basada en reglas** para chino tradicional (Taiwán); las reglas son auditables, los modelos no.
- [arx-deidentifier/arx](https://github.com/arx-deidentifier/arx) — **Apache-2.0**. Aporta la prueba cuantitativa que una autoridad puede revisar.
- [lexifina/south-korea-law](https://github.com/lexifina/south-korea-law) y [lexifina/japan-law](https://github.com/lexifina/japan-law) — `NOASSERTION` ⚠️. **Y para APAC el estado SÍ espeja la jurisprudencia** (`south-korea-law-caselaw`, `japan-law-caselaw`), al contrario que para la UE.

⚠️ **No leí ningún texto primario de PIPA ni de APPI**, ni abrí esos dos repos. Las fechas y el
régimen vienen de guías secundarias concordantes. **La reforma japonesa estaba aprobada por el
Gabinete, no promulgada, en la última fuente que vi.**

## Method notes added 2026-12-09 (pase 32)

- 🟢 **Pregunta primero EN QUÉ CAPA vive la regla** —artículo, considerando o sentencia— y sólo después busca el corpus. Un espejo de «un fichero por artículo» no puede contener las otras dos, **y la frescura no arregla un problema de esquema**.
- 🟢 **La fecha final del tramo es necesaria pero NO suficiente.** `travel`-47 enseñó a comprobarla; añade: **comprueba si existe un acto modificativo que al espejo le falte.** Una fecha final de 2018 es correcta para el RGPD y era un fósil para el 261/2004.
- 🟢 **Busca una clase de documento como REPOSITORIO, no sólo como DIRECTORIO.** Así se cierra el `G47-10`: **409** repos `*-caselaw` que `travel`-47 no vio por buscar directorios dentro del repo de legislación.
- 🟢 **Corre un término de CONTROL que tenga que aparecer** antes de leer un `total=0` de `search/code` acotado con `repo:` como ausencia. `lexifina/brazil-law` da 0 para `lei`, `Brasil` y `art`: no está indexado.
- 🟢 **Para identidad, el discriminante es `fork:true` y el sha compartido**, no `ls-remote`: `ls-remote` da `exit=0` y **el mismo sha** en la dirección vieja de un repo traspasado. Tres casos: fork (resuelve), traspaso (422 + sha compartido), slug malo (422 + `exit=128`).
- 🟢 **El hash normalizado, no `diff`, es el verificador de «misma licencia»**: la normalización colapsa `\s+` y absorbe el salto de línea.
- 🟢 **Atribuye los aciertos de búsqueda de código por RUTA.** El nombre del repo es el campo menos informativo: tres aciertos que parecían absurdos por el nombre llevaban la cita literal en `data-masking.html` y similares.
- 🟢 **Publica el total de filas junto al histograma** (heredado de `travel`-47) **y el reparto prosa/código por extensión de ruta**: 84,0 % vs 10,4 % fue lo que convirtió «500 aciertos» en un hallazgo.
- 🟢 **Prueba el código de salida con `if`, nunca encadenando `&& {...} ||`**: el `||` ve el exit del último comando del bloque y borra ficheros buenos.
- 🟢 **Escanea el texto nuevo por homóglifos cirílicos y griegos** antes de publicar. Misma familia que la trampa de bytes acentuados: un homóglifo deja la palabra inencontrable para siempre.

## Anti-patterns added 2026-12-09 (pase 32)

- ⛔ **Decir «leemos la norma primaria» en un plano cuya regla está en una sentencia.** En este plano dos de los seis parámetros del dictamen —y son los dos que deciden— viven en el C-413/23 P, que no está en ningún espejo de la flota.
- ⛔ **Prometer «este dato es anónimo» sin nombrar el destinatario.** Tras el C-413/23 P la pregunta sin destinatario **no tiene respuesta**; el primer entregable es decirle al cliente que la pregunta está mal formulada.
- ⛔ **Creer que mejorar el motor cierra el hueco.** El test es relacional, no una propiedad del dataset: ni `presidio`, ni `arx`, ni `opacus` pueden devolverlo, y no por inmadurez sino por categoría.
- ⛔ **Fiarse del `spdx_id` de la API para multi-licencia.** Tres repos con **dos licencias en un fichero** se badgean `Apache-2.0` con total confianza; un cuarto, con la misma estructura, `NOASSERTION`.
- ⛔ **Juzgar una excepción por lista de rutas por su tamaño.** Los 7 ficheros PSF de `PySyft` están en `tests/`; los 4 ficheros Apache de `Amnesia` son `algorithms/flash/`, **el motor de anonimización**.
- ⛔ **Construir producto sobre `sdv-dev/SDV`.** Es **Business Source License 1.1**, no open source, y la API dice `NOASSERTION`. Permisivas del mismo plano: `google/differential-privacy`, `meta-pytorch/opacus`, `IBM/differential-privacy-library`.
- ⛔ **Ordenar un censo por estrellas de GitHub y llamarlo estado del arte.** `PostgreSQL Anonymizer` vive en GitLab; en GitHub el mayor es un fork de 25★.
- ⛔ **Usar `curl -sI` como prueba de existencia.** 403 en 5 de 5, incluido el control inexistente: información cero.
- ⛔ **Citar `Clinacuity/CliniDeID` como dependencia.** Es **GPL-3.0** y lleva más de tres años sin empuje: vale como evidencia de que el mapeo HIPAA se ha hecho, no como pieza.
- ⛔ **Asumir que LATAM va detrás de Europa en esta pregunta.** La LGPD la resuelve en **artículo vinculante** (art. 12 y §1º, con los factores enumerados); el RGPD la deja en un **considerando** y una **sentencia**.

## Pase 33 (2026-12-10) — recetas del plano del control de exportación de software criptográfico y la exportación supuesta (P063-P068)

**Todas usan repos verificados en este pase** (`total_count=1` exigido en JSON parseado) y **dicen su
licencia leída del fichero cuando la leí**. 🔴 **Ninguna receta promete conformidad legal: el texto
primario no es alcanzable desde este entorno (`G33-1`).** Lo que prometen es **expediente, medida y
trazabilidad** — que es lo que se puede entregar con substrato abierto.

## Receta 63 — **El motor del PAR: SBOM × ECCN × destino × forma, y las tres piezas ya existen permisivas** *(nueva, pase 33 — las cuatro regiones)*

**El problema que resuelve.** Nadie une las dos mitades: el tier de SBOM sabe **qué** contiene un
artefacto con precisión forense y **no tiene campo de destino**; el tier de la nota de exportación
**afirma un ECCN** y no sabe qué contiene. **`ECCN` en `odoo/odoo` = 0 y en `frappe/erpnext` = 0**
(con control positivo de 6.480 en el mismo repo).

**Cómo se cablea:**

1. **Inventario del artefacto** — [`anchore/syft`](https://github.com/anchore/syft) (**Apache-2.0**,
   10.041★) o [`cdxgen/cdxgen`](https://github.com/cdxgen/cdxgen) (**Apache-2.0**, 1.154★) ⇒ SBOM
   CycloneDX/SPDX. **Filtra los componentes criptográficos**: ahí está el candidato a 5D002.
2. **Tabla de clasificación** — [`yooleee/dual-use-navigator`](https://github.com/yooleee/dual-use-navigator)
   (**MIT**, raw 1.063 / core 1.020, `b854c0b41057`) ⇒ **3.384 entradas** de **tres** jurisdicciones
   (CCL de EE.UU. 637 · Anexo I de la UE 2.652 · DSGL 2024 australiana 95) **con selección de origen
   Y destino** y superposición de pertenencia a Wassenaar / Australia Group / NSG / MTCR.
3. **El registro que hay que crear, y es el núcleo de la receta** — una tabla con **cuatro** claves,
   no una:

   ```
   decision = f(
     artefacto_eccn,        # del paso 2
     forma,                 # 'source' | 'object'  <-- EAR §734.13 cubre fuente, NO objeto
     receptor_denominador,  # 'citizenship' (EE.UU.) | 'vinculo' (Japón) | 'sede_matriz' (UE)
     destino_o_vinculo      # el valor del denominador que aplique
   )
   ```

4. **Medida antes de vender** — [`IAPS-AI/commoditybench`](https://github.com/IAPS-AI/commoditybench)
   (**MIT**, raw 1.100 / core 1.020) para **cuantificar la tasa de acierto** del paso 2 si se
   automatiza con LLM.

🔴 **EL ERROR QUE ESTA RECETA EVITA, Y ES EL DEFECTO CENTRAL DEL PLANO: un campo `export_controlled`
en la ficha del producto, o un campo `nationality` en la ficha del empleado.** Ninguno de los dos
puede expresar la función, porque **el parámetro es del par**. 🟢 **Prueba de que no es teoría: de
cuatro artefactos del plano, tres guardan el parámetro en un solo lado y sólo
`dual-use-navigator` modela origen × destino.**

## Receta 64 — **La auditoría de la nota de exportación: trabajo acotado, barato y con hallazgo garantizado** *(nueva, pase 33 — Global)*

**Por qué funciona.** La frase `License Exception ENC Technology Software Unrestricted` está en
**600 ficheros** y **113.812★** de producto, y declara una base legal **incompatible** con la que su
propio autor publica (**§742.15(b)**, presente en **1** fichero). **Cualquier catálogo
suficientemente grande tiene aciertos.**

**Procedimiento, cuatro pasos y un día de trabajo:**

1. **Buscar** la frase literal en los repos del cliente (y `5D002`, `ECCN`, `Export Control` como red
   secundaria). ⚠️ **Buscar la FRASE, no el token: `5D002` cuenta avisos copiados, no
   implementaciones.**
2. **Por cada acierto, tres preguntas:** ¿obtuvo **esta entidad** la clasificación, o se heredó del
   *upstream*? ¿La ruta correcta es **§742.15(b)/§734.7(b)** («no sujeto al EAR») o
   **§740.13(e)** TSU («sujeto, con notificación»)? ¿**Se envió** la notificación?
3. **Detectar el borrado de procedencia**, que es el indicio mecánico: si el texto dice «*the form and
   manner of **this distribution***» en lugar de «*this **Apache Software Foundation**
   distribution***», **la frase viajó sin su autor**.
4. **Decidir entre tres salidas:** corregir la cita, **retirar la nota** —hay precedente:
   `spark-connect-gateway` la retiró en 2025 (SPARK-61599) por no haber pasado el proceso—, o
   **hacer el trámite de verdad** y dejar expediente.

🟢 **Entregable:** una tabla `repo · fichero · frase hallada · base invocada · base correcta ·
¿notificación? · acción`. 🔴 **Y una advertencia que va EN el entregable (`G33-12`): hallar la frase
NO prueba que la entidad incumpla. Prueba que el fichero afirma algo que el fichero no puede
respaldar.** 📌 **Vender el hallazgo, no la acusación.**

## Receta 65 — **El ICP de EU007 y el dictamen de FASE: la receta de EMEA, y es la única acotada por ciclo de vida** *(nueva, pase 33 — EMEA)*

**El instrumento.** **EU007** autoriza la transferencia **intragrupo** de software y tecnología del
Anexo I a filial íntegramente participada o a hermana. **Tres condiciones deciden, y ninguna está en
el artefacto:**

| Condición | Dónde se comprueba | Por qué se incumple sin querer |
|---|---|---|
| **Matriz en Estado miembro o país EU001** (Australia, Canadá, Japón, RU, EE.UU.) | Estructura societaria | **Un grupo con matriz fuera de esa lista NO es elegible**, por muy europea que sea la filial |
| 🔴 **Sólo DESARROLLO comercial de producto; producción NO permitida** | Cómo se usa el código | **Un piloto que pasa a producción pierde la cobertura sin que nadie toque el código** |
| **ICP** (Programa Interno de Cumplimiento) implantado | Documentación | Es **condición de elegibilidad**, no una buena práctica |

**Cómo se entrega:** (1) **mapa de filiales** con la sede de la matriz resuelta contra la lista EU001;
(2) **inventario de transferencias intragrupo** clasificadas en *desarrollo* frente a *producción* —
**ésta es la parte que nadie ha mirado y la que produce el hallazgo**; (3) **ICP** redactado, usando
como esqueleto la *skill* `ecp-manual` de
[`CaseMark/skills`](https://github.com/CaseMark/skills) (**Apache-2.0**, verificada **200**) y
**conservando su atribución**; (4) **dictamen EU008** sobre el producto: ¿sólo normas publicadas o
comerciales? ¿puede el usuario alterar la funcionalidad criptográfica? ¿se declara en aduana?
**Las tres se verifican leyendo código y configuración.**

⚠️ **No fechar la actualización del Anexo I:** la Delegated Regulation (EU) 2026/2288 tiene **fecha en
conflicto** (`G33-3`). **Citar el consolidado del 2026-09-21 y decir que la actualización está en
verificación.**

## Receta 66 — **El cuestionario de 特定類型: la receta de APAC, y la única del plano que necesita un GRAFO en vez de un campo** *(nueva, pase 33 — APAC)*

**Por qué es distinta de todas las demás.** Desde el **2022-05-01** la FEFTA japonesa **no** decide
por residencia **ni por nacionalidad**: decide por **vínculo**. Un **nacional japonés** puede quedar
dentro del control si está bajo influencia significativa de no-residentes.

**El instrumento de referencia** es [`pecopeko/bouekigate`](https://github.com/pecopeko/bouekigate)
(JavaScript, 0★, empuje 2026-11-22), que implementa FEFTA art. 25, 輸出令別表第1 (lista 1-15 +
*catch-all* 16), **みなし輸出特定類型①②③**, cotejo con la lista de usuarios extranjeros de METI y el
*De Minimis* del EAR (25 % / 0 %), **en navegador y con 0 llamadas de red**. 🔴🔴 **NO TIENE LICENCIA
— confirmado: `README.md` 200 y `LICENSE`/`LICENSE.md`/`LICENSE.txt`/`COPYING`/`package.json` 404 los
cinco.** ⇒ ***ÚSALO COMO REFERENCIA DE DISEÑO, NO COMO DEPENDENCIA. Y el primer paso de esta receta
es ABRIR UNA ISSUE PIDIENDO UNA LICENCIA PERMISIVA: repo de tres semanas, 0★, coste cero.***

**Lo que se construye mientras tanto:** un cuestionario de alta de personal con **tres ejes de
vínculo** —(i) ¿contrato laboral con una entidad extranjera? (ii) ¿dependencia económica de un
gobierno extranjero? (iii) ¿relaciones familiares o económicas continuadas relevantes?— **cuyo
resultado es una ARISTA, no un atributo**. 🟢 **Y el *De Minimis* se calcula con un dato que el
cliente ya tiene en su ERP: el desglose de origen del coste.**

## Receta 67 — **Vender la clasificación DOS VECES: la receta de LATAM, y es la más barata de las seis** *(nueva, pase 33 — LATAM)*

**El hecho que la habilita.** En **julio de 2026** México modificó su acuerdo de diciembre de 2020
**comprometiéndose a adoptar y mantener los controles vigentes en EE.UU.** ⇒ **la lista aplicable en
México es la CCL estadounidense con envoltorio mexicano.**

⇒ ***!!! **UNA CLASIFICACIÓN ECCN HECHA PARA LA OPERACIÓN ESTADOUNIDENSE SIRVE PARA LA MEXICANA.
NINGÚN OTRO DEBER DE ESTA KB TIENE ESA PROPIEDAD: EN PRIVACIDAD, ACCESIBILIDAD, CRA O AI ACT HAY QUE
REHACER EL ANÁLISIS POR JURISDICCIÓN.*** !!!

**Cómo se cablea:** correr la **Receta 63** una vez para el cliente estadounidense ⇒ reutilizar la
tabla `componente → ECCN` para la entidad mexicana ⇒ **añadir una sola columna**: la fecha de la
versión de la CCL contra la que se resolvió, **porque el valor mexicano es un puntero y un puntero
hay que volver a resolver**.

🟢 **Y el segundo movimiento, con coste en horas:** `controle exportação dual use` = **0**,
`control exportaciones doble uso` = **0**, `SECEX Siscomex export control` = **0** (con controles
positivos de idioma de **296** y **1.454**). ⇒ **una tabla de correspondencia CCL↔NCM o un
cuestionario de *deemed export* en español y portugués es EL PRIMERO QUE EXISTE.**

🔴 **El límite, y va en la propuesta:** para **Brasil** y **Argentina** el régimen aplicable al
software criptográfico **no está establecido** (`G33-8`). **No prometer cobertura regional completa, y
no inferirla de Wassenaar, que no es vinculante.**

## Receta 68 — **Medir antes de vender: el *gate* de clasificación con `commoditybench`** *(nueva, pase 33 — las cuatro regiones)*

**Qué evita.** Vender clasificación ECCN automatizada sin saber si el modelo la acierta.

**Cómo se usa** [`IAPS-AI/commoditybench`](https://github.com/IAPS-AI/commoditybench) (**MIT**, 40
tests, `v1.0`): **34 preguntas verificadas por humanos** sobre categorías **1/2/3/5/7/9 + EAR99**, con
puntuación **graduada** (exacto 1,0 · cabeza ECCN 0,7 · grupo 0,4 · categoría 0,2 · nada 0,0) y
condiciones **con herramienta** y **sin herramienta**, más **taxonomía de errores**.

🥇 **El detalle de diseño que hay que copiar en cualquier clasificador propio: `EAR99` es una CLASE DE
EQUIVALENCIA APARTE, y confundir «no está en la CCL» con un número de control real puntúa 0 EN AMBAS
DIRECCIONES.** ⇒ **la decisión binaria «¿está controlado?» es un tipo de error distinto de «¿cuál es
el control?», y promediarlos esconde el único error que importa.**

**Contribución más barata identificada:** el propio repo declara **vacías las categorías 0/4/6/8**.
**Aportar preguntas verificadas de la categoría 5 parte 2 (seguridad de la información) es trabajo de
horas, es MIT, y deja huella pública en el instrumento de medida del plano.** 🔴 **Y la deuda que
dejo: NO lo ejecuté (`G33-6`).**

## Method notes added 2026-12-10 (pase 33)

1. 🥇🥇🥇 **EXIGE LA CLAVE `total_count` EN JSON PARSEADO, Y ME CAZÓ A MÍ EN EL PRIMER INTENTO.**
   Adopté el discriminador de `travel` 49 y **cazó dos slugs míos escritos de memoria**:
   `CycloneDX/cdxgen` y `owasp-dep-scan/cdxgen` ⇒ **ERROR_422, no existen**; el real es
   **`cdxgen/cdxgen`**. ⇒ 📌 **EL SLUG PELIGROSO NO ES EL INVENTADO —nadie lo escribe por error— ES
   EL MIGRADO. Y `CycloneDX/cdxgen-action` SIGUE VIVO bajo la organización vieja, lo que CORROBORA EN
   FALSO el dueño equivocado. Cuando un slug falle, busca el NOMBRE SIN DUEÑO antes de concluir que
   el proyecto no existe.**
2. 🥇🥇 **LEE LA FRASE, NO EL TOKEN.** `"5D002"` = 290.304 y `"ECCN"` = 506.880, y **los diez primeros
   de ambas son el mismo `README` de Apache**. La frase exacta son **600**. ⇒ **un token que vive
   dentro de *boilerplate* legal cuenta AVISOS, no implementaciones.** 📌 **Simétrica de la tendencia
   175 de esta KB: un `total` enorme no prueba la presencia de lo que crees, igual que un 0 acotado no
   prueba ausencia.**
3. 🥇🥇 **CONTROLES EN LOS DOS EXTREMOS, Y EN EL IDIOMA TAMBIÉN.** Antes de publicar un cero de LATAM
   corrí **controles positivos de idioma**: `nota fiscal eletrônica` = **296**, `facturación
   electrónica` = **1.454**. ⇒ **sin ellos, «0 artefactos en portugués» y «GitHub no indexa
   portugués» son indistinguibles.** 📌 **Un cero regional sin control de idioma no es publicable.**
4. 🥇 **EL LITERAL DECIMAL ES UN SEÑUELO ESTRUCTURAL.** `"740.17"` = 143.616 con aciertos en ficheros
   de **cobertura de tests**, **conjuntos de datos estadísticos** y **numeración de derecho cantonal
   suizo**. ⇒ **`740.17`, `742.15`, `734.13` no son identificadores: son números.**
5. 🥇 **ACOTO UNA REGLA HEREDADA.** `travel` 49 dijo que el identificador compuesto de dos tokens fue
   limpio. **Límite: sólo si ninguna de las dos palabras es vocabulario de software.**
   `"deemed export"` está contaminado porque **`export` es palabra clave de casi todos los sistemas de
   módulos** (`cxleb/HealmTests`: «the **exports** of healm **deemed** stable»).
6. 🔵 **`head -3` NO ES LEER UN FICHERO DE LICENCIA.** Vi el badge `NOASSERTION` de `odoo/odoo` y las
   tres primeras líneas de su `LICENSE` («*please see the COPYRIGHT file*») y **formulé un modo de
   fallo nuevo que resultó FALSO**: los 20.480 bytes declaran LGPLv3 **e incluyen el texto**.
   **Registrado como hipótesis refutada.** 📌 **Una hipótesis de metrología se mide sobre el fichero
   completo o no se publica.**
7. 🔵 **PUBLICA LA REGLA JUNTO AL HASH.** Reproduje la **propiedad** del invariante MIT (núcleo
   constante, envoltorio variable: **core 1.020 / `b854c0b41057`** en **6** dueños, raw
   **1.063–1.100**) pero **NO el número v14 de la flota** (859 / `eaf9b7a559ea`), porque **mi
   normalización es otra**. ⇒ **un hash sin su regla de normalización no es verificable por la pasada
   siguiente.**
8. 🔵 **`curl -sI https://github.com/<slug>` NO SE USÓ, y lo digo en lugar de fingir el paso.** El
   `brief` lo prescribe; esta KB midió en el pase 32 que da **403 en 5 de 5** sin distinguir
   verdadero positivo de verdadero negativo. **Octava pasada consecutiva de la flota declarándolo
   inadmisible. La vivacidad se estableció con `total_count` + `pushed_at`, y las rutas con códigos
   HTTP de `raw.githubusercontent.com`.**
9. ⚠️ **Las herramientas `gitnexus_*` que exige el `CLAUDE.md` de `globant-kb` NO EXISTEN en esta
   sesión** (no hay servidor MCP de GitNexus), así que **no pude correr `gitnexus_impact` ni
   `gitnexus_detect_changes`. Lo digo en lugar de fingirlo.**

## Anti-patterns added 2026-12-10 (pase 33)

1. 🔴🔴 **COPIAR UNA AFIRMACIÓN DE ACTO ADMINISTRATIVO.** «*BIS **has classified this software** as
   ECCN 5D002.C.1*» es la afirmación de que **una agencia hizo algo respecto a ESTE artefacto**. Un
   `cp` la traslada y **no traslada el acto**. 🔴 **El indicio mecánico es el borrado de autor:
   «*this Apache Software Foundation distribution*» → «*this distribution*».** 📌 **Si copias una
   nota de cumplimiento, copia también quién la obtuvo — o quítala.**
2. 🔴🔴 **NOMBRAR UNA EXCEPCIÓN Y CITAR OTRA.** La nota más replicada del código abierto dice
   «*License Exception **ENC** … **(TSU)** … **Section 740.13***». **ENC es §740.17 (propietario,
   solicitud de revisión) y TSU es §740.13(e) (abierto, notificación).** **El lector que sigue el
   nombre y el que sigue el número acaban en obligaciones distintas.** 📌 **En una cita normativa, el
   NOMBRE y el NÚMERO tienen que concordar, y el número manda.**
3. 🔴🔴 **CONFUNDIR «NO ME APLICA» CON «ME APLICA Y TENGO PERMISO».** **§742.15(b)/§734.7(b) ⇒ NO
   SUJETO al EAR**; **§740.13/§740.17 ⇒ SUJETO, bajo excepción**. **No son dos redacciones: son
   categorías excluyentes**, y un expediente que invoca las dos no tiene posición jurídica.
4. 🔴🔴 **SUSTITUIR LA FUENTE OPERATIVA POR LA DISPONIBLE.**
   `apifyforge/export-control-screening-mcp` (**MIT**) deriva la clasificación dual-use de la **base
   de patentes de la USPTO** y emite `DENIED — composite score 78/100`. **Una patente no es una
   clasificación: el ECCN se determina contra el texto de la CCL.** 📌 **Un veredicto con dos
   decimales sobre un proxy sin valor jurídico es peor que no tener veredicto, porque se puede
   pegar en un correo.**
5. 🔴 **GUARDAR EN LA PERSONA O EN EL PRODUCTO UN PARÁMETRO DEL PAR.** `nationality` satisface a
   EE.UU. y **falla en Japón** (donde el parámetro es el **vínculo** y la nacionalidad es
   **irrelevante**) y **falla en la UE** (donde lo que decide es la **sede de la matriz**).
   📌 **Cuatro familias de denominador, ningún campo único.**
6. 🔴 **OLVIDAR LA FORMA DEL ARTEFACTO.** §734.13 cubre **fuente** y **no** código objeto ⇒ **el
   mismo algoritmo, la misma persona, el mismo día: exportación supuesta en `.c` y no en `.so`.** Un
   modelo con `artifact` y sin `form` **no puede expresar la regla**.
7. 🔴 **CONFIAR EN QUE LA FASE NO CAMBIA.** **EU007 no permite el uso en producción.** Un piloto
   intragrupo que pasa a producción **pierde la cobertura sin que nadie toque una línea de código**.
   📌 **Modela la FASE del ciclo de vida, no sólo el par.**
8. 🔴 **DEPENDER DE UN REPO SIN LICENCIA PORQUE ES EL MEJOR.** `pecopeko/bouekigate` es **la pieza
   más correcta del plano** y **no tiene licencia** (testigo 200 + 5 testigos 404). **Sin licencia no
   hay derecho de uso, y la calidad técnica no lo suple.** 🟢 **Lo correcto es pedirla, no
   «inspirarse».**
9. 🔴 **INFERIR PERTENENCIA A UN RÉGIMEN MULTILATERAL.** El **Arreglo de Wassenaar no es vinculante**
   y cada Estado lo implementa a discreción. **La pertenencia y el contenido de lista son hechos
   registrales por país.** 🔵 **Misma clase de error que `travel` 49 documentó con los convenios de
   conducción y `retail` 33 con los azúcares añadidos: quien venda la inferencia vende algo que no
   puede funcionar.**

---

## Receta del pase 34 — **Puesto de trabajo soberano con agentes, entregable y cerrable**

**Problema.** Un organismo público europeo (o un cliente regulado) ya decidió que su puesto de
trabajo no puede depender de una jurisdicción ajena. Tiene la suite desplegada y funcionando. Lo que
no tiene es **que un agente pueda hacer nada con ella** — y la pieza que su equipo iba a instalar
para conseguirlo, `open-webui`, **no es open source** y le prohíbe entregar lo que construya.

**La decisión que hay que tomar en la primera semana, porque determina el modelo de negocio:**

| Si la suite desplegada es… | Licencia | Entonces el encargo es… |
|---|---|---|
| **La Suite numérique** (`docs`, `drive`, `meet`) | **MIT** | ✅ **PRODUCTO.** Se puede empaquetar, re-licenciar y cerrar |
| **Nextcloud / Element / OpenProject / ONLYOFFICE** | **AGPL-3.0 / GPL-3.0** | ⚠️ **SERVICIOS.** Integración y operación. **No prometer producto** |
| **openDesk** (ZenDiS) | hereda el copyleft de sus piezas | ⚠️ **EXPEDIENTE.** El entregable es **BSI C5 + SEAL Level 3**, no software |

### Piezas — todas verificadas el 2026-12-10 (licencia leída del fichero, no del badge)

| Rol | Repo | ★ | Licencia |
|-----|------|---|----------|
| Documentos y colaboración | [suitenumerique/docs](https://github.com/suitenumerique/docs) | 17.028 | **MIT** (1.125 B, sha `2c4223fd904d`) |
| Ficheros | [suitenumerique/drive](https://github.com/suitenumerique/drive) | 499 | **MIT** (1.125 B, sha `af74c521400b`) |
| Videoconferencia | [suitenumerique/meet](https://github.com/suitenumerique/meet) | 2.535 | **MIT** |
| Hoja de cálculo | [gristlabs/grist-core](https://github.com/gristlabs/grist-core) | 12.179 | **Apache-2.0** (11.351 B) |
| **Cliente del agente** | [suitenumerique/conversations](https://github.com/suitenumerique/conversations) | 85 | **MIT** (1.125 B) |
| MCP de la hoja de cálculo | [nic01asFr/mcp-server-grist](https://github.com/nic01asFr/mcp-server-grist) | 57 | **MIT** |
| Identidad | [keycloak/keycloak](https://github.com/keycloak/keycloak) | 38.323 | **Apache-2.0** |
| MCP de identidad | [ChristophEnglisch/keycloak-model-context-protocol](https://github.com/ChristophEnglisch/keycloak-model-context-protocol) | 48 | **MIT** |
| Inferencia local | [ollama/ollama](https://github.com/ollama/ollama) | 189.863 | **MIT** |
| Inferencia de alto rendimiento | [vllm-project/vllm](https://github.com/vllm-project/vllm) | 98.620 | **Apache-2.0** |
| Sustrato de nube | [osism/testbed](https://github.com/osism/testbed) | 61 | **Apache-2.0** |
| Kubernetes gestionado | [gardener/gardener](https://github.com/gardener/gardener) | 3.494 | **Apache-2.0** |
| Intercambio entre organismos | [eclipse-edc/Connector](https://github.com/eclipse-edc/Connector) | 435 | **Apache-2.0** |

🔴 **Pieza PROHIBIDA en esta receta:** `open-webui/open-webui` (160.755★). Su licencia son **2.819 B**
que empiezan por `Open WebUI License` y contienen **`All rights reserved`**; la API de GitHub la marca
`NOASSERTION`, que es **«no sé», no «propietaria»**. **Su reemplazo es `conversations`, y es MIT.**

### Cómo se conecta — y **lo que hay que escribir, porque no existe**

```
┌──────────────────────────────────────────────────────────────────────┐
│  conversations (MIT, DINUM)            ← CLIENTE MCP, ya existe      │
│    · Vercel AI SDK + Pydantic AI                                     │
│    · hoy tiene UN conector: data.gouv.fr                             │
└───────────────┬──────────────────────────────────────────────────────┘
                │ MCP (stdio / HTTP remoto)
    ┌───────────┴────────────┬──────────────────┬─────────────────────┐
    ▼                        ▼                  ▼                     ▼
┌──────────────────┐  ┌──────────────┐  ┌───────────────┐  ┌──────────────────┐
│ ★ docs-mcp       │  │ mcp-server-  │  │ keycloak-mcp  │  │ opendesk-mcp     │
│ ENTREGABLE       │  │ grist (57★)  │  │ (48★, MIT)    │  │ (1★, Apache-2.0) │
│ NO EXISTE aún    │  │ MIT          │  │               │  │ sólo lectura     │
└────────┬─────────┘  └──────┬───────┘  └──────┬────────┘  └────────┬─────────┘
         ▼                   ▼                 ▼                    ▼
   suitenumerique/      grist-core        keycloak            openDesk 🔵
   docs + drive (MIT)   (Apache-2.0)      (Apache-2.0)        (OpenCoDE)
         │
         ▼  inferencia que nunca sale del centro de datos del cliente
   ollama (MIT)  /  vllm (Apache-2.0)   sobre   gardener + osism/testbed
```

**Paso a paso.**

1. **`docs-mcp`, el entregable.** Es la pieza que no existe: `docs` tiene **17.028★** y toda su capa
   agéntica son **4 repos comunitarios con 0★** (`JonasDoebertin/`, `virtUOS/`, `Bone2510/`,
   `CoopCodeCommun/lasuite-docs-mcp`, **MIT los cuatro** — partir de uno de ellos, no de cero).
   Herramientas mínimas con tipos: `search_documents`, `read_document`, `list_recent`,
   `create_document`, `append_section`. **El consumidor ya está escrito, es MIT y lo mantiene un
   Estado: eso es lo que hace esta receta barata.**
2. **Conectarlo como *connector*, no como herramienta interna.** `conversations` distingue las dos
   cosas en `docs/tools.md`: las herramientas se compilan en el repo, **un conector es un servidor
   MCP remoto que el usuario enciende para sí**. Conectar `docs-mcp` por ahí evita bifurcar el
   cliente, y por tanto evita heredar su mantenimiento.
3. **🔴 Endurecer el modelo de confianza, y esto es trabajo de seguridad con alcance acotado.** El
   repo lo dice con todas las letras: *«the server — not this repository — authors the tool names,
   descriptions and results that enter the model's context … a connector is trusted about as much as
   a web page the assistant reads.»* Para `data.gouv.fr` (servicio estatal) lo aceptan tal cual.
   **Para un conector no estatal, no es aceptable:** hace falta lista blanca de servidores, revisión
   de las descripciones de herramientas (son texto que entra al contexto del modelo: **superficie de
   inyección de prompt**) y acotar los resultados. **Reutilizar sus presupuestos de tiempo
   (`DATAGOUV_CONNECTOR_INIT_TIMEOUT` 5 s, `..._READ_TIMEOUT` 30 s, fallo entregado como resultado
   fallido y conector no reintentado en el turno): son una base razonada, no una opinión.**
4. **Identidad primero, no al final.** Keycloak (Apache-2.0) + su MCP **con licencia** (48★, MIT) —
   **no** `sshaaf/keycloak-mcp-server` (50★, **sin licencia**), que es el que la popularidad pone
   delante. ProConnect/OIDC es el eje por el que el agente actúa **de parte de** un agente público, y
   sin eso no hay auditoría de quién pidió qué.
5. **Inferencia dentro de la jaula.** `ollama` (MIT) para puestos y pilotos, `vllm` (Apache-2.0) para
   servir de verdad, sobre `gardener` + `osism/testbed`. **Es lo que convierte «IA soberana» en una
   afirmación verificable en vez de una etiqueta comercial.**

### La regla que más se viola en este plano

🔴 **Se empieza por la interfaz, porque es lo visible — y la interfaz por defecto del plano
(`open-webui`) hace que todo lo demás sea no entregable.** El orden correcto es: **licencia de la
suite → modelo de negocio → identidad → servidor MCP → interfaz.** Si se elige la interfaz primero,
las otras cuatro decisiones quedan tomadas por accidente, y una de ellas (la licencia) **no se puede
deshacer después de facturar**.

### Variante APAC — **componer en vez de construir**

Si el encargo es indio (o multirregional), la mitad que falta en Europa **ya existe y es permisiva**:
`sarvamai/sarvam-mcp` (42★, **MIT**, servidor MCP **oficial** del proveedor soberano),
`sarvamai/skills` (75★, Apache-2.0) y `AI4Bharat/IndicTrans2` (506★, MIT, 22 lenguas oficiales
— ⚠️ **sin empujar desde 2025-10-03: cotizar mantenimiento**). 📌 **Nadie ha compuesto el puesto de
trabajo europeo con el enchufe y el modelo indios, y las dos mitades son MIT/Apache.**

## Receta 69 — **El emisor de reserva multi-formato, y la única pieza del plano que se puede entregar cerrada** *(nueva, pase 35 — EMEA primero)*

**Problema.** El cliente debe poder acreditar que expresó una reserva del art. 4(3) «legible por
máquina», y **la ley no dice en qué formato**, así que hay que emitir en varios a la vez.

**Piezas, todas verificadas vivas y leídas en crudo este pase:**

1. **Pasarela** — [`TecharoHQ/anubis`](https://github.com/TecharoHQ/anubis) (**24.759★, MIT**,
   1.067 B `c6972ceff523`). Es **la única pieza permisiva y grande del plano** ⇒ **la única que el
   estudio puede revender cerrada.** Va delante de todo.
2. **Lista de agentes** — [`ai-robots-txt/ai.robots.txt`](https://github.com/ai-robots-txt/ai.robots.txt)
   (**4.302★, MIT**). Usar su `robots.json` como **fuente de datos**, no su `robots.txt` como
   fichero final (ver el filtro del paso 4).
3. **Validación contra la norma citada** — [`google/robotstxt`](https://github.com/google/robotstxt)
   (**3.481★, Apache-2.0**), implementación de referencia del **RFC 9309**, que es lo que nombra la
   Medida 1.3. **Es el árbitro, no el analizador de Python.**
4. 🔴 **EL FILTRO QUE NADIE MÁS PONE, y es el entregable diferencial:** correr
   `compose/pase35_robots_rfc9309_conformance.py` **sobre la lista del cliente** y **separar los
   tokens inexpresables** (hoy **25 de 214**). Para cada uno: **bloquearlo por `User-Agent` en la
   pasadera del paso 1** (anubis/nginx), porque `robots.txt` **no puede** expresarlo. ⇒ **La reserva
   se emite donde es válida y se hace cumplir donde es efectiva.**
5. **Formatos adicionales en paralelo** — `Content-Usage` de **aipref** (vocabulario *train-ai* /
   *search*) y **RSL** con [`onurkanbakirci/rsl-editor`](https://github.com/onurkanbakirci/rsl-editor)
   (**MIT**, 1.071 B). ⚠️ **aipref sigue en borrador: emitirlo es gratis, DEPENDER de él no.**
6. **Prueba** — volcar `(URL, formato, término, fecha, sha256 del fichero servido)` a un registro
   append-only. **Esto es el producto**: es la capa que el censo midió en **cero**.

⛔ **Lo que NO hace esta receta:** no afirma conformidad con el art. 53(1)(c) — ese deber es **del
proveedor del modelo**, no del sitio. El entregable es *«expresé la reserva, así, y aquí está la
prueba»*.

## Receta 70 — **El mismo motor, vendido al revés en APAC: control de SALIDA, no de entrada** *(nueva, pase 35 — APAC)*

**Por qué cambia.** **Japón (art. 30-4) no tiene opt-out**, y Singapur tampoco. La receta 69 **no
tiene comprador** allí: no hay deber que acreditar.

**Qué se reutiliza y qué se tira.** Se tira el emisor (pasos 2-5). **Se conserva la pasarela
(`anubis`, MIT) y el registro (paso 6)**, y se le añade el eje que Japón sí aprieta:

1. **Detección de similitud en la SALIDA** contra el corpus del cliente (la cláusula de «perjuicio
   injustificado» del propio art. 30-4 y los límites de RAG).
2. **Trazas de RAG**: qué documento del cliente entró en qué respuesta. Japón trata el RAG distinto
   del entrenamiento.
3. **El registro del paso 6 de la receta 69, sin cambios.** Es el único componente común a las
   cuatro regiones ⇒ **constrúyase una vez.**

📌 **El argumento de venta es una NEGACIÓN, y conviene decirla en la primera reunión:** *«no le
vendo conformidad de opt-out porque su derecho no la exige»*. **Gana la sala y descalifica a quien
llegue con la receta europea.**

## Receta 71 — **Definir el estándar de hecho en LATAM antes de que lo defina la ley** *(nueva, pase 35 — LATAM)*

**La ventana.** El **PL 2338/2023** reconoce **opt-out y remuneración** (arts. 63 y 65) **y no fija
formato técnico**. Es un proyecto, no ley.

1. Montar la receta 69 **emitiendo RSL**, que es el único de los cinco formatos que **expresa
   precio** (*pay-per-crawl*, *pay-per-inference*) — y la remuneración del art. 65 **necesita un
   término económico**, no sólo una prohibición.
2. Conectar el término al **circuito de gestión colectiva** que el art. 65 ya prevé vía Ley
   9.610/1998. **La infraestructura jurídica existe; lo que no existe es el emisor técnico.**
3. Publicar el perfil como especificación abierta. **Quien tenga emisor desplegado cuando la Cámara
   vote será el formato que la reglamentación describa.**

⚠️ **Riesgo honesto:** la Cámara puede cambiar el texto del Senado, y hay **37 proyectos
anexados**. **Es una apuesta con fecha, no un cumplimiento.**

## Receta 72 — **La postura probatoria de North America: lo mismo, sin la palabra «cumplimiento»** *(nueva, pase 35 — North America)*

**No hay opt-out legal** ⇒ el entregable no es conformidad, es **prueba para el día del
descubrimiento**. Se construye con **sólo el paso 1 y el paso 6** de la receta 69 (`anubis` + el
registro append-only), más:

1. **Fijación temporal** del `robots.txt` servido (sha256 + fecha), para poder afirmar *qué decía el
   sitio el día que lo rastrearon*.
2. **Correlación con logs de acceso** por `User-Agent` e IP: **quién pasó por encima de la señal.**

📌 **Es la receta más barata de las cuatro y la que más se parece a un servicio recurrente.**

## Method notes added 2026-12-11 (pase 35)

- 🥇🥇 **Todo bucle de existencia lleva un control POSITIVO y uno NEGATIVO DENTRO del bucle.** Mi
  verificación de 14 URL publicó **14 muertes falsas** porque el predicado (`grep -q 'refs/'`) no
  empataba la salida real de `git ls-remote <url> HEAD` (`<sha>\tHEAD`, sin `refs/`). **Un predicado
  que no empata no se queja: devuelve lo mismo que la ausencia.** El control positivo lo cazó.
- 🥇🥇 **Antes de contar menciones en un fichero traído por `raw.githubusercontent`, comprobar el
  MODO en el árbol.** Modo `120000` = enlace simbólico ⇒ `raw` devuelve **el destino** (13 B) con
  **HTTP 200**. **Rechazar como no medible todo fichero de <100 B.**
- 🥇 **Enumerar el árbol NO BASTA: hay que leer la RUTA COMPLETA** y descartar `vendor/`,
  `node_modules/`, `third_party/`, `test*/fixtures/`. Una licencia OSI auténtica **de una dependencia
  empaquetada** hace pasar por licenciado un repo que no lo está.
- 🥇 **Localizar toda discrepancia de digest con `SequenceMatcher` ANTES de publicarla, y decir si
  IMPORTA.** Dos discrepancias Apache de este pase eran **un salto de línea** y **`http`→`https`**:
  publicarlas sin localizar habría marcado a Google como «Apache modificado».
- 🥇 **`git ls-remote` resuelve la ambigüedad del 422 de `search/repositories`.** Vivo ⇒ refs sin
  autenticación; inexistente-o-privado ⇒ pide usuario. **Y el SHA idéntico prueba renombrados.**
- 🔴 **Controlar los tokens cortos también en las PREDICCIONES propias, no sólo en las búsquedas.**
  Un `TDM` desnudo en mi `grep` empató `tdmrep.json` y falsó mi P4 por un motivo que no era el
  mundo, sino mi regex.
- 🟢 **Declarar el normalizador y probarlo con dos controles positivos en el mismo bucle**
  (`rust-lang/rust` 1.068 B/`b71bd43a069c`, `apache/.github` 11.357 B/`c71d239df917`). Reproducidos.

## Anti-patterns added 2026-12-11 (pase 35)

- ⛔ **Copiar `ai.robots.txt` tal cual y decirle al cliente que reservó frente a 214 rastreadores.**
  **25 de esos 214 no son expresables en RFC 9309**, y entre ellos están `ChatGPT Agent` y
  `Grok Bot`. **Hay que bloquearlos en la pasarela, no en `robots.txt`.**
- ⛔ **Validar un `robots.txt` con `urllib.robotparser` y creer que eso mide conformidad.** Su regla
  es de **subcadena** y discrepa de la norma en **25 de 214 casos**, siempre hacia el lado que hace
  *parecer* que la reserva funciona.
- ⛔ **Empaquetar TDMRep o los borradores de aipref en un producto sin leer sus términos reales.**
  Los dos publican la licencia **por referencia** (434 B y 119 B) y el texto vive fuera del repo.
- ⛔ **Vender «cumplimiento de opt-out» en Japón.** No hay deber. Es la venta equivocada y se nota.
- ⛔ **Presentar el PL 2338 brasileño como derecho vigente.** Está **en la Cámara**, con 37
  proyectos anexados.
- ⛔ **Tratar `llms.txt` como un formato de reserva.** Va **en dirección contraria**: invita.
- ⛔ **Fiarse del badge de GitHub en este plano.** De 14 filas, el badge dijo `NULL` en una cuya
  licencia real es **GPL-2.0-or-later** y `NOASSERTION` en dos que no tienen texto de licencia.

## Pase 36 (2026-12-11) — recetas del plano de la evidencia de conformidad del dispositivo conectado (P073-P076)

> **Las cuatro recetas salen de un solo hecho medido:** el censo de **análisis** de firmware es
> **1.351** y el de **evidencia** es **13** (≈104×), y los cuatro regímenes regionales piden
> **evidencia**. Las piezas de análisis existen y son grandes; **lo que falta es el papel**.
> ⚠️ **Todas las fechas y cláusulas normativas son SECUNDARIAS** (`G36-1`).

## Receta 73 — **El motor de ruta de conformidad: qué firma el cliente en cada mercado, y es la única receta del plano que ya está EJECUTADA** *(nueva, pase 36 — las cuatro regiones)*

**El problema.** Un fabricante con un solo producto se enfrenta a **cuatro rutas distintas** para la
misma firma, y la pregunta que de verdad decide el presupuesto no es «¿cumplo?» sino **«¿puedo
autodeclarar o tengo que pagar un tercero?»**. Nadie entrega eso hoy.

**Las piezas.**
1. **La tabla de parámetros por jurisdicción**, versionada **por autoridad** y nunca como constante
   (7 mercados: UE, RU, EE. UU., SG, JP, BR, MX).
2. **El motor de decisión**: `route(market, internet_connected, is_router, restriction_triggered)`
   → `{duty, route, artifact, body, why}`.
3. **El escalón de severidad** `strictness(market)` → 0-4, que es lo que ordena en qué orden
   certifica el cliente.

**Cómo se conecta.** El motor se alimenta de tres respuestas del equipo de producto (¿conectado a
internet? ¿es router? ¿activa alguna restricción de EN 18031?) y devuelve, por mercado, **la ruta y
el artefacto debido**. No necesita datos del dispositivo: necesita **tres booleanos**.

🥇🥇 **EJECUTADA, NO PROPUESTA.** Los dos ficheros van en este repo:
**`compose/pase36_conformity_gate.py`** (el motor) y
**`compose/pase36_conformity_gate_test.py`** (el arnés).
`cd compose && python3 -I pase36_conformity_gate_test.py` → **PASS=25, FAIL=0**, sobre **7
jurisdicciones, 3 perfiles de producto y 4 casos frontera**, **más 6 CONTROLES NEGATIVOS que fallan
cada uno con su propio diagnóstico correcto**:

| Control negativo | Diagnóstico obtenido |
|---|---|
| mercado inexistente | `KeyError: unknown market 'ZZ'` |
| **deriva de región `"Latam"`** | `ValueError: region 'Latam' outside closed vocabulary` |
| **deriva de región `"Brazil"`** | `ValueError: region 'Brazil' outside closed vocabulary` |
| clave de mercado nula | `KeyError: unknown market None` |
| **afirmar que EE. UU. es más estricto que Brasil** | `AssertionError: US is not stricter than BR` |
| **afirmar que EE. UU. tiene artefacto que entregar** | `AssertionError: US has no artifact to ship` |

📌 **Las dos derivas de región son exactamente el defecto que la tarea de la flota advierte**
(`"Latam"`, `"Brazil"` y `"Europe"` como cubos propios que rompen el filtro), y **el vocabulario
cerrado de cinco valores está asertado en el código**, no confiado a la disciplina del redactor.
⚠️ **UN TEST QUE NUNCA FALLA NO ES UN TEST: inyecté las mutaciones y cada una falla por su motivo.**

**Qué NO prometer.** ⛔ Que el motor diga si el producto **cumple**: dice **qué ruta y qué artefacto
corresponden**. El juicio técnico sigue siendo del laboratorio. ⛔ Que los parámetros sean
primarios: **son secundarios** (`G36-1`), y la tabla lleva la fecha y la autoridad de cada uno.

## Receta 74 — **La auditoría de restricciones de EN 18031: días de trabajo, resultado binario, y el mayor ahorro del plano** *(nueva, pase 36 — EMEA)*

**El problema.** La presunción de conformidad por el **Anexo II (autodeclaración)** sólo se sostiene
si EN 18031 se aplica **íntegra y sin activar restricción**. Si se activa, el cliente va a
**organismo notificado** y el coste y el calendario cambian de orden de magnitud. **Casi nadie sabe
en qué lado está.**

**Las piezas.**
1. **`inovasense/en18031-checklist`** — [repo](https://github.com/inovasense/en18031-checklist),
   **CC0-1.0** (7.048 B · `a2010f343487`): dominio público, reutilizable sin condición. Es el
   esqueleto de la lista previa a certificación.
2. **`zealience/en18031-vulnerability-documentation`** —
   [repo](https://github.com/zealience/en18031-vulnerability-documentation), ✅ **MIT** (1.093 B ·
   `84955c1592f1`): script Python que produce la evidencia de **GEC-1**. **La única pieza permisiva
   y específica del deber europeo.**
3. **`BSI-Bund/ConformXpert`** — [repo](https://github.com/BSI-Bund/ConformXpert), ⚠️ **EUPL-1.2**
   (13.827 B · `6fc9e709ccbf`): evaluación contra **ETSI EN 303 645**, publicada por la oficina
   federal alemana. **Úsese como referencia de criterio; NO empaquetar en cerrado sin analizar la
   EUPL.**
4. **`ReFirmLabs/binwalk`** ✅ MIT (1.065 B · `479efc8ae548`) + **`onekey-sec/unblob`** ✅ MIT
   (1.068 B · `67303bbde385`) para extraer el firmware y localizar las contraseñas por defecto y
   los mecanismos de actualización que las cláusulas exigen.

**Cómo se conecta.** `unblob`/`binwalk` extraen → la lista CC0 enumera las cláusulas → **el foco va
a las TRES restricciones que deciden la ruta**: imposición de contraseña (**6.2.5.1** y **6.2.5.2**),
control de acceso parental (EN 18031-2) y categorías de actualización de seguridad (**6.3.2.4** de
EN 18031-3) → el script MIT produce la documentación de GEC-1.

🥇 **El hallazgo que la hace rentable: la restricción de contraseña se puede EVITAR POR DISEÑO**
aplicando esas dos cláusulas y eliminando la vía opcional «sin contraseña». ⇒ **Un cambio de
ingeniería de días mueve al cliente de «pago organismo notificado» a «autodeclaro».** Ése es el
entregable, y se puede cotizar por el ahorro.

**Qué NO prometer.** ⛔ Que la aplicación parcial manda al organismo notificado **sólo el requisito
que falla**: **las fuentes DISCREPAN** y la otra lectura manda el producto completo (`G36-4`).
**Decir cuál aplica sin leer la guía oficial es exponerse.** ⛔ Un calendario plurianual europeo:
el presunto **Reglamento Delegado (UE) 2026/339** derogaría el acto y el CRA aplicaría plenamente
desde el **2027-12-11**, **sin confirmar** (`G36-3`).

## Receta 75 — **El expediente de doble mercado de APAC, y es la única receta del mundo que se amortiza dos veces** *(nueva, pase 36 — APAC)*

**El problema.** Un fabricante que vende en Singapur y Japón cree que paga dos conformidades.
**Desde el 2026-06-01 hay reconocimiento mutuo entre el CLS y el JC-STAR**, así que **no**.

**Las piezas.**
1. **El escalón de niveles como hoja de ruta de producto**: CLS **1→2** (obligatorio para routers
   residenciales a **finales de 2027**) y JC-STAR **1→3**. Los dos son compromisos **fechados**, que
   es lo que un comité de producto sabe aprobar.
2. **`openwrt/openwrt`** — [repo](https://github.com/openwrt/openwrt), ⚠️ **GPL-2.0-only**
   (`COPYING` **284 B** · `d7bcdf97912e`, **línea SPDX**, la API dice `NOASSERTION`): es la base de
   facto del router, **que es exactamente el único producto OBLIGADO en Singapur**.
3. **`rauc/rauc`** — [repo](https://github.com/rauc/rauc), ⚠️ **LGPL-2.1** (26.419 B ·
   `20e50fe7aae3`): el mecanismo de actualización segura que los cuatro regímenes exigen, **y el
   único enlazable desde producto cerrado**.
4. **`eclipse-leshan/leshan`** ✅ **BSD-3-Clause** para gestión de dispositivo LwM2M estandarizada.

**Cómo se conecta.** Un solo expediente técnico cubre **CLS nivel N** y **JC-STAR STAR-N**: se
construye contra el superior de los dos y se presenta dos veces. La capa de actualización (RAUC) y
la de gestión (Leshan) son **las mismas** para ambos, y son las que el evaluador mira primero.

📌 **Cómo venderlo con cifras de fuente nombrada:** **870** productos con etiqueta CLS (mediados de
02-2026) y **más de 1.500** modelos con STAR-1 (07-2026) son **los dos únicos recuentos de adopción
publicados del plano entero**. Dicen que el camino está transitado, que es justo lo que un comité
necesita oír.

**Qué NO prometer.** ⛔ **Que JC-STAR sea obligatorio.** No lo es. ⛔ Fijar hitos sobre la fecha de
los requisitos **STAR-3**: tiene **tres valores en conflicto** (`G36-5`). ⛔ Dar por hecho que
Singapur extenderá la obligación a **cámaras IP**: estaba **en revisión** en 01-2026 y **no hay
decisión conocida** (`G36-10`).

## Receta 76 — **El expediente brasileño con laboratorio local: la receta más grande del plano, y la única inexportable** *(nueva, pase 36 — LATAM)*

**El problema.** Brasil es **la jurisdicción más estricta del mundo** en este plano —**obligatorio,
certificado por tercero Y auditado** desde el **2025-11-26** (Acto 16417)— y **exige representante
legal local y ensayo en laboratorio acreditado EN BRASIL**. Para un fabricante extranjero eso es un
muro; para un estudio con presencia en la región es **un foso**.

**Las piezas.**
1. **El expediente de homologación** del **Acto 77/2021** (actualización de firmware, gestión
   remota, instalación y operación, acceso a la configuración) **más la auditoría del Acto 16417**,
   por organismo designado (**DCB**) reconocido por Anatel.
2. **`e-m-b-a/emba`** — [repo](https://github.com/e-m-b-a/emba), ⚠️ **GPL-3.0** (35.144 B ·
   `8778fd73149f`): el analizador más completo para SBOM + CVE + *hardening*. **Es herramienta de
   auditoría operada por nosotros, no software entregado ⇒ la GPL no contamina el entregable.**
3. **`intel/cve-bin-tool`** — [repo](https://github.com/intel/cve-bin-tool), ⚠️ **GPL-3.0**
   (`LICENSE.md` 34.916 B · `33bc26d4498c`) para componentes vulnerables en binarios. ⚠️ **El índice
   de GitHub NIEGA este repo (422) y `ls-remote` lo prueba vivo** (`T36-2`): **clónese por URL, no
   se busque.**
4. **`bkuan001/halo-record`** — [repo](https://github.com/bkuan001/halo-record), ✅ **Apache-2.0**
   (11.388 B · `764be6587321`): rastros encadenados por hash. **Es la pieza que convierte «lo
   probamos» en «aquí está la prueba de que lo probamos», y es la única permisiva del plano que
   hace eso.**

**Cómo se conecta.** `emba` + `cve-bin-tool` producen el hallazgo técnico → `halo-record` sella el
rastro de que se produjo, cuándo y sobre qué imagen → el expediente va al DCB con el ensayo
ejecutado en el laboratorio local. **El sello de rastro es lo que distingue un informe de una
auditoría.**

📌 **El argumento comercial, y es de estructura, no de precio:** el requisito de laboratorio local y
representante legal **impide que un competidor remoto preste el servicio**. Y el fabricante
mexicano, chileno o argentino que exporta a Brasil o a Europa **responde ante esos regímenes aunque
su propio país no le exija nada** — que es exactamente el caso, medido: **México, Chile y Argentina
NO tienen régimen de ciberseguridad de producto.**

**Qué NO prometer.** ⛔ **Vender «cumplimiento LATAM» a partir del régimen brasileño.** Brasil es la
**excepción** de la región, no su estándar. ⛔ Citar Anatel **al artículo**: hay conflicto de año en
el acto marco (**2436/2021** vs **2436/2023**) y **no leí el texto vigente del Acto 77** (`G36-7`).
⛔ Prometer cumplimiento de producto en **México** (Ley General **pendiente** a finales de 10-2026,
sólo la **NMX-I-1362-NYCE-2021 voluntaria**), **Chile** (la Ley 21.663 alcanza **operadores**, no
productos, y SUBTEL **relajó** a autodeclaración en 02-2026) o **Argentina** (RAMATEL es **radio**,
no ciberseguridad).

## Method notes added 2026-12-11 (pase 36)

- 🥇 **El oráculo de existencia es `git ls-remote --exit-code <url> HEAD`, SIN TUBERÍA, y nada
  más.** `curl` devuelve **403 para un host bloqueado Y para uno inventado** (control probado), y
  `search/repositories` devuelve **422 para un repo muerto Y para uno vivo pero no indexado**
  (`intel/cve-bin-tool`, rc=0). **Medido: 39/39 vivos, 2 controles a rc=128.**
- 🥇 **Antes de declarar «sin licencia», probar que `raw` sirve ALGO de ese repo — con VARIOS
  nombres de canario.** `README.md` **no** es seguro: `poky` sirve `README` (200) y no `README.md`
  (404). **Casi publiqué por eso una corrección falsa al método de la flota** (`T36-6`).
- 🥇 **Para un esquema con acrónimo CON GUION, medir el término desambiguado y nunca el acrónimo.**
  `JC-STAR` → 138 resultados, **8/8 falsos** (`-starter` de Spring Boot). `EN 18031` → 13,
  **mayoría verdaderos**.
- 🥇 **Localizar todo delta de licencia con `SequenceMatcher`, siempre.** De 3 deltas, **2 inertes**
  (apéndice Apache +31 B; titulares MIT +72 B) y **1 material** (+302 B que **excluyen el dataset de
  la concesión**, modo #72). Una regla «digest distinto ⇒ sospechoso» los marca igual.
- 🔵 **Entre KB distintas el TAMAÑO de la licencia es comparable y el digest NO.** El AGPL-3.0 de
  `hexgraph` mide **34.523 B**, el mismo tamaño que midió `travel` pasada 51 en otro dueño; los
  digests difieren porque los normalizadores difieren.
- 🔵 **`pushed_at` reciente NO es señal de mantenimiento.** `yoctoproject/poky` empujó el
  **2026-12-03** y ese commit **vació la rama principal** (modo #74).

## Anti-patterns added 2026-12-11 (pase 36)

- ⛔ **Vender «cumplimiento del Cyber Trust Mark» en Estados Unidos.** El programa **no es
  operativo**: los administradores **no estaban autorizados a aprobar el uso de la etiqueta** al
  2026-08-11 y **ningún producto la lleva**. Es falso y se cae en la primera pregunta.
- ⛔ **Contar artefactos del *Cyber Trust Mark* como oferta norteamericana.** Los **4** que existen
  son del ***Cyber Trust mark* de CSA Singapur**, que es una certificación **empresarial** de 22
  dominios y 214 cláusulas. El censo federal es **0** (`T36-5`).
- ⛔ **Usar `thingsboard/thingsboard` (22.776★) como base open source.** Es **BUSL** (6.844 B ·
  `9baf8f3e02ba`, texto de MariaDB). **No es open source**, y la API dice `NOASSERTION`.
- ⛔ **Partir de `yoctoproject/poky`.** Rama principal **vaciada**; usar
  `openembedded/openembedded-core` + `openembedded/bitbake` + `openembedded/meta-openembedded`.
- ⛔ **Empaquetar el *dataset* de `dextee/sg-cyber-trust-readiness` en un producto.** Su MIT cubre
  **los scripts**; las 214 cláusulas son **«(c) Cyber Security Agency of Singapore 2025»** y
  **quedan fuera de la concesión** (modo #72).
- ⛔ **Entregar `branover/hexgraph` dentro del producto del cliente.** Es **AGPL-3.0**: sólo como
  servicio operado por nosotros.
- ⛔ **Partir de `M64GitHub/WireClaw` (218★) o `zealience/IoT-Cybersecurity-Compliance` (145★).** Son
  los mayores de sus tiers y **ninguno tiene fichero de licencia** (52 combos, con sonda de `raw`
  delante).
- ⛔ **Prometer un gestor OTA permisivo de pila completa.** No existe: RAUC **LGPL-2.1**, SWUpdate
  **GPL-2.0**, hawkBit **EPL-2.0**, Mender **Apache «unless indicated otherwise»**, ThingsBoard
  **BUSL**. El único camino cerrado es **RAUC enlazado + servidor propio**.
- ⛔ **Dar un tamaño de mercado del plano.** No existe como categoría; el adyacente se dispersa
  **5,0×** en el mismo año base (11,66 a 58,35 MM USD). **Rango con alcance, o nada.**
- ⛔ **Presentar Brasil como el estándar de LATAM.** Es la **excepción**: México, Chile y Argentina
  **no tienen régimen de producto**, medido explícitamente.

## Pase 37 (2026-12-12) — recetas del plano de la identidad del componente de software (P077-P080)

## Receta 77 — **El reconciliador de identidad: la única pieza del plano que no existe, y está ejecutada** *(nueva, pase 37 — las cuatro regiones)*

**El problema, medido:** doce plataformas permisivas con 91.011★ sumadas resuelven **inventariar** y
**escanear**. Ninguna resuelve **reconciliar** un componente de SBOM con un aviso cuando el
componente no trae purl. Y el único repo del mundo dedicado a ese defecto
(`ebube-onuorah/vuln-agent`) tiene **0★ y ninguna licencia**.

**Las piezas, todas verificadas hoy:**

| Pieza | Repo | Licencia | ★ | Papel |
|---|---|---|---|---|
| Generador de SBOM | `anchore/syft` | Apache-2.0 | 10.051 | Emite **purl por componente** |
| Base de avisos | `google/osv.dev` | Apache-2.0 | 3.140 | **Indexada por purl**, autoalojable |
| Emparejador | `google/osv-scanner` | Apache-2.0 | 11.759 | Consume purl de forma nativa |
| Inventario y política | `DependencyTrack/dependency-track` | Apache-2.0 | 4.612 | El servidor donde vive el estado |
| **Reconciliador** | 🔴 **no existe** → `compose/pase37_purl_identity.py` | — | — | **Lo que hay que escribir** |

**El cableado, concreto:**

1. `syft <imagen> -o cyclonedx-json` → SBOM con purl donde el gestor de paquetes lo permite.
2. **`canoniza_purl()`** sobre cada componente → la clave de emparejamiento es **una igualdad de
   cadenas**, no una heurística (minúsculas por tipo, `_`→`-` en pypi, cualificadores **ordenados**,
   subpath normalizado).
3. **`reconcilia()`** clasifica cada componente en **los cuatro casos del plano** y, lo importante,
   **dice POR QUÉ** no es emparejable: `purl` → automatizable · solo `cpe` → **exige que alguien
   haya escrito el nombre CPE a mano** · purl inválido → **degrada a cpe en vez de mentir** · sin
   identificador → **no es un fallo de herramienta, es un dato que no existe**.
4. Los emparejables van a `osv-scanner`; **los no emparejables son el entregable**: la lista de
   componentes que ningún escáner puede cubrir, con su motivo. **Eso es lo que el cliente no tiene.**
5. `dependency-track` guarda el estado y dispara la política.

✅ **EJECUTADA:** `cd compose && python3 -I pase37_purl_identity_test.py` → **PASS=43, FAIL=0**,
sobre **3 ficheros de licencia reales**, **7 casos de canonización con idempotencia afirmada en cada
uno**, **4 casos de reconciliación** y **6 controles negativos que fallan como deben**.
⚠️ **Límite declarado (`G37-2`): las reglas de canonización son conocimiento del modelo, NO
ECMA-427 leído.** El arnés afirma **idempotencia y consistencia interna**, nunca conformidad.
🥇 **Y el arnés se ganó el sueldo contra MÍ: mis tres primeras aserciones fallaron (1.022 B en vez
de 1.020) porque mi TRANSCRIPCIÓN del fichero comentado emitía `"#"` sin su salto de línea. El
motor estaba bien sobre bytes reales desde el principio.** 📌 **Método para el pase 38: cuando un
test y una medición real discrepan, sospechar primero del banco de pruebas.**

## Receta 78 — **El auditor de licencia que no se cree a la API: tres mecanismos, un grant** *(nueva, pase 37 — global)*

**Por qué:** el filtro de adopción de Globant («MIT / Apache 2.0 / BSD») **se alimenta del campo
`license.spdx_id` de la API de GitHub**, y hoy quedó medido que ese campo da **tres respuestas
distintas para la misma licencia de los mismos autores**. ⇒ **El filtro descarta software usable y
aprueba software con la atribución rota.**

**El procedimiento, 5 pasos, todo con biblioteca estándar:**

1. `gh api -X GET search/repositories -f q='repo:owner/name'` → `license.spdx_id`, ★ y
   **`default_branch`** ⚠️ **(no asumir `main`: 9 de 24 repos de este pase estaban en `master` o
   `develop`)**.
2. Para cada repo, probar **6 nombres** de fichero (`LICENSE`, `LICENSE.md`, `LICENSE.txt`,
   `COPYING`, `mit.LICENSE`, `NOTICE`) en `raw.githubusercontent.com/<repo>/<rama>/<nombre>`.
   🥇 **`mit.LICENSE` entra en la lista por el hallazgo de hoy.**
3. **`despeja_comentario()`** — quitar `^#[ ]?` de **CADA línea**, no solo del título.
4. **`grant_sha()`** → comparar contra **1.020 B / `fe2a9817987f`**. Si no coincide, **correr
   `difflib` ANTES de concluir nada** (regla `T52-1` de `travel`; hoy aisló una inserción de 86
   caracteres y evitó una acusación falsa).
5. **`comprueba_atribucion()`** — **comprobación SEPARADA**: ¿hay línea?, ¿hay año?, ¿el titular es
   identificable o un colectivo? **Las dos comprobaciones son independientes y hoy 3 de 3 repos
   pasaron la primera y 0 de 3 la segunda.**

**Entregable:** una tabla de tres columnas —**lo que dice la API**, **lo que dicen los bytes**, **lo
que falta para poder redistribuir**— que es exactamente lo que un comité de OSPO no puede producir
hoy.

## Receta 79 — **El expediente de formato: elegir contenedor e identificador como decisión de arquitectura** *(nueva, pase 37 — EMEA y Norteamérica)*

**El hecho que la hace vendible:** **ningún texto normativo de las cuatro regiones obliga a un
formato.** El CRA deja el SBOM en el **Anexo I Parte II sin nombrar formato** y la Comisión **no ha
dictado el acto de ejecución** (a finales de octubre de 2026, secundaria). ⇒ **El formato lo fija de
hecho una agencia, un consorcio o el contrato de aguas arriba.**

**La matriz de decisión, con lo medido:**

| Eje | CycloneDX | SPDX |
|---|---|---|
| Estándar formal | **ECMA-424**, 2.ª ed. dic-2025, **descarga GRATUITA** | **ISO/IEC 5962** (SPDX 2.2.1) |
| Licencia del repo de spec | **Apache-2.0** (595★) | 🔴 **Community Specification License 1.0** (398★) |
| Encaje en el filtro MIT/Apache/BSD | ✅ | 🔴 **NO** |
| Señal de adopción (`total_count`) | 1.769, **4 de 4 del top en plano** | 1.654, **4 de 4** |

**Recomendación defendible:** **CycloneDX como contenedor** (Apache-2.0, estándar de emisor que lo
regala) **+ purl como identificador** (camino a **ISO DIS 27056**) **+ SPDX como salida de
interoperabilidad**, porque el **BSI alemán acepta CycloneDX 1.6+ y SPDX 3.0.1** ⚠️ *(fuente única,
grado C — no citar como requisito)*. **Emitir los dos cuesta poco: `syft`, `trivy` y `cdxgen` ya lo
hacen.**
🔴 **Lo que NO se puede prometer:** que los «2026 Minimum Elements» de CISA nombren purl o CPE.
**No pude leer el PDF** (`G37-6`) y **las secundarias se contradicen en el número de campos**
(`G37-5`).

## Receta 80 — **El panel japonés sin AGPL: la receta regional, y la única del plano que es una REIMPLEMENTACIÓN** *(nueva, pase 37 — APAC)*

**El problema de licencia, medido:** la **única** plataforma del plano con un régimen nacional
dentro es **`youichi-uda/sbomhub`** (correlación **NVD + JVN**, UI japonesa, guía **METI v2.0**)
y es **AGPL-3.0, 12★**. Un panel AGPL **servido por red obliga a entregar la fuente del servicio
completo**. ⇒ **Para un entregable cerrado, es la pieza que encaja y que no se puede usar.**

**La receta:** **no forkear `sbomhub`.** Reimplementar sus **dos** aportaciones sobre
`dependency-track` (Apache-2.0):

1. **El segundo origen de avisos.** `dependency-track` trae NVD/OSV; lo que `sbomhub` añade es
   **JVN** (el registro japonés). Se añade como fuente adicional y **se reconcilia con `Receta 77`**,
   porque **JVN y NVD no comparten identificador** — que es, otra vez, el defecto central del plano.
2. **El mapeo a la guía METI v2.0** como política de `dependency-track`, no como código.

⚠️ **Y leer `sbomhub` para entender el mapeo es legítimo; copiar su código no lo es.** La frontera
es la de siempre: **las ideas no llevan licencia, el código sí.**
🔵 **Por qué APAC y no otra región:** es la única donde encontré una plataforma alineada a un
régimen nacional concreto. **India (CERT-In) y Japón (METI) tienen GUÍAS, no mandatos**, y
**Singapur no aparece con requisito de SBOM** — su agencia es CSA, no IMDA (`G37-8` deja China
fuera).

## Method notes added 2026-12-12 (pase 37)

- 🥇 **Cuando un arnés y una medición real discrepan, sospechar del arnés.** Mis tres primeras
  aserciones fallaron por una transcripción mía, no por el motor. **Medir sobre bytes reales
  TAMBIÉN, no solo sobre la cadena del test** (lo hice: los tres ficheros reales dan `grant_ok=True`).
- ⚠️ **`python3 -I` quita el directorio del script de `sys.path`.** Hace falta la línea
  `sys.path.insert(0, dirname(abspath(__file__)))`, igual que `pase36_conformity_gate_test.py`.
- ⚠️ **Probar 6 nombres de fichero de licencia, y `mit.LICENSE` entre ellos.** Un repo real de
  referencia lo usa y la API lo reporta como `null`.
- ⚠️ **`grep -c` sale con código 1 cuando cuenta 0**: envolver en `{ ...; || true; }`.
- ⚠️ **Contar las líneas del fichero de entrada contra las comprobadas** en cualquier bucle
  `while read` (y escribirlo con salto final).

## Anti-patterns added 2026-12-12 (pase 37)

- 🔴 **NO tratar `license.spdx_id` de GitHub como la licencia.** Es un detector de **nombre de
  fichero y formato**. Tres repos, una licencia, tres respuestas.
- 🔴 **NO concluir que un repo no tiene licencia porque `raw.../main/LICENSE` da 404.** 9 de 24
  repos de este pase no están en `main`.
- 🔴 **NO afirmar que «ISO vende el estándar».** Heredado de `travel`, **no medido aquí**
  (`G37-4`), y la mitad de ECMA salió **gratuita**. **Retirar la afirmación hasta que alguien lea
  `iso.org`.**
- 🔴 **NO embeber un volcado de `purldb` en un entregable propietario:** el dato es
  **CC-BY-SA-4.0** aunque el código sea Apache-2.0.
- 🔴 **NO prometer «cumplimiento del formato SBOM del CRA»:** el CRA **no nombra formato** y el
  acto de ejecución **no existe**. Lo que se vende es la **decisión de arquitectura**.
- 🔴 **NO contar `microsoft/hve-core` como «agente de VEX de 1.677★»:** las estrellas son del
  repositorio entero y el agente son **dos issues**.

## Pase 38 (2026-12-12) — recetas del plano del mandato de factura electrónica (P081-P084)

## Receta 81 — **La puerta de redistribución: decidir si puedes EMBARCAR el artefacto, y está ejecutada** *(nueva, pase 38 — las cuatro regiones)*

**El problema real del plano.** El artefacto que decide si una factura es legalmente válida existe,
es gratis de leer y **no se puede embarcar**: `OpenPeppol/peppol-bis-invoice-3` no tiene licencia
(582 ficheros, 0 coincidencias) y `ConnectingEurope/eInvoicing-EN16931` es **EUPL-1.2**, recíproca.
Un auditor que lea el campo `license` de la API ve `null` y `NOASSERTION` y concluye lo contrario de
lo que pasa en los dos casos.

**Las piezas, con licencia leída del fichero:**

| Papel | Repo | Licencia | Por qué esta |
|---|---|---|---|
| Motor de validación | [itplr-kosit/validator](https://github.com/itplr-kosit/validator) | **Apache-2.0** (10.173 B) | Ejecuta Schematron y XML Schema; es el validador oficial alemán **y se puede revender** |
| Reglas | `peppol-bis-invoice-3/rules/sch/*.sch` | 🔴 **ninguna** | 2.187 asserciones, 223 códigos `BR-`. **Se CONSUMEN en despliegue del cliente, NO se redistribuyen** |
| Identidad del documento | [invopop/gobl](https://github.com/invopop/gobl) | **Apache-2.0** (11.357 B) | JSON fiscal canónico firmado + conversión a formato nacional |
| Transporte | [phax/phase4](https://github.com/phax/phase4) | **Apache-2.0** (10.173 B) | AS4, que es lo que exigen Peppol y DBNAlliance |
| Puerta | `compose/pase38_einvoice_grant_gate.py` | — | **42 aserciones, 42 en verde** |

**Cómo se conecta, y el paso 3 es el que nadie pone:**

1. `gobl` normaliza el documento del cliente a JSON fiscal firmado.
2. Se emite a UBL/CII EN 16931 y se enruta por `phase4` (AS4) al *access point*.
3. 🔴 **`pase38_einvoice_grant_gate.py` corre en CI sobre CADA dependencia y CADA artefacto de
   reglas, y FALLA CERRADO.** Clasifica por **bytes** del fichero de licencia, nunca por el campo de
   la API: devuelve `PERMITIR` / `CONDICIONAL` / `DENEGAR`. Los artefactos de reglas quedan marcados
   **«consumir en sitio, no empaquetar»**, que es una decisión de arquitectura y hay que tomarla el
   primer día, no en la auditoría legal del tercer mes.
4. El validador se despliega **en infraestructura del cliente**, y el cliente obtiene las reglas de
   la fuente oficial: así quien las usa es el obligado, no el estudio.

⚠️ **Lo que NO se promete: que EUPL-1.2 sea compatible con una licencia de destino concreta. Es una
pregunta jurídica; la puerta devuelve `CONDICIONAL` y nombra la obligación.**

## Receta 82 — **El auditor de licencia de tercera generación: por cláusula operativa y por título, no por nombre** *(nueva, pase 38 — global)*

Las recetas 78 (pase 37) y 171 (`travel` p53) auditaban licencias por mecanismo. **Este pase rompió
las dos**, con tres defectos medidos **en mi propio clasificador**, cazados por el arnés:

1. Un fichero que **ROUTEA** el grant en prosa (`phoss-smp`, 347 B) contiene el nombre
   `mozilla public license` **igual que un MPL real** ⇒ la subcadena no discrimina.
2. **GPL-3.0 nombra a la LGPL** en su apéndice («use the GNU Lesser General Public License
   instead») ⇒ clasifica LGPL por error.
3. **El mismo GPL-3.0 nombra a la AGPL** en su sección 13 ⇒ clasifica AGPL por error.

**Los cinco pasos, en este orden exacto, porque el orden ES la receta:**

1. `search/repositories` con `repo:owner/name` para obtener **`default_branch`** (el `gh api
   repos/{owner}/{repo}` sigue rechazado; **18.ª confirmación**). Aquí importó: `odoo` está en
   `20.0`, `erpnext` y `dolibarr` en `develop`, `invoiceninja` en `v5-stable`, y 6 repos en `master`.
2. Leer **bytes** por `raw.githubusercontent.com` probando **ambas cajas** del nombre y las
   variantes (`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `license`, `LICENSE-MIT`, `COPYING`…).
   **`SAT-CFDI/python-satcfdi` lo tiene en `license` minúscula.**
3. Si no hay nada: **`REUSE.toml`, `.reuse/dep5`, `LICENSES/`** (`travel` p53) y, si sigue vacío,
   **`clone --depth 1` + `find`**, que es lo único que cierra la pregunta. **`curl` por rutas
   adivinadas NO prueba ausencia**: en Peppol BIS, `README.md` daba 404 y el README existe como
   `README.adoc`.
4. 🆕 **Comprobar CLÁUSULA OPERATIVA antes que familia.** Sin
   `permission is hereby granted` / `terms and conditions` / `you may not use this file` / … el
   fichero es **PUNTERO**, diga lo que diga.
5. 🆕 **Decidir la familia por el TÍTULO** (primeros ~120 B normalizados), no por subcadena en todo
   el cuerpo. Si la familia aparece **fuera** del título, devolver marcado **«revisar a mano»**.

**Y el anclaje, ejecutado y no predicho:** MIT → **`1.020 B / fe2a9817987f`**, 6/6 sobre seis
tamaños crudos nuevos. Apache-2.0 → **grant operativo `9.007 B / f87b9863f290`**, 4/4 sobre cuatro
tamaños crudos y **dos variantes de apéndice**. 📌 **La regla va pegada al hash SIEMPRE, y hay que
EJECUTAR la regla ajena antes de citarla: la de `travel` es un no-op sobre estos ficheros.**

## Receta 83 — **El expediente de un mandato: la tabla versionada que hace falta antes de escribir código** *(nueva, pase 38 — EMEA, APAC y LATAM)*

**Por qué.** No hay «la factura electrónica»: hay **(jurisdicción × modelo × umbral × formato ×
fecha)**, y las tres dimensiones cambian por separado. Las fuentes secundarias de este pase **se
contradicen** en Malasia, en la fecha de NF-e, en la de CFDI y en la de publicación de
`EN 16931-1:2026`. Escribir código contra una de ellas es escribir contra una tabla congelada.

**La clave que el expediente necesita**, derivada de los conflictos medidos:
`(jurisdiccion, regimen, modelo, umbral_facturacion, moneda_umbral, formato, sintaxis,
canal, vigente_desde, obligacion: emitir|recibir|ambas, exencion, fuente, grado_fuente)`.

**Las tres filas que demuestran por qué cada campo existe:**

- **`obligacion`**: Alemania **recibir desde 2025-01** y **emitir desde 2027-01** (>€800 k) y
  2028-01 el resto. Un solo campo «fecha del mandato» pierde el proyecto: **recibir y emitir son
  dos entregables con dos años de distancia.**
- **`umbral_facturacion`**: India **5 crore**; Malasia por tramos **y con exención permanente por
  debajo de RM 1 M según una fuente, y aplazamiento a 2028 según otra** ⇒ el campo necesita
  `grado_fuente` al lado, o el conflicto se pierde al compilar.
- **`modelo`**: *clearance* (Brasil, México, India, Malasia, Italia) vs red de 4 esquinas (Peppol,
  DBNAlliance). **No es un detalle de integración: en *clearance* la factura NO EXISTE legalmente
  hasta que la autoridad la valida, así que el diagrama de estados del producto es otro.**

**Se monta sobre:** `gobl` (Apache-2.0) para el documento canónico y `aureuserp` (MIT) o `odoo`
(LGPL-3.0) como sistema emisor, según la Receta 84.

## Receta 84 — **La decisión de licencia se toma en el tier de PLATAFORMA, el primer día** *(nueva, pase 38 — las cuatro regiones)*

**El hecho medido que la ordena:** la capa de formato es permisiva en todos los casos (`gobl`
Apache-2.0, `josemmo/einvoicing` MIT, `horstoeko/zugferd` MIT, `mustangproject` Apache-2.0), así que
**no restringe nada**. El tier de plataforma, en cambio, **es copyleft en cuatro de cinco**:

| Si el entregable es… | Plataforma | Licencia | Consecuencia |
|---|---|---|---|
| **producto cerrado revendible** | [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp) | **MIT** (1.077 B) | 🟢 **La única zona de aterrizaje permisiva grande del tier (12.431★)** |
| servicio operado, cliente titular | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** (43.529 B) | ⚠️ Módulos de localización fiscal por país: la vía más corta a multi-región |
| servicio operado, APAC | [frappe/erpnext](https://github.com/frappe/erpnext) + [india-compliance](https://github.com/resilient-tech/india-compliance) | **GPL-3.0** | ⚠️ Cubre IRP, GST y e-way bill de India |
| ⛔ **nunca** | [invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja) | 🔴 **ELv2** (3.891 B) | **Fuente disponible: prohíbe ofrecerlo como servicio gestionado, que es el modelo del estudio** |

⇒ 📌 **Orden de decisión invertido respecto de la intuición: primero la licencia de la PLATAFORMA
(que fija qué puede entregarse), después el formato (que no restringe), y nunca al revés.** Correr
la Receta 81 sobre el candidato **antes** de la primera demo: `invoiceninja` tiene 3.891 B de
licencia, así que «¿tiene licencia?» responde «sí» y la pregunta correcta es «¿qué permite?».

## Method notes added 2026-12-12 (pase 38)

- 🔴 **PROHIBIDO `OR` CON OPERANDO MULTIPALABRA EN `search/repositories`.** `A OR B C` devuelve
  exactamente lo que devuelve `C`: `DBNAlliance OR DBNA einvoice` = **1.222** = `einvoice`, cuando
  `DBNAlliance` = **4**. **305× sobreestimando.** Control positivo: con operando derecho de un token
  (`DBNAlliance OR zzqqxx` = 4) el `OR` sí funciona.
- 🔴 **NUNCA DECLARAR UN PLANO VIRGEN POR EL TÉRMINO EN PROSA.** `huella energética` = **0** y el
  plano estaba saturado (`PUE` **36**). **Censar acrónimos y nombres de repo**, que es como esta KB
  escribe. Nueve anclas por plano, no una.
- 🔴 **`curl` POR RUTAS ADIVINADAS NO PRUEBA AUSENCIA DE LICENCIA.** `clone --depth 1` + `find`. Y
  un **404 de `README.md` no prueba rama equivocada**: puede ser `README.adoc`.
- 🥇 **EJECUTA LA REGLA AJENA ANTES DE CITARLA.** La regla publicada junto al anclaje MIT de
  `travel` es un no-op sobre estos ficheros; la constante es correcta. **Una regla mal descrita con
  constante buena se propaga sin que nadie lo note.**
- 🥇 **AL SELLAR UN ORDEN, EXIGIR SEPARACIÓN MÍNIMA.** `P38-8` falló por **2,4%** (`ZUGFeRD` 842 vs
  `peppol` 822): un orden entre poblaciones de tamaño casi igual es una moneda, no una predicción.
- 🥇 **SE PUEDE PREDECIR DÓNDE ESTÁ LA LEY; NO QUIÉN ESCRIBE EL CÓDIGO.** 4/4 en las formas sobre
  geografía del deber; 0/2 en las formas sobre qué eje ordena la licencia.
- ✅ **LEER SIEMPRE LA FILA DE UN TÉRMINO DE CONTROL.** `tax document identity reconciliation` = 1,
  y la fila (`GoldstonianConcordanceBible/402`) está **fuera del plano**: coincide por palabras
  genéricas dentro de un README de ~15 KB. **El 1 no era un hallazgo, y sólo leyendo se sabe.**

## Anti-patterns added 2026-12-12 (pase 38)

- ⛔ **Prometer un validador de facturas que EMPAQUETE el Schematron de Peppol.** No hay concesión:
  582 ficheros, cero ficheros de licencia. Se consume en sitio o no se consume.
- ⛔ **Tratar `NOASSERTION` como «sin licencia».** En este pase significó **EUPL-1.2** (recíproca,
  artefactos de la Comisión Europea), **WTFPL**, **LGPL-3.0** (`odoo`, 56.453★) y **ELv2** (fuente
  disponible). **Cuatro cosas distintas, y una de ellas es copyleft.**
- ⛔ **Clasificar una licencia buscando su nombre por subcadena.** GPL-3.0 nombra a la LGPL y a la
  AGPL dentro de su propio texto.
- ⛔ **Vender «preparación para el mandato» en LATAM.** Brasil lleva ~20 años con NF-e y México con
  CFDI desde 2014: **el encargo es operar un régimen vigente** (y absorber las cinco oleadas CBS/IBS
  de 2026-08 a 2027-01), no prepararse para uno futuro. **Séptima vez que la flota se caza con la
  forma de LATAM, y la primera en que la forma era la CONTRARIA.**
- ⛔ **Vender «adopción de open source» en Norteamérica para este plano.** Son **4 repos** con techo
  **1★** y tres de cinco a 0★: ahí se construye, no se adopta.
- ⛔ **Elegir el formato antes que la plataforma.** El formato no restringe (todo permisivo); la
  plataforma decide qué se puede entregar.

## Pase 39 (2026-12-13) — recetas del plano de la función de seguridad definida por software (P085-P088)

## Receta 85 — **La puerta de instrumento de censo: decidir si un término puede publicar un total o un cero, y está ejecutada** *(nueva, pase 39 — global)*

**El problema.** Esta KB publica totales de GitHub y, sobre todo, publica **ceros**. Un cero falso
es el peor dato posible: parece cobertura. El pase 38 documentó un cero falso (`huella energética`
= 0 cuando el plano valía 36 bajo `PUE`); `travel` corrigió al revés (*«el número del instrumento
es el único discriminador»*). **Este pase midió que el número también miente, en la otra
dirección.**

**La receta, en orden.**

1. **Clasifica el término**: `QUOTED_PHRASE` · `NUMERO` · `NOMBRE` · `PALABRA`.
2. **Si es un NÚMERO, prueba la invariancia de separador** con ≥2 escrituras, **incluida una
   INVERTIDA**: `2023/1230`, `2023-1230`, `2023 1230`, `1230/2023`. Si los cuatro totales
   coinciden, el buscador descarta separador **y orden**: la consulta es una bolsa de tokens.
3. **Mide la precisión en el top-k a mano** (k = 4–8). Umbral **0,50**.
4. **Si la precisión < 0,50, NO PUBLIQUES SU TOTAL.** Publica el total de la frase y usa el número
   sólo para **cobertura**, verificando fila por fila.
5. **Corre SIEMPRE las dos sondas y une.** La frase es alta precisión / baja cobertura; el número
   es baja precisión / **alta cobertura**.
6. **Para un cero, valida el instrumento aparte** con 2 controles positivos reales y 2 negativos
   **inventados e impronunciables**.

**Ejecutable:** `compose/pase39_censo_instrument_gate.py` (**22 aserciones, 22 ok**) y
`compose/pase39_censo_instrument_gate_test.py` (**43 aserciones, 43 ok**), sin red, contra
`compose/pase39_snapshot_censo.json`. El umbral está probado por los dos lados (0,50 pasa,
0,33 no) y `mejor_instrumento()` **lanza `LookupError` en vez de devolver basura** cuando ningún
candidato es fiable: **la ausencia de instrumento se DECLARA, no se rellena.**

```python
from pase39_censo_instrument_gate import evaluar, mejor_instrumento, separador_es_ignorado
assert separador_es_ignorado({"2023/1230": 37, "1230/2023": 37})   # bolsa de tokens
evaluar("2023/1230", total=37, relevantes=1, k=6).fiable           # -> False
evaluar("13849",      total=83, relevantes=4, k=6).fiable          # -> True  (token raro)
mejor_instrumento([...])  # LookupError si no hay ninguno fiable
```

## Receta 86 — **El gradiente de la fecha: fechar un tier por su distribución de CREACIÓN, no por su total** *(nueva, pase 39 — las cuatro regiones)*

**Lo que corrige.** La flota venía preguntando *«¿la fecha crea el tier?»* como un **booleano**.
Este pase mide que es una **DISTANCIA**, y da el procedimiento para medirla.

1. Fija la **fecha de aplicación** del deber (aquí 2027-01-20).
2. Recupera el tier **uniendo las dos sondas** (receta 85) y **verifica a mano** cada fila.
3. Pide `created_at` de cada repo y calcula **T− en semanas** respecto a la fecha.
4. **Histograma por mes.** Si crece monótonamente hacia el plazo, la fecha es un **gradiente**.
5. **Mide la adopción aparte** (estrellas). **Lo que distingue un tier anticipatorio de un mercado
   es que tiene repos y no tiene usuarios.**

**Medición de este pase (20 repos reales):**
2024-11 **1** · 2025-05 **1** · 2026-03/04/05 **1·1·1** · 2026-08 **2** · 2026-10 **3** ·
2026-11 **3** · **2026-12 (13 días) 7**. **10 de 20 en las últimas 5 semanas; 4 el mismo día
(2026-12-11, T−6 semanas), de 4 propietarios con 4 estados de licencia distintos.**
**Techo 9★. 19 de 20 a CERO estrellas.**

📌 **Cómo se usa comercialmente:** a T−6 semanas el tier está **lleno de repos y vacío de
usuarios**. Eso no es «mercado maduro» (no hay adopción) ni «no hay nada» (hay 20 implementaciones
que leer). **Es la ventana en la que un estudio puede definir la referencia del sector**, porque
nadie ha ganado todavía y el plazo garantiza demanda.

## Receta 87 — **Envolver el gratis-cerrado en vez de reimplementarlo** *(nueva, pase 39 — EMEA y APAC)*

**El patrón, medido:** `iso13849` devuelve **5 repos en todo GitHub**, porque el cálculo ya lo
regala **SISTEMA**, la herramienta **gratuita pero CERRADA** del IFA alemán. De las piezas que hay,
**tres son envoltorios y cero son reimplementaciones**:

| Envoltorio | Repo | Licencia | Vía |
|---|---|---|---|
| **MCP** | [samy-cr/sistema-mcp](https://github.com/samy-cr/sistema-mcp) | **MIT** | Servidor MCP: el agente genera y comprueba proyectos SISTEMA |
| **Nube** | [ntexier-belenos/Sistema-Cloud](https://github.com/ntexier-belenos/Sistema-Cloud) | **MIT** | Plataforma web tipo SISTEMA |
| **Generador de entrada** | [Allen-Mai/Sistema-automodel](https://github.com/Allen-Mai/Sistema-automodel) | 🔴 **NONE** | Genera ficheros que SISTEMA 3.0.4 abre, desde descripción estructurada. **En chino** |

**Cómo montarlo:** describe la función de seguridad en estructura propia → genera el proyecto nativo
(`Sistema-automodel`) → calcula lo barato en abierto y auditable (`tsadi/iso13849-pl-calc`:
`PLr`, `MTTFd` desde `B10D`, `DCavg`, `CCF`) → **expón las dos cosas al agente por MCP**
(`sistema-mcp`) → y **deja la firma al ingeniero**, porque el número que vale es el que él avala.

🔴 **El hueco que ningún envoltorio tapa, y es el encargo:** la calculadora abierta **declara ella
misma** que no cubre **fallos sistemáticos**, **el software de la función de seguridad
(ISO 13849-1 cl. 4.6)**, **la exclusión de fallos** ni **la validación de ISO 13849-2**. ⇒ **Justo
lo que el Reglamento de 2027 vuelve obligatorio para el software es lo que nadie calcula en
abierto.**

## Receta 88 — **La decisión de embarque de la capa de ejecución, tomada el primer día** *(nueva, pase 39 — las cuatro regiones)*

**El dato que fuerza la decisión:** en la capa que **ejecuta** la función de seguridad, **6 de las 7
cabezas son GPL** (`OpenPLC_v3` GPL-3.0 1.588★, `OpenPLC_Editor` **GPL-2.0** 580★,
`openplc-runtime` GPL-3.0 492★, `beremiz` GPL-3.0 475★, `openplc-editor` GPL-3.0 472★, `GRFICSv3`
GPL-3.0 321★). **Lo único permisivo es `EthernetIp*` (Apache-2.0, un propietario) y `open62541`
(MPL-2.0).**

**El árbol de decisión, con su consecuencia escrita:**

| Si el entregable… | Entonces | Coste |
|---|---|---|
| se **entrega como servicio** | usa `OpenPLC`/`Beremiz` sin más | ninguno; el GPL no se dispara |
| se **embarca cerrado** | `EthernetIp*` (Apache-2.0) o `open62541` (**MPL-2.0 = copyleft DE FICHERO**: enlazable si no modificas sus ficheros) | menos madurez, 20★ frente a 1.588★ |
| **debe** usar OpenPLC y cerrarse | frontera de **proceso** separado, no de biblioteca | arquitectura más pesada; revisión legal obligatoria |
| vende **expediente**, no binario | `openconformity` (EUPL-1.2) como **referencia, NO embarcada** + los MIT/Apache del tier | ninguno, y es la vía con menos riesgo |

⚠️ **La versión de licencia cambia DENTRO del mismo proyecto** (`OpenPLC_v3` es GPL-3.0 y
`OpenPLC_Editor` es **GPL-2.0**, que son incompatibles entre sí en una dirección). **Hay que leer
la licencia POR REPO, no por proyecto.** Confirma la receta 84 del pase 38 en un plano nuevo.

## Method notes added 2026-12-13 (pase 39)

- **Corre las dos sondas.** Frase (alta precisión, baja cobertura) **y** número (baja precisión,
  **alta cobertura**). Con la frase sola habría publicado 13 repos; uniendo y verificando salen
  **20**. Declara la precisión de cada sonda.
- **Prueba la invariancia de separador con una variante INVERTIDA.** `1230/2023` = `2023/1230` = 37
  es la prueba de una sola llamada de que la consulta es una bolsa de tokens sin orden.
- **Las comillas compran ADYACENCIA, no ortografía.** 37 → 21 (`"2023/1230"`) → 7
  (`"EU 2023-1230"`). El separador se descarta también dentro de comillas.
- **Deduplica por NOMBRE antes de contar descripciones.** Contar líneas pre-dedup **fabrica
  enjambres**: a mí me inventó uno ×3 que era un repo visto desde tres consultas.
- **Enjambre ≠ sucesión.** Misma descripción **+ misma licencia + fechas contiguas** = enjambre.
  Misma descripción **+ licencia DISTINTA** = linaje de proyecto; borrar una fila destruye dato.
- **Publica la constante de licencia con FUNCIÓN + PARÁMETROS + CONSTANTE.** `join=' '` da
  `1.020 B / fe2a9817987f`; `join='\n'` da **la misma longitud** con `ee796286d939`.
  **La longitud no identifica la implementación.**
- **Un control negativo tiene que ser impronunciable como proyecto real.** La corrección de
  `travel` funciona: 3/3 ceros, y la cláusula de inmedibilidad aguanta por primera vez en 4 pases.
- **Para contar ficheros de un repo hay que CLONAR**: `repos/{owner}/{repo}/git/trees` sigue
  REFUSADO (`G39-7`), igual que en `travel`.
- 🔴 **`git ls-remote --exit-code` NO distingue «no existe» de «existe y está vacío»** (modo #86).
  `--exit-code` falla si no hay refs, y un repo creado y nunca empujado no tiene ninguna. **Usa
  `git ls-remote` SIN `--exit-code`: `rc=0` = existe, `rc=128` = no existe**, y mira `size`/refs
  para saber si tiene contenido. Crítico en un tier anticipatorio, que es donde viven los vacíos.
- 🔴 **No midas el código de salida de un comando ENTUBADO.** `git ... | head; echo $?` devuelve el
  estado de `head`. Me hizo creer que un repo estaba vivo cuando el bucle decía, con razón, que no.
- 🔴 **LA INSENSIBILIDAD A CASO DEBE SER POR TOKEN, NO GLOBAL — corrección a `travel` descubierta
  en la auditoría de este pase.** `travel` ordenó que *«los tests de texto deben ser INSENSIBLES A
  CASO»*. Aplicado literalmente, el detector de placeholders dio **16 FALSOS POSITIVOS** en esta
  KB: **`todo` es una palabra española corrientísima** («todo lo legal», «en todo GitHub», «todo-o-
  nada») y colisiona con el token inglés `TODO`. ⇒ 📌 **`TODO`, `TBD`, `FIXME` y `XXX` sólo valen
  en MAYÚSCULAS; `lorem ipsum`, `coming soon` y `por determinar` sí van insensibles.** Con la
  corrección: **0 tokens de relleno**, y la contraprueba confirma que sigue pillando un `TODO` real
  y ya no marca «esto es todo lo que hay». **Una regla de higiene heredada de una KB en inglés
  puede ser ERRÓNEA en una KB en español: hay que re-probarla, no adoptarla.**
- 🔴 **Y LA EXCLUSIÓN DE AUTO-REFERENCIA TIENE QUE SER DE ÁMBITO PÁRRAFO, NO LÍNEA.** `travel`
  ordenó *«el detector de placeholders debe EXCLUIR la auto-referencia»*. Con ámbito de LÍNEA me
  dejó **2 falsos positivos**: esta misma nota nombra `TODO` y `lorem ipsum` como ejemplos, y la
  palabra que la exculpa («detector», «placeholder») había caído en **otra línea del mismo párrafo**
  por el plegado de texto. ⇒ 📌 **Agrupa las líneas añadidas en párrafos (contiguas no vacías) y
  aplica la exclusión al PÁRRAFO. Con ámbito párrafo: 0 de 0.** Un detector que se dispara con su
  propia documentación acaba desactivado por quien lo mantiene, que es el peor final posible.

## Anti-patterns added 2026-12-13 (pase 39)

- 🔴 **Publicar el total de un número sin medir su precisión.** `NR-12` = **447** y **cero filas
  del plano**: el techo es un *upscaler* de vídeo. `1910.212` = 36, cero reales. `PFHd` = 13, cero
  reales. Tres totales que habrían sido tres mentiras.
- 🔴 **Declarar un plano virgen (o un tier vacío) con una sola sonda.** Y al revés: **declararlo
  poblado** sin verificar fila por fila — 36 de los 37 de `2023/1230` son docencia universitaria.
- 🔴 **Leer un tier anticipatorio como un mercado.** 20 repos y 19 a 0★ no es demanda demostrada;
  es gente posicionándose antes de un plazo.
- 🔴 **Modelar una fecha de aplicación como una PUERTA.** Mi `P39-1` lo hizo y falló: el tier
  existía seis semanas antes. Es un **gradiente**, y se mide con `created_at`.
- 🔴 **Suponer que una regla heredada se transfiere.** La doble licencia de *skills* de `travel`
  **no se reprodujo** (241 ficheros, 91,3% prosa, un único MIT). Lo que se hereda es el
  **procedimiento**, no la conclusión. Y el guion de `2023-1230` **no** escondía nada: lo iba a
  publicar y era falso.
- 🔴 **Embarcar la capa de ejecución sin mirar la licencia POR REPO.** `OpenPLC_v3` es GPL-3.0 y
  `OpenPLC_Editor` es GPL-2.0.
- 🔴 **Tomar `NOASSERTION` por «sin licencia».** Séptima y octava confirmación del pase:
  `profisafe-telegram-stack` y **`odoo/odoo`**, que es LGPL-3.0 y mueve 56.460★.

## Receta 89 — **La auditoría de dependencia del día cero: tres preguntas, un `git`, ninguna API** *(nueva, pase 40 — las cuatro regiones)*

**Para qué.** Un cliente va a construir sobre un repositorio y pregunta «¿esto va a seguir vivo?».
El pase 40 demostró que **la respuesta honesta el día cero es «no se puede saber»** (hallazgo 248),
pero también que hay **tres lecturas baratísimas** que acotan el riesgo. Ninguna necesita la API de
GitHub, ninguna ejecuta código del tercero, y las tres juntas son un minuto de trabajo.

```bash
# 0) Clon sin un solo byte de codigo ajeno en disco.
git clone --filter=blob:none --no-checkout https://github.com/OWNER/REPO /tmp/x

# 1) ¿El dueño se autodeclara? (la UNICA senal ex ante que funciona, hallazgo 249)
#    APNIC escribe -demo en 8 de 8 de sus repos de RPKI. RIPE, NLnet Labs y NIC Mexico, en 0.
echo "REPO" | grep -qiE '(^|[-_])(demo|example|sample|poc|sandbox|toy)([-_]|$)' \
  && echo "AUTODECLARADO DEMOSTRADOR: no lo opera su dueno"

# 2) ¿Que anos declara su propia licencia? (hallazgo 250: acerto 3 de 3)
git -C /tmp/x cat-file blob HEAD:LICENSE 2>/dev/null | grep -iE 'copyright.*[0-9]{4}'
#    rpki-validator dice "2010-2012" y lo archivaron en 2021. Lo dijo nueve anos antes.

# 3) ¿A quien va dirigido su aparato? (hallazgo 251 — NO su presencia, su DESTINATARIO)
C3=$(git -C /tmp/x log --reverse --format=%H HEAD | sed -n 3p)
git -C /tmp/x ls-tree -r --name-only "$C3" | grep -vE '(^|/)(vendor|node_modules|third_party)/'
#    PROPIO   = CI privada + compose con servicios reales + metricas  -> rpki-core, vivo
#    EXTRANOS = Dockerfile(.prod) y nada de monitorizacion            -> cfrpki, archivado
```

**La pregunta que SÍ decide, y que no es del día cero:** `search/code` con
`q="<SIMBOLO.DE.PAQUETE>" user:<DUEÑO>` ⇒ **¿importa alguien más del propio dueño este símbolo?**
`net.ripe.rpki.commons` = **630 ficheros en 2 repos**; `net.ripe.certification.validator` = **0**.
⚠️ **Por NOMBRE el repositorio muerto puntúa 12 y por SÍMBOLO puntúa 0: censar por nombre miente.**
📌 **Lo que se le dice al cliente: «el día que eliges la dependencia no hay auditoría que te salve;
lo que te salva es depender del servicio, no del repositorio publicado al lado».**
Ejecutable con 24 controles: `compose/pase40_senal_exante_gate.py`.

## Receta 90 — **La pila de seguridad de enrutamiento con la frontera de licencia dibujada** *(nueva, pase 40 — las cuatro regiones)*

**Para qué.** Una oferta de «seguridad de enrutamiento» para un operador, un IXP o una empresa con AS
propio. **La frontera de licencia cae justo en medio de la arquitectura y hay que dibujarla antes de
firmar**, no después.

| Capa | Qué poner | Licencia | ¿Embarcable en producto cerrado? |
|---|---|---|---|
| Fuente de verdad | [`netbox-community/netbox`](https://github.com/netbox-community/netbox) · [`peering-manager/peering-manager`](https://github.com/peering-manager/peering-manager) | **Apache-2.0** | ✅ |
| Validación (RP) | [`NLnetLabs/routinator`](https://github.com/NLnetLabs/routinator) **BSD-3** · [`NICMx/FORT-validator`](https://github.com/NICMx/FORT-validator) **MIT** | **permisiva** | ✅ |
| Alimentación a router | [`bgp/stayrtr`](https://github.com/bgp/stayrtr) · [`NLnetLabs/rtrtr`](https://github.com/NLnetLabs/rtrtr) | **BSD-3** | ✅ |
| Firma (CA delegada) | [`NLnetLabs/krill`](https://github.com/NLnetLabs/krill) | 🟠 **MPL-2.0** | ⚠️ fichero a fichero: **se despliega al lado, no se integra** |
| Vigilancia | [`nttgin/BGPalerter`](https://github.com/nttgin/BGPalerter) | **BSD-3** | ✅ |
| **Aplicación del filtro** | [`FRRouting/frr`](https://github.com/FRRouting/frr) · [`CZ-NIC/bird`](https://github.com/CZ-NIC/bird) · [`inex/IXP-Manager`](https://github.com/inex/IXP-Manager) · [`pierky/arouteserver`](https://github.com/pierky/arouteserver) | 🔴 **GPL** | ❌ **se opera, no se embarca** |
| Acreditación MANRS | [`manrs-tools/manrs-ixp-validation-tool`](https://github.com/manrs-tools/manrs-ixp-validation-tool) | 🔴 **SIN LICENCIA** | ❌ **sin derechos** |

📌 **La regla de arquitectura en una frase: lo que DECIDE es permisivo y lo que APLICA es copyleft.**
Todo lo que calcula «esta ruta es inválida» se puede meter en un producto; **el proceso que la
rechaza, no.** ⚠️ **Y el ajuste que nadie hace: `FORT` valida ASPA desde la 1.7.0 pero su versión de
RTR por defecto es 0 — el router no recibe ASPA hasta que alguien toca esa opción.**

## Receta 91 — **Nunca publicar «adopción» sin decir de qué lado del contrato** *(nueva, pase 40 — las cuatro regiones, y obligatoriamente desagregada)*

**Para qué.** Es el error más caro y más fácil de este plano, y es trasladable a cualquier norma con
dos partes obligadas. **«Adopción de RPKI» nombra dos deberes distintos de dos actores distintos, y
ordenan las regiones AL REVÉS** (hallazgo 254).

| | **PUBLICAR** (cobertura ROA) | **HACER CUMPLIR** (ROV) |
|---|---|---|
| **Quién tiene el deber** | el **titular** del prefijo | el **operador** que recibe la ruta |
| **Qué cuesta** | un formulario en el portal del RIR | un validador, un RTR y **riesgo de cortar tráfico** |
| **Norteamérica (ARIN)** | 🔴 **56,5 %, la última** | 🥇 **61,3 %, la primera** |
| **EMEA (RIPE)** | 🥇 **82,1 %** | 35,3 % |
| **APAC (APNIC)** | 80,1 % | 🔴 **13,2 %, la última** |
| **LATAM (LACNIC)** | 74,5 % | 🔴 **13,9 %** |

**Procedimiento, en tres pasos y sin excepción:**
1. **Nombrar el lado** antes de la cifra: «cobertura de publicación» o «aplicación de validación».
   Nunca «adopción» a secas.
2. **Dar la fuente con su fecha y su grado.** Aquí: cobertura = Observatorio RPKI de Georgia Tech,
   instantánea **2026-11-01** (grado B+); ROV por RIR = **una diapositiva de APNIC** de febrero de
   2026 (grado B−). **Y declarar el conflicto abierto: Hurricane Electric da 42,5 % donde Georgia
   Tech da 56,5 % para ARIN — 14 puntos sin reconciliar.**
3. **Publicar las dos columnas o ninguna.** Una sola columna, en este plano, **invierte el ranking**.

📌 **Generalización, que es lo que hay que llevarse a otro vertical: en toda norma con dos partes
obligadas, la métrica barata mide a la parte a la que le sale barato cumplir.** Por eso la cobertura
va al 72,8 % global y la validación se queda en el 26,6 %: **publicar un ROA es un formulario;
filtrar es arriesgarse a cortarle el servicio a un cliente.**


## Receta 92 — **La decisión de `schema_url` del día uno: emitir el nombre, NO fijar la dirección** *(nueva, pase 41 — las cuatro regiones)*

**Problema que resuelve.** Un cliente quiere observabilidad de agentes y pregunta si adoptar «las
convenciones de OpenTelemetry». La respuesta correcta tiene dos mitades y **casi nadie separa las
dos**, porque el nombre del atributo es idéntico a los dos lados de la mudanza del 2026-05-05.

**Qué se monta, con repos y licencias reales:**

1. **Emite los nombres** — `gen_ai.system`, `gen_ai.operation.name`, `gen_ai.invoke_agent`,
   `gen_ai.evaluation.result`. Son estables **como cadenas** y los tres instrumentadores mayores ya
   los emiten (**31 · 29 · 12 ficheros**).
   - Python/genérico: `github.com/traceloop/openllmetry` (Apache-2.0, 11.356 B / `43070e2d4e53`)
   - Python/evaluación: `github.com/Arize-ai/openinference` (Apache-2.0, mismo hash)
   - Sin tocar el código del agente: `github.com/open-telemetry/opentelemetry-ebpf-instrumentation`
     (Apache-2.0, 652★)
   - Pasarela: `github.com/agentgateway/agentgateway` (Apache-2.0, 11.309 B / `e404eaa16805`)
2. 🔴 **NO fijes todavía el `schema_url` nuevo.** La dirección destino manda fijar
   `https://opentelemetry.io/schemas/semconv-genai-dev/0.2.0-unreleased`: **`-dev` en la ruta y
   `-unreleased` en la versión**, con **1 sola etiqueta** (`v0.1.0`, 2026-11-21) y
   **`stability: development` en 279 de 279** atributos del modelo.
3. **Deja el punto de cambio aislado en UNA constante.** Una sola línea en un módulo de
   configuración, no esparcida por cada instrumentación. Cuando el destino publique una identidad
   sin `-dev`, el cambio es de un carácter.
4. **Genera, no escribas a mano.** `github.com/open-telemetry/weaver` (Apache-2.0, 555★) convierte
   el modelo YAML en código y documentación: cuando el modelo se mueva, se regenera.

**Cómo se cablea, en una frase:** el agente emite atributos `gen_ai.*` vía `openllmetry` o
`openinference`; el colector los recibe por OTLP; **el `schema_url` queda en una constante propia
del cliente, apuntando hoy a la versión del repositorio de ORIGEN**, y la migración es un cambio de
configuración el día que el destino deje de marcarse a sí mismo como provisional.

**Por qué es defendible ante un comité:** no es una opinión. **279 de 279 atributos declaran
`development`** y la propia URL de esquema contiene su provisionalidad. **Se puede leer en treinta
segundos con `git grep`.**

🔴 **Antipatrón concreto, y se ve en el censo:** pinchar el `schema_url` nuevo «para ir por
delante». De **51 ficheros** que lo fijan en todo GitHub, **3 de los 4 ocupantes con código son de
`open-telemetry` mismo**. **Ir por delante aquí significa ir acompañado sólo por el autor del
estándar.**

## Receta 93 — **La auditoría de licencia POR DIRECTORIO, que ninguna API puede hacer por ti** *(nueva, pase 41 — las cuatro regiones)*

**Problema que resuelve.** «¿Podemos embarcar esto?» respondido con el `spdx_id` de la API de
GitHub. Este pase midió **3 de 3** casos en que ese campo está mal, **en ambas direcciones**.

**El procedimiento, cuatro pasos, sin ejecutar nada de terceros:**

1. **Existe** → `git ls-remote --symref https://github.com/<owner>/<repo> HEAD`.
   (🔴 `curl` contra `github.com` da **HTTP 403** en esta sesión; `gh api repos/*/*` da **403**.)
2. **Clona sin traer código** → `git clone --filter=blob:none --no-checkout`.
3. **Abre el fichero** → `git cat-file -p HEAD:LICENSE`, o
   `raw.githubusercontent.com/<owner>/<repo>/<rama>/LICENSE` si el blob tarda.
   **Publica longitud Y `sha256₁₂` juntos, y di por qué canal mediste** (los dos canales discrepan
   en 1 byte por el salto de línea final).
4. **Clasifica por CLÁUSULA y por ALCANCE, no por título ni por API:**
   - **Familia** = la concesión («Permission is hereby granted» → MIT; «Apache License» →
     Apache-2.0; «Permission to use» → ISC). **Nunca el título**: hay MIT sin la línea «MIT
     License», y BSD-3 contiene «All rights reserved» sin contener «BSD».
   - 🥇 **Alcance** = ¿el texto dice «Portions of this software are licensed as follows» o «All
     content that resides under …»? **Si reparte por directorio, la familia sola es una respuesta
     FALSA.**

**Ejecutable, heredado y probado:** `compose/pase41_alcance_licencia_gate.py` (hereda
`familia_licencia()` del pase 40 **sin reescribirla**) + `..._test.py` (**30 aserciones**).
`python3 -I compose/pase41_alcance_licencia_gate.py compose/pase41_snapshot_mudanza.json`.

**Los cuatro casos reales que justifican la receta:**

| Repo | API | Fichero | Veredicto de embarque |
|---|---|---|---|
| `NousResearch/hermes-agent` | `NOASSERTION` | MIT (1.539 B) | ✅ **Embarcable** — la API lo infravalora |
| `langfuse/langfuse` | `NOASSERTION` | MIT **fuera de `ee/`** (1.645 B / `22c28d0d0bb1`) | ⚠️ **Desplegable, NO embarcable sin leer `ee/LICENSE`** |
| `langgenius/dify` | `NOASSERTION` | Apache-2.0 **modificada** (1.800 B) | 🔴 **No tratar como Apache-2.0** |
| `microsoft/autogen` | `CC-BY-4.0` | *Attribution 4.0 International* (18.649 B) | 🔴 **Licencia de contenido sobre código: sin concesión de patentes** |

## Receta 94 — **Fechar una dependencia por lo que PUBLICA, no por lo que APARENTA** *(nueva, pase 41 — las cuatro regiones)*

**Problema que resuelve.** Elegir dependencia por «lleva años, es maduro». Este pase midió un
repositorio que **aparenta 7 años y 7 meses** y cuyo contenido lleva **7 meses** en esa dirección:
`open-telemetry/semantic-conventions-genai` tiene raíz **2019-05-01 `8d5beeab` `ys@uber.com`**,
**la misma raíz que el repositorio del que se separó**.

**Las tres preguntas, por orden de rentabilidad, todas por canal `git`:**

1. 🥇 **¿Cuántas veces ha publicado?** `git ls-remote --tags <url> | grep -c refs/tags`.
   **Destino = 1. Origen = 28.** Es la señal más barata y la más informativa de todo el pase.
2. **¿Su raíz es compartida?** `git log --format='%H %ad %ae' --date=short | tail -1` en los dos
   repositorios. **Si el SHA coincide, la «edad» es heredada y no significa nada.**
3. **¿Su identificador se marca a sí mismo?**
   `git grep -oE 'https?://[^ ]*schemas?/[^ ]*' HEAD`. **Si contiene `-dev`, `draft` o
   `unreleased`, el propio artefacto te está diciendo que no lo pinches.**

**Regla para la propuesta, en una línea que un cliente entiende:** **«No preguntes cuándo nació el
repositorio; pregunta cuántas veces ha publicado. Éste tiene 802 commits y una sola etiqueta: no es
un proveedor de dependencias, es un documento en obras.»**

## Method notes added 2026-12-14 (pase 41)

- **Unidades declaradas ANTES de contar:** censo de código = **FICHEROS**; censo de nombres =
  **REPOSITORIOS**; estrellas = **ESTRELLAS**; atribución = **COMMITS atribuibles**. 🔴 **FICHEROS y
  REPOSITORIOS no son conmensurables y ningún ratio los mezcla en este pase.** El único ratio
  publicado (**166×**, 8.480 → 51) es **FICHEROS contra FICHEROS**.
- **Toda ausencia con denominador y unidad:** «0 de 190 commits atribuibles», «0 de 279
  declaraciones de estabilidad», «0 de 3 del par excluyente». La puerta lo comprueba como código.
- **El canal de toda longitud, declarado** (obligación 17): `git ls-tree --long` y `curl | wc -c`
  difieren en **1 byte** por el salto de línea final que se come la shell.
- **Cero código de terceros ejecutado**, vigésimo octavo pase consecutivo: clones
  `--filter=blob:none --no-checkout`, lectura por `git cat-file` y por `raw.githubusercontent.com`.

## Anti-patterns added 2026-12-14 (pase 41)

- 🔴 **Censar una mudanza por el nombre del atributo.** `gen_ai.system` es la misma cadena a los dos
  lados: el censo por nombre es **ciego por construcción**. Censa el `schema_url`.
- 🔴 **Leer `total_count` como adopción.** 8.480 ficheros resultaron ser, en su cabeza, archivos de
  *trending scrapers*, notas y READMEs.
- 🔴 **Creer al `spdx_id`.** 3 de 3 `NOASSERTION` abiertos estaban mal clasificados.
- 🔴 **Publicar una longitud de licencia sin su hash.** Apache-2.0 lleva ya **cuatro longitudes
  distintas** medidas por esta flota (11.965 · 11.357/11.356 · 11.358 · 11.309 B).
- 🔴 **Usar la fecha del primer commit como edad** sin comprobar si la raíz es heredada.
- 🔴 **Escribir una fila con licencia sin verificar para llegar al mínimo de cinco.** `block/goose`
  se quedó fuera por eso. **Menos filas reales siempre ganan.**

## Receta 95 — **El lazo RUA→política: cerrar el único bucle que el plano entero deja abierto** *(nueva, pase 42 — las cuatro regiones)*

**Por qué existe.** Medido en este pase: de **54 + 13 repositorios** que se autodeclaran agentes de
correo, **CERO cambian una política publicada**. Todos escanean e informan. **La decisión
`p=none → p=quarantine → p=reject` es humana en el 100 % del plano**, y es exactamente la decisión
que da miedo porque **mal hecha corta correo legítimo**.

**Las piezas, todas verificadas por `ls-remote` y todas PERMISIVAS ⇒ el entregable puede ser
cerrado:**

| Paso | Pieza | Licencia (canal) | Qué aporta |
|---|---|---|---|
| 1. Ingesta | [`domainaware/parsedmarc`](https://github.com/domainaware/parsedmarc) 1.327★ | Apache-2.0 | Normaliza los informes RUA/RUF (XML) a registros consultables |
| 2. Estado actual | [`domainaware/checkdmarc`](https://github.com/domainaware/checkdmarc) 331★ | Apache-2.0 | Lee SPF y DMARC publicados ahora mismo en DNS |
| 3. Postura | [`globalcyberalliance/domain-security-scanner`](https://github.com/globalcyberalliance/domain-security-scanner) 186★ | Apache-2.0 | BIMI+DKIM+DMARC+SPF en una pasada |
| 4. Verificación | [`stalwartlabs/mail-auth`](https://github.com/stalwartlabs/mail-auth) 131★ | **Apache-2.0 OR MIT** (`LICENSES/`) | Verificar firmas en Rust, sin runtime externo |
| 5. Transporte | [`Snawoot/postfix-mta-sts-resolver`](https://github.com/Snawoot/postfix-mta-sts-resolver) 127★ | MIT | Política MTA-STS para Postfix vía socketmap |

**Cómo se cablea, en concreto:**
1. Se apunta el `rua=mailto:` del cliente a un buzón propio. **No se toca su MTA** — por eso la
   frontera GPL/MIT del sustrato deja de importar.
2. `parsedmarc` vuelca a Elasticsearch/OpenSearch. **Cada informe trae remitente, IP, alineación
   SPF y alineación DKIM.**
3. **El agente entra aquí y sólo aquí:** sobre la tabla de remitentes, agrupa por servicio
   (facturación, marketing, CRM), marca los que **ya alinean**, y redacta la lista de los que
   romperían si se pasa a `reject`.
4. **La salida es un diff de registro DNS propuesto + el inventario de remitentes que lo
   justifica.** ✅ **Un humano aprueba.** 🔴 **No se aplica automáticamente: aplicar `p=reject` con
   un remitente legítimo sin alinear corta facturación.**
5. `checkdmarc` se ejecuta después como verificación independiente del cambio.

🥇 **Dónde se vende, con el dato detrás:** **México** — 96,2 % de precisión SPF y **16,2 %** de
`p=reject`, el último puesto de LATAM ⇒ **la parte barata está hecha y la cara no**. **Japón** —
rezagado en `p=reject` con el METI subiendo la exigencia por niveles. **EMEA** — NIS2/DORA piden
**evidencia**, y este lazo la produce con fecha.

## Receta 96 — **Auditar la licencia de una dependencia cuando la API dice `NONE` (y por qué `NONE` suele ser buena señal)** *(nueva, pase 42 — las cuatro regiones)*

**El defecto que la motiva, medido:** de **6 repositorios de este plano que la API de GitHub informa
como `NONE`/`NOASSERTION`, 6 de 6 tienen licencia libre identificable**, y **3 de los 6 son
`NONE` precisamente por ser MÁS cuidadosos**: llevan un directorio `LICENSES/` conforme a
**REUSE/SPDX** porque son multilicencia, y la API sabe leer un fichero pero no un directorio.

**El procedimiento, sin ejecutar código de terceros y sin descargar el repositorio entero:**
```sh
git clone --filter=blob:none --no-checkout https://github.com/<dueño>/<repo> /tmp/x
git -C /tmp/x ls-tree -r --name-only HEAD | grep -iE '^(LICENSE|LICENCE|COPYING|LICENSES/)'
git -C /tmp/x cat-file -s HEAD:<fichero>          # longitud EN BYTES
git -C /tmp/x cat-file blob HEAD:<fichero> | sha256sum
```
**Reglas de lectura, cada una nacida de un error medido en esta flota:**
- 🔧 **Clasificar por la CLÁUSULA DE CONCESIÓN, nunca por el título.** La BSD-3 canónica contiene
  «All rights reserved.» y **no** contiene la cadena «BSD»; una alternancia de `grep` publica
  **PROPIETARIO** sobre una licencia libre (defecto sellado en `travel`, pasada 73).
- 🔧 **Contar los ficheros antes de concluir.** `LICENSES/` con 2-3 ficheros ⇒ **multilicencia**;
  si uno es `LicenseRef-*`, **hay una propietaria referenciada** (`stalwartlabs/stalwart`:
  AGPL-3.0 + Apache-2.0 + `LicenseRef-SEL.txt`).
- 🔧 **Devolver (familia, ALCANCE, PLURALIDAD), nunca familia sola** — la concesión puede estar
  recortada por directorio y **ninguna API lo dice**.
- 🔴 **Nunca inferir por longitud.** Dentro de **un solo dueño** (`EFForg`): GPL de 35.368 B y
  35.377 B con hashes distintos, Apache de 10.789 B y 10.363 B.
- 🔧 **Declarar el CANAL de toda longitud y todo hash** (`git cat-file` ≠ HTTP: la sustitución de
  comandos de la shell se come el salto de línea final y cambia el hash).

**Lo que sí es constante y sirve de ancla:** **CC0-1.0 = 6.555 B / `sha256₁₂ 36ffd9dc085d`**
(idéntica en los 3 repos de `cisagov`) y la **BSD de Sendmail = 2.238 B / `sha256₁₂ fe8cfca2e2e1`**
(idéntica en `OpenDKIM` y `OpenDMARC`). 🥇 **Una plantilla es hasheable si y sólo si su texto
canónico no contiene ningún campo por proyecto.**

## Method notes added 2026-12-15 (pase 42)

🔧 **Antes de buscar una señal *ex ante* de un desenlace, comprobar a qué NIVEL de la jerarquía
ocurre el desenlace.** Procedimiento: listar los repositorios hermanos del mismo dueño, medir la
**ventana de sincronía** entre sus últimos commits y comprobar si el dueño es homogéneo. **Si los
hermanos cambian de suerte en bloque (aquí: 1, 53 y 83 días), la señal buscada en el repositorio
es de la unidad equivocada.** Código ejecutable y heredable:
`compose/pase42_unidad_del_destino_gate.py::unidad_del_desenlace()`.

🔧 **El nacimiento se lee por canal `git`, nunca por `created_at` de la API.** Discrepancia máxima
medida en esta cohorte: **8 años y 2 meses** (`OpenDKIM`: API 2017-09-14, raíz `git` 2009-07-16).
**Un par «del mismo día» según la API puede no existir.**

🔧 **Distinguir señal AUSENTE de señal INDEFINIDA.** Si el árbol del primer commit es una
importación (`CVSROOT/`, `trunk/`), no hay nacimiento que leer. **1 de 20 aquí.** Contarlo como
«sin aparato» fabrica correlación.

🔧 **Declarar el ORDEN de la consulta, no sólo el canal.** `dkim` da **6/6 limpio** con
`sort=stars` y **menos** por relevancia. Una precisión de token sin su `sort` no es reproducible.

## Anti-patterns added 2026-12-15 (pase 42)

🔴 **Comprar una dependencia por la «calidad de su primer commit».** Medido: en 2018
`EFForg/starttls-policy-cli` nació con **tres ficheros de prueba** y `cisagov/trustymail` con **un
`README.md`**. **El de las pruebas está 100 % muerto; el del README commiteó en octubre de 2026.**

🔴 **Filtrar dependencias por `license=NONE` «para evitar riesgo».** En este plano descarta los
**3** proyectos que mejor documentaron su licencia (convención REUSE) y conserva los que tienen un
`LICENSE` suelto sin pensar.

🔴 **Citar «adopción de DMARC» sin unidad ni denominador.** Brasil se lee **8,9 % / 20,7 % /
59,3 %** el mismo año, y Australia cambia el denominador a Forbes Global 2000. **Dispersión 6,7×
sin que nadie mienta.**

🔴 **Prometer a un cliente privado que «cumplirá» la BOD de CISA.** Las BOD **obligan a agencias
federales**, no a empresas. Lo que obliga a un remitente masivo son **políticas de plataforma**
(Google/Yahoo 2024, Microsoft 2025-05-05), que no son regulación.

🔴 **Aplicar `p=reject` automáticamente desde un agente.** Un remitente legítimo sin alinear deja
de entregar. **El agente redacta e inventaría; el humano aprueba.**

## Receta 97 — **Migrar una dependencia Go archivada cuando el sucesor comparte su historia** *(nueva, pase 43 — las cuatro regiones)*

**Problema real y con denominador:** **97 ficheros `go.mod` dependen todavía de
`github.com/duo-labs/webauthn`, archivado el 2022-12-05 (1.471 días)**, cuyo propio último commit se
titula *«Emphasize deprecated status»*. El sucesor `github.com/go-webauthn/webauthn` tiene **2.944**.

**Por qué esta migración es barata y se puede prometer en una propuesta — los tres hechos,
medidos:**
1. **Misma historia.** Los dos repositorios comparten el **primer commit byte por byte**:
   `795027627813b8ea4d16fef9da3be7fb224b821c` (2017-10-26, Nick Steele). No es un *fork* paralelo:
   **es el mismo proyecto cambiado de dueño.**
2. **Misma licencia.** Las dos BSD-3 miden **1.501 B** y difieren **sólo** en la línea de
   titularidad (`Duo Security, Inc.` → `github.com/go-webauthn/webauthn authors`).
3. **Entrega sancionada, no hostil.** `duosecurity.com` firma **98 commits dentro del sucesor**.

**Receta:**
```bash
# 1. Censar la exposición real (unidad: ficheros go.mod, canal: search/code)
gh api -X GET search/code -f q='duo-labs/webauthn filename:go.mod' --jq '.total_count'

# 2. Comprobar que la historia es compartida ANTES de prometer nada (obligacion 18)
git clone --filter=blob:none --no-checkout https://github.com/duo-labs/webauthn /tmp/a
git clone --filter=blob:none --no-checkout https://github.com/go-webauthn/webauthn /tmp/b
diff <(git -C /tmp/a log --reverse --format=%H | head -1) \
     <(git -C /tmp/b log --reverse --format=%H | head -1)   # debe estar VACIO

# 3. Comprobar que la licencia no cambia de familia (canal: bytes, NUNCA la API)
for r in /tmp/a /tmp/b; do git -C $r cat-file -p HEAD:LICENSE.txt 2>/dev/null \
  || git -C $r cat-file -p HEAD:LICENSE; done | sha256sum

# 4. Migrar
go mod edit -replace github.com/duo-labs/webauthn=github.com/go-webauthn/webauthn@latest
go mod tidy && go build ./... && go test ./...
```
⚠️ **Paso 2 no es ceremonia: si las raíces NO coinciden, es un *fork* divergente y la API puede
haber cambiado.** La receta sólo es barata cuando el `diff` del paso 2 sale vacío.

## Receta 98 — **Auditar si su proveedor le está diciendo gratis qué repositorios sostiene** *(nueva, pase 43 — las cuatro regiones)*

**La ley del pase 43:** la señal ex ante no es una propiedad del repositorio, **es el espacio de
nombres en que su dueño lo archiva.** Medido: `Yubico/*` mediana **7 días** desde el último commit;
`YubicoLabs/*` mediana **344,5 días**. **49,2×, misma empresa, misma gente (`yubico.com` firma los
dos lados).**

```bash
# 1. ¿Tiene el proveedor un espacio secundario declarado? (legible el dia 1, gratis)
gh api -X GET search/users -f q='<proveedor> in:login' --jq '.items[]|"\(.login) \(.type)"'

# 2. Mediana de dias desde el ultimo commit, POR ESPACIO, canal git (NUNCA pushed_at)
for r in <lista de repos del espacio>; do
  git clone -q --filter=blob:none --no-checkout "https://github.com/$r" /tmp/m_$$ 2>/dev/null
  git -C /tmp/m_$$ log -1 --format=%ad --date=short; rm -rf /tmp/m_$$
done | sort

# 3. EXCLUIR el confundido «son equipos distintos» por correo de committer
git -C <repo_operado>  log --format=%ae | sed 's/.*@//' | sort | uniq -c | sort -rn | head -3
git -C <repo_publicado> log --format=%ae | sed 's/.*@//' | sort | uniq -c | sort -rn | head -3
# si el dominio dominante COINCIDE, no son equipos distintos: es politica de archivo

# 4. La puerta lo comprueba como codigo
python3 -I compose/pase43_espacio_de_nombres_gate.py
python3 -I compose/pase43_espacio_de_nombres_gate_test.py
```
🔴 **Lo que esta receta NO autoriza a decir:** que un espacio secundario garantice abandono. **La
homogeneidad prueba que la unidad es el espacio de nombres; no prueba por qué**, y un proveedor sin
ese hábito **no emite señal alguna** — es justo la fracción que se nomina para `education`.
⚠️ **Y hay un contraejemplo vivo dentro de la propia medición:**
`YubicoLabs/fido-openssh-workshop` lleva **9 días**, menos que 5 de los 7 repos del espacio operado.

## Receta 99 — **Verificar la licencia de una pieza de autenticación cuando ninguna fuente de metadatos es fiable** *(nueva, pase 43 — las cuatro regiones)*

**En este plano fallaron, medidos, LOS TRES canales de metadatos:** la API de GitHub afirma
`BSD-3-Clause` sobre `duo-labs/webauthn.io`, **cuyo árbol no contiene fichero de licencia alguno**;
devuelve `NOASSERTION` sobre `Yubico/libfido2`, **cuya primera línea es
`SPDX-License-Identifier: BSD-2-Clause`**; y un directorio de terceros lista **Keycloak como ISC**
cuando es Apache-2.0.

```bash
# UNICO canal admisible: el fichero, por bytes, sin ejecutar nada ajeno
git clone -q --filter=blob:none --no-checkout https://github.com/<owner>/<repo> /tmp/lic
git -C /tmp/lic ls-tree --name-only HEAD | grep -iE '^(LICEN[CS]E|COPYING|UNLICENSE)'
git -C /tmp/lic cat-file -p HEAD:LICENSE | wc -c                 # declare el canal
git -C /tmp/lic cat-file -p HEAD:LICENSE | sha256sum | cut -c1-12
# y clasifique en ESTE orden (el titulo el ULTIMO):
#   1. expresion SPDX   -> `solokeys/solo1` son 18 B: "Apache-2.0 OR MIT"
#   2. clausula de concesion ("Permission is hereby granted")
#   3. clausula de redistribucion ("Redistribution and use in source and binary")
#   4. clausula de reserva ("All rights reserved")  <- NUNCA sola: la BSD-3 la lleva
#   5. titulo                                       <- hay MIT sin titulo y BSD con titulo SPDX
```
🔧 **Y si el árbol no tiene fichero: no es «licencia desconocida», es SIN CONCESIÓN EXPRESA**, y el
derecho por defecto es «todos los derechos reservados». **5 de 32 repositorios de esta cohorte están
así, y uno de ellos PERDIÓ la licencia que tenía el día 1.**

## Method notes added 2026-12-15 (pase 43)

- **La señal vive en el mismo nivel que el desenlace.** Si el desenlace se decide en el dueño
  (pase 42), buscar la señal en el repositorio es buscar en la unidad equivocada. **Mire el espacio
  de nombres.**
- **Antes de proponer una señal «legible el día 1», compruebe que la magnitud EXISTE el día 1.** Una
  dependencia entrante la escriben terceros durante años: vale **cero** para todo repositorio nuevo.
- **Declare caja, límite de palabra y número de todo censo de token.** `SCA`: 845 contra 6 (**141×**)
  según las banderas. `passkey`/`passkeys`: **1.193 repos de diferencia**.
- **Ninguna longitud medida a través de una variable de shell.** La sustitución de comandos come el
  salto final: creí medir 1.500 B donde había 1.501.
- **Lea ramas, no sólo etiquetas.** `w3c/webauthn` no tiene etiqueta posterior a 2021 y sin embargo
  `L3-REC` está fusionada y `L4-FPWD` abierta.

## Anti-patterns added 2026-12-15 (pase 43)

- 🔴 **Censar una región por token de idioma.** `webauthn brasil`=0, `webauthn autenticacion`=12 con
  techo de 0★ — y el productor real de la región (**Cedarcode, Uruguay, 784★, la gema Ruby
  canónica**) no aparece en ninguno, porque publica en inglés con marca sin país.
- 🔴 **Usar ` OR ` en un censo de `search/repositories`.** Devuelve la población **sin restringir**:
  `webauthn chile OR argentina OR colombia` = **4.741** = el censo entero de `webauthn`.
- 🔴 **Fechar un repositorio por `pushed_at`.** Error medido de **1.113 días** en
  `fido-alliance/webauthn-demo`.
- 🔴 **Prometer *passkeys* a un agente.** El gesto de usuario de WebAuthn está aislado por el
  sistema operativo: **no hay forma de que un agente en servidor lo dispare.** Delegue con OAuth
  acotado y dígalo en la propuesta.
- 🔴 **Vender un compromiso en Australia con la cifra agregada de APAC.** La prensa del sector
  titula «APAC — **except for Australia**». **Tampoco se promedia DENTRO de una región.**

## Receta 100 — **Auditar si una dependencia de *compliance* es realmente libre, cuando la API dice `NOASSERTION`** *(nueva, pase 44 — las cuatro regiones)*

**Problema real y con denominador:** en un solo plano y un solo día, **el valor `NOASSERTION` de la
API de GitHub escondió CUATRO realidades jurídicas incompatibles entre sí**. Dos de ellas habrían
roto una entrega: una prohíbe el servicio gestionado, otra prohíbe las obras derivadas de los datos.

**Las cuatro, medidas:**

| Repo | Lo que dice la API | Lo que dicen los BYTES | Consecuencia para una entrega |
|---|---|---|---|
| [usnistgov/OSCAL](https://github.com/usnistgov/OSCAL) | `NOASSERTION` | Obra del gobierno de EE. UU. **+ CC0 1.0** (5.255 B) | ✅ Reutilizable sin condiciones |
| [intuitem/ciso-assistant-community](https://github.com/intuitem/ciso-assistant-community) | `NOASSERTION` | **AGPL-3.0** en `LICENSE-AGPL.txt` (34.523 B) | 🔴 Copyleft de red |
| [grcengineering/gigachad-grc](https://github.com/grcengineering/gigachad-grc) | `NOASSERTION` | **Elastic-2.0** (4.913 B) | 🔴🔴 **No libre: prohíbe el servicio gestionado** |
| [GRCEngClub/claude-grc-engineering](https://github.com/GRCEngClub/claude-grc-engineering) | `NOASSERTION` | **MIT el código + CC BY-ND 4.0 los datos SCF** (2.413 B) | 🔴 **Sin derivadas de los datos** |

**Receta, sin ejecutar nada de terceros:**

1. `git clone --filter=blob:none --no-checkout https://github.com/<owner>/<repo> /ruta/vacía`
2. `git ls-tree -r HEAD --name-only | grep -iE '^(LICEN[CS]E|COPYING|UNLICENSE)'`
   — ⚠️ **sin anclar a `LICENSE` exacto: `ciso-assistant` lo llama `LICENSE-AGPL.txt` y por eso la
   API falla.**
3. `git cat-file -s HEAD:<fichero>` para la longitud y `git rev-parse HEAD:<fichero>` para el blob.
4. `git cat-file -p HEAD:<fichero>` y **clasificar por PRECEDENCIA DE CLÁUSULA**, con
   `familia_licencia()` de `compose/pase44_fraccion_emisora_gate.py`:
   **primero la fuente-disponible** (ELv2/BUSL *conceden* y no son libres), luego el dominio
   público, luego el copyleft por su encabezado, luego la concesión permisiva
   (`Permission is hereby granted`), y **la reserva de derechos SÓLO en ausencia de concesión**.
5. **Leer el fichero HASTA EL FINAL.** `claude-grc-engineering` es MIT en la línea 3 y restringe los
   datos en la línea 120. **Una cabeza de 8 líneas habría publicado «MIT» y habría sido falso.**

**Por qué pagar este minuto:** el paso 5 es el que separa una propuesta cumplible de un incumplimiento.
**Coste: 4 órdenes `git` por dependencia. Beneficio: la única respuesta defendible ante el cliente.**

---

## Receta 101 — **Decidir, el día 1, si el repositorio del que va a depender lo SOSTIENE su dueño** *(nueva, pase 44 — las cuatro regiones)*

**Problema real:** el pase 43 dejó una ley —*la señal ex ante vive en el espacio de nombres del
dueño*— y este pase midió **cuántos dueños la emiten siquiera**. Respuesta: **depende del numerador,
y por eso la señal NO se usa sola.**

**Lo medido, cohorte de 14 agregados con ≥2 artefactos del plano (unidad: AGREGADOS, no repositorios):**

- **E1 — existe un espacio hermano con ≥1 repositorio: 10 de 14 = 71,4 % (MAYORÍA).**
- **E2 — ese hermano contiene ≥1 artefacto DEL PLANO: 4 de 14 = 28,6 % (MINORÍA).**

⇒ 🥇 **La misma cohorte, el mismo día y el mismo canal dan «mayoría» o «minoría» según qué se cuente.**
**Para un cliente sólo sirve E2: el 28,6 %.**

**La señal que SÍ decide, y es más barata:** el **dominio de correo del committer**. Separó la verdad
del nombre en **4 de 4 casos** en que ambos discrepaban:

| Repo | Lo que dice el espacio de nombres | Lo que dicen los committers | Lectura |
|---|---|---|---|
| [docker-archive/oscalkit](https://github.com/docker-archive/oscalkit) | «Docker» | **`fedoraproject.org` 114 · `docker.com` 35** | Lo escribía Fedora, no Docker |
| [GoComply/oscalkit](https://github.com/GoComply/oscalkit) | un tercero cualquiera | **`fedoraproject.org` 291 · `docker.com` 35 (CONGELADO)** | 🥇 **Misma gente, cesión consentida** |
| [brian-ruf/OSCAL-GUI](https://github.com/brian-ruf/OSCAL-GUI) | una persona | **`gsa.gov` 50 de 52** | Trabajo del Estado en espacio personal |
| [oscal-compass/compliance-trestle](https://github.com/oscal-compass/compliance-trestle) | fundación neutra | **`au1.ibm.com` 228 · `ibm.com` 55** | **IBM Australia, no Norteamérica** |

**Receta:**

1. `git clone --filter=blob:none --no-checkout <url> && cd <dir>`
2. `git log --format='%ae' | awk -F@ '{print $2}' | sort | uniq -c | sort -rn | head -5`
3. **Si el dominio mayoritario es el del dueño ⇒ lo sostiene. Si no lo es, el dueño PUBLICÓ y otro
   MANTIENE** — y entonces se depende de ese otro, se le mire el nombre o no.
4. **Declarar la `ref`** (obligación 29): `git log -1 --format=%ad` es la rama por defecto;
   `git log --all -1` es cualquier rama. **En este plano las dos cifras distan hasta 1.046 días.**
5. ⚠️ **No contar un espacio `-labs`/`-sandbox` como señal de nada sin el paso 2:** cinco dueños de
   esta cohorte emiten el mismo signo con **cinco significados distintos** (ciclo de vida, audiencia,
   muerte, unidad digital, empleador).

---

## Receta 102 — **Arrancar un catálogo de controles por región sin teclear el catálogo** *(nueva, pase 44 — las cuatro regiones)*

**Problema real:** un encargo de *compliance* empieza siempre por el mismo coste: convertir un
catálogo de controles en datos. **En tres de las cuatro regiones ya está hecho y es importable; en
una no existe.**

| Región | Pieza que se importa | Licencia (bytes) | Qué ahorra | Trampa medida |
|---|---|---|---|---|
| **North America** | [usnistgov/oscal-content](https://github.com/usnistgov/oscal-content) | CC0 + obra del gobierno (2.106 B) | **NIST SP 800-53 entero, ya serializado** | 🔴 **FedRAMP, que lo exige, publica `rules` y `schemas` SIN fichero de licencia** |
| **EMEA** | [BSI-Bund/Stand-der-Technik-Bibliothek](https://github.com/BSI-Bund/Stand-der-Technik-Bibliothek) | **CC-BY-SA-4.0** (20.137 B) | La biblioteca del BSI **con su propio esquema OSCAL** | 🔴 **`search q='oscal user:bsi-bund'` devuelve 0: hay que entrar por `git ls-tree`, no por el buscador** · **SA = compartir igual** |
| **APAC** | [AustralianCyberSecurityCentre/ism-oscal](https://github.com/AustralianCyberSecurityCentre/ism-oscal) | 🔴 **SIN FICHERO DE LICENCIA** | El ISM australiano en OSCAL | **No se redistribuye sin resolver antes los términos con la agencia** |
| **LATAM** | — | — | **Nada: 0 de 9 consultas** | **Se importa el catálogo de otra región y se mapea; el control `lgpd compliance`=280 repos prueba que hay capacidad, no plano** |

**Receta, montada sobre piezas verificadas de este pase:**

1. **Catálogo** → `usnistgov/oscal-content` (CC0) como base universal, aunque el encargo sea de otra
   región: es el único catálogo redistribuible sin condiciones de los cuatro.
2. **Motor de autoría** → `oscal-compass/compliance-trestle` (Apache-2.0, 1.683 commits, rama por
   defecto `develop`).
3. **Tipos y validación** → `defenseunicorns/go-oscal` (Apache-2.0) para Go, o
   `metaschema-framework/oscal-cli` para la línea de órdenes. **No `usnistgov/oscal-cli`: su rama por
   defecto lleva parada desde 2024-02-02.**
4. **Interfaz** → `RegScale/oscal-hub` (MIT) o `EasyDynamics/oscal-react-library` (MIT).
   **Ninguna de las dos obliga a abrir el entregable.**
5. **Capa agéntica** → `awslabs/mcp-server-for-oscal` (Apache-2.0) como servidor MCP + las
   habilidades de `oscal-compass/agentic-agile-authoring` (Apache-2.0).
   🔴 **`GRCEngClub/claude-grc-engineering` sólo si el cruce SCF se usa SIN MODIFICAR (CC BY-ND 4.0).**
6. **Plataforma de entrega** → `getprobo/probo` (MIT) si el cliente quiere producto cerrado;
   `intuitem/ciso-assistant-community` (AGPL-3.0) **sólo** si acepta copyleft de red.

**El agente propone el mapeo de controles y redacta la narrativa; el humano firma el SSP.** La
autorización la concede un organismo, y ningún organismo de este plano acepta una firma de agente.

## Receta 103 — **Decidir si se puede importar una dependencia cuando la API dice `NOASSERTION`, sabiendo que esconde TRES realidades** *(nueva, pase 45 — las cuatro regiones)*

**Problema real:** `NOASSERTION` aparece en la cabeza de cualquier plano abierto y un estudio lo lee
como «seguramente permisiva, ya lo miraremos». **En el plano OCSF esconde tres cosas, y una de ellas
es una obligación de confidencialidad.**

**Cableado concreto, sólo canal `git`, sin ejecutar nada de terceros:**

```bash
# 1) Clon sin blobs y sin checkout: no se ejecuta NADA del repositorio.
git clone --filter=blob:none --no-checkout --depth 1 https://github.com/<owner>/<repo> /tmp/aud

# 2) ls-tree ENTERO — nunca `head -1` (obligación 31: el primer LICENSE puede ser un PUNTERO).
git -C /tmp/aud ls-tree -r --name-only HEAD | grep -iE '^(LICEN[CS]E|COPYING)'

# 3) Cada fichero, por BYTES, con su hash. La ausencia sólo se ve aquí: lista vacía = sin licencia.
for f in $(git -C /tmp/aud ls-tree -r --name-only HEAD | grep -iE '^(LICEN[CS]E|COPYING)'); do
  b=$(git -C /tmp/aud rev-parse "HEAD:$f")
  echo "$f $(git -C /tmp/aud cat-file -s $b) B $(git -C /tmp/aud cat-file blob $b | sha256sum | cut -c1-12)"
  git -C /tmp/aud cat-file blob "$b" | head -20
done
```

**Cómo se clasifica el resultado — por PRECEDENCIA DE CLÁUSULA, nunca por el título ni por una
frase suelta** (ya es código en `compose/pase45_dialecto_sufijo_gate.py`):

| Lo que devuelve `ls-tree` | Lectura | Qué hacer |
|---|---|---|
| **Lista vacía** | 🔴 Sin licencia | No importar. Pedir licencia por escrito. (`ocsf/examples`, `okta/okta-ocsf-syslog`) |
| Fichero que **concede** («Permission is hereby granted») | MIT/MIT-0/BSD | Importable. **Medir bytes: ~1.066 B = MIT; ~926-947 B = MIT-0, sin atribución** |
| Fichero con **«Apache License»** | Apache-2.0 | Importable. **No predecir por longitud: 9 longitudes distintas en un plano** |
| Fichero que **apunta** («covered by … triple licence») | 🔴 Puntero | **Seguir el puntero.** (`elastic/elasticsearch`: 669 B y 4 ficheros reales) |
| Fichero con **«may not be used except in connection with»** o **«# DB license»** | 🔴🔴 Propietaria de plataforma | **No importar.** Es confidencialidad contractual (`databricks-industry-solutions/*`) |
| Fichero que concede **y restringe uso** (ELv2) | 🔴 Concede y NO es libre | Revisar con legal |

**Piezas para armar el entregable, todas verificadas por bytes en este pase:**
`apache/iceberg` (Apache-2.0, 16.738 B) + `trinodb/trino` (Apache-2.0, 11.358 B) +
`fluent/fluent-bit` (Apache-2.0, 10.174 B) + `prowler-cloud/py-ocsf-models` (Apache-2.0, 11.345 B).
⚠️ Si entra `vectordotdev/vector` (MPL-2.0, 15.922 B), **hay que devolver los ficheros modificados**
y eso se escribe en la propuesta, no se descubre en la auditoría.

## Receta 104 — **Leer un espacio de nombres sufijado (`-labs`, `-samples`, `-archive`) sin que el nombre decida por ti** *(nueva, pase 45 — las cuatro regiones)*

**Problema real:** un estudio descarta `<marca>-archive` por muerto y confía en `<marca>-labs` por
vivo. **Este pase midió que eso es exactamente al revés en al menos un caso, y que tres de esos
espacios están vacíos.**

**Procedimiento, con la unidad declarada ANTES de contar:**

```bash
# 1) ¿La cuenta existe Y es de quien parece? Son DOS preguntas (obligación 34).
gh api -X GET search/users -f q='<login> in:login' --jq '.items[]|[.login,.type]|@tsv'
#    type = User sobre un nombre de marca  ⇒  🔴 sospechar: `google-labs` NO es Google.

# 2) ¿Tiene contenido? HTTP 422 con search/users en positivo = CÁSCARA VACÍA, no error.
gh api -X GET search/repositories -f q='user:<login>' -f per_page=1 --jq '.total_count'

# 3) Vitalidad por canal git, con la ref declarada. NUNCA pushed_at (21 de 50 divergen aquí,
#    hasta 2.020 días en `mongodb-labs/socialite`).
git ls-remote --symref https://github.com/<owner>/<repo> HEAD   # la rama
git clone --filter=blob:none --no-checkout --depth 1 ... && git -C . log -1 --format=%cI
```

**La tabla de decisión que sale de la medición de este pase (medianas de días desde el último
commit, N = 5 primeros por estrellas, ref 2026-12-15):**

| Si el espacio es… | Mediana medida | Lectura correcta |
|---|---|---|
| `awslabs` | **3 d** | Vivo. Dependible. |
| `Azure-Samples` / `oracle-samples` / `SAP-samples` | 28 / 69 / 189 d | Vivos. |
| **`SAP-archive`** | **498 d** | 🥇 **«Evento terminado», NO cementerio.** Contiene commits de hace 61 días. |
| `aws-samples` | **965 d** | 🔴 **Más parado que `SAP-archive`, pese a decir «samples».** |
| `googlearchive` / `microsoftarchive` / `docker-archive` | 2.583 / 2.398 / 2.378 d | Cementerios reales. Citar, no importar. |
| **`mongodb-labs`** | **2.790 d** | 🔴 **«labs» y lleva 7,6 años parado. 930× peor que `awslabs`.** |
| `azure-labs` / `oracle-labs` / `elastic-archive` | — | 🔴 **VACÍOS.** La cuenta existe, el código no. |
| `google-labs` | 1.557 d | 🔴 **`type = User`. No es Google.** 1 repo, 0★, vacío. |

🔧 **Regla de una línea para la propuesta: «el sufijo se lee para priorizar la búsqueda, nunca para
decidir la dependencia; la decisión la da `git log -1` con la `ref` declarada».**

## Receta 105 — **Montar un lago de seguridad OCSF por región sin depender de ningún espacio sufijado** *(nueva, pase 45 — las cuatro regiones)*

**Qué se arma, con licencia leída por bytes en este pase:**

1. **Recolección en el borde** → `fluent/fluent-bit` (Apache-2.0, 10.174 B / `0d542e0c8804`).
2. **Normalización a OCSF** → `crowdalert/ocsf-vrl` (MIT, 1.067 B / `222ebe670318`) sobre
   `vectordotdev/vector` (⚠️ MPL-2.0, 15.922 B — deber de devolución).
3. **Tipado y validación** → `prowler-cloud/py-ocsf-models` (Apache-2.0, 11.345 B) +
   `ocsf/ocsf-validator` (Apache-2.0, 10.173 B) como puerta de conformidad.
4. **Almacén** → `apache/iceberg` (Apache-2.0, 16.738 B). **Consulta** → `trinodb/trino`
   (Apache-2.0, 11.358 B).
5. **Conectores a productos existentes** → `opencybersecurityalliance/stix-shifter`
   (OASIS Open Project, 12.786 B / `b2c18428c556` — permisiva con preámbulo, **importable**).
6. **Reglas de detección** → `SigmaHQ/pySigma-pipeline-ocsf` (MIT, 1.064 B / `6f9dda61ffb4`,
   ⚠️ **sin línea de título: se clasifica por la concesión**).
7. **Evidencia de agentes** → `supermhel/fengarde` (Apache-2.0, 11.357 B), que trata al agente como
   **sujeto auditado**.

🔴 **Lo que NO se mete, y por qué, con el byte detrás:** `databricks-industry-solutions/ocsf`
(propietaria de plataforma + confidencialidad), `okta/okta-ocsf-syslog` (sin fichero de licencia),
`elixir-ocsf/ocsf` y `yaleman/ocsf-rs` (sin fichero), `ocsf/examples` (sin fichero, y es del
organismo).

**Por región, sin promediar:** las siete piezas son idénticas en las cuatro regiones **porque ninguna
exige presencia regional**. Lo que cambia es el riesgo de atajo: **North America** es donde vive la
trampa de Databricks (está en la cabeza de 30); **EMEA** es donde `SAP-archive` esconde material
vivo que un filtro por nombre tiraría; **APAC** es donde los dos `-labs` que un comprador buscaría
(`azure-labs`, `oracle-labs`) están **vacíos**; **LATAM** es donde el sustrato se importa entero sin
depender de ningún espacio sufijado — y donde `lopes/lantana` (MIT, 1.066 B) demuestra que una pieza
viva del plano puede no tener empresa detrás.

**El agente normaliza, tipa y propone reglas; la conformidad la firma `ocsf-validator` y la
responsabilidad de la licencia NO la puede firmar un agente: la decide quien lee los bytes.**

## Receta 106 — **Entrega de secretos condicionada a atestación, sobre Kubernetes, sin pieza propietaria**

**Problema de cliente:** «quiero correr un modelo sobre datos regulados en una nube que no
controlo, y poder demostrar a un auditor que ni el operador de esa nube pudo leerlos».

**Piezas, todas verificadas por `git ls-remote` y con licencia leída por bytes:**

1. `github.com/kata-containers/kata-containers` (Apache-2.0, `main`, 9.335★) — la microVM.
2. `github.com/confidential-containers/operator` (Apache-2.0, `main`) — instala el plano y
   registra los `RuntimeClass` confidenciales.
3. `github.com/confidential-containers/cloud-api-adaptor` (Apache-2.0, `main`) — *peer pods*:
   levanta la VM confidencial en la nube sin virtualización anidada.
4. `github.com/confidential-containers/trustee` (Apache-2.0 **11.357 B / `261eeb9e9f8b`**) — el
   KBS: **no entrega la clave hasta que la evidencia aprueba**.
5. `github.com/confidential-containers/guest-components` (Apache-2.0, **3 raíces**) — el agente
   dentro del invitado que recoge la evidencia. ⚠️ **Aquí es donde vive el antiguo
   `attestation-agent`: no se añade como dependencia aparte, está ABSORBIDO** (ver §319).
6. `github.com/veraison/corim` (Apache-2.0 11.374 B) — para expresar los **valores de
   referencia** del *firmware* que se va a exigir.

**Cableado:** el operador marca el *namespace* con el `RuntimeClass` de Kata-CC → el pod arranca
en VM confidencial → `guest-components` pide la clave a `trustee` presentando la evidencia de
SEV-SNP o TDX → `trustee` la compara con los valores de referencia en CoRIM → **sólo entonces**
monta el volumen descifrado. **El modelo y los datos nunca existen en claro fuera de la VM.**

🔧 **Lo que NO hay que hacer, y es el error que este pase midió:** no añadas
`confidential-containers/attestation-agent` al `go.mod`. **Lleva 1.271 días sin commit porque su
raíz `d5c88dbb0043` vive dentro de `guest-components`.** Un panel de dependencias lo marcará
«abandonado»; **lo correcto es depender del monorepo, no revivir el repo absorbido.**

## Receta 107 — **Verificador propio multi-formato, para una cuenta que no quiere depender del verificador de su proveedor de nube**

**Problema de cliente:** «cada nube verifica con su propio servicio; quiero UN veredicto,
comparable entre AWS, Azure y on-prem, y quiero poder enseñárselo a un regulador».

**Piezas:**

1. `github.com/veraison/services` (Apache-2.0 11.371 B / `1f29a643c7b6`, `main`) — el
   verificador. **Es el que Oracle Cloud embarca en su *shape* de VM confidencial**, así que no
   es un experimento de laboratorio.
2. `github.com/veraison/ratsd` (Apache-2.0, `main`) — el recolector de evidencia del lado del
   atestador.
3. `github.com/veraison/corim` + `github.com/veraison/cocli` (Apache-2.0) — crear y firmar los
   CoRIM con los valores de referencia del parque real del cliente.
4. `github.com/veraison/rust-ear` (Apache-2.0) — el **EAR**: el resultado de la valoración en un
   formato que un tercero puede volver a verificar.
5. `github.com/veraison/rust-ccatoken` + `github.com/islet-project/islet` (Apache-2.0) — la rama
   Arm CCA, para el borde.

⚠️ **Dos avisos que hay que poner en la propuesta, los dos medidos:**
🔴 **`veraison/go-cose` es MPL-2.0 (16.725 B / `a612ad9813b0`), NO Apache-2.0.** Es la única pieza
no permisiva del núcleo: **copyleft por fichero.** Modificar ese fichero obliga a publicarlo;
usarlo como dependencia, no. **Hay que decirlo antes de firmar, no después.**
🔴 **`veraison/veraison` (53★) NO tiene fichero de licencia** — la API dice `Apache-2.0` y
`git ls-tree HEAD` del raíz devuelve `.github` y `README.md`. **No se importa. El código vive en
`veraison/services`; el repo epónimo es un tablón de conversaciones.**

## Receta 108 — **Atestación de la EVIDENCIA DE ACCIÓN de un agente de IA, que es el borde real de este plano en 2026**

**Problema de cliente:** «mi agente ejecuta acciones con consecuencias. ¿Cómo demuestro, meses
después, qué ejecutó de verdad, en qué máquina y con qué política, sin fiarme de mi propio log?»

**Esto ya no es hipotético, y es el hallazgo que justifica el pase:**
`github.com/tyche-institute/aep-veraison-freshness` compone **IETF RATS con paquetes de evidencia
de acción (AEP)** y, al hacerlo, **encontró y divulgó responsablemente un fallo de frescura en el
verificador oficial**. 🥇 **Lo verifiqué por el canal `git`, no por su palabra** (`gh api
repos/*/issues/*` es 403 aquí): el commit **`21082f2cb827`** de `veraison/services`, con fecha
**2026-08-31**, se titula `tpm-enacttrust: verify quote nonce for freshness (#427) (#432)`.
**El arreglo existe y está fechado.**

**Cableado propuesto:**

1. El agente corre dentro de Kata-CC (receta 106) ⇒ su **entorno** es atestable.
2. Cada acción con consecuencia emite un **AEP** firmado con la clave sellada al TEE.
3. `veraison/services` valora evidencia **+** AEP contra los CoRIM del parque, **con nonce**
   (que es exactamente lo que `21082f2cb827` arregla).
4. `veraison/rust-ear` empaqueta el veredicto para que un tercero lo re-verifique.

🥇🥇 **El argumento de venta, y lleva el byte detrás:** «la trazabilidad de su agente no descansa
en su log de aplicación, sino en una raíz de confianza de hardware; y el verificador que lo
comprueba **ya recibió un parche de frescura en agosto de 2026 a raíz de una divulgación
responsable**, lo que significa que el ecosistema está vivo y se audita a sí mismo».
⚠️ **Y la ironía que hay que contar en la misma reunión, porque es la lección del pase:** el
committer de ese commit es **`noreply@github.com`**. **El commit más importante de este plano es
ILEGIBLE para la señal que el pase 44 coronó, y atribuirlo a «GitHub Inc.» sería el resultado
natural de leerla sin descomponerla.**

## Receta 109 — **El cuadro de dependencias que hay que pasar ANTES de prometer nada en este plano**

**No es una arquitectura: es la puerta.** Cinco comprobaciones, todas por canal `git`, todas
baratas, todas nacidas de un fallo medido en este pase. **Está implementada como código en
`compose/pase46_descomposicion_ceguera_gate.py` (28 pruebas en `..._gate_test.py`).**

1. **¿Está muerto o ABSORBIDO?** `git rev-list --max-parents=0 HEAD` en el candidato y
   `git cat-file -e <raíz>` en sus hermanos del mismo dueño. **Si la raíz vive en otro, no está
   muerto: se mudó.** (`attestation-agent` → `guest-components`.)
2. **¿La licencia existe EN EL ÁRBOL?** `git ls-tree -r HEAD` **entero**, nunca `head -1`, y
   `cat-file -s` por ruta. **La API dice `Apache-2.0` de `veraison/veraison` y en el árbol no hay
   fichero.** ⚠️ En clon *blobless*, `ls-tree -r --long` se cuelga por *fetch* perezoso: usa
   `rev-parse HEAD:<ruta>` + `cat-file -s`.
3. **¿Qué significa su `NOASSERTION`?** Cuatro causas distintas y **sólo los bytes las separan**:
   ausencia · puntero · reserva · **CONCATENACIÓN** (`Humane-RAFW` = MIT propio + apéndice MIT de
   `cpp-httplib` vendorizado, 3.779 B).
4. **¿Quién lo mantiene de verdad?** `git log --format=%ce` sobre **historia completa**, y
   **descompuesto en los tres mecanismos de ceguera**. 🔴 **Jamás con `--depth`.**
5. **¿La rama por defecto es la que crees?** `git ls-remote --symref`. **En este plano hay tres
   valores: `main`, `master` y `unionfs`.**

🥇 **Y la regla de oro que sale de este pase, para cualquier panel que un cliente te enseñe:
«días sin commit» y «dominio del committer» son dos métricas que suenan a diligencia debida y no
sirven NI PARA MEDIR LA MUERTE NI PARA PREDECIR EL DESENLACE.** La primera marca abandonado un
monorepo sano; la segunda da **0,0 % de ceguera y 1.054 días de muerte** en `AMDESE/sev-guest` y
**96,3 % de ceguera con 13 días** en `Fraunhofer-AISEC/cmc`. **Lo que sí sirve es la raíz, los
bytes de la licencia y la rama por defecto — tres comandos, cero suscripciones.**

## Receta 110 — **Agente de lazo cerrado sobre RAN abierta: xApp de anomalía → política A1 → *traffic steering*, todo con piezas verificadas por bytes**

**Para qué:** el encargo típico de un operador — «detectad degradación de celda y actuad sola».
**Las tres piezas ya existen, son Apache-2.0 por bytes y están en el mismo consorcio**, así que
el trabajo de Globant es la composición y el modelo, no la plataforma.

| Paso | Pieza | Licencia POR BYTES | Qué aporta |
|---|---|---|---|
| 1. Plataforma near-RT | [`o-ran-sc/ric-plt-ric-dep`](https://github.com/o-ran-sc/ric-plt-ric-dep) | Apache-2.0 (1.603 B) | Levanta el RIC que ejecutará los xApps (Helm) |
| 2. Esqueleto del agente | [`o-ran-sc/ric-plt-xapp-frame-py`](https://github.com/o-ran-sc/ric-plt-xapp-frame-py) | Apache-2.0 (1.372 B) | SDK Python: suscripción E2, RMR, ciclo de vida |
| 3. Detección | [`o-ran-sc/ric-app-ad`](https://github.com/o-ran-sc/ric-app-ad) + [`-ad-cell`](https://github.com/o-ran-sc/ric-app-ad-cell) | Apache-2.0 (1.372 B) | Anomalía por UE y por celda: punto de partida, no producto |
| 4. Predicción | [`o-ran-sc/ric-app-qp`](https://github.com/o-ran-sc/ric-app-qp) | Apache-2.0 (1.372 B) | Predictor de QoE que alimenta la decisión |
| 5. Actuación | [`o-ran-sc/ric-app-ts`](https://github.com/o-ran-sc/ric-app-ts) | Apache-2.0 (1.450 B) | *Traffic steering*: el que de verdad mueve UEs |
| 6. Intención | [`o-ran-sc/nonrtric-plt-a1policymanagementservice`](https://github.com/o-ran-sc/nonrtric-plt-a1policymanagementservice) | Apache-2.0 (11.358 B) | La política A1 que gobierna al xApp desde el no-tiempo-real |
| 7. Entrenamiento | [`o-ran-sc/aiml-fw-aimlfw-dep`](https://github.com/o-ran-sc/aiml-fw-aimlfw-dep) | Apache-2.0 (1.415 B) | Marco de entrenamiento/servicio de modelos |

**Cableado:** `ric-app-ad` y `-qp` publican su veredicto por **RMR** al `ric-app-ts`, que ejecuta
el cambio; el **rApp** define la política por **A1** contra el
`a1policymanagementservice`; el modelo se entrena y se sirve desde el `aiml-fw`.
🔴 **Lo que NO se puede meter en el lazo:** `ric-app-kpimon-go` **no tiene fichero de licencia**;
si hace falta monitorización de KPI, **se reimplementa sobre `xapp-frame` o se pide concesión
expresa.** Y el simulador [`o-ran-sc/sim-ns3-o-ran-e2`](https://github.com/o-ran-sc/sim-ns3-o-ran-e2)
es **GPL-2.0**: vale para el banco de pruebas, **no se enlaza con el entregable**.

## Receta 111 — **La auditoría de licencias que hay que correr ANTES de prometer un inventario permisivo (y que habría cambiado la mitad de este plano)**

Tres comandos, cero suscripciones, y **contradicen al campo `license` de la API en el 50 % de los
repositorios con fichero**:

```bash
# 1. ¿Existe siquiera un fichero? (el arbol ENTERO, no la raiz)
git clone --filter=blob:none --no-checkout https://github.com/<owner>/<repo> r && cd r
git ls-tree -r --name-only HEAD | grep -iE '(^|/)(LICEN[CS]E|COPYING)'

# 2. Los BYTES, no la etiqueta: longitud y hash
git cat-file -p HEAD:LICENSE.txt | wc -c
git cat-file -p HEAD:LICENSE.txt | sha256sum | cut -c1-12

# 3. La rama por defecto REAL (siete repos de este plano abren en una release congelada)
git ls-remote --symref https://github.com/<owner>/<repo> HEAD
```

**Y la clasificación, que es donde se pierde el dinero:** `compose/pase47_relacion_de_conjuntos_gate.py`
clasifica **por PRECEDENCIA DE CLÁUSULA y con LÍMITE DE PALABRA**. 🔴 **La alternación ingenua
`grep -oiE '(MIT|Apache|BSD|GPL|…)'` devuelve «mit» —dentro de «perMITted»— sobre el `LICENSE`
GPL-2.0 de `sim-ns3-o-ran-e2`, es decir, declara permisivo lo que es copyleft fuerte.** La puerta
afirma ese caso como control **antes** de tocar ningún corpus, junto con el formulario corto de
Apache (1.348–1.638 B), el MIT sin línea de título y el BSD-3 sin la cadena «BSD».

## Receta 112 — **Publicar cualquier cifra de esta KB como lo que es: una cota con signo conocido**

**La ley de §329 se usa así, el día cero, sin datos:** antes de medir, escribe si la regla del
instrumento es **⊆**, **⊇** o **∩** respecto de la verdad.

| Si tu regla es… | Entonces tu número es… | Cómo se escribe en la propuesta |
|---|---|---|
| **⊆ subconjunto** (filtro por etiqueta, cabeza de N, `--depth`, patrón exacto) | una **COTA INFERIOR** | «*al menos* 124 de 263 son permisivos» — nunca «124 son» |
| **⊇ superconjunto** (`pushed_at`, cualquier «última actividad») | una **COTA SUPERIOR** | «*como muy tarde* se tocó el 2026-10-21; el commit real puede ser 2.534 días anterior» |
| **∩ parcial** (`grep` sin límite de palabra, estrellas como proxy) | **nada acotado** | **no se publica como medida**; se usa sólo para generar candidatos que otro instrumento confirma |

**Aplicado a este plano, con los números del pase:** «*al menos* **124 de 263** repositorios son
Apache-2.0 (cota inferior por etiqueta); abriendo los bytes de 20, **10 más** lo eran y la
etiqueta mentía, **siempre hacia abajo**. El corpus permisivo real está **entre 124 y 263**, y el
único modo de estrecharlo es abrir árboles, no cambiar de proveedor de metadatos.»

## Receta 113 — **El cuadro de dependencias que hay que pasar ANTES de prometer nada en este plano**

| Pregunta | Comando que la responde | Respuesta medida en el pase 47 |
|---|---|---|
| ¿El repositorio existe? | `git ls-remote --symref <url> HEAD` | 44/44 vivas; 2/2 inventadas muertas |
| ¿Está vivo? | `git log -1 --format=%cI` (**jamás `pushed_at`**) | 5 repos con > 1.700 días de sobrevaloración |
| ¿Qué rama es la buena? | `git ls-remote --symref` | **7 repos abren en `Amber`/`cherry`/`dawn`/`e-release`/`f-release`** |
| ¿Puedo cerrarlo? | `ls-tree` + `cat-file` + precedencia de cláusula | 10 de 20 mal etiquetados, **todos hacia abajo** |
| ¿Dónde se envía una corrección? | la descripción del repo | **«Mirror of the … repo»: al Gerrit del proyecto. Un PR al espejo no lo lee nadie** |
| ¿Quién lo mantiene de verdad? | `git log --format=%ce` sobre historia completa | `est.tech` **1.157** de 4.549 commits — **Ericsson, no «la comunidad»** |
| ¿Qué fracción no puedo atribuir? | descomposición por mecanismo | **22,8 %**, de la que **17,8 % es `noreply` de plataforma, NO GitHub Inc.** |

## Receta 114 — **Explorador agéntico del espacio de parámetros de un *tape-out*, con piezas verificadas por bytes**

**Problema real:** un equipo de hardware tiene un RTL y necesita cerrar *timing* y área. El
barrido de parámetros físicos (*floorplan*, utilización, periodo de reloj, estrategia de
*placement*) lo hace hoy una persona a mano, y cada iteración tarda horas.

**Piezas, todas con licencia leída del fichero el 2026-12-15:**

| Pieza | Repo | Licencia por bytes | Papel |
|---|---|---|---|
| motor físico RTL→GDS | `github.com/The-OpenROAD-Project/OpenROAD` | **BSD-3-Clause** (1.542 B / `6a5783c72834`) | ejecuta el flujo. **No se sustituye por un LLM** |
| flujo y *recipes* | `github.com/The-OpenROAD-Project/OpenROAD-flow-scripts` | **BSD-3-Clause**, en `LICENSE_BUILD_RUN_SCRIPTS`, **acotada por ámbito** | define los *targets* y las plataformas |
| RTL de prueba | `github.com/lowRISC/ibex` | **Apache-2.0** (11.358 B / `d64569567334`) | el diseño que se barre |
| capa agéntica | tu *harness* (ver `agents/top.md`) sobre la API de Claude | — | **propone** configuraciones, **lee** los informes, **decide** la siguiente |

**Cómo se cablea, en concreto:**
1. El agente **NO llama a OpenROAD directamente**: escribe un fichero de configuración del
   *target* de ORFS (`DESIGN_CONFIG`) y lanza el flujo como proceso aparte.
2. Lee de vuelta los informes de ORFS (`logs/` y `reports/`), que son **texto**: *worst negative
   slack*, área, utilización, DRC.
3. Cierra el lazo con una regla de parada **numérica**, no conversacional: *n* iteraciones o
   WNS ≥ 0.
4. **Cada corrida queda trazada**: configuración → *commit* del RTL → métricas.

🔴 **Lo que NO hay que prometer.** (a) Que el agente «diseña el chip»: elige parámetros de un
flujo que ya funcionaba. (b) Que el resultado es *tape-out*-ready sin un PDK real y sin
*signoff*. (c) **Y sobre todo: que las licencias son homogéneas.** ORFS trae diseños
vendorizados con licencia propia — hay un `XiangShan-MulanPSL-2.0.txt` dentro del árbol — así que
**la lista de materiales de licencias es un entregable del *discovery*, no una nota al pie**.

## Receta 115 — **Acotar cualquier cifra de un censo con DOS CANALES, no con dos reglas — la receta que sale de §338**

**Problema real:** el cliente pregunta «¿cuántos de estos repositorios puedo embarcar?» y la
respuesta honesta es un rango. Hasta ahora esta KB publicaba **una cota inferior y el signo del
error**. Esta receta publica **un intervalo**, y dice cuándo el intervalo no sirve.

**El procedimiento, en cinco pasos, y los cinco son medibles antes de estimar nada:**

1. **Escribe la regla estricta de la clase objetivo.** Ej.: «`license.spdx_id` ∈
   {MIT, Apache-2.0, BSD-2/3, ISC, …}». Relación: **SUBCONJUNTO** ⇒ signo **NEGATIVO** ⇒
   **cota INFERIOR**.
2. **Escribe la regla estricta de la clase COMPLEMENTARIA** y comprueba que la partición es
   **exhaustiva** (obligación 46). 🔴 **El complemento de «copyleft» NO es «permisiva»: hay una
   tercera clase, y en licencias es la peligrosa.** Cota superior := `N − |complementaria|`.
3. **Mide la COBERTURA de cada canal sobre la población** antes de usarlo. No la precisión: la
   cobertura.
4. **Comprueba el cuantificador** (obligación 48). Si la regla de complemento dice «**TODOS** los
   miembros de la unidad…», el canal tiene que decidir **cada** miembro; con uno ciego la unidad
   deja de ser excluible. **Medido en este plano: 52,1 % por commit → 0,0 % por repositorio.**
5. **Mide `|ciego(A) ∩ ciego(B)| / N`.** Si se parece a `min(ciego A, ciego B)`, **los dos
   canales son el mismo y el par no acota nada**. Si se parece a `ciego(A)·ciego(B)`, el par
   cierra.

**Instanciado y medido sobre 30 repositorios y 202.028 commits:**

| Canal | Cobertura | Fracción ciega | Papel |
|---|---|---|---|
| etiqueta `license.spdx_id` de la API | 100 % de repos, **parcial en contenido** | — | cota inferior de M1 |
| **bytes del fichero de licencia** (`ls-tree -r` + `cat-file`) | 100 % | 0 % | verdad-terreno |
| dominio de correo del *committer* | 52,1 % de commits | **47,9 %** | cota inferior regional |
| **desfase UTC de `%cI`** | **100,0 % por construcción** | **16,0 %** | **cota superior regional** |
| **los dos a la vez** | — | **6,2 %** | **poder decisorio conjunto 93,8 %** |

**Qué se entrega al cliente, literalmente:**
> *«De estos 30 repositorios, entre 16 y 29 llevan licencia permisiva. La cota inferior sale de
> la etiqueta de GitHub, que nunca inventa permisos pero dejó de ver 12. La cota superior sale de
> leer los bytes de cada fichero y restar los de copyleft. Entre la verdad y esa cota superior
> hay un repositorio de 462 estrellas con una licencia no comercial: **ésa es exactamente la clase
> de cosa que una cota superior floja esconde**.»*

🔴 **Cuándo NO publicar el intervalo: cuando la cota superior es igual a `N`.** Eso pasó en 5 de
los 9 pares medidos. **«Entre 1 y 30» es formalmente válido y comercialmente deshonesto.** La
puerta lo marca como `VALIDO Y VACIO` y **ese estado no se publica como promesa**.

## Receta 116 — **Atribuir región a un corpus de código cuando la mitad de los correos es anónima**

**Problema real:** un *engagement* necesita saber quién sostiene de verdad una dependencia, y el
47,9 % de los commits viene de `gmail.com`, `users.noreply.github.com` o `noreply@github.com`.

**Cómo se hace, con lo que se midió en §341:**
1. **Canal 1 — dominio del *committer* (`%ce`).** Mapa **declarado y justificado entrada a
   entrada**, sólo dominios **organizacionales o con TLD de país**. Todo lo demás, **ciego a
   propósito**, para que la regla sea subconjunto limpio.
   🔴 **Contraejemplos obligatorios, medidos: `aucegypt.edu` es EGIPTO** (2.522 commits: la regla
   «`.edu` ⇒ North America» está mal y **misatribuye**, no infravalora); **`riscv.org` es SUIZA**,
   no Estados Unidos (1.517 commits).
2. **Canal 2 — desfase UTC de `%cI`.** Está en **el 100 % de los commits por construcción**.
   Resuelve el eje **grueso** (Américas / Europa-África / Asia-Pacífico) con **3,3 %–10,0 % de
   ancho**, y **no puede** separar North America de LATAM, porque `−04:00` es a la vez Nueva York
   en verano y Santiago de Chile. **Decláralo.**
3. **Antes de partir por `@`, cuenta cuántas direcciones no lo tienen** (obligación 50). En esta
   cohorte eran 63, y una de ellas —**`marcelo at darklife.org`, con la arroba escrita con
   letras**— era **toda la autoría brasileña del plano**.
4. **Unifica por CORREO, nunca por NOMBRE.** Medido: una sola persona de la UFRGS aparece bajo
   **cuatro grafías** de `%cn` con **un solo** `%ce`. Un censo por nombre la parte en cuatro.
5. **Cuando los dos canales discrepan, abre un tercero.** `darkriscv` sale «EMEA y sólo EMEA» por
   dominio y **82,8 % Américas** por huso; **los bytes del fichero de licencia** («Copyright (c)
   2018, Marcelo Samsoniuk») desempatan. 🥇 **Un canal solo no puede equivocarse visiblemente;
   un par discrepa, y una discrepancia es una coordenada.**

**Resultado entregable, con su unidad y su denominador:** *North America ≥17/30 · EMEA ≥20/30 ·
APAC ≥6/30 · LATAM ≥1/30 por dominio (fracción ciega 47,9 %, signo negativo); Américas 27–28/30 ·
Europa-África 27–28/30 · Asia-Pacífico 22–25/30 por huso.* **Las dos filas se publican juntas o
no se publica ninguna.**

## Receta 117 — **El cuadro de dependencias que hay que pasar ANTES de prometer nada en el plano del silicio abierto**

| Pregunta | Cómo se contesta (comando, no opinión) | Qué la respuesta descarta |
|---|---|---|
| ¿La licencia es la que dice el badge? | `git ls-tree -r HEAD \| grep -iE '^(licen[cs]e\|copying)'` y `git cat-file -p` de **cada** resultado | **12 de 30 estaban mal etiquetadas hacia abajo**; una de ellas no es libre |
| ¿Hay fichero de licencia siquiera? | `ls-tree -r` **ENTERO**, no sólo la raíz | `OpenROAD-flow-scripts` lo tiene con **nombre no estándar**; `RTL-Coder` **no lo tiene** |
| ¿La licencia cubre todo el repo? | leer la **primera línea** del fichero | La de ORFS cubre **sólo los scripts** |
| ¿Está vivo? | `git log -1 --format=%cI` sobre **historia completa** | `pulpino` declara `pushed_at` 2024 y su último commit es de **2019** |
| ¿Cuánta gente lo sostiene? | `git log --format=%ce \| sort -u \| wc -l` | **OpenSBI es 96,3 % una sola persona** |
| ¿De dónde es? | `%ce` **y** desfase de `%cI`, los dos | El dominio se equivoca de región; el huso no separa NA de LATAM |
| ¿Cuál es la rama por defecto? | `git ls-remote --symref <url> HEAD` | **`kunminghu-v3`**, `develop`, `stable` — **ni `main` ni `master`** en 3 de 30 |
| ¿Es historia humana? | `git log --format=%cI \| cut -c1-7 \| uniq -c` | **5.119 commits en un mes con 5 personas** no lo es |

🥇 **Ocho comandos, cero suscripciones, cero código de terceros ejecutado.** Es el mismo cuadro
que las recetas 109 y 113, **extendido con las dos filas que este plano obligó a añadir**: el
ámbito de la licencia y la forma de la historia.

## Pase 49 (2026-12-16) — recetas del plano del certificado: **piezas nombradas, licencia por bytes y la razón de cada cable**

Las tres recetas cumplen la misma restricción, que sale de la tabla de licencias y no de una
preferencia: **la lógica propia va en la capa del OBLIGADO (permisiva, 239.000★), y la CA se
INTEGRA por su interfaz, nunca se absorbe** (su tier es 73,7 % BUSL-1.1 por masa de ★).

### `P49-1` — Inventario y renovación para una flota heterogénea que ya está fuera de plazo

**Problema del cliente:** desde 2026-03-15 el máximo es 200 días; nadie sabe cuántos certificados
hay, dónde están ni quién los renueva. **El primer entregable NO es automatizar: es CONTAR.**

**Piezas** (licencias verificadas por bytes):
- [`certpilot/certpilot-agent`](https://github.com/certpilot/certpilot-agent) — **Apache-2.0** —
  **inventaría qué sirve cada máquina**, que es exactamente el paso que falta.
- [`certpilot/certpilot-gateway-acme`](https://github.com/certpilot/certpilot-gateway-acme) —
  **Apache-2.0** — emisión contra **cualquier** CA RFC 8555.
- [`go-acme/lego`](https://github.com/go-acme/lego) — **MIT** (1.130 B) — **como BIBLIOTECA**, para
  el código propio de reconciliación; ~150 proveedores DNS ya resueltos.
- [`win-acme/win-acme`](https://github.com/win-acme/win-acme) — **Apache-2.0** (11.345 B) — **la
  silla de IIS/Windows, que es donde está el legado y donde casi nadie mira.**

**Cableado:** agente de host inventaría → publica al núcleo → el núcleo reconcilia contra la
política (umbral de renovación) → pasarela ACME emite → el agente **instala donde el servicio lo
lee** y recarga. **El punto de indirección es la pasarela**, así que cambiar de CA es cambiar una
pieza, no el sistema.
⚠️ **Lo que NO se promete:** `certpilot` tiene **★1 y 0 forks** y **no se ha ejecutado**. Se propone
como **arranque auditable de 5.452 KB de Go permisivo**, no como producto probado. Si el cliente
exige rodaje, la alternativa es `lego` como biblioteca + código propio de inventario, **más caro y
con dueño claro**.

### `P49-2` — Kubernetes: un solo punto donde cambia el emisor, y ningún secreto de larga vida

**Piezas:** [`cert-manager/cert-manager`](https://github.com/cert-manager/cert-manager)
(**Apache-2.0**, 11.357 B, push **hoy**) + [`smallstep/certificates`](https://github.com/smallstep/certificates)
(**Apache-2.0**, 11.351 B) como CA **nativa ACME** + [`acme-dns/acme-dns`](https://github.com/acme-dns/acme-dns)
(**MIT**, 1.076 B) para el reto `dns-01` **sin entregar la zona entera**.

**Cableado:** `cert-manager` es el **único** sitio donde se declara emisor y perfil; `step-ca` emite
lo interno y la CA pública lo externo; `acme-dns` recibe **sólo** los `_acme-challenge` delegados
por `CNAME`. ⇒ **El comodín se obtiene sin dar permiso de escritura sobre el DNS de producción**,
que es la objeción nº 1 de seguridad a automatizar `dns-01` y **la razón real de que muchos clientes
sigan renovando a mano.**
📌 **Y aquí es donde este plano se cruza con el pase 15 (PQC) de esta misma KB:** `cert-manager` y
`step-ca` **ya estaban censados** por el plano post-cuántico como los sitios donde se cambia el
**perfil de emisión**. **Son el MISMO punto de indirección para los DOS deberes.** ⇒ **Secuenciar
«acortar vida útil» y «migrar a ML-DSA» como un solo proyecto cuesta una fracción de hacerlos por
separado, y hacerlos por separado significa tocar dos veces el mismo controlador.** Ése es el
argumento de secuenciación que una studio puede defender con la KB en la mano.

### `P49-3` — Donde el cliente exige aprobación humana antes de emitir (banca, sector público)

**La restricción manda y deja una sola puerta permisiva.** De las 6 plataformas del lado emisor,
**OpenXPKI es la única permisiva con flujo de aprobación** (cuatro ojos, roles, pasos previos).

**Piezas:** [`openxpki/openxpki`](https://github.com/openxpki/openxpki) — **Apache-2.0 por bytes
(10.762 B; 596 B por debajo del canónico = apéndice ausente, términos intactos)** —
+ [`cloudflare/cfssl`](https://github.com/cloudflare/cfssl) (**BSD-2-Clause**, 1.266 B) para firma
y utilidades + `cert-manager` como consumidor aguas abajo.

🔴 **Las alternativas y por qué se descartan, con los bytes delante:** `Keyfactor/ejbca-ce` es
**LGPL-2.1** (26.436 B) — **no es Apache-2.0, lo diga lo que lo diga un listicle de 2026**;
`dogtagpki/pki` **GPL-2.0** (18.092 B); `freeipa` **GPL-3.0** (35.147 B); y
**`hashicorp/vault` es BUSL-1.1 (4.942 B): NO ES CÓDIGO ABIERTO** pese a sus 36.644★ y pese a que la
API dice `NOASSERTION`. ⇒ **Si el encargo incluye redistribuir o ofrecer como servicio gestionado,
Vault y EJBCA quedan fuera por licencia, no por técnica.** Con Vault ya desplegado en el cliente, la
vía es [`certpilot/certpilot-gateway-vault`](https://github.com/certpilot/certpilot-gateway-vault)
(**Apache-2.0**): **se habla con su motor PKI, no se empotra su código.**

### 🔴 El patrón que NO se puede escribir todavía, y se dice con denominador

**Identidad de certificado para agentes autónomos.** El borrador **`draft-sharif-apki-agent-pki`**
define esquema `agent://`, transparencia al modo CT y **revocación en cascada padre→hijo**, y el
censo `apki agent pki in:name,description` da **`total_count` = 0**. Lo más cercano que existe y es
permisivo es [`spiffe/spire`](https://github.com/spiffe/spire) (Apache-2.0, 2.668★), **que autentica
el *workload*, no al agente, y NO autoriza** — confundirlo es el error de diseño que esta KB ya
documentó. ⇒ **Se declara como patrón AUSENTE con su denominador, no se inventa una receta.**

## Pase 50 (2026-12-17) — recetas del pasaporte digital de producto: **piezas nombradas, licencia por bytes y la razón de cada cable**

### `P50-1` — Pasaporte de batería exigible el 18-02-2027, para un fabricante que HOY no tiene nada

**El reloj:** Art. 77(1) del Reg. (UE) 2023/1542 aplica el **18-02-2027** a cada batería de
vehículo eléctrico, cada batería LMT y cada batería industrial **> 2 kWh**. **La obligación entra
exista o no el acto de ejecución sobre acceso a datos restringidos, que incumplió su plazo de
agosto de 2026.** *(Grado de fuente: secundario; `eur-lex` rechazado por el proxy.)*

**Cableado, todo permisivo y todo verificado por bytes:**

1. **Gemelo digital** → [`eclipse-basyx/basyx-java-server-sdk`](https://github.com/eclipse-basyx/basyx-java-server-sdk)
   (**MIT**, `1.020 B / fe2a9817987f`). Cada batería es un AAS con sus submodelos.
2. **Modelo semántico** → [`eclipse-tractusx/sldt-semantic-models`](https://github.com/eclipse-tractusx/sldt-semantic-models)
   (🔴 **CC-BY-4.0**). **Aquí entra obligación de ATRIBUCIÓN aunque el runtime sea MIT** — es la
   línea que hay que escribir en la propuesta.
3. **Portador del dato (el QR)** → [`gs1/GS1_DigitalLink_Resolver_CE`](https://github.com/gs1/GS1_DigitalLink_Resolver_CE)
   (**Apache-2.0**, `10.221 B / 0ffddef9e48f`). Sin resolutor el QR no lleva a ningún sitio.
4. **Eventos de ciclo de vida** → [`openepcis/epcis-repository-ce`](https://github.com/openepcis/epcis-repository-ce)
   (**Apache-2.0**, ancla exacta). Segunda vida, reciclado, custodia.
5. **Intercambio entre empresas** → [`eclipse-tractusx/tractusx-edc`](https://github.com/eclipse-tractusx/tractusx-edc)
   (**Apache-2.0**, ancla exacta). El dato del proveedor no se copia: se negocia.
6. **Capa agéntica** → [`SAP/aas-mcp-server`](https://github.com/SAP/aas-mcp-server)
   (**Apache-2.0**, ancla exacta, *push* 2026-12-17). Expone el AAS como herramientas **MCP**.

🔴 **Lo que NO se puede prometer, con denominador:** un agente que **consuma** el pasaforte de un
tercero para decidir algo. **0 de 6 agentes del plano hacen eso.** Se construye, no se adopta.

### `P50-2` — Ingesta: convertir 4.000 fichas PDF de proveedor en submodelos AAS

**El problema real de arranque no es el pasaporte: son las fichas técnicas en PDF.**

- **Extractor** → [`eclipse-basyx/basyx-pdf-to-aas`](https://github.com/eclipse-basyx/basyx-pdf-to-aas)
  (**MIT**, `1.077 B / ac29164a76e7`): LLM sobre PDF → AAS. **Es el único agente del plano dentro
  de una fundación.**
- **Conciliación** → [`genkidesu7/agentic-star-...-evidence-reconciliation-agent`](https://github.com/genkidesu7/agentic-star-manufacturing-digital-product-passport-evidence-reconciliation-agent)
  (**MIT**, `1.066 B / 426d4c9051d6`): cruza BOM contra declaraciones de material. ⚠️ **★0 — un
  censo con suelo de estrellas lo pierde.**
- **Validación del modelo** → [`eclipse-aascw/aas-core3.0-python`](https://github.com/eclipse-aascw/aas-core3.0-python)
  (**MIT por bytes**, 🔴 **la API dice `NOASSERTION`** — ver §349 antes de que legal lo bloquee).
- **Auditoría de preparación** → [`MuhammadAhmadZia/dpp-readiness`](https://github.com/MuhammadAhmadZia/dpp-readiness)
  (**MIT**, `1.088 B / 09d3258b5622`).

🔴 **NO IMPORTAR en esta receta:** [`quantitychars/passportAI`](https://github.com/quantitychars/passportAI)
es **CC-BY-4.0**, licencia de **contenido** sobre código.

### `P50-3` — Emisión como credencial verificable, cuando el cliente es una administración

**El precedente existe y es público:** [`bcgov/untp-publisher-service`](https://github.com/bcgov/untp-publisher-service)
(**Apache-2.0** canónico), del Gobierno de Columbia Británica.

- **Protocolo** → [`uncefact/spec-untp`](https://github.com/uncefact/spec-untp) (**GPL-3.0**)
  ⚠️ **leer la descripción: dice «Moved to GitLab». Vivo para `ls-remote`, muerto para la
  especificación.**
- **Casos de prueba** → [`uncefact/tests-untp`](https://github.com/uncefact/tests-untp)
  (**GPL-3.0**, *push* 2026-12-17). **Rama por defecto `next`, NO `main`.**
- **SDK Java** → [`shlee1223/untp4j`](https://github.com/shlee1223/untp4j) (**Apache-2.0**).
- **Esquema de batería** → [`energywebfoundation/battery-passport-vc-schema`](https://github.com/energywebfoundation/battery-passport-vc-schema)
  (**GPL-3.0**, `34.283 B / 972a178adada`).

⚠️ **Nota de arquitectura, no de licencia: GPL-3.0 en el protocolo y en los tests NO contamina un
servicio que sólo los consume como especificación y datos de prueba, pero SÍ condiciona
cualquier derivado del código de validación. Se separa en el diseño o se declara en la
propuesta.**

## Receta 118 — **Censar un plano cuyo nombre y cuyo trabajo están en conjuntos DISJUNTOS**

**De dónde sale:** §348. En el plano del DPP, `|A| = 243` (nombre), `|B| = 333` (práctica),
**`|A ∩ B| = 0`**. Un censo por el nombre del plano habría devuelto 243 demos de estudiante con
techo de 6★ y **cero** del sustrato real.

1. **Censa por el nombre del plano** y **mira el techo de ★, no el total.** Techo ≤ 10★ con
   cientos de filas ⇒ **estás en la capa de demos, no en el sustrato.**
2. **Saca el vocabulario de práctica del TEXTO DE LA NORMA Y DE LA ESPECIFICACIÓN**, no del
   marketing: aquí `aas`, `submodel`, `digital link`, `epcis`, `untp`.
3. 🔴 **Prueba las VARIANTES MORFOLÓGICAS del nombre.** La implementación de referencia se llama
   `digital-product-pass`, **sin `-port`**, y por eso ninguno de los tres censos del nombre la
   veía. **Censa también el nombre TRUNCADO.**
4. **Mide la intersección explícitamente** y publícala. «Solapamiento parcial» es una suposición;
   `|A ∩ B|` es un número.
5. **Sin suelo de estrellas, nunca.** Dos filas en plano de este pase tienen **★0 y ★1**.

## Receta 119 — **Fijar un ancla de licencia que otra KB pueda heredar de verdad**

**De dónde sale:** §351 — la obligación 18 cazó a su propio autor, y mi sello arrastró el
defecto por copiar la regla heredada en vez de validarla.

1. **Escribe la regla como CÓDIGO EJECUTABLE, no como frase.** «Colapso puro de espacios, sin
   quitar líneas» es ambiguo sobre `\n` y por eso no reproduce su propia ancla.
2. **Antes de usar una regla heredada, REPRODUCE con ella el ancla publicada.** Si no sale el
   par (longitud, hash) exacto, **la regla está mal escrita, no el ancla**.
3. **Publica siempre el trío: regla + ancla + FICHERO DE CONTROL CONCRETO** (`owner/repo/ruta@rama`
   y su longitud cruda). Un par sin control no es verificable.
4. **Para MIT, corta por el CUERPO** (desde `Permission is hereby granted`). La cabecera de
   copyright es distinta en cada repo y es lo único que impide que colapsen.
5. **Para Apache-2.0, espera divergencia en el APÉNDICE y declárala inerte.** Falta o está
   relleno; ninguna de las dos cosas toca la concesión.
6. 🔴 **Nunca uses la LONGITUD como criterio de si algo es una licencia** (obligación 51): 560 B
   bastaron para una concesión Apache-2.0 completa por referencia.
7. **Pide `default_branch` ANTES de leer bytes.** `uncefact/tests-untp` está en `next`.

**Regla validada de este pase, para heredar:** *colapsar toda secuencia de espacio en blanco a un
solo espacio, luego `strip()`* ⇒ Apache-2.0 **10.221 B / `0ffddef9e48f`**
(control `eclipse-aas4j/aas4j/LICENSE@main`, 11.357 B) · MIT-cuerpo **1.020 B / `fe2a9817987f`**
(control `eclipse-basyx/basyx-java-server-sdk/LICENSE@main`, 1.025 B) · GPL-3.0
**34.283 B / `972a178adada`** (control `uncefact/spec-untp/LICENSE@main`, 35.149 B).

## Pase 51 (2026-12-17) — recetas del plano de la **custodia de la clave**: piezas nombradas, licencia por bytes y **dónde cortar para que el copyleft no cruce**

### `P51-1` — Hub doméstico multiprotocolo que el cliente PUEDE revender cerrado

**Problema real:** un cliente quiere un hub propio que hable con los dispositivos Zigbee y Z-Wave
que ya tiene, y poder venderlo como producto cerrado.

**Piezas, con licencia leída por bytes:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Puente Zigbee | [Koenkk/zigbee2mqtt](https://github.com/Koenkk/zigbee2mqtt) | **GPL-3.0** | Habla con el coordinador Zigbee y publica en MQTT |
| Driver Z-Wave | [zwave-js/zwave-js-ui](https://github.com/zwave-js/zwave-js-ui) | **MIT** | Panel Z-Wave + pasarela MQTT |
| Bus | Mosquitto u otro broker MQTT | EPL-2.0 / EDL | El **corte** del sistema |
| Tu producto | — | **cerrado** | Se suscribe a MQTT; **no enlaza con nada GPL** |

🔴 **El cable que decide todo:** `zigbee2mqtt` es **GPL-3.0** y se ejecuta **como proceso aparte**,
comunicándose **sólo por mensajes MQTT**. Tu binario no enlaza con él ni deriva de él ⇒ **la
obligación copyleft no cruza el broker**. Si en cambio importas su código como biblioteca, cruza.
📌 **El patrón no es «evitar la GPL», es colocar el proceso y el mensaje en la frontera correcta.**

⚠️ **Lo que NO se puede hacer aquí:** reusar **ESPHome** para el firmware del propio producto. Su
runtime C/C++ —lo que se embarca— es **GPL-3.0** (ver `repos/foundations.md`, pase 51).

### `P51-2` — Dispositivo Matter certificable, permisivo de punta a punta

**Problema real:** fabricar un dispositivo que se comisione desde iOS y Android sin escribir un
protocolo propio ni pedir permiso a nadie.

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| SDK | [project-chip/connectedhomeip](https://github.com/project-chip/connectedhomeip) | **Apache-2.0** | Pila Matter completa (comisionado, clústeres, atestación) |
| Transporte en malla | [openthread/openthread](https://github.com/openthread/openthread) | **BSD-3-Clause** | Thread, con [`ot-br-posix`](https://github.com/openthread/ot-br-posix) de router de frontera |
| Prueba sin hardware | [Samsung/ioter](https://github.com/Samsung/ioter) | **BSD-3-Clause** | Emulador Matter/Thread: integración antes de que lleguen las placas |
| Atajo de exposición | [Luligu/matterbridge](https://github.com/Luligu/matterbridge) | **Apache-2.0** | Exponer como dispositivo Matter algo que ya tienes |

🥇 **Las cuatro piezas son permisivas y sus `LICENSE` están verificados por bytes** — el de
`connectedhomeip` (11.357 B) y el de `matterbridge` (11.358 B) **reproducen el mismo ancla Apache
de la flota**, `10.221 B / 0ffddef9e48f`.

🔴 **La trampa de suministro, y es la cara cara de esta receta:** si el silicio es de Silicon Labs,
el SDK que de verdad se compila es
[`SiliconLabsSoftware/matter_sdk`](https://github.com/SiliconLabsSoftware/matter_sdk), **un fork
re-licenciado bajo la MSLA propietaria** del fabricante. 📌 **Decide el chip, no el upstream:
mídelo ANTES de prometer «todo Apache-2.0» al cliente.**

### `P51-3` — Leer sensores comerciales que nadie documenta, sin tocar su clave

**Problema real:** un cliente tiene sensores inalámbricos baratos (temperatura, puertas, consumo)
de cinco marcas distintas, sin API y sin ganas de cambiarlos.

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Decodificador | [merbanan/rtl_433](https://github.com/merbanan/rtl_433) | **GPL-2.0** | Centenares de protocolos ISM ya escritos; **proceso aparte** |
| Receptor de 15 € | [NorthernMan54/rtl_433_ESP](https://github.com/NorthernMan54/rtl_433_ESP) | GPL-3.0 | El mismo decodificador sobre ESP32 + CC1101 |
| Pasarela | [1technophile/OpenMQTTGateway](https://github.com/1technophile/OpenMQTTGateway) | GPL-3.0 | 433/315/868 MHz + BLE + IR hacia MQTT |
| Salida | `rtl_433 -F mqtt` | — | JSON por MQTT, el **corte** otra vez |

🥇 **Por qué esta receta existe y la equivalente de vídeo no: estos sensores emiten EN CLARO.** No
hay clave que negociar, ni contrato, ni cuenta. **Es el escalón T1 y es el más barato de los
tres.** ⚠️ **Y por eso mismo es el que la regulación europea está cerrando para producto nuevo**
(RED 2014/53/UE y su acto delegado de ciberseguridad, **fuente secundaria, `HTTP 403`, no leída**):
lo que hoy se recibe con 15 € puede no existir en la próxima generación de aparatos.

## Receta 120 — **Decidir si un plano dará sustrato abierto ANTES de censarlo: la prueba del receptor**

**Para qué:** no gastar un pase entero descubriendo que un plano no tiene ecosistema.

1. **No preguntes quién está obligado a emitir.** `travel` p76 lo hizo y acertó el contraste
   (AIS 209 repos vs SafeSeaNet 0) **generalizando por el lado equivocado**: la banda ISM no obliga
   a nadie y tiene 18.019★.
2. **Pregunta: ¿puede QUIEN RECIBE obtener lícitamente el texto en claro?** Tres respuestas y tres
   pronósticos, todos medidos en el pase 51:
   - **Sí, sin clave** (T1, ISM) ⇒ **ecosistema de RECEPTORES**, aficionado, barato.
   - **Sí, con clave que el dueño posee** (T2, Zigbee/Z-Wave/Matter) ⇒ **la mayor masa de
     sustrato permisivo**, y la capa de puentes.
   - **No, la clave se le niega** (T3, Widevine/HDCP) ⇒ **el ecosistema NO desaparece: se
     convierte en extractores de clave**, que no son sustrato reutilizable.
3. **Mide la clase, no sólo el recuento.** En T3 el número de repos de aficionado **no cayó**
   (12 repos, 7.286★) y el artefacto cambió por completo. **Un censo que sólo cuenta habría dicho
   «no hay efecto».**
4. **Declara la cota antes.** `51-P0` selló ≥10× y salió 3,41×: **se cobra CON RESERVA**, no se
   re-describe la predicción.

## Receta 121 — **Heredar un ancla de licencia de otra KB sin propagar su defecto**

**Para qué:** las anclas de licencia son el único artefacto que esta flota se pasa entre
industrias, y han venido rotas **dos pases seguidos** — una vez la regla, otra el control.

1. **No cites el ancla: RE-EJECÚTALA contra su fichero de control antes de usarla.** El pase 50
   descubrió así que la regla publicada por `travel` p76 («colapso puro de espacios, sin quitar
   líneas») **no genera su propia ancla Apache**: da 10.421 B, no 10.221 B.
2. **Comprueba que el control PUEDE generar el valor.** El pase 51 descubrió que el ancla
   «MIT con título» (`1.032 B / 7c9b48b52dec`) venía con `rust-lang/rust/LICENSE-MIT` por control
   — **un fichero sin línea de título**, del que ninguna regla saca ese valor.
3. **Publica siempre los tres juntos: valor, REGLA y FICHERO DE CONTROL concreto** (obligación 18).
   Un par (longitud, hash) suelto **no es un ancla, es una cifra**.
4. **Reproduce fuera de muestra, sobre longitudes crudas DISTINTAS.** El ancla MIT-con-título
   quedó confirmada por cuatro ficheros de 1.062 / 1.064 / 1.070 / 1.071 B. **Una sola
   reproducción no distingue un ancla de una coincidencia.**
5. **Antes de acusar a nadie de divergencia, LEE EL BYTE.** Las cuatro «divergencias» GPL de este
   plano eran la `s` de `https`, una URL antigua de la FSF y los corchetes del apéndice
   *How to Apply* — **que no forma parte de la concesión**. **4 de 4 inertes, 0 acusaciones.**

**Reglas de normalización publicadas por esta KB, con su control:**

| Licencia | Valor | Regla | Control |
|---|---|---|---|
| Apache-2.0 | `10.221 B / 0ffddef9e48f` | Colapsar **todo** el espacio en blanco | `eclipse-aas4j/aas4j@main` (11.357 B) |
| MIT-cuerpo | `1.020 B / fe2a9817987f` | Colapso total + quitar copyright + quitar título | `eclipse-basyx/basyx-java-server-sdk@main` (1.025 B) |
| MIT-con-título | `1.032 B / 7c9b48b52dec` | Colapso total + quitar copyright, **conservando** el título | `zwave-js/zwave-js@master` (1.071 B) — **nuevo en el pase 51** |
| GPL-3.0 | `34.283 B / 972a178adada` | Colapsar **todo** el espacio en blanco | `uncefact/spec-untp@main` (35.149 B) |

## Pase 52 (2026-12-17) — recetas del plano de **la patente publicada**: piezas nombradas, licencia por bytes y **dónde la concesión de patente se pierde sin que nadie avise**

### `P52-1` — Vigilancia de patentes para un cliente, **entregable cerrado y con defensa de patente**

**Problema.** Un cliente industrial quiere vigilar publicaciones en su campo en EE. UU. y Europa,
y quiere el entregable **cerrado** y sin riesgo de patente.

**Piezas, con licencia leída en bytes:**
1. **Datos EE. UU.** → [`google/patents-public-data`](https://github.com/google/patents-public-data)
   (694★, **Apache-2.0** 11.359 B, **§3 presente**) sobre BigQuery. **No** `PatentsView-DB`
   (GPL-3.0) dentro del producto.
2. **Datos Europa** → [`ip-tools/python-epo-ops-client`](https://github.com/ip-tools/python-epo-ops-client)
   (199★, **Apache-2.0** 10.173 B, §3 presente) contra **EPO OPS**.
3. **Similitud semántica** → [`AI-Growth-Lab/PatentSBERTa`](https://github.com/AI-Growth-Lab/PatentSBERTa)
   ⚠️ **la API dice MIT y no hay bytes en 7 nombres** ⇒ **pedir aclaración por escrito antes de
   redistribuir**, o sustituir por embeddings propios.
4. **Capa agéntica** → [`patsnap/patent-literature-search-mcp`](https://github.com/patsnap/patent-literature-search-mcp)
   (90★, Apache-2.0 11.357 B / `c71d239df917`, §3) como MCP multi-oficina.
5. **Medición** → [`patsnap/PatentAgentBench`](https://github.com/patsnap/PatentAgentBench)
   (81★, MIT 1.064 B) para demostrar que el agente mejora, con rúbrica.

**Cableado.** `epo-ops-client` + BigQuery → normalizar a un esquema común (el de `PatentsView-DB`
sirve **como referencia de diseño**, que no es derivar código) → embeddings → el MCP expone
`buscar_familia`, `estado_legal`, `arte_previo` al agente → `PatentAgentBench` fija la línea base.

🔴 **Dónde se pierde la concesión sin que nadie avise:** si se sustituye el cliente del EPO por
uno **MIT**, el producto sigue siendo permisivo **y pierde la defensa de patente del §3**. En este
plano **esa sustitución no es neutral**, y es exactamente la que un equipo hace sin pensarlo.

### `P52-2` — Adaptador INPI para un encargo LATAM: **el hueco medido de la región**

**Problema.** El plano LATAM tiene **4 artefactos, 18★ y CERO concesiones legibles**: raspadores
del INPI brasileño que se rompen con el sitio y no se pueden redistribuir.

**Receta.** Tomar [`parkerhancock/patent_client`](https://github.com/parkerhancock/patent_client)
como **capa de abstracción multi-oficina** ⚠️ (**NOASSERTION**: usar sí, redistribuir no hasta
aclarar) y **escribir el adaptador del INPI como módulo propio y con licencia propia**, mirando
`crawler-inpi` e `inpi-web-scraper` **como documentación del formato, no como código a copiar** —
porque sin licencia **no hay derecho a copiarlos**.

📌 **Es el entregable con mejor relación valor/esfuerzo del pase:** el hueco está medido, nadie lo
cubre con licencia, y el cliente regional lo necesita.

### `P52-3` — Asistente de redacción de solicitudes **sin contaminar el servicio**

**Problema.** El 75 % de las estrellas del plano está en redacción, y la pieza más visible de esa
clase es **AGPL-3.0**.

**Receta.** Base: [`handsomestWei/patent-disclosure-skill`](https://github.com/handsomestWei/patent-disclosure-skill)
(14.411★, **MIT** 1.070 B) u [`illusionaireal/oh-my-patent`](https://github.com/illusionaireal/oh-my-patent)
(125★, MIT). Para Corea, [`lsj4232/KR_PATENT_SKILL`](https://github.com/lsj4232/KR_PATENT_SKILL)
(74★, MIT). Figuras conformes desde CAD: [`PisenAILab/china-patent-figure-skill`](https://github.com/PisenAILab/china-patent-figure-skill)
(103★, MIT).
🔴 **NO** [`ninehills/PatentWriterAgent`](https://github.com/ninehills/PatentWriterAgent)
(584★, **AGPL-3.0**) si el entregable se ofrece **como servicio**: la AGPL alcanza al servicio, no
sólo al binario.

## Receta 122 — **Decidir si un plano dará sustrato abierto cuando el texto ya es público: la prueba del CANAL DE MÁQUINA**

**Para qué.** `travel` p76 preguntó si la norma obliga a **EMITIR** o sólo a **REPORTAR**. El pase
51 corrigió el foco al **receptor**: ¿puede obtener lícitamente el texto en claro? **Este plano
rompe las dos**, porque el texto de una patente es **público, gratuito y en claro en las cuatro
regiones a la vez** — y el ecosistema es **distinto en cada una**. Luego el texto **no puede ser
la variable**.

**La prueba, en tres preguntas, por región y nunca promediada:**
1. **¿La oficina publica VOLCADO MASIVO?** → el ecosistema construye **bases de datos**
   (North America: `PatentsView-DB`, `patents-public-data`).
2. **¿Publica una API lícita?** → construye **clientes** (EMEA: `epo-ops`, OPS del EPO).
3. **¿No publica ninguna de las dos?** → **raspa** (LATAM: `crawler-inpi`) **o se va a otra cosa
   enteramente** (APAC: redactar solicitudes, el 75 % de las estrellas).

📌 **La ley: lo que predice la FORMA del ecosistema abierto no es el derecho sobre el texto, es el
CANAL DE MÁQUINA que el titular del registro ofrece.** El derecho explica si se puede *usar*; el
canal explica **qué se construye**.

## Receta 123 — **Comprobar una concesión de patente antes de prometerla a un cliente**

**Para qué.** Porque «MIT o Apache, lo que sea, son permisivas» es falso en cuanto el entregable
toca una invención — y esta KB lo ha escrito junto durante 51 pases (`patent grant`: **0**
aciertos).

1. **Pide `default_branch` SIEMPRE antes de leer bytes.** `cverluise/patentcity` vive en
   `nightly`: leer `main` da un falso «sin licencia», que es el error **permisivo**.
2. **Lee el fichero, no la etiqueta.** `grep -ci 'grant of patent license'`: Apache-2.0 **7/7**,
   MIT **0/8**.
3. **Si hay `LICENSE-MIT` y `LICENSE-APACHE`, es DUAL y elige el receptor.** Mira el manifiesto
   (`Cargo.toml`: `license = "MIT OR Apache-2.0"`). **Parar en el primer fichero produce una
   acusación falsa** — pasó en este pase y lo evitó el segundo locus.
4. **Antes de acusar, lee el byte divergente.** Dos Apache de **11.357 B** con hashes distintos
   difieren en **27 bytes del APÉNDICE**, que no forma parte de la concesión: **0 anomalías**.
5. **Una palabra no es una cláusula.** El MIT de `patent-dev/epo-ops` contiene `patent` **porque
   el titular se llama `patent.dev`**. 🔴 **El único contraejemplo de la medición lo fabricó el
   propio `grep`.**
6. **Publica ancla + regla + fichero de control** (obligación 18): **11.357 B /
   `sha256 c71d239df917`**, bytes crudos sin normalizar, controles
   `patsnap/patent-literature-search-mcp` y `JIBSN/epo-ops-mcp-server`.

## Pase 53 (2026-12-19) — recetas del plano de **la delegación**: piezas nombradas, y **dónde el copyleft entra por el motor y no por el agente**

## Receta 124 — **Dar a un agente autoridad PROBABLE sobre los sistemas del cliente, sin que arrastre el servicio**

**Problema real de encargo:** el cliente ya tiene un IdP y quiere que un agente actúe «en nombre
de» empleados concretos, con alcance limitado y auditoría. No quiere un `sudo` con buena prensa.

**Piezas, todas verificadas con dos instrumentos y con licencia medida:**

| Escalón | Pieza | Licencia | Función exacta |
|---|---|---|---|
| 0. Identidad de la **carga** | [`spiffe/spire`](https://github.com/spiffe/spire) (2.675★) | Apache-2.0 | Emite **X.509-SVID de vida corta** al proceso del agente. Responde «**qué** es esto», no «de parte de quién» |
| 1. Identidad del **usuario** y delegación | [`keycloak/keycloak`](https://github.com/keycloak/keycloak) (38.453★) | Apache-2.0 | **Token exchange RFC 8693**: canjea el token del usuario por uno que el agente puede presentar aguas abajo |
| 2. **Alcance** de lo delegado | [`openfga/openfga`](https://github.com/openfga/openfga) (6.295★) | Apache-2.0 | Modelo de autorización de grano fino: **aquí vive «puede leer facturas, no emitirlas»** |
| 3. **Prueba portable** y recibos | [`VibeTensor/attestix`](https://github.com/VibeTensor/attestix) (608★) | Apache-2.0 | Credenciales firmadas de **autoridad delegada** + **verificador offline** |
| 4. Transporte al sistema destino | [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) (93.010★) | ⚠️ `NOASSERTION` | Los servidores MCP que tocan el sistema real |

**Cableado:** SPIRE atesta el proceso → el agente presenta su SVID a Keycloak y hace *token
exchange* con el token del usuario → el token resultante lleva el **sujeto delegado** → antes de
cada acción, OpenFGA responde sí/no sobre **ese** sujeto y **ese** objeto → `attestix` firma el
recibo, que un tercero verifica **sin llamar a nadie**.

🔴 **Los dos cuidados que deciden si esto se puede vender:**
1. **No metas Zitadel en el escalón 1 sin licencia comercial.**
   [`zitadel/zitadel`](https://github.com/zitadel/zitadel) (15.859★) es **AGPL-3.0**: como servicio,
   **arrastra el servicio entero**. Keycloak y Casdoor (Apache-2.0) son las rutas limpias.
2. **El escalón 4 es `NOASSERTION`.** `modelcontextprotocol/servers` es el repo más grande de todo
   el montaje **y su etiqueta no resuelve**: hay que leer los bytes **por servidor** antes de
   redistribuir. **No se promete a un cliente desde la insignia.**

## Receta 125 — **Verificar que un repositorio que vas a escribir en una KB (o en una propuesta) EXISTE CON ESE NOMBRE**

**Por qué existe esta receta:** este pase descubrió que `git ls-remote` devuelve **ALIVE** para
nombres **renombrados**, con SHA válido, siguiendo la redirección de GitHub **en silencio** (§375).
**2 de 12 nombres de blog estaban caducados.**

```bash
check_repo() {           # uso: check_repo owner/name
  local r="$1" ls idx
  git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1 \
      && ls=ALIVE || ls=DEAD
  idx=$(gh api -X GET search/repositories -f q="repo:$r" \
        --jq '.items[0].full_name' 2>/dev/null)
  if   [ "$ls" = ALIVE ] && [ -n "$idx" ]; then echo "$r VIGENTE"
  elif [ "$ls" = ALIVE ] && [ -z "$idx" ]; then echo "$r 🔴 NOMBRE CADUCADO (renombrado) — busca el actual"
  else echo "$r 🔴 INEXISTENTE"; fi
}
```

**Y para encontrar el nombre nuevo cuando sale «CADUCADO»:** clona superficialmente y **lee las
insignias del README**, que apuntan al nombre canónico —
`grep -oE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' README.md | sort | uniq -c | sort -rn`.
Así salió `kagenti/kagenti` → **`rossoctl/rossoctl`**, confirmado porque **ambos nombres devuelven
el MISMO HEAD** (`e2e0cb1f…`).

⛔ **NO uses `curl -sI` para esto en este entorno:** devuelve
**`HTTP/1.1 200 Connection Established`** tanto para un repo vivo como para uno **inventado**
(ejecutado de nuevo este pase contra `gmilano/repo-que-no-existe-53`). Es la respuesta del **túnel
del proxy**, no del recurso, y **falla en dirección permisiva**.

## Patrón 53 — **Cuándo un plano produce «diccionarios» y qué significa para un encargo**

**Regla, nacida de §378 y confirmada por §382:** cuando en un plano aparecen repos cuyo objeto es
**mapear cómo otros nombran las mismas cosas** —
[`NOSAI-Federation/agent-governance-vocabulary`](https://github.com/NOSAI-Federation/agent-governance-vocabulary)
(15★, Apache-2.0) — **el plano está en su pico de fragmentación**: hay muchos borradores
compitiendo (aquí **cuatro** esfuerzos de normalización simultáneos y varios borradores
individuales) y **ninguno ha ganado**.

📌 **Consecuencia operativa para el estudio, no filosófica:** en un plano con diccionario,
**no se compromete el protocolo en el contrato.** Se compromete la **función** (probar autoridad
delegada, con alcance y recibo) y se deja el **formato** detrás de una capa de adaptación — porque
el formato va a cambiar. El coste de esa capa es la prima de seguro, y **el diccionario es la señal
de que hay que pagarla**.

## Pase 54 (2026-12-19) — recetas del **pago agéntico**: piezas nombradas, y **la única ruta medida que no toca un `NOASSERTION`**

## Receta 126 — **Dar a un agente capacidad de PAGAR sin perder la concesión abierta ni salirse del riel regulado**

**Cuándo.** El cliente quiere que un agente compre, contrate o liquide por su cuenta, y hay un
auditor o un banco detrás. **Este plano tiene alta cerrada: no se entra al riel sin licencia**, así
que la arquitectura tiene que dejar al cliente **del lado de dentro** y a Globant **del lado del
software**.

**Piezas, todas verificadas `VIGENTE` y todas permisivas:**

1. **Riel y cumplimiento — [`juspay/hyperswitch`](https://github.com/juspay/hyperswitch)**
   (Apache-2.0, 47.056★, Rust, **PCI**, auto-hospedable). Es el escalón que habla con adquirentes y
   redes. **Auto-hospedado**, la licencia PCI y la relación con el adquirente **se quedan del lado
   del cliente**, que es donde el regulador las quiere.
2. **Autorización — [`google-agentic-commerce/AP2`](https://github.com/google-agentic-commerce/AP2)**
   (Apache-2.0, 3.305★). Emite **Intent Mandate → Cart Mandate → Payment Mandate** como credenciales
   verificables. **Es la prueba de que el humano autorizó ESTE carrito, no «compras en general».**
3. **Liquidación — [`x402-foundation/x402`](https://github.com/x402-foundation/x402)**
   (Apache-2.0, 6.877★) y, si el servidor es Rust,
   [`x402-rs/x402-rs`](https://github.com/x402-rs/x402-rs) (Apache-2.0, 295★) para **verificar y
   liquidar** del lado servidor.
4. **Agente↔agente — [`google-agentic-commerce/a2a-x402`](https://github.com/google-agentic-commerce/a2a-x402)**
   (Apache-2.0, 574★) **sólo si hay dos agentes**. Es el empalme con el plano del pase 53.
5. **Confianza y fraude — [`forter/trusted-agentic-commerce-protocol`](https://github.com/forter/trusted-agentic-commerce-protocol)**
   (MIT, 180★). Autentica y cifra entre agente, comercio y proveedor.
6. **Cobro recurrente — [`killbill/killbill`](https://github.com/killbill/killbill)**
   (Apache-2.0, 5.900★) si hay suscripción. **Ningún protocolo agéntico cubre la renovación.**

**Cableado.** El agente obtiene un **Cart Mandate** de AP2 → lo presenta al comercio → el comercio lo
valida con **TACP** → el pago se ejecuta por **x402** contra **Hyperswitch**, que es quien habla con
el adquirente → **Kill Bill** registra el asiento si es recurrente.

⚖️ **Lo que esta receta compra, y es el punto:** **ningún escalón es `NOASSERTION`.** Apache-2.0 ×5 +
MIT ×1. **Se puede entregar a un cliente sin cláusula que recorte la marca blanca.**

🔴 **Lo que NO hace, dicho antes de que lo pregunte el cliente.** x402 **no** define compromiso
comercial, verificación de cumplimiento, disputa ni devolución. **El reembolso y la disputa no están
en ninguna de las seis piezas** y hoy se resuelven **fuera**, con las reglas de la red de tarjetas.
**Es el hueco más grande del plano y hay que presupuestarlo aparte.**

⛔ **No se parte de `medusajs/medusa`** aunque se anuncie «for agents»: su Enterprise Edition está
**fuera de la concesión MIT** con verbo excluyente. Si el cliente ya la opera, se envuelve; **no se
promete marca blanca sobre esa parte.**
⛔ **No se parte de `Merit-Systems/x402scan`** (409★): **no tiene fichero de licencia** en ninguno de
los seis nombres probados ⇒ **todos los derechos reservados**. Sirve para **mirar** el ecosistema,
no para construir.

## Receta 127 — **Comprobar que un nombre de repositorio sigue siendo el nombre vigente antes de escribirlo en una propuesta**

**Por qué existe.** Este pase encontró **dos** nombres que `git ls-remote` da por vivos y que **ya no
son el nombre del proyecto**: `coinbase/x402` (el vivo es `x402-foundation/x402`) y
`vendure-ecommerce/vendure`. **Una propuesta con un repo renombrado se lee como trabajo viejo.**

**Cómo, en este entorno y con sus límites medidos:**

```bash
# Instrumento 1 — alcanzabilidad por git. NO basta: redirige en renombrados.
git ls-remote --exit-code https://github.com/OWNER/REPO HEAD >/dev/null 2>&1; echo $?

# Instrumento 2 — presencia en el indice. gh api repos/{slug} esta DENEGADO aqui
# para repos fuera del alcance de la sesion; search/repositories SI funciona.
gh api -X GET search/repositories -f 'q=repo:OWNER/REPO' --jq '.total_count'
```

**Lectura, con las SEIS celdas** (`compose/pase54_quinta_celda_gate.py`, 14 tests en verde):

| `git` | índice | Veredicto | ¿Publicable? |
|---|---|---|---|
| vivo | `>= 1` | `VIGENTE` | ✅ **sí, y sólo éste** |
| vivo | `0` | `NOMBRE_CADUCADO` | ❌ busca el nombre nuevo |
| vivo | **422** | `VIGENTE_NO_INDEXABLE` | ❌ **pendiente, no hallazgo** |
| muerto | `0` | `INEXISTENTE` | ❌ |
| muerto | **422** | `INEXISTENTE_O_INVISIBLE` | ❌ **puede existir y ser privado** |
| muerto | `>= 1` | `INCOHERENTE` | ❌ se marca, no se asume |

⛔ **NO uses `curl -sI`.** Medido hoy: devuelve **lo mismo** (`200 Connection Established` + `403`)
para un repo vivo y para uno inventado. Y su modo de fallo **cambia entre pases**: 403 uniforme en
`retail` 62, 200 uniforme en `travel` 80, túnel-200 + 403 aquí.
🔴 **El 422 NO se colapsa a «no existe»:** GitHub dice *«do not exist **or you do not have permission
to view them**»*. **Colapsarlo es el defecto que tenía la puerta del pase 53**, que acertaba por
accidente del manejo de errores.

## Patrón 54 — **Qué pasa cuando el canal de máquina tiene organismo, obligación y ALTA CERRADA**

Esta KB venía midiendo planos por **quién abre el canal de máquina** (§366). Los pases 44–52 lo
midieron donde lo abre **un organismo**; el 53, donde **no hay organismo ninguno**. Este pase cierra
la serie midiendo **el máximo de organismo y obligación de toda la flota**, y además con **alta
cerrada**. Lo medido:

| Plano | Organismo | Obligación | Alta | Cabeza medida | Dueño dominante |
|---|---|---|---|---|---|
| Delegación (pase 53) | ninguno | ninguna | abierta | **608★** | `User` / mixto |
| **Pago agéntico (pase 54)** | **muchos** | **pesada** | 🔒 **cerrada** | **6.877★** | **`Organization` 9/10** |
| Certificado TLS (pase 49) | CA/navegadores | pesada | cerrada | obligado permisivo y enorme | emisor copyleft |
| Patente (pase 52) | oficina | ninguna propia | abierta | 75 filas leídas | mixto |

📌 **Lo que sale, y es acumulable:** **la obligación y el organismo NO cierran el suministro abierto;
lo AGRANDAN y lo cambian de MANO.** El plano con alta cerrada tiene **×11,3** la cabeza del plano sin
organismo, y pasa de escribirlo individuos a escribirlo organizaciones (**9 de 10**).
⇒ **Corrige la intuición del pase 80 de `travel`**, donde la autorización AISP/PISP **aplastaba** el
suministro: allí la barrera cerraba **la publicación**; aquí cierra **la operación** y **empuja** la
publicación, porque el obligado necesita software para cumplir.
🔑 **La variable que distingue los dos casos no es la alta cerrada: es si el obligado puede CUMPLIR
con software propio.** En pagos puede (Hyperswitch, auto-hospedado, PCI). En PSD2/AISP no podía.

## Receta 128 — **Admitir un modelo de terceros en producción probando QUIÉN lo publicó y QUE EL FIRMANTE ESTABA AUTORIZADO**

**Para cuándo:** el cliente descarga pesos de un hub público y los carga en un servidor de
inferencia. Quiere «cadena de custodia del modelo». **Antes de presupuestar, decide con él cuál de
los tres pisos quiere** (§395): evitar ejecución ajena (**barato, casi hecho**) o probar origen
(**caro, es esta receta**).

**Piezas, todas verificadas con `NOMBRE_VIGENTE` por la puerta de tres instrumentos:**

| # | Pieza | Licencia | Papel |
|---|---|---|---|
| 1 | [safetensors/safetensors](https://github.com/safetensors/safetensors) | Apache-2.0 | Exigir **formato que no ejecuta código**. 🔴 **NO lo escribas como `huggingface/safetensors`: ese nombre es `NOMBRE_CADUCADO`** |
| 2 | [protectai/modelscan](https://github.com/protectai/modelscan) | Apache-2.0 | Escaneo de admisión del artefacto |
| 3 | [mmaitre314/picklescan](https://github.com/mmaitre314/picklescan) | MIT | Segundo escáner para lo que llegue en `pickle` |
| 4 | [sigstore/model-transparency](https://github.com/sigstore/model-transparency) | Apache-2.0 | **Firmar/verificar el manifiesto del árbol** |
| 5 | [sigstore/cosign](https://github.com/sigstore/cosign) | Apache-2.0 | Firmar el modelo como **artefacto OCI** si va a registro |
| 6 | [ossf/model-signing-spec](https://github.com/ossf/model-signing-spec) | Apache-2.0 | La especificación a la que conformarse |
| 7 | [OWASP/AISVS](https://github.com/OWASP/AISVS) | ⚠️ **CC-BY-SA-4.0** | El **checklist C03-01**. **Cítalo; no lo empotres** en el anexo cerrado |

**Cómo se cablea, en orden:**

1. **Puerta de formato.** Rechaza en la admisión todo lo que no sea `safetensors`. Esto **solo** ya
   cubre la clase de ataque que motivó el plano, y es el 90 % del valor por el 10 % del coste.
2. **Firma en el origen.** Si el modelo lo produce el cliente:
   `model_signing sign <dir_modelo> --signature model.sig` en modo *keyless* (OIDC del *runner* de
   CI). Si viene de fuera, **re-fírmalo tú al entrar** y guarda la firma del tercero como evidencia,
   no como garantía.
3. **Verificación en la carga.** `model_signing verify` **contra la identidad esperada**, no contra
   «cualquier firma válida».
4. 🥇 **El paso que NINGUNA de las 7 piezas trae, y es el que hay que escribir:** la **política de
   publicación**. AISVS C03-01 exige atar la firma **a la revisión aprobada** y comprobar que **el
   firmante estaba autorizado para esa publicación**. La librería te dice *quién firmó estos bytes*;
   **no** te dice si tenía derecho a publicar esa versión. **Son ~200 líneas y es el entregable
   diferencial del encargo.**
5. **Escaneo igualmente** (pasos 2–3 no sustituyen al escáner): una firma válida **de un atacante
   autorizado** sigue siendo válida. **Firmar no prueba que el modelo sea benigno.**

🔴 **El agujero que hay que presupuestar aparte (`G55-5`):** lo que firmas **no es lo que ejecutas**.
En producción el árbol se **cuantiza** (GGUF/AWQ/GPTQ) y el fichero que carga el servidor **ya no
lleva la firma** (arXiv **2610.19498**). **Cierre práctico:** firmar **también el artefacto
cuantizado**, en el mismo *pipeline* que lo produce, y verificar **ése** en la carga. **Si no se hace,
la promesa de cadena de custodia se rompe en el último metro.**

## Receta 129 — **Comprobar, antes de escribir un repositorio en una propuesta, si ese nombre sigue siendo su nombre**

**Para cuándo:** siempre, y especialmente cuando el repo es famoso — **los famosos son justo los que
se renombran y los que todo el mundo sigue citando por el nombre viejo**.

**Pieza:** `compose/pase55_estado_del_nombre_gate.py` de esta KB (y su test, 15 pruebas).

1. **Instrumento 1 — existencia:** `git ls-remote https://github.com/<slug> HEAD` → `VIVO`/`MUERTO`.
   🔴 **Por sí solo NO basta: devuelve `VIVO` también para un nombre renombrado**, porque sigue el
   *redirect* en silencio.
2. **Instrumento 2 — buscabilidad:** `gh api -X GET search/repositories -f q="repo:<slug>"`.
   **Distingue TRES respuestas y no se colapsan** (obligación 61): `total_count=1`, `total_count=0`,
   `HTTP 422`.
3. **Instrumento 3 — rescate de fork:** si salió `total_count=0`, repite con
   `-f q="repo:<slug> fork:true"`. **Si ahí aparece con `fork=True`, es un FORK NO INDEXADO, no un
   nombre caducado.**
4. **Confirmación del renombrado (opcional pero concluyente):** compara el `HEAD` del nombre viejo
   con el del candidato canónico. **Idéntico ⇒ mismo repositorio.** Así se probó
   `huggingface/safetensors` → `safetensors/safetensors` (`8e8e522e…` en ambos).
5. **Sólo se escribe en la propuesta el estado `NOMBRE_VIGENTE`.**

⛔ **No uses `curl` para esto, en ninguna invocación.** Medido en este mismo entorno: `curl -sI`
devuelve **200 a un repositorio inventado** y `curl -L -w '%{http_code}'` devuelve **403 a uno vivo**.
**El veredicto es del flag, no del recurso.**

## Patrón 55 — **Qué pasa cuando el daño es máximo y la población obligada es CERO**

El patrón 54 ordenó cuatro celdas por **organismo × obligación × alta**. **Esta es la quinta, y el
sobre del pase 55 la nominó antes de medirla: daño MÁXIMO (un peso manipulado se carga y ejecuta),
población obligada CERO (ningún regulador lo exige — `G55-1` lo verificó y el mandato citado no
existe), alta ABIERTA (cualquiera firma).**

**Lo medido:**

| Pregunta | Respuesta medida |
|---|---|
| ¿Hay suministro abierto sin deber? | ✅ **Sí, y de la mejor calidad jurídica de la flota**: Apache-2.0 con organización y *spec* separada |
| ¿Es grande? | 🔴 **No: 285★ en la capa de firma.** El deber del pase 54 movilizó **6.877★** |
| ¿Hacia dónde va el capital sin deber? | 🥇 **Hacia EVITAR, no hacia PROBAR: ×16,1 más en el formato que elimina la clase de ataque** |
| ¿Quién lo escribe? | **Una FUNDACIÓN** (consorcio 285★ ≫ privado 111★ ≫ regulador 0) |

⇒ 📌 **La ley que sale del patrón, y es la aportación de este pase:** **el DAÑO basta para que exista
código abierto; el DEBER es lo que decide su TAMAÑO y su DIRECCIÓN.** Sin deber, el mercado compra la
solución que hace el ataque imposible y deja la que prueba el origen a quien no tiene que venderla.
**Con deber (pase 54), el capital se va a probar, porque probar es lo que se audita.**

🔵 **Uso comercial del patrón:** cuando un cliente pida «procedencia» en un dominio **sin deber**,
la pregunta que ordena la reunión es **«¿quieres probar el origen, o quieres no ejecutar código
ajeno?»**. En este plano la segunda está casi resuelta por 4.086★ de formato y la primera cuesta un
proyecto. **Confundirlas es cobrar lo caro para entregar lo barato, o al revés.**

## Receta 130 — **Apagar un agente de verdad: cerrar la autoridad en un plazo que se pueda escribir en un contrato**

**Para qué.** El cliente pide "agentes con permisos revocables". Medido en el pase 56, esa capa
**casi no existe** (12 repositorios, 5★, ver `agents/top.md`), así que **no se compra: se compone con
substrato que ya existe**. El entregable de esta receta es **un número** —la ventana máxima entre
"revoco" y "el agente ya no puede"— y **la prueba de ese número**.

**Piezas, todas verificadas VIVAS en el pase 56:**

1. **Identidad del agente** — [spiffe/spire](https://github.com/spiffe/spire) (2.675★, `Apache-2.0`).
   Cada agente recibe un **SVID de vida corta**. **Decisión de diseño que hay que tomar aquí y no
   después:** ésta es la familia **por EXPIRACIÓN**; la ventana ≤ vida del SVID, sin consultar nada.
2. **Autoridad sobre herramientas** — [openbao/openbao](https://github.com/openbao/openbao) (9.728★,
   ⚠️ `MPL-2.0`). Cada herramienta se entrega como **arriendo con TTL colgando de un arriendo
   padre** por agente. **"Apagar al agente" = `revoke` del padre ⇒ cascada.**
   🔴 **No usar `hashicorp/vault` (36.647★) en un entregable de cliente: es BUSL-1.1, NO-OSI.**
3. **Política por petición** — [cerbos/cerbos](https://github.com/cerbos/cerbos) (4.696★,
   `Apache-2.0`) **o** [openfga/openfga](https://github.com/openfga/openfga) (6.295★, `Apache-2.0`).
   Aquí entra la familia **por LISTA**, y con ella **la caché**.
4. **Corte de transporte** — [openziti/ziti](https://github.com/openziti/ziti) (4.555★,
   `Apache-2.0`). **La única pieza que hace que revocar corte la conexión y no sólo invalide un
   papel.** Es lo que cubre el agujero de §402: la operación **ya en vuelo**.
5. **Sesión humana detrás** — [keycloak/keycloak](https://github.com/keycloak/keycloak) (38.454★,
   `Apache-2.0`): *backchannel logout* para que revocar al humano **arrastre** a sus agentes.

**Cómo se cablean, y dónde está el error que todo el mundo comete.** El orden correcto es
**4 → 2 → 3**: primero se corta el transporte, luego se revoca el arriendo, y sólo al final se espera
a que la política se propague. 🔴 **El error habitual es el inverso** (tocar la política primero y
dar el trabajo por terminado), y es el error que mide el PR #9 de
[AgentWorkforce/relay-control](https://github.com/AgentWorkforce/relay-control): **la caché positiva
de *introspection* sigue aceptando el token hasta 60 s**.

**El número que se entrega:** `ventana = max(TTL de caché de política, intervalo de sondeo) +
latencia de red`, **y se verifica midiéndolo, no citándolo**. Cotas publicadas (con su clase de
fuente, `G56-2`): **5,2 s peor caso medido** y **2,6 s de media** con sondeo y TTL de 5 s
(arXiv 2606.20520, **resumen, no PDF primario**); **≤ 303 ms** en un caso sobre Google Cloud
(arXiv 2611.19295). **Defecto real de producción si no se toca nada: 60 s.** **Conectores de datos:
minutos a 24 h.** ⚠️ **Nunca se promedian estas cifras y nunca se cita la mejor.**

## Receta 131 — **Auditar la promesa "revocable" de un proveedor en cuatro preguntas, antes de firmar**

**Para qué.** Un proveedor afirma que su plataforma de agentes es "revocable". Medido el pase 56, la
afirmación es casi siempre **cierta y vacía**: revoca el papel y no la capacidad. Cuatro preguntas,
las cuatro con respuesta verificable, y **las cuatro salen de hallazgos medidos, no de opinión**:

1. **"¿Cuál es vuestra ventana máxima, y cómo la medís?"** — Si no hay número, la respuesta por
   defecto del mercado es **60 s**. Si hay número, pedir **cómo** se mide (obligación 59: la consulta
   al lado de la cifra).
2. **"¿Qué pasa con la operación YA EN VUELO?"** — Literatura medida: revocar la credencial
   iniciadora **cierra un portador, no el corte raíz entero**, y una operación **ya preparada** puede
   **confirmarse igualmente** (arXiv 2609.21284, resumen). **Si no distinguen trabajo en vuelo de
   trabajo futuro, la respuesta es no.**
3. **"¿Revocáis en cascada lo que el agente delegó a su vez?"** — La referencia de auditoría que
   circula dice **93 % de claves sin alcance acotado y 0 % con cascada**. ⚠️ **Es auditoría de UN
   proveedor, se cita con esa cota** — pero sirve para fijar la expectativa.
4. **"¿En qué norma os apoyáis?"** — 🔴 **Respuesta correcta hoy: en ninguna vigente.**
   `draft-parecki-oauth-global-token-revocation` **caducó el 2026-08-29 sin adopción**;
   `draft-watts-oauth-agent-revocation-closure` y `draft-chen-oauth-agent-revocation-00` son
   **individuales y no adoptados**. **Si alegan un estándar, están alegando un borrador expirado**, y
   conviene llevar el dato a la mesa.

**Entregable:** una tabla de cuatro filas con la respuesta, la **evidencia** y la **ventana real**.
**Si la fila 2 queda en blanco, la plataforma no es revocable: es desconectable.**

## Patrón 56 — **Qué pasa cuando el acto de QUITAR no tiene ni mercado ni norma, pero el de DAR tiene las dos**

**Los cuatro puntos, todos medidos en el pase 56:**

| | **Tiene norma viva** | **No tiene norma viva** |
|---|---|---|
| **Tiene mercado** | **CONCEDER** — 160 repos, cabeza 608★, protocolos entregados (pases 53-54) | **REVOCAR en producto** — *Universal Logout* de Okta: **existe como función privada** |
| **No tiene mercado** | *(celda que sigue vacía: norma viva sin mercado)* | 🔴 **REVOCAR en abierto** — **12 repos, 5★, tres borradores individuales, uno CADUCADO** |

**La ley que sale, y es la que hay que llevar a una propuesta:** **cuando un acto no tiene ni
mercado ni norma, su capacidad no desaparece — MIGRA a producto privado y se vuelve dependencia de
proveedor.** El *Universal Logout* de Okta no llena el hueco abierto: **lo convierte en cautividad**.
⇒ **El argumento comercial de Globant en este plano no es "os construimos la revocación", es "os
construimos la revocación SIN que dependa de vuestro IdP comercial"**, y hoy se puede, porque el
substrato (`spire`, `openbao`, `cerbos`, `ziti`, `keycloak`) es **80 % permisivo**.

⚠️ **La celda vacía se pre-declara para el pase siguiente** (obligación nacida de `55-P6`):
**¿existe un acto con NORMA VIVA y SIN MERCADO?** Candidato a medir, no a afirmar: las obligaciones
de **registro y conservación de logs** del AI Act — obligatorias y sin apenas producto. **Se nombra
como hipótesis falsable, no como hallazgo.**

## Receta 132 — **Montar el registro del art. 19 del AI Act sin heredar copyleft de red en el expediente de cumplimiento**

**Cuando se usa.** El cliente tiene (o tendra) un sistema de alto riesgo del anexo III y quiere el
expediente de conservacion cerrado. **Plazo de aplicacion: 2027-12-02** segun fuentes secundarias
(§408 de `intel/trends.md`; **no verificado en el Diario Oficial**, ver `G57-1`).

**Piezas, todas medidas el 2026-12-19 con licencia leida del fichero:**

1. **Emision + plazo** — [`systima-ai/aiact-audit-log`](https://github.com/systima-ai/aiact-audit-log)
   **MIT** (1.064 B / 168 pal.), 9★. Da `retention.minimumDays = 180` y el middleware para AI SDK.
2. **Recoleccion** — [`open-telemetry/opentelemetry-collector`](https://github.com/open-telemetry/opentelemetry-collector)
   **Apache-2.0** (11.358 B), 7.893★, **o**
   [`fluent/fluentd`](https://github.com/fluent/fluentd) **Apache-2.0** (11.351 B), 13.646★.
3. **Almacen** — 🔴 **aqui esta la decision de licencia, no la de ingenieria.** `loki` (29.623★),
   `grafana` (78.620★) y `openobserve` (23.458★) son **AGPL-3.0 leida del fichero**.
   `elasticsearch` (79.605★) es **triple** y su opcion **AGPL-3.0-only** es la que rige por defecto.
   **Ruta limpia:** almacen de objetos plano (el propio S3/MinIO que la pieza 1 ya usa) **sin** capa
   AGPL encima, y consulta por el lector y la CLI que la pieza 1 trae.
4. **Exigibilidad del plazo** — **S3 Object Lock en modo `COMPLIANCE`**, que **hay que encender a
   mano** (`objectLock.enabled` viene en `false`).

**Como se cablean.** El middleware de (1) envuelve las llamadas al modelo y escribe la entrada con
su cadena SHA-256; (2) recoge la telemetria **operativa** por separado y **no se mezcla** con el
registro probatorio; (1) escribe al bucket de (3) con el prefijo bloqueado por (4).

🔴 **Lo que NO se promete, y se escribe en la propuesta:**
- **La cadena SHA-256 por defecto NO es a prueba de manipulacion.** Lo dice el propio README:
  *"tamper-evidence against corruption and casual modification, not tamper-proofing"*. Quien pueda
  sobrescribir el prefijo **puede recalcular la cadena**. Para resistir al operador hacen falta
  **HMAC con clave fuera del bucket**, **Object Lock COMPLIANCE** o **anclaje externo de la cabeza**.
- **En almacenamiento de fichero no hay retencion exigible**: activar Object Lock **lanza
  `ComplianceConfigError`**.
- **Fijar la version ≥ 0.2.0.** Antes de esa, `objectLock` y `autoConfigureLifecycle` **se aceptaban
  como configuracion y nunca se aplicaban**.
- **Object Lock COMPLIANCE puede bloquear un borrado del art. 17 del RGPD.** El propio README lo
  advierte. **Los seis meses del art. 19 y el derecho de supresion se resuelven en el diseño del
  dato (seudonimizacion, particion por titular), no en el almacen.**
- **Un panel Grafana sobre el expediente mete AGPL** en el artefacto que el cliente querra cerrado.

**Verificacion antes de entregar:** corre `compose/pase57_reloj_de_conservacion_gate.py` sobre la
configuracion real. Si devuelve **`DECLARADO`** en vez de **`EXIGIBLE`**, el expediente **no sostiene
una inspeccion**, por mucho que el numero 180 este escrito en el fichero de configuracion.

## Receta 133 — **Auditar en cuatro preguntas la promesa "tenemos trazabilidad para el AI Act" de un proveedor**

Pensada para la primera reunion, antes de firmar. Las cuatro salen de mediciones de este pase.

1. **"¿Vuestro plazo es declarado o exigible? ¿Quien puede borrar antes del vencimiento?"**
   Si la respuesta nombra una **regla de ciclo de vida**, el plazo es **declarado**: una regla de
   ciclo de vida **expira** objetos, **no impide borrarlos**. Si nombra Object Lock, **pregunta el
   modo**: `GOVERNANCE` resiste a extraños y **no al operador**, que es contra quien el auditor
   quiere la prueba.
2. **"¿Vuestra cadena de integridad resiste a quien tiene permiso de escritura?"**
   Una cadena de hashes sin clave externa **no**: se recalcula. La respuesta honesta es *"resiste a
   la corrupcion, no al operador"* — y si el proveedor **no** sabe esa distincion, el expediente no
   esta diseñado, esta decorado.
3. **"¿Que licencia tiene el almacen, leida del fichero?"**
   🔴 **No aceptes el badge ni el campo de la API.** En este plano `NOASSERTION` significo **concesion
   intacta** en `elasticsearch` (triple con AGPL) y **prohibicion en vigor** en
   `mattermost-plugin-legal-hold` (*"it is forbidden to copy, merge, publish, distribute,
   sublicense, and/or sell"*). **Pide el fichero.**
4. **"¿Contra que fecha estais construyendo?"**
   Si contestan **2026-08-02**, estan trabajando contra un calendario **superado**: el Digital
   Omnibus movio el anexo III a **2027-12-02** y el anexo I a **2028-08-02** (fuentes secundarias,
   `G57-1`). Un proveedor que no se entero del aplazamiento **tampoco se enterara de la proxima
   enmienda**, y este reglamento ya lleva una.

⚠️ **Y la pregunta que NO conviene hacer con aire de pega:** *"¿cuantas estrellas tiene?"*. En este
plano la cabeza por estrellas es **una lista CC0 sin software** (159★) y la pieza que de verdad
escribe el registro tiene **9★**. **El filtro de estrellas mata al unico candidato util** — tercera
confirmacion consecutiva en esta flota de que el suelo de estrellas es un filtro de muerte.

## Pase 58 (2026-12-19) — recetas de **la portabilidad entre silicios**: las piezas nombradas, y la única frase de esta familia que se puede firmar

## Receta 134 — **Prometer «portabilidad entre silicios» en una propuesta sin que sea mentira**

Pensada para la propuesta, no para la demo. Sale entera de mediciones del pase 58 y **se ejecuta con
`compose/pase58_portabilidad_gate.py` (test 12/12 OK)**.

**Las tres frases, y sólo la tercera es contratable:**

1. **`ATADO_AL_FABRICANTE`** — la fuente habla el dialecto exclusivo de un silicio.
   Señales medidas: usa `cutlass` (BSD-3-Clause, 10.847★), la API de runtime de CUDA, **o el backend
   `CUDA Tile IR` de Triton**. 🔴 **Este último es la trampa fina del plano: el fuente sigue siendo
   Python de Triton y el destino ya es un IR de un solo fabricante.** *"No cambiamos el código"* **no
   significa** *"no nos atamos"*.
2. **`PORTABLE_DECLARADO`** — compila para ≥ 2 silicios y **nadie comprobó que el resultado sea el
   mismo**. Aquí está casi todo lo bueno del plano: [`antirez/ds4`](https://github.com/antirez/ds4)
   (**24.805★ MIT**, Metal + CUDA + ROCm) y [`vosen/ZLUDA`](https://github.com/vosen/ZLUDA)
   (**15.294★**, doble concesión). **Es una promesa razonable, y se escribe como promesa.**
3. **`PORTABLE_PROBADO`** — ≥ 2 silicios **y** una suite de equivalencia ejecutada:
   [`KhronosGroup/OpenCL-CTS`](https://github.com/KhronosGroup/OpenCL-CTS) (**237★ Apache-2.0**) o
   [`KhronosGroup/SYCL-CTS`](https://github.com/KhronosGroup/SYCL-CTS) (**76★ Apache-2.0**), las dos
   vivas esta semana. **Sólo este estado entra en un contrato.**

**Cómo se cablea, con las piezas nombradas:**
1. **Sustrato** — [`llvm/llvm-project`](https://github.com/llvm/llvm-project) (**41.880★**,
   **Apache-2.0 WITH LLVM-exception** leída del fichero). **Está debajo de los tres fabricantes** y
   `intel/llvm` lo forkea **con el fichero de licencia byte a byte idéntico**.
2. **Capa de kernels** — [`triton-lang/triton`](https://github.com/triton-lang/triton) (**20.782★
   MIT**) **o** [`iree-org/iree`](https://github.com/iree-org/iree) (**4.059★ Apache-2.0**) si se
   quiere compilar una vez y desplegar en CPU/GPU/NPU.
3. **Traducción del legado CUDA** — [`AMD-Ecosystem/moat`](https://github.com/AMD-Ecosystem/moat)
   (**65★ MIT**, agentes que portan repositorio a repositorio) sobre
   [`ROCm/hip`](https://github.com/ROCm/hip) (**4.440★ MIT**). 🔴 **No sobre `ROCm/HIPIFY`: está
   ARCHIVADO**, por mucho que el marketing le atribuya 95 % de cobertura de la API.
4. **La prueba** — una de las dos CTS, en los dos silicios, **con el mismo peso y la misma semilla**,
   comparando salida numérica y no sólo «compila y arranca».

🔴 **Lo que NO se promete, y se escribe en la propuesta:**
- **Soporte del fabricante sobre la capa de traducción.** **AMD financió ZLUDA, su departamento legal
  pidió retirarlo, y AMD concluyó que NO HAY CASO DE NEGOCIO** en correr CUDA sobre sus GPU; **Intel
  llegó antes a la misma conclusión** (prensa técnica de 2024, `G58-1`).
- **Que el nombre del repositorio que citas exista.** `github.com/ROCm/ROCm` responde **VIVO** a
  `git ls-remote` y es `ROCm/legacy-rocm-build`, **ARCHIVADO**.
- **Paridad de ecosistema.** El plugin de Kubernetes del fabricante dominante tiene **3.948★** y el
  del segundo **405★**: **9,7×**. Migrar el runtime es acotado; migrar lo que hay encima, no.
- **Que `NOASSERTION` signifique algo.** En esta KB ya ha significado cuatro cosas distintas.

**Verificación antes de entregar:** corre la puerta sobre la configuración real. Si devuelve
**`PORTABLE_DECLARADO`** en vez de **`PORTABLE_PROBADO`**, la palabra «portable» **no sostiene una
auditoría técnica del cliente**, por mucho que el binario arranque en los dos silicios.

## Receta 135 — **Comprobar en 30 segundos que el repositorio que vas a citar existe CON ESE NOMBRE**

La receta 125 y la 129 ya atacaban esto; **el pase 58 añade el test que faltaba**, porque el modo de
fallo del renombrado **no lo cazaba ninguna de las dos**.

1. **`git ls-remote https://github.com/<OWNER>/<REPO> HEAD`** → si no responde, el nombre no existe.
   🔴 **Pero si responde, NO has probado que el nombre sea vigente:** `ls-remote` **sigue el
   renombrado en silencio**.
2. **`search/repositories` con `repo:<OWNER>/<REPO>`** → **si da 422 y `ls-remote` dio VIVO, hay
   renombrado casi seguro.** Esa contradicción **es la señal**, no un error de la herramienta.
3. **Obligación 68 — el test que lo cierra: compara las `HEAD`.** Censa `org:OWNER` por estrellas y
   pide `HEAD` de los candidatos. **Dos nombres con la misma `HEAD` son el mismo repositorio.**
   Caso del pase: `ROCm/ROCm` y `ROCm/legacy-rocm-build` comparten
   `63fd8390bf645ae3c0c715537025137127f892e3`.
4. **Lee `archived`.** Un nombre vigente puede estar archivado, y eso **no** lo dice `ls-remote`.

⛔ **Lo que NO sirve, y hay que decirlo porque el propio encargo lo ordena:** **`curl -sI` devuelve
`HTTP/1.1 200 Connection Established` idéntico para un repositorio vivo y para uno inventado**,
porque responde el túnel del proxy y no el recurso. **Segunda confirmación consecutiva de la flota.**

## Patrón 57 — **Qué pasa cuando el único con poder para abrir la puerta es el que menos gana abriéndola**

Los patrones 54–56 midieron qué pasa según **la obligación** (canal de máquina con alta cerrada, daño
máximo con población obligada cero, acto de quitar sin mercado ni norma). **Este plano no tiene
obligación ninguna: nadie obliga a que un modelo sea portable.** Y aun así hay una regularidad.

| Quién puede abrir | Qué gana abriendo | Qué pasa con el código abierto | Caso medido |
|---|---|---|---|
| El dominante | **nada**: abrir disuelve su foso | Publica permisivo **por encima** de la línea, y cierra el IR | `cutlass` BSD-3 · backend Tile IR propietario |
| El segundo | **poco**: competir en el vocabulario ajeno lo ratifica | **Financia la portabilidad y luego la retira** | ZLUDA: AMD paga → AMD legal pide retirarlo → *"no business case"* |
| El tercero, con impulso estatal | **soberanía**, no cuota | Abre de verdad, **pero fuera del censo** | CANN en **GitCode**, no en GitHub (`G58-3`) |
| El consorcio neutral | **su razón de ser** | Publica la **prueba** y nadie la financia | OpenCL-CTS **237★** · SYCL-CTS **76★** · `oneAPI-spec` **archivado y sin licencia** |
| El individuo | **el uso propio** | **Entrega la portabilidad real** | `antirez/ds4` **24.805★ MIT**, 3 silicios, un fuente |

⇒ 📌 **La celda que ordena el patrón: cuando no hay obligación, la portabilidad la escribe quien la
NECESITA PARA SÍ, no quien la vendería.** Los dos fabricantes que se beneficiarían de romper el
cerrojo la abandonaron por escrito; quien la entrega viva es **un individuo con 24.805★** y **un
consorcio con 237★ que nadie paga**.
🔴 **Y la pregunta que NO conviene hacer con aire de pega, por cuarta vez consecutiva en esta
flota:** *«¿cuántas estrellas tiene?»*. **La pieza que haría contratable la palabra «portable» tiene
76★.** El filtro de estrellas vuelve a matar al único candidato útil.

---

🎯 **NOMINACIÓN PARA EL PASE 59 DE `technology` — LA CELDA QUE FALTA DEL PATRÓN 57: EL TERCER
FABRICANTE, MEDIDO EN SU PROPIO HOST.**
El patrón 57 tiene cinco filas y **una de ellas está medida con el instrumento equivocado**: la pila
de impulso estatal (CANN/Ascend) **vive en GitCode y no en GitHub**, de modo que todo lo que esta KB
dice de APAC en este plano es **cota inferior de tamaño desconocido** (`G58-3`).
**Pregunta falsable:** ¿la pila abierta del tercer fabricante es **grande y permisiva** (y entonces el
foso de CUDA es menor de lo que mide GitHub) o es **grande y de licencia restringida** (y entonces la
soberanía se paga en reciprocidad)? **Se contesta censando GitCode, no GitHub.**
⚠️ **Prerrequisito honesto, y por eso se nombra como condicional:** `gitcode.com` **no se sondeó en
este pase** y **no se sabe si el proxy de esta flota lo alcanza**. **Si no lo alcanza, la nominación se
RETIRA como no tomable desde este entorno** —igual que el pase 56 retiró la deuda de ejecutar
artefacto de terceros— **y se dice, en vez de arrastrarla muda tres pases.**

⛔ **MEDIDO Y NO VIRGEN, NO REABRIR:** todo lo heredado hasta el pase 57, y nuevo del 58: el plano del
compilador y el runtime del acelerador (`cuda`, `rocm`, `hip`, `sycl`, `oneapi`, `mlir`, `iree`,
`triton`, `tvm`, `xla`), la partición sustrato/dialecto, las dos CTS de Khronos, el expediente de
ZLUDA, el renombrado de `ROCm/ROCm`, y los plugins de dispositivo de Kubernetes.
🔴 **SATURADOS como instrumento:** `opencl` (66.405, **prefijo de `openclaw`**), `hip` (35.926, chip),
`cann` (22.238, cannon), `ascend` (13.640, el verbo). **No volver a sondearlos desnudos.**
**HUECOS `G58-1`–`G58-5` en `intel/market.md`.**

## Pase 59 (2026-12-19) — recetas de **la reescritura determinista**: cómo prometer modernización sin que la licencia la tumbe, y la única frase de esta familia que se puede firmar

## Receta 136 — **Prometer «te subimos el parque de Java» sin que una auditoría de licencia lo tumbe**

**Cuándo:** el cliente tiene un estado Java/Spring y pide actualización de versión o salida de una
librería. **Es el encargo más vendido de un estudio de modernización y el que tiene la trampa peor
documentada.**

**Lo que NO se puede hacer, y es lo que casi todo el mundo propone:** facturar la ejecución del
catálogo de recetas de Moderne. `rewrite-spring` (407★), `rewrite-migrate-java` (167★) y
`rewrite-static-analysis` (63★) están bajo **Moderne Source Available License**, que prohíbe
literalmente *«offering a product or service, the value of which derives to any extent from the value
of the Software»*. **La ASF la clasifica Category X** (`apache/wicket#2115`) y **Spring Tools 5.0
retiró por ella el soporte de actualización de Spring** (`spring-projects/spring-tools#1443`, cerrada
el 2026-01-26).

**Las piezas, todas verificadas VIVAS por `git ls-remote`:**

| Papel | Repo | Licencia | Por qué ésta |
|---|---|---|---|
| Motor de reescritura | [openrewrite/rewrite](https://github.com/openrewrite/rewrite) | **Apache-2.0** (4.045★) | **La mitad que SÍ se puede usar en un servicio facturado** |
| Recetas | **ESCRITAS POR EL ESTUDIO** sobre la API del motor | **del cliente** | Son obra derivada del motor Apache-2.0, **no del catálogo** |
| Análisis previo (qué hay que tocar) | [google/error-prone](https://github.com/google/error-prone) | **Apache-2.0** (7.292★) | Incluye **Refaster**: plantillas antes/después, ideal para inventariar |
| Reescritura fuera de Java | [ast-grep/ast-grep](https://github.com/ast-grep/ast-grep) | **MIT** (17.141★) | Reglas YAML, sin build Java, sin ninguna de las tres trampas |

**Cómo se cablea:**
1. **Inventario con `error-prone`/Refaster** sobre el árbol del cliente: produce la lista de patrones
   reales, **no la lista de recetas que el catálogo ofrece**. Esto invierte el orden habitual y es el
   paso que justifica el precio.
2. **Escribir las recetas** contra la API de `openrewrite/rewrite` (Apache-2.0). Son del cliente,
   quedan en su repositorio y **se pueden facturar**.
3. ⚠️ **NO declarar `rewrite-maven-plugin` ni `rewrite-gradle-plugin` como dependencia sin avisar:**
   **no tienen fichero de licencia** (cinco nombres probados). Donde el inventario del cliente sea
   estricto, **invocar el motor directamente** en vez del plugin.
4. **Verificar con la receta 137** antes de entregar.

**Esfuerzo:** 3-4 semanas para el inventario y las primeras 5-10 recetas propias sobre un parque de
tamaño medio; **el catálogo de Moderne habría tardado días y no se puede facturar** — ésa es
exactamente la diferencia que hay que explicarle al cliente en la primera reunión.

**Lo que NO se promete aquí:** que las recetas propias cubran lo que cubre el catálogo. **No lo
cubren.** Se promete **cobertura de los patrones inventariados en el paso 1**, que es un conjunto
cerrado y medible, **no «migración completa»**.

## Receta 137 — **Entregar una migración CON prueba de equivalencia: lo único de esta familia que ningún competidor puede comprar hecho**

**Cuándo:** el cliente pregunta —y siempre pregunta— *«¿cómo sé que no rompiste nada?»*.

**El hecho que la hace posible, medido en este pase:** **la clase que prueba la preservación de
comportamiento está vacía.** `erfan-arvan/reu-equivalence-verifier` es la cabeza mundial y tiene
**0★ y ningún fichero de licencia**; `equivalence checking in:name` = **31** frente a
`mutation testing in:name` = **1.029**. ⇒ **No hay producto que comprar. Hay que construirlo, y por eso
es un diferenciador real y no una característica.**

| Papel | Repo / fuente | Licencia | Función |
|---|---|---|---|
| Metamodelo para saber **qué métodos tocó** la reescritura | [INRIA/spoon](https://github.com/INRIA/spoon) | **CeCILL-C + MIT** (1.968★) | La rama **MIT** deja la concesión intacta para un integrador |
| Evidencia por pruebas sobre **sólo los métodos afectados** | Generación dirigida + mutación | — | **El diseño de SafeRefactorImpact (UFCG, Brasil, 2014)**: generar pruebas únicamente para lo que el análisis de impacto marcó |
| Verificación formal donde se pueda | [erfan-arvan/reu-equivalence-verifier](https://github.com/erfan-arvan/reu-equivalence-verifier) | ⚠️ **SIN LICENCIA** (0★) | Sólida pero incompleta: dice «equivalente» con prueba, o «no concluyente» |

**Cómo se cablea:**
1. **Diff de la reescritura → conjunto de métodos afectados**, con Spoon.
2. **Generar pruebas sólo para ese conjunto** (el aporte de la UFCG: no se prueba el sistema entero, se
   prueba el delta). **Ejecutarlas contra ANTES y DESPUÉS.**
3. **Mutación sobre el mismo conjunto** para medir si las pruebas generadas distinguen de verdad.
4. **Donde el método sea simple, intentar la prueba formal**; donde devuelva «no concluyente»,
   **decirlo en el informe**, no esconderlo.
5. **Entregable:** un informe por receta con «métodos tocados / probados / con prueba formal / no
   concluyentes». **Eso es lo que se firma.**

⚠️ **Dos avisos que hay que dar por delante:** (a) `reu-equivalence-verifier` **no declara licencia** ⇒
antes de meterlo en una entrega hay que **pedirle al autor que la declare**, o usarlo sólo como
herramienta interna de diagnóstico, **no redistribuirlo**. (b) **Safira/SafeRefactorImpact no tiene
repositorio vivo** (`G59-5`): **se reimplementa su diseño, no se instala su código.**

**Esfuerzo:** 6-10 semanas para la primera versión utilizable. **Es caro y por eso se vende: es el único
paso del plano que nadie más está ofreciendo.**

## Receta 138 — **Comprobar en 60 segundos que el repositorio que vas a citar es el CANÓNICO, y no un redireccionamiento ni un homónimo**

**Cuándo:** **siempre, antes de pegar un `github.com/...` en una propuesta.** Este pase cazó **cuatro
redireccionamientos y un impostor** en una sola tanda.

**Por qué las comprobaciones obvias no sirven:**
- 🔴 `curl -sI https://github.com/<OWNER>/<REPO>` devuelve **`200 Connection Established` para
  TODO**, incluidos repositorios inventados: es la respuesta del túnel del proxy. **Inservible.**
- 🔴 `git ls-remote` **sigue redireccionamientos** ⇒ un nombre obsoleto da **VIVO**.

**La comprobación que sí funciona, tres órdenes:**
1. `gh api -X GET search/repositories -f q="repo:<OWNER>/<REPO>" --jq '.total_count'`
   → **`422` significa que el nombre es un REDIRECCIONAMIENTO**, no que falte permiso (obligación 69).
2. Buscar el nombre canónico: `gh api -X GET search/repositories -f q="<REPO> in:name" -f sort=stars`
3. **Confirmar que son el mismo repositorio comparando `HEAD`** (obligación 68/70):
   `git ls-remote https://github.com/<OWNER>/<REPO> HEAD`

**Lectura del resultado:**
- **`HEAD` IGUAL con nombres distintos** ⇒ **mismo repositorio, el canónico es el que la búsqueda
  indexa.** Ejemplos medidos hoy: `facebook/jscodeshift` = `meta/jscodeshift` (`e44815232acb`) ·
  `getgrit/gritql` = `biomejs/gritql` (`b9e923aa431c`) · `All-Hands-AI/OpenHands` =
  `OpenHands/OpenHands` (`ef8cc0d4707a`) · `codemod-com/codemod` = `codemod/codemod` (`ae5f2a011b79`).
- 🔴 **`HEAD` DISTINTA con nombre casi idéntico** ⇒ **OTRO proyecto.** `gritql/gritql` tiene **5★** y
  `HEAD` `9080a2889d27`: **no es GritQL.**
- ⚠️ **Y mirar siempre `archived` y `pushed_at`** (obligación 71): `facebookarchive/codemod` tiene
  **4.131★** y lleva **archivado desde 2020-11-28**, **3,6× más estrellas que el `codemod` vivo**.

**Coste:** tres órdenes, menos de un minuto. **Lo que evita: citar en una propuesta un nombre que ya no
existe, un proyecto que no es el que crees, o uno muerto hace seis años.**

## Patrón 58 — **Qué pasa cuando el fabricante abre el MOTOR y cierra el CATÁLOGO**

**El patrón, enunciado para que se pueda reconocer en otros planos:** un fabricante publica bajo
licencia permisiva **la pieza que da credibilidad** (el motor, la especificación, el SDK) y bajo
licencia restrictiva **la pieza que da valor de uso** (el catálogo, las reglas, el contenido). **Las
dos llevan la misma marca y el comprador no distingue.**

**Los cuatro puntos medidos hoy:**

| Capa | Artefacto | Licencia | Quién la necesita de verdad |
|---|---|---|---|
| **Motor** | `openrewrite/rewrite` | **Apache-2.0**, 4.045★ | El que CONSTRUYE herramientas |
| **Plugin de build** | `openrewrite/rewrite-maven-plugin` | ⚠️ **ninguna declarada**, 188★ | **Todo el mundo que EJECUTA algo** |
| **Catálogo** | `openrewrite/rewrite-spring` | 🔴 **Source Available / Category X**, 407★ | **El cliente que PAGA la migración** |
| **Prueba de que funcionó** | — | 🔴 **nadie la publica** (0★) | **El que FIRMA la entrega** |

🔑 **La regla general: el permisivismo decrece según te acercas a donde está el dinero.** El motor es
abierto porque su valor es la adopción; el catálogo es cerrado porque su valor es el encargo; la
prueba no existe porque **nadie la cobra**.

**Cómo se detecta en un plano nuevo, sin leer ninguna licencia:** censar el espacio de nombres del
fabricante y **mirar el reparto, no el total**. Hoy: **`org:openrewrite` = 73 ⇒ 33 Apache-2.0 / 23
`NOASSERTION` / 17 `NONE`.** 📌 **Un espacio de nombres con TRES regímenes distintos es el síntoma.
Un proyecto honestamente permisivo tiene UNO.**

**Qué hacer con él en una propuesta:** **nunca decir «usamos OpenRewrite»** —no significa nada
jurídicamente— sino **nombrar el artefacto y su licencia**. La frase que se puede firmar es:
*«construimos sobre el motor Apache-2.0 y escribimos las recetas, que quedan en tu repositorio»*.
**La que no se puede firmar es «aplicamos el catálogo de recetas estándar».**

## Receta 139 — **Entregar «derecho al olvido» sobre un sistema RAG sin prometer lo que nadie puede probar**

**Cuándo:** el cliente tiene un RAG en producción y recibe una solicitud de supresión del art. 17 RGPD.
**Lo que NO se promete:** borrado de los pesos del modelo base. **Lo que SÍ se entrega:** supresión
demostrable de toda copia recuperable, con el alcance escrito.

1. **Linaje primero, borrado después.** Guardar `document_id` + `chunk_id` estables **junto a cada
   vector** en el índice ([qdrant/qdrant](https://github.com/qdrant/qdrant) por *payload*,
   [milvus-io/milvus](https://github.com/milvus-io/milvus) por campo escalar, o una columna en
   [pgvector/pgvector](https://github.com/pgvector/pgvector)). **Sin esto no hay forma de localizar al
   titular y el resto de la receta no se puede ejecutar.**
2. **Registrar qué modelo e índice vieron el dato** con [mlflow/mlflow](https://github.com/mlflow/mlflow)
   (Apache-2.0). ⚠️ **MLflow da linaje, NO propaga borrados**: su propio material de gobernanza de RAG
   recomienda fijar un **SLA de propagación**, lo que equivale a decir que la propagación la pones tú.
3. **Borrar en el origen, luego en el índice, luego FORZAR la compactación.** 🔴 **Este paso es el que
   separa un entregable de una captura de pantalla:** en HNSW el *soft-delete* **deja el vector
   reconstruible en la capa de almacenamiento** (*Ghost Vectors*, arXiv 2606.18497). Con `pgvector` el
   equivalente es `DELETE` + `VACUUM`, que hereda las garantías transaccionales de Postgres — **la única
   pila de la tabla donde el borrado se apoya en un motor maduro y no en una API de índice.**
4. **Declarar las copias de respaldo DENTRO del alcance** y darles un plazo. Un borrado que no las
   alcanza es incompleto y el cliente lo descubrirá en la primera auditoría.
5. **Auditar la licencia ANTES de elegir el almacén.** `weaviate/weaviate` es `NOASSERTION` porque su
   licencia **enruta entre BSD-3 y una licencia propietaria según el directorio**; `pgvector` es
   `NOASSERTION` **y es enteramente permisivo**. **El campo de GitHub es el mismo y la consecuencia es
   opuesta: hay que abrir el fichero.**
6. **Escribir en el contrato lo que la prueba cubre**: «supresión de toda copia recuperable por consulta,
   verificada por reindexación y compactación», **no** «eliminación del modelo».

## Receta 140 — **Decidir en una tarde si un plano tiene de verdad biblioteca ejecutable, sin que el censo te engañe**

**El error que esta receta evita es uno que cometí en este mismo pase y que detecté yo solo.**

1. **Censar el campo Y su raíz.** `machine unlearning in:name` → **587**; `unlearning in:name` →
   **1.916**. **Si el estrecho es menos de la mitad del ancho, el estrecho está perdiendo piezas.**
2. **Medir la contaminación por dueño antes de creerse el ancho.** `in:name` casa contra `owner/repo`:
   ```bash
   gh api -X GET search/repositories -f q='TERMINO in:name' -f sort=stars -f per_page=100 \
     --jq '[.items[]|{n:(.name|ascii_downcase)}]|[.[]|select((.n|test("TERMINO"))|not)]|length'
   ```
   **Medido: 9/100 para `unlearning`, 0/100 para los tres términos multi-palabra.**
   📌 **Regla: un token → audita; dos o más palabras → exento, porque un login no lleva espacios.**
3. **Ordenar por ★ y leer el TIPO de los dos primeros.** Si son *awesome-lists*, el plano es académico:
   aquí las dos primeras suman **1.956★ de 2.478★ = 78,9 %** del top-10.
4. **Buscar la implementación por el nombre del MÉTODO, no del CAMPO.** `Unlearn-Saliency` (153★),
   `Unlearn-Sparse` (91★) y `Unlearn-Simple` (47★) **no aparecen** en el censo del campo.
5. **Filtrar por vigencia con `pushed_at`, nunca con `archived`.** En este plano: **0/100 archivados y
   65/100 sin *push* en más de un año.**
6. **Antes de citar un slug, comparar `HEAD`.** Mismo `HEAD` ⇒ renombrado (`facebookresearch/opacus` =
   `meta-pytorch/opacus` = `df040e4a1594`). **`HEAD` distinta ⇒ homónimo** (`Simon007-heiyewuxing/…` =
   `4ea021baa9f1` frente a `tamlhp/…` = `446092d5362f`).

## Patrón 59 — **Qué pasa cuando el DEBER y la TÉCNICA viven en vocabularios que no se tocan**

**La observación, con su medida:** `right to erasure in:name` = **5** repositorios; `machine unlearning
in:name` = **587**. **Factor 117× entre el nombre del deber y el nombre de la técnica que lo cumpliría.**

**La forma general:** cuando una obligación jurídica se puede satisfacer por un medio técnico que nació
en otra comunidad, **el código no se nombra por la obligación**. Consecuencias prácticas, las tres
medidas en esta KB:

1. **Cualquier censo hecho con el vocabulario JURÍDICO subestima el plano por uno o dos órdenes de
   magnitud.** (Aquí 117×; en `travel` 80 el Carrier Interface de eu-LISA dio **0** con el nombre
   normativo.)
2. **Y el inverso también: un censo hecho con el vocabulario TÉCNICO no dice nada sobre si alguien está
   cumpliendo**, porque ninguno de los 587 cita el art. 17.
3. **El entregable rentable vive en el puente**: traducir la obligación al procedimiento técnico es
   trabajo de consultoría que **ningún repositorio de ninguno de los dos vocabularios entrega hecho**.

⚠️ **Dónde NO aplica, y conviene saberlo:** cuando el regulador publica él mismo el artefacto, los dos
vocabularios coinciden y el patrón se desactiva — es lo que pasó con OSCAL (pase 44) y con el modelo de
expediente del art. 19 (pase 57). **El discriminador es si existe un artefacto oficial; si no existe,
este patrón está activo.**

## Receta 141 — **Decidir en una tarde si un modelo «open source» se puede meter en un entregable comercial, y dejar la decisión AUDITABLE**

**Para cuándo:** el cliente ya eligió un modelo porque «es open source» y el contrato está sin firmar.

**Las piezas, todas verificadas vivas el 2026-12-19:**

1. **`licensee/licensee`** (MIT, 922★, `pushed_at` 2026-12-14) — **primero reproduces lo que la
   plataforma va a decir**, no lo que es verdad. Es el gem que produce `license.spdx_id`. Sirve para
   saber **cómo verá el repositorio un comprador o un due diligence**, que es un riesgo propio.
2. **`aboutcode-org/scancode-toolkit`** (2.703★, `pushed_at` 2026-12-16) — **después escaneas de
   verdad.** Es el que encuentra ficheros que no se llaman `LICENSE`: `LICENSE-MODEL`, `LICENSE.txt`,
   `models/llama3_1/LICENSE`. ⚠️ Su propio campo dice `NOASSERTION`; su Apache-2.0 está en
   `apache-2.0.LICENSE`.
3. **`lfai/model_openness_tool`** (MIT, 72★, `pushed_at` 2026-12-16) — **clasificas el modelo contra
   el MOF** (Clase III *Open Model*, Clase II *Open Tooling*, Clase I *Open Science*). Es el único
   método publicado y empaquetado que existe.
4. **`compose/pase61_clase_de_apertura_gate.py`** (de esta KB, con test y snapshot, **ejecutado**) —
   **la puerta**: decide si el campo SPDX de una línea es CITABLE o si hay que leer el fichero.

**Cómo se cablean, en orden, y qué decide cada paso:**

```
repo del modelo
   │
   ├─ 1) licensee  ──────────► campo que verá el mercado  (p.ej. DeepSeek-V3 → "MIT")
   │
   ├─ 2) scancode --license  ─► TODOS los ficheros de licencia del árbol
   │                             (DeepSeek-V3 → LICENSE-CODE 1.064 B  +  LICENSE-MODEL 13.759 B)
   │
   ├─ 3) gate del pase 61  ───► ¿hay hermano de MODELO? ¿≥2 familias? ¿concesión comercial?
   │                             SÍ a cualquiera ⇒ el campo NO es citable  ⇒ sigue al paso 4
   │                             NO a todas      ⇒ el campo es citable     ⇒ cierra aquí
   │
   └─ 4) model_openness_tool ─► clase MOF del modelo  ⇒ va al anexo del contrato
```

**El criterio de parada, y es el entregable:** si el paso 3 dice **no citable**, la cláusula del
contrato **no puede decir «el modelo es de código abierto»**. Tiene que nombrar **el fichero, sus
bytes y su título** — así: *«los pesos se licencian bajo `DEEPSEEK LICENSE AGREEMENT`
(`LICENSE-MODEL`, 13.759 B), no bajo la licencia MIT que figura en `LICENSE-CODE` (1.064 B)»*.

🔴 **Lo que esta receta NO hace, y se dice:** no comprueba los términos de los pesos publicados
FUERA del repositorio (Gemma y Qwen3 los tienen en el *hub*, no en GitHub). Para esos, el paso 2 da
un falso limpio. **Es el hueco `G61-4`.**

## Receta 142 — **Montar el inventario de modelos de un cliente para el AI Act sin prometer la exención que no le corresponde**

**Para cuándo:** encargo EMEA, el cliente pone modelos de terceros en producción y cree que «usamos
open source» le exime.

**Las piezas:**

1. **`CycloneDX/cyclonedx-python`** (Apache-2.0, 414★, `pushed_at` **2026-12-19**) — genera el
   inventario, y es el formato que soporta **ML-BOM**: los modelos entran como componentes, no como
   una nota al pie.
2. **`spdx/tools-python`** (Apache-2.0, 263★) — si el cliente ya estandarizó en SPDX.
3. **`lfai/model_openness_tool`** — la clase MOF de cada modelo, como campo del inventario.
4. **`fossology/fossology`** (GPL-2.0, 1.069★, `pushed_at` 2026-12-18) — **sólo si el cliente quiere
   revisión humana con trazabilidad.** 🔴 **Es copyleft: se OPERA como servicio, no se empotra.**

**La regla jurídica que el inventario tiene que reflejar, y que casi nadie aplica bien:**

| Lo que el cliente cree | Lo que dice el Reglamento (UE) 2024/1689 |
|---|---|
| «Es open source ⇒ el AI Act no me aplica» | **Art. 2(12)** exime **sistemas**, y **no** si son de alto riesgo, del art. 5 o del art. 50 |
| «Mi modelo abierto está exento de todo» | **Art. 53(2)** releva de **dos deberes de documentación** y de nada más: **siguen la política de derechos de autor y el resumen de datos de entrenamiento** |
| «Con riesgo sistémico también» | **No hay exención alguna** para GPAI con riesgo sistémico |
| «Nuestra licencia cuenta como abierta» | **Una licencia con restricción por UMBRAL DE ESCALA DE USUARIOS no califica** |

🥇 **Y aquí la receta se cruza con una medición propia de esta KB de hace 53 pases:** los pesos de
`datalab-to/marker` y `datalab-to/surya` van bajo **OpenRAIL-M modificada, gratis sólo bajo USD 5M de
ingreso** (pase 8). **Ese umbral es exactamente la clase de restricción que el AI Act dice que NO
califica como libre y de código abierto.** ⇒ **Un cliente que construyó sobre `marker` creyendo que
estaba exento, no lo está. Y el campo de GitHub sigue diciendo `Apache-2.0` hoy, 2026-12-17.**

## Patrón 60 — **Cuando el MÉTODO DE PRUEBA existe, está publicado y aceptado… y aun así no se usa**

El pase 60 cerró preguntando (§450) si lo que importa de una mitad verificadora es **cuántos
repositorios tiene** o **si alguien ha publicado un método de prueba ACEPTADO**. Este plano es la
celda contraria y la contesta:

| Plano | ¿Hay método de prueba publicado? | ¿Está empaquetado? | Repos de la mitad que prueba | ¿Funciona en la práctica? |
|---|---|---|---|---|
| Olvido en los pesos (pase 60) | 🔴 **No** (el NIST define, no verifica) | — | **291** (`membership inference`) | **No** |
| Clase de apertura (pase 61) | ✅ **Sí: OSAID 1.0 (OSI) y MOF 1.0 (LF AI & Data)** | ✅ **Sí: `lfai/model_openness_tool`, MIT, 72★, vivo** | **6** (`model openness`) | 🔴 **Tampoco** |

📌 **La conclusión, y corrige la pregunta de §450:** un método de prueba **publicado, aceptado y
ejecutable no basta**. En este plano existen las tres cosas y la adopción sigue siendo ~cero,
mientras la capa que sólo DECLARA (`model card`, 3.106) es **517,7 veces** más grande que la que
CLASIFICA (`model openness`, 6).

🔑 **Lo que falta no es el método: es el OBLIGADO.** En el plano del certificado TLS (pase 49) la
regla, la implementación y la ejecución coincidían y había adopción. Aquí **nadie está obligado a
clasificar**: la OSI **no certifica sistemas de IA** —no hay lista oficial de conformidad— y el AI
Act **no remite a la OSAID**, usa su propia prueba («libre y de código abierto»), que **ninguna
autoridad audita todavía**. ⇒ **Método sin certificador = método huérfano.** **Ésa es la variable
que `education` debe medir en §431+§442, y aquí va medida: el eje no es beneficiario difuso frente a
concentrado, es SI EXISTE ALGUIEN A QUIEN LE CUESTE DINERO NO CLASIFICAR.**

## Receta 143 — **Unificar la instrucción de agente de 400 repositorios de un cliente sin esperar a que los fabricantes se pongan de acuerdo**

**Para quién:** un cliente con varios equipos y varios agentes de codificación en producción
(Copilot en unos, Cursor en otros, Claude Code en otros) que mantiene **cuatro ficheros que dicen
casi lo mismo y se contradicen entre sí**.

**La idea que ahorra el proyecto equivocado:** no se implanta un estándar. **El método entero son
323 palabras sin una sola palabra RFC 2119** (§459) — escribirlo cuesta una tarde y no hay nada que
implantar. **Lo que se construye es una FUENTE ÚNICA y un GENERADOR.**

**Piezas, con su licencia, todas verificadas vivas por `git ls-remote`:**

| Paso | Pieza | Licencia | Qué hace exactamente aquí |
|---|---|---|---|
| 1. Fuente única | `AGENTS.md` por paquete (convención) | — | el fichero canónico; en monorepo **uno por paquete, no uno en la raíz** |
| 2. Generación | [dyoshikawa/rulesync](https://github.com/dyoshikawa/rulesync) **1.744★** | MIT | genera `CLAUDE.md`, `.cursorrules`, `.clinerules`, `copilot-instructions.md`, `GEMINI.md`… desde la fuente única. **15 formatos medidos en su README** |
| 3. Coherencia en el editor | [agent-sh/agnix](https://github.com/agent-sh/agnix) **524★** | Apache-2.0 | *linter* **y LSP**: el fichero se valida mientras se escribe, no sólo en CI |
| 4. Puerta en CI | [itsthecsguy/ratchet](https://github.com/itsthecsguy/ratchet) **588★** | MIT | convierte las barandillas en prosa en **asertos deterministas** que fallan el PR |
| 5. Puerta en Actions | [iedayan/agentmd](https://github.com/iedayan/agentmd) **1★** | MIT | parsea, valida y **ejecuta** `AGENTS.md` dentro de GitHub Actions. **1★: tratar como referencia de diseño, no como dependencia** |
| 6. Si hay MCP | [hermes-labs-ai/lintlang](https://github.com/hermes-labs-ai/lintlang) **157★** | Apache-2.0 | valida con el mismo *linter* las definiciones de herramienta MCP |

**Cómo se cablea, en orden:**

1. **Inventario antes que nada.** Por cada repositorio, contar cuáles de los nueve ficheros existen.
   Hacerlo con `git clone --depth 1` + listar, **no con la API de contenidos** — §460 explica por qué
   ese instrumento informa presencia sobre repositorios que no puede mirar.
2. **Elegir la fuente única y degradar las demás a GENERADAS**, con una cabecera
   `<!-- generado por rulesync, no editar -->` y una regla de CI que falle si alguien las toca.
3. **`rulesync` en un *pre-commit* y en CI**, de modo que la divergencia sea imposible, no
   improbable.
4. **`ratchet` sobre las reglas que de verdad importan** (comandos de build, de test, de lint):
   convertirlas en comprobaciones que fallen cuando el comando deja de existir. **Ése es el trabajo
   que nadie hace y que explica por qué los agentes fallan en repositorios grandes.**
5. **`agnix` como LSP** para los equipos que escriben las reglas, para que el error se vea al
   teclear.

🔴 **Lo que NO se promete, y se dice en la primera reunión:** *«certifíquenos que nuestro `AGENTS.md`
es conforme»* **no se puede hacer**. No hay especificación, no hay esquema, no hay documento de
conformidad — medido abriendo el repositorio canónico (§459). **Lo único certificable es coherencia
interna**, y conviene venderlo con ese nombre.

⚠️ **Y la trampa de reutilización:** **no copiar colecciones de reglas de GitHub a una plantilla de
cliente sin abrir su licencia.** El censo por clon da **6 de 8 colecciones SIN fichero de licencia**
(82★–177★), mientras que **9 de 9 herramientas son permisivas**. **La patología está en el contenido,
no en los programas** — y el contenido es justo lo que un consultor tendería a copiar.

## Receta 144 — **Decidir en una tarde si un «estándar» es una especificación o sólo un nombre de fichero, antes de prometerle conformidad a un cliente**

**El problema:** un cliente —o un comercial— llega diciendo *«adoptemos el estándar X»*. Antes de
cotizar conformidad hay que saber si X **tiene algo que cumplir**. Esta receta lo resuelve con
`git`, `grep` y `wc`, **sin API, sin credenciales y sin ejecutar nada de terceros**.

```bash
# 1. Clonar el repositorio canónico del "estándar" (superficial, barato)
git clone --depth 1 https://github.com/<org>/<spec-repo> /tmp/spec-probe

# 2. ¿Existe siquiera un artefacto de especificación?
find /tmp/spec-probe -path '*/.git' -prune -o \
     -type f \( -iname '*spec*' -o -iname '*schema*' -o -iname '*conform*' \) -print
#    vacio  =>  NO HAY ESPECIFICACION. Parar aqui y recotizar.

# 3. Censo RFC 2119 sobre el documento canonico: la prueba decisiva
for w in MUST SHALL REQUIRED SHOULD RECOMMENDED OPTIONAL; do
  printf '%-12s %s\n' "$w" "$(grep -cw "$w" /tmp/spec-probe/README.md)"
done
#    todo 0  =>  es una CONVENCION DE NOMBRE, no una norma.

# 4. Tamanio del documento, para dimensionar la promesa
wc -w /tmp/spec-probe/README.md

# 5. Quien lo gobierna de verdad: el titular del copyright vs. la fundacion
head -3 /tmp/spec-probe/LICENSE
grep -rioE '(linux foundation|LF Projects|technical charter|ISO|IETF|W3C)' \
     --include='*.md' --include='*.tsx' /tmp/spec-probe | sort -u
```

**Cómo se lee el resultado, con el umbral delante:**

| Censo RFC 2119 | Fichero de especificación | Lectura | Qué se puede cotizar |
|---|---|---|---|
| **0 sobre las 6-7 palabras** | **ninguno** | **convención de nombre de fichero** | coherencia interna, conversión entre formatos, puertas de CI. **NO conformidad** |
| ≥ 1 `MUST` pero sin esquema | ninguno | norma informal | conformidad *por revisión humana*, con alcance escrito |
| `MUST` + esquema + documento de conformidad | sí | norma de verdad | conformidad automatizable, auditoría, certificación |

**Caso ejecutado en este pase, con sus cifras, para que la receta tenga un ancla:**
`agentsmd/agents.md` (**26.120★**, MIT) ⇒ **`find` vacío · `MUST`/`SHALL`/`REQUIRED`/`SHOULD`/
`RECOMMENDED`/`OPTIONAL` = 0/0/0/0/0/0 · README 323 palabras · `Copyright (c) 2025 OpenAI` ·
gobernanza Linux Foundation / Agentic AI Foundation** ⇒ **fila 1 de la tabla: convención de nombre.**

📌 **Por qué esta receta vale lo que cuesta:** cotizar «implantación del estándar» sobre una
convención de 323 palabras es vender humo, y **el cliente lo descubre en la segunda semana.**
Cinco comandos lo evitan.

## Patrón 61 — **Cuanto más EXIGE un método, menos se adopta y menos herramienta genera — la relación es INVERSA, y por eso el «obligado que paga» no explicaba nada**

**Qué resuelve este patrón:** decidir, ante un método/norma/estándar nuevo, **si va a tener
ecosistema o se va a quedar huérfano** — sin esperar dos años a verlo.

**Los tres puntos medidos por esta KB, y el cuarto que los ordena:**

| Pase | Plano | Contenido normativo del método | ¿Obligado? | Adopción | Capa ejecutable |
|---|---|---|---|---|---|
| 60 | olvido en los pesos | **ninguno** (no hay método) | no | ~0 | 0 bucles |
| 61 | clase de apertura | **alto**: definición formal + criterios de conformidad (OSAID, MOF) | no | **≤ 2** repos | **1** vivo, 72★ |
| 62 | instrucción de agente | 🔴 **CERO palabras RFC 2119, 323 palabras** | **no, y sin regulador** | **1.421.312** ficheros | **≥ 6** vivos, 140★–1.744★ |

**La regla, enunciada para poder fallar:** **el coste de adopción de un método es proporcional a su
contenido normativo, y la adopción es inversamente proporcional al coste.** Un método con criterios
de conformidad **crea trabajo de verificación**; si nadie está obligado a pagarlo, no se hace. Un
método que sólo fija un **nombre de fichero** no crea trabajo de verificación alguno.

⇒ 📌 **Por eso §442 estaba mal planteada: preguntaba por el incentivo del VERIFICADOR cuando la
variable era el COSTE del VERIFICADO.**

**Cómo se usa en un encargo, en tres preguntas:**

1. **¿Cuántos `MUST` tiene el documento canónico?** (Receta 144.) **Cero ⇒ espera ecosistema grande
   y herramientas deterministas, y NO esperes certificación.**
2. **¿Hay criterios de conformidad y esquema?** **Sí ⇒ espera ecosistema pequeño y caro, y pregunta
   quién paga la verificación ANTES de prometer nada.**
3. **¿Hay regulador?** **Esta pregunta importa MENOS de lo que parece** — es la que §442 creía
   decisiva y los tres planos la desmienten.

🔴 **Dónde falla este patrón, dicho por delante, porque un patrón sin su contraejemplo es un eslogan:**
no explica los planos donde la adopción la fuerza un cliente grande por contrato, ni aquellos donde
el método es denso **y** el obligado paga — **esa celda sigue sin medirse** y §457 la mandó a
`education`. **La nominación §465 propone la prueba barata: contar `MUST` frente a adopción sobre
≥ 5 planos que esta KB ya midió.** Si la correlación no sale negativa, **este patrón cae.**

## Receta 145 — **Montar la capa de conformidad por especificación que ninguna plataforma trae, en el CI que el cliente ya tiene**

**Problema real:** el cliente tiene 400 repos y nadie sabe cuáles de sus `security.txt`,
`robots.txt`, `CITATION.cff` y `.editorconfig` son conformes. Ninguna plataforma lo dice.

**Piezas (todas verificadas vivas el 2026-12-23, por `ls-remote` Y `search/repositories`):**
- `https://github.com/editorconfig-checker/editorconfig-checker` — MIT, Go, 665★, push 2026-12-22
- `https://github.com/samclarke/robots-parser` — MIT, JS, 170★, push 2026-12-20
- `https://github.com/spaze/security-txt` — MIT, PHP, 8★, push 2026-12-05
- `https://github.com/dieghernan/cff-validator` — MIT, R, 14★ (ya es una GitHub Action)

**Cableado:** un job por especificación en el CI existente, **no un agente**. `editorconfig-checker`
y `robots-parser` corren como binario/paquete; `cff-validator` se consume como Action tal cual;
`spaze/security-txt` necesita un runtime PHP, así que en un pipeline Node/Go conviene envolverlo en
un contenedor en vez de meter PHP en la imagen base.
🔴 **Las cuatro licencias son MIT ⇒ esta receta es la ÚNICA de las tres de este pase sin fricción de
licencia.** Dicho explícitamente porque las otras dos sí la tienen.

**Qué NO prometer:** que el conjunto cubre los ocho planos. Cubre **cuatro**. Para `AGENTS.md`,
`llms.txt`, `codemeta.json` y MCP **no existe verificador de conformidad** (y para tres de ellos no
puede existir: su documento canónico tiene 0 `MUST`).

## Receta 146 — **Convertir un `MUST` en prosa en una aserción que falla el build, sin escribir un parser propio**

**Problema real:** el cliente quiere «conformidad con el RFC X» en el pipeline, y el RFC es prosa.

**Piezas:**
- `https://github.com/wmfs/j2119` — **MIT**, JavaScript, 1★, push **2026-12-21 (VIVO)**
- `https://github.com/awslabs/j2119` — Apache-2.0, Ruby, 11★, push 2024-06-15 (**PARADO**)

**Cableado:** `j2119` toma un documento con aserciones RFC 2119 redactadas en su gramática y produce
un validador de JSON Schema. Se escribe el `.md` de aserciones a partir del RFC, se genera el
validador, y el CI lo corre contra los documentos del cliente.

🔴 **El riesgo hay que ponerlo en la propuesta, no en la letra pequeña: el plano entero depende de un
repositorio de UNA ESTRELLA.** `awslabs/j2119` es el de dueño corporativo y lleva **parado desde
junio de 2024**; `wmfs/j2119` es el que está vivo y tiene **1★**. **Asúmase que hay que adoptarlo
(fork + mantenimiento) y preséntese así desde el principio**, porque es lo honesto y porque el coste
de mantenerlo es menor que el de descubrirlo a mitad del proyecto.

## Receta 147 — **Decidir si se puede vendorizar un spec, antes de copiarlo al repo del cliente**

**Problema real:** el equipo quiere copiar el texto de una especificación al monorepo (para generar
tipos, tests o documentación) y el abogado pregunta bajo qué licencia queda.

**Procedimiento, tres comprobaciones en este orden — y la tercera es la que nadie hace:**
1. `git ls-remote <url> HEAD` → **sólo prueba que la RUTA resuelve.** No prueba que sea la casa
   actual del proyecto (ver `63-R1`).
2. `gh api -X GET search/repositories -f q='repo:<slug>'` → si **niega** el repo que `ls-remote`
   confirma, **la ruta está transferida y el slug que ibas a escribir es el viejo.**
3. **LEE EL `LICENSE` ENTERO, no su presencia.** Anclado por palabra:
   `grep -c 'Permission is hereby granted'`, `'Apache License'`, `'redistribut'`.
   **Si los tres dan 0 y el fichero existe, NO TIENES UNA LICENCIA: tienes un aviso.**

**Las dos capturas reales de este pase, para calibrar:** `modelcontextprotocol` (9.988★) concede
**tres licencias a la vez** repartidas por tipo de aportación y por consentimiento del autor ⇒
**no vendorizable bajo una sola**; `securitytxt/security-txt` (1.892★) concede **nada** en 270 bytes
y remite a URLs **que esta sesión no puede abrir**.
**Coste de saltarse el paso 3: 2 de 8 (25 %) de los specs canónicos medidos.**

## Patrón 62 — **La densidad normativa NO ordena la adopción, y la razón es que la clase de densidad CERO no es una clase**

Medido sobre **8 planos** (el umbral que §465 fijó era ≥ 5): **Spearman `rho = +0,140`**,
**Kendall `tau = +0,091`** entre el recuento de `MUST` del documento canónico y la adopción
`filename:` de su artefacto. **No es negativa: es indistinguible de cero, y de signo contrario al
previsto.** ⇒ **`62-L1` queda REFUTADA en la prueba que su propio autor especificó.**

🔑 **Y el por qué es más útil que el número.** La clase de **`MUST` = 0** contiene a la vez
`codemeta.json` (**5.048**) y `AGENTS.md` (**1.460.224**): **un factor 289× DENTRO de la clase.**
La clase de `MUST` > 0 se dispersa 72×. **La variación intraclase es CUATRO VECES la interclase**
⇒ saber que un método tiene cero palabras normativas **no te dice nada** sobre si se adoptará.
**«Ralo» no es una condición que produzca adopción; es simplemente una variable sin poder
predictivo** — y por eso el pase 62, con dos puntos, vio una ley donde había una coincidencia.

---

## Receta 148 — **Auditar las URLs de repositorio que un cliente ya publicó, y separar TRANSFERENCIA de MUERTE, de VACÍO y de ARCHIVO, en una tarde**

**Cuándo se usa.** El cliente tiene documentación, un catálogo de servicios, un portal de
desarrollador, un `AGENTS.md` por repo o un inventario de dependencias **con URLs de GitHub escritas
a mano**. Nadie sabe cuáles siguen siendo válidas. Esta receta lo mide; **no lo estima**.

**Por qué no sirve un verificador de enlaces.** Medido en el pase 64: las **4 transferencias
confirmadas** responden **200 en ambos canales HTTP**. `lychee` y `muffet` las dan **todas por
buenas**. Un link-checker responde *¿contesta la URL?*; la pregunta real es *¿sigue siendo esta ruta
la casa del proyecto?*, y **esa herramienta no existe** (`stale github url checker` = **0 repos**).

### Las piezas, todas verificadas

| Pieza | Licencia | Papel |
|---|---|---|
| [`lycheeverse/lychee`](https://github.com/lycheeverse/lychee) | Apache-2.0 (`LICENSE-APACHE`, 10.842 B) | Extrae y comprueba enlaces de Markdown/HTML — **capa 1, barata** |
| [`raviqqe/muffet`](https://github.com/raviqqe/muffet) | MIT (1.063 B) | Alternativa Go de un binario, buena en CI |
| [`tcort/markdown-link-check`](https://github.com/tcort/markdown-link-check) | ISC (753 B) | Si las fuentes son Markdown puro |
| `git` + `gh` | — | **Capa 2: identidad. Es la que no existe como producto** |
| [`cdxgen/cdxgen`](https://github.com/cdxgen/cdxgen) | Apache-2.0 (11.357 B) | Si el inventario sale de dependencias, genera el SBOM del que extraer rutas |

### El cableado, en cuatro estados y no en dos

```bash
# CAPA 1 — extraer las rutas. No las inventes: sácalas del material del cliente.
grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' docs/**/*.md \
  | sed -E 's#github\.com/##; s/[.,)]+$//' | sort -u > slugs.txt

# ⚠️ CONTROL OBLIGATORIO: este grep TAMBIÉN cosecha las plantillas de comando del
# propio cliente (OWNER/REPO, OWNER/NAME, <owner>/<repo>). En el pase 64 produjo
# 2 falsos positivos de 11. Fíltralos ANTES de llamarlos datos.
grep -vE '^(OWNER|<owner>|USER|ORG)/' slugs.txt > slugs.clean.txt

# CAPA 2 — los CUATRO estados. Nunca dos.
while read s; do
  out=$(timeout 20 git ls-remote "https://github.com/$s" 2>&1); rc=$?
  refs=$(echo "$out" | grep -c $'\t')
  if   [ $rc -eq 0 ] && [ "$refs" -gt 0 ]; then a=SIRVE_REFS
  elif [ $rc -eq 0 ] && [ "$refs" -eq 0 ]; then a=EXISTE_PERO_VACIO     # <- rc=0 y CERO refs
  else a=AUSENTE_O_PRIVADO; fi                                          # <- rc=128, pide usuario
  echo -e "$s\t$a"
done < slugs.clean.txt > capa2.tsv

# 🔴 REINTENTO OBLIGATORIO SOBRE LAS MUERTES, NUNCA SOBRE LAS VIDAS.
# En el pase 64 un censo paralelo de un disparo declaro muerto un repo de 275.712 estrellas.
# El error es ASIMETRICO: la prisa solo mata, nunca resucita.
awk -F'\t' '$2=="AUSENTE_O_PRIVADO"{print $1}' capa2.tsv | while read s; do
  for i in 1 2 3; do
    timeout 25 git ls-remote --exit-code "https://github.com/$s" HEAD >/dev/null 2>&1 && { echo "$s FALSO_NEGATIVO"; break; }
  done
done

# CAPA 3 — identidad, vigencia y nombre canonico, en UNA sola llamada por slug.
# archived y full_name vienen GRATIS aqui: no leerlos es el error del pase 64.
gh api -X GET search/repositories -f q="repo:$s" \
  --jq '.items[0] | {canonico: .full_name, archivado: .archived, spdx: .license.spdx_id, empujado: .pushed_at}'
```

### Cómo se prueba una TRANSFERENCIA, que es el caso que nadie detecta

```bash
# 1) Discordancia: canal A sirve refs pero search/repositories da 422.
# 2) Busca el nombre por 'in:name' y ordena por estrellas.
# 3) 🔑 Compara los DOS HEAD *EN LA MISMA VENTANA*. El HEAD SE MUEVE:
#    en el pase 64, cdxgen cambio de HEAD a mitad de la medicion (push real).
so=$(git ls-remote "https://github.com/$VIEJA" HEAD | cut -f1)
sn=$(git ls-remote "https://github.com/$NUEVA" HEAD | cut -f1)
[ -n "$so" ] && [ "$so" = "$sn" ] && echo "TRANSFERENCIA CONFIRMADA"
# CONTROL NEGATIVO, siempre: el mismo test sobre dos repos que NO son el mismo
# proyecto debe dar HEAD distinto. Si da igual, tu instrumento esta roto.
```

### Cómo se leen los dos errores de la API, que están al revés de lo que dicen

| Respuesta a `q=repo:<owner>/<name>` | Qué significa de verdad | Severidad |
|---|---|---|
| **HTTP 422** «the resources do not exist» | el **repo** se fue, **el dueño sigue vivo** | **la menor** |
| **`total=0`**, silencioso, sin error | 🔴 **el DUEÑO entero desapareció** | **la mayor** |

**Confírmalo siempre con un segundo canal de dueño:** `q=user:<owner>`.

### Lo que se entrega y lo que NO se promete

✅ Se entrega: inventario con **cuatro estados**, nombre canónico por fila, `archived`, SPDX,
`pushed_at`, y **las transferencias probadas por HEAD con control negativo**.
🔴 **NO se promete**: ni «todas las URLs están bien» (un repo **archivado da verde en los dos
canales**: ≈ 3,1 % medido), ni que la ausencia de `LICENSE` signifique ausencia de licencia
(`lychee` es Apache-2.0 en `LICENSE-APACHE` y `LICENSE` da 404), ni cobertura fuera de GitHub
(**GitLab, Gitee y Codeberg quedan sin censar; signo del error: subestima**).

**Tamaño real:** 1.707 rutas se midieron en el canal A en **35 s** con paralelismo 14. El coste
no está en la capa 1, está en la capa 3, que es **1 llamada de API por slug a ~30/min**.
**Presupuesta por la capa 3 y muestrea si el inventario pasa de ~2.000.**

---

## Receta 149 — **Decidirle a un cliente si puede forkear y cerrar una plataforma vertical, antes de que el pitch lo prometa**

**El error que evita, medido en el pase 64.** La búsqueda global de este mismo pase afirmó que
**Huly es «fully open-source under the Apache License 2.0»**. El fichero dice **EPL-2.0** (14.197 B).
Entre una cosa y la otra hay una obligación de **publicar el fuente modificado** que Apache-2.0 no
impone. **El pitch ya estaba escrito con el dato malo.**

### El procedimiento, en el orden que importa

```bash
# 1) RESUELVE EL NOMBRE DEL FICHERO ANTES DE LEERLO. No asumas LICENSE.
for br in main master; do for f in LICENSE LICENSE.md LICENSE.txt LICENSE-APACHE COPYING; do
  curl -sf -o lic.txt "https://raw.githubusercontent.com/$SLUG/$br/$f" && echo "ENCONTRADO: $br/$f" && break 2
done; done

# 2) LEE LA PRIMERA LINEA, que es donde esta el nombre de la licencia...
head -1 lic.txt
# ...salvo cuando NO lo esta: markdown-link-check (ISC) y urlwatch empiezan por "Copyright".
#    Si la linea 1 empieza por Copyright, la licencia esta MAS ABAJO. Sigue leyendo.

# 3) NO uses el PESO como identificador. Apache-2.0 tiene cola medida:
#    11.358 / 11.357 / 11.340 / 10.842 / 10.776 / 10.769 -- seis valores, misma concesion.
#    El peso detecta MODIFICACION; jamas decide QUE licencia es.
sha256sum lic.txt
```

### La tabla de decisión que se le enseña al cliente

| Lectura del fichero | ¿Forkear y cerrar? | Qué se le dice |
|---|---|---|
| **MIT / Apache-2.0 / BSD / ISC** | ✅ sí | Base segura. Apache-2.0 además trae cláusula de patentes |
| **EPL-2.0** (Huly) | ⚠️ con condiciones | Copyleft **de fichero**: lo modificado se publica. La capa AI **nueva y separada** puede ser propietaria |
| **GPL-3.0** (Dolibarr) | ⚠️ derivado completo abierto | Sirve de plataforma, no de base cerrada |
| **AGPL-3.0** (EspoCRM) | 🔴 no, si es SaaS | Obliga **también en uso como servicio de red**. Es el caso que mata un pitch de SaaS |
| **`NOASSERTION`** (NocoBase) | 🔴 no se promete nada | Vivo y popular **no es lo mismo que concedido**. Léelo o no lo prometas |

🔑 **Y el cierre que vale más que la tabla:** cuando la API y el fichero se contradicen,
**ha ganado el fichero las dos veces que ha pasado en esta KB** (`hermes-agent` y `mhfed/vn-law-check`,
ambos `NOASSERTION` en la API y `MIT License` en el fichero). **Si sólo vas a leer un canal, lee el
fichero.**


## Receta 150 — **Auditar el inventario de rutas de un cliente con DOS canales, y entregar un informe que distinga VIVO-INVISIBLE de MUERTO**

**Problema que resuelve.** Un barrido de un solo canal sobre la documentación de un cliente produce un
informe de bajas en el que **4 de cada 5 líneas son falsas** (medido en esta KB: 27 de 33). Entregar
eso quema la credibilidad del estudio en la primera reunión, porque el cliente abre la primera URL
«muerta» y le funciona.

**Piezas concretas.**
- `gh` CLI → `search/repositories` (**canal B**, loteado).
- `git ls-remote` (**canal A**).
- `git clone --filter=blob:none --no-checkout` + `git show HEAD:LICENSE` (**canal D**, concesión en bytes).
- [`compose/pase65_ceguera_de_indice_gate.py`](pase65_ceguera_de_indice_gate.py) de esta KB — la puerta
  que impone los cuatro estados y **no tiene «MUERTA» en su vocabulario**.
- [`CycloneDX/cdxgen`](https://github.com/CycloneDX/cdxgen) (Apache-2.0) para el SBOM del inventario.

**Cableado, en este orden y no en otro.**
1. **Extraer** los slugs con un regex sobre la documentación, y **filtrar las plantillas de comando**
   (`OWNER/NAME`, `owner/repo`): el extractor cosecha la documentación de su propio método
   (`G64-4`). **Demostrarlo con un control**, no prometerlo.
2. **Canal B en LOTES DE 75** → 1.700 rutas en 23 peticiones (~1 min), no en 50 min. Un lote devuelve
   200 OK y omite en silencio lo no indexado; preguntar de uno en uno devuelve un 422 cuyo texto miente.
3. **Sólo sobre los ausentes**, canal A, **dos intentos serie**, nunca un disparo paralelo único.
4. **Clasificar con la puerta**: `VIVA` · `CIEGA_EN_INDICE` · `NO_PERMITIDA` · `INDETERMINADA`.
5. **Canal D** sobre las que importen, para leer la concesión en bytes cuando `contents` dé 403.
6. **Entregar** `archived` y discordancia **sobre el mismo denominador y SIN SUMARLAS**.

**Lo que se factura.** No «limpiamos enlaces rotos». Se factura **separar los tres estados**: para un
cliente con 400 repos y un inventario por repo, el 4,50 % archivado es **deuda de mantenimiento con
fecha**, el 23,0 % sin concesión legible es **riesgo de licencia con nombre**, y el 81,82 % de falsos
positivos es **exactamente lo que un competidor con un solo canal le va a entregar mal**.

## Receta 151 — **Montar una pasarela de testeo de gobernanza de IA sobre piezas Apache-2.0, sin escribir el evaluador**

**Problema que resuelve.** Un cliente sujeto al AI Act (EMEA) o a la Basic Act coreana (APAC, vigente
desde enero de 2026) necesita **evidencia reproducible** de testeo, no un informe en prosa.

**Piezas concretas, todas Apache-2.0 y todas con dueño institucional.**
- [`aiverify-foundation/aiverify`](https://github.com/aiverify-foundation/aiverify) — el marco de
  testeo y su formato de informe.
- [`aiverify-foundation/moonshot`](https://github.com/aiverify-foundation/moonshot) (374★) — ejecución
  de red-teaming y benchmarks sobre LLM.
- [`aiverify-foundation/moonshot-data`](https://github.com/aiverify-foundation/moonshot-data) — las
  recetas y conjuntos, **separados del motor**, que es justo lo que permite sustituirlos por los del
  cliente sin tocar el runtime.
- [`perplexityai/bumblebee`](https://github.com/perplexityai/bumblebee) (Apache-2.0, 5.215★) — escaneo
  de la cadena de suministro de los **servidores MCP** que el agente evaluado usa.

**Cableado.** `moonshot-data` (recetas) → `moonshot` (ejecución) → `aiverify` (informe tipado) →
`bumblebee` en el CI sobre el `mcp.json` del agente → el informe de `aiverify` y el SBOM de `cdxgen`
se archivan **juntos**, con el SHA de `HEAD` de cada pieza leído por el canal A.

🔑 **Por qué esta receta y no otra:** es la única pila medida en este plano donde **el regulador de una
región publica el ejecutable con concesión permisiva**, en vez de publicar sólo la norma. EMEA tiene
la regla densa y poco ejecutable; **APAC tiene aquí el ejecutable.**

## Patrón 63 — **La ausencia en un canal de búsqueda es una PREGUNTA, y tratarla como respuesta fabrica datos a escala**

Enunciado, medido tres veces en esta KB sobre tres objetos distintos:

> Un canal que **niega** (`403`), un canal que **no indexa** (`422` / omisión en lote) y un mundo que
> **no contiene** el objeto producen **la misma observación** en el instrumento, y **sólo el segundo
> canal los separa**.

- Pase 63: `openai/agents.md` — A ✅ / B 422. Se nombró como propiedad del repo. **Es del índice.**
- Pase 64: 2,5 % de discordancia sobre muestra. Se publicó como tasa de ranciedad. **Es de ceguera.**
- Pase 65: 33 ausentes, **27 vivos**. Y el control dice **qué** cegó: el buque insignia del dueño.

**Corolario que cierra el patrón 62 por el otro extremo:** la densidad normativa no ordena la adopción
(patrón 62) y **la visibilidad de índice no ordena la existencia** (patrón 63). En ambos casos el error
fue tomar **la condición del medidor** por **una propiedad del campo** — sexta pasada consecutiva de
esta flota con el defecto en el instrumento, y la **segunda** en que el instrumento defectuoso era el
que la nominación mandaba ejecutar a escala.

## Receta 152 — **Auditar el inventario de dependencias de un cliente y devolverle las rutas RANCIAS con su nombre nuevo, probado por SHA**

**Para cuándo:** arranque de engagement, *due diligence* técnica, o cualquier informe de dependencias. Es la
receta más barata de esta KB y la que más rápido produce un hallazgo que el cliente no tenía.

**Qué se le entrega:** una tabla con tres columnas — *ruta que usas* / *clase* / *nombre canónico hoy* — donde
cada fila `ALIAS` está probada por **HEAD SHA idéntico**, no por parecido de nombre.

**Piezas, todas concretas:**
1. **Entrada:** el fichero de dependencias real del cliente — `package.json`, `go.mod`, `requirements.txt`,
   `pom.xml`, o el `.gitmodules`, que es donde más alias se acumulan.
2. **Extractor:** cualquier `grep` que saque pares `owner/repo` de URLs de github.com.
3. **Puerta:** [`compose/pase66_alias_canonico_gate.py`](pase66_alias_canonico_gate.py) de esta KB.
   `python3 -I pase66_alias_canonico_gate.py owner/repo [owner/repo …]` → JSON con
   `CANONICO` / `ALIAS` / `VIVO_SIN_RESOLVER` / `SIN_REFS`, y sale con código **1** si halló algún alias, para
   poder colgarla de un CI.
4. **Lote:** para inventarios grandes, agrupar en consultas de **20 términos `repo:`** (medido en el pase 66:
   200 rutas = **10 peticiones**) y calcular los ciegos **por diferencia de conjuntos**, nunca por el código de
   error: **un lote con un término inválido descarta el término en silencio y responde con el resto.**
5. **Confirmación:** `git ls-remote --exit-code https://github.com/<slug> HEAD` en las dos rutas y comparar el
   SHA. **Mismo SHA = la misma ruta. Es la única prueba que se acepta aquí.**
6. **Licencia del destino:** `git clone --filter=blob:none --no-checkout` + `git show HEAD:LICENSE`. **Hace
   falta porque la licencia puede CAMBIAR con el dueño** — `intel/cve-bin-tool` → `ossf/cve-bin-tool` cambió de
   fabricante a fundación.

🔴 **Las dos trampas, medidas en el pase 66:** (1) la puerta **sólo resuelve renombrados que conservan el
nombre del repo** — `dbt-core` → `dbt` se le escapa y devuelve `VIVO_SIN_RESOLVER`, que hay que resolver a mano;
(2) **nunca reportar un 422 como «no existe»** en el entregable: significa «no existe **o no tienes permiso**»,
y confundirlos es el fallo que esta receta existe para evitar.

## Receta 153 — **Montar un agente de ingeniería autoalojado 100 % MIT, con la ruta canónica y no la que publican los listados**

**Para cuándo:** el cliente quiere agentes de codificación dentro de su perímetro, sin dependencia de SaaS y
sin sorpresa de licencia.

**Pila, toda verificada `CANONICO` y con licencia leída en bytes en este pase:**

| Capa | Pieza | Licencia | Por qué ésta |
|---|---|---|---|
| Agente | [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) 96.256★ | **MIT** | ⚠️ **NO `All-Hands-AI/OpenHands`, que es un alias** |
| Navegador | [`browser-use/browser-use`](https://github.com/browser-use/browser-use) 124.252★ | **MIT** | para el trámite que sólo existe como web |
| Orquestación | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) 62.208★ | **MIT** | roles con responsabilidades separadas |
| Modelo local | [`ollama/ollama`](https://github.com/ollama/ollama) 191.252★ | **MIT** | el dato no sale del perímetro |
| Inferencia edge | [`ggml-org/llama.cpp`](https://github.com/ggml-org/llama.cpp) 140.479★ | **MIT** | CPU, sin GPU |
| Producción GPU | [`vllm-project/vllm`](https://github.com/vllm-project/vllm) 99.506★ | **Apache-2.0** | cuando hay GPU y hay carga |

**Cómo se cablea:** `ollama` (o `vllm` con carga real) expone la API de modelo → `OpenHands` apunta ahí como
*endpoint* → `crewAI` reparte los roles → `browser-use` se engancha como herramienta del agente para lo que
sólo exista en web. **Las seis piezas son MIT salvo `vllm`, que es Apache-2.0: el conjunto se puede entregar con
el código del estudio cerrado si el cliente lo pide.**

🔴 **Lo que NO se mete en esta pila, y por qué, medido:** **AutoGPT** (doble licencia), **Dify**
(licencia propia source-available), **`microsoft/autogen`** (archivado + `LICENSE` CC-BY-4.0), **Twenty**
(ficheros `@license Enterprise`). **Y si la pila usa MCP: fijar un commit de
`modelcontextprotocol/servers`**, porque el proyecto está **en transición de MIT a Apache-2.0 y las
contribuciones no reconsentidas siguen siendo MIT** — la licencia está repartida **por AUTOR**, no por fichero.

## Patrón 64 — **Un identificador que resuelve no es un identificador VIGENTE, y la diferencia sólo la da el contenido**

**Enunciado.** Cuando un sistema mantiene *redirects* indefinidos —GitHub, los DOI, las URL canónicas, los DNS
con CNAME—, **una ruta obsoleta sigue respondiendo correctamente para siempre**. El canal de acceso (`git
clone`, `ls-remote`, HTTP) **no puede distinguir «vigente» de «redirigido»**, porque ambos devuelven el mismo
contenido bueno. **La vigencia sólo aparece al comparar el CONTENIDO entre dos identificadores (el HEAD SHA),
o al preguntar a un índice que, a diferencia del canal de acceso, sí tiene opinión sobre el nombre.**

**Por qué importa y por qué engaña.** Es la razón por la que el pase 65 de esta KB publicó un titular falso: vio
que las rutas **servían refs** (canal de acceso: vivo) y que el **índice no las veía** (opinión sobre el
nombre), y concluyó que el índice estaba ciego. **La conclusión correcta era la contraria: el índice era el
único de los dos que sabía algo que el canal de acceso no puede saber.**

**Relación con los patrones 62 y 63.** El 62 dijo que la ausencia en un canal es una **pregunta**; el 63, que
la visibilidad de índice **no ordena la existencia**. El 64 cierra la serie por el otro lado: **cuando dos
canales discrepan, el que parece roto puede ser el que mide la variable buena.** En los tres casos el error de
base es el mismo —tomar **la condición del medidor** por **una propiedad del campo**—, pero aquí con un giro
nuevo: **esta vez el medidor defectuoso era la CONCLUSIÓN DEL PASE ANTERIOR, no una herramienta.** Séptima
pasada consecutiva de esta flota con el defecto en el instrumento.

**Regla operativa.** Ante una discrepancia entre canales sobre una ruta: **no publicar ni «vivo» ni «muerto»
hasta haber comparado contenido entre los dos identificadores candidatos.** Y **jamás** convertir un 422 —«no
existe *o no tienes permiso*»— en una afirmación de ausencia.
