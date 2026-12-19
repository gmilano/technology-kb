---
industry: technology
region: Global
updated: 2026-12-19
---

# 🗺️ Mapa de mercado — Technology

> Key players, tamaño de mercado y oportunidades **por región**.
> Las cifras de encuesta y de mercado vienen de fuentes secundarias y **se contradicen entre
> sí**; están marcadas como rango cuando corresponde. Las cifras de repos son medición propia
> del **2026-11-23** (pase 6).

## 🔬 GRADO DE FUENTE — leer esto antes de citar cualquier fecha de este archivo (pase 20, 2026-12-02)

Este archivo mezcla dos clases de dato con fiabilidad **muy** distinta, y conviene no confundirlas:

**PRIMARIO — medición propia, reproducible.** Licencias, estrellas, forks y fecha de último push.
`github.com` y `raw.githubusercontent.com` **sí** resuelven desde este entorno. Toda licencia que
este archivo y sus hermanos declaran a partir del pase 14 fue **leída por bytes** con `sha256`,
usando **código HTTP más tamaño** (nunca la veracidad de la cadena), lo que permite distinguir un
`404` de un `200 con 0 bytes`. En el pase 20: **19 licencias leídas**, **19 URLs resueltas con
`git ls-remote`, 0 muertas**.

**SECUNDARIO — NO verificado contra el texto legal.** **Toda fecha, artículo y plazo normativo de
este archivo.** Vienen de bufetes, trackers de práctica profesional y prensa especializada.
**DEFECTO DE RED, OCTAVO PASE CONSECUTIVO:** los textos primarios siguen inalcanzables.
Medido el 2026-12-02: `eur-lex.europa.eu` (la propia Directiva 2024/2853) **HTTP 000**,
`leginfo.legislature.ca.gov` (Cód. Civil CA §1714.46) **HTTP 000**, `planalto.gov.br` (CDC
brasileño) **HTTP 000**, `law.go.kr` (AI Basic Act coreano) **HTTP 000** — **los cuatro**.

**Regla de uso:** antes de poner una fecha normativa de este archivo en un entregable de cliente,
**verificarla contra el diario oficial**. Las citas de artículo (PLD Art. 2(2), 4, 8(1), 9, 10;
CDC art. 12 §3; Ley 24.240 art. 40; Cód. Civil CA §1714.46) están dadas para que **se puedan
buscar**, no como transcripción verificada.

**Defecto de canal, aún vigente (desde el pase 16):** `gh api repos/{owner}/{repo}` devuelve **403**
para repos no adjuntados a la sesión, mientras `search/repositories` devuelve **los mismos campos de
los mismos repos**. Usar `search/repositories`.
## El hecho que ordena todo el vertical

**McKinsey (State of AI, survey global 2026): cerca de un tercio de las organizaciones
reportan haber decidido NO comprar al menos un producto o feature de software porque ahora
pueden construirlo internamente con coding agents.**

Ese dato es, a la vez, la oportunidad y la amenaza de una software factory. El cliente que
antes compraba una licencia ahora construye. Lo que sigue comprando es **la capacidad de
construir bien**: arquitectura, gobernanza, integración y la certeza de que el agente no
rompió nada. La venta se corre de "te hacemos el software" a "te hacemos la capacidad".

El segundo hecho que lo ordena es la brecha de ejecución:

| Medición | Valor | Fuente |
|----------|-------|--------|
| Apps empresariales que embeberán agentes para fin de 2026 | **40%** (desde <5% en 2025) | Gartner |
| Organizaciones **escalando** activamente un sistema agentic | **23%** | McKinsey |
| Empresas que *declaran* haber adoptado agentes | **79%** | encuesta de proveedor (contrastar) |
| Proyectos agentic que se abandonarán para 2027 | **>40%** | Gartner |

**Entre el 79% que dice haber adoptado y el 23% que escala está el negocio entero.** Y el 40%
de abandono proyectado dice de qué se trata el trabajo: no de arrancar pilotos, sino de
sostenerlos.

### Actualización 2026-11-23: la brecha depende de cómo se define "producción", y el rango es 8x

Este pase midió el abanico completo y **conviene llevarlo entero a una conversación con cliente,
no un número solo**:

| Definición implícita | Cifra | Fuente (tipo) |
|----------------------|-------|---------------|
| Agentes en **producción** (lectura estricta) | **8.6%** (encuesta de 120 000+ respondentes) y **11%** | análisis independientes |
| Agentes en producción **limitada o escalada** | **66%** | G2, informe 2026 |
| Agentes "ya corriendo en producción" | **70%** | Google Cloud, informe 2026 |
| Equipos de AI empresarial con agentes en producción | **45%** | informe de proveedor |
| *Declaran* haber adoptado | **79%** | encuesta de proveedor |

**El rango 8.6% → 70% no es ruido: es una definición distinta en cada encuesta.** La lectura
defendible es que **"producción" en el sentido estricto —con SLA, on-call y auditoría— está en el
orden del 10%, y "algo corriendo con usuarios reales" está en el orden del 65%.** Cualquier
propuesta que cite un solo número de este rango es refutable con otro del mismo rango; citar el
rango y explicar la causa es lo que no lo es.

**Barrera declarada, y no es el modelo:** casi **60% de los líderes de AI señalan la integración
con legacy** como el principal desafío de adopción, y la gobernanza —audit trail exigido por
compras y legales antes de firmar producción— pasó de recomendación a **requisito de
procurement**. Las dos cosas son trabajo de integrador, no de laboratorio.

## Players globales

| Capa | Players | Nota |
|------|---------|------|
| Modelos de frontera cerrados | OpenAI, Anthropic, Google | Siguen definiendo el techo de capacidad |
| Open-weights | DeepSeek, Qwen (Alibaba), GLM / Z.ai, Kimi, MiniMax, Mistral | **La descripción de `ollama/ollama` lista Kimi, GLM, MiniMax y DeepSeek antes que gpt-oss**: el default local ya no es estadounidense |
| Harnesses open source | `openclaw/openclaw` (394941★), `anomalyco/opencode` (228291★), `openai/codex` (136015★), `All-Hands-AI/OpenHands` (≈93.9k★), `block/goose` (≈56.8k★) | Medidos hoy; los dos últimos por página pública (ver nota de método en `agents/top.md`) |
| Metodología / skills | `obra/superpowers` (323012★), `affaan-m/ECC` (307986★), `janestreet/agent_skills` (10469★) | **La capa que más creció.** Jane Street publicando skills es el patrón nuevo: la empresa no-tech publica su harness |
| Neutralidad de proveedor | `BerriAI/litellm` (63639★), `yetone/magpie` (39614★), `farion1231/cc-switch` (156087★) | Tres piezas distintas resolviendo lo mismo: **no casarse con un proveedor** |
| Gobernanza de protocolo | MCP y **A2A** bajo la Agentic AI Foundation (Linux Foundation); `block/goose` donado ahí | **Dato nuevo: A2A llegó a v1.0 bajo la Linux Foundation el 2026-04-09 y en agosto de 2026 pasó a la misma fundación que MCP, con >150 organizaciones.** Los dos protocolos quedaron bajo el mismo techo: el eje de competencia ya no es el protocolo |
| Aislamiento, política e identidad de agentes | `trivy` (39 648★), `promptfoo` (27 586★), `opa` (12 508★), `e2b` (14 980★), `toolhive` (2 353★), `cedar` (1 892★), `thunderid` (**621★**) | **Plano nuevo en esta KB (pase 6). 18 de 19 piezas son Apache-2.0 o MIT — la categoría más permisiva del vertical.** Pero la pirámide está invertida: lo que escanea dependencias tiene decenas de miles de estrellas y **lo que identifica al agente tiene 621** |

### Dónde está realmente el estándar

MCP ganó como protocolo, pero **su licencia está en transición**: el `LICENSE` de
`modelcontextprotocol/servers` (12227B, leído hoy) declara que el código nuevo es Apache-2.0,
la documentación CC-BY-4.0, y que **las contribuciones cuyos autores no consintieron el
relicenciamiento siguen bajo MIT**. Para un cliente que exige una licencia única por
componente, el repo de referencia de MCP es hoy un mosaico. Es un dato de due diligence, no
una objeción: se audita por archivo.

## Tamaño de mercado — con la cautela que corresponde

Las estimaciones de "AI code tools" difieren por un factor de ~1.4x entre firmas, y las de
agentic AI por mucho más. Se registran como rango, no como número:

| Serie | Rango publicado | Nota |
|-------|-----------------|------|
| Herramientas de AI para código, 2026 | **~$9.4B – $12.8B** | M&M vs Fortune BI; misma categoría, bases distintas |
| Proyección a 2031–2034 | **$30.0B (2031) – $70.6B (2034)** | CAGR 26–28% según la serie |
| Agentic AI empresarial | **~$9B (2026)**, proyecciones a 2029–2030 entre **$52B y $753B** | **El techo de $753B proviene de una sola fuente de proveedor y no se pudo corroborar.** Tratar como no verificado. |

**Advertencia de integridad:** dos de las páginas de "estado de la IA empresarial en LATAM"
consultadas este ciclo contenían **cifras de plantilla sin rellenar**. Ese es el mismo modo de
falla que esta familia de KBs viene registrando. Cuando una cifra regional no tiene fuente
primaria, acá dice que no la tiene.

### Actualización del pase 11 (2026-11-23) — **codificación es la categoría de aplicación más grande, no una vertical más**

Menlo Ventures estima que en 2026 **codificación (USD 34 000 M, 7,7x interanual)** y **chatbots
empresariales (USD 25 000 M, 3,0x)** concentran el **76% de un mercado de USD 77 300 M**.

**El dato reordena la prioridad de toda esta KB:** el vertical "technology" no es un sector cliente
entre doce — **es la categoría de aplicación donde se gasta la mayor parte del dinero de IA
empresarial**, y además la de crecimiento más rápido (7,7x contra 3,0x del segundo).

Y la línea de base que acompaña, de Gartner (2026-11-18): **sólo el 10% de las empresas sandboxea
workflows agentic en preproducción** y **menos del 20% de los equipos de ingeniería practica
eval-driven development.** **Gasto máximo, práctica mínima.** Ése es el espacio de servicio.

> **Cautela:** las magnitudes de Menlo vienen de **un fondo de venture** (parte interesada, misma
> cautela que la tendencia 31) y las de Gartner del **comunicado de prensa**, no de la
> investigación paywall. Direcciones consistentes; magnitudes no corroboradas por segunda fuente
> independiente.


### Actualización del pase 12 (2026-11-23) — **el mercado del legado: grande, y con el rango más ancho que midió esta KB**

**Modernización de aplicaciones** (Mordor Intelligence): **USD 22 910 M (2025) → USD 27 460 M
(2026) → USD 67 910 M (2031)**. **Mainframe y mid-range = 43,64%** del total (2025). El segmento de
**refactoring lidera con 39,3%**, empujado por conversión COBOL→Java asistida por IA.

⚠️ **Modernización de mainframe específicamente: cuatro consultoras, cuatro números incompatibles
para el mismo año. Se registra el rango, no un punto:**

| Fuente | 2026 | Horizonte |
|---|---|---|
| Straits Research | **USD 9 010 M** | → 18 630 M (2034) |
| The Business Research Company | **USD 20 850 M** | → 36 180 M (2030) |
| Persistence (vía OpenPR) | **USD 38 700 M** | → 50 700 M (2033), definición de *servicios*, más amplia |
| SNS Insider (vía GlobeNewswire) | **USD 6 850 M (2025)** | → 16 950 M (2035) |

**El spread es de 5,6x entre el piso y el techo del mismo año.** La causa es la definición
(licencias vs. servicios vs. plataformas), y por eso **esta KB no promedia**: para un pliego sirve
decir **"entre USD 9 000 M y USD 38 700 M según qué se cuente"** y pedir la definición del cliente.
**Lo que sí es consistente entre las cuatro: crece de dos dígitos y el driver declarado es el mismo
—deuda técnica acumulada más escasez de gente que sepa COBOL—, no la IA.**

**El contraste que importa para decidir dónde invertir:** este mercado de **USD 27 460 M** tiene,
como mayor pieza de software abierto para hacer el trabajo, **un sample de 234★**. La categoría
vecina —entender código— tiene un repo de **152 472★**. **El dinero y el código abierto están en
planos distintos.**

### Garantía de edad, la cifra que ordena el N.º plano — **PEOR DISPERSIÓN QUE HA MEDIDO ESTA KB: 4,09x EN EL MISMO AÑO BASE** (añadido 2026-12-04, pase 23)

Nueve estimaciones comerciales para el **mismo año base 2026**, y no coinciden ni en el orden de
magnitud. **Todas son estimaciones de consultoría, no cifras auditadas.**

| Fuente | Mercado definido | Base 2026 (USD) | Horizonte | CAGR |
|---|---|---|---|---|
| Mordor Intelligence | Plataformas de garantía de edad | **6,11 MM** | 13,97 MM en 2031 | 17,99 % |
| Mordor Intelligence | Verificación de edad | **6,14 MM** | 13,37 MM en 2031 | 16,84 % |
| Business Research Insights | Software de verificación de edad | **2,5 MM** | 6,32 MM en 2035 | 12,35 % |
| Fact.MR | Verificación de edad **y servicios de cumplimiento** | **1,5 MM** | 20,0 MM en 2036 | **29,6 %** |
| Strategic Revenue Insights | Verificación de edad | 2,10 MM (base **2025**) | 7,65 MM en 2035 | 13,8 % |
| Dataintelo | Sistemas de verificación de edad | 12,4 MM (base **2025**) | 32,6 MM en 2034 | 11,3 % |

**DISPERSIÓN: 6,14 / 1,5 = 4,09x en el mismo año base.** Travel 39 registró 3,68x y lo llamó la peor
de la flota; **ésta es peor.** Y hay una autocontradicción del mismo tipo que la de Persistence en
travel 39: **Mordor publica DOS cifras (6,11 y 6,14) para lo que es discutiblemente el mismo mercado**,
con CAGR distintos, bajo dos títulos de informe diferentes. Dataintelo parte de **12,4 MM en 2025**,
**ocho veces la base de Fact.MR**, lo que delata una definición mucho más ancha.

**NINGUNA DE LAS NUEVE DIMENSIONA EL SOFTWARE QUE GLOBANT CONSTRUIRÍA.** Todas miden el mercado del
**SERVICIO** de verificar edad (proveedores de comprobación como producto). **No existe
dimensionamiento de la capa de integración, del expediente de eficacia ni del módulo de compuerta sobre
plataforma existente. NO SE RELLENÓ EL HUECO: SE DECLARA** (octava confirmación de la regla de
retail 8/10/23).

**Si el cliente pide dimensión, se mide SU universo:** registros/año × jurisdicciones aplicables ×
umbrales de edad distintos × métodos exigidos; en el Reino Unido, servicios en el ámbito del art. 12 ×
coste del expediente de eficacia; en Brasil, cuentas de menores a vincular × puntos de autodeclaración
a sustituir; en EE.UU., apps × seis fechas de vigencia × dos regímenes de ejecución.
**Única señal de precio localizada, y es de sanción, no de mercado:** 1,35 M £ a un operador y
50.000 £ por no contestar un requerimiento (Ofcom), y hasta **49,5 M AUD** en Australia.

## Opportunities by region

### North America

> **Actualización del pase 10 (2026-11-23) — el plano de ejecución, y dos cifras nuevas.**
> **Adopción:** la encuesta BTOS del **Census Bureau de octubre de 2026** mide **24.6%** de firmas
> usando IA (contra 19.8% de mayo), y **37% en firmas de 250+ empleados** (Census, mayo 2026). La
> penetración sube ~5 puntos en cinco meses y **el salto por tamaño de empresa se mantiene**.
> **Producción:** una encuesta de **+120 000 respondentes** reporta **8.6% con agentes en
> producción** y 14% en piloto — el extremo bajo del rango 8x de la tendencia 13, ahora con n de
> seis cifras.
> **Regulación — sigue sin ley federal, y un estado cambió de ley:** las fuentes se contradicen
> sobre Colorado. Una sostiene que **SB 26-189, firmada el 2026-05-14, derogó y reemplazó la
> Colorado AI Act antes de que entrara en vigencia**, y que la nueva aplica desde **2027-01-01**;
> otra sostiene que la original entró en vigencia el **2026-06-30**. **No se resuelve acá: se
> registra el conflicto**, porque una propuesta que cite la fecha equivocada pierde credibilidad
> en la primera revisión legal del cliente. Lo que no está en disputa: **ni EE.UU., ni Canadá, ni
> México tienen ley integral de IA en vigencia**, el nivel federal estadounidense se mueve por
> orden ejecutiva, y **California, Colorado y Texas fijan los plazos cercanos**. Canadá no tiene
> estatuto específico pero **PIPEDA y la Ley 25 de Quebec ya aplican** a cualquier sistema que
> toque dato personal; su estrategia *AI for All* (2026-06-04) incluye watermarking y un programa
> de certificación.
> **Oportunidad de este pase, concreta:** NA es la región donde el audit trail por llamada se pide
> en el pliego de compras y **no hay producto abierto que lo dé**. Ensamblar la capa faltante
> (ToolHive + OpenFGA + SPIRE + pipelock, las cuatro Apache-2.0) y entregarla con la definición de
> "producción" escrita y medida es la oferta que contesta la barrera declarada #1 —gobernanza— sin
> depender de **Entra Agent ID**, que es propietario y está GA desde abril de 2026. Ver receta 18.
> **Cautela de costo, y es un caso real citado:** una empresa grande **agotó su presupuesto anual
> de IA de 2026 en abril**. El consumo por tokens rompe el control financiero antes que la
> arquitectura — razón por la que la receta 18 lleva el gateway de la tendencia 31 adentro.


**Estado.** Es el mercado más grande y el de regulación más fragmentada. La adopción declarada
es alta pero la penetración real es menor de lo que sugiere el ruido: una fuente mide el uso de
IA en empresas de EE.UU. en **19.8%** (mayo 2026), subiendo a **37% en empresas de 250+
empleados**. La gobernanza va por detrás: **90% dice tener presupuesto de gobernanza de IA pero
solo 57% tiene una política formal escrita.**

**Regulación — el punto clave es que no hay un piso federal.** La administración siguió una
línea desregulatoria: una orden ejecutiva de diciembre de 2025 instruyó un grupo de trabajo del
DOJ frente a leyes estatales de IA, y un marco de marzo de 2026 pidió al Congreso **preempción**
de las leyes estatales, dejando espacio a normas estatales sobre menores, fraude y protección al
consumidor. Mientras eso no se resuelve, **las reglas vinculantes son estatales**:

- **Texas (TRAIGA)** — en vigor desde el **2026-01-01**
- **California (SB 53)** — transparencia de modelos de frontera
- **Colorado** — derogó y reemplazó su ley original antes de que entrara en vigor; la nueva aplica desde **2027-01-01**
- **Connecticut** — reglas de chatbots de compañía, **2026-05-27**
- **Canadá** — estrategia "AI for All" (**2026-06-04**): alfabetización, watermarking y un programa "Canada Trusted AI Certification". **No hay estatuto.** El regulador financiero OSFI aplica la guía E-23 desde **mayo 2027**
- **México** — sin ley general de IA

**Actualización 2026-11-23 — medición oficial contra medición de encuesta, y difieren 4x.**
El **Census Bureau de EE.UU.** mide **23.2% de *todas* las firmas empleadoras usando IA** en las
dos semanas al **2026-08-23** (BTOS). El **AI Index de Stanford** reporta **90% de uso
organizacional en Norteamérica** (88% global). **No son contradictorias: miden universos
distintos** —todas las firmas del país frente a organizaciones encuestadas, que son más grandes y
más digitales. Para una propuesta: **la cifra del 90% describe el mercado al que Globant ya vende;
la del 23% describe el país.** Usar la primera para dimensionar la competencia y la segunda para
dimensionar el crecimiento.

**Dato regulatorio nuevo y relevante para agentes:** **NIST anunció la AI Agent Standards
Initiative en febrero de 2026**, que cubre estándares de agentes, desarrollo de protocolo e
investigación de **seguridad e identidad de agentes**. Todavía no produce norma, pero marca dónde
va a aterrizar la exigencia. El **AI RMF de NIST** sigue siendo la referencia técnica
transversal de facto en EE.UU., y la **FTC** aplica la ley de protección al consumidor existente
a las afirmaciones engañosas sobre IA — es decir, **el riesgo legal hoy no viene de una ley de IA
sino del marketing sobre IA**.

**La pelea por la preempción es litigio, no solo política:** **xAI demandó para bloquear el
Colorado AI Act en abril de 2026** y el **DOJ pidió intervenir**; en mayo Colorado derogó y
reemplazó su ley antes de que entrara en vigor. Una fuente cuenta **cinco leyes estatales de IA ya
vinculantes a agosto de 2026** (California SB 53, Texas TRAIGA, reglas de Illinois sobre IA en
empleo, entre otras). **Para el cliente eso significa que el régimen puede cambiar durante el
proyecto**, lo que es un argumento directo a favor de política externalizada (OPA/Cedar) en vez
de reglas escritas dentro del agente.

**Oportunidad para Globant.** Vender **cumplimiento multi-jurisdiccional como arquitectura**:
un agente desplegado en EE.UU. debe poder cambiar de régimen por estado sin reescribirse. El
patrón concreto está en `compose/patterns.md` (nodos de política en LangGraph). Y dado que el
57% no tiene política formal escrita, hay una oferta previa al código: **escribir la política y
el harness que la hace cumplible.** La barrera declarada número uno en la región es gobernanza,
no capacidad técnica — y eso es consultoría, que es exactamente el músculo de Globant.

**Actualización 2026-11-23 (pase 7) — el costo pasó de preocupación a práctica universal, y la
capacidad más pedida es la que el open source no da.**

| Dato | Medición | Fuente / cautela |
|------|----------|------------------|
| Gestión de gasto de IA | **98%** de los practicantes, contra **63% en 2025** y **31% en 2024** | *State of FinOps 2026*, FinOps Foundation: **1 192 practicantes, >$83B de gasto cloud anual**. En dos años pasó de un tercio a universal |
| Capacidad más pedida de toda la encuesta | **Monitoreo granular de gasto de IA**: tokens, requests de LLM, utilización de GPU | Misma fuente. **Es exactamente la capa más pobre del open source** (ver `repos/foundations.md` → capa 4) |
| Utilización de GPU | **~5%** (Cast AI, 23 000 clusters K8s) **vs 15–30% durante inferencia** (otra fuente) | ⚠️ **Conflicto no resuelto.** Datasets y métodos distintos; no se promedian |
| Gobernanza de IA | Pocas organizaciones tienen un sistema de gestión de IA **integrado y auditable**; la mayoría aplica guías de forma selectiva | Encuesta Dentons. Consistente con la barrera #1 que esta KB ya registraba |
| Inversión | Nivel de inversión **~14% más alto** en H1 2026 que en el mismo período del año anterior | DLA Piper |
| Regulación | **Sin ley federal uniforme: las legislaturas estatales son el arquitecto principal.** El *America's AI Action Plan* (jul-2025) prioriza habilitar la adopción antes que restringirla | FTI Consulting |
| Exceso de presupuesto de IA | "73% excedió su presupuesto", "sólo 20% predijo el gasto con ±10%" | ⚠️ **NO VERIFICADO.** Circula atribuido al *State of FinOps 2026* pero no se pudo confirmar contra el informe primario |

**Lectura de venta.** North America es la región donde el comprador **ya aceptó que el costo es
un problema** —98% lo gestiona— y **todavía no tiene la herramienta** que pide. No hay que vender
el diagnóstico, que ya está hecho. Hay que vender el instrumento: atribución de tokens por
equipo, por proyecto y por agente, que es lo que ninguna pieza open source de la capa 4 sabe
hacer sola. El camino concreto está en `compose/patterns.md` → **Receta 10**, y arranca por
showback (siempre exigible) antes que chargeback (depende de la política contable del cliente).

**Y conviene decidir el conflicto de GPU antes de la propuesta, porque cambia el producto:** si
la utilización real del cliente está cerca del 5%, el problema es GPU ociosa y la respuesta es
`opencost` + rightsizing. Si está en 15–30%, el problema es el token y la respuesta es la dieta
de la Receta 9. **Medir primero cuál de los dos es; no asumirlo.**


#### Pase 8 — el plano de contexto: dónde se rompe antes del agente

**El mercado de IDP (intelligent document processing) está liderado por esta región y el dato es
el más citable del plano:** North America concentró el **46,01% del mercado en 2025** (Fortune
Business Insights).

**El tamaño, con la cautela de siempre — la dispersión entre publicadores es de ~3,7x:**

| Publicador | 2025 | 2026 | Largo plazo | CAGR |
|-----------|------|------|-------------|------|
| GMI | USD 2,88B | USD 3,62B | USD 24,99B (2035) | — |
| IMARC | USD 3,3B | — | — | — |
| The Business Research Company | — | USD 4B | — | 33,4% |
| Fortune Business Insights | **USD 10,57B** | — | — | — |
| Technavio | — | — | — | 35,9% (2025–30) |
| Expert Market Research | — | — | **~USD 119B (2035)** | 34,7% (2026–35) |

**Conflicto registrado y NO resuelto:** la base 2025 va de USD 2,88B a USD 10,57B y la proyección
2035 de USD 25B a USD 119B. **No cotizar con una sola de estas tablas.** La diferencia es de
definición —algunos miden sólo software, otros incluyen servicios— y uno de los reportes ubica el
software de IDP en USD 16,67B para 2025, por encima de todos los demás. Lo defendible es el
**orden de magnitud y la dirección**, no el número.

**Adopción:** el índice de Ramp mide la adopción **paga** de IA en empresas de EE.UU. pasando de
**5,2% (enero 2023) a 43,8% (septiembre 2025)**, liderada por tecnología, finanzas y manufactura.

**El dato que conecta con el plano de contexto:** una encuesta de Dentons a responsables legales
de North America encuentra que las organizaciones **aplican su guía de gobernanza de IA de forma
selectiva, y muy pocas tienen un sistema de gestión de IA integrado y auditable**. Cruzado con la
tendencia 9 de esta KB —*el cuello de botella es la gobernanza, no el modelo*— la lectura
operativa es: **la gobernanza se cae primero en la capa de datos, no en la del modelo.** Cuando el
cliente no puede decir de qué documento salió una respuesta, ni con qué parser, ni en qué versión,
no tiene gobernanza: tiene una demo.

**Regulación:** sigue sin haber ley federal unificada; el AI Action Plan de julio de 2025 es la
referencia federal y una orden ejecutiva de diciembre de 2025 apunta contra las leyes estatales,
movida que parte de la prensa lee como invasión de competencias. **El vector regulatorio sigue
siendo estatal.**

**La oferta que se desprende, y es específica de esta región:** *procedencia y trazabilidad
documental auditable*. No "hacemos RAG": **de qué documento, qué parser, qué versión, qué
fragmento y con qué score de recuperación** — con `ragas` dando el número. Es lo que convierte un
PoC en algo que pasa una auditoría, y es exactamente lo que la encuesta de Dentons dice que falta.

#### Actualización del pase 9 (2026-11-23) — la brecha ahora tiene duración, no sólo porcentaje

**El dato nuevo más útil de la región es temporal.** Una encuesta de Codiste a **53 CTOs de
empresas estadounidenses** reporta **83% de adopción agentic financiada en 2026 y sólo 41% llegando
a producción**, con un dato que ninguna otra fuente de esta KB daba: **la mediana de tiempo entre
financiar un proyecto de agentes y desplegarlo en producción pasó de 7,8 meses en 2025 a 11,4 meses
en 2026.** ⚠️ **Procedencia:** es una encuesta de una consultora de desarrollo, con n=53. Se
registra por la *forma* del dato —la mediana creció **46%** mientras la adopción crecía—, no por el
decimal.

**Esa es la misma brecha que esta KB mide desde el pase 4, vista por el otro eje: no es que los
pilotos fracasen, es que tardan cada vez más en cruzar.** Y lo que se alarga es precisamente lo que
mide el pase 9 —tests que prueben algo, evidencia de qué se despliega, compuerta de política,
rollback—, porque es lo que un comité de riesgo pide antes de firmar. **El entregable que acorta la
mediana es la compuerta de entrega, no un agente más.**

**Gobernanza, mismo cuadro por otra fuente:** una encuesta de OneTrust reporta **87% de
organizaciones que fomentan el uso de agentes y 47% que dice tener gobernanza y controles claros
detrás.** Cuarenta puntos de distancia entre el permiso y el control.

**Regulación — el vector sigue siendo estatal y ahora hay cuenta:** a agosto de 2026 hay **cinco
leyes estatales de IA que ya obligan**, entre ellas la ley de modelos frontera de California
(**SB 53**), **TRAIGA** en Texas y las reglas de Illinois sobre IA en empleo. **Colorado derogó y
reemplazó su AI Act en mayo de 2026**: la versión nueva abandona el encuadre de "IA de alto riesgo"
y regula la **decisión automatizada en decisiones consecuentes**, con entrada en vigor reportada
para el **1 de enero de 2027**. El borrador federal de preemption **está trabado desde junio de
2026**. El **NIST AI RMF** sigue siendo voluntario y sigue siendo la referencia que piden los
contratos.

**Y un dato de cadena de suministro que es de esta región y pega en todas:** CISA, NSA, FBI y
socios internacionales publicaron el **2026-07-29** los ***2026 Minimum Elements for an SBOM***,
que reemplazan la línea base NTIA de 2021 y agregan **licencia del componente, hash, nombre de la
herramienta que generó el SBOM y contexto de generación**. **No es vinculante**, pero es lo que va
a aparecer en los pliegos: en Norteamérica el mecanismo de cumplimiento es el **procurement**, no
la multa.

**La segunda oferta que se desprende, nueva en este pase:** *acortar la mediana de 11,4 meses*.
Se vende como reducción de time-to-production con un número de partida medible (DevLake sobre los
datos del cliente, antes de tocar nada) y una compuerta de entrega auditable como entregable.
Receta 15 y Receta 17.

#### Actualización del pase 11 (2026-11-23) — **la adopción escaló, el EBIT no, y la regulación sigue siendo estatal**

**El dato de negocio.** McKinsey 2026: las empresas de más de USD 1 000 M que **escalaron** agentes
en al menos una función pasaron de **27% a 40%**, y las que atribuyen **impacto positivo en EBIT a
nivel empresa** siguen en **37%, plano**. **13 puntos más de despliegue, cero puntos más de valor
demostrable.** En NA, donde la adopción es la más alta del mundo, esto define el pitch: el cliente
no necesita que le muestren un agente andando, necesita **el delta medido** (receta 17).

**Y el build-vs-buy se invirtió:** **32% decidió NO comprar al menos un producto o feature porque
podía construirlo internamente con herramientas de codificación agentic** (McKinsey). Es la
oportunidad y el riesgo en el mismo número.

**La brecha de medición también está en la adopción, no sólo en la "producción".** Dos cifras
oficiales de 2026 sobre el mismo país:

| Fuente | Cifra | Qué mide realmente |
|--------|-------|--------------------|
| **US Census Bureau** (ago-2026) | **23,2%** de las firmas usan IA | Uso en una **ventana de dos semanas**, todas las firmas |
| **Stanford AI Index 2026** | **90%** de adopción organizacional | **Cualquier** uso, organizaciones grandes |

**~4x de rango sobre el mismo mercado**, por definición y por universo — la misma enfermedad que
la tendencia 13 diagnosticó para la palabra "producción" (rango 8x). **Regla de engagement: no
citar una cifra de adopción sin la definición y el universo pegados.**

**Regulación: sin ley federal, y el intento de preemption se frenó.** A agosto de 2026 hay **cinco
leyes estatales de IA que ya obligan**, entre ellas **California SB 53** (modelos frontera),
**Texas TRAIGA** e **Illinois** (IA en empleo); **Colorado derogó y reemplazó la suya antes de que
entrara en vigencia, en mayo de 2026**; y el **borrador federal bipartidista de preemption de junio
de 2026 está trabado**. **Canadá** lanzó su estrategia **"AI for All" el 2026-06-04**. **México
sigue sin ley general de IA** (ver LATAM).

**Lo que esto significa operativamente:** la matriz de cumplimiento de un cliente norteamericano
es **por estado y por sector**, no nacional, y **cambia de un trimestre al otro** (Colorado es la
prueba). Eso favorece la arquitectura de la receta 6: la política como dato versionado y
evaluable, no como reglas cableadas en el agente.

> **Vacío declarado de este pase en NA:** no se encontró una fuente primaria y verificable para
> las cuotas de mercado de herramientas de codificación con IA (una fuente secundaria afirma
> "GitHub Copilot Enterprise 54% de penetración" **sin metodología publicada**). **No se usa.**
> Lo que sí está medido y es citable: Gartner, 2026-11-18 — **sólo el 10% de las empresas
> sandboxea workflows agentic en preproducción hoy** (target 70% para 2030).


#### Pase 12 (2026-11-23) — el plano de legado: **la demanda más grande y concreta de la región**

**Por qué North America primero en este plano:** es donde están los mainframes que mueven dinero y
donde ya hay referencias públicas con volumen declarado.

- **IBM:** COBOL sostiene **más del 40% de los sistemas de banca en línea**, **80% de las
  transacciones con tarjeta presenciales** y **95% de las transacciones de ATM**.
- **Referencias con cifras públicas:** **Toyota Motor North America** modernizó **más de 40
  millones de líneas** de COBOL a Java con AWS Transform; **Morgan Stanley** declara **más de 17
  millones de líneas** con plataforma propia; **Kyndryl** ganó el reemplazo de **cinco sistemas
  COBOL** de la **División de Vehículos de Carolina del Norte** (sector público estatal).
- **El evento que movió el precio:** en **febrero de 2026** Anthropic posicionó Claude Code para
  modernización de COBOL y **la acción de IBM cayó más de 13% en una sola rueda**. ⚠️ Dato de
  prensa secundaria (PYMNTS/domain-b), no de un *filing*: **la dirección sirve, la causalidad no se
  afirma.**
- **Lo que la región compra y nadie vende en abierto:** `cobol java migration stars:>=50` → **0**.
  El sample más grande del mundo tiene **234★** y es de Microsoft. **El cliente norteamericano tiene
  presupuesto, referencias y presión del board, y no hay producto: hay servicio.**

**La oportunidad, dicha en la forma en que la compra un banco de NA:** no "migramos su COBOL" sino
**"le entregamos el expediente de equivalencia"** — la evidencia auditable de que el programa nuevo
hace lo mismo que el viejo, caso por caso. Es lo que exige el *change management* de un core
bancario y es exactamente lo que el benchmark dice que los modelos **no** garantizan (migración es
la peor de las tres categorías; 97% de los fallos se creen éxitos). → **Receta 22.**

⚠️ **Cifras de vendor registradas y NO adoptadas:** "70–85% de automatización en conversión
COBOL→Java en 2026" y "desarrolladores COBOL: 220 000 en 2026 → 18 000 en 2030". **Ninguna tiene
fuente primaria localizable; se registran para poder reconocerlas en un pliego, no para citarlas.**

#### Pase 13 (2026-11-28) — el plano de accesibilidad: **el plazo público se corrió un año, el litigio privado no se movió**

> **El plazo se corrió y el requisito quedó.** La regla de **ADA Title II** sobre web y apps de
> entidades públicas se extendió **un año** por *interim final rule* de abril de 2026 (las fuentes
> secundarias discrepan entre el 17 y el 20): **2027-04-26** para entidades que sirven a ≥50.000
> personas y **2028-04-26** para las de <50.000 y distritos especiales. **`28 CFR 35.200(b)` sigue
> exigiendo WCAG 2.1 A y AA.** Una fuente todavía publica las fechas viejas (2026-04-24 /
> 2027-04-24): está desactualizada.
> **Segunda industria consecutiva con este movimiento** —`retail-kb` midió FSMA 204 corriéndose de
> 2026-01-20 a 2028-07-20 con requisitos intactos—, así que **no vender el plazo en NA**.
>
> **El reloj real es el litigio, y es privado.** Seyfarth Shaw: **3.117 demandas web federales en
> 2025**, +27% interanual, **36% de todas las ADA Title III**; **5.006 presentaciones Title III en
> el primer semestre de 2026** contra un promedio de 4.463 para los primeros semestres de los
> últimos cuatro años. UsableNet, que además cuenta tribunales estatales, proyecta **≈6.176 para
> 2026**, con **≈79% contra e-commerce**. Seyfarth **no** publicó todavía el corte web de mitad de
> año: no inventar esa cifra.
>
> **La oportunidad, y el anti-producto.** Vender **reducción de riesgo de litigio con evidencia**
> (reporte normalizado + expediente ACR + diffs aprobados por humano), no cumplimiento de un plazo
> que se corrió. Y **no** vender overlay: entre **~20%** (UsableNet) y **27,4%** (mayo 2026) de los
> demandados **ya tenía uno instalado**, la FTC multó a accessiBe y en febrero de 2026 avanzó
> parcialmente una class action contra UserWay. El mercado de **servicios** de remediación
> (≈USD 7.160 M en 2026) es **8x** el de software (≈USD 850–930 M): este plano es un negocio de
> servicios, que es exactamente la forma de Globant.
>
> **Lo que está roto del lado público y es una oportunidad concreta:** `GSA/openacr`, la herramienta
> **oficial** del gobierno de EE.UU. para el expediente ACR/VPAT, tiene el **mainline muerto desde
> 2024-03-12** (26 meses de divergencia contra su `pushed_at`). El **formato** sirve y está adoptado;
> el **repo** no se mantiene. Un cliente del sector público con fecha 2027-04-26 necesita ese
> expediente y la herramienta de referencia está abandonada.


#### Pase 14 (2026-11-29) — gobierno del dato: **NA es el autor de casi todo el substrato permisivo**

**Medición de autoría, y es la concentración más fuerte que ha registrado esta KB en un plano.**
Prácticamente todo el substrato Apache-2.0 del gobierno del dato es de origen norteamericano:
Airflow y Iceberg (Apache Software Foundation), `dbt-core` (dbt Labs), Dagster, Prefect, Unity
Catalog (Databricks), DataHub (origen LinkedIn), Trino, `deequ` (AWS), `DataProfiler` (Capital One),
`data-contract-template` (PayPal), Dataverse (Harvard IQSS), Great Expectations, Delta Lake.
**44.169 ★ de catálogo y linaje Apache-2.0 íntegra, y la autoría es casi toda de aquí.**

**La consecuencia comercial es la inversa de lo que parece.** Como el substrato es permisivo y
abundante, **en NA el diferencial no está en traer software: está en la capa que no existe** — los
133 ★ de capa agéntica frente a 44.169 ★ de substrato (TREND 47). Un encargo norteamericano llega
con Airflow, dbt y un catálogo ya instalados; lo que no tiene es la pieza que **lee el linaje y
decide**.

**Y la baja también es de aquí:** `amundsen-io/amundsen` (4.781 ★, origen Lyft) está **ARCHIVADO**
desde 2026-09-10. Es el catálogo que más stacks norteamericanos tienen instalado y ya no se
mantiene → **mercado de migración identificable, con artefacto y fecha.**

**Postura regulatoria (fuentes secundarias, ninguna primaria alcanzable):** no hay ley federal de
IA; el empuje normativo es estatal y **no coordinado**. Varias normas entraron en vigor el
**1 de enero de 2026**, entre ellas la *Responsible AI Governance Act* de Texas y las leyes de
transparencia y de datos de entrenamiento de California. En Canadá la ausencia de marco federal
empuja el gobierno a las provincias. Encuestas de despacho y consultora (Dentons, PwC Canada)
describen la misma brecha: se aplica la guía de gobierno **selectivamente** y casi nadie tiene un
sistema de gestión **auditable e integrado**.

> **NO CITABLE, y es el dato que más se pediría.** La cifra de Gartner que circula —*60% de los
> proyectos de IA abandonados hasta 2026 por dato no apto*— **no se pudo verificar en fuente
> primaria: `gartner.com` está fuera de los dominios permitidos de esta sesión** (ENOTFOUND). Lo
> mismo el 85% de fallos atribuido a calidad de dato y el coste de 12,9 M USD/año: **repetidos por
> secundarias y sin confirmar.** Por la regla 3 del P31, mientras no haya cifra de daño en fuente
> primaria **esto es un hueco, no una oportunidad cuantificada** — se vende el mecanismo (linaje
> auditable, contrato en CI), no el porcentaje.


#### Pase 15 (2026-11-29) — PQC: **Norteamérica avanzó, y rompe la racha de dos industrias retirándose**

> **Confianza:** sólo fuentes secundarias. `digital-strategy.ec.europa.eu`, `www.ncsc.gov.uk` y
> `www.gov.br` **no resuelven DNS** en esta sesión (fuera de la allowlist de red), así que **ninguna
> fecha de este plano se verificó en el documento oficial**. Se etiqueta la corroboración; no se
> simula lectura primaria.

**NIST IR 8547 quedó FINAL el 2026-10-27** (corroborado por ≥4 fuentes secundarias). Lo decisivo es
que **la versión final ENDURECIÓ el borrador de 2024**:

- Todo algoritmo de clave pública cuántico-vulnerable aprobado queda **deprecado después de 2030** y
  **prohibido después de 2035**, **con independencia del tamaño de clave**.
- El borrador sólo aplicaba el escalón 2030 a los parámetros de 112 bits, y dejaba **P-256,
  RSA-3072 y Ed25519** tranquilos hasta 2035. **La final eliminó ese hueco**: esos tres parámetros
  —los que están de hecho desplegados— **entran en el escalón de 2030**.
- Federal, vía Executive Order + memo de OMB: **establecimiento de clave PQC para HVA y sistemas de
  alto impacto antes del 2030-12-31**, y **firma digital PQC antes del 2031-12-31**.
- **Lo que IR 8547 NO dice:** cuánto dura el estatus de *legacy use* para esos algoritmos. Queda
  abierto y no se debe vender como resuelto.
- **Híbridos: las fuentes se contradicen.** Una aclaración del `pqc-forum` de 2024 decía que la
  prohibición de 2035 no pretendía cubrir esquemas híbridos que incluyan un PQC aprobado; sobre si
  la **deprecación de 2030** alcanza a los híbridos **no hay acuerdo entre fuentes**. No fijar un
  contrato sobre este punto sin leer la tabla oficial.

**Por qué importa para esta KB más allá del plano:** `retail-kb` p10 midió el retroceso de NA en
FSMA 204 y `technology-kb` p13 el de la Regla del Título II de la ADA (+1 año). **Éste es el primer
plazo norteamericano que esta KB ve ENDURECERSE en tres pases consecutivos**, y además sin litigio
de por medio. La hipótesis «NA siempre se retira» queda falsada: **depende de si la obligación es
sobre una conducta observable (accesibilidad, trazabilidad) o sobre un ARTEFACTO TÉCNICO
sustituible (un algoritmo). El artefacto no se puede posponer negociando.**

**Oportunidad concreta, y es la de menor fricción de las cuatro regiones:** el deber federal 2030/2031
es **sobre inventario y sustitución**, no sobre opinión. Un CBOM con clasificación de confidencialidad
≥10 años es un entregable medible, y el escalón de 2030 ahora **incluye P-256 y RSA-3072**, que es
literalmente todo el parque TLS instalado.


#### Pase 16 (2026-11-30) — i18n/l10n: **la única región donde el deber de idioma RETROCEDIÓ, y se parte en dos por dentro**

**El hecho, y es el único de su tipo en las cuatro regiones:** la **Executive Order 14224** del
**2025-03-01** designó el inglés como **lengua oficial de los Estados Unidos** y **revocó la EO
13166** (*«Improving Access to Services for Persons with Limited English Proficiency»*, del
2000-08-11). Un memorando del Attorney General del **2025-07-14** la implementó rescindiendo la guía
derivada, y el sitio `lep.gov` quedó suspendido en julio de 2025. **Todas las demás regiones de este
plano endurecieron o mantuvieron su obligación lingüística; Norteamérica la derogó.**

**Lo que NO desapareció, y es lo que sostiene la demanda:** una *executive order* **no deroga una
ley del Congreso**. Siguen vigentes el **Title VI** de la Civil Rights Act, la **§1557** de la ACA
(sanidad), la **ADA** y la legislación **estatal**. El propio texto de la EO 14224 aclara que los
jefes de agencia **no están obligados** a retirar materiales ya existentes en otros idiomas: deja la
decisión a su discreción. **Traducción comercial: el presupuesto de *language access* dejó de venir
de un mandato federal y pasó a venir del suelo estatutario y del riesgo de litigio** — que es un
comprador distinto, más cauto y más jurídico, pero no un comprador ausente.

**Y la región se parte por dentro: Quebec va en la dirección exactamente opuesta.** La *Charte de la
langue française* reformada por la **Loi 96** impone obligaciones de **francés en la interfaz** de
software y aplicaciones, cobertura de **todos los elementos de cara al usuario** (no una traducción
parcial), francés **por defecto** para usuarios en Quebec, y alcanza a correos transaccionales,
facturas y mensajes de error. Del lado laboral, un empleador no puede exigir el uso de software
exclusivamente en otra lengua **cuando existe versión francesa**. En contratos de adhesión, la
versión francesa debe entregarse al cliente **desde el 2023-06-01**.

> **Confianza, etiquetada y no simulada (regla heredada del p15):** `legisquebec.gouv.qc.ca` y
> `oqlf.gouv.qc.ca` **no resuelven DNS** en esta sesión, así que **nada de lo anterior sobre la Loi
> 96 se leyó en la fuente primaria**: son fuentes secundarias, y además **mayoritariamente blogs de
> proveedores de traducción**, que tienen interés comercial en maximizar el alcance de la norma. Dos
> afirmaciones concretas **NO quedaron corroboradas** y no deben llevarse a una reunión: *(a)* que
> la obligación sobre software entró en vigor en **junio de 2025**, y *(b)* un **umbral de 25
> empleados** (rebajado desde 50). **Trabajo nombrado para un pase con red: leer la Charte en
> Légis Québec y la guía del OQLF.** La EO 14224 sí está corroborada por múltiples fuentes
> independientes, incluido el registro federal (90 FR 11363).

**La oportunidad, y es de arquitectura y no de traducción:** un producto que se venda en EEUU **y**
en Quebec vive bajo **dos regímenes opuestos a la vez** —uno que acaba de retirar el empuje federal
y otro que exige paridad de interfaz— dentro de **un solo mercado norteamericano**. Eso no se
resuelve con un proveedor de traducción: se resuelve con **una arquitectura de catálogos por
jurisdicción**, que es precisamente la receta **P50**. Es el argumento más vendible del plano en esta
región porque **no depende de que el cliente crea en la IA**, sino de que tiene usuarios en Montreal.

#### Pase 17 (2026-11-30) — el aviso: **NA es el dueño del registro, y su registro no tiene licencia**

**La región que numera las vulnerabilidades del mundo y la que menos las licencia.** Norteamérica
opera el programa CVE, el catálogo KEV y el enriquecimiento; y el corpus canónico
—[CVEProject/cvelistV5](https://github.com/CVEProject/cvelistV5), 3 342 ★, todos los registros CVE
actualizados cada ~7 minutos— **no tiene archivo de licencia ni identificador SPDX**: se rige por los
*CVE Program Terms of Use*, un documento web que puede cambiar sin un *commit*.

**El riesgo de gobernanza, dicho con la distinción que importa: la plata se resolvió, el gobierno
no.** CISA declaró en **marzo de 2026** que el programa está plenamente financiado bajo su
patrocinio, lo que cierra el susto que empezó en abril de 2025 cuando el contrato con MITRE estuvo a
punto de caducar y se extendió **11 meses**. Pero los términos del contrato **siguen sin divulgarse,
y según el reporte ni los miembros del CVE Board tienen visibilidad**, con MITRE rehusando dar
detalles por protecciones legales. La **CVE Foundation**, creada en abril de 2025 por miembros del
board para reducir la dependencia de un único patrocinador estatal, **quedó reevaluando sus pasos**
tras la extensión y su rol efectivo sigue sin definirse. ⚠️ **Conflicto registrado y NO resuelto:**
una fuente lista como pregunta abierta si el financiamiento de MITRE terminó definitivamente el
**2026-03-16**.

**Lo que NA sí entrega gratis, y es la base de un entregable:** `cisagov/vulnrichment` (894 ★,
**CC0-1.0**, dominio público) agrega CVSS, CWE, CPE y SSVC a los registros que los CNA dejan
incompletos, y `CVEProject/cve-services` (272 ★, **CC0-1.0**) es la API con la que un CNA publica.
**Dominio público puro: se puede embeber, redistribuir y revender sin atribución.**

**NA también co-escribió la doctrina de las otras dos regiones.** El **2026-07-15**, CISA y la NSA
(EE.UU.) publicaron junto a **JPCERT/CC (Japón), NCSC-NL (Países Bajos) y NCSC-UK** una guía conjunta
para establecer programas de divulgación coordinada, que reconoce explícitamente el rol de los
**intermediarios** (coordinadores de terceros y CSIRT nacionales). **Cinco agencias de tres regiones
firmando el mismo documento: es el activo transregional del plano, y es reutilizable sin licencia
porque es doctrina pública.**

> **Oportunidad Globant en NA.** El cliente norteamericano típico **consume** CVE y **no publica**
> avisos legibles por máquina. Dos ventas distintas: *(a)* **higiene del registro** — un cliente que
> es CNA o quiere serlo necesita autoría y validación de registros, y la herramienta más usada
> (`Vulnogram`) **dejó de ser open source en enero de 2026** (ver trampa en `repos/foundations.md`),
> así que hay un hueco de herramienta propia con licencia limpia; *(b)* **el manifiesto de
> atribución** — montar la capa de consumo sobre `osv-scanner`/`grype` (Apache-2.0) es trivial, pero
> **el DATO que ingieren es CC-BY-4.0 en tres de las bases principales**, lo que impone atribución en
> el entregable del cliente. Nadie lo está mirando y es exactamente el tipo de hallazgo de *due
> diligence* que esta KB ya vende en otros planos.


#### Pase 18 (2026-12-01) — el plano de la salida: **NA no regula la salida de la nube, regula la salida de la red social**

**Lo buscado y NO encontrado, dicho explícitamente:** no existe regla federal ni de la FTC sobre
cargos de egreso o conmutación de nube. Se buscó `US state data portability interoperability law
2026 cloud egress FTC` y el resultado es inequívoco: **las reglas de egreso que aparecen son todas
europeas.** La ACCESS Act de 2021 habría obligado a la FTC a fijar estándares de interoperabilidad
y portabilidad — **nunca se promulgó**, quedó en proyecto de la Cámara. La FTC actúa por la Sección 5
de la FTC Act y por su taller de 2020 sobre efectos competitivos de la portabilidad; **no hay
rulemaking.** Ese vacío es el dato: en NA el deber de salida no está en la capa de infraestructura.

**Dónde SÍ está, y es un recorte muy distinto:** la **Utah Digital Choice Act, vigente el
2026-07-01**, obliga a los servicios de redes sociales que traten datos por medios automatizados a
permitir al consumidor de Utah **exportar sus datos personales en formato legible por máquina** y
**además a soportar la transferencia a otra plataforma usando estándares abiertos o públicamente
documentados**. Esa segunda mitad es la que importa y es la que casi nadie implementa: exportar es
un botón, *transferir a un competidor por un estándar documentado* es un protocolo. South Dakota
replica con una Digital Choice Act vigente **desde julio de 2027**. Un roundup de junio-2026
menciona a New York, Minnesota, South Carolina, Virginia y California siguiendo el mismo camino,
pero **los reporta en trámite y no se pudo confirmar su estado: no citar ninguno de esos cinco como
ley.** Derecho de portabilidad genérico (sin la obligación de transferencia) ya vigente en
Kentucky (2026-01-01), Indiana y Arkansas (2026-07-01).

**La oportunidad de NA es por tanto de PROTOCOLO, no de cumplimiento tarifario:** quien ya tenga un
conector de dataspace hablando un protocolo documentado puede satisfacer la mitad difícil de Utah
sin construir nada nuevo. Es **la quinta vez en esta KB que NA no impone formato de dato**: aquí
impone *destino* (que el dato pueda irse a un competidor), que es más barato de cumplir y más caro
de cumplir **bien**.

**Adopción, para dimensionar el comprador:** la adopción paga de IA en empresas de EE.UU. pasó de
5,2 % (ene-2023) a 43,8 % (sep-2025), con tecnología al 73 %, finanzas 58 % y manufactura 43 %
(cifra de Ramp vía consultora, **es de sep-2025, no es la última**). KPMG espera más evaluaciones de
riesgo y aseguramiento de IA en 2026; Dentons encuentra que pocas organizaciones tienen un sistema
de gestión de IA **auditable**. El AI Action Plan de julio-2025 y la orden que crea un AI Litigation
Task Force para impugnar leyes estatales de IA empujan en dirección contraria a la fragmentación
estatal: **el riesgo regulatorio de NA es de conflicto federal-estatal, no de un reglamento único.**

#### Pase 19 (2026-12-01) — la cartera de identidad: **el estándar es público, pero la ACEPTACIÓN la decide la TSA y la cartera es propietaria**

> **Confianza:** licencias / estrellas / `pushed_at` **de primera mano**. Todo dato regulatorio es
> **SECUNDARIO**: `www.aamva.org` da **HTTP 000** por el proxy en esta sesión.

**El diseño de la región, y es el que menos oferta abierta produce de los que publican algo.**
El estándar técnico es público — **ISO/IEC 18013-5**, con las *mDL Implementation Guidelines*
**v1.6 (julio-2026)** de AAMVA encima, que añaden requisitos propios de Norteamérica y que,
según su propio texto, cubren **cualquier credencial de identidad móvil**, no sólo licencias.
Pero:

- **La aceptación cuelga de un reconocimiento, no del cálculo correcto.** El conteo de referencia
  está definido como *«credenciales que la TSA acepta en su control»*: **21 estados + Puerto Rico**
  según el toolkit de AAMVA de **abril-2026**, **22 + Puerto Rico** según un tercero al
  **18-nov-2026**. Una fuente dice **38 estados** y **se descarta por falta de respaldo**.
  La definición TSA **es más estrecha que «emite»** y no cubre pilotos ni aceptación en recintos.
- **La credencial viaja en cartera PROPIETARIA** (Apple Wallet / Google Wallet), con estados que
  sólo ofrecen app propia. **No hay cartera que construir.**
- **Tener programa no es tener uso:** a fin de 2025 sólo **~7%** de los titulares elegibles había
  activado un mDL, con **21% en Arizona y 1% en Alaska**.
- **No hay marco federal.** Se reporta discusión en el Congreso **sin legislación aprobada** (dato
  fechado abril-2026).

**La oferta abierta, que es delgada y hay que decirlo:** la pieza real de la región es
[`digital-credential-frameworks/bifold-wallet`](https://github.com/digital-credential-frameworks/bifold-wallet)
(**204★**, **Apache-2.0** leído por bytes: 11 343 B `sha256:1deb2f0bad7a`,
`Copyright 2021 Indicio, PBC.`), cartera React Native extensible de linaje canadiense. Se ubicó
además [`Northern-Block/vc-artifact-registry`](https://github.com/Northern-Block/vc-artifact-registry)
(0★, **sin licencia**). **Contra >20 repos de la Comisión Europea y ocho gobiernos publicando
código en EMEA, NA aporta esencialmente un repo.**

**Y el camino MIT de este plano NO es norteamericano:** es
[`govuk-one-login/mobile-wallet-mdoc-builder`](https://github.com/govuk-one-login/mobile-wallet-mdoc-builder)
y su `-validator`, **MIT por bytes, del gobierno británico, 0★** — construyen y validan el mismo
formato mdoc que exige AAMVA. **La herramienta más permisiva para el estándar de NA la publicó
otra región.**

**Oportunidad, y la forma es «camino adicional», nunca principal:**

- **Un verificador mdoc con ~7% de cobertura asumida.** Un flujo que dependa de mDL falla el 93%
  de las veces: el diseño correcto lleva **doble camino siempre activo** (ver **P62**).
- **El puente al IAM instalado**, que es donde está el dinero y donde está la trampa: el plugin
  OID4VP para Keycloak es **AGPL-3.0-only** (verificado por bytes) y **corre dentro del proceso**,
  así que el límite RPC no salva. La alternativa permisiva es
  [`acapy-vc-authn-oidc`](https://github.com/openwallet-foundation/acapy-vc-authn-oidc)
  (**Apache-2.0**, 157★). **Esa elección es una línea de presupuesto, no un detalle.**
- **Reconciliar el parque contra el reconocimiento TSA** con instantáneas fechadas, por el mismo
  motivo que P59 de automotive: lo que se discute después es *«esto era aceptable EN ESA FECHA»*.


#### Pase 20 (2026-12-02) — la responsabilidad por producto: **el Estado se retiró de imponerla y el MERCADO DE SEGUROS la impuso en su lugar**

**El hallazgo de la región, y es el que más sorprende del pase:** en Norteamérica la restricción
que de verdad ata no es una ley, **es una exclusión en un formulario de póliza.**

- **No hay estatuto federal de responsabilidad por software.** La política federal de 2026 se
  orientó a **limitar las leyes estatales de IA**, no a añadir deberes. La responsabilidad corre
  por *tort* del derecho estatal.
- **Y el Estado retiró explícitamente la propuesta que habría cambiado eso:** la **Estrategia Cyber
  de EE. UU. de marzo de 2026 abandonó el traslado de responsabilidad a los proveedores de software**
  en favor de la desregulación (análisis CSIS). Es decir: la vía legislativa se cerró **este año**.
- **Pero la vía aseguradora se cerró al mismo tiempo y en dirección contraria:** la exclusión
  **ISO `CG 40 47`, vigente desde enero de 2026**, **saca el daño corporal y material causado por IA
  de las pólizas estándar de responsabilidad civil general.** El riesgo no desapareció: **dejó de
  estar cubierto.**
- **Lo que sí legisló un estado, y es quirúrgico:** el **Código Civil de California §1714.46**, en
  vigor desde el **1 de enero de 2026**, **prohíbe al demandado alegar que el sistema de IA causó el
  daño autónomamente.** Mata la defensa de «la máquina decidió sola».
- Otros relojes estatales ya corriendo: **Texas TRAIGA** y **California SB 53**, ambos vigentes
  desde el **1 de enero de 2026**; **Colorado** reemplazó su AI Act por una norma más estrecha sobre
  decisión automatizada, firmada el **14 de mayo de 2026**.
- Señal judicial temprana: demandas de **marzo de 2026** contra Google y OpenAI empiezan a aplicar
  doctrina de producto a IA. **Es litigio incipiente, no doctrina establecida** — se marca como tal.

**La forma de la oportunidad, y es distinta a la de EMEA:** acá no se vende cumplimiento (no hay
norma que cumplir). Se vende **asegurabilidad**. Con `CG 40 47` vigente, el cliente que despliega
agentes tiene un riesgo **no cubierto** y su broker le va a pedir evidencia para cotizar una póliza
específica de IA. **El entregable que paga es el expediente que hace cotizable el riesgo:**
atestación de build (`in-toto/witness`), inventario a nivel producto (`product-sbom-vex`), traza
retenida (`logfire`), y el registro de que la defensa de autonomía **no está disponible** en
California. Es trabajo de ingeniería con comprador en el área de riesgo, no en la de legal.

**Lo que NO se encontró, y se declara:** ninguna pieza abierta que produzca un expediente en
formato que un suscriptor de seguros acepte. `insurance` daba **0** en esta KB antes de este pase y
la búsqueda en GitHub no devolvió nada ubicable. **Hueco real, y es el más monetizable del pase.**

#### Pase 21 (2026-12-03) — la declaración energética: **el dato no lo pide un registro ambiental, lo piden el regulador tarifario y el fisco**

**La estructura, y es la que distingue a NA de las otras tres regiones:** no hay norma federal que
obligue a un centro de datos a declarar su energía. La obligación vive en **dos planos estatales
distintos**, y conviene no confundirlos porque el comprador y el artefacto son distintos:

**(a) Nivel EMPRESA — divulgación climática de California.** `SB 253` cubre empresas con ingresos
**> US$1.000 M** y `SB 261` **> US$500 M**. CARB movió el primer vencimiento de alcances 1 y 2 del
10 de agosto al **10 de noviembre de 2026**; la Oficina de Derecho Administrativo aprobó el
reglamento inicial el **12 de octubre de 2026**, con vigencia el mismo día. **Ese vencimiento ya
pasó** (hoy es 2026-12-03). Alcance 3 **diferido a 2027**. Penalidades: hasta **US$500.000/año**
(SB 253) y **US$50.000/año** (SB 261). CARB declaró que **no hará cumplir SB 261** mientras siga en
pie una medida cautelar de un tribunal federal de apelaciones. ⚠️ **Un rastreador único**
(regbase.com) afirma que el Noveno Circuito resolvió el **2026-11-09** dejando en pie alcances 1 y 2
de SB 253 y considerando probablemente inconstitucionales el alcance 3 y SB 261; **no pude
corroborarlo en una segunda fuente y otra fuente de septiembre decía que no había decisión. No
citar como resuelto.** Un rastreador menciona además avisos de tasas al **2026-12-10** — **a siete
días** y sin confirmar.

**(b) Nivel INSTALACIÓN — y acá el dato va al regulador de tarifas y a la base imponible.**
- **Oregón, POWER Act (HB 3546)**, firmada en 2025: pone las cargas **≥20 MW** en una **clase
  tarifaria propia**, **exige reporte anual de uso de energía** a los operadores, y aplica un
  recargo de **1 centavo/kWh** a los de **≥100 MW**. Una fuente dice que la tarifa de Portland
  General Electric entró en vigor en **junio de 2026**; no lo pude confirmar en fuente primaria.
- **Virginia**, la de mayor actividad: una ley de 2026 (**HB 496 / SB 553**) obliga a las empresas de
  **agua** a reportar los volúmenes que suministran a centros de datos, **vigente desde abril de
  2026**; existe además un reporte **trimestral** de fuentes de energía; **HB 153 / SB 94** exige
  evaluaciones de sitio para instalaciones **≥100 MW** desde el **2026-07-01**; y hay un impuesto al
  consumo eléctrico de centros de datos de **US$0,011/kWh** desde **julio de 2026**. El gobernador
  **vetó HB 1601**, que habría exigido evaluaciones de sitio para instalaciones de alto consumo.

**La cifra que mejor describe el clima regulatorio de NA, y es medida:** Quorum contabilizó **486
medidas** sobre centros de datos en 2025–2026 y **sólo 42 se convirtieron en ley** — **8,6 %**. Es
decir: altísima actividad legislativa, baja conversión. **Vender «cumplimiento NA» como una cosa
única es un error de producto**; lo que hay son ~42 regímenes con umbrales distintos (20 MW, 100 MW,
US$500 M, US$1.000 M) y destinatarios distintos.

**Hueco de oferta, BUSCADO y vacío:** no existe herramienta abierta que genere la salida con formato
CARB. Lo más cercano que devolvió la búsqueda son demos de calculadoras de alcance 1 (combustión
estacionaria) en un *topic* de GitHub, que no son un reporte CARB. Y la **plantilla propia de CARB
para alcances 1 y 2 es VOLUNTARIA en el ciclo 2026** y desglosa por fuente de emisión
(electricidad, combustibles, refrigerantes) — o sea que el **esquema de destino existe y es
estable**, que es la condición que vuelve automatizable un artefacto. **Es el hueco más monetizable
de la región.**

#### Pase 22 (2026-12-04) — reparabilidad: **la región con MÁS derecho vigente de las cuatro, y la única donde el emparejamiento de piezas ya está prohibido**

Rompe el patrón habitual de esta KB: aquí Norteamérica no va por detrás de EMEA, va **por delante en obligación ejecutable**, y lo hace estado por estado.

| Jurisdicción | Norma | En vigor | Lo que fija |
|---|---|---|---|
| Washington | HB 1483 | **1-ene-2026** | Prohíbe el emparejamiento de piezas **y** los avisos engañosos sobre piezas de terceros **que no se pueden descartar** |
| Colorado | ley de reparación | **1-ene-2026** | Electrónica de consumo |
| Connecticut | ley de reparación | **1-jul-2026** | Electrónica de consumo |
| Texas | HB 2963 | **1-sep-2026** | Equipo electrónico digital. **Excluye los grandes electrodomésticos con electrónica embebida**. Primer estado de mayoría republicana en aprobarla |
| Oregón | SB 1596 | 1-ene-2025 | **Primera prohibición de emparejamiento de piezas de EE.UU.**; aplica a dispositivos fabricados desde 1-ene-2025, con aplicación escalonada **hasta 2027** |
| California | SB 244 | vigente | Exige mantener materiales de reparación disponibles **7 años** (Oregón no fija plazo) |

**Federal: no hay.** El *Fair Repair Act* (HR 7404 / S 3821) se reintrodujo en **feb-2026** y no se encontró evidencia de aprobación.

⚠️ **CIFRA CON RANGO Y ALCANCE NOMBRADO, porque las fuentes no coinciden:** el número de estados con alguna ley de reparación se reporta como **8, 9, 13 o 23** según el agregador, porque unos cuentan sólo electrónica de consumo y otros incluyen sillas de ruedas, maquinaria agrícola y vehículos. **Nunca presentar una sola cifra**; si el cliente necesita dimensión, se cuenta SU universo: estados donde vende × categorías de producto × fecha de entrada en vigor.

**Dónde está el trabajo, y es REMEDIACIÓN DE PRODUCTO, no informe.** La prohibición del emparejamiento de piezas no se cumple con un documento: obliga a cambiar el **firmware** para que una pieza legítima de tercero funcione y para que ningún aviso no descartable la señale. Es la única obligación del plano entero que aterriza **dentro del dispositivo**. Y es exactamente lo que `dspl1236/VAG-CP-Docs` (34★) documenta del lado de automoción.

**Oportunidad, dicha con su límite:** el conmutador por estado (seis fechas distintas entre ene-2025 y sep-2026, con exclusiones propias en Texas y plazo de 7 años sólo en California) es un problema de reglas por jurisdicción con fechas, que es la forma que esta KB ya sabe vender. Lo que **no** hay es ninguna plataforma abierta que lo modele: medido, `repairability` y `spare part` dan **0** sobre `odoo/odoo`.

#### Añadido 2026-12-04 (pase 23) — garantía de edad: **el único régimen que obliga a la TIENDA y al SO, seis fechas, y la silla del obligado vacía**

**Lo que distingue a NA de las otras tres regiones: acá el obligado no es el sitio web, es la TIENDA DE
APLICACIONES y el SISTEMA OPERATIVO**, que deben establecer la edad y **propagar la señal al
desarrollador**. Es un deber que corre **entre dos partes comerciales**, y por eso —exactamente como
formularon enterprise 36 y travel 39— **nadie del lado obligado publicó nada.**

**Estado por jurisdicción (fuentes secundarias; las fechas se contrastan contra el texto legal antes de
usarse en una propuesta):**

| Jurisdicción | Norma | Estado medido |
|---|---|---|
| **Texas** | **SB 2420** | **El único en ejecución.** Bloqueado en dic-2025; el Quinto Circuito levantó la suspensión en may-2026; **el 2026-07-06 la Corte Suprema se negó a impedir su aplicación** por vía de urgencia, **sin resolver el fondo de la Primera Enmienda** (apelación pendiente). Apple comunicó que las cuentas nuevas en Texas quedan sujetas desde el **2026-06-04**. |
| **Utah** | **SB 142**, modificada por **HB 498** | **Cambió de naturaleza: se eliminó la ejecución por el fiscal general y quedó SÓLO la acción privada** del menor o su tutor. Deberes de los desarrolladores **aplazados al 2027-05-06**. La CCIA retiró su impugnación tras la reforma. |
| **California / Alabama** | ley de señal de edad a nivel de SO (CA) y de tienda (AL) | **2027-01-01** |
| **Luisiana** | ley de tienda de aplicaciones | **2027-07-01** |

**LA LECTURA COMERCIAL, Y ES DISTINTA DE LA DE LAS OTRAS REGIONES: acá el porton no es técnico ni de
certificación, es LITIGIOSO Y ESCALONADO.** Dos regímenes de ejecución exigen **dos artefactos de
evidencia distintos**: frente a un fiscal general se documenta **conformidad**; frente a una **acción
privada** se documenta **diligencia defendible ante un jurado**. **Utah es hoy el único de acción
privada pura y es el que cambia el entregable** (receta P80).

⚠️ **TRAMPA DE DATOS CONFIRMADA:** varios agregadores siguen publicando el **2026-05-06** de Utah y el
**2026-07-01** de Luisiana, **anteriores a las reformas de 2026**. **No se cita una fecha de un
agregador en una propuesta.**

**Oferta del lado obligado: CERO.** No hay repo abierto que implemente la propagación de señal de edad
tienda→desarrollador. **Es la mejor silla vacía del plano en esta región.**

#### Añadido 2026-12-05 (pase 24) — decisión de empleo automatizada: **la región con MÁS deber vigente del plano, la única que obliga a PUBLICAR el número, y el número no tiene implementación abierta**

**Es la región fuerte de este plano, y por una razón estructural: aquí el obligado no es un
parlamento que debe legislar, es un EMPLEADOR que debe calcular y publicar.** Tres regímenes
vigentes y acumulativos, todos **fuente secundaria con fuente nombrada** (ver el grado de fuente al
inicio del archivo):

| Jurisdicción | Instrumento | Estado | Qué obliga exactamente |
|---|---|---|---|
| **Nueva York (ciudad)** | **Local Law 144** (AEDT), Admin. Code §20-870 a 20-874 + reglas 5-300 | Vigente desde jul-2023 | **Auditoría de sesgo INDEPENDIENTE y ANUAL** de toda herramienta automatizada de decisión de empleo, **PUBLICACIÓN** de tasas de selección e *impact ratios* por categoría, y aviso a candidatos |
| **Illinois** | **HB 3773** (enmienda al *Human Rights Act*) | **En vigor 2026-01-01** | Usar IA con **efecto discriminatorio** en decisiones de empleo es una violación; aviso a candidatos y empleados; **prohíbe usar el código postal como sustituto de una categoría protegida** |
| **California** | Reglamentos **FEHA** sobre sistemas automatizados de decisión | **Vigentes desde 2025-10-01** | Extienden FEHA directamente a los *automated-decision systems*; ★ **las pruebas antisesgo cuentan COMO PRUEBA en la defensa del empleador** |

**Y la CPPA** tiene sus reglas de **ADMT** en escalonamiento, con cumplimiento pleno citado para
**2027-01-01** para quien ya use ADMT. **Colorado NO cuenta como fecha**: las fuentes se contradicen
(ley de reemplazo SB 26-189 citada para 2027-01-01 por unas, *enforcement* suspendido pendiente del
litigio *xAI v. Weiser* por otras). **No se cita como obligación vigente.**

##### ★★★ El dato que convierte esto en proyecto: **el propio Estado auditó al regulador y lo encontró inefectivo**

La **auditoría del Contralor del Estado de Nueva York de diciembre de 2025** sobre cómo el **DCWP**
hace cumplir la Local Law 144 (período jul-2023 a jun-2025) concluyó que la ejecución es
**«inefectiva»**, por manejo de denuncias y revisiones de cumplimiento inexactas. **El número que lo
resume: el DCWP revisó 32 empresas y detectó UN caso de incumplimiento; los auditores encontraron al
menos 17 posibles incumplimientos en el mismo universo.** La auditoría **no reporta sanciones
emitidas en el período**. Multas estatutarias: **hasta 500 USD** la primera violación y cada
violación adicional del mismo día, **500 a 1.500 USD** las siguientes (una fuente de despacho cita
en cambio «hasta 1.500 por violación por día» — **las fuentes difieren en cómo se acumulan**).

> ⇒ **17 contra 1. La brecha de cumplimiento de este plano NO es una inferencia: la midió el órgano
> de control del propio Estado, y la midió contra el regulador.** Es exactamente la misma forma que
> el pase 23 encontró en Australia (Reuters abrió 50 cuentas, sólo Kick pidió prueba) y en Brasil
> (CGI.br: 21 de 25 servicios no verificaban edad). **Tercera vez que la medición de un tercero
> prueba que un deber vigente se incumple a escala.** Y una fuente indica que el DCWP **aceptó
> implementar la mayoría de las recomendaciones en enero de 2026**, lo que apunta a ejecución más
> estricta — **pronóstico de despachos, no declaración oficial del DCWP: no se cita como hecho.**

**Suministro abierto para cumplir, censado hoy:** `four-fifths rule` **18 repos / 0 con ≥10★**;
`adverse impact ratio` **3 / 0**; `automated employment decision` **55 / 1**; `EEOC compliance`
**16 / 0**. **El único artefacto específico es `tobiascanavesi/aedt-audit` (Apache-2.0, 11.358 B
`cfc7749b96f6`) con TRES estrellas**, y `GeunwooH/complylens` (MIT) con **cero**. ★ **La región que
inventó el *impact ratio* en 1978 y lo volvió publicable en 2023 no tiene una implementación abierta
mantenida de un cociente de dos proporciones.**

**Oportunidad, en orden de concreción:**
1. **El expediente de *impact ratio* reproducible (Receta 29).** El comprador no es el que quiere
   cumplir: **es el que quiere saber qué va a decir el auditor independiente antes de que lo diga.**
   Illinois y California ya hacen que el resultado sea prueba o incumplimiento, **y Nueva York lo
   hace público.**
2. **La defensa probatoria de California**, que es la venta más limpia del plano: **el reglamento
   dice que las pruebas antisesgo cuentan como prueba.** Eso convierte un gasto de cumplimiento en
   un activo de litigio, y se cotiza distinto.
3. **El registro de trazabilidad (Receta 31)** — candidato × versión de modelo × decisión. **Es lo
   que las tres jurisdicciones obligan a poder reconstruir y ninguna plataforma guarda.**
4. ⚠️ **Lo que NO se vende acá: la auditoría independiente.** La LL144 exige independencia; **quien
   construye la herramienta no firma el dictamen sobre su propia salida.** Decirlo en la propuesta.


#### Añadido 2026-12-05 (pase 25) — North America · procedencia del contenido: **la región pide lo que Europa no —la VERSIÓN del sistema— y su propio acantilado es el 2027-01-01**

**California es el régimen más exigente del plano en un punto concreto, y es un punto de ingeniería,
no de política:** la **divulgación LATENTE** debe ir incrustada en imagen, vídeo y audio e **identificar
el contenido, nombrar el sistema Y SU VERSIÓN, y dar la fecha de creación o alteración**, *en la medida
en que sea técnicamente viable*. **«Versión del sistema» no es marcado: es TRAZABILIDAD**, y es
exactamente el dato que el pase 24 midió que **ninguna plataforma guarda** (Receta 31). ⇒ **Quien
construyó la traza candidato × versión de modelo × decisión del pase 24 ya tiene media Receta 35.**

**El calendario, que es el argumento de urgencia y está a semanas:**

| Fecha | Quién entra | Fuente |
|---|---|---|
| 2024-09 | SB 942 firmado, con arranque previsto el 2026-01-01 | secundaria |
| **2026-08-02** | **Deberes del PROVEEDOR operativos** (AB 853 movió la fecha desde enero) | secundaria, consistente en 4 fuentes |
| 🔴 **2027-01-01** | **Plataformas de ALOJAMIENTO** — **a 27 días** | secundaria |
| 2028-01-01 | Fabricantes de **dispositivos de captura** | secundaria |

**Lo que NO existe:** ⚠️ **no hay regla federal de etiquetado.** El patrón que esta KB ya tiene medido
—los Estados como arquitectos primarios y la postura federal orientada a habilitar y no a restringir—
se repite aquí sin excepción. **Canadá: NO MEDIDO en este plano; ninguna fuente de las consultadas lo cubre.**

⚠️ **CONFLICTO DE FUENTES REGISTRADO Y NO RESUELTO, y decide el ÁMBITO:** varias fuentes secundarias
describen un **SB 1000 (2026)** que habría **eliminado el umbral del millón de usuarios**, suprimido la
divulgación visible opcional y renombrado la herramienta de detección «herramienta de verificación de
divulgación», con efecto **2026-09-30**. **Otras mantienen el umbral.** **El umbral decide si el cliente
está dentro o fuera. No se cotiza ámbito sobre esto.**

**Suministro de la región:** la única pieza medida que cubre **a la vez** el SB 942 y el Art. 50 europeo
es [`gsengai/gsengai`](https://github.com/gsengai/gsengai) (Apache-2.0, **0★**). Del lado del substrato,
**la arquitectura de referencia en nube es** [`aws-solutions-library-samples/guidance-for-media-provenance-with-c2pa-on-aws`](https://github.com/aws-solutions-library-samples/guidance-for-media-provenance-with-c2pa-on-aws)
(**MIT-0**, 18★) y **la implementación de referencia del estándar es de Adobe** (`contentauth/*`, MIT OR
Apache-2.0). ★ **La región que escribió el estándar y la mitad del software tiene la capa del deber en
cero estrellas.**

**Oportunidad, en orden de concreción:**
1. **El acantilado del 2027-01-01.** Toda plataforma que aloje contenido de terceros entra en 27 días
   **y la herramienta no existe**. Es la venta con fecha más corta de este pase.
2. **La divulgación latente con versión de modelo**, vendida junto a la traza del pase 24.
3. **La herramienta de verificación de divulgación** que la propia ley nombra: `provcheck` + `c2pa-check`
   como base, y el entregable es el informe, no la librería.
4. ⚠️ **Lo que NO se vende acá: inviolabilidad.** Hay **36.393★** de borradores de marca disponibles.
   **Prometer que la marca no se puede quitar es prometer algo falso, y está en GitHub la prueba.**


#### Añadido 2026-12-06 (pase 26) — North America · patrón oscuro: **la región tiene el deber más antiguo y es la ÚNICA de las cuatro cuya regla enumerada fue ANULADA POR UN TRIBUNAL**

**El hecho que ordena la región.** La *Negative Option Rule* de la FTC —«click-to-cancel»— **fue
vacada en su totalidad por el Tribunal de Apelaciones del Octavo Circuito el 2025-07-08**, no por su
fondo sino por **procedimiento**: la FTC omitió el análisis regulatorio preliminar exigido antes de
que una regla así pueda entrar en vigor. El 16 CFR 425 se **recodificó a su redacción anterior con
efecto 2026-02-12** (**91 FR 6507**). La FTC **reinició** el procedimiento en **marzo de 2026** con un
aviso previo de proyecto de reglamentación; **el plazo de comentarios cerró el 2026-04-13 y desde
entonces no se ha publicado propuesta.** *(Todo de fuentes secundarias nombradas; Federal Register no
leído — hueco 1.)*

**Qué sigue vigente, que es lo que importa para licitar:** la **Sección 5 de la FTC Act** (prácticas
desleales o engañosas), **ROSCA**, y las **leyes estatales de cancelación**. El reglamento de
privacidad de **California está vigente desde el 2026-01-01**, y **Colorado y Connecticut** se señalan
como jurisdicciones con enforcement creciente. La FTC ha seguido actuando contra flujos de
cancelación diseñados para fallar.

⇒ ★★★ **LA ASIMETRÍA DE LA REGIÓN, Y ES ÚNICA EN EL MUNDO: hay obligación y no hay lista.** Las otras
tres regiones o tienen un enum vigente (APAC: 13+6), o uno propuesto (EMEA: 10), o nada en ninguno de
los dos sentidos (LATAM). **North America es la única con deber maduro y enumeración cero.**

🔴 **CONSECUENCIA DE PRODUCTO, Y ES LA RAZÓN POR LA QUE AQUÍ NO SE VENDE UN VALIDADOR:** no se puede
escribir un chequeador contra una lista inexistente. **El entregable de esta región es un EXPEDIENTE
DEFENDIBLE** —pasos de alta contra pasos de baja, sellos de tiempo, respeto de la señal Global Privacy
Control— **no una puntuación de conformidad.** Receta 40.

⚠️ **Y la trampa de este mercado para un equipo que llega de Europa: el software que la región vende
para flujos de cancelación (Chargebee, Recurly, Churnkey, Paddle) se comercializa como *retention
flow*, es decir OPTIMIZADO PARA EVITAR LA BAJA. Integrarlo sin revisar su configuración por defecto
es integrar el riesgo.**

⚠️ **Canadá: NO MEDIDO en este plano. Es deuda de TRES pases consecutivos (24, 25, 26) y lo digo en
vez de disimularlo.** ⚠️ **No verificado: una multa de 632.500 USD a Honda, fuente única secundaria.**

#### Añadido 2026-12-06 (pase 27) — North America · interoperabilidad de mensajería: **la región NO tiene el deber y desplegó el estándar a escala planetaria, mientras EMEA tiene el deber y tiene 1★**

**El deber.** 🔴 **No se encontró ninguna ley federal vigente de interoperabilidad de mensajería.** Lo
que hay es **presión antimonopolio**: Apple ha estado bajo escrutinio del DOJ en parte por sus
prácticas de mensajería, y de ahí salió el acuerdo de interoperar iMessage con Google Messages para
**RCS cifrado**. ⚠️ **No se verificó ninguna propuesta legislativa concreta en vigor; el ACCESS Act
no apareció en los resultados y no se afirma nada sobre su estado.**

**El resultado, y es el hallazgo regional.** El mismo estándar criptográfico que el deber europeo
necesita —**MLS, RFC 9420**— se desplegó aquí **por acuerdo privado**, entre las dos plataformas
móviles, sin regla enumerada.

⚠️ ***!!!* **CONFLICTO DE FUENTES REGISTRADO Y NO PROMEDIADO, y es el parámetro que decide si esta
inversión es real:** una fuente afirma que desde **iOS 26.5 (2026-05-11)** el RCS entre iPhone y
Android va cifrado de extremo a extremo **con MLS**; otra sostiene que el RCS multiplataforma **sigue
sin E2EE completo y que la interfaz no lo indica**. 🔴 **No se cita ninguna de las dos como hecho.
Resolver en la fuente primaria de la GSMA y de Apple antes de usarlo con un cliente.** !!!***

⇒ **Tercera medición consecutiva de «deber sin regla» en North America (pases 25, 26 y 27) y la
PRIMERA en que el resultado sin regla es MAYOR que el resultado con regla.** Si el conflicto se
resuelve a favor de la primera fuente, la conclusión para el diseño regulatorio es incómoda: **el
acuerdo privado bajo presión antimonopolio llevó el estándar abierto a mil millones de dispositivos,
y el mandato enumerado de EMEA produjo un socio de chat corporativo.**

**La forma de la oportunidad aquí.** No es cumplimiento: es **ingeniería de interoperabilidad sin
mandato**. El cliente norteamericano no compra un informe de conformidad, compra **que su producto
hable MLS y Matrix**. ✅ **Y toda la capa que necesita es permisiva: `openmls` (MIT),
`matrix-rust-sdk` (Apache-2.0), `cisco/mlspp` (BSD-2-Clause).**

⚠️ **Canadá: NO MEDIDO en este plano. Es deuda de CUATRO pases consecutivos (24, 25, 26, 27) y se
dice en vez de disimularlo.**


#### Añadido 2026-12-06 (pase 28) — North America · deber de supresión del corredor de datos: **la única región del mundo con una plataforma CENTRAL del Estado, y el lado del obligado está sin construir**

**El deber.** California es, por lo que esta KB pudo medir, **la única jurisdicción del mundo con una plataforma centralizada de supresión**: **DROP** (*Delete Request and Opt-out Platform*), creada por la ley **DELETE** (SB 362). El consumidor presenta **una sola solicitud al Estado** y **todos los corredores registrados** deben recogerla. Eso invierte la carga respecto de cualquier otro régimen: no hay que escribir a 1.000 empresas.

**Los números que sí son sólidos, y son de ejecución, no de mercado.** **200 USD por solicitud y por día** de incumplimiento, aplicables **esté o no registrado** el corredor. **Cadencia de acceso de 45 días** y **plazo de procesamiento de 45 días**. **Cuatro estados con registro obligatorio**: California, Vermont, Texas y Oregon, con topes distintos (Vermont **50 USD/día con tope de 10.000 USD/año**; Texas **al menos 100 USD/día**, tope **10.000 USD** por corredor en 12 meses; Oregon hasta **500 USD por infracción** o por día, tope **10.000 USD** por año natural). **Connecticut entraría en 2027** y **Nueva Jersey** promulgó en 2026 con su sección de registro **inoperativa hasta marzo de 2027**.

**Y el otro régimen de la región, que es de naturaleza distinta y conviene no mezclar:** la **Daniel's Law** de Nueva Jersey protege domicilios y teléfonos de personal del sistema de justicia. Es **litigio**, no registro: el Tribunal Supremo del estado está revisando *Atlas Data Privacy Corp. v. We Inform, LLC* (A-8-25), con la discusión centrada en **responsabilidad objetiva contra negligencia**, y en el fuero federal **Atlas litiga como cesionaria de más de 19.000 personas protegidas**, además de pedir consolidación de **111 casos**. ⚠️ **Dato que importa a cualquier proyecto: hay objetores sosteniendo que muchos demandados NO son corredores de datos** — es decir, **la propia definición de «corredor» está en disputa judicial**.

**La oportunidad, y es la más concreta del plano.** 🔴 **El lado del CONSUMIDOR está saturado y el lado del OBLIGADO está vacío.** El tier de consumo tiene **7.048★**, **4.752★** y **912★** y recibió empujes **hoy y ayer**; el lado del corredor —descargar la lista, **normalizar y hashear byte-exacto**, casar contra los almacenes, **reportar estado por ítem** y sostener las dos ventanas de 45 días— **no existe como producto abierto**, salvo el núcleo aislado de [`mlaass/drop-hash`](https://github.com/mlaass/drop-hash) (**MIT, 0★, un día de vida**). ✅ **Y toda la capa que hace falta alrededor es permisiva:** `ethyca/fides` (Apache-2.0), `datahub-project/datahub` (Apache-2.0), `apache/atlas` (Apache-2.0).

⚠️ **Canadá: NO MEDIDO en este plano. Es deuda de CINCO pases consecutivos (24, 25, 26, 27, 28) y se dice en vez de disimularlo.** ⚠️ **Y no pude confirmar contra fuente primaria ninguna de las multas que circulan (42.000 / 34.400 / 56.600 USD) ni la fecha operativa exacta, porque `privacy.ca.gov` está fuera de los dominios de red permitidos a esta sesión.**
#### Añadido 2026-12-07 (pase 29) — North America · cadena de actores del CRA: **la región NO tiene régimen de producto, regula al OPERADOR en vez de al que EMBARCA — y la deuda de Canadá, de CINCO pases, queda SALDADA aquí**

**El hecho estructural, y es una inversión limpia respecto de EMEA:** Estados Unidos **no tiene un CRA**. No hay marcado, no hay evaluación de conformidad, no hay cadena fabricante/importador/distribuidor para software. Lo que hay es política habilitadora federal (el *AI Action Plan* de julio de 2025 como documento ancla, y una orden ejecutiva posterior que crea un *AI Litigation Task Force* para **impugnar leyes estatales** incompatibles con la política federal) y **legislatura estatal como arquitecto principal**. ⇒ **Para este plano concreto, North America es un mercado SIN DEBER PROPIO.**

★★★ **CANADÁ, LA DEUDA DE CINCO PASES (24, 25, 26, 27, 28), TOMADA Y CERRADA — Y EL RESULTADO ES ESTRUCTURAL, NO UN RELLENO.** El **Bill C-8** recibió **sanción real el 2026-06-15** (⚠️ una fuente dice **06-16**: conflicto registrado, **no promediado**) y es **Statutes of Canada 2026, c. 9**. Crea la **Critical Cyber Systems Protection Act (CCSPA)**, con seis servicios vitales (telecomunicaciones, oleoductos y líneas eléctricas interprovinciales, energía nuclear, transporte de jurisdicción federal, banca, y compensación y liquidación), programa de ciberseguridad que **debe cubrir la cadena de suministro y productos de terceros**, notificación en **plazos que no pueden exceder 72 h**, y sanciones administrativas de hasta **15 M CAD** (organización) y **1 M CAD** (individuo) — *cifras secundarias*.

⚠️ **PERO LA CCSPA ESTÁ PROMULGADA Y NO EN VIGOR**: entra por órdenes y reglamentos, y una fuente reporta que **el Anexo 2 —la lista de clases de operadores designados— estaba EN BLANCO a junio de 2026.** ⇒ 🔴 **LA LEY EXISTE Y LA LISTA DE A QUIÉN SE APLICA ESTÁ VACÍA.**

★★★ **Y LA CONCLUSIÓN QUE SALDA LA DEUDA: CANADÁ NO TIENE CONTRAPARTIDA DEL CRA, Y NO ES UN RETRASO — ES OTRO EJE.** C-8 regula **a quien OPERA** sistemas críticos; el CRA regula **a quien PONE EN EL MERCADO** un producto. **No se solapan: un estudio que entrega software a un cliente canadiense no adquiere deberes de producto, y el deber aterriza en el cliente-operador.** Es la inversa exacta de EMEA, donde el deber aterriza en quien embarca. ⛔ **ÍTEM CERRADO: la deuda de Canadá NO se renueva.**

🔴 **Y EL DATO QUE HACE VENDIBLE LA REGIÓN A PESAR DE NO TENER DEBER:** el CRA **sigue al mercado, no al domicilio**. Un fabricante norteamericano que pone producto con elementos digitales en la UE **es el fabricante del CRA**, con marcado CE y expediente, aunque en su país nada se lo pida. ⇒ **El comprador de este plano en North America no es un responsable de cumplimiento local: es un responsable de EXPORTACIÓN.**

#### Añadido 2026-12-08 (pase 30) — North America · requisitos esenciales del contrato inteligente: **la región hizo el movimiento legislativo INVERSO al europeo — legisló que el contrato inteligente NO ES INVÁLIDO, no que deba cumplir requisitos**

**El dato que ordena la región en este plano:** North America **no tiene** requisitos esenciales, **no tiene** declaración de conformidad y **no tiene** normas armonizadas para contratos inteligentes. Lo que tiene es lo contrario: **estatutos de habilitación**.

- **Arizona** — **A.R.S. § 44-7061** (enmienda de **2017** a su ley de transacciones electrónicas): un contrato **no es inválido** por el solo hecho de incluir un término de contrato inteligente. ⚠️ **Elimina una objeción —la presencia de código— y NO convierte el código en contrato.**
- **Tennessee** — **SB 1662** (**2018**): «*No contract relating to a transaction shall be denied legal effect, validity, or enforceability solely because that contract is executed through a smart contract*».
- **Wyoming** — el **DAO Supplement** (**2021**) da personalidad jurídica a las DAO y hace vinculante la gobernanza por contrato inteligente frente a sus miembros. ⚠️ **Se describe mejor como estatuto de ENTIDAD que como estatuto de exigibilidad general.**
- **Base transversal** — **UETA** (Uniform Law Commission, 1999), adoptada en forma sustancialmente similar en **todos los estados salvo Nueva York**; **ESIGN** como ley federal por defecto en comercio interestatal.

🔴 **Y el límite que las fuentes subrayan:** los estatutos **no resuelven el fondo**. Las defensas ordinarias —falta de acuerdo, fraude, error— **siguen disponibles**, y el que un acuerdo sea un contrato inteligente **no le da fuerza legal automática**.

**La oportunidad que se desprende, y es de otro oficio que la europea:** en EMEA el entregable es un **expediente de conformidad**; aquí es una **opinión de exigibilidad y de asignación de riesgo**. ⇒ ***!!! **NO INTENTES VENDER AQUÍ EL ENTREGABLE EUROPEO: NO HAY DOCUMENTO QUE UN REGULADOR EXIJA, ASÍ QUE NO HAY COMPRADOR OBLIGADO.** Lo que sí hay es un comprador **voluntario**: el que firma software contra una contraparte europea. **Y ahí la noticia es portante: la obligación del art. 36 recae en el VENDEDOR de la aplicación, no en el titular de los datos ⇒ una casa estadounidense que entrega una aplicación con contratos inteligentes a un cliente europeo PUEDE SER EL OBLIGADO sin ser europea.*** !!!***

⚠️ **Hueco declarado:** las fuentes no aportaron novedades de **2026**; lo publicado es de 2025 o anterior. **Canadá NO medido en este plano.** Y no se midió si algún estado ha legislado requisitos (en vez de habilitación) desde 2025.


#### Añadido 2026-12-08 (pase 31) — North America · plano del resumen del contenido de entrenamiento: **el deber está EN VIGOR y a la vez IMPUGNADO POR DOS VÍAS — y la cautelar fue DENEGADA, así que es exigible hoy**

**El deber.** **California AB 2013** («Generative Artificial Intelligence: Training Data Transparency»), **en vigor desde el 2026-01-01**. El desarrollador de un sistema de IA generativa puesto a disposición de residentes de California, lanzado a partir del **2022-01-01**, debe **publicar en su web** documentación de los datos de entrenamiento: **12 items estatutarios**. Lo ejecuta el **Fiscal General** de California. ⚠️ **No incorpora excepción de secreto comercial** — y eso es, literalmente, el argumento que la industria usa en Japón para oponerse a un deber equivalente.

🔴🔴 **IMPUGNADO POR DOS VÍAS SIMULTÁNEAS, Y NINGUNA LO HA SUSPENDIDO:**

| Vía | Qué es | Estado medido |
|---|---|---|
| **Privada** | `xAI LLC v. Bonta` (N.D. Cal.): AB 2013 como ***taking*** inconstitucional y ***compelled speech*** | **Medida cautelar DENEGADA el 2026-03-04**; en apelación |
| **Federal ejecutiva** | **EO 14365** (firmada **2025-12-11**) + ***AI Litigation Task Force*** del DOJ (constituido **2026-01-09**), con el único cometido de impugnar leyes estatales de IA inconsistentes con la política federal | **La EO NO declara por sí misma preemptada ninguna ley estatal.** Fuentes de noviembre de 2026 no encuentran demanda autónoma del grupo contra California; sí intervención en el caso de xAI |

***!!! **LA DENEGACIÓN DE LA CAUTELAR ES EL HECHO OPERATIVO DE LA REGIÓN: el deber es EXIGIBLE HOY. Un cliente que «espere a ver cómo acaba» incumple mientras espera.*** !!!*** 📌 **Y la consecuencia de producto: el anexo de los seis items propios de California se vende como MÓDULO DESACTIVABLE y versionado aparte del europeo. Si una sentencia lo tumba, el cliente apaga seis campos; no rehace el manifiesto.**

**El resto de la región.** **EEUU no tiene ley federal de IA**, así que los estados son el regulador real — la propia EO 14365 nombra la **Colorado AI Act**, y **California SB 53** (modelos frontera) es la otra ley de transparencia del estado. **Canadá no ha promulgado un estatuto comparable al AI Act**; su estrategia nacional sigue pendiente de actualización. **Adopción, para dimensionar al comprador:** el índice de Ramp sitúa la adopción pagada de IA en empresas estadounidenses en **43,8 % (sept. 2025)** desde **5,2 % (enero 2023)**, con tecnología, finanzas y manufactura en cabeza; y una encuesta de Dentons describe gobernanza aplicada de forma **selectiva**, con pocas organizaciones con un sistema de gestión de IA **auditable**. ⇒ **El hueco de la región no es adopción: es gobernanza auditable, que es exactamente el entregable de este plano.**

**Oferta abierta propia de la región, medida:** `GoogleCloudPlatform/k8s-aibom` (77★, Apache-2.0), `cisco-ai-defense/aibom` (119★, Apache-2.0), `manifest-cyber/aibom` (48★). 🔴 **Los tres son del tier de INVENTARIO y ninguno menciona el art. 53 ni AB 2013.** **`"AB 2013"` = 0 aciertos en los ocho repos AIBOM censados, incluidos el de Google y el de Cisco** — una ley de su propio estado, a cero en la oferta local.


#### Añadido 2026-12-09 (pase 32) — North America · límite del dato personal: **el único régimen del plano con una LISTA CERRADA, y por eso el único donde el entregable es una CHECKLIST en vez de un argumento**

**El hecho que ordena la región.** HIPAA **§164.514(b)** da **dos rutas** y deja **elegir** al
responsable:

| Ruta | Qué exige | Qué produce el software |
|---|---|---|
| ***Safe Harbor*** (§164.514(b)(2)) | Quitar **18 categorías** de identificadores **y** no tener **conocimiento efectivo** de que lo restante identifica | 🟢 **Una CHECKLIST ejecutable**: lista cerrada ⇒ un reconocedor por categoría |
| ***Expert Determination*** (§164.514(b)(1)) | Que un **experto cualificado** aplique métodos estadísticos y concluya riesgo **«muy pequeño»**, documentando método y análisis | ⚠️ **Un INFORME firmado por una persona** — el software prepara la evidencia, no la conclusión |

⇒ ***!!! **ESTE ES EL CONTRASTE QUE ORDENA LAS CUATRO REGIONES: EEUU TIENE A LA VEZ **UNA REGLA CODIFICABLE Y UN ESTÁNDAR ARGUMENTABLE**, Y DEJA ELEGIR. EUROPA SÓLO TIENE EL ESTÁNDAR, Y ADEMÁS NO ESTÁ EN SU ARTICULADO. ⇒ **EL SUBSTRATO OPEN SOURCE DE ESTE PLANO ESTÁ CONSTRUIDO PARA LA ESPECIFICACIÓN AMERICANA** —motores de reconocedores por categoría de identificador— **Y SUBATIENDE LA EUROPEA**, que pide un juicio relacional. No es casualidad: una lista cerrada se implementa y un estándar no.*** !!!

**Oportunidad, y es la más barata del plano (`Receta 61`).** El trabajo es un **MAPEO** de los
reconocedores de `presidio` (**MIT**, 12.251★) a las 18 categorías, con un test por categoría y el
hueco declarado donde no haya reconocedor. **Evidencia de que el mapeo es hacible:**
`Clinacuity/CliniDeID` **declara implementar HIPAA** — pero es **GPL-3.0** y lleva **más de tres años
sin empuje**, así que se cita como prueba de concepto y **no como dependencia**. Piezas permisivas
reales: `BCHSI/philter-ucsf` (**BSD-3-Clause**, 164★, de-identificación de texto clínico probada en
hospital universitario) y `EdyVision/pii-codex` (**BSD-3-Clause**, 102★, puntuación de severidad).

⚠️ **El límite que hay que decir ANTES de la propuesta:** la segunda condición del *Safe Harbor*
—**ausencia de conocimiento efectivo**— **no es técnica y ningún software la puede certificar**.
Quitar las 18 categorías es **necesario y no suficiente**. Un entregable que presente la checklist
verde como «de-identificado» está mal construido.

🔵 **Contexto de adopción medido por terceros:** la adopción pagada de IA en empresas de EEUU pasó de
**5,2 % (enero 2023) a 43,8 % (septiembre 2025)** según el índice de Ramp citado por el WEF, con
tecnología, finanzas y manufactura al frente. **A nivel federal no hay ley de IA unificada**, y los
legislativos **estatales** son hoy el motor regulatorio, con enfoques divergentes.

⚠️ **NO MEDIDO:** el texto de **§164.514 verbatim** en el eCFR (las 18 categorías y las dos rutas
vienen de la guía de OCR/HHS y de resúmenes secundarios concordantes); el régimen de
**«deidentified» de CCPA/CPRA**, que es **otra** definición en la misma región; y el estándar de
de-identificación de **Canadá** (PIPEDA/Quebec Ley 25).

#### Añadido 2026-12-10 (pase 33) — North America · control de exportación de software criptográfico: **la región que FIJA el denominador de ciudadanía, y la única donde publicar al mundo es más barato que entregar a un colega**

**El régimen.** **15 CFR §734.13(b)**: ceder tecnología o **código fuente** a una persona extranjera
**dentro de EE.UU.** es una exportación, y se considera hecha **al país de su ciudadanía o
residencia permanente MÁS RECIENTE** — **no** al de nacimiento y **no** al de ubicación física. La
nacionalidad **no prohíbe por sí misma** el acceso; lo que se presume es riesgo de desviación con
contactos sustantivos del **Country Group D:5**. **El §734.13 cubre fuente y NO código objeto.**

##### ★★★ LA ASIMETRÍA QUE DECIDE LA ARQUITECTURA: **EL CANAL PÚBLICO ES EL BARATO**

| Acción sobre el MISMO fuente cifrado | Régimen | Trámite |
|---|---|---|
| **Publicarlo al mundo** (repo abierto, sin canon) | **§742.15(b) + §734.7(b)**: queda **NO SUJETO AL EAR** | **Un correo de notificación a BIS** |
| **Dárselo a UNA persona extranjera concreta** | **§734.13(b)**: exportación supuesta al país de su ciudadanía | **Puede exigir LICENCIA** |

⇒ ***!!! **PUBLICAR URBI ET ORBI ES CASI GRATIS; ENTREGAR A UN COLEGA IDENTIFICADO PUEDE NECESITAR
PAPEL. ES LA INVERSA DE LA INTUICIÓN DE CUALQUIER RESPONSABLE DE SEGURIDAD, Y ES LA CLAVE DE POR QUÉ
EL CÓDIGO ABIERTO CRIPTOGRÁFICO EXISTE EN EE.UU.*** !!! 🔴 **Pero la ruta pública tiene dos
condiciones que el *boilerplate* omite: sin canon, y la notificación hecha. Y BIS añade que un
artículo NO es públicamente disponible por el mero hecho de incorporar o llamar a código abierto.**

⚠️ **Las dos excepciones que la frase replicada confunde** (ver `agents/trending.md` y
`repos/foundations.md`): **TSU §740.13(e)** es para fuente **públicamente disponible y gratuito** y
exige **notificación**; **ENC §740.17** es para fuente **propietario** y exige **solicitud de
revisión con copia del fuente**. **La nota más copiada del código abierto nombra ENC y cita 740.13.**

🔵 **Contexto regulatorio de IA de la región, por si entra en la misma conversación:** la regulación
federal no es uniforme y **las legislaturas estatales son el arquitecto principal**; el *America's AI
Action Plan* (julio de 2025) es la pieza federal de referencia. Un sondeo de Dentons a responsables
norteamericanos encuentra que **pocas organizaciones han implantado un sistema de gestión de IA
integrado y auditable**, con huecos en uso de datos de terceros, asignación de responsabilidad y
titularidad de la propiedad intelectual. **Procedencia: consultoría y bufete, `secondary`.**

##### Oportunidades — control de exportación de software criptográfico · North America

1. 🟢 **El expediente de clasificación como entregable, con el *benchmark* delante.**
   `IAPS-AI/commoditybench` (**MIT**) mide exactitud de LLM asignando ECCN con puntuación graduada y
   **34 preguntas verificadas por humanos**. ⇒ **se puede DEMOSTRAR la tasa de acierto antes de
   vender la automatización, y se puede CONTRIBUIR preguntas** (las categorías **0/4/6/8 están
   vacías**, declarado por el propio repo). **Es la entrada más barata y más defendible del plano.**
2. 🟢 **Auditoría de la nota de exportación en el catálogo del cliente.** Trabajo acotado, barato y
   con hallazgo garantizado: buscar la frase `License Exception ENC Technology Software Unrestricted`
   en los repos del cliente y confrontar cada acierto con **(i)** ¿obtuvo ESTA entidad la
   clasificación?, **(ii)** ¿la ruta correcta es §742.15(b) o §740.13(e)?, **(iii)** ¿se envió la
   notificación? 🔴 **Hay un precedente de retirada: `spark-connect-gateway` (SPARK-61599) la quitó
   en 2025 por no haber pasado el proceso.**
3. 🟢 **La capa que nadie une, y las tres piezas son permisivas.** `anchore/syft` (**Apache-2.0**,
   10.041★) sabe **qué** contiene el artefacto; `cdxgen/cdxgen` (**Apache-2.0**) igual; falta
   **ECCN + destino + forma (fuente/objeto)**. **`ECCN` en `odoo/odoo` y en `frappe/erpnext` = 0, con
   control positivo de 6.480 en el mismo repo.**
4. ⚠️ **Lo que NO hay que vender:** veredictos derivados de proxies. `apifyforge/export-control-screening-mcp`
   deriva la clasificación dual-use de la **base de patentes de la USPTO** y emite `DENIED` con
   puntuación compuesta. **Una patente no es una clasificación.**
#### Añadido 2026-12-10 (pase 34) — North America · soberanía digital del puesto de trabajo y de la nube: **la única región donde la soberanía se compra sin que ninguna ley la exija — y el producto por defecto de la capa agéntica NO ES OPEN SOURCE**

**El plano del pase 34.** La pila que un cliente despliega cuando decide que su puesto de trabajo y
su nube no pueden depender de una jurisdicción ajena: suite de colaboración, identidad, sustrato de
nube, y **la capa agéntica encima**. La pregunta única: *¿qué parte de esto puedo entregar yo, con
qué licencia, y qué parte tiene que construirse?*

##### El parámetro regional: aquí no hay deber, hay exposición

🔵 **Ninguna de las cifras de este bloque es medible desde este entorno** (ver nota de método: sólo
resuelven hosts de GitHub). Son de terceros, vía búsqueda, y las marco como tales.

| Dato | Valor | Dueño | Reserva |
|---|---|---|---|
| Gasto mundial en nube soberana 2026 | **80.000 M USD**, **+35,6 %** | Gartner | 🔵 Pronóstico de analista |
| **North America, 2026** | **≈ 16.000 M USD** | Gartner | 🔵 Segunda del mundo… |
| China, 2026 | **≈ 47.000 M USD** | Gartner | 🔵 …y casi **3×** NA. El líder del plano está en APAC |
| *Geopatriation* (sacar cargas de hiperescala por exposición jurisdiccional) | **< 5 % de organizaciones en 2025** | Gartner | 🔵 Base baja: el plano es temprano |
| Directivos que dicen que las reglas de soberanía/repatriación ganaron importancia en 12 meses | **83 %** (n=3.700, 21 países) | Kyndryl | 🔵 Encuesta de proveedor, **no sólo NA** |
| On-premise como entorno principal | **37 %** (n>900) | IDC | 🔵 Encuesta 2025 |

🔴 **Y el hecho regulatorio que ordena la región: NO EXISTE un deber federal de soberanía.** En
ausencia de uniformidad federal, **las legislaturas estatales son las arquitectas** de la regulación
de IA en EE.UU., y el nivel federal empuja la **adopción** (*America's AI Action Plan*, julio 2025),
no la soberanía. ⇒ **En NA la soberanía digital no se vende como cumplimiento. Se vende como gestión
de riesgo jurisdiccional, y el comprador es el CIO, no el oficial de cumplimiento.** Es la inversión
exacta de EMEA, y cambia quién firma.

##### 🥇 El hallazgo de suministro de este plano, y cae encima de NA porque el repo es norteamericano

🟢 **Medido por mí, leyendo el fichero de licencia en crudo** (`raw.githubusercontent.com`, 200):

**`open-webui/open-webui` — 160.755★ — NO ES OPEN SOURCE.** Es la interfaz que todo el mundo pone
delante de un modelo local en un encargo de soberanía, y su fichero de licencia (2.819 B, sha256
`5f1bd74c48bf…`) **no empieza por «MIT» ni por «Apache»: empieza por `Open WebUI License` y contiene
`All rights reserved`.** La API de GitHub la clasifica como **`NOASSERTION`**, es decir, **el booleano
que un pipeline leería no dice «propietaria», dice «no sé»**.

🔴 **Consecuencia operativa, y es la que importa:** el cliente que pide una pila soberana «toda
abierta» y despliega Open WebUI **no la tiene**, y el estudio que la entregue rebrandizada está
fuera de los términos. **El reemplazo abierto de esa pieza concreta es el entregable más corto y más
vendible del plano entero** (ver `compose/patterns.md`, receta del pase 34).

##### Oportunidades — soberanía digital del puesto de trabajo · North America

1. 🟢 **Mapa de exposición jurisdiccional + modelo de costo de salida.** Es el entregable nativo de
   la región porque **no hay deber que mapear**: lo que el CIO no tiene es el número de qué cuesta
   irse. Insumo medible: el censo de licencias de este pase (abajo), que dice qué piezas son
   *entregables* y cuáles no.
2. 🟢 **Sustitución de la capa agéntica no-abierta.** `open-webui` fuera; `suitenumerique/conversations`
   (85★, **MIT**, cliente MCP real) dentro. Es un cambio de pieza, no un proyecto.
3. 🟢 **El adaptador MCP que no existe.** Medido en este pase: la suite soberana de 17.028★ tiene
   **cuatro** servidores MCP comunitarios y **los cuatro tienen 0★**. En NA eso se vende como
   *tooling* propio, no como cumplimiento.
4. ⚠️ **Lo que NO hay que prometer:** que la soberanía reduzca costo. Las fuentes de este pase dicen
   lo contrario — las alternativas locales son descritas como *poco atractivas y disruptivas*, y las
   nubes *air-gapped* con **muchas menos funcionalidades** que sus gemelas públicas. **Vender ahorro
   aquí es vender una inferencia falsa.**
5. ⚠️ **Hueco declarado (`G34-1`):** no quedó medido **ningún requisito federal o estatal
   norteamericano** de soberanía aplicable a software. Busqué el eje y encontré mercado, no deber.
   **No afirmar que FedRAMP/GovCloud cubren este plano: no fue medido en este pase.**

#### Añadido 2026-12-11 (pase 35) — la reserva legible por máquina en North America: **no hay deber que cumplir, así que lo que se vende es PRUEBA, no conformidad**

**El hecho que ordena la región:** **no existe un derecho de reserva estatutario**. No hay
equivalente del art. 4(3) europeo. Lo que hay es **litigio de *fair use*** y un **mosaico estatal**,
con una postura federal orientada a la innovación (*America's AI Action Plan*, 07-2025) y, según el
análisis sectorial, **legislaturas estatales como arquitecto principal** de la regulación de IA.

🔴 **Consecuencia comercial directa, y es contraintuitiva:** **el discurso de «cumplimiento» pierde
la sala aquí.** Un cliente estadounidense no tiene a quién acreditarle una reserva. **Lo que sí
tiene es un riesgo probatorio** el día que haya descubrimiento de prueba en un pleito de
entrenamiento.

##### Oportunidades — reserva legible por máquina · North America

1. **Postura probatoria, no conformidad** (Receta 72): `anubis` (**24.759★, MIT**) delante del
   sitio + **registro append-only** de `(URL, formato, término, fecha, sha256 del fichero servido)`.
   **Permite afirmar qué decía el sitio el día del rastreo.** Es el servicio recurrente más barato
   de los cuatro regionales.
2. **Correlación de logs por `User-Agent` e IP**: *quién pasó por encima de la señal*. Es el
   artefacto que un abogado puede usar; no existe producto abierto que lo haga (censo: **0**).
3. **El filtro del 11,7 %** (`compose/pase35_robots_rfc9309_conformance.py`): decirle al cliente
   que **25 de los 214 agentes de la lista canónica que copió no son expresables** en RFC 9309 —
   entre ellos **`ChatGPT Agent`** y **`Grok Bot`** — es un hallazgo accionable en la primera
   reunión, y hoy no lo entrega nadie.

⛔ **NO MEDIDO en esta región:** ningún requisito federal o estatal concreto aplicable a este plano
(sigue abierto el `G34-1` del pase anterior); ninguna sentencia leída de primera mano; Canadá y
México **no medidos en este plano**. **Silencio ≠ cobertura.**

#### Añadido 2026-12-11 (pase 36) — North America · evidencia de conformidad del dispositivo conectado: **la única región cuyo régimen TODAVÍA NO EXISTE — cero productos etiquetados, cero artefactos abiertos, y una fecha de expediente a 12 días**

🔴🔴 **El hecho que ordena la región: el *Cyber Trust Mark* de la FCC es voluntario Y no es
operativo.** Secuencia medida en fuentes secundarias (`G36-1`): **UL Solutions se retiró** como
administrador líder en **12-2025**; la FCC nombró a **ioXt Alliance** el **2026-04-13**; al
**2026-08-11** los administradores aprobados condicionalmente **seguían sin estar autorizados a
aprobar el uso de la etiqueta**; aviso público **2026-10-27**; *Federal Register* **2026-11-23**;
**comentarios hasta 2026-12-23**, réplicas **2027-01-07**. Se propone **renovación cada 3 años**
frente a los **5** que pedía la industria, con etiqueta más **código QR**. **Ningún producto la
lleva todavía.**

🟢 **Y el censo abierto lo confirma, no lo supone:** `q='FCC cyber trust mark IoT label'` →
**`total_count` = 0**. ⚠️ **Con la trampa que hay que conocer antes de contar: los 4 resultados de
`q='Cyber Trust Mark'` son del *Cyber Trust mark* de CSA SINGAPUR** —una certificación
**empresarial** de 22 dominios y 214 cláusulas—, **no de la etiqueta de producto de la FCC**. **Un
censo ingenuo atribuye 4 artefactos de APAC a esta región y concluye lo contrario de la verdad**
(`T36-5`).

### Qué se vende aquí, y qué NO

- ✅ **PREPARACIÓN, no cumplimiento.** No hay deber que acreditar. El entregable es el expediente
  técnico listo para el día en que el programa arranque, más la **postura probatoria** (qué se
  probó, cuándo, contra qué nivel) para responsabilidad civil y seguro.
- ✅ **Una comparecencia en el expediente abierto.** El plazo de comentarios cierra el
  **2026-12-23** y las réplicas el **2027-01-07**: un fabricante con posición sobre el ciclo de
  renovación (3 vs 5 años) **tiene una ventana real y nominal para influir**, y redactarla es
  trabajo acotado y de alto valor simbólico.
- ✅ **El puente a los regímenes que SÍ obligan.** El cliente estadounidense que exporta **es
  fabricante del RED DA europeo y del régimen de Anatel**. Ahí sí hay deber, y la evidencia se
  construye una vez.
- ⛔ **NO vender «cumplimiento del Cyber Trust Mark».** Es **falso** y se cae en la primera
  pregunta: no existe la autorización que permitiría cumplirlo.

⛔ **NO MEDIDO en esta región:** ningún requisito **estatal** aplicable a seguridad de dispositivo
(California SB-327 y Oregón no medidos en este plano); **Canadá y México no medidos**;
`fcc.gov` **inalcanzable** (`G36-1`). **Silencio ≠ cobertura.**


#### Añadido 2026-12-12 (pase 37) — North America · identidad del componente de software: **la región que ESCRIBE el identificador del mundo, lo financia con fondo federal, y no obliga a nadie por ley**

🎯 **La asimetría de la región, y es la venta:** Norteamérica produce el vocabulario que las otras
tres citan —**CVE y CPE son de financiación federal**— y a la vez **no impone ningún deber general
por estatuto**. El cumplimiento llega por **CONTRATACIÓN PÚBLICA**, no por ley. ⇒ **Aquí no se vende
«cumplimiento»: se vende poder RESPONDER a una cláusula de contrato.**

**El instrumento vigente, y es GUÍA DE AGENCIA, no norma:** **«2026 Minimum Elements for a Software
Bill of Materials»**, publicado por **CISA con NSA y FBI** el **2026-07-29**, que **sustituye los
mínimos de la NTIA de 2021**. Va **co-sellado por diecisiete agencias socias**, entre ellas
**CERT-In (India), ACN (Italia) y METI y la NCO (Japón)** ⇒ 🥇 **el documento de Norteamérica ES
TAMBIÉN el instrumento de facto de APAC y de parte de EMEA: la región no exporta una ley, exporta
una guía firmada por los demás.** Añade campos de **hash del componente, licencia y firma del autor
del SBOM**, y **aplica a todo el software, incluidos open source, software de IA y SaaS**.
🔴 **El número de campos NO se puede citar: las secundarias dicen 7→17, 23 elementos, o 10 nuevos +
8 revisados + 5 menores + 1 eliminado (`G37-5`), y el PDF es inalcanzable (`G37-6`).**

**La capa de IA, y su letra pequeña:** **«Software Bill of Materials for AI – Minimum Elements»**,
de **CISA con socios del G7** (**mayo de 2026**), describe sus elementos suplementarios como
**«neither exhaustive nor mandatory»**, y los mínimos generales **no añaden elementos propios para
sistemas de IA**. ⇒ **Quien prometa hoy un «AIBOM obligatorio» en Norteamérica está vendiendo humo.**

**Lo que cambió en sentido contrario, y conviene saberlo antes de una reunión:** sobre el linaje de
la **EO 14028**, la **EO 14306** **eliminó el deber de presentar artefactos de validación** y las
auditorías de muestra de CISA sobre las atestaciones. Y la **orden ejecutiva del 2026-06-02**,
*«Promoting Advanced Artificial Intelligence Innovation and Security»*, monta un **marco
VOLUNTARIO** de acceso pre-publicación para evaluación de seguridad, con un **clearinghouse de
ciberseguridad de IA** (Tesoro, NSA, CISA) previsto para el **2026-07-02**; **nada en ella autoriza
licencias ni autorización previa obligatorias**. ⇒ **La dirección del viaje aquí es MENOS
obligación documental, no más.**

🔴 **Y el defecto técnico que hace de esta región la más interesante del plano:** el identificador
que su propio ecosistema hereda **está roto**. El **NVD ralentizó drásticamente la producción de
nombres CPE desde el 2024-02-12**, y **un registro CVE sin CPE es prácticamente invisible a una
búsqueda por API o por línea de comandos**; el atraso de registros sin CPE se estimó en **más de
30.000 (marzo de 2025)**. La respuesta del ecosistema **no es legal, es de formato**: el
**CVE Record Format 5.2.0 añadió una propiedad `packageURL`**, desplegada el **2025-10-29**.
⚠️ **Pero purl solo identifica hoy software de gestores de paquetes** ⇒ **el hueco no se cierra
solo.**

🔵 **Oportunidad, concreta y defendible:** **el libro de diferencias entre lo que el contrato
atestigua y lo que el SBOM puede probar.** Se construye con `Receta 77` (reconciliador) y se entrega
como **la lista de componentes que ningún escáner puede cubrir, con el motivo de cada uno**. **No
requiere que exista ninguna ley nueva, y es exactamente lo que una atestación de proveedor no
contiene hoy.** ⚠️ **No prometer que los mínimos de CISA nombren purl o CPE: no pude leer el PDF
(`G37-6`).**

#### Mandato de factura electrónica — North America (pase 38, 2026-12-12)

🔴 **NO HAY MANDATO FEDERAL B2B, y no hay ninguno propuesto.** Es la misma forma que `travel` midió
para la compensación ferroviaria: **el entregable no es cumplimiento, es política comercial.**
Fuentes **SECUNDARIAS** (guías de proveedor y de red; los hosts primarios rechazaron, `G38-1`):

- **Lo que sí existe es VOLUNTARIO:** la **DBNAlliance**, red de intercambio de cuatro esquinas
  (diseño análogo a Peppol, transporte **AS4**), nacida de la **Business Payments Coalition**
  facilitada por la **Reserva Federal**. ⚠️ **Conflicto de fuentes registrado y no promediado** sobre
  su constitución: enero de **2024** según una, **2023** según otra, con el piloto de la BPC
  arrancando en **2018** y traspasado en **2022**.
- **La excepción es la contratación pública:** las agencias federales llevan desde ~2015 empujadas a
  factura electrónica, principalmente por el *Invoice Processing Platform* del Tesoro. **B2G, no B2B.**
- **Exposición indirecta, y es la que vende:** una multinacional estadounidense que facture a la UE
  queda alcanzada por **EN 16931 vía ViDA** en el horizonte **2030**, y por los mandatos nacionales
  europeos mucho antes (Francia 2026-09, Alemania 2027-01).
- **Adopción:** una fuente estima que sólo **~25%** del volumen de facturas del mercado
  estadounidense lleva dato estructurado; el resto es papel, PDF o EDI.

🔴 **Y el substrato de código es de un solo dígito: `DBNAlliance` = 4 repos, techo 1★**
(`"Business Payments Coalition"` **1**, `AS4 einvoice exchange` **0**). Las cinco filas leídas una a
una: `CraneSoftwrights/Validate-20022` (1★, `NOASSERTION`), `Dennis-Pereira/Compass` (0★, MIT),
`BlueOlive-LLC/dbnalliance-validator` (0★, **Apache-2.0**), `BlueOlive-LLC/Compass` (0★, MIT),
`BPC-Exchange-Framework/BPC-DBNA_file_transfer` (0★, **NONE**).
⚠️ **Casi publico 1.222 aquí: es el número que devuelve `DBNAlliance OR DBNA einvoice`, y es el de
`einvoice` solo (entrada 223 de `intel/trends.md`). Sobreestimación de 305×.**

⇒ **Oportunidad, y es de construcción:** **un *access point* DBNAlliance y un validador**, que a
0★–1★ **no existen como producto adoptable**. Las dos piezas base ya son permisivas
(`phax/phase4` AS4 Apache-2.0, `BlueOlive-LLC/dbnalliance-validator` Apache-2.0). **El argumento de
venta no es la multa —no hay— sino el coste por factura y la exposición europea del cliente.**


#### Función de seguridad definida por software — North America (pase 39, 2026-12-13)

🔴 **NI LEY EQUIVALENTE NI CÓDIGO, y el obstáculo estructural es que la norma que decide SE PAGA.**

**El hecho regulatorio, y es una ausencia:** **no hay equivalente norteamericano al Reglamento (UE)
2023/1230.** Lo que hay es **OSHA 29 CFR 1910.212** (*guarding of machines*, de 1971, genérica y sin
nada sobre software) más un cuerpo de **normas de consenso voluntario**: **ANSI B11** (serie de
seguridad de máquinas), **NFPA 79** (eléctrica de maquinaria industrial) y **RIA/ANSI R15.06**
(robótica). **Las tres se compran.**

**El tier abierto, medido:** `"ANSI B11"` = **1** fila (`jplatting/Machinery-Safety-Distance-Calculator`,
0★, **sin licencia**) · `"NFPA 79"` = **4** filas, **todas a 0★**, de las que la mejor es
[alfresonico666/cadcraft-electrical-mcp](https://github.com/alfresonico666/cadcraft-electrical-mcp)
(**Apache-2.0**, servidor MCP de planos eléctricos industriales IEC 81346/60617/61082 + NFPA 79) ·
`1910.212` = 36 filas y **cero reales** (ruido puro, modo #127). **Techo del tier norteamericano:
0★.** `P39-7` predijo ≤4 filas y techo ≤80★: **acertó las dos bandas.**

🔴 **La consecuencia estructural, que es la misma que el pase 38 encontró con el Schematron de
Peppol y el 27 con el último metro: una norma DE PAGO no se puede embarcar en un repositorio, así
que el artefacto que DECIDE no puede ser abierto.** En EMEA el texto del Reglamento es público y
`arol-varesi/ue_machine_regulation_html_to_md` lo convierte a markdown; en Norteamérica el
equivalente sería redistribuir ANSI B11, y eso no va a pasar.

**El contexto de adopción (terceros, con dueño y reserva).** **ARC Advisory** sitúa a Norteamérica
**en cabeza aplicando IA/ML en manufactura: 12%, frente a 7% en Europa y 9% en Asia**, y atribuye
parte del retraso europeo a su enfoque regulatorio. **Automation.com** informa de que el uso de IA
en manufactura estadounidense **se ha cuadruplicado**, con la reserva que la propia fuente pone:
**el 87% de las plantas todavía no ha dado el paso**. **A3** reporta pedidos de robot en
Norteamérica **al alza moderada en el primer semestre de 2026** pese a la debilidad de automoción.
⚠️ **Ninguna de estas cifras es del plano**: son del mercado adyacente de automatización, y las doy
como contexto, no como tamaño.

⇒ **Lo que se vende aquí: DEFENDIBILIDAD, no cumplimiento con fecha.** Sin un plazo legal, el
comprador no tiene reloj; lo que tiene es **exposición a litigio y a inspección**. El entregable es
el **rastro de prueba** — y la pieza que lo hace, `worldflux/safety-gate-action` (MIT, puerta de CI
sobre trazas `.mcap`), es **la más transferible del plano a Norteamérica precisamente porque no cita
ninguna norma de pago**: comprueba comportamiento, no conformidad documental.

#### Pase 40 (2026-12-14) — **seguridad del origen de ruta: la región que PEOR publica y MEJOR filtra, y cuyo RIR le escribió el instalador a Europa**

**La cifra que ordena la región, y es contraintuitiva.** Cobertura de ROA sobre prefijos IPv4:
🔴 **ARIN 56,5 %, la ÚLTIMA de los cinco RIR** (Observatorio RPKI de Georgia Tech, instantánea
2026-11-01; **Hurricane Electric da 42,5 %, 14 puntos de conflicto sin reconciliar**). Validación
(ROV): 🥇 **ARIN 61,3 %, la PRIMERA del mundo** (diapositiva de APNIC, febrero de 2026, grado B−).
⇒ 📌 **Norteamérica apenas publica y es la que más filtra. Una propuesta que hable de «adopción de
RPKI en Norteamérica» sin decir de qué lado del contrato habla dirá lo contrario de lo que cree**
(`Receta 91`).

**Regulación: sigue siendo una propuesta de hace dos años y medio.** La FCC abrió en junio de 2024 el
**NPRM FCC 24-62**: plan confidencial de seguridad BGP para todo proveedor de banda ancha y **datos
públicos trimestrales sobre RPKI sólo para los nueve mayores**. **A noviembre de 2026 no hay orden
final** y la agenda regulatoria de 2026 lo mantiene como propuesto. ⇒ **no hay fecha que vender**;
lo que se vende es **preparación ante una regla anunciada** y **defendibilidad**.

**Código de la región: lo sostiene un laboratorio, no un regulador ni un operador.**
[`usnistgov/NIST-BGP-SRx`](https://github.com/usnistgov/NIST-BGP-SRx) **38★, `NOASSERTION`, parado
desde 2024-09-29** · [`usnistgov/NIST-BRIO`](https://github.com/usnistgov/NIST-BRIO) **12★**.
🥇 **Y el dato que más dice de la región: su RIR publicó
[`arineng/puppet-rpki_validator`](https://github.com/arineng/puppet-rpki_validator) — 1★, de 2015, un
módulo de Puppet para DESPLEGAR EL VALIDADOR DE OTRO.** ARIN no escribió validador: **le escribió el
instalador a Europa.**
**Lo que sí es de aquí y es grande:** Cloudflare — [`isbgpsafeyet.com`](https://github.com/cloudflare/isbgpsafeyet.com)
(**MIT**, 333★) y el despliegue de **ASPA en toda su red**; ARIN habilitó **publicación de ASPA en su
portal en enero de 2026**. 🔴 Pero sus dos piezas de código, [`gortr`](https://github.com/cloudflare/gortr)
y [`cfrpki`](https://github.com/cloudflare/cfrpki), **están archivadas desde 2024-02-29** y las
continúa la comunidad en [`bgp/stayrtr`](https://github.com/bgp/stayrtr).

**Oportunidad, concreta:** el operador norteamericano **ya filtra y no publica**. El encargo no es
desplegar un validador: es **ordenar el inventario de prefijos y emitir los ROA que faltan** — y eso
es exactamente un proyecto de fuente de verdad (`NetBox`, Apache-2.0) con un agente que cruce el
inventario contra los ROA existentes. **Mercado accesible sin esperar a la FCC.**

#### Pase 41 (2026-12-14) — **Norteamérica ESCRIBE el vocabulario agéntico: 77,9 % de los commits atribuibles, y la cifra de mercado que me refutó**

**Lo que la región hace, medido por el correo del committer** (nunca por el nombre de la
organización — obligación 6 heredada). Sobre `open-telemetry/semantic-conventions-genai`,
**802 commits, 140 correos distintos**:

| Organización | Commits | Cuota de los atribuibles |
|---|---|---|
| `microsoft.com` | **81** | 42,6 % |
| `google.com` | **46** | 24,2 % |
| `ibm.com` | 7 | 3,7 % |
| `splunk.com` | 4 | 2,1 % |
| `datadoghq.com` · `drewby.com` | 3 · 3 | 1,6 % · 1,6 % |
| `snowflake.com` · `uber.com` · `oracle.com` | 2 · 1 · 1 | — |
| **Total Norteamérica** | **148** | 🥇 **77,9 %** |

🔴 **Denominador y unidad, obligatorios (obligación 9): 190 COMMITS ATRIBUIBLES de 802.** Los otros
**612** son `gmail.com` (345), `users.noreply.github.com` (246), `outlook.com` (18) y `yahoo.de` (3).
🥇🥇 **Y eso es un defecto medido de la propia obligación que heredamos: el canal del correo del
committer, que `travel` declaró «el único que acredita», deja SIN ACREDITAR al 76,3 % del corpus.**
No lo rodeo: publico la cuota **sobre los atribuibles** y digo el tamaño del agujero.

**Oportunidad.** La región no sólo consume el vocabulario: **lo redacta**. Para Globant eso
significa que una propuesta en Norteamérica puede **citar el modelo y proponer extensiones**, no
sólo adoptarlo — y que el interlocutor técnico del cliente probablemente ya esté en la lista de
arriba. El encargo concreto: **auditoría de conformidad de telemetría agéntica** contra los
**279 atributos** del modelo, con el aviso de que **279 de 279 son `development`**.

🔴 **La cifra que me refutó (`P41-10`, fallo declarado).** Sellé que no existiría cifra de mercado
autónoma y citable. **Existe:** Mordor Intelligence da **1,68 B USD en 2026** para *agent
observability and governance*, con **Norteamérica = 38,27 % de los ingresos globales de 2025**, y
MarketsandMarkets publica un informe de *Agentic AI Observability*. ⚠️ **Son casas de análisis de
pago y las cifras no son reconciliables entre sí; las publico como SECUNDARIAS y fechadas, no como
dato primario.** Lo que sí es primario y vale más en una conversación de compra: **1 de cada 4
agentes corre sin monitorizar** (New Relic, Observability Forecast 2026) y **8 de cada 10
organizaciones planean desplegar observabilidad de aplicaciones de IA en 12 meses**.



#### Pase 42 (2026-12-15) — **el remitente autenticado: el regulador publica en CC0 y su propio código es la mejor prueba de que la señal ex ante no existe**

**Quién manda y con qué instrumento.** El mandato de este plano en Norteamérica **no es una ley de
correo**: son (a) la **BOD 18-01 de CISA** para la rama civil federal y (b) los **requisitos de
remitente masivo** de Google y Yahoo (febrero de 2024) y de **Microsoft (5 de mayo de 2025)** —es
decir, **política de plataforma privada, no regulación**. ⚠️ **Secundario: ninguno de esos textos
se descargó de su host primario en este pase (ver `G42-1`).** En 2026 CISA emitió además la
**BOD 26-04** bajo la orden ejecutiva de junio de 2026, y dos informes independientes discrepan
sobre su plantilla (≈2.300-2.400 empleados frente a 888 activos durante el cierre de febrero de
2026): **la discrepancia se publica, no se promedia.**

**🥇 La oportunidad que sólo existe aquí: el código del regulador es CC0-1.0 y es embarcable sin
condición alguna.** Verificado por bytes, canal `git`:

| Repo | ★/commits | Licencia por BYTES | Estado |
|---|---|---|---|
| [`cisagov/trustymail`](https://github.com/cisagov/trustymail) | 1.697 commits | **CC0-1.0**, 6.555 B / `sha256₁₂ 36ffd9dc085d` | **VIVO** (2026-10-22) |
| [`cisagov/trustymail_reporter`](https://github.com/cisagov/trustymail_reporter) | 1.974 commits | **CC0-1.0**, byte-idéntica | **VIVO (2026-12-14)** |
| [`cisagov/cyhy-mailer`](https://github.com/cisagov/cyhy-mailer) | 559 commits | **CC0-1.0**, byte-idéntica | **VIVO** (2026-12-01) |

**CC0 = dominio público: se incorpora a un producto cerrado sin atribución ni condición.** Es la
misma figura que `usdot-jpo-ode/wzdx` en `travel`, y **confirma que en Norteamérica el artefacto
oficial es el que MENOS fricción jurídica tiene de todo el plano.**

🔴 **Y aquí está el control que vale dinero, porque es intra-región e intra-época.** Dos programas
norteamericanos comparables, nacidos con meses de diferencia:
**`EFForg` (San Francisco, sociedad civil) está 4/4 MUERTO**; sus dos repos centrales murieron el
**2020-06-01 con 34 minutos de diferencia**, y el asunto del último commit dice
**«STARTTLS Sunset»**. **`cisagov` (Washington, agencia federal) está 3/3 VIVO** y commiteó
**ayer**. 🥇 **En 2018 el programa de EFF traía MÁS aparato en su primer commit (tres ficheros de
prueba) que el de CISA (un `README.md`).** **Frase para una propuesta: «el que traía las pruebas
está muerto; el que traía sólo el README commiteó ayer — y eso es `git log`, no una opinión».**

**Oportunidad concreta y acotada:** montar el lazo **RUA → `parsedmarc` → almacén → informe** sobre
`cisagov/trustymail` (CC0) para clientes con exposición federal. 🔴 **Lo que NO se puede prometer:
que la postura DMARC del cliente «cumpla» una norma — la BOD obliga a agencias, no a empresas.**

> **Actualización del pase 43 (2026-12-15) — el plano del AUTENTICADOR REGISTRADO (WebAuthn/FIDO2),
> y el dato que ordena la región: Norteamérica es donde el ESTADO ya compró la tecnología.**
> **Obligación:** OMB **M-22-09** (Estrategia Federal Zero Trust) exige MFA resistente a *phishing*
> a personal, contratistas y socios de agencias federales, y admite explícitamente autenticadores
> **FIDO2/WebAuthn** junto a PIV; no alcanzaba a sistemas de seguridad nacional. Una guía alojada
> en **GSA/idmanagement.gov** sitúa las *passkeys* FIDO2 en **AAL3** de NIST.
> **2026:** el FBI lanzó **Operation Winter SHIELD** el **28 de enero de 2026**, campaña de dos
> meses que pide desplegar llaves FIDO2 o *passkeys* **ligadas al dispositivo** para acceso remoto
> y sistemas críticos. Forrester informa de que las *passkeys* pasan a ser la experiencia por
> defecto en **Entra ID el 1 de septiembre de 2026**, y que Microsoft retira SMS y voz propias en
> **Entra ID el 1 de febrero de 2027**.
> 🔴 **La brecha facturable, y está escrita en una alegación de agosto de 2026:** la FIDO Alliance
> pide al Department of War que conserve el MFA resistente a *phishing* como control en la reforma
> **CMMC**, señalando que **NIST SP 800-171 no contiene ninguna referencia a MFA resistente a
> *phishing***. ⇒ **La base industrial de defensa está regulada por un documento que no nombra el
> control que su propio cliente exige.** Eso es una discrepancia de cumplimiento, no una opinión.
> 🥇 **Y el sustrato de código es norteamericano y permisivo:** `MasterKale/SimpleWebAuthn`
> (**MIT**, 2.600 commits, último commit **hace 1 día**) y `go-webauthn/webauthn` (**BSD-3-Clause**,
> 862 commits, **hace 1 día**) son las dos piezas que más se importan del plano, y las dos son
> **droppables en producto cerrado**.
> ⚠️ **Lo que NO se puede decir:** las cifras de adopción de esta región proceden de la FIDO
> Alliance y de blogs de proveedor. **Ningún host regulador primario se descargó este pase**
> (`G43-1`), así que la mitad jurídica es SECUNDARIA y así se declara.

### Actualización del pase 44 (2026-12-15) — **el plano OSCAL: el organismo que EXIGE el formato publica sus artefactos SIN FICHERO DE LICENCIA**

**Oportunidad, con el byte detrás.** Norteamérica es donde este plano es importable sin condiciones:
`usnistgov/oscal-content` (444 commits) trae **NIST SP 800-53 ya serializado** bajo **CC0 + obra del
gobierno de EE. UU.** (`LICENSE.md` 2.106 B). Un encargo no empieza tecleando controles: los importa.

🔴 **Y aquí está la asimetría que se vende.** El organismo que convierte eso en obligación —FedRAMP—
publica **16 repositorios** y:
- **0 de 16 llevan el nombre del estándar** en el repositorio, así que **el censo de nombre del plano
  no los encuentra**;
- **15 de 16 no declaran licencia alguna** y **1 da `NOASSERTION`**;
- sus dos artefactos legibles por máquina vivos, [`FedRAMP/rules`](https://github.com/FedRAMP/rules)
  y [`FedRAMP/schemas`](https://github.com/FedRAMP/schemas) (**88 commits cada uno**, últimos
  2026-12-03 y 2026-12-01), **no tienen fichero de licencia**.

⚠️ **Lo que NO se puede decir:** que eso los haga inutilizables. Una obra del gobierno federal de
EE. UU. no tiene *copyright* dentro de EE. UU. por estatuto. **Lo medible es el CONTRASTE: NIST
escribe la dedicación en bytes y FedRAMP la deja a inferir.** **Para un cliente eso es exactamente la
diferencia entre importar y preguntar al abogado.**

🥇 **La unidad digital de la GSA es el actor más acelerado del plano:**
[`GSA-TTS/oscal-vault-core`](https://github.com/GSA-TTS/oscal-vault-core), **192 commits entre
2026-10-19 y 2026-12-11**, **CC0-1.0** (7.048 B). Y `GSA-TTS` tiene **3 artefactos OSCAL** mientras
`GSA` tiene 8 y `18F` **0**: la segregación de espacios dentro de la misma agencia es real y
medible.

> ⚠️ **Lo que NO se puede decir:** las cifras de adopción (más de 100 autorizaciones Rev5 en 2025 sin
> una sola entrega OSCAL, y ningún participante de la fase 1 de 20x usando OSCAL) vienen de **blogs
> de consultoría que probablemente repiten un único origen**. **`G44-1`: ningún host regulador
> primario se descargó este pase** — `data.consilium.europa.eu` **no resuelve** en esta sesión —,
> así que **la mitad jurídica es SECUNDARIA y la técnica es PRIMARIA por canal `git`.**

### Actualización del pase 45 (2026-12-15) — **el plano OCSF: la región donde el estándar se escribe, y la única con afiliación corporativa LEGIBLE**

**Qué hay aquí, por canal `git` y con el denominador a la vista (16 repositorios del plano abiertos
con historia completa):**

- 🥇 **North America es el único bloque donde el dominio del committer identifica a una empresa de
  forma mayoritaria.** `splunk.com` firma **1.255 de 3.546 commits** de `ocsf/ocsf-schema` y **574 de
  724** de `ocsf/ocsf-server`; `ibm.com` firma **204 de 1.450** de
  `opencybersecurityalliance/stix-shifter`; `redhat.com`, **34 de 56** de
  `RedHatProductSecurity/boann-ocsf-security-data-platform`.
- 🔴 **Y el contraste que vende: `amazon.com` aparece 4 veces en los 16 repositorios, las 4 en un
  repo de `aws-samples`.** El plano se anuncia como «AWS + Splunk»; **los commits dicen Splunk**.
- 🥇 **El repositorio más estrellado del censo NO es del organismo ni de un gigante:
  `carverauto/serviceradar`, 939★, Apache-2.0 (11.359 B / `16c09884faa8`), 24.158 commits y DOS
  raíces, último commit 2026-12-14.** Supera al esquema oficial (926★).

**Oportunidad concreta, con la pieza y su licencia:** el sustrato del lago de seguridad está entero
y es permisivo — `apache/iceberg` (Apache-2.0, 16.738 B), `trinodb/trino` (Apache-2.0, 11.358 B),
`fluent/fluent-bit` (Apache-2.0, 10.174 B). **Un cliente norteamericano puede montar ingesta,
normalización a OCSF y consulta federada sin una sola licencia que impida cerrar el entregable.**

🔴 **Y el riesgo que hay que auditar ANTES de copiar, porque aquí es donde está:**
`databricks-industry-solutions/ocsf` está en el puesto 25 de la cabeza de 30 y la API lo marca
`NOASSERTION`/«Other». **Por bytes es una licencia propietaria atada a la plataforma de pago de
Databricks, con obligación de confidencialidad, y su plantilla ni siquiera está rellena
(`[Project Name]`).** Abrí 6 repos de ese espacio: **6 de 6 son DB license** (denominador 6 de 239).

⚠️ **`G45-2`, brecha declarada:** «dominio corporativo» **no es región**. `splunk.com` dice Splunk,
no Estados Unidos. **La colocación de esta región descansa en la sede conocida de cada empresa, que
es conocimiento SECUNDARIO y así se marca.** La mitad técnica es PRIMARIA por canal `git`.

### Actualización del pase 46 (2026-12-15) — **el plano de la atestación remota: el fabricante publica la herramienta de su propio silicio y la deja parada 1.054 días**

**Unidad declarada: REPOSITORIOS; licencias leídas POR BYTES; fechas por `git log` sobre historia
completa, nunca por `pushed_at`** (obligación 29).

- 🔴🔴 **`AMDESE/sev-guest` es el control que mata «el repo del fabricante es la apuesta segura».**
  Apache-2.0 **11.357 B / `261eeb9e9f8b`**, `amd.com` firma **87 de 103 commits (84,5 %)**,
  **ceguera organizacional 0,0 %** —legibilidad perfecta, cero ambigüedad sobre quién lo
  mantiene— **y último commit 2024-01-26: 1.054 días.** **Es la herramienta de invitado para AMD
  SEV-SNP, publicada por AMD.**
- 🥇 **Lo que sí está vivo aquí es lo que NO depende de un fabricante:** `enarx/enarx`
  (**1.430★**, Apache-2.0, `main`, último 2026-12-03) despliega WebAssembly en TEE **abstrayendo
  SGX, SEV y TDX a la vez**, y `keylime/keylime` (**581★**, Apache-2.0, `master`, 2016-10-19 →
  2026-12-12) es **la pieza más veterana del plano entero, diez años**.
- 🔵 **`GrapheneOS/AttestationServer` (176★, MIT 1.058 B / `297b203c6b4a`, 2.280 commits,
  committeó ayer)** es el mejor desenlace de la región **y su dominio modal es `gmail.com` ×1.771
  (77,7 % de ceguera organizacional)**: ⚠️ **no hay ninguna empresa legible detrás del artefacto
  de atestación de dispositivo más activo de la región.**
- ⚠️ **Lo normativo es SECUNDARIO y así se marca** (`G46-1`): ISO/IEC trabaja un estándar propio
  de computación confidencial y NIST publica guía de seguridad habilitada por hardware, **pero
  ningún texto se descargó de su host**. Lo verificable de esta región son los bytes de GitHub.

**Oportunidad concreta para una cuenta de North America:** el camino corto es
`kata-containers/kata-containers` (Apache-2.0) + `confidential-containers/trustee` (Apache-2.0
11.357 B) + `enarx/enarx` para la parte agnóstica de fabricante — **y NO construir sobre
`AMDESE/sev-guest`, que lleva tres años parado aunque lo firme el fabricante del silicio.**

### Actualización del pase 47 (2026-12-15) — **North America en el plano de la RAN abierta: la región aporta el 23,2 % de los commits, y el dinero público YA SE MUDÓ de «Open RAN» a «AI-RAN»**

**Medido por canal `git`, unidad COMMITS, denominador 4.549, fracción ciega 22,8 % declarada:**
**1.054 commits (23,2 %)**, con dueños nombrados: `radisys.com` **561**,
`research.att.com` + `att.com` + `intl.att.com` **382**, `google.com` 69, `intel.com` 39,
`parallelwireless.com` 3, `verizon.com` 1, `casa-systems.com` 1, `windriver.com` 1.
🥇 **AT&T aparece con 382 commits bajo tres dominios distintos, y su dominio de INVESTIGACIÓN
(`research.att.com`, 217) pesa más que el corporativo (132): quien escribe RAN abierta dentro del
operador es el laboratorio, no la red.**

**Lo que vende aquí, y la advertencia que va con ello:**
- La **NTIA** financió con **42,3 M USD** la iniciativa de pruebas liderada por AT&T y Verizon
  (adjudicación de 2024), y en **marzo de 2026 movió el foco de sus ayudas de Open RAN a
  **AI-RAN**, anunciando una convocatoria para una pila 6G nativa de IA. ⚠️ **Fuente SECUNDARIA:
  no se leyó la orden primaria de la NTIA (`G47-1`, 28.º pase sin host regulador).**
- **ATIS y la O-RAN ALLIANCE completaron en feb-2026 la transposición de un primer conjunto de
  especificaciones O-RAN a normas ATIS**, lo que las hace citables en pliegos norteamericanos.
- AT&T declaró en marzo de 2026 que **el 50 % de su tráfico corre sobre hardware «open-ready»**,
  con objetivo del 70 % a finales de 2026. ⚠️ **El objetivo del 70 % procede de una única fuente
  secundaria: dar el 50 % y nombrar la fuente, no el 70 % a secas.**
- 🔴 **Y la tensión que hay que poner en la propuesta, no esconder:** Analysys Mason (índice de
  redes abiertas, jul-2026, 50 operadores Tier 1) informa de que **los operadores han recortado
  sus ambiciones de Open RAN MULTI-PROVEEDOR** y de que lo que se despliega es
  **predominantemente de un solo proveedor**. **Vender «multi-vendor» aquí es vender contra el
  dato público.**

**La oportunidad concreta:** el giro a **AI-RAN** es exactamente la capa donde este plano ya tiene
sustrato Apache-2.0 verificado (`aiml-fw-*`, `ric-app-ad/-qp/-ts`, `nonrtric-plt-rappmanager`),
mientras la pila de radio sigue siendo de proveedor. **El entregable defendible es el AGENTE sobre
RIC, no la radio.**

### Actualización del pase 48 (2026-12-15) — **North America en el plano del silicio abierto: pone el dinero, el *tooling* y el mayor dominio del plano entero, y aun así NO es la región que más escribe**

**Cota inferior, canal dominio de correo: 17 de 30 repositorios · 43.243★ · 3 exclusivos**
(`black-parrot`, `cvw`, `chipyard`). **Fracción ciega 47,9 %, regla SUBCONJUNTO, signo
NEGATIVO.** Por husos, `−07:00` + `−08:00` = **29,05 % de los 202.028 commits del plano**: la
costa oeste de Estados Unidos es el mayor bloque horario del silicio abierto.

**Quién escribe, medido por `git log --format=%ce` sobre historia COMPLETA:**

| Dominio | Commits | Dónde |
|---|---|---|
| `precisioninno.com` | **13.114** | OpenROAD — **el mayor dominio de todo el plano** |
| `wsnyder.org` | 7.179 | Verilator — **un solo autor** |
| `google.com` | 5.945 | OpenTitan |
| `hmc.edu` (Harvey Mudd) | 4.616 | `cvw` |
| Berkeley (`eecs.` + `cs.` + `berkeley.edu`) | 4.245 | `rocket-chip`, `chipyard` |
| `sifive.com` | 3.108 + 1.016 | `rocket-chip`, `riscv-isa-manual` |
| `cs.washington.edu` | 1.980 | `black-parrot` |
| `parallaxsw.com` | 2.637 | OpenROAD |

**Qué se vende aquí.** La región tiene **el flujo** (OpenROAD, BSD-3, 48.448 commits, commit de
hoy), **el simulador** (Verilator) y **la integración** (Chipyard). Un *engagement* de
North America empieza por **envolver el flujo con una capa agéntica de barrido de parámetros**
(`compose/patterns.md`, receta 114) y no por elegir núcleo.

🔴 **Dos riesgos concretos, con la cifra delante.** **(a) `verilator` es LGPL-3.0** (42.098 B /
`513d1c01fe5b`): el simulador RTL más usado del plano **no se mete en un producto cerrado sin
mirar la licencia**, y es el único copyleft de la cohorte. **(b) `efabless/caravel`** —la vía
estándar al *tape-out* abierto— **lleva sin commits desde 2024-11-04**. No apoyar un compromiso
de entrega sobre esa plataforma sin verificar antes el estado de su patrocinador.

⚠️ **Y el aviso de instrumento para esta región, porque cambia los números de cualquiera que
repita el ejercicio: `riscv.org` NO es North America.** RISC-V International trasladó su
incorporación a **Suiza** en 2020. Sus **1.517 commits** se declaran **ciegos**, no
estadounidenses. **Un censo que mapee `riscv.org`→NA está mal por 1.517 observaciones.**

**Regulación, SECUNDARIA y marcada como tal** (`G48-1`): Estados Unidos no tiene ley federal
unificada de IA y los estados han pasado a ser los legisladores principales; el plan federal de
julio de 2025 favorece la adopción sobre la restricción. **Nada de eso toca a RISC-V
directamente**, y se dice: **el vector regulatorio relevante para este plano es el control de
exportación, no la ley de IA.**
### Actualización del pase 49 (2026-12-16) — **North America en el plano del certificado TLS: PRIMERA REGIÓN EN 49 PASES QUE REÚNE REGLA + IMPLEMENTACIÓN + EJECUCIÓN, y eso obliga a re-enunciar la ley regional de la flota**

🥇🥇🥇 **Mi predicción sellada P7 decía exactamente esto y ACIERTA.** North America tiene los tres
ejes del plano, y no por casualidad sino **porque es dueña del canal**:

| Eje | Quién, en NA | Evidencia medida |
|---|---|---|
| **La REGLA** | **CA/Browser Forum** (balota SC-081) + **Chrome Root Program Policy v1.8** | [`cabforum/servercert`](https://github.com/cabforum/servercert) **243★, push 2026-12-10**; la política de Chrome exige automatización de **toda** sub-CA de confianza |
| **La IMPLEMENTACIÓN de referencia** | **ISRG / Let's Encrypt** | [`letsencrypt/boulder`](https://github.com/letsencrypt/boulder) **MPL-2.0 por bytes (16.770 B)**, 5.809★, push 2026-12-16; + `certbot` **Apache-2.0 (11.456 B)**, 33.388★ |
| **La EJECUCIÓN** | Los **almacenes de confianza** de Chrome, Apple y Mozilla | La sanción es **técnica e inmediata**: el certificado deja de validar |

📌 **LA LEY REGIONAL DE LA FLOTA HAY QUE RE-ENUNCIARLA, Y ÉSTE ES SU PRIMER CONTRAEJEMPLO LIMPIO.**
Seis industrias han cerrado con «ninguna región reúne código + dato + regla, así que el encargo es
necesariamente multirregional». **Aquí UNA región los reúne.** La versión corregida no es que la ley
fuera falsa, es que **estaba mal condicionada: sólo reúne los tres ejes quien es DUEÑO DEL CANAL DE
EJECUCIÓN.** Donde el deber lo impone un Estado, el canal es administrativo y se reparte entre
jurisdicciones ⇒ ninguna región los reúne. Donde lo impone quien **controla el cliente de software**
(el navegador), el canal es **privado, global y de un solo dueño** ⇒ los tres ejes caen juntos.
**Consecuencia comercial: éste es el ÚNICO tipo de plano que un proveedor NO global puede atender
igual de bien, porque la regla no tiene versión local que aprenderse.**

🔴 **Y el dueño de la regla publica su texto normativo SIN FICHERO DE LICENCIA** (6 nombres probados
en `main`, 404 los seis) — **cuarta industria seguida con el mismo hallazgo.**

##### Oportunidades — plano del certificado TLS · North America

1. **Inventario antes que automatización.** El escalón de **200 días ya está vigente desde
   2026-03-15**; el de **100 días es 2027-03-15**. El entregable de la primera semana es el censo de
   certificados, no el *pipeline*. Receta `P49-1`.
2. **La silla de Windows/IIS.** `win-acme` (**Apache-2.0**, 11.345 B, 5.858★) es la pieza madura
   para el legado donde vive el problema real del cliente empresarial norteamericano.
3. ⚠️ **Lo que NO se promete:** la fecha de exigibilidad del mandato de automatización de Chrome
   (**2027-03-15**) es **SECUNDARIA**; el mandato en sí es **primario**. **Canadá, AUSENTE otra vez:
   hueco declarado, no cubierto.**

### Actualización del pase 50 (2026-12-17) — **North America en el plano del pasaporte digital de producto: la región NO está obligada y publica igual, y eso ROMPE mi propia celda vacía**

🔴 **Atribución regional: por AFILIACIÓN ESCRITA EN EL REPO.** `gh api users/{login}` sigue
**DENEGADO** para terceros (11.º pase) ⇒ ninguna atribución por perfil de dueño.

**La región no tiene mandato DPP.** ESPR y el Reglamento de Baterías son europeos; Estados
Unidos y Canadá **no obligan** a emitir un pasaporte de producto. Y aun así:

🥇 **[`bcgov/untp-publisher-service`](https://github.com/bcgov/untp-publisher-service) —
Apache-2.0 canónico (11.357 B → `10.221 B / 0ffddef9e48f`), *push* 2026-12-11.** Es el
**Gobierno de Columbia Británica** publicando un servicio de emisión de credenciales UNTP. La
afiliación está **escrita en el README**: la emisión corre por *BC Traction* y el objetivo es
que el dato publicado sea consultable por **«BC-registered organizations»**.

📌 **Lo que esto significa, y es lo contrario de lo que sellé:** predije que la casilla
«publicador obligado **Y** permisivo» saldría **VACÍA**. Sale **medio llena por la rama de la
AUTORIDAD**: una autoridad pública permisiva existe, y además **sin estar obligada a nada**. La
rama del **FABRICANTE OBLIGADO** sigue vacía: ni un solo repositorio de un fabricante europeo
sujeto a ESPR publica su implementación. **Las dos ramas se declaran por separado.**

⚠️ **Y un caso que habría atribuido MAL esta misma región.** El apéndice de la licencia de
[`JaewookByun/epcis`](https://github.com/JaewookByun/epcis) dice `Copyright 2012-2013 Aurelius
LLC` (EE. UU.), pero el repositorio **es Oliot**, el proyecto EPCIS del laboratorio Auto-ID de
KAIST ⇒ **APAC**. **El copyright de la licencia es un canal de REGIÓN y es un canal MALO: aquí
señalaba la procedencia del código FORKEADO, no la del trabajo.**

**Hueco declarado (`G50-2`):** **CANADÁ fuera de Columbia Británica y MÉXICO = 0 artefactos**
en plano. Unidad: repositorios distintos. Denominador: 243 (canal nombre) + 333 (canal
vocabulario). Signo del error: **negativo** — no se buscó en francés de Quebec.

### Actualización del pase 51 (2026-12-17) — **North America en el plano de la custodia de la clave: la región NO obliga a nada y aun así escribe las DOS pilas permisivas — y es la única donde el acto de abrir la clave es un delito nombrado**

🔴 **Atribución por AFILIACIÓN ESCRITA EN EL REPO.** `gh api users/{login}` **DENEGADO** para
terceros (12.º pase) ⇒ ninguna atribución por perfil de dueño.

**Nadie está obligado a emitir en claro.** En T1 el marco es de **permiso**, no de mandato: las
bandas ISM se usan sin licencia bajo la Parte 15 del reglamento de la FCC. 🔴 **FUENTE
SECUNDARIA: `fcc.gov` devolvió `connect_rejected, HTTP 403` — el texto NO se leyó.**

**Y aun así la región pone el sustrato permisivo del plano:**

| Pieza | Dueño escrito en el repo | Licencia (POR BYTES) | ★ |
|---|---|---|---|
| [openthread/openthread](https://github.com/openthread/openthread) | Google (*«OpenThread released by Google»*) | BSD-3-Clause | 4.077 |
| [shaka-project/shaka-packager](https://github.com/shaka-project/shaka-packager) | *«Copyright 2014, Google LLC»* | BSD-3-Clause | 2.683 |
| [intel/hdcp](https://github.com/intel/hdcp) | Intel Corporation | **MIT** | 54 |

🥇 **El dato que ordena la región: las dos pilas de protocolo permisivas del plano (Thread y
Matter) las publica quien FABRICA O VENDE, no quien está obligado.** Es la clase proveedora (C2)
de `travel` p76, y aquí **concede** en vez de limitarse a publicar — al revés que los cinco
`aisstream` que aquel pase midió sin concesión.

🔴 **Lo que distingue de verdad a esta región es T3: es donde el acto de abrir la clave tiene un
delito con nombre** (la prohibición de elusión de medidas tecnológicas de la DMCA, §1201).
**FUENTE SECUNDARIA, `copyright.gov` → `HTTP 403`, NO se leyó.** ⚠️ **Y la consecuencia medida no
es la esperada: el escalón con la prohibición más dura tiene 14 repos y 10.023★ vivos.** La
prohibición no borró el ecosistema; convive con él.

📌 **Para un encargo en la región:** el sustrato certificable (Matter, Apache-2.0) y el de vídeo
(Shaka, BSD-3) son ambos permisivos y de aquí. **Lo que no se toca sin abogado es T3.**
### Actualización del pase 52 (2026-12-17) — **North America en el plano de la patente: aquí la oficina publica DATOS MASIVOS, y por eso la región construye BASES DE DATOS y no raspadores**

**El canal, que es la variable de este pase:** el USPTO entrega **volcado masivo y esquema**, y el
ecosistema lo refleja — [`PatentsView/PatentsView-DB`](https://github.com/PatentsView/PatentsView-DB)
(46★, GPL-3.0, rama `master`), [`PatentsView-Disambiguation`](https://github.com/PatentsView/PatentsView-Disambiguation)
(40★, GPL-3.0), [`google/patents-public-data`](https://github.com/google/patents-public-data)
(694★, Apache-2.0 11.359 B con §3) y [`parkerhancock/patent_client`](https://github.com/parkerhancock/patent_client)
(127★, **NOASSERTION**). **Nadie raspa: no hace falta.**

🔴 **La pieza (L3) de la región no concede nada.**
[`twitter/innovators-patent-agreement`](https://github.com/twitter/innovators-patent-agreement)
(**931★**) es el *Innovator's Patent Agreement*: un compromiso para usar patentes **sólo
defensivamente**. Los **cuatro locus** recorridos: **fichero 404 en 7 nombres · manifiesto 404 en
7 · README HTTP 200, 8.750 B, 10 menciones de licencia — todas sobre la patente que el ACUERDO
cede, NI UNA sobre el copyright del propio repositorio · insignia ninguna.**
🥇 **El repositorio cuyo objeto entero es CONCEDER derechos de patente no concede derecho alguno
sobre su propio texto.** No es reutilizable como dependencia: es un documento para leer y copiar a
mano, con 931★ de señal de demanda.

- **Adopción (secundaria):** el índice de Ramp sitúa la adopción **de pago** en empresas de EE. UU.
  en **43,8 % en septiembre de 2025** (desde 5,2 % en enero de 2023), con **tecnología al 73 %**.
- **Regulación:** sigue **sin ley federal** y con los estados como legisladores principales; hay
  una orden ejecutiva que busca **prevalecer sobre medidas estatales**, y se declara **disputada**.

📌 **Para un encargo en la región:** el sustrato existe y es **GPL-3.0 en el núcleo**
(`PatentsView-DB`), así que la analítica propia se monta **al lado**, no dentro. Para producto
cerrado, la ruta permisiva es `google/patents-public-data` (Apache-2.0, **con** §3 de patente).

### Actualización del pase 53 (2026-12-19) — **North America en el plano de la delegación: la región escribe el PROTOCOLO y el RUNTIME, y es la única donde la pieza la firma una empresa con nombre**

- **Artefactos atribuibles por EVIDENCIA EN EL REPO** (no por nombre de persona, que no se usa
  nunca como señal regional): [`rossoctl/rossoctl`](https://github.com/rossoctl/rossoctl) (307★,
  Apache-2.0) — su `MAINTAINERS.md` menciona **IBM** (×2) y **Red Hat**, y asigna explícitamente a
  un líder técnico la responsabilidad «**Workload Identity & Security**»;
  [`aws/eks-pod-identity-agent`](https://github.com/aws/eks-pod-identity-agent) (100★, Apache-2.0);
  y el escalón 0 entero, [`spiffe/*`](https://github.com/spiffe/spire) (**4.838★**, Apache-2.0),
  bajo una fundación con sede en EE. UU. (CNCF).
- 🔴 **Y el aviso de nomenclatura que sale de aquí:** `rossoctl` **se llamaba `kagenti`**, y la
  entrada de blog de Red Hat de junio de 2026 que documenta el montaje SPIFFE + *token exchange*
  **sigue llamándolo Kagenti**. Citar «Kagenti» en una propuesta hoy **nombra un proyecto que ya no
  se llama así** (§375).
- **Regulación (secundaria):** **sin ley federal integral**. Una orden ejecutiva de **2026-06-02**
  (EO 14409) crea marco de seguridad nacional para IA avanzada; en **marzo de 2026** la Casa Blanca
  propuso **prevalecer sobre las leyes estatales**, y en **junio de 2026** salió el borrador
  bipartidista de discusión *Great American Artificial Intelligence Act*. **Los estados siguen
  siendo los legisladores efectivos.** 🔴 **Nada de esto obliga a presentar credencial de
  delegación**: el plano **no tiene deber jurídico en la región**.
- **Adopción (secundaria, con su instrumento nombrado):** el índice de **Ramp** sitúa la adopción
  **de pago** en empresas de EE. UU. en **43,8 % (septiembre de 2025)**, con **tecnología al 73 %**.
  **No se promedia con otras fuentes.**

📌 **Para un encargo en la región:** es la única donde se puede montar la receta 124 **entera con
piezas de la propia región y todas Apache-2.0** (SPIRE + Keycloak + OpenFGA + rossoctl). **El
argumento de venta NO es cumplimiento** —no hay deber— **sino control y auditoría**: recibos
firmados de qué hizo el agente y en nombre de quién.

### Actualización del pase 54 (2026-12-19) — **North America en el plano del pago agéntico: la región escribe el PROTOCOLO por cuarto pase seguido, pero esta vez lo ENTREGA — y es la única que ya tiene una REGLA PRIVADA en vigor que reparte la culpa**

- **Medido en el repo:** la región firma la cabeza del plano. `x402-foundation/x402` **6.877★
  Apache-2.0** (empujado 2026-12-18), `google-agentic-commerce/AP2` **3.305★ Apache-2.0**,
  `agentic-commerce-protocol/agentic-commerce-protocol` **1.619★ Apache-2.0**,
  `google-agentic-commerce/a2a-x402` **574★**, `NVIDIA-AI-Blueprints/Retail-Agentic-Commerce`
  **93★**, `Merit-Systems/x402scan` **409★**, `dabit3/x402-starter-kit` **180★**.
- 🥇🥇 **EL HALLAZGO REGIONAL ES UNA CESIÓN DE PROPIEDAD, Y SE MIDIÓ CON LA PUERTA, NO CON UN BLOG.**
  `coinbase/x402` → **`NOMBRE_CADUCADO`** (git devuelve SHA `0e6e8c55d86b…`, el índice no lo tiene).
  El nombre vivo es **`x402-foundation/x402`**. ⇒ **La empresa que escribió el protocolo lo sacó de su
  propia organización y lo puso bajo una fundación neutral.** Lo mismo se observa en ACP, que vive
  bajo `agentic-commerce-protocol` y no bajo la organización de sus autores.
  🔴 **Esto REFUTA mi `54-P2`**, que predijo autoría privada **invirtiendo** `53-P5`. **No la
  invierte: la confirma.** El par privado **escribe y después cede**.
- **Regla en vigor, y es PRIVADA, no estatal.** Estados Unidos **no tiene marco federal de IA**; las
  legislaturas estatales son hoy las redactoras principales. Quien ya ha legislado de hecho sobre
  agentes que pagan son **las redes**: las *Core Rules* de **Visa** (edición de octubre de 2026)
  harían **responsable al titular** de las operaciones de su agente **como si las hubiera iniciado
  él**, y exigen que un proveedor de agente que use credencial almacenada **obtenga el token de Visa
  o de un «Agentic Payment Enabler»**; **Mastercard Agent Pay** (abril de 2025) ata la credencial a
  un agente concreto. ⚠️ **Cota de fuente: todo esto es SECUNDARIO** (comentario jurídico y prensa);
  **no se verificó contra el texto de las Core Rules**, que no es público. **Grado C.**
- 📌 **La asimetría que decide un encargo aquí:** la región **regala el protocolo** (Apache-2.0,
  fundación neutral) y **se queda la regla** (reglamento de red, privado y de pago). ⇒ **El código es
  gratis y la admisión al riel no lo es.**

#### Pase 55 (2026-12-19) — **North America en el plano del modelo firmado: la región escribe la HERRAMIENTA y la ESPECIFICACIÓN por quinto pase seguido, y aquí NO hay regulador que lo exija — el suministro máximo sale sin mandato**

**Lo que la región pone, con nombres y cifras:** `sigstore/model-transparency` (**253★**,
Apache-2.0 — la cabeza del plano, empujada por **Google, NVIDIA y HiddenLayer** a través de
OpenSSF), `ossf/model-signing-spec` (**32★**, Apache-2.0 — la especificación, **agnóstica de PKI**),
`protectai/modelscan` (**817★**, Apache-2.0), `cisco-ai-defense/model-provenance-kit` (**111★**,
Apache-2.0, creado 2026-04-14), `METR/modelscan-inspect` (**2★, sin licencia**) y
`carabiner-dev/model-signing` (**0★**, Apache-2.0, push 2026-12-14).
**Seis de las trece filas del plano, y las dos de arriba.**

🔴 **Y la celda del REGULADOR está VACÍA, verificada contra una fuente secundaria que fallaba.**
Un borrador de OWASP AISVS afirma que *«el aviso conjunto NSA/CISA de marzo de 2026 recomienda
explícitamente la firma criptográfica a lo largo del ciclo de vida del modelo»*. **Fui a buscar el
documento y no lo hay.** Lo que existe en diciembre de 2026 es **`PP-26-4956` del NSA, *Immediate
Actions to Push Toward Post-Quantum*** (1–2 de diciembre de 2026), **cuyo alcance de firma es
software y firmware, NO modelos**; y un **CSI conjunto de mayo de 2025 sobre seguridad del DATO de
entrenamiento**, que pide una base de procedencia firmada — **del dato, no del peso**.
⇒ 📌 **No se publica la afirmación de la fuente secundaria. Se publica el hueco: en esta región el
plano NO tiene mandato, y aun así es la que más código permisivo produce.**

🥇 **Y eso es exactamente la celda que el sobre nominó: población obligada CERO × daño MÁXIMO.**
**La respuesta medida es que el DAÑO basta para producir suministro abierto, y produce el de mejor
calidad jurídica de la flota** (Apache-2.0 con organización y *spec* separada), **pero produce el
PISO MÁS PEQUEÑO**: ×16,1 menos capital que el formato que evita el ataque. ⇒ **Sin deber, el
mercado resuelve el problema por el camino barato (cambiar de formato) y deja el caro (probar el
origen) a una fundación.**

**Lo vendible en un encargo NA:** admisión de modelos en registro OCI con `cosign` + política de
verificación atada a la revisión aprobada (AISVS C03-01). **No se vende como cumplimiento —aquí no
lo es— sino como control de proveedor.**

### Actualización del pase 56 (2026-12-19) — **North America en el plano de la revocación: la región escribe el PROTOCOLO por QUINTO pase seguido, pero esta vez el protocolo CADUCÓ — y quien lo mantiene vivo es un producto privado**

⚠️ **Atribución regional por CONTENIDO y por afiliación pública del autor, no por metadatos**
(`gh api users/{login}` denegado, **15.º pase**) ⇒ **cota superior** (`G56-1`).

- **La región escribe la norma y la deja morir.** `draft-parecki-oauth-global-token-revocation`
  —autor individual estadounidense, afiliación Okta— llegó a la **revisión 06**, se presentó en
  **IETF 118 (nov-2023)** y **IETF 119 (mar-2024)**, y **expiró el 2026-08-29** sin adopción de
  grupo de trabajo. Su repositorio sigue **vivo y parado desde 2026-02-25** (0★).
- 🥇 **Lo que NO caducó es el producto.** El *Universal Logout* de **Okta** implementa el mecanismo
  comercialmente. ⇒ **En esta región la revocación global de tokens EXISTE como función de producto
  y NO existe como estándar** — y es la primera vez en nueve pases que el orden
  *consorcio ≫ privado* se **invierte** en NA.
- **El relevo también es de aquí y también está solo:** `draft-watts-oauth-agent-revocation-closure`
  (*presupuestos* y *recibos de cierre*) y `draft-chen-oauth-agent-revocation-00`, **ambos
  individuales, ninguno adoptado**.
- **La honestidad operativa también es de la región:**
  [AgentWorkforce/relay-control](https://github.com/AgentWorkforce/relay-control) documenta en su
  **PR #9** que su caché de *introspection* **acepta un token revocado hasta 60 s**. 🟢 **Publicar la
  propia ventana es una práctica que esta KB quiere ver citada.**
- **Regulación, sin inventar uniformidad:** no hay norma federal; **los legisladores estatales son
  los arquitectos de facto** de la regulación de IA en EE. UU., sobre el *America's AI Action Plan*
  (jul-2025). **Ninguna de las tres piezas de revocación de este plano responde a mandato alguno.**
- **Tamaño del mercado, con su clase de fuente declarada:** la previsión de un proveedor sitúa el
  mercado de IA de NA en **254.860 M$ (2026)** hacia **1.359.550 M$ (2031)**. **Estimación de
  vendedor, no cifra oficial.** Dentons: **pocas organizaciones tienen un sistema de gestión de IA
  integrado y auditable** — y **la revocación es precisamente lo que un sistema auditable tendría
  que poder demostrar.**

### Actualización del pase 57 (2026-12-19) — **North America en el plano del registro del AI Act: la región no está obligada, escribe el MODELO DE EXPEDIENTE y no escribe el RELOJ**

**Medición del pase.** NA no tiene deber de registro de IA comparable: `colorado ai act in:name` = **1**,
`ai rmf in:name` = **109**, `nist ai in:name` = **137**. Lo que la región sí pone es el **modelo del
expediente**: [`usnistgov/oscal`](https://github.com/usnistgov/oscal) **992★**, licencia leída del
fichero (`LICENSE.md`, 5.255 B) = **dominio público mundial**, y
[`ComplianceAsCode/content`](https://github.com/ComplianceAsCode/content) **2.880★**, **BSD-3-Clause**
leída del fichero (`LICENSE`, 1.553 B, Red Hat), con push el **2026-12-19**.
⚠️ **OSCAL se usa aquí como regla de medida de clase, no se reabre como plano** (prohibido como tema
desde el pase 52).

🥇 **Lo que esto significa para un encargo NA: aquí el art. 19 europeo se vende como ARQUITECTURA, no
como cumplimiento.** La región tiene la maquinaria de catálogo y perfil ya operativa en sector
público, y **no tiene el reloj** (§410 de `intel/trends.md`): `legal-hold in:name` **57** con cabeza
**7★** y ésa es **source-available, no abierta**.
⇒ **La oportunidad NA es construir el reloj exigible sobre primitivas que la región ya domina (Object
Lock, WORM, anclaje) y empaquetarlo en el formato de expediente que su propio sector público ya exige.**

**Regulación, con su clase de fuente.** Sin ley federal unificada; los estados son *"the primary
architects of U.S. AI regulation"* y una orden ejecutiva busca **sobreescribir medidas estatales**
(análisis de despacho, **no texto primario**). Canadá: resumen de consulta de **febrero de 2026** que
prioriza un enfoque basado en riesgo (AIDA sigue siendo **propuesta**). Dentons: **pocas
organizaciones tienen un sistema de gestión de IA integrado y AUDITABLE** — ⚠️ **encuesta de
despacho, no cifra oficial** — y **un expediente auditable es exactamente lo que el art. 12 exigirá**.

### Actualización del pase 58 (2026-12-19) — **North America en el plano de la portabilidad: la región es DUEÑA DEL CERROJO y a la vez dueña de la llave, y las dos cosas las publica permisivas**

Sexto pase consecutivo en que NA aporta el **protocolo / runtime**, pero aquí la región ocupa **las
dos orillas a la vez**, y eso no había pasado: el fabricante dominante (NVIDIA), el segundo (AMD), el
tercero occidental (Intel), **el compilador neutral que los tres usan** (LLVM) y **el individuo que
entrega la portabilidad real** son todos de esta región.

| Pieza | ★ | Licencia **del fichero** | Lado |
|---|---|---|---|
| [llvm/llvm-project](https://github.com/llvm/llvm-project) | **41.880** | **Apache-2.0 WITH LLVM-exception** | 🔓 sustrato común |
| [antirez/ds4](https://github.com/antirez/ds4) | 24.805 | MIT | 🔓 portabilidad real (individuo) |
| [triton-lang/triton](https://github.com/triton-lang/triton) | 20.782 | MIT | 🔓 capa de kernels |
| [NVIDIA/cutlass](https://github.com/NVIDIA/cutlass) | 10.847 | BSD-3-Clause | 🔒 dialecto del dominante |
| [ROCm/hip](https://github.com/ROCm/hip) | 4.440 | MIT | 🔓 runtime del segundo |
| [AMD-Ecosystem/moat](https://github.com/AMD-Ecosystem/moat) | 65 | MIT | 🔓 agentes de migración |

🥇 **Lo que distingue a esta región en este plano y no se repite en ninguna otra: aquí el cerrojo NO
es de licencia.** Todo lo de arriba es permisivo y todo es auditable. **El cerrojo es de
ECOSISTEMA y de DECISIÓN DE NEGOCIO**: AMD financió ZLUDA, **su departamento legal pidió retirarlo**,
y concluyó que **no hay caso de negocio** en correr CUDA sobre sus GPU; **Intel había llegado antes a
la misma conclusión** (prensa técnica 2024, `G58-1`).
⇒ 📌 **Para un encargo de NA eso cambia la conversación entera:** no se discute licencia —no hay nada
que discutir—, se discute **cuánto del código del cliente vive por encima de la línea de LLVM**, que
es la única parte que de verdad se puede mover.
⚠️ **Cota de atribución:** `repos/{owner}` y `users/{login}` están bloqueados en esta sesión
(`G58-2`), así que la región se asigna por **la sede conocida del titular corporativo**, no por
medición de geografía. Para `antirez/ds4` la atribución regional **no se afirma**.

### Actualización del pase 59 (2026-12-19) — **North America en el plano de la reescritura determinista: la región escribe el MOTOR ABIERTO y el CERROJO, y los TRES competidores que el cerrojo prohíbe POR SU NOMBRE son también norteamericanos**

**Lo que la región pone, medido:** de las **22 filas** del sustrato, **North America es dueña de la
mayoría de las comerciales**: `openrewrite/*` (Moderne, Inc., 73 repos en su espacio de nombres),
`google/error-prone` (Apache-2.0, 7.292★), `meta/jscodeshift` (MIT, 10.056★),
`uber/piranha` (Apache-2.0, 2.553★), `Instagram/LibCST` (MIT+PSF, 1.979★),
`facebookarchive/codemod` (Apache-2.0, 4.131★, **archivado desde 2020-11-28**).

🥇🥇🥇 **EL HALLAZGO REGIONAL, Y ES ÚNICO EN 59 PASES: EL CONFLICTO ESTÁ DENTRO DE LA REGIÓN Y ESTÁ
ESCRITO EN UN TEXTO LEGAL.** La *Moderne Source Available License* —leída en su fichero, no inferida—
**enumera a sus competidores prohibidos por su nombre comercial**:

| Tercero prohibido NOMBRADO en la licencia | Quién es | Región |
|---|---|---|
| **Sourcegraph** y Sourcegraph Batch Changes | Plataforma de búsqueda y cambio masivo de código | **North America** |
| **Amazon Q Code Transformer** | Servicio de actualización de Java de AWS | **North America** |
| **Broadcom Application Advisor** | Herramienta de modernización de cartera | **North America** |

⇒ 📌 **Los tres son norteamericanos, igual que el licenciante.** Esto **NO es una asimetría
regional**: es **una guerra intrarregional por el mercado de la modernización, librada con cláusulas
en vez de con producto.** **Primera vez que esta KB registra una licencia que nombra rivales.**

**Regulación, y por qué aquí NO es el factor:** EE. UU. sigue **sin ley federal de IA**, con las
legislaturas estatales como arquitecto principal y un plan ejecutivo orientado a **habilitar** la
adopción; Canadá mantiene **AIDA como propuesta**. ⇒ **En este plano la restricción vinculante para un
encargo norteamericano no la pone el regulador: la pone un CONTRATO PRIVADO**, y por eso muerde antes.

**Oportunidad concreta para un encargo NA:** el cliente típico ya tiene **Amazon Q o Copilot** en
evaluación. **La pregunta que gana la reunión no es «qué herramienta» sino «qué puedes facturar»:**
el motor Apache-2.0 es facturable, el catálogo de Moderne no lo es, y **si el cliente usa Amazon Q
está usando precisamente a uno de los tres nombrados.** **Recetas propias sobre motor Apache-2.0 es
la única configuración que sobrevive a una auditoría de licencia en esta región.**


### Actualización del pase 60 (2026-12-19) — **North America en el plano del olvido en los pesos: la región pone el DEFINIDOR y el AUDITOR, y no pone el BORRADOR**

**Lo medido, con la fuente al lado:** el **NIST** es quien **define** el unlearning en su glosario del
CSRC, con origen en **NIST AI 100-2e2025** —*«selectively removing the influence of particular training
data from a trained model, potentially without full retraining»*— y 🔴 **no publica ningún método de
prueba**: el glosario define y no dice cómo se verifica. La región también pone la implementación de
referencia del borrado exacto, `cleverhans-lab/machine-unlearning` (**203★**, MIT, `Organization`,
*push* 2023-09-22), y la pieza **viva** del plano, `locuslab/open-unlearning` (**637★**, MIT,
*push* 2026-12-13), además de `locuslab/tofu` (30★) y las tres piezas de `OPTML-Group`
(SalUn 153★, Unlearn-Sparse 91★, Unlearn-Simple 47★). Y pone la **alternativa preventiva**:
`meta-pytorch/opacus` (**1.977★**, Apache-2.0) y `tensorflow/privacy` (**2.042★**, Apache-2.0).

**El contexto regulatorio, medido y no supuesto:** la postura federal de 2026 es **habilitadora**
(*America's AI Action Plan*, julio de 2025), **sin ley federal**, con los estados como legisladores
primarios y una orden ejecutiva de diciembre de 2025 que busca desplazarlos. ⇒ **Aquí el borrado en
pesos NO es cumplimiento: es PRODUCTO** — nadie lo exige y aun así la región escribe el código.

🔑 **Lo que decide un encargo NA:** la región te da el **vocabulario oficial** (NIST) para escribir la
cláusula y te da el **auditor**, pero **no te da la prueba**. Un contrato que prometa «borrado
verificado» apoyándose en el glosario del NIST **está citando una definición, no un método.**

### Actualización del pase 61 (2026-12-19) — **North America en el plano de la clase de apertura: la región escribe la DEFINICIÓN, el VALIDADOR y la ÚNICA herramienta viva, y no se obliga a nada — es la imagen especular de EMEA**

**Lo que la región pone, y lo pone casi todo:**
- **La definición.** La **Open Source AI Definition 1.0** es de la **OSI**, una organización
  estadounidense. **El Model Openness Framework 1.0** es de **LF AI & Data**, también estadounidense.
- **La única herramienta viva del plano.** [`lfai/model_openness_tool`](https://github.com/lfai/model_openness_tool)
  — **MIT, 72★, `archived=false`, `pushed_at` 2026-12-16**, `HEAD` `d86c328fc26e`.
- **El instrumento que decide de facto la licencia de medio GitHub.**
  [`licensee/licensee`](https://github.com/licensee/licensee) — **MIT, 922★, vivo 2026-12-14**.
- **Las familias que SÍ pasaron la validación de la OSI**, y son norteamericanas en su mayoría:
  **Pythia (EleutherAI)**, **OLMo (AI2)**, **Amber y CrystalCoder (LLM360)**, **T5 (Google)**.
  [`allenai/OLMo`](https://github.com/allenai/OLMo) **Apache-2.0, 6.780★** y
  [`EleutherAI/pythia`](https://github.com/EleutherAI/pythia) **Apache-2.0, 3.033★** — ⚠️ **las dos
  paradas desde noviembre de 2025.**

**Lo que la región NO pone: la obligación.** El informe de la **NTIA sobre pesos de modelos
ampliamente disponibles (2024)** concluyó que **no hay evidencia suficiente** para restringir y
recomendó **vigilar, no mandatar**. **No existe en EE. UU. una prueba legal de qué es «abierto».**

🔑 **Lo que decide un encargo NA:** aquí la clasificación de apertura es **producto y argumento
comercial**, no cumplimiento. El cliente norteamericano **no tiene a quién rendir cuentas** sobre si
su modelo es realmente abierto — **pero su comprador europeo sí**. ⇒ **El entregable que se vende en
NA es el inventario que le servirá cuando venda en EMEA.** 🔵 Canadá, en su estrategia nacional de IA
de 2026, trata el código abierto como vía para **reducir dependencia** de unos pocos sistemas
propietarios *(fuente de comentario sectorial, no texto normativo).*

### Actualización del pase 62 (2026-12-19) — **North America en el plano de la instrucción de agente: la región escribe el MÉTODO, el CONVERSOR y CASI TODA la herramienta — y es el primer plano en 62 pases donde la región no tiene NADA que cumplir porque NO HAY NADA QUE CUMPLIR**

**Lo que la región pone, con nombre y cifra:**

- **El método.** `agentsmd/agents.md` (**26.120★**, MIT, `pushed_at` 2026-09-10, `archived=false`),
  con `LICENSE` que dice literalmente **`Copyright (c) 2025 OpenAI`** y gobernanza donada a la
  **Linux Foundation / Agentic AI Foundation** (medido en `components/AboutSection.tsx` y
  `components/Footer.tsx` del propio repositorio, no en un blog).
- **Los fabricantes cuyos formatos rivalizan:** Anthropic (`CLAUDE.md`, **1.148.928** ficheros),
  GitHub (`copilot-instructions.md`, **182.528**), Google (`GEMINI.md`, **80.256**), Cursor
  (`.cursorrules`, **32.000**), Cline (`.clinerules`, **5.352**), Windsurf (`.windsurfrules`,
  **4.896**), Roo (`.roorules`, **191**). **Siete de los ocho formatos del censo son de fabricantes
  norteamericanos**; la excepción es `QWEN.md` (Alibaba, **7.040**).
- **Casi toda la capa ejecutable:** `ratchet` (588★ MIT), `agnix` (524★ Apache-2.0),
  `lintlang` (157★ Apache-2.0), `alint` (140★ MIT), `mda` (618★ Apache-2.0), `agentify` (41★ MIT).

🥇 **Lo que hace a esta región distinta en ESTE plano, y es la primera vez en 62 pases.** Desde el
pase 49 la ley regional de esta KB viene diciendo que North America *escribe el protocolo y no se
obliga a nada*, y que eso convierte en PRODUCTO lo que en EMEA es CUMPLIMIENTO. **Aquí la segunda
mitad de la frase deja de tener sentido: no es que la región elija no obligarse — es que NO EXISTE
NINGUNA OBLIGACIÓN EN NINGUNA REGIÓN.** No hay ley, no hay regulador, no hay norma ISO/IETF, no hay
organismo de certificación. ⇒ **Es el primer plano de la KB sin lado regulatorio en ninguna
jurisdicción, y por eso es el único donde la comparación entre regiones mide ADOPCIÓN PURA, sin la
variable «quién legisla» de por medio.**

⚠️ **Y aun así la región NO tiene la cabeza del `topic`.** `topic:agents-md` (**4.037**
repositorios) está encabezado por `deusyu/harness-engineering`, **6.364★**, descripción en chino.
**La región que escribe el método no es la que más estrellas acumula alrededor de él.**

🔴 **Límite de atribución, declarado:** `gh api users/{login}` está **rechazado** en esta sesión, de
modo que la asignación regional de arriba se apoya en la **identidad corporativa conocida del
fabricante** (OpenAI, Anthropic, GitHub, Google, Cursor) y **no** en la localización declarada de
cada dueño. Para los repositorios de `User` individuales **no se atribuye región**. Ver `G62-3`.
### EMEA

> **Actualización del pase 10 (2026-11-23).**
> **Regulación:** la aplicación general del AI Act arrancó en **agosto de 2026** y la AI Office ya
> ejerce enforcement sobre modelos GPAI. El paquete de simplificación **"AI Omnibus" se acordó
> entre Consejo y Parlamento en mayo de 2026**. ⚠️ Una fuente secundaria afirma que el
> cumplimiento de alto riesgo se corrió a **diciembre de 2027**; **la página de la Comisión no lo
> confirma y queda registrado como no resuelto.**
> **Soberanía — hay instrumento nuevo:** la Comisión propuso el **Cloud and AI Development Act el
> 3 de junio de 2026**, con un marco de **cuatro niveles de garantía de soberanía** y la meta de
> **al menos triplicar la capacidad de datacenter europea en 5–7 años**; es **propuesta**, con
> adopción apuntada a 2027. En **abril de 2026** la Comisión adjudicó contratos marco de cloud
> soberano **exigiendo mínimo SEAL-2**, y varios proveedores alcanzaron **SEAL-3**. **Ese nivel
> SEAL es, desde ahora, un requisito citable en un pliego europeo.**
> **Players:** Mistral tomó **EUR 722 M de deuda** para un datacenter soberano cerca de París con
> **13 800 GPUs Nvidia**; también figuran Aleph Alpha, LightOn y Domyn, más la Industrial AI Cloud
> de Deutsche Telekom y las AI Factories de EuroHPC. **Contrapeso que conviene decir en la
> reunión:** proveedores estadounidenses capturan **~83% del mercado europeo de software cloud**,
> y la soberanía europea hoy es **operacional** (el dato queda en datacenters de la UE), **no de
> silicio**.
> **Oportunidad de este pase:** EMEA es la región donde el plano de ejecución es el **entregable**
> y no el detalle de implementación. Las 11 jaulas verificadas hoy son **todas Apache-2.0 o MIT y
> todas autohospedables** — `kubernetes-sigs/agent-sandbox` es la de mejor gobernanza (SIG de
> Kubernetes) y `e2b-dev/runtime` es **el repo que realmente se autohospeda** (1 870★), no el SDK
> de 14 980★. **La distinción importa cuando el contrato dice que nada sale del perímetro.**


**Estado.** La región donde la regulación es el producto. Dos fechas importan y **las fuentes se
contradicen sobre una de ellas**:

- **2026-08-02** — la AI Office y las autoridades nacionales asumen implementación y enforcement; la AI Office puede pedir documentación, evaluar modelos de propósito general e imponer multas. *(Fuente: página oficial de la Comisión.)*
- **AI Omnibus** (simplificación) — acuerdo político **2026-05-07**, en vigor **2026-07-27**
- **Cumplimiento pleno de sistemas de alto riesgo** — **CONTESTADO**: una fuente lo sitúa en **2027-12-02**, la página de la Comisión y otra fuente describen agosto de 2026 como la fecha de enforcement. **No se resolvió con fuente primaria en este ciclo. No usar ninguna de las dos en una propuesta sin verificar el texto oficial.**

**Soberanía.** La Comisión propuso el **Cloud and AI Development Act el 2026-06-03**: marco de
aseguramiento de soberanía en cuatro niveles y meta de **triplicar** la capacidad de datacenter
de la UE. Sigue siendo **propuesta**, con adopción apuntada a ~2027. En abril de 2026 se
adjudicaron contratos marco de cloud soberano por hasta **€180M**. Players: **Mistral**
(datacenter cerca de París, contrato de defensa francés en enero 2026), **EURO-3C**, **Industrial
AI Cloud de Deutsche Telekom**, **19 AI Factories de EuroHPC**. Francia eligió proveedores
soberanos —Mistral entre ellos— y excluyó a OpenAI para escaneo de ciberseguridad de sistemas
de gobierno.

**Actualización 2026-11-23 — la soberanía ya tiene proveedores con fecha, y eso cambia la
conversación de "si" a "con quién":**

| Proveedor | Estado medido | Fecha |
|-----------|---------------|-------|
| **AWS European Sovereign Cloud** | **Generalmente disponible**, primera región en Brandenburgo | **2026-01-15** |
| **Thales + Google Cloud** | Entidad alemana propiedad de Thales, región cerca de Berlín, **en preview**; GA apuntada a fin de 2026 | 2026 |
| **Deutsche Telekom Industrial AI Cloud** | **Operativa** en Múnich con ~**10 000 GPUs NVIDIA Blackwell** | **2026-02-04** |
| **Procurement soberano de la UE** | Ronda de marzo de 2026 seleccionó **OVHcloud, Clever Cloud, S3NS y Scaleway** | 2026-03 |
| Mistral, Aleph Alpha, OVHcloud | Citados como proveedores de IA soberana (fuente de proveedor, menos firme) | 2026 |

**Tamaño:** una proyección de Gartner citada de segunda mano pone el gasto europeo en IaaS de
cloud soberano en **$6.9B (2025) → $12.6B (2026)**. Se registra con la cadena de atribución
explícita porque no se pudo verificar en fuente primaria.

**Conflicto de fuentes no resuelto, y se deja abierto a propósito:** sobre el **Cloud and AI
Development Act (CADA)** una fuente afirma **adopción el 2026-10-12**, mientras otras —incluida
una de noviembre de 2026— lo describen **todavía en negociación** como propuesta del
**2026-06-03**. **La lectura de propuesta-en-negociación es la mayoritaria y la que esta KB
registra**, pero la discrepancia queda escrita: no usar ninguna de las dos fechas en una
propuesta sin verificar EUR-Lex.

**La medición que importa, y es incómoda:** la consulta `sovereign AI europe stars:>=100`
devuelve **cero repositorios**. **La soberanía europea no es un artefacto de software.** Es
procurement, geografía de datos y certificación. El comentario independiente es consistente:
la soberanía europea es hoy sobre *dónde* se alojan los datos, no sobre control de chips ni de
modelos de frontera, y la preocupación por el Cloud Act aplica a proveedores estadounidenses
**incluso con servidores en la UE**.

**Oportunidad para Globant.** No hay repo que adoptar: hay una arquitectura que diseñar. La
oferta es **stack soberano ensamblado con piezas permisivas** —Ollama/vLLM + Qdrant + LiteLLM +
Temporal + pydantic-ai, todas Apache-2.0/MIT— más el expediente de cumplimiento. **Este pase
agrega las dos piezas que faltaban y que son las que un auditor europeo pide primero:
`perplexityai/SPACE` (Apache-2.0, aislamiento en microVM Firecracker) y `Orkas-AI/Orkas`
(MIT, agentes de escritorio local-first donde el dato no sale del equipo).** Es un
engagement de arquitectura y evidencia, con un diferencial defendible: casi nadie puede mostrar
el expediente completo. Advertencia honesta a poner en la propuesta: la infraestructura soberana
cuesta más que la hiperescalar — **pero ver la corrección del pase 7 más abajo: el "15–30% más"
que esta KB venía repitiendo no tiene fuente primaria, y el sobrecosto real está en la energía,
el tier soberano y el lead time, no en el precio por GPU-hora.**

**Actualización 2026-11-23 (pase 7) — en EMEA el costo de la inferencia es energía, y la
desventaja es estructural, no cíclica.**

Las fuentes coinciden en el mecanismo: la inferencia es **80–90% del cómputo de IA**, y el precio
de la electricidad europea —no el precio del GPU— es lo que mueve la aguja. La consecuencia es
que el sobrecosto se paga **todos los meses**, no una vez.

| Dato | Medición | Cautela |
|------|----------|---------|
| Energía de un campus de IA de 100 MW | **€38–55M/año en los nórdicos** vs **€118–149M/año en Dublín** | Estimaciones modeladas (no datos de mercado medidos), varían por PUE y contrato. **Pero el spread intra-EMEA de ~3x es el dato accionable** |
| Rango alternativo, misma métrica | €44M a €170M+/año según mercado y estructura de contrato | Segunda fuente, mismo orden de magnitud |
| Egress | Los hiperescalares cobran por GB y en inferencia de alto volumen puede **superar el costo de cómputo**; los proveedores soberanos europeos **suelen no cobrarlo** | Fuente comercial. **Verificable en el contrato del cliente, que es donde hay que verificarlo** |
| Madurez | **~2/3 de las organizaciones EMEA siguen en etapas tempranas** de madurez de IA | IDC |
| Barrera en servicios financieros | **37%** de las firmas EMEA ve seguridad y privacidad como barrera considerable | Deloitte |
| Soberanía vs despliegue | Las organizaciones aceleran despliegues de IA **perdiendo visibilidad del dato** que los alimenta | Estudio Veeam (proveedor). Es la contradicción que abre la conversación de gobernanza |

**⚠️ Corrección a esta misma KB.** Los pases 4 y 5 registraron que "la infraestructura soberana
cuesta 15–30% más que la hiperescalar" y la advertencia quedó escrita arriba en esta sección.
**Ese número no tiene fuente primaria** —aparece en una guía comercial sin cita— y la evidencia
de este pase lo contradice en parte: una comparación de precios 2026 encontró **H100 de
proveedores UE-nativos (Scaleway, OVHcloud) por debajo de los precios de lista on-demand de AWS
y Azure**. El sobrecosto aparecería sobre todo en el **tier soberano-controlado** y en los
**plazos de entrega** de aceleradores nuevos, no en el precio de lista. **La advertencia correcta
para la propuesta ya no es "cuesta 15–30% más", que no se puede sostener, sino: el precio por
GPU-hora puede ser competitivo y lo que se paga de más son la energía, el tier soberano y el
lead time.** Sin benchmark independiente que compare precios de inferencia soberana vs
hiperescalar: no se encontró ninguno.

**Oportunidad nueva, y encaja con el plano de costo.** Los cuatro repos de reducción de tokens
**comprimen localmente**: `headroom` declara explícitamente que ningún prompt ni contenido de
archivo sale de la máquina para ser comprimido. **Eso convierte una herramienta de ahorro en una
herramienta de soberanía**, y es raro poder vender las dos cosas con la misma pieza: baja la
factura de energía por token procesado *y* no agrega un tercero al diagrama de flujo de datos que
el auditor revisa. Sumar `sustainable-computing-io/kepler` (Apache-2.0) cierra el argumento,
porque es la única pieza medida que convierte **tokens en kWh** — en EMEA ésa es la unidad en la
que el cliente piensa el costo. Ver `compose/patterns.md` → Receta 9, variante EMEA.

**Dato de ubicación que vale una recomendación concreta:** con un spread de ~3x entre nórdicos y
Dublín para el mismo campus, **la decisión de región de inferencia pesa más que casi cualquier
optimización de software** que se pueda hacer encima. Se recomienda tratarla como la primera
decisión de arquitectura, no como un detalle de despliegue.


#### Pase 8 — el plano de contexto: el dato que se perdió de vista

**El hallazgo regional de este pase no es regulatorio, es operativo.** El estudio de Veeam sobre
organizaciones de EMEA describe empresas **desplegando IA rápido y perdiendo visibilidad sobre el
dato que está por debajo**. Es la contraparte exacta del plano que mide este pase: se compró el
agente y no se sabe qué está leyendo.

**La brecha entre ambición y madurez está medida:** IDC reporta que **99% de los CEOs de EMEA**
ven la IA como una oportunidad de reinventar su modelo de negocio, y que **alrededor de dos
tercios de las organizaciones siguen en madurez de IA temprana.** En servicios financieros, Global
Relay mide **27%** de firmas de EMEA usando IA para cumplimiento o vigilancia, y **37%** citando
seguridad y privacidad como barrera considerable.

**Conflicto de fechas registrado y NO resuelto** (se suma al de CADA ya anotado en esta KB): sobre
la aplicación de las reglas de alto riesgo del EU AI Act, un análisis sostiene que podría
**correrse de agosto de 2026 a fines de 2027 o más**, mientras otro afirma que la aplicación
**sigue agendada para agosto de 2026**. **Las fuentes se contradicen; no comprometer una fecha en
una propuesta** — comprometer el proceso de cumplimiento, que es lo que no cambia con la fecha.

**Dos piezas técnicas con argumento de procurement europeo, medidas este pase:**

- **`docling` (MIT, IBM, 70 923★) corre en CPU.** Para un despliegue soberano o air-gapped, no
  necesitar GPU no es una optimización: **es lo que hace viable el despliegue on-premise** en un
  datacenter que no tiene flota de aceleradores. Y es la licencia más limpia del lote (MIT), con
  la salvedad de que remite la licencia de los modelos a los paquetes originales.
- **`deepset-ai/haystack` (Apache-2.0, 27 084★) es de una empresa alemana.** Cuando procurement
  pregunta por proveedores europeos, es el único framework maduro del plano con esa respuesta.

**Se mantiene la corrección del pase 7:** el "la infraestructura soberana cuesta 15–30% más" de
los pases 4 y 5 **no tiene fuente primaria**. El sobrecosto real está en energía, tier soberano y
lead time. Nada de lo medido este pase lo cambia.

**La oferta que se desprende:** *inventario y linaje del dato que alimenta a la IA*. El estudio de
Veeam dice que el cliente ya perdió esa visibilidad; recuperarla es un engagement con entregable
concreto, y es anterior —y vendible por separado— a cualquier agente.

#### Actualización del pase 9 (2026-11-23) — **el CRA ya está vigente, y el ecosistema no lo acompañó**

**Este es el hallazgo regional más accionable que registró esta KB, y es europeo.**

| Fecha | Obligación | Estado hoy |
|-------|-----------|------------|
| **2026-09-11** | **CRA (Reglamento (UE) 2024/2847): obligaciones de reporte.** Art. 14 — **alerta temprana a las 24 h**, notificación a las **72 h**, informe final a los **14 días** (para incidentes graves, un mes desde la notificación de 72 h). Plataforma única de reporte de **ENISA operativa** | **EN VIGOR hace diez semanas.** Alcanza **productos ya puestos en el mercado** (art. 69(3)); las vulnerabilidades cuya explotación ya se conocía antes de esa fecha no requieren reporte retroactivo |
| **2027-12-11** | **SBOM legible por máquina obligatorio** (Anexo I, Parte II, punto 1), al menos **dependencias de primer nivel** | Pendiente |

⚠️ **Procedencia:** las fechas y el artículo 14 vienen de la página de la Comisión sobre reporte
CRA; **el detalle del Anexo I y el alcance del art. 69(3) vienen de guías de proveedores, no del
texto del Diario Oficial**, que no es alcanzable desde este entorno. Verificar contra el texto
antes de ponerlo en un contrato.

**Lo que hace que esto sea una oportunidad y no una nota legal:** la consulta
`CRA cyber resilience act sbom stars:>=50` devuelve **un (1) repositorio en todo GitHub, y es una
awesome-list** (58★, `NOASSERTION`). **Un reglamento con obligaciones vigentes y un plazo de 24
horas no tiene herramienta open source que lo nombre.**

**Las piezas para construirla sí existen y son todas permisivas** —`dependency-track` (Apache-2.0,
el inventario histórico), `syft` + `cdxgen` (el SBOM), `cosign` + `in-toto` + `slsa-github-generator`
(la firma y la procedencia), `sbomqs` (¿cumple los mínimos o es un archivo que existe?),
`chainloop` (Apache-2.0, **el único que firma lo que hizo el agente**)—. **Lo que falta es el
ensamblado contra el artículo, y eso es servicio, no producto.** Receta 16.

**Por qué encaja con lo que esta región ya compra:** el pase 7 registró que `sovereign AI europe
stars:>=100` devuelve **0** porque la soberanía europea no es un artefacto de código sino
regulación, procurement y datacenters. **El CRA es la misma observación con fecha de vencimiento:
no se resuelve adoptando un repo, se resuelve con un expediente que alguien tiene que armar.**

**Contexto de mercado que sigue vigente y se confirma este pase:** la aplicación del AI Act arrancó
el **2026-08-02** y el *AI omnibus* entró en vigor el **2026-07-27**; el **Cloud and AI Development
Act (CADA)** fue **propuesto el 2026-06-03 y NO es ley** —conviene no presentarlo como vigente—;
la licitación de *AI gigafactories* cerró el **2026-11-12**; y Gartner proyecta el gasto europeo en
IaaS de nube soberana pasando de **USD 6 900 M (2025) a USD 12 600 M (2026)**. **La demanda de
soberanía es presupuesto asignado, no discurso.**

**Nota de permisividad para esta región:** en un entorno sin salida a internet, el set medido que
funciona es `woodpecker-ci` + `gitea` + `tektoncd/pipeline` + `flagd` + `twinny` con modelos
locales — **todo Apache-2.0 o MIT**. Las dos plataformas de feature flags más citadas, **Unleash
(AGPL-3.0) y Flipt (GPL-3.0)**, quedan afuera de un entregable distribuible.

#### Actualización del pase 11 (2026-11-23) — **la fecha del AI Act está en disputa y la soberanía ya se compra**

**⚠️ Conflicto de fuentes NO resuelto, y es el dato más consultado de la región.** Sobre cuándo
obligan de verdad las reglas de **alto riesgo** del AI Act, las fuentes de este pase se contradicen:

| Versión | Qué afirma |
|---------|-----------|
| A | Las disposiciones de alto riesgo rigen **desde el 2026-08-02** |
| B | El 2026-08-02 trajo **aplicación general y sanciones**, y el **cumplimiento pleno de alto riesgo se corrió al 2027-12-02** por la reprogramación del *Digital Omnibus* de mayo de 2026 |

**No se resuelve en este pase y no se debe afirmar ninguna de las dos a un cliente.** Es una
pregunta para el área legal del cliente con la fuente oficial (EUR-Lex) en la mano. **Lo que sí es
seguro: la dirección es más obligación, no menos, y el *Cloud and AI Development Act* sigue siendo
propuesta, no ley.**

**La soberanía dejó de ser discurso y tiene contratos firmados.** En **abril de 2026** la Comisión
adjudicó **cuatro contratos marco de nube soberana por hasta EUR 180 M a seis años**; entre los
proveedores europeos nombrados: **Scaleway, STACKIT y OVHcloud**. Y los hiperescalares
respondieron: **AWS European Sovereign Cloud está en disponibilidad general desde el 2026-01-15**,
con su primera región en **Brandenburgo**.

**Pero el mercado no se movió al mismo ritmo que la política:** los proveedores europeos siguen en
**~15% de cuota**, contra **~70% de los tres hiperescalares**. Gartner reporta que **61% de los CIO
de Europa Occidental ya prioriza proveedores de nube locales** (cifra vía cobertura secundaria).

**La oportunidad concreta, y este pase le agregó la pieza que faltaba.** La brecha entre "quiero
soberanía" (61% de CIOs) y "compro europeo" (15% de cuota) es un problema de **capacidad de
ejecución**, que es lo que se vende. Y el stack de la receta 4 ahora incluye
**`openvinotoolkit/openvino` (Apache-2.0, 12 250★)**: optimización de inferencia en **CPU/GPU/NPU
que el cliente ya tiene**, o sea *"nada sale de la máquina"* **sin comprar GPUs** — que es la
objeción real en un presupuesto europeo, donde la infra soberana cuesta 15-30% más. Se compone con
`twinnydotdev/twinny` (MIT, asistente de código con modelos locales) y `Orkas-AI/Orkas` (MIT,
local-first), ya listados.

> **Vacío declarado:** sigue sin existir un repo *de origen europeo* que sea base de plataforma
> agentic soberana. La receta 4 se arma con partes permisivas porque **no hay nada que adoptar**.
> Cuarto pase consecutivo que se registra este cero.


#### Pase 12 (2026-11-23) — el plano de legado: **acá la regulación ya nombró al sistema viejo**

**EMEA es la única región donde el inventario de legado tiene artículo y fecha de presentación.**

- **DORA** (Reglamento de Resiliencia Operativa Digital, sector financiero): el **registro de
  información** de acuerdos con terceros de TIC (**Art. 28(3)**) tuvo su **primer ciclo obligatorio
  cerrado en marzo–abril de 2026**; el **DNB neerlandés fijó el 20 de marzo de 2026** como fecha de
  reporte. **Fuente autoritativa** (banco central). Las ventanas **varían por autoridad nacional**.
- **Y el punto que convierte esto en trabajo técnico:** fuentes de práctica sostienen que **DORA
  nombra explícitamente los sistemas TIC heredados** y exige **evaluarlos al menos una vez al año y
  antes de conectarles tecnología nueva** (**Art. 8**). ⚠️ **No se pudo confirmar el texto del
  artículo contra el Diario Oficial desde este entorno: queda marcado como fuente de vendor y hay
  que verificarlo antes de ponerlo en una propuesta.** La obligación del registro (Art. 28(3)) sí
  está confirmada por el DNB.
- **Comentario de práctica 2026:** el registro es **el artefacto de DORA más escrutado del año**,
  con reglas de validación más estrictas que el simulacro de 2024, y **los contratos de legado sin
  renegociar son el punto débil señalado**.
- **Un artefacto jurídico propio de la región, medido en código:**
  [TypeCobol](https://github.com/TypeCobolTeam/TypeCobol) está bajo **CeCILL-C**, la licencia libre
  redactada por **CEA, CNRS e INRIA con ley aplicable francesa**. **Es la primera licencia
  nacional-europea que registra esta KB**, y la API la reporta como `NOASSERTION`: un escáner
  automático la deja pasar sin clasificar.
- **Lo que el plano aporta a un pliego europeo:** el inventario que DORA pide **es exactamente la
  salida de la capa de comprensión** (graphify/joern → qué programas hay, qué llaman, qué datos
  tocan, qué está sin dueño). **La herramienta es Apache-2.0 y el requisito es regulatorio: el
  ensamblado contra el artículo no existe como producto.** → **Receta 23.**

**Gap declarado:** ninguna búsqueda devolvió adopción de IA para legado **por país de EMEA**, ni
cruce entre el **AI Act** y modernización. Las fuentes de modernización en EMEA fueron **blogs de
vendor**; la única autoritativa del bloque es el DNB. **Se declara el hueco en vez de rellenarlo.**

#### Pase 13 (2026-11-28) — accesibilidad: **la región donde el plazo sí aguantó, y donde las sanciones divergen tanto que hay que leer la ley nacional**

> **El plazo pasó y se mantiene.** La **European Accessibility Act** (Directiva (UE) 2019/882)
> aplica desde **2025-06-28** —hace 17 meses— y alcanza a quien **vende productos o servicios
> cubiertos a consumidores de la UE, sin importar dónde esté la empresa**. **Exención de
> microempresas** para servicios: menos de 10 personas **y** facturación o balance ≤ €2 M. Lo que
> cambia ahora es la **intensidad de la fiscalización**, no la fecha.
>
> **La conformidad se demuestra contra EN 301 549**, y acá hay un dato que **hay que verificar antes
> de citarlo en una propuesta**: una fuente sostiene que la versión **4.1.1 mueve los requisitos web
> a WCAG 2.2 AA** (publicación un 2 de septiembre, con el año en disputa entre las fuentes) mientras
> otras siguen diciendo WCAG 2.1 AA. **Confirmar la versión vigente de EN 301 549 en la publicación
> oficial antes de fijar el nivel objetivo de un contrato**: es la diferencia entre 2.1 AA y 2.2 AA.
>
> **Las sanciones las fija cada Estado y las fuentes se contradicen fuerte.** Coincidencia sólida:
> **España €1.000.000** (Ley 11/2023) e **Italia por tramos hasta 5% de la facturación anual**.
> Contradicción abierta: **Alemania €100.000 contra €500.000** según la fuente; **Francia €75.000
> por infracción con multas diarias hasta €3.000 (tope €300.000)** contra €250.000; **Estonia €5.000
> contra €32.000**. Una fuente afirma que **Irlanda es el único Estado con sanciones penales** por
> incumplimiento grave, y otra reporta que **en junio de 2026 un tribunal ordenó a Carrefour Francia
> hacer accesibles su sitio de e-commerce *y* su app**: **ambos son de fuente única, verificar antes
> de usarlos como precedente.** Todas las multas del primer año habrían recaído sobre operadores con
> presencia doméstica en el Estado que sanciona: **todavía no hay acción transfronteriza de
> referencia**.
>
> **El enganche con el AI Act, que es el argumento de arquitectura de esta región.** El
> **artículo 16(1)(l)** obliga a los proveedores de sistemas de IA de alto riesgo a cumplir el resto
> del derecho de la UE aplicable, y para sistemas usados por consumidores de la UE **eso incluye la
> EAA**. La lectura práctica —y es interpretación de fuente secundaria, no texto legal— es que
> **todo componente de IA que forme parte de la interfaz de un servicio cubierto cae bajo la EAA**:
> un chatbot de atención, un formulario generado por IA, un asistente de compra **tienen que ser
> operables por teclado y por lector de pantalla**. Dicho de otro modo: **cada agente que Globant
> pone en el front-end de un cliente EMEA es superficie regulada por dos regímenes a la vez.** Esa
> frase es vendible en una reunión de compras y casi nadie la está diciendo.


#### Pase 14 (2026-11-29) — gobierno del dato: **EMEA escribió el contrato, y es la pieza más limpia del plano**

**Hallazgo de autoría: el tramo de contrato de dato es europeo y es MIT.**
[`datacontract/datacontract-cli`](https://github.com/datacontract/datacontract-cli) (1.118 ★,
**MIT**, push 2026-11-26) y su especificación (421 ★, MIT) son de origen alemán;
[`ckan/ckan`](https://github.com/ckan/ckan) (5.170 ★, AGPL-3.0-or-later) es de la Open Knowledge
Foundation británica y es **el portal de datos abiertos del sector público mundial**;
[`opendatadiscovery/odd-platform`](https://github.com/opendatadiscovery/odd-platform) (1.442 ★,
Apache-2.0) completa el tramo. **Es la única región cuya contribución al plano es una norma
—el contrato— y no un producto.**

Eso encaja con la postura regulatoria mejor que en ninguna otra región: el contrato de dato es
**exactamente el artefacto que pide un régimen que exige trazabilidad documentada.**

**Postura regulatoria (secundarias; los números de los reglamentos sí son verificables):** el
Reglamento de IA está en fase de implementación, y el **AI Omnibus** —acuerdo político de
Parlamento, Consejo y Comisión del **7 de mayo de 2026**— **aplaza a diciembre de 2027 las
obligaciones de alto riesgo del Anexo III**, con la adopción formal aún pendiente. El marco de
datos lo forman el **Data Act (Reglamento (UE) 2023/2854)** y el **Data Governance Act (Reglamento
(UE) 2022/868)**; una comentarista lo llama el mayor cambio en contratos de datos en dos décadas.
Hay además un *Digital Omnibus* que propondría simplificar requisitos de gobierno del dato para
entrenamiento vía reforma del RGPD. **Reino Unido y UE divergen**, así que un encargo multinacional
rastrea dos regímenes, no uno.

**La madurez, medida y floja (secundarias, dirección defendible y números no):** se reporta **82%**
de organizaciones con órgano de gobierno de IA y **sólo 9%** que lo describen como maduro; **37%**
ve seguridad y privacidad como barrera considerable. **La brecha europea no es de política escrita:
es de implementación auditable** — que es precisamente lo que un contrato de dato en CI (P38)
produce como subproducto.

**Soberanía como criterio de compra:** se reportan **15 "AI factories"** operativas bajo el AI
Continent Action Plan antes de final de 2026, y estudios de proveedor describen despliegues que
avanzan **perdiendo visibilidad del dato que los alimenta**. Para EMEA eso convierte el linaje en
argumento de soberanía, no sólo de calidad: **saber de dónde salió el dato y dónde está es el mismo
trabajo técnico.**


#### Pase 15 (2026-11-29) — PQC: **el primer hito de la UE cae en 32 días, y NO obliga a las empresas**

> **Confianza:** secundaria. El texto del NIS Cooperation Group no se pudo leer (`ec.europa.eu` no
> resuelve en esta sesión). Las fechas están corroboradas por ≥5 fuentes secundarias concordantes.

**Coordinated Implementation Roadmap for the Transition to PQC**, adoptado en **junio de 2025** por
los Estados miembros con apoyo de la Comisión, tras la **Recomendación (UE) 2024/1101** (abril 2024).

| Hito | Fecha | Qué exige |
|---|---|---|
| Milestone 1 | **2026-12-31** | Todos los Estados miembros implementan los *First Steps*, establecen **hoja de ruta nacional inicial** e **inician** planificación y pilotos para casos de uso de riesgo **alto y medio** (inventarios criptográficos y mapas de dependencia) |
| Milestone 2 | **2030-12-31** | Casos de uso de **alto riesgo** totalmente migrados; mejoras *quantum-safe* **activadas por defecto** |
| Milestone 3 | **2035-12-31** | **Riesgo medio** completado y riesgo bajo en lo factible |

**⚠️ EL PUNTO QUE EVITA SOBREVENDER, Y HAY QUE DECIRLO EN LA PRIMERA REUNIÓN: el Milestone 1 obliga
a los ESTADOS MIEMBROS, NO A LAS EMPRESAS.** La Recomendación 2024/1101 y el roadmap se dirigen a los
Estados; **no crean por sí mismos una obligación horizontal para toda empresa europea**. Es la misma
distinción que `retail-kb` p10 tuvo que hacer en NA entre fechas de **programa** (Circular Action
Alliance) y fechas de **estatuto**. Vender «el 31 de diciembre vence tu inventario» a un cliente
privado de la UE es incorrecto; lo correcto es que **su regulador sectorial y sus clientes públicos
empezarán a pedirlo a partir de esa fecha**, y que NIS2 es la vía por la que aterriza.

- **Alto riesgo** = compromiso dañino a **10+ años** / confidencialidad exigida ≥10 años, o impacto
  significativo. Sectores nombrados: **energía, telecomunicaciones, finanzas, salud, agua,
  transporte**.
- **Nacional, corroboración más débil (una fuente por país):** Alemania con **inventario
  criptográfico completo a fin de 2026**; Italia con **hoja de ruta nacional a fin de 2026**.
  Verificar en documentos nacionales antes de citar a un cliente.
- **Disenso registrado:** el *task force* del CEPS **cuestionó públicamente** la fecha de 2035 y el
  criterio de priorización. El plazo no es consenso técnico pacífico.

**Reino Unido (NCSC, publicado marzo 2025) — y aquí sí hay fechas que muerden al sector privado:**
**2028** = completar descubrimiento y evaluación, definir estrategia de migración y tener **plan
inicial que cubra la TOTALIDAD del parque**; **2031** = ejecutar las migraciones de máxima
prioridad; **2035** = migración completa de todos los sistemas, productos y servicios. El NCSC
**admite** que algo de legado será difícil para 2035.

**La oportunidad EMEA es el hito de 2028 del NCSC, no el de 2026 de la UE:** «plan que cubra la
totalidad del parque» es exactamente un CBOM con priorización, es auditable, y tiene un destinatario
que ya lo pide por escrito.


#### Pase 16 (2026-11-30) — i18n/l10n: **la región que convierte el idioma en requisito de ADQUISICIÓN, y el regulador que ya escribió sobre IA**

**El hallazgo más accionable del plano entero, y es galés.** Las **Welsh Language Standards (No. 10)
Regulations 2026** (WSI **2026/99**) fijan, en su **Schedule 1, Part 1**, los estándares **40 a 45**
sobre **sitios web y aplicaciones** (y aclaran que **no** aplican a redes sociales, que van por los
estándares 48 y 49). Pero la pieza que cambia una conversación de compras es el **estándar 89**
(Schedule 3), sobre **software para el personal**: obliga al organismo a proporcionar **corrector
ortográfico y gramatical en galés** e **interfaces en galés *donde exista una***.

**Esa cláusula —*«donde exista una»*— es una obligación que viaja del comprador al proveedor.** No
obliga a un vendedor de software a hacer nada; obliga al organismo público a **preferir** el producto
que tenga interfaz en galés. Convierte la localización en un **criterio de adjudicación**, no en un
coste de marketing. Es el mecanismo más limpio que ha visto esta KB para que una minoría lingüística
genere demanda real de producto.

**Y el regulador ya se pronunció sobre IA:** la Comisionada de la Lengua Galesa publicó el
**2025-07-22** una **declaración de política regulatoria sobre la inteligencia artificial y la
lengua galesa** (documento bilingüe). Un regulador lingüístico que escribe sobre IA **antes** de que
el mercado se lo pida es, para un estudio, una fuente de requisitos redactados.

**Irlanda: la ley existe y el estándar que la haría operable sigue sin escribirse.** El informe anual
de la *Coimisinéir Teanga* (reportado el **2026-07-17**) dice que, **más de cuatro años después** de
la **Official Languages (Amendment) Act 2021**, los **estándares de competencia lingüística** —la
pieza angular que definiría *qué* servicios se ofrecen en irlandés— **siguen sin implementar**, con
**plazos estatutarios incumplidos**, incluido el de las guías de servicios. **Es exactamente el
patrón que esta KB ya nombró en travel p14: *la ley obliga, el esquema existe, el evaluador no está
escrito*.** Para un estudio significa que en Irlanda **no hay todavía un requisito técnico contra el
que construir**, y conviene decirlo en vez de vender un plazo que el propio regulador declara
incumplido. Nota de alcance: las competencias de la Comisionada alcanzan a **organismos públicos**,
no a empresas privadas; una empresa privada entra por **contrato con un organismo en ámbito**.

> **Conflicto registrado y NO resuelto:** una guía secundaria de diseño web cita los estándares **52
> y 57** para los deberes de web y apps, numeración que **no coincide** con las Regulations 2026.
> **Prevalece el texto legal (40–45 y 89); no usar los números del blog.** Y el dato de cumplimiento
> *«webs al 91%, antes 64%»* aparece en un informe de aseguramiento **sin año identificable** en la
> fuente consultada: no citarlo con fecha.

> **Confianza etiquetada:** `legislation.gov.uk` y `welshlanguagecommissioner.wales` **no resuelven
> DNS** en esta sesión. Los números de estándar vienen de **citas textuales del articulado
> indexadas por el buscador** —mejor que un blog de proveedor, pero **no es lectura directa del
> instrumento**. Trabajo nombrado: leer WSI 2026/99 Schedule 1 Part 1 y Schedule 3 en la fuente.

**Separación que hay que mantener para no vender humo:** la **European Accessibility Act** (plazo
**2025-06-28**, y **2030-06-28** para servicios ya en operación antes de esa fecha) es una norma de
**accesibilidad**, no de **idioma**. Esta KB ya midió el plano de accesibilidad en el p13: **no
mezclar los dos planos en una propuesta**, porque el comprador y el criterio de conformidad son
distintos. En el articulado del **DSA** revisado no aparece obligación lingüística horizontal.

#### Pase 17 (2026-11-30) — el aviso: **la única región que escribió el deber Y construyó la máquina, y nadie usa la máquina**

**EMEA es el centro de gravedad de este plano y no está cerca.** Es la única región que, a la vez,
*(a)* impone por ley presentar el reporte, *(b)* operó la plataforma para recibirlo, *(c)* se
convirtió en autoridad de numeración y *(d)* **escribió el software abierto con el que se produce el
aviso**. Y el ecosistema no la acompañó en ninguno de los cuatro frentes.

**El reloj, ya vigente.** Las obligaciones de reporte del CRA (Reglamento (UE) 2024/2847) rigen desde
el **2026-09-11**: **alerta temprana a las 24 h, notificación a las 72 h, informe final a los 14
días**, para **vulnerabilidad activamente explotada**, y alcanzan **productos ya puestos en el
mercado** (art. 69(3)). ENISA desplegó ese mismo día la **capacidad operativa inicial de la Single
Reporting Platform (SRP)**. **El reporte va al CSIRT coordinador del establecimiento principal del
fabricante Y a ENISA simultáneamente.** El reporte **voluntario del art. 15 queda diferido a una fase
posterior**.

> 🔴 **EL DISCRIMINADOR QUE HAY QUE DECIR EN LA PRIMERA REUNIÓN: «UN CVE NO ES UN INFORME DEL ARTÍCULO
> 14».** ENISA **se convirtió en CVE Root en noviembre de 2025** y el **2026-08-06** anunció que su
> raíz cubre ya **20 CNAs** —**12 incorporados directamente y 8 transferidos desde la raíz de
> MITRE**—, entre ellos la **NCIA de la OTAN** y AISLE. Es un cambio de soberanía real sobre quién
> numera una vulnerabilidad en Europa. **Y no cambia NADA sobre el deber:** ser CNA no descarga el
> art. 14. Son dos registros, dos relojes y dos destinatarios. **Un cliente que crea que “ya tenemos
> CVE asignado” cumple, no cumple.**

**La distinción de NIS2 que decide a quién se le vende.** El **artículo 12 de NIS2** obliga a los
**Estados miembros** —no a las empresas— a designar un CSIRT como **coordinador de divulgación
coordinada**, a garantizar que cualquiera pueda reportar una vulnerabilidad **de forma anónima** y a
proteger ese anonimato; y encarga a **ENISA desarrollar y mantener la base europea de
vulnerabilidades (EUVD)**. **El art. 12 no impone ningún deber a una organización individual.**
⚠️ **Conflicto registrado y NO resuelto:** una fuente afirma que NIS2 obliga a los Estados a
*«establecer y hacer cumplir una política de divulgación coordinada»*; las demás remiten a la
política nacional de gestión de vulnerabilidades del **art. 7(2)(c)**, dentro de la estrategia
nacional. **Tratado como no verificado: no llevarlo a un contrato sin leer el articulado.**

**EMEA escribió el software, y es software de Estado.** La capa de producción del aviso es, casi
entera, europea y pública: `gocsaf/csaf` (**Apache-2.0**, 73 ★, *copyright del **BSI** alemán*) hace
*trusted provider*, *checker*, *aggregator* y *downloader*; `BSI-Bund/secvisogram` (**Apache-2.0**,
34 ★) es el editor del aviso. Del lado del dato, **CIRCL (Luxemburgo)** sostiene
`vulnerability-lookup` (**AGPL-3.0**, 624 ★, push el día de la medición) y `cve-search`
(**AGPL-3.0**, 2 677 ★). **Patrón de licencia regional limpio: la herramienta alemana es permisiva,
la luxemburguesa es copyleft de red.**

> 🔴 **EL CERO QUE VALE MÁS QUE CUALQUIER PORCENTAJE: la EUVD no tiene cliente abierto.** La base que
> ENISA mantiene por mandato del art. 12 y donde aterrizan los reportes del CRA tiene **TRES clientes
> open source en todo GitHub, de 2 ★, 2 ★ y 1 ★** (`seifreed/euvd-cli` MIT, `seeseekey/euvd` Apache
> **sin push desde 2025-05-25**, `serifyeu/euvd-rs` MIT). **Cinco estrellas en total para la
> infraestructura de vulnerabilidad de un continente.**

> **Oportunidad Globant en EMEA, y es la más concreta del pase.** El cliente europeo tiene **una
> obligación vigente, un formato estándar, una plataforma operativa y cero herramienta adoptada**.
> La receta está en `compose/patterns.md` → **P51** (el expediente del art. 14 que no es un CVE) y
> **P52** (el emisor de avisos construido con lo que el Estado publicó: `secvisogram` para autoría +
> `csaf-validator-service` en CI + `gocsaf/csaf` para distribución, **todo Apache-2.0**). **La
> costura que decide la licencia está documentada: la de `gocsaf/csaf` se resuelve en `LICENSES/`, no
> en la raíz, y la API de GitHub dice `NOASSERTION`** — exactamente el tipo de error que haría que un
> comité de arquitectura descarte la pieza correcta.
>
> ⚠️ **Confianza etiquetada, no simulada:** `www.enisa.europa.eu` y `complycra.eu` **no resuelven DNS
> en esta sesión**. Las fechas y el articulado de este bloque están corroborados por **fuentes
> secundarias** (Help Net Security, nota de investigación de la Cloud Security Alliance, socket.dev,
> Industrial Cyber) y **no leídos en el Diario Oficial ni en el sitio de ENISA**. Una fuente
> (`cyberresilienceact.eu`) sostenía que la SRP **no estaba operativa**, lo que parece anterior al
> lanzamiento. **Releer antes de poner una fecha en un contrato.**


#### Pase 18 (2026-12-01) — el plano de la salida: **la única región con una fecha de caducidad a seis semanas, y el estándar lo publica el que obliga**

**EMEA es el plano, y la fecha es dura: el 2027-01-12 el Art. 29 del Data Act (Reg. (UE)
2023/2854) retira por completo los cargos de conmutación de nube, incluido el egreso del proceso
de cambio.** Estructura en dos tramos, concordante en varias bases legales consultadas: del
2024-01-11 al 2027-01-12 el proveedor **puede** cobrar, pero **sólo cargos reducidos que no excedan
los costes directamente vinculados al proceso de conmutación**; a partir del 2027-01-12, **ninguno**.
El Data Act es aplicable en general desde el **2025-09-12**.

**Lo que el Art. 29 NO prohíbe, y es la mitad del trabajo de consultoría:** no prohíbe las demás
tarifas del servicio. El tráfico saliente ordinario a usuarios finales, el tráfico entre zonas de
disponibilidad y las transferencias inter-región **siguen facturándose a tarifa normal**. La
frontera no es "egreso sí / egreso no": es **egreso *del proceso de conmutación* vs. egreso
operativo**, y quien no sepa separar esas dos líneas en su propia factura no puede ni reclamar ni
cumplir. Ahí está el entregable.

> **⚠️ ADVERTENCIA DE FUENTE — todo el derecho de la UE de este pase es secundario concordante.**
> `eur-lex.europa.eu`, `climate.ec.europa.eu` y los portales `*.ec.europa.eu` **no resuelven desde
> esta sesión** (fuera del dominio permitido; cuarto pase consecutivo con el mismo defecto de red).
> El texto del Art. 29 se leyó en bases legales secundarias que **coinciden entre sí** (springlex,
> legalviz y varios análisis). **No se verificó contra el Diario Oficial.**
>
> **Y hay una contradicción de fecha medida, que se resuelve pero se deja anotada:** una fuente
> secundaria afirma que el Data Act obliga a abolir los cargos de conmutación **"by September 12,
> 2026"**. Eso es casi con certeza una **confusión con la fecha de aplicabilidad general
> (2025-09-12)**; la fecha del Art. 29 está respaldada de forma concordante como **2027-01-12** y
> encaja con la estructura de tres años desde la entrada en vigor (2024-01-11). **Usar 2027-01-12.
> No citar "septiembre de 2026".**

**Punto abierto, no resuelto por el texto:** el Art. 29(1) **no dice cuál es el momento relevante**
— cuándo se da el aviso, cuándo arranca la transición, o cuándo factura el proveedor. Para un
contrato firmado a fines de 2026 con migración en 2027 **eso es dinero**, y no hay respuesta en la
norma. Además, la propuesta de **Digital Omnibus del 2025-11-19** modificaría el **Art. 31** (otro
artículo), de modo que **el texto legal todavía puede cambiar: no comprometer una lectura firme.**

**La segunda obligación de EMEA, y es la que toca directamente el negocio de IA — DMA Art. 6(7):**
la Comisión abrió procedimiento el **2026-01-27** y **adoptó la decisión de especificación el
2026-07-16** sobre la interoperabilidad del sistema operativo de Alphabet **con asistentes de IA
rivales**; el análisis consultado indica que **Google deberá cumplir las medidas en 2027**. Es la
primera vez que una obligación de interoperabilidad se dirige nominalmente a *asistentes de IA de
terceros*: deja de ser una cuestión de mensajería y pasa a ser **el derecho de un agente ajeno a
alcanzar las funciones del SO**. Precedentes ya adoptados para Apple: funciones de conectividad para
dispositivos conectados en iOS, y el trámite de las solicitudes de interoperabilidad del Art. 6(7).
**Matiz legal que hay que llevar a cualquier conversación de cliente:** una decisión de
especificación **no es una declaración de incumplimiento y no lleva multa aparejada** (base: Art.
8(2) DMA; la Comisión tiene seis meses para concluir). **NO CITABLE:** el razonamiento completo de la
decisión de Google **todavía no es público**, así que la lista exacta de funciones y las condiciones
finales de "integridad" **no son hechos**; un comentarista lee la decisión como una posible
*flexibilización* del concepto de integridad del Art. 6(7) — **eso es opinión, no norma**.

**Y el hallazgo estructural de EMEA: aquí el que obliga SÍ publica código, y lo publica permisivo.**
`org:eclipse-edc` = **26 repositorios y los 10 primeros son todos Apache-2.0**, con
`eclipse-edc/Connector` (429★/302f) y `eclipse-edc/IdentityHub` (46★/65f) **empujados el
2026-11-30, el día antes del pase**. Es **exactamente lo contrario de travel pase 18**, donde la OMI
y la EMSA escribían la obligación y publicaban cero código. Ver la nota de patrón en
`intel/trends.md`: la condición que travel no pudo ver aquí se cumple y la predicción acierta.

**Mercado:** IDC proyecta **319 000 M USD de gasto en IA en EMEA en 2026, +19,2 % interanual**,
creciendo más de tres veces más rápido que el gasto total de TI; IDC sitúa la restricción en lo
**organizativo, no lo técnico** ("están luchando por absorberlo"). El WEF reporta que Europa va por
detrás de EE.UU. en adopción y que las pymes van por detrás de las grandes. **Varias de estas
fuentes son de proveedor o de analista pagado: cifras indicativas, no auditadas.**

#### Pase 19 (2026-12-01) — la cartera de identidad: **23 DÍAS AL DEBER, y la región publicó formato, CÓDIGO PERMISIVO y norma CC-BY — las tres capas**

> **Confianza:** licencias / estrellas / bytes **de primera mano**. **Todo dato legal es
> SECUNDARIO:** `eur-lex.europa.eu`, `digital-strategy.ec.europa.eu`, `eudi.dev` y
> `docs.eudi.dev` dan **HTTP 000** por el proxy. **Sexto pase consecutivo con este defecto.**
> Donde las fuentes discrepan **se imprime la discrepancia**.

**EL RELOJ: 2026-12-24 — veintitrés días.** Por **Art. 5a(1) del Reg. (UE) 2024/1183** cada
Estado miembro debe ofrecer **al menos una** cartera de identidad digital (24 meses desde la
entrada en vigor de los actos de ejecución, el **2024-12-24**). La **aceptación obligatoria por
partes privadas reguladas** llega el **2027-12-24**. **Es el intervalo deber-herramienta más corto
que esta KB ha medido** — y, al contrario del pase 18, **la herramienta existe**.

**DISPUTA QUE NO SE RESUELVE, SE IMPRIME:** Garrigues sostiene que **no hay plazo específico** y
que la obligación aplica *desde que las carteras estén disponibles en cada Estado miembro*; la
mayoría de las otras fuentes tratan el **2026-12-24** como fecha dura atribuida al Art. 5a(1).

**EL INCUMPLIMIENTO ES EL DATO COMERCIAL, y está reportado abiertamente:** Alemania lanzaría su
cartera estatal el **2027-01-02** (nueve días tarde); **Países Bajos** ha señalado que
probablemente no llegue; **Bulgaria** no habría empezado a trabajar en serio; **Malta** saldría
con funcionalidad parcial; **Polonia** no tenía ley aprobada en el Sejm al **2026-12-01**. Un
análisis sitúa en **menos de un tercio** los Estados que cumplen los indicadores de preparación.
⇒ **el 24 de diciembre la disponibilidad NO será uniforme en los 27** (ver **P61**).

**EL DEBER GEMELO, con su propio reloj y su propio conflicto:** la **Recomendación (UE) 2026/1035**
del **29-abr-2026** pide una solución de **verificación de edad** para el **2026-12-31**; un
proveedor cita **2026-12-06**. **Y el hecho operativo no es la fecha: es que una Recomendación NO
es vinculante.** El *blueprint* salió en julio-2025, segunda versión en octubre-2025, con **cinco
o siete** países piloto según la fuente, y despliegue a los 27 reportado para **enero-2027**.

**LA REGIÓN PUBLICÓ LAS TRES CAPAS, Y POR ESO TIENE EL ÚNICO ECOSISTEMA RICO DEL PLANO:**

1. **El formato** (mdoc / SD-JWT VC / OID4VC).
2. **La implementación de referencia, permisiva** — >20 repos en `eu-digital-identity-wallet`, y
   **la licencia la decide el prefijo del nombre, verificado por bytes sin excepción**:
   `*-lib-*` y `*-srv-*` → **Apache-2.0**; `*-app-*` → **EUPL-1.2**; `*-doc-*` → **CC-BY-4.0**.
3. **La norma, redistribuible** — el [ARF](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework)
   (**783★**, el repo más estrellado del plano) es **CC-BY-4.0**, leído en `main/LICENCE`
   (**ortografía británica**, 248 B, `sha256:f4b5b0fea9eb`). La API lo reporta `NOASSERTION`.

**OCHO GOBIERNOS PUBLICANDO CÓDIGO DE CARTERA, y la mediana del grupo es 14★:** la Comisión;
**Italia** ([`italia/eudi-wallet-it-python`](https://github.com/italia/eudi-wallet-it-python),
Apache-2.0, 31★); **Países Bajos** ([`MinBZK/nl-wallet`](https://github.com/MinBZK/nl-wallet),
278★, **EUPL-1.2 código / CC0-1.0 docs / `non-free` no libre**, declarado con **REUSE**);
**Austria** ([`a-sit-plus/vck`](https://github.com/a-sit-plus/vck), Apache-2.0, 79★);
**Suecia** ([`SUNET/vc`](https://github.com/SUNET/vc), BSD-2-Clause, 14★);
**Noruega** ([`eudi-wallet-no/eudiw-bevisporten`](https://github.com/eudi-wallet-no/eudiw-bevisporten),
BSD-3-Clause, 0★, **y Noruega no es UE**); **Reino Unido**
([`govuk-one-login/mobile-wallet-mdoc-builder`](https://github.com/govuk-one-login/mobile-wallet-mdoc-builder),
**MIT**, 0★, **la concesión más permisiva de todo el plano**); y **Bulgaria por voluntario**
([`todorkolev/bg-open-wallet`](https://github.com/todorkolev/bg-open-wallet), EUPL-1.2, 11★,
**existiendo mientras se reporta que el Estado no empezó**).

**La fiscalización ya es técnica, no declarativa:** las G2V2 del plano de automotive se leen sin
detener el vehículo; acá el equivalente es la **conformidad e interoperabilidad**, y existe
instrumento: [`ForkbombEu/credimi`](https://github.com/ForkbombEu/credimi) (**AGPL-3.0**, 19★).
**A 23 días del plazo, la conformidad es el cuello de botella y tiene 19 estrellas.**

**Oportunidades:**

- **El verificador ADMISIBLE** (no «parseable»): firma, lista de confianza **fechada**, nivel de
  garantía, revocación. Ninguna librería del plano lo decide. **P60.**
- **El conmutador por jurisdicción** con doble columna (cartera / edad) y reporte de excepciones.
  **Lo vuelve obligatorio el incumplimiento, no la norma. P61.**
- **La verificación de edad con cero-conocimiento**, cuyo mecanismo **ya está publicado y es
  permisivo** (`av-lib-android-zkp-age-icao` 20★, `pipe23-org/zk-age-verifier` 0★) **y casi nadie
  mira**.
- **El mandato de un agente de IA anclado en la cartera** — frontera real, **un solo repo**
  ([`plenipo`](https://github.com/plenipo-net/plenipo), Apache-2.0, **2★**). **I+D, no dependencia.**


#### Pase 20 (2026-12-02) — la responsabilidad por producto: **SIETE DÍAS, y la región te hace responsable UN AÑO ANTES de decirte cómo evitarlo**

**El reloj:** el **2026-12-09** vence la transposición de la **Directiva (UE) 2024/2853**. Deroga la
**85/374/CEE**, incluye el **software como producto** (Art. 4; considerando 13: SO, firmware,
aplicaciones y **sistemas de IA**, *irrespective of the method by which the software is supplied*),
es de **armonización MÁXIMA** (Art. 3 — los Estados **no pueden** divergir salvo que la propia
Directiva lo permita), y aplica a productos **puestos en el mercado después** de esa fecha; lo ya
colocado sigue bajo la 85/374/CEE.


#### Pase 21 (2026-12-03) — la declaración energética: **la única región donde el número va a una BASE DE DATOS PÚBLICA y vuelve como ETIQUETA**, y el cumplimiento medido es del 36 %

**El instrumento.** La Directiva de Eficiencia Energética refundida obliga a los centros de datos
con **≥500 kW de potencia TI instalada** a declarar anualmente energía, **agua** y **calor
residual** a una **base de datos europea común**, con el set de KPI definido por el **Reglamento
Delegado (UE) 2024/1364**.

⚠️ **EL NÚMERO DE ARTÍCULO ESTÁ EN DISPUTA ENTRE LAS FUENTES Y HAY QUE CITARLO CON CUIDADO.** El
**informe propio de la Comisión** (COM(2026) 500 final, Bruselas 21.9.2026) dice que es el
**artículo 12** el que obliga a los Estados miembros a exigir la publicación del desempeño
energético, y que el **artículo 11** trata de **auditorías energéticas y sistemas de gestión**.
Varias guías comerciales y un boletín lo llaman «artículo 11». **Se registran las dos lecturas y se
prefiere la de la Comisión; no citar «artículo 11» como la base del reporte de centros de datos.**
Separado de eso, el calendario de auditorías del art. 11 que las fuentes secundarias dan:
**primeras auditorías al 2026-10-11** para empresas con **>10 TJ/año**, y sistema de gestión tipo
**ISO 50001** al **2027-10-11** para **>85 TJ/año**.

**El dato duro del pase, y es de la Comisión:** en el **primer período de reporte** declararon
**770 centros de datos**, «alrededor del **36 %** del total estimado de centros de datos de la UE
sujetos al requisito»; y en el segundo período la Comisión dice haber recibido ya datos
preliminares de **al menos un 30 % más**. **Dos tercios de los obligados no declararon en el primer
ciclo.** Eso convierte la región en un mercado de **remediación**, no de preparación.

**Lo que se añade, y es la vuelta del circuito:** el paquete de la Comisión de **septiembre de 2026**
incluye un **segundo reglamento delegado** con un **esquema común de calificación**; los centros
«serán calificados mediante **etiquetas electrónicas generadas automáticamente por la plataforma de
reporte**» a partir de los KPI comunicados a la base de datos europea conforme al 2024/1364. Según
una fuente, la Comisión sostiene que el esquema **no añade carga de reporte** al operador. →
**Consecuencia comercial:** el número declarado deja de ser un trámite y se vuelve **una etiqueta
pública comparable** entre instalaciones. Eso crea por primera vez un incentivo *competitivo*, no
sólo de cumplimiento, y es el argumento de venta más fuerte de la región.

⚠️ **Fechas en conflicto, declarado:** la agencia sueca de energía da **2026-05-15** como
vencimiento para declarar el año completo **2025**; una guía posterior da **2027-05-15** para el año
calendario **2026**. **Las dos son coherentes con un ciclo anual de mayo**; el año cubierto es lo que
difiere. Citar «ciclo anual al 15 de mayo» y confirmar el año de cobertura contra la fuente
nacional.

**Alemania, y las fuentes no coinciden en el umbral:** la Ley de Eficiencia Energética (EnEfG) fija
límites escalonados; una fuente dice que los centros que entren en operación **desde julio de 2026**
deben alcanzar **PUE ≤1,2** y **ERF ≥10 %**, y otra da **PUE ≤1,3** para esa misma fecha con el
mismo ERF. **No pude reconciliarlas: publicar como «PUE ≤1,2 o ≤1,3 según fuente, ERF 10 %» y leer
el estatuto antes de comprometerse en una propuesta.**

**Y la restricción de método que afecta a todo este bloque:** `eur-lex.europa.eu` **no resuelve**
desde la red de esta sesión, y en este pase **tampoco resolvieron** `build-up.ec.europa.eu` (el PDF
del propio COM(2026) 500 final) ni `arxiv.org` ni `ww2.arb.ca.gov`. **Ni la Directiva ni el
Reglamento Delegado 2024/1364 fueron leídos en forma primaria.** Las cifras de esta sección
provienen de resúmenes de búsqueda **sobre** documentos de la Comisión y del Consejo, no de los
documentos.
##### El control experimental está DENTRO de una sola jurisdicción, y es la evidencia más fuerte del pase

Mismo legislador, mismos productos, mismo año:

| Instrumento | Qué impone | Fecha |
|---|---|---|
| **PLD 2024/2853** | Responsabilidad **objetiva** por producto defectuoso, software incluido, con carga de prueba aliviada para el dañado | **2026-12-09** (dentro de 7 días) |
| **AI Act, Anexo III** (alto riesgo autónomo) | Las **obligaciones sustantivas**: gestión de riesgo, datos, documentación técnica, supervisión humana | **2027-12-02** — **diferido** |
| **AI Act, Anexo I** (IA embebida en producto regulado) | Las mismas, para producto regulado | **2028-08-02** — **diferido** |
| **Directiva de Responsabilidad por IA (AILD)** | Era **el** instrumento escrito para responsabilidad por IA | **RETIRADA** (feb. 2025) |

El diferimiento lo hizo el **Digital Omnibus — Reg. (UE) 2026/1744**, publicado en el DOUE el
**2026-07-24** y en vigor desde el **2026-07-27**. **Y no tocó la PLD.**

> **CONCLUSIÓN, Y ES EL HALLAZGO CENTRAL DEL PASE: sos objetivamente responsable del defecto
> DOCE MESES ANTES de que te digan qué cuenta como diligencia. El deber de ser seguro llega antes
> que la especificación de la seguridad. Y el único instrumento que se había escrito para resolver
> esta responsabilidad —la AILD— fue retirado, así que el régimen de productos de 1985 absorbió la
> IA POR DEFECTO, no por diseño.**

Lo que el Omnibus **no** movió, y sigue en fecha original: prohibiciones, reglas de GPAI,
transparencia del **Art. 50**, alfabetización en IA, sanciones, y el **marcado legible por máquina
para sistemas generativos del 2026-12-02 — es decir, HOY**.

##### Y la transposición está incompleta, lo cual **agrava** el problema en vez de aliviarlo

Según el seguimiento de práctica profesional (Faegre Drinker, actualización de **octubre de 2026**)
y un recuento de practicantes:

- **Completada: Hungría, Croacia, Lituania** (tres Estados).
- **La mayoría sigue en deliberación**, y **varios no llegarían a tiempo**.
- **Austria, Portugal y Rumanía: sin proyecto de ley público.**
- **Suecia:** dictamen del *Lagrådet* sobre la ley de productos el **2026-09-10**.
- **Alemania:** ley autónoma, proyecto de gobierno de **diciembre de 2025**, transposición
  deliberadamente **1:1**.

**Por qué agrava:** con armonización máxima y transposición desigual, el 2026-12-10 el mismo
entregable tiene **régimen distinto por Estado miembro**, y en los que no transpusieron la víctima
puede invocar efecto directo contra el Estado mientras el proveedor queda en la 85/374 — **con la
diferencia de que la 85/374 NO cubre software**. **Eso no es un período de gracia: es
incertidumbre sobre cuál de dos regímenes se te aplica, resuelta cliente por cliente.**

##### La forma de la oportunidad

Vender **el expediente de defensa**, no cumplimiento: bajo el **Art. 9** el tribunal puede ordenar
exhibir evidencia y bajo el **Art. 10** la defectuosidad **se presume** si no se exhibe. El
entregable concreto es el paquete que acredita el **estado del arte al momento de la puesta en
circulación** (Art. 10(1)(e)) — `in-toto/witness` para fechar y firmar, `product-sbom-vex` para el
inventario **a nivel producto**, `trustify` + `csaf-walker` para el deber posterior. **Y la
cláusula de SOW que importa: quién es «fabricante» en el sentido del Art. 8(1) para cada
componente del entregable.** Si no está escrito, por defecto es quien integró.

**Nota de honestidad sobre fuentes:** todas las fechas legales de este bloque son **secundarias**
(véase el bloque de GRADO DE FUENTE). `eur-lex.europa.eu` devolvió **HTTP 000** otra vez.

#### Pase 22 (2026-12-04) — reparabilidad: **el plazo venció hace cuatro meses, hay 18 infracciones abiertas, y el cumplimiento son 27 textos**

| Instrumento | Fechas | Lo que obliga |
|---|---|---|
| Directiva (UE) 2024/1799 | Adoptada 13-jun-2024 · vigor 30-jul-2024 · **transposición y aplicación 31-jul-2026 (VENCIDO)** · plataforma UE **2027** · medidas de fomento notificadas antes de **31-jul-2029** | Derecho a reparar; obliga a los **Estados**, no directamente a los fabricantes |
| Reglamento (UE) 2023/1670 (ecodiseño) | Aplica desde **20-jun-2025** | **≥5 años de actualizaciones de SO gratis** tras fin de comercialización (Anexo II, Parte B 6(a) teléfonos; Parte D 5(a) tabletas); piezas críticas en **5–10 días hábiles** hasta **7 años** tras fin de ventas; **acceso no discriminatorio a software/firmware** |

**El estado real de la transposición:** sólo un puñado de Estados había notificado transposición completa al vencer el plazo, y se abrieron procedimientos de infracción contra **dieciocho** países (⚠️ el **año** del anuncio del 25 de septiembre no está explícito en las fuentes alcanzadas: **verificar antes de citar**). ⇒ **el entregable no es «cumplir la directiva», es un conmutador de 27 leyes nacionales**, y la divergencia es hoy mayor que antes del plazo.

##### ★ El caso que explica por qué no hay herramienta de puntuación: **la Comisión vetó el índice nacional**

Francia construyó el único índice calculado del plano y **los teléfonos quedaron fuera**:

| Producto | Índice de durabilidad francés | Desde |
|---|---|---|
| Televisores | **Obligatorio**, nota sobre 10 con pictograma de reloj de arena | 8-ene-2025 |
| Lavadoras | **Obligatorio**, misma escala | 8-abr-2025 |
| **Teléfonos y tabletas** | **ABANDONADO** | — |

Francia recibió un **dictamen desfavorable de la Comisión Europea** para teléfonos y tabletas y retiró el proyecto para no duplicar la norma europea; desde **jun-2025** la **etiqueta energética europea** ocupa ese lugar para teléfonos y tabletas, con sus propios criterios (reparabilidad, resistencia de batería, resistencia a golpes, impermeabilidad). Sanciones DGCCRF del índice francés: hasta **15.000 €**. Siguientes categorías previstas en 2026: bicicletas eléctricas, robots de cocina, aparatos de peinado y altavoces.

⇒ **La puntuación calculada no desapareció: SUBIÓ de nivel nacional a nivel UE.** Por eso no existe herramienta abierta de índice de reparabilidad para teléfonos: el único Estado que iba a exigirla fue frenado, y el sustituto europeo es una etiqueta, no un número abierto con fórmula publicada.

**Oportunidad:** la obligación de software (≥5 años de actualizaciones de SO, gratis, para todas las unidades del modelo) es **de esta industria** y es **condicional** — se dispara «if they provide» una actualización. Instrumentarla desde dentro (qué modelos, qué SO, qué ventana, qué unidades) es un problema de inventario de ciclo de vida que **ninguna plataforma abierta cubre**, y es auditable desde fuera sólo con dificultad: ventaja para quien lo construya antes de que se le pregunte.

#### Añadido 2026-12-04 (pase 23) — garantía de edad: **la única región con DATOS DE EJECUCIÓN publicados, y el entregable es la PRUEBA, no el método**

**EMEA es la región donde el deber ya produjo sanciones medibles, y eso cambia qué se vende.**

**Reino Unido — Online Safety Act, art. 12 («highly effective age assurance», HEAA):**
- Ofcom publicó en 2026 su **primera evaluación estatutaria** del uso de garantía de edad, y concluye
  que las comprobaciones **están ayudando** a impedir el acceso de menores a pornografía.
- **2026-11-27: Confirmation Decisions a cuatro proveedores** por el art. 12.
- **Multa récord de 1,35 M £** a **8579 LLC** por no implementar HEAA, **más 50.000 £** por ignorar un
  requerimiento de información. **23 investigaciones** sobre **88 servicios** adultos, con sanciones a
  siete proveedores.
- **Criterio:** el método debe ser **técnicamente preciso, robusto, fiable y justo**. **Quien use
  *inferencia* de edad debe cambiar de método o DEMOSTRAR que el suyo funciona.**
- **Evaluación rápida del umbral 16+ (documento fechado 2026-10-29):** capaces de ser altamente
  efectivos → **cotejo de documento con foto, servicios de identidad digital, comprobación bancaria y
  estimación facial de edad.**
- **2026-03: declaración conjunta Ofcom + ICO** — los deberes de seguridad en línea y de protección de
  datos **se ejecutan juntos**. ⇒ **una compuerta que recoge más de lo necesario incumple por el otro
  lado.**

**Unión Europea — DSA art. 28 y el blueprint:** la Comisión publicó un **blueprint de verificación de
edad con implementación de referencia en abierto**, concebido como **puente hasta que las carteras EUDI
estén disponibles**. **Y acá está la asimetría que define la oportunidad regional:** el blueprint es un
**puente voluntario**, mientras el régimen británico es un **deber con multas cobradas**.

> **EL PORTON DE EMEA ES PROBATORIO, NO TÉCNICO. El software no abre ese porton instalando un método:
> lo abre PRODUCIENDO LA EVIDENCIA de que el método es preciso, robusto, fiable y justo — con métricas
> POR SUBGRUPO, porque «justo» se mide por subgrupo o no se mide** (receta P77).

**Y el modo de fallo más barato de evitar, medido: las 50.000 £ fueron por NO CONTESTAR un
requerimiento de información, no por fallar la verificación.** Un registro de requerimientos con
respuesta trazable es la parte más económica del expediente y la que ya generó multa.

**Oferta:** el único tier permisivo útil es el de **estimación facial de edad** (5 repos MIT, ver
`agents/top.md`) más el **verificador** Apache-2.0 del propio blueprint. ⚠️ **El lado cartera del
blueprint es EUPL-1.2, copyleft: no se bifurca para un entregable propietario.**

#### Añadido 2026-12-05 (pase 24) — decisión de empleo automatizada: **el plazo venció ANTEAYER para 27 Estados, el obligado primario es un parlamento, y el suministro abierto es UN repo de cero estrellas**

**La fecha, y es la más fresca que ha medido la flota:** la **Directiva (UE) 2024/2831** sobre la
mejora de las condiciones laborales en el trabajo en plataformas obligaba a transponer **el
2026-12-02** (art. 29). **Este pase se corre el 2026-12-05: hace tres días.** Comparar: el pase 20
llegó 7 días antes de su deber, el 19 veintitrés días antes, el 22 cuatro meses después. **Ninguno
tan cerca del filo.**

**Qué obliga, en lo que toca a este plano** (secundario; el texto en EUR-Lex **no resolvió** desde
este entorno): informar a quien trabaja **qué sistemas automatizados le afectan**; **revisión humana**
de las decisiones significativas (suspensión, cambios de pago); **derecho a explicación**; y
**límites al tratamiento de datos emocionales y biométricos** para gestión algorítmica. ⚠️ **Las
fuentes DISCREPAN en el alcance subjetivo** — unas dicen que las reglas de gestión algorítmica
alcanzan **a todos los trabajadores**, no sólo a los de plataforma; otras, a toda persona que
realiza trabajo de plataforma esté o no asalariada. **Es la discrepancia más cara de la región y hay
que resolverla contra el texto antes de cotizar alcance.**

##### El estado de transposición, y es un mapa de obligaciones distintas, no un vacío

| Estado | Situación al cierre de este pase | Precursor nacional |
|---|---|---|
| **España** | **Base parcial, transposición NO completa.** Un proyecto más amplio pasó por consulta pública (una fuente la sitúa entre el 2026-07-31 y el 2026-08-14) | **«Ley Rider»** (RDL 9/2021, en vigor **2021-08-12**): presunción de laboralidad para repartidores gestionados por algoritmo **y derecho del comité de empresa a conocer los PARÁMETROS del algoritmo**. ★ **Umbral de presunción 1 — un solo indicador de control basta** |
| **Alemania** | **Sin borrador publicado.** El *Bundesrat* aprobó el **2026-09-25** una resolución pidiendo al gobierno federal presentar proyecto. Las fuentes se contradicen: un tracker dice que el ministerio está redactando; otros dos, que no hay borrador | — |
| **Italia** | — | **DL 152/2022 + art. 1-bis** de transparencia algorítmica, en vigor **2022-08-13**, umbral 2. **Las obligaciones de divulgación de gestión algorítmica PRECEDEN a la Directiva** |
| **Francia** | Transposición pendiente | **Loi Travail 2016 + LOM 2019** (**2019-12-26**), umbral 2, con **cartas voluntarias de plataforma** |
| **Portugal** | — | **Lei 13/2023 (Agenda do Trabalho Digno)** |

**Estos cuatro precursores con fecha y umbral NO salen de un blog: están leídos del diccionario
`KNOWN_NATIONAL_PRECURSORS` del código de `meok-eu-platform-worker-mcp`, clonado y leído en este
pase** (instrumento 8 de travel 40). **No sustituyen al texto legal y no los presento como tal, pero
son un artefacto verificable y no una afirmación de prensa.**

##### ★★ La asimetría de la región, y es la inversa de la de North America

**Aquí hay DOS capas de deber superpuestas y hay que no confundirlas** — es el error de propuesta más
caro de EMEA en este plano, igual que el S2/Directiva de travel 40:
- **El art. 22 del RGPD** da desde 2018 el derecho a no ser objeto de una decisión **únicamente
  automatizada**, y aplica a **cualquier** empleador, no sólo a plataformas. Censo:
  `GDPR article 22 automated decision` → **1 repo, 0 con ≥10★.**
- **La Directiva 2024/2831** añade deberes **procedimentales** (informar, revisar, explicar) y se
  dirige al trabajo en plataformas. **El AI Act clasifica el empleo como alto riesgo en el anexo
  III**, con obligaciones escalonadas — **no verificado contra el texto en este pase y por eso no se
  cita con fecha.**

**Y el suministro:** `platform work directive` → **11 repos, y el único real tiene CERO estrellas.**
⇒ **Una obligación que vence para 27 Estados y recluta un repo de cero estrellas no tiene un problema
de madurez: tiene un problema de destinatario. El obligado primario de una Directiva es un
parlamento, y un deber de legislar no recluta código.** Confirmación limpia del término (b) de
travel 40: **no basta que exista un obligado; tiene que ser una máquina que ingiera algo.**

**Oportunidad:**
1. **El registro de 27 jurisdicciones (Receta 30), como RETAINER y no como proyecto cerrado** —
   porque la transposición se está moviendo **este mes** y el registro se desactualiza solo. **El
   fork del único repo existente da el esqueleto; la tabla de transposición, que el repo NO tiene, es
   el activo propio.**
2. **El expediente de parámetros para el comité de empresa (España, Italia).** Es el deber más
   antiguo y operativo de la región, **y el que ya tiene un interlocutor institucional que pregunta.**
3. ⚠️ **Y el riesgo de calendario que hay que nombrar en toda propuesta EMEA: el plazo ya venció.**
   Donde un Estado no transpuso, la Directiva puede invocarse frente a emanaciones del Estado y la
   Comisión abre riesgo de infracción — **pero la obligación concreta del empleador privado depende
   de la ley nacional que todavía no existe.** **No prometer certidumbre que la región no tiene.**


#### Añadido 2026-12-05 (pase 25) — EMEA · procedencia del contenido: **es un REGLAMENTO, así que no hay 27 transposiciones que registrar — y la prórroga venció hace TRES DÍAS**

★★ **La frontera que ahorra el trabajo más caro del pase anterior, y conviene decirla en la primera
reunión:** el pase 24 necesitó un **registro de 27 transposiciones** porque la Directiva 2024/2831 se
transpone. **El AI Act es un REGLAMENTO: el Art. 50 es directamente aplicable y uniforme en los 27.**
⇒ **En este plano NO se cotiza un registro nacional. Se cotiza una lectura del artículo y la evidencia
de haberlo cumplido.** **Es la primera vez en seis pases que esta KB puede decir que el mapa regulatorio
europeo NO es el entregable.**

**Las dos obligaciones, que son de sujetos distintos y no se apagan entre sí:**
- **Art. 50(2) — el PROVEEDOR**: la salida debe ser detectable por máquina como generada o manipulada
  artificialmente, **en las cuatro modalidades: audio, imagen, vídeo y texto**.
- **Art. 50(4) — el DEPLOYER**: debe **divulgar el deepfake**. **Un cliente que usa un modelo ajeno ya
  marcado sigue debiendo su propia divulgación.**

| Fecha | Qué | Grado de fuente |
|---|---|---|
| **2026-08-02** | **Art. 50 aplicable** | secundaria, consistente en 6 fuentes |
| 2026-06 | **Código de Conducta** sobre transparencia del contenido generado por IA, con secciones separadas de proveedor y deployer. **VOLUNTARIO** — la Comisión lo dice en su propia página: *«adherence to the code is voluntary, but the transparency requirements under article 50 are legal obligations»* | secundaria (la página no se pudo abrir) |
| 🔴 **2026-12-02** | **Vence la prórroga de marcado para sistemas YA en el mercado antes del 2026-08-02.** **Hace tres días.** | ⚠️ **FUENTE ÚNICA, NO VERIFICADA** — se atribuye al Digital Omnibus, **Reg. (UE) 2026/1744**, y al **art. 111(4)** |

⚠️ **Esa última fila es la más accionable del pase Y la peor sostenida. `eur-lex.europa.eu` no resuelve
desde esta sesión** (hueco nº 1). **No se cotiza sobre esa fecha; SÍ se pregunta por ella:** un cliente
con sistemas pre-agosto sin marcar estaría en mora desde el miércoles y no lo sabe. **El contenido
publicado antes de agosto NO necesita etiqueta retroactiva**, según la Comisión vía fuente secundaria.

**Suministro de la región — y es el contraste central del pase:**
**EMEA escribió el deber más uniforme del mundo y su capa del deber tiene TRES ESTRELLAS.** Las 21 filas
de `AI Act article 50 transparency compliance` tienen por techo
[`euaicompliance/eu-ai-act-ready`](https://github.com/euaicompliance/eu-ai-act-ready) (**3★**, GPL-2.0,
**sin fichero de licencia**), y lo demás está en 0–1★:
[`eduard-wolf/eu-ai-act-content-transparency`](https://github.com/eduard-wolf/eu-ai-act-content-transparency)
(MIT, **compuerta de evidencia editorial nativa de git** — la forma correcta del expediente),
[`EdgeF-4/ai-act-kit`](https://github.com/EdgeF-4/ai-act-kit) (MIT, para deployers),
[`goww7/acttrace`](https://github.com/goww7/acttrace) (Apache-2.0),
[`Lucas-tsl/saito-ai-disclosure`](https://github.com/Lucas-tsl/saito-ai-disclosure) (creado **2026-12-03**,
en francés, **usa los iconos oficiales de la UE**) y
[`Security4Media/c2pa-video-player`](https://github.com/Security4Media/c2pa-video-player) (Apache-2.0, 7★,
del sector de medios europeo). **Producción audiovisual europea: `letsseal/letsseal` (Apache-2.0, 379★)
es la pieza permisiva más estrellada de la región en el plano.**

**Oportunidad:**
1. **El expediente del Art. 50 como artefacto de git** —`eu-ai-act-content-transparency` ya tiene la
   forma— **y la prueba de regresión de la Receta 33**, que es lo que convierte una política en evidencia.
2. **La modalidad TEXTO**, que el Art. 50(2) nombra y casi nadie cubre: **una sola pieza en el mundo
   (`c2patxt`, 6★)** y el defecto del CMS de la Tendencia 89 la rompe por defecto.
3. **El retainer de la pregunta del 2026-12-02**, que es diagnóstico y se vende en una semana.


#### Añadido 2026-12-06 (pase 26) — EMEA · patrón oscuro: **la región prohíbe sin definir desde 2022, propuso la definición hace 25 DÍAS, y su norma de 21 años no ha reclutado una sola línea de código**

**Lo vigente.** El **art. 25 del DSA** prohíbe a las plataformas en línea diseñar interfaces que
engañen o manipulen, **y no define qué es un patrón oscuro**. El art. **25(3)** habilita a la Comisión
a orientar sobre prácticas concretas, y nombra dos que son exactamente las que regulan India y Corea:
**pedir repetidamente una elección ya tomada** y **hacer la terminación más difícil que la
suscripción**. La doctrina de 2026 critica que la lectura dominante se limite a patrones «de
naturaleza gráfica». **X tiene procedimiento abierto** por el art. 25 (las marcas de verificación de
pago). ⚠️ **Fuente secundaria única, no usada como hecho: una resolución del tribunal de distrito de
Ámsterdam de octubre de 2025 habría declarado el *feed* algorítmico por defecto de Meta patrón oscuro
prohibido bajo el art. 25.**

**Lo nuevo, y es de este mes.** La Comisión propuso el **Digital Fairness Act el 2026-11-11**
(**COM(2026) 1100**): **sustituye la UCPD de 2005 por un Reglamento directamente aplicable**, prohíbe
el diseño que distorsione materialmente el comportamiento económico, y añade una **lista negra de diez
prácticas desleales en toda circunstancia** (**Anexo I, Parte III, puntos 53 a 62**), ampliable por la
Comisión. Cubre además diseño adictivo (**rachas y autoplay desactivables**), **botón de cancelación
etiquetado y recordatorios de renovación**, marketing de influencers, precios personalizados y monedas
de juego, con competencia directa de investigación de la Comisión y multas de **hasta el 6% del
volumen de negocios mundial anual**. ⚠️ **Es una PROPUESTA: Parlamento y Consejo pueden cambiarla
sustancialmente. Fuente secundaria nombrada; texto oficial no leído (hueco 1).** ⚠️ **Un detalle —la
prohibición de cajas de botín de pago para menores— viene de UN SOLO medio y lo marco así.**

⇒ 🔴 **EL DATO DE PRIMERA MANO QUE DEFINE LA REGIÓN, Y ES UN CERO TRIPLE: en los 466 ficheros que
cloné, `Digital Fairness` aparece en 0, `UCPD` en 0 y `Unfair Commercial` en 0.** La **UCPD lleva 21
años vigente** y es la norma que de hecho gobierna los patrones oscuros en Europa hoy: **no ha
reclutado una línea.** El art. 25 aparece en 3 ficheros, **y los tres son el mismo artefacto
agéntico** (`crit`).

★★ **LA EXPLICACIÓN, Y LA DA LA TENDENCIA 94 POR CONTRASTE CON INDIA: una prohibición sin enumeración
no es implementable, y una enumeración sin evento para desarrolladores no se implementa.** Europa ha
tenido lo primero durante dos décadas y acaba de proponer lo segundo. **La ventana de 25 días es la
oportunidad: cuando la lista de diez se consolide, el que ya tenga el mapeo construido llega
primero.** Receta 39.

⚠️ **Países Bajos** se describe como el régimen más estratificado de Europa en enforcement de patrones
oscuros — **señal mixta**, según la propia fuente. **Alemania:** el BVDW publicó posición sectorial.
⚠️ **No medido: estado de transposición por Estado miembro —aquí no aplica igual, porque el DSA es
Reglamento y el DFA se propone como Reglamento, así que NO habrá 27 transposiciones que registrar.**

#### Añadido 2026-12-06 (pase 27) — EMEA · interoperabilidad de mensajería: **la única región con el deber en vigor, con su segunda etapa embarcada HACE DOS DÍAS, UN socio vivo que no es competidor, y la documentación gratuita Y BAJO NDA**

**El deber, y es el más concreto que ha medido esta KB.** **DMA art. 7** (Reglamento (UE) 2022/1925):
obligación de interoperabilidad para los **servicios de comunicaciones interpersonales independientes
de la numeración (NIICS)** designados. Según el portal de la Comisión, los NIICS designados son
**WhatsApp y Messenger** — ⚠️ **y por tanto iMessage NO está designado**; una fuente secundaria lo
incluía y se descarta por débil. El *gatekeeper* debe publicar una **oferta de referencia**, entregar
las interfaces **gratis** y atender una solicitud razonable en **tres meses**. Funciones básicas:
texto 1:1 y compartición de imágenes, voz, vídeo y ficheros.

**El reloj, y corrió mientras se escribía este pase.** **2026-12-04**: WhatsApp abre los **chats de
grupo** con terceros en Europa — **segunda de tres etapas**. Tope de **20** participantes en grupos
mixtos, **opt-in por ambos lados**, el socio **debe igualar el nivel de E2EE de WhatsApp**.

🔴 **Y EL RESULTADO DE TRECE MESES DE DEBER: UN interlocutor vivo, `Balsio` (ex `BirdyChat`), que es
una app de chat DE TRABAJO y no un rival de WhatsApp.** El segundo socio original anunciado en
2025-11, `Haiket`, **no ha activado grupos** y en 2025-11 ni estaba en las tiendas —sólo lista de
espera—; **no se encontró confirmación de 2026 de que haya lanzado.** Balsio afirma que ~**1 de cada
3** mensajes de sus usuarios fue a contactos de WhatsApp vía interoperabilidad en seis meses —
**cifra del propio socio, no auditada**.

***!!!* **LA CAUSA ESTRUCTURAL DEL CERO DE SUMINISTRO ABIERTO, Y ES EL HALLAZGO DEL PASE: la
documentación es GRATUITA Y CONFIDENCIAL A LA VEZ.** Según la **Opinión BEREC BoR (25) 21
(2025-03-03)** sobre las ofertas de referencia de Meta, la documentación de interoperabilidad se
entregó a las partes solicitantes **tras firmar un NDA**, y la documentación técnica detallada va
**aparte, también bajo NDA**. ⇒ **Quien firma no puede publicar el puente; quien no firma no puede
escribirlo. El cero de suministro abierto no mide desinterés: mide el régimen de acceso.** ⚠️ **LEÍDO
A TRAVÉS DE UN RESULTADO DE BÚSQUEDA QUE LA CITA, NO EN EL PDF: `berec.europa.eu` no resuelve en este
entorno. Abrir BoR (25) 21 antes de usarlo con un cliente.** !!!***

**Concordante, y también de segunda mano:** la crítica pública de **Threema**, que declinó
interoperar, sostiene que *WhatsApp define los protocolos* y que un tercero debe integrar «una versión
ligera» del cliente de Meta; y la descripción de Meta de 2024 menciona una **WhatsApp Enlistment
API** que el cliente tercero debe ejecutar al activarse. **Esto explica por qué el socio vivo es una
app corporativa y no un rival de privacidad: el rival de privacidad ya dijo públicamente que no.**

**El suministro europeo, medido.** El tier de protocolo es europeo y permisivo (`openmls`, MIT;
`wireapp/wire-server`, que se marca como europeo y lleva MLS en producción), y **el único
implementador abierto de MIMI tiene 1★ y cita el DMA cero veces** (tendencia 106).

**La forma de la oportunidad, y es la única del plano que es de cumplimiento puro.** El cliente
EMEA —un *gatekeeper* designado o un solicitante— necesita: la **oferta de referencia** como
documento operable, el **reloj de tres meses** instrumentado, la prueba de **equivalencia de E2EE**
del solicitante, y el **expediente** de lo entregado. 🔴 **Nada de eso es un repo: es un expediente,
y el último metro técnico es bilateral bajo NDA. Vender el expediente y el reloj, no el conector.**

⚠️ **No medido: el estado de las 27 transposiciones no aplica aquí —el DMA es Reglamento—, pero SÍ
queda sin medir cuántos usuarios activaron la opción de chats de terceros. Nadie publica ese número
y es el que decide si esto es un mercado o un cumplimiento formal.**


#### Añadido 2026-12-06 (pase 28) — EMEA · deber de supresión del corredor de datos: **el derecho es MÁS fuerte y no hay dónde ejercerlo en bloque — el regulador ya midió el incumplimiento y publicó el número**

**La asimetría de la región, y es la inversa de la de North America.** El art. 17 del RGPD da un derecho de supresión **más amplio** que cualquier ley estatal estadounidense y **no depende de registro alguno**: alcanza a cualquier responsable, corredor incluido. **Lo que EMEA no tiene es el CANAL.** No hay registro obligatorio de corredores, no hay plataforma central, y por tanto **no hay «una solicitud al Estado»**: hay que escribir a cada empresa, una por una.

**Y aquí el regulador sí produjo cifras propias, que es lo que falta en casi todos los planos de esta KB.** La **acción coordinada de ejecución del EDPB sobre el derecho de supresión** rindió informe en **febrero de 2026** sobre las respuestas de **764 responsables**, de pymes a multinacionales y organismos públicos: **9 autoridades abrieron investigaciones formales** y **23 hicieron indagaciones**. Varias autoridades, la **CNIL** francesa entre ellas, declararon que los hallazgos **orientarán sus inspecciones sectoriales de 2026**. ⭐ **Y existe además un estudio de mercado del EDPB específicamente sobre corredores de datos, fechado 2026-03-04** — ⚠️ **cuyo contenido NO pude recuperar, y se declara como hueco en vez de resumirlo de oído.**

**El suministro de la región, medido y pobre.** De los **1.160** hosts únicos del repo de 4.752★, EMEA aparece como **`.uk` 24** y **`.de` 13**; en el de 912★, **`.uk` 16** y **`.de` 2**; en `Scrubbr`, **cero**. ⇒ 🔴 **La lista abierta no cubre EMEA, y la que mejor la cubriría es CC BY-NC-SA 4.0 — no comercial. Doble bloqueo.**

**La forma de la oportunidad.** 🔴 **En EMEA el entregable NO es un conector: es el INVENTARIO y el EXPEDIENTE.** Porque no hay registro, enumerar quién es corredor en un mercado europeo **es investigación, no extracción** — y es precisamente lo que el estudio del EDPB sugiere que el propio regulador considera un problema abierto. El activo vendible es **el inventario por jurisdicción + la prueba de envío y respuesta por responsable**, con el patrón **señal enviada contra comportamiento observado** de [`privacy-tech-lab/gpc-web-crawler`](https://github.com/privacy-tech-lab/gpc-web-crawler) (**MIT**) como verificador independiente.

⚠️ **No medido:** el estado de las 27 transposiciones no aplica —el RGPD es Reglamento—, pero **sí queda sin medir cuántas solicitudes de supresión reciben realmente los corredores europeos y con qué tasa de respuesta.** Nadie publica ese número y es el que decide si esto es un mercado o un cumplimiento formal.
#### Añadido 2026-12-07 (pase 29) — EMEA · cadena de actores del CRA: **la única región con el deber, la única que inventó una categoría jurídica para el open source — y la que PROHÍBE a esa categoría firmar la conformidad**

**EMEA no es la región líder de este plano: es la región que lo CREÓ.** El Reglamento (UE) 2024/2847 establece la cadena **fabricante / importador / distribuidor** y **añade una cuarta categoría que no existía en el derecho de producto: el *open source software steward*** — persona jurídica, distinta del fabricante, que sostiene de forma continuada software libre destinado a actividad comercial **sin monetizarlo**.

★★★ **LA ASIMETRÍA DE LA REGIÓN, Y ES LA MÁS NÍTIDA DE LAS MEDIDAS EN 29 PASES: EL RÉGIMEN SUAVE SE PAGA CON LA IMPOSIBILIDAD DE FIRMAR.** El *whitepaper* del ORC WG, citando el **considerando 19**: los stewards *«should not be permitted to affix the CE marking»*, y por tanto *«do not provide the full set of CRA documentation for their Projects»*. ⇒ **Europa resolvió el problema de no asfixiar al open source creando un actor con deberes ligeros Y SIN CAPACIDAD DE CERTIFICAR. La consecuencia es que el cumplimiento NO PUEDE DELEGARSE AGUAS ARRIBA, por diseño.**

**Obligaciones del steward, leídas del borrador (art. 24):** (1) política de ciberseguridad documentada y verificable, que debe **fomentar la notificación voluntaria** del art. 15; (2) **cooperación con las autoridades de vigilancia del mercado *«at their request»***; (3) notificación del art. 14(1) **sólo en la medida en que el steward participe en el desarrollo**, y del art. 14(3) y (8) cuando el incidente afecte a **la infraestructura que el steward provee para el desarrollo**. **Sin multas administrativas.** ⚠️ **Los mantenedores voluntarios individuales quedan FUERA de ámbito, y «most Open Source projects today, especially small ones, do not have a steward».**

**Suministro de la región: es el único que existe, y es UNA CASA.** `orcwg/*` (**Eclipse Foundation**, Bélgica/Alemania): `cra-hub` **179★/55 forks** (CC-BY-4.0), `cra-attestations` **37★/13f** (**MIT** — la única pieza empotrable del plano), `cra-due-diligence` 4★, `orcwg` 36★, `cra.orcwg.org` 1★; más `OpenChain-Project/CRA-Compliance` (29★, CC-BY-4.0, marco **organizacional**) y `SCHUNK-SE-Co-KG/TARATool` (10★, **GPL-3.0**, publicado por **un fabricante industrial alemán real**). ⚠️ **Y los dos documentos doctrinales son BORRADORES que prohíben citarse como otra cosa.**

⚠️ **CALENDARIO — SECUNDARIO, NO VERIFICADO CONTRA EL DIARIO OFICIAL** (`eur-lex.europa.eu` y `digital-strategy.ec.europa.eu` dieron **HTTP 000** desde esta sesión): notificación del fabricante desde **2026-09-11** (ya vigente), **obligaciones de importador, distribuidor y steward desde 2027-12-11**. ⇒ **La ventana comercial es exactamente ésta: el fabricante ya está obligado y los verificadores de la cadena todavía no.**

🔴 **CONFLICTO QUE NO SE PROMEDIA Y CAMBIA EL CLIENTE:** mayoría de despachos ⇒ **fabricante primero**, con importador y distribuidor limitados a **verificar** el marcado CE y los documentos del **art. 20(2)**; un comentario vinculado a **OpenSSF** ⇒ **importadores y distribuidores son el principal responsable** al poner el producto en el mercado de la UE. **Y la regla de conmutación es la que más afecta a un estudio: quien vende bajo su propia marca o MODIFICA SUSTANCIALMENTE asume los deberes del fabricante.**

**Contexto de mercado de la región** (secundario): IDC proyecta **319.000 M USD** de gasto en IA en EMEA en 2026 (+19,2 % interanual); Accenture vía WEF: **56 %** de las grandes organizaciones europeas **aún no ha escalado** una inversión transformadora en IA. **BCLP registra dudas sobre si la UE mantendrá el ritmo de su agenda tecnológica tras los pasos para retrasar ciertas fases (sobre todo en IA)** ⇒ ⚠️ **el riesgo regulatorio de esta región ya no es sólo «llega una norma»: es «la norma se mueve».**

#### Añadido 2026-12-08 (pase 30) — EMEA · requisitos esenciales del contrato inteligente: **la única región del mundo que aplica SEGURIDAD DE PRODUCTO a un contrato inteligente — y su propio legislador está suprimiendo el artículo por los motivos que esta KB acaba de medir**

**EMEA es el plano, y es el plano completo:** el **art. 36 del Reglamento (UE) 2023/2854 (Data Act)**, aplicable desde el **2025-09-12**, impone a los contratos inteligentes que ejecutan acuerdos de puesta a disposición de datos un régimen de **requisitos esenciales + declaración UE de conformidad + presunción por normas armonizadas**. **Es la arquitectura del marcado CE aplicada a CÓDIGO.** Requisitos: **(a)** robustez y control de acceso; **(b)** terminación e interrupción seguras —mecanismo para terminar la ejecución continuada y **funciones internas que reinicien o detengan la operación**—; **(c)** archivo y continuidad de los datos; y **coherencia con el acuerdo**. Obligado: el **vendedor** de la aplicación, o el **desplegador profesional** si no hay vendedor; **excluido el desarrollo interno exclusivo**.

##### El estado de la norma armonizada, que es lo que decide si hay presunción de conformidad

- Petición de normalización **M/614**, **aceptada por CEN, CENELEC y ETSI en julio de 2025**, con **7 entregables**. Trabajo en **CEN/CENELEC JTC 25** y **ETSI TC DATA**.
- **EN 18235-1:2026** publicada en **marzo de 2026**. ⚠️ **NO está confirmado que cubra contratos inteligentes y no se afirma aquí.**
- Una guía de cumplimiento declara que **a 2026-07-25 ninguna fuente oficial identifica una norma armonizada del art. 36 citada en el DOUE, ni una especificación común adoptada**. ⚠️ **Fuente única y con meses de antigüedad.**
- La Comisión **puede** adoptar **especificaciones comunes** en lugar de la norma (vía Bundesnetzagentur).
- ⇒ 🔴 **Sin norma armonizada no hay presunción de conformidad: el obligado tiene que demostrar el cumplimiento por sí mismo. Eso es trabajo facturable, y es el único de este plano.**

##### 🔴🔴 Y el hecho que cambia la forma del negocio: el legislador propone SUPRIMIR el artículo

El **Digital Omnibus** (propuesta de la Comisión de **noviembre de 2025**, procedimiento **2025/0360(COD)**) **suprimiría el art. 36 sin sustituto**. Motivos declarados: **falta de normas armonizadas**, **incertidumbre de los conceptos clave** y **cargas de cumplimiento potencialmente desproporcionadas**.

- **Consejo:** mandato de negociación del **2026-10-21**, documento **14756/26**, que **mantiene la supresión**. El Consejo declara que la negociación con el Parlamento sólo puede empezar cuando el Parlamento adopte su posición.
- **Parlamento:** ITRE-LIBE sobre **más de 1.750 enmiendas** al informe de junio de 2026. ⚠️ **DISCREPANCIA REGISTRADA Y NO PROMEDIADA: «primavera de 2027» según una fuente, «principios de 2027» según otra.**
- **Sin trílogo abierto.**
- 🟢 **MIENTRAS LA SUPRESIÓN NO SE ADOPTE, EL ART. 36 SE APLICA.**

##### ★★★ La medición que explica la supresión mejor que la exposición de motivos

Medí la **Dataspace Protocol** entera (`eclipse-dataspace-protocol-base/DataspaceProtocol`, Apache-2.0, 24 ficheros `.md`, **115.291 B**), la especificación que implementan EDC, FIWARE, Tractus-X, Catena-X e IDSA: **`contract negotiation` 101 · `contract` 213 · `agreement` 74 · `ODRL` 10**, contra **`smart contract` 0 · `blockchain` 0 · `distributed ledger` 0 · `on-chain` 0**.

⇒ ***!!! **EUROPA ESCRIBIÓ UN RÉGIMEN DE SEGURIDAD DE PRODUCTO PARA LOS CONTRATOS INTELIGENTES QUE EJECUTAN ACUERDOS DE DATOS, Y SU PROPIA ESPECIFICACIÓN NORMATIVA PARA EJECUTAR ACUERDOS DE DATOS NO USA CONTRATOS INTELIGENTES. El deber no carece de suministro: CARECE DE DESTINATARIO.** Y eso es exactamente lo que la Comisión escribe, en sus palabras, al derogarlo.*** !!!***

**La forma de la oportunidad, y es la inversa de la de los 29 planos anteriores:** para la mayoría de los clientes europeos el entregable **no es construir la pieza que falta, es el dictamen de NO aplicabilidad** (Receta 53 de `compose/patterns.md`): dos páginas, evidencia reproducible en un minuto, y fecha de revisión atada al procedimiento **2025/0360(COD)**. Para la minoría que **sí** ejecuta acuerdos con contratos inteligentes, el entregable es el **expediente del art. 36** con el comprobador de la Receta 52 — **y con su incertidumbre marcada por fila, porque no hay norma contra la que estar conforme**.


#### Añadido 2026-12-08 (pase 31) — EMEA · plano del resumen del contenido de entrenamiento: **el único deber del plano que está EJECUTÁNDOSE de verdad, con 39 resúmenes publicados y nota media C**

**El deber.** **Art. 53(1)(d) del Reglamento (UE) 2024/1689 (AI Act).** El proveedor de un modelo GPAI debe publicar un **resumen suficientemente detallado del contenido usado para entrenar el modelo**, **según la plantilla obligatoria de la Oficina de IA** (plantilla + nota explicativa, **2025-07-24**). **Exigible para modelos nuevos desde el 2025-08-02. Poderes de ejecución de la Comisión desde el 2026-08-02.** La nota explicativa fija **cadencia de republicación de al menos cada seis meses** (punto 29) o antes si hay cambio «materialmente significativo».

🟢🟢 **Y EL DATO QUE SEPARA ESTE PLANO DEL PASE 30: EL AI OMNIBUS POSPUSO LOS REQUISITOS DE ALTO RIESGO Y NO TOCÓ ESTE HITO.** El deber del pase 30 (art. 36 del Data Act) lo estaba **suprimiendo su propio legislador**; **este sobrevivió al mismo ómnibus y entró en ejecución.** ⇒ **Es el primer plano de 31 en EMEA donde el riesgo regulatorio NO es que el deber desaparezca.**

**Ejecución, medida:**

| Hecho | Valor |
|---|---|
| Resúmenes publicados y localizados (auditoría independiente, **2026-08-07**) | **39** |
| Evaluados | **38** |
| Modelos estimados **sin** resumen (sin contar los obligados desde 2027) | **20** |
| **Tasa de existencia** (calculada: 39/59) | **66,1 %** |
| Nota media de **transparencia** / **utilidad** | **C** / **C− a D** |
| Proveedores que declararon **dominios rastreados** | 🔴 **0 de 39** |
| Primeras **solicitudes formales de información** de la Oficina de IA a proveedores GPAI con riesgo sistémico | **Emitidas** (primer uso de sus poderes de investigación) |

**Fuente con revisión por pares:** Blankvoort, Pandit & Gahntz (2026) — **DOI 10.1145/3805689.3806755** (ACM FAccT) y *preprint* **DOI 10.5281/zenodo.18803975** (9.ª FAccT, Montreal); autores del **AI Accountability Lab** (Irlanda) con la **Mozilla Foundation**. Cobertura: Euractiv, «AI labs at odds with EU over half-hearted data disclosures».

⚠️ **Capacidad del regulador, que es el límite real:** un análisis recomienda escalar la supervisión GPAI a **al menos 160 personas para 2030**, al considerar insuficientes la plantilla y el presupuesto proyectados. **La ejecución reparte entre la Oficina de IA (GPAI, directo) y autoridades nacionales de vigilancia de mercado**; Irlanda, por ejemplo, con **modelo distribuido**.

🥇 **EL EJEMPLAR A COPIAR ES EUROPEO, PÚBLICO Y ABIERTO:** la auditoría nombra **un solo modelo de referencia — el resumen de la Swiss AI Initiative para Apertus** — y destaca el compromiso de buena fe de **HuggingFace (SmolLM)**. **Todos los defectos nombrados están en proveedores grandes.** ⇒ **Para una propuesta en EMEA no hay que inventar el estándar de calidad: hay que copiar el de un laboratorio suizo y citarlo.**

**Oferta abierta de la región, medida:** `ShaswataTripathy/corpuscard` (MIT, el único que cubre las dos jurisdicciones), `gpailedger/gpai-ledger` (registro sellado, manifiestos y hashes **CC0**), `lexbeam-software/eu-ai-act-mcp` (MIT, 10 herramientas deterministas), `AIAccountabilityLab/gpai-training-transparency` (**5★ y SIN LICENCIA**), más el substrato Apache-2.0 de catálogo (OpenMetadata, DataHub, Croissant). 🔵 **El índice europeo de IA abierta (`osai-index.eu`) es el censo de partida de proveedores con los que este deber se puede ensayar sin cliente.**


#### Añadido 2026-12-09 (pase 32) — EMEA · límite del dato personal: **la región donde el deber EXISTE y su regla NO ESTÁ EN EL ARTICULADO — y donde por eso el entregable es un ARGUMENTO, no una checklist**

**El hecho que ordena la región, leído del texto.** El RGPD **art. 4(1)** define «dato personal» y
**art. 4(5)** define «pseudonimización» —como «tratamiento **de datos personales**», es decir una
TÉCNICA y no un ESTADO—. **Ninguno dice si el dato pseudonimizado sigue siendo personal.** El test
está en el **considerando 26** («medios que razonablemente puedan ser utilizados») y la regla
operativa la fijó el **TJUE en C-413/23 P**, *CEPD / JUR*, **2025-09-04**, **ECLI:EU:C:2025:645**:

- el dato pseudonimizado **no es personal siempre y para todos**: depende de si **ese destinatario** tiene medios razonables de reidentificar;
- la identificabilidad se juzga **en el momento de la recogida y desde la perspectiva del responsable**, de modo que **pseudonimizar después no borra** el deber de informar ya nacido;
- las **opiniones personales** son datos personales.

**El caso de fondo:** la **JUR** compartió **1.104 comentarios pseudonimizados** de accionistas con
Deloitte, y el **CEPD** apreció infracción del deber de informar.

⚠️ **Y un complemento del regulador que hay que citar junto a la sentencia:** las **Directrices
01/2025 del CEPD sobre pseudonimización**, adoptadas en el **plenario de enero de 2025**
(**consulta pública cerrada el 2025-03-14**), que tratan la pseudonimización como apoyo al art. 5,
al art. 25 y al art. 32, con ejemplos trabajados en anexo.

⇒ ***!!! **LA CONSECUENCIA COMERCIAL ES ESTRUCTURAL, NO DE MATIZ: EN EMEA **NO SE PUEDE VENDER UNA CHECKLIST**. EL TEST ES RELACIONAL —DEPENDE DEL PAR (DATO, DESTINATARIO) Y DE LA FECHA—, ASÍ QUE **NO ES UNA PROPIEDAD DEL DATASET** Y NINGÚN MOTOR DE ANONIMIZACIÓN PUEDE DEVOLVERLO. EL ENTREGABLE ES UN **DICTAMEN FECHADO POR DESTINATARIO**, CON LOS MEDIOS CONSIDERADOS Y LOS DESCARTADOS. ES SERVICIO CON SOPORTE DE SOFTWARE, NO PRODUCTO.*** !!!

**Oportunidad.** `Receta 59` (el dictamen por destinatario) y `Receta 60` (la tabla de procedencia
por parámetro **con la columna de CAPA**). La pieza diferencial frente a cualquier competidor es
**decir de qué capa viene cada afirmación**: de los seis parámetros del dictamen, **dos —y son los
dos que deciden— vienen de una sentencia que no está en ningún espejo abierto.**

🔴 **Y el riesgo de método, medido:** el corpus abierto de legislación de la UE
(`lexifina/european-union-law`) tiene el RGPD **al día** —`gdpr/` declara «2 versiones, última en
vigor **2018-05-23**», correcto porque el reglamento no se ha modificado desde el *corrigendum*— y
**aun así no sirve**: `"reasonably likely"` mide **0 en todo artículo del RGPD** (frente a 19+ en
otros actos del mismo repo), `"singling out"` mide **0 en el repo frente a 45.184 en GitHub**, y las
**4 rutas de considerando probadas dan 404**. **El corpus no tiene considerandos, y de los 409 repos
`*-caselaw` de esa organización, 0 son del TJUE.**

🔵 **Contexto de adopción:** IDC sitúa a **~dos tercios de las organizaciones EMEA en fases
tempranas** de madurez de IA, y la OCDE recoge que **la mitad de las pymes encuestadas** señala la
**falta de competencias** —no la regulación— como barrera principal. ⚠️ **Las fechas del régimen de
alto riesgo del AI Act están en contradicción abierta entre fuentes** (agosto 2026 frente a «finales
de 2027 o más tarde»): **no promediar; verificar antes de citar.**

⚠️ **NO MEDIDO:** el **texto de la sentencia** (`curia.europa.eu` **no resuelve DNS** aquí, igual que
`eur-lex.europa.eu`, **9.ª pasada consecutiva de la flota**); **el sentido del fallo está en disputa
entre fuentes secundarias** —unas dicen que el Tribunal **anuló** la sentencia del Tribunal General,
otra que **desestimó** el recurso— y **no pude resolverlo contra el original**; el **texto final de
las Directrices 01/2025**; y **`C-474/24`** (*NADA Austria*, Gran Sala, 2026-07-14), que un corpus
alemán de 2.031★ glosa como caso de alcance del **dato de salud** mientras el comunicado oficial lo
describe como asunto de **publicación de sanciones antidopaje**: **glosa no confirmada, no citar.**

#### Añadido 2026-12-10 (pase 33) — EMEA · control de exportación de software criptográfico: **la única región con una autorización pensada para el caso de Globant, y está acotada por FASE DEL CICLO DE VIDA**

**El régimen.** **Reglamento (UE) 2021/821**, recast en vigor desde septiembre de 2021, con **texto
consolidado en EUR-Lex fechado el 2026-09-21**. El recast creó **dos autorizaciones generales de la
Unión** nuevas, y las dos son exactamente las del plano:

| Autorización | Anexo | Qué cubre | Condiciones que importan |
|---|---|---|---|
| **EU007** — transferencia **intragrupo** de software y tecnología | II (sección G según varias fuentes) | Casi todo el Anexo I, a filial íntegramente participada o a hermana | 🔴 **Sólo para DESARROLLO comercial de producto: el uso en PRODUCCIÓN no está permitido.** Exige **ICP** (Programa Interno de Cumplimiento). **La MATRIZ debe estar en un Estado miembro o en país EU001** (Australia, Canadá, Japón, RU, EE.UU.). Excluye *intrusion software*, interceptación y vigilancia |
| **EU008** — **cifrado** | II (sección H según varias fuentes) | Artículos de **Categoría 5 Parte 1** no destinados a información clasificada ni a seguridad nacional | Sólo normas criptográficas **publicadas o comerciales**, **no** diseñadas específicamente para uso gubernamental, y **funcionalidad criptográfica que el usuario no pueda alterar con facilidad**. **Debe declararse en la declaración aduanera.** Todos los destinos salvo los de la parte 2 |

⇒ ***!!! **EU007 ES EL INSTRUMENTO MÁS DIRECTAMENTE APLICABLE A UNA EMPRESA DE ENTREGA GLOBAL QUE
APARECIÓ EN ESTE PASE, Y SU LÍMITE ES EXACTAMENTE EL MOMENTO EN QUE UN PILOTO PASA A PRODUCCIÓN. LA
MISMA TRANSFERENCIA, ENTRE LAS MISMAS DOS ENTIDADES, ES LEGAL EN DESARROLLO E ILEGAL EN
PRODUCCIÓN.*** !!! 🔴 **Y su parámetro de elegibilidad NO está en la persona ni en el artefacto:
está en la SEDE DE LA MATRIZ DEL GRUPO. Es un tercer denominador, distinto del estadounidense y del
japonés.**

⚠️⚠️ **CONFLICTO DE FUENTES QUE NO PROMEDIÉ (`G33-3`).** La actualización 2026 del Anexo I se
atribuye a **Delegated Regulation (EU) 2026/2288**, pero **la fecha baila**: el sitio de comercio de
la Comisión la da como **adoptada el 2026-09-14** y otra fuente como **publicada el 2026-11-19**; un
rastreador tercero cita además **2025/2003**, que es **otro instrumento**. **No es citable a cliente
hasta leerlo en EUR-Lex, que no resuelve DNS desde aquí.** ⚠️ **Tampoco verifiqué si las exclusiones
de destino de EU008 incluyen China y Hong Kong: las fuentes discrepan (`G33-4`).** ⚠️ **Y la
afirmación de que EU007 cubre exportaciones a Argentina, Brasil, Chile, India e Indonesia
CONTRADICE la lista EU001 que las propias fuentes dan; NO LA USO (`G33-5`).**

🔵 **Calendario propio:** la Comisión debe evaluar el Reglamento **entre el 2026-09-10 y el
2028-09-10**, de modo que el marco puede moverse dentro del horizonte de un contrato plurianual.

🔵 **Contexto de mercado de IA de la región, `secondary`:** IDC sitúa el gasto en IA de EMEA en
**319.000 M USD en 2026**, **+19,2 %** interanual, y a la vez mide que **el 59 % de las
organizaciones de EMEA descontinuó un proyecto de IA**; la restricción, según su lectura, ya no es
viabilidad técnica sino **gobernanza, confianza y resiliencia**. Accenture (vía WEF) sostiene que el
**56 % de las grandes organizaciones europeas** aún no ha escalado una inversión transformadora.

##### Oportunidades — control de exportación de software criptográfico · EMEA

1. 🟢 **El ICP como entregable, porque EU007 lo EXIGE.** No es un documento de buenas prácticas: es
   **condición de elegibilidad** de la autorización que una multinacional necesita para mover
   software entre sus propias filiales. **Entregable: ICP + mapa de filiales + prueba de que la
   matriz cumple el requisito de sede.**
2. 🟢 **El dictamen de FASE, que es el hallazgo vendible de esta región.** Revisar qué
   transferencias intragrupo del cliente son «desarrollo de producto» y cuáles ya son
   **producción** — porque las segundas **no** están cubiertas por EU007 y casi nadie lo ha mirado.
3. 🟢 **El dictamen de EU008 sobre el propio producto**, que es una lista de comprobación corta y
   objetiva: ¿usa sólo normas publicadas o comerciales? ¿puede el usuario alterar la funcionalidad
   criptográfica? ¿se está declarando en aduana? **Las tres son verificables leyendo código y
   configuración.**
4. 🔴 **Hueco de substrato medido:** `DanceNitra/dual-use-checker` se declara verificador del
   2021/821 y su `README` es **una línea**. ⇒ **no hay implementación abierta del Anexo I europeo
   más allá de la tabla de referencia de `yooleee/dual-use-navigator` (2.652 entradas UE, de las que
   sólo 73 de 93 códigos de Cat 1 llevan texto de `items_controlled`).**
#### Añadido 2026-12-10 (pase 34) — EMEA · soberanía digital del puesto de trabajo: **la única región con deber, presupuesto Y CÓDIGO — y el código de la suite francesa es MIT, 39 repos y 17.028★, lo que REFUTA una conclusión de esta propia KB**

##### 🥇🥇🥇 LA AUTOCORRECCIÓN DEL PASE, Y ES DE ESTA KB CONTRA SÍ MISMA

Un pase anterior de esta KB publicó, con dos mediciones a dos días de distancia:

> «**0** … Segunda medición idéntica, 2 días después. **La soberanía europea no es un artefacto de
> código: es regulación, procurement y datacenters.**»

🔴 **Esa conclusión es FALSA, y la causa es el instrumento, no el mundo.** La medición se hizo
buscando **la palabra** `sovereign` con un piso de estrellas. La soberanía europea **sí** es un
artefacto de código — sólo que **ninguno de sus repos se llama «sovereign»**, porque están en
francés, en alemán, o se llaman `docs`.

🟢 **Medido por mí este pase, `gh api search/repositories q='org:suitenumerique'`, censo COMPLETO de
los 39 repos:**

| Métrica del censo | Valor |
|---|---|
| Repos en la organización | **39** |
| **MIT** | **29 (74 %)** |
| Copyleft | **exactamente 1** — `suitenumerique/projects`, AGPL-3.0 |
| WTFPL | 1 (`hackdays2025`) |
| **Sin campo de licencia** | **8** |
| Repo mayor | **`suitenumerique/docs` — 17.028★, MIT, empujado el 2026-12-10** |

📌 **La regla que se cae: un censo por palabra clave no mide un plano cuyo vocabulario es nacional.
Enumerar la ORGANIZACIÓN, no buscar el adjetivo.** Es la misma clase de error que el pase 50 de
`travel` arregló enumerando el árbol en vez de adivinar nombres de fichero.

##### 🟢 El censo de la suite francesa, fila por fila (leído del fichero, no del badge)

| Repo | ★ | Licencia (bytes del fichero) | Papel |
|---|---|---|---|
| [suitenumerique/docs](https://github.com/suitenumerique/docs) | 17.028 | **MIT** (1.125 B, sha `2c4223fd904d`) | Editor colaborativo — el reemplazo de Google Docs |
| [suitenumerique/meet](https://github.com/suitenumerique/meet) | 2.535 | **MIT** | Videoconferencia sobre LiveKit |
| [suitenumerique/drive](https://github.com/suitenumerique/drive) | 499 | **MIT** (1.125 B, sha `af74c521400b`) | Ficheros y gestión documental |
| [suitenumerique/people](https://github.com/suitenumerique/people) | 146 | **MIT** | Gestión de buzones |
| [suitenumerique/conversations](https://github.com/suitenumerique/conversations) | 85 | **MIT** (1.125 B, sha `2c4223fd904d`) | **La capa agéntica del Estado francés** |
| [suitenumerique/projects](https://github.com/suitenumerique/projects) | 57 | **AGPL-3.0** | El único copyleft de los 39 |
| [suitenumerique/messagerie](https://github.com/suitenumerique/messagerie) | 12 | **NINGUNA** | 🔴 El correo — la pieza que más hace falta para sustituir a Microsoft **no tiene licencia** |

🥇 **Y un dato de instrumento que sale gratis de esta tabla:** `docs`, `conversations` y `drive`
tienen ficheros de licencia de **exactamente 1.125 B los tres**, y **`drive` difiere de los otros
dos en el hash** (`af74c5…` vs `2c4223…`): lo único que cambia es el año del copyright, 2025 contra
2023. ⇒ **Dos ficheros de la MISMA organización, idéntica longitud, contenido distinto. La longitud
en bytes NO es un control de identidad**, ni siquiera dentro de un mismo dueño. (Corrige el uso del
par `(digest, longitud)` como invariante que la flota viene arrastrando.)

##### 🔵 El deber, el presupuesto y la puerta de procurement (terceros, no verificable desde este entorno)

| Hecho | Valor | Reserva |
|---|---|---|
| Paquete de Soberanía Tecnológica | **COM(2026) 503**, de **2026-06-03** | 🔵 `eur-lex.europa.eu` no resuelve aquí |
| Cloud and AI Development Act | **COM(2026) 502** | 🔵 Propuesta: **no es ley todavía** |
| Estrategia europea de código abierto | catálogo UE + red de OSPO + **objetivo de 30 M de usuarios de herramientas abiertas de colaboración para 2030** | 🔵 |
| «Open Source first» en compra pública | **pedido por el Parlamento Europeo; NO adoptado en pleno** — la Comisión pide a los Estados *fomentar* el código abierto | 🔵 ⚠️ No venderlo como mandato |
| Marco de nube soberana | **hasta 180 M EUR, 6 años** (abril 2026), Scaleway entre los adjudicatarios | 🔵 |
| Criterios de puntuación del marco | control legal, resiliencia operativa, transparencia de cadena de suministro, **apertura tecnológica**, seguridad, exposición a injerencia extra-UE | 🔵 |
| Gasto IA EMEA 2026 | **319.000 M USD, +19,2 %** | 🔵 IDC |
| Proyectos de IA discontinuados | **59 %** de organizaciones | 🔵 IDC |

##### 🔵 Alemania: el programa con más usuarios del plano — y **su código no está en GitHub**

**openDesk**, de **ZenDiS** (centro federal alemán para la soberanía digital):

- **≈ 200.000 usuarios** contratados por administraciones alemanas (heise, agosto 2026), **sólo
  +40.000 desde octubre de 2025**. 🔵 Cita de segunda mano; ⚠️ **y el delta es la noticia: el
  crecimiento es lento, no explosivo.**
- **Acuerdo marco ZenDiS–BWI** (la casa de sistemas de las fuerzas armadas alemanas), **Q2 2026,
  plazo inicial de 7 años**.
- **Programa de socios desde 2026-09-23**, y aquí está la puerta: el proveedor aprobado debe tener
  **atestación BSI C5 y SEAL Level 3 del European Cloud Sovereignty Framework**. 🥇 **Eso no es un
  requisito técnico, es un requisito de auditoría — y es exactamente lo que un estudio puede
  producir.**
- **Open Productivity**: seis de los fabricantes detrás de openDesk constituyeron una *joint venture*
  para vender a empresas y operadores de infraestructura crítica.
- ⚠️ **Y un incidente que hay que conocer antes de recomendarlo:** ZenDiS comunicó el **2026-09-23**
  la **exposición accidental de las claves de firma** de imágenes de contenedor y *charts* de Helm en
  un cambio de CI. Dice no conocer compromiso alguno. 🔵

##### 🔴🔴 LA TRAMPA DE MEDICIÓN DEL PASE, Y ES LA PEOR QUE HE VISTO EN ESTE PLANO

🟢 **Medido por mí:** `search/repositories q='opendesk'` → **total_count = 360**. Y los seis
primeros por estrellas son:

| Repo que devuelve la consulta | ★ | Qué es **de verdad** |
|---|---|---|
| `useopendesk/opendesk` | 527 | **Bandeja de soporte y chat en vivo.** No tiene relación |
| `timrolls/Opendesk` | 514 | **Ficheros de diseño CNC para muebles** (último empuje: 2019) |
| `vitalops/opendesk` | 95 | Herramienta de *computer use* |
| `kanwalnainsingh/OpenDesk` | 82 | Reserva de escritorios de oficina |
| `banbu1118/OpenDesk` | 27 | Plataforma de VDI |

🔴 **CERO de los 360 es la suite soberana alemana.** Su código vive en **OpenCoDE
(`gitlab.opencode.de`), no en GitHub** 🔵 — y desde este entorno **no es verificable: el host no
resuelve** (ver nota de método). ⇒ **Un censo hecho sólo con GitHub sobre el programa de puesto de
trabajo soberano más grande de Europa devuelve 360 repos y acierta ninguno, mientras puntúa un
«hallazgo» de 527★ que es software de atención al cliente.** Declararlo como ausencia sería el
error; es **invisibilidad del instrumento**.

🟢 **El control positivo que sí funciona:** `q='opendesk sovereign workplace'` → **total_count = 1**,
y ese 1 es real y es del plano: **`Nraitschew/opendesk-mcp`, 1★, Apache-2.0** (11.348 B leídos),
servidor MCP de sólo lectura para openDesk. **La capa agéntica de una suite con 200.000 usuarios
contratados y un marco de 7 años con el ejército alemán es UN repo de UNA estrella.**

##### 🔵 Francia: el programa con más código

- **La Suite numérique**, de **DINUM**; arranque oficial **2026-01-27**, objetivo declarado de
  **500.000 puestos migrados para 2027**, y **≈ 40.000 agentes** probándola en abril de 2026.
  🔴 **Fuente única (un solo medio): tratar los dos números como no confirmados.**
- Componentes citados: **Docs, Visio (`meet`), Grist, Tchap, ProConnect**. 🟢 Grist es
  [gristlabs/grist-core](https://github.com/gristlabs/grist-core), **12.179★, Apache-2.0** (11.351 B
  leídos) — **y es de origen estadounidense**: la suite soberana francesa integra una pieza
  norteamericana, lo que es coherente con la postura brasileña de este mismo pase (soberanía ≠
  autarquía).

##### Oportunidades — soberanía digital del puesto de trabajo · EMEA

1. 🟢 **El servidor MCP de La Suite, y es el hueco más limpio de la KB en semanas.** `docs` tiene
   **17.028★** y su capa agéntica son **cuatro repos comunitarios con 0★ los cuatro**
   (`JonasDoebertin/`, `virtUOS/`, `Bone2510/`, `CoopCodeCommun/lasuite-docs-mcp`, **MIT los cuatro**).
   Y `conversations` —el agente del propio Estado— **es cliente MCP y hoy tiene exactamente UN
   conector: `data.gouv.fr`**. ⇒ **La pieza que falta es el servidor MCP de los documentos del
   organismo, y el cliente que lo consumiría ya existe, es MIT y lo mantiene DINUM.**
2. 🟢 **El expediente SEAL Level 3 + BSI C5 para openDesk.** Es un requisito de atestación con nombre
   y fecha (2026-09-23), y es el único camino a vender openDesk como servicio. **Entregable: el
   expediente, no el software.**
3. 🟢 **La licencia que falta en `messagerie`.** El correo de la suite francesa **no tiene fichero de
   licencia**. Para un organismo que lo despliegue, eso es un bloqueo de procurement, y resolverlo
   (contribución upstream) es una entrada de bajo costo y alta visibilidad.
4. ⚠️ **Lo que NO hay que vender como mandato:** «Open Source first». **Lo pidió el Parlamento, no lo
   adoptó la Comisión.** Y el paquete COM(2026) 503/502 **es propuesta**.
5. ⚠️ **Hueco declarado (`G34-2`):** EMEA aquí es, de hecho, **Alemania + Francia + marco UE**. No
   quedaron medidos Países Bajos (citado como socio del desarrollo), ni Suiza (ensayo de 172 puestos,
   🔵), ni ningún país de Oriente Medio o África de la región. **No prometer cobertura EMEA.**

#### Añadido 2026-12-11 (pase 35) — la reserva legible por máquina en EMEA: **la única región con un deber real, y el formato que lo satisface NO está decidido**

**El hecho que ordena la región:** el **art. 53(1)(c) del AI Act** obliga al proveedor de IA de
propósito general a **identificar y respetar** la reserva del **art. 4(3) de la Directiva (UE)
2019/790**, aplicable a modelos nuevos **desde 2025-08-02**. **El Reglamento no nombra formato.**
El **Código de Buenas Prácticas** de la GPAI, **Medida 1.3**, nombra `robots.txt` «consistent with
**RFC 9309**».

⚠️ **Y aquí está la incertidumbre que más dinero mueve, publicada como incertidumbre:** las fuentes
**se contradicen** sobre si la Medida 1.3 reconoce **sólo** `robots.txt` o si se extiende a *«other
appropriate machine-readable protocols»* (lectura de Freshfields), lo que decidiría si **TDMRep** y
**aipref** cuentan. 🔴 **No leí el texto oficial** (`G35-2`). **De esa frase depende si cuatro de
los cinco formatos sirven.** 🔵 Además, la Comisión **abrió consulta el 2025-12-01** para un
protocolo europeo armonizado de opt-out; **no consta adoptado**.

##### Oportunidades — reserva legible por máquina · EMEA

1. **Emisor multi-formato** (Receta 69): es **la única región donde el entregable es conformidad**,
   y por eso la que tolera mayor precio. Emitir en los cinco formatos cuesta casi lo mismo que en
   uno y **cubre la ambigüedad de la Medida 1.3**.
2. **Auditoría de reserva como servicio recurrente**: el censo da **`total_count = 0`** en
   herramientas de acreditación. **No hay competencia de producto abierto.**
3. ⚠️ **Advertir del copyleft del tier de emisión**: las dos piezas de CMS que declaran la reserva
   son **GPL-2.0-or-later** y **GPL-3.0**. **La pasarela (`anubis`) es MIT y es la única
   revendible cerrada.** Un estudio que no mire esto entrega GPL sin saberlo.
4. **Seguir `aipref` sin depender de él**: borradores a 12-2026, hito incumplido (**2026-08-31**).
   Emitir `Content-Usage` es barato; **comprometer una arquitectura a él, no**.

⛔ **NO MEDIDO en esta región:** el texto oficial de la Medida 1.3, el del art. 53(1)(c) y el del
art. 4(3) (`G35-1`, `G35-2`, `G35-3`); la sentencia alemana de 12-2025 sobre legibilidad por
máquina aparece en **un solo blog secundario** y **no la uso** (`G35-4`); Reino Unido, Suiza,
**África y Oriente Medio**: sin medir salvo un único hallazgo de repositorio (`G35-8`).

#### Añadido 2026-12-11 (pase 36) — EMEA · evidencia de conformidad del dispositivo conectado: **la única región con deber obligatorio Y ruta de autodeclaración — y el interruptor que decide el coste es una DECISIÓN DE DISEÑO de días**

🥇 **El hecho que ordena la región.** El **Acto Delegado (UE) 2022/30** activó los art. 3(3)(d),
(e) y (f) de la RED y es **obligatorio desde el 2025-08-01**: (d) protección de la red para equipo
radioeléctrico conectado a internet, (e) privacidad —que alcanza además a equipo de **puericultura,
juguetes y wearables** que trate datos personales, de tráfico o de localización— y (f) protección
frente al fraude para equipo que permita transferir dinero o moneda virtual. La norma armonizada
**EN 18031-1/-2/-3** se citó en el DOUE por la **Decisión de Ejecución (UE) 2025/138**
(⚠️ fuentes en conflicto: **28** y **30** de enero de 2025 — `G36-4`).

🥇🥇 **EL INTERRUPTOR DE COSTE, Y ES EL ENTREGABLE MÁS RENTABLE DEL PLANO.** La presunción de
conformidad por el **Anexo II (autodeclaración)** sólo se sostiene si la norma se aplica **íntegra
y sin activar ninguna restricción**. Las restricciones citadas afectan a la **imposición de
contraseña** (cláusulas **6.2.5.1** y **6.2.5.2**), al **control de acceso parental** en EN 18031-2
y a las **categorías de implementación de actualización de seguridad** en EN 18031-3 (**6.3.2.4**).
**La de contraseña se puede EVITAR por diseño** aplicando esas dos cláusulas y eliminando la vía
opcional «sin contraseña». ⇒ **Una decisión de ingeniería de días mueve al cliente de
«autodeclaro» a «pago un organismo notificado».**
⚠️ **`G36-4`: las fuentes DISCREPAN sobre si la aplicación parcial manda al organismo notificado el
producto COMPLETO o sólo el requisito que falla. Es exactamente la diferencia de coste, y no la
pude cerrar.**

🔵 **El Reino Unido es el otro deber de la región, y su incumplimiento está MEDIDO.** La **PSTI
Act** rige desde el **2024-04-29**: fabricantes, importadores y distribuidores deben acompañar
cada producto de un ***statement of compliance*** que identifique producto y fabricante, declare la
ruta de conformidad y fije el **período de soporte**, y **conservarlo 10 años** o el período de
soporte, el mayor. Enforcement en la **OPSS**, con notificaciones de cumplimiento, de retirada y
sanciones de hasta **10 M£ o el 4 % de la facturación mundial** (y hasta **20.000 £/día** por
infracción continuada). 🔴 **Y la realidad: la OPSS evaluó 82 productos conectados en su primer
año y el 75 % de los que estaban en ámbito incumplía en algún grado; NINGUNO de sus informes hasta
03-2026 recoge una acción PSTI.** Un estudio independiente encontró que **sólo 14 de 117**
fabricantes con web británica publican un *statement of compliance* (comprobado **2026-10-23**).
📌 **Deber vigente + incumplimiento masivo + regulador que todavía avisa en vez de multar = la
ventana para vender remediación ANTES de la primera sanción, y esa ventana se está cerrando.**

🥇 **El único artefacto abierto publicado por un Estado en todo el plano es de esta región:**
**`BSI-Bund/ConformXpert`** (oficina federal alemana), evaluación de conformidad de IoT de consumo
contra **ETSI EN 303 645**. ⚠️ **Y es EUPL-1.2 (13.827 B · `6fc9e709ccbf`): copyleft, no
permisiva** — reutilizable, pero no empaquetable en cerrado sin analizar la obligación.

### Qué se vende aquí

- ✅ **La auditoría de restricciones de EN 18031**: días de trabajo, resultado binario y de alto
  impacto económico (autodeclaración vs organismo notificado).
- ✅ **El expediente técnico + declaración UE de conformidad**, industrializado. El substrato
  permisivo existe: `zealience/en18031-vulnerability-documentation` (MIT) para GEC-1 e
  `inovasense/en18031-checklist` (CC0-1.0).
- ✅ **Remediación PSTI británica** con el dato del 75 % en la mano.
- ⚠️ **Y la reserva temporal que hay que decir al cliente:** fuentes secundarias afirman que el
  **Reglamento Delegado (UE) 2026/339 derogaría** el acto que hizo obligatorios esos tres puntos, y
  que el **CRA aplica plenamente desde el 2027-12-11**. **NO LO PUDE CONFIRMAR y las fuentes
  discrepan** (`G36-3`). **No cotizar un programa plurianual europeo sin leer el DOUE.**

⛔ **NO MEDIDO en esta región:** la serie horizontal **EN 40000** (una fuente la da como **no
citada aún** en 09-2026, sin confirmar); ningún texto del DOUE leído de primera mano
(`eur-lex.europa.eu` **inalcanzable**, `G36-1`); África subsahariana y Oriente Medio **no
alcanzados** (`G36-9`).


#### Añadido 2026-12-12 (pase 37) — EMEA · identidad del componente de software: **la única región con un DEBER ESTATUTARIO y una FECHA — y el deber no dice en qué formato cumplirlo**

🎯 **La contradicción que define la región, y es la mejor noticia comercial del pase:** el
**Reglamento (UE) 2024/2847 (CRA)** sí obliga a un SBOM —está en el **Anexo I, Parte II**— y **NO
NOMBRA NINGÚN FORMATO**. La Comisión **podría fijarlo por acto de ejecución y a finales de octubre de
2026 NO lo había hecho** (secundaria). ⇒ **Hay un deber legal cuyo cumplimiento técnico está
indeterminado.** **Esa indeterminación es el encargo**: alguien tiene que decidir el formato, y esa
decisión es de arquitectura (`Receta 79`).

**El calendario, con dos fuentes que coinciden:** las obligaciones de **notificación del artículo 14
se aplican desde el 2026-09-11** — **ya están vigentes** — y la **aplicación plena, incluido el
deber de SBOM, desde el 2027-12-11**. ⚠️ **Y la consecuencia operativa que une las dos fechas: la
ventana de notificación de 24 horas EXIGE poder identificar el componente explotado AHORA, con un
deber de SBOM que todavía no es exigible.** ⇒ **El cliente tiene hoy la obligación de responder y
no tiene todavía la obligación de tener el inventario con el que responder. Ese desfase de quince
meses es la venta.**

✅ **`G36-3` CERRADA — la pregunta que el pase 36 marcó como «la de más valor para el pase 37».** El
**Reglamento Delegado (UE) 2026/339** existe, y **dos secundarias independientes ahora CONVERGEN**
(el pase 36 las encontró discrepando): **adoptado el 2026-02-16**, **publicado en el DOUE el
2026-04-29**, **deroga el Reglamento Delegado 2022/30 con efecto desde el 2027-12-11**, la fecha de
aplicación del CRA, **para evitar dos regímenes de ciberseguridad solapados**. Su **considerando 3**
afirma que el Anexo I del CRA «include all the elements» del **art. 3(3)(d), (e) y (f) de la RED**.
⚠️ **La ventana de transición importa para un cliente real: los equipos puestos en el mercado entre
el 2025-08-01 y el 2027-12-10 siguen bajo RED** (con **EN 18031** como norma armonizada) **y la
vigilancia de mercado sobre ellos continúa después de la derogación.** ⇒ **Un fabricante con catálogo
vivo va a tener DOS regímenes a la vez en su cartera durante años, no una migración limpia.**
🔴 **Fechas SECUNDARIAS: `eur-lex.europa.eu` sigue rechazado (`G37-1`).**

**Quién fija el formato de hecho, al no fijarlo la ley:** el **BSI alemán acepta CycloneDX 1.6+ y
SPDX 3.0.1** ⚠️ **fuente única, grado C — no citar como requisito** (`intel/trends.md`, grados de
fuente). ⇒ **En ausencia de acto de ejecución, el que manda es el regulador NACIONAL, y eso
fragmenta el mercado único exactamente en la capa que este plano cubre.**

🔵 **Y el movimiento legislativo que puede mover todo:** el Consejo adoptó posición sobre el paquete
de simplificación **«Digital Omnibus» en octubre de 2026** y **el Parlamento aún no ha actuado**.
⚠️ **La fuente no dice que el paquete toque el CRA.** **No usarlo como argumento; sí vigilarlo.**

🥇 **Oportunidad, y es la de mayor valor de las cuatro regiones:** **el motor del reloj del artículo
14** — dado un aviso, decidir en minutos si un producto del catálogo contiene el componente
explotado, y **dejar registro de por qué sí o por qué no**. Se construye con `Receta 77` sobre
`dependency-track` + `osv.dev`, y **se justifica solo: la obligación ya está vigente desde
septiembre.** **Es el único sitio del plano donde no hay que explicar por qué hace falta.**

#### Mandato de factura electrónica — EMEA (pase 38, 2026-12-12)

**La región con el calendario más denso y el substrato más grande — y con el deber partido en DOS
obligaciones separadas por años.** Fuentes **SECUNDARIAS** (`G38-1`), conflictos registrados:

| País | Obligación | Fecha | Canal |
|---|---|---|---|
| **Italia** | emitir+recibir, **sin umbrales desde 2024-01** | **2019** | **SdI** (clearance nacional), FatturaPA |
| **Bélgica** | emitir+recibir B2B estructurado | **2026-01-01** | **Peppol BIS Billing 3.0** |
| **Francia** | recibir todos + emitir grandes y medianas | **2026-09-01**; pequeñas **2027-09** | **plataformas acreditadas (PA, antes PDP)** |
| **Alemania** | **recibir desde 2025-01**; **emitir** >€800 k | **2027-01**; resto **2028-01** | modelo descentralizado, Peppol |
| **Polonia** | KSeF | en curso | KSeF nacional |
| **UE (ViDA)** | B2B intra-UE estructurado | **2030-07-01** (una fuente dice 2028–2030) | EN 16931 |

🥇 **El hecho que decide el plan de proyecto: en Alemania RECIBIR y EMITIR están separados por DOS
AÑOS.** Un campo único «fecha del mandato» pierde el encargo; la clave correcta está en la Receta 83.

**La norma, y está PARTIDA POR DENTRO** (fuente secundaria: la propia página de la Comisión sobre
cómo obtener la norma): **las partes 1 y 2 de EN 16931 son GRATUITAS desde el 2019-01-15** por
acuerdo entre **CEN** y la Comisión; **las partes 3 a 6 —las *syntax bindings*, guías y
metodología— SE VENDEN** por los organismos nacionales de normalización. ⚠️ **No medí el precio
real en euros (`G38-3`): sólo vi listados de revendedor en USD (179,28 y 93,22), que no son el
precio oficial de CEN.** ⇒ **Es gratis la parte que la ley cita y se vende la parte que hay que
implementar**, y ese coste no aparece en ninguna
comparativa de herramientas. ⚠️ **`EN 16931-1:2026` retiró la edición de 2017** (fecha en conflicto:
18-mar vs. mayo de 2026), **y la de 2017 sigue siendo conforme durante la migración**.

🔴 **Y los dos artefactos que deciden la validez son los dos que no se pueden embarcar:**
`OpenPeppol/peppol-bis-invoice-3` **sin licencia** (582 ficheros, 2.187 asserciones Schematron, 223
códigos `BR-`) y `ConnectingEurope/eInvoicing-EN16931` **EUPL-1.2, recíproca** (la API dice
`NOASSERTION`). **El substrato comunitario, en cambio, es permisivo sin excepción:** `peppol` **822**
repos, `xrechnung` **784**, `KSeF` 839, `chorus pro` **103**, con techo 961★.

⇒ **Oportunidad:** **el validador desplegable en casa del cliente** (`itplr-kosit/validator`
Apache-2.0, que ejecuta las reglas sin redistribuirlas) **y el conector multi-país sobre `gobl`**
(Apache-2.0). **La primera hora facturable es el expediente de la Receta 83 para los cinco países
del cliente, porque las fuentes se contradicen y el conflicto hay que registrarlo, no promediarlo.**


#### Función de seguridad definida por software — EMEA (pase 39, 2026-12-13)

🥇 **LA REGIÓN DEL PLANO, con la única fecha dura — y su tier tiene 20 repos y 19 a CERO estrellas.**

**El instrumento:** **Reglamento (UE) 2023/1230 de Máquinas**, que **deroga la Directiva 2006/42/CE
y se aplica el 2027-01-20** — **a cinco semanas de este pase**. Lo que lo hace un plano de
*technology* y no de industria pesada: por primera vez **el software que garantiza una función de
seguridad es un COMPONENTE DE SEGURIDAD** por derecho propio, y las **máquinas con comportamiento
total o parcialmente autoevolutivo basado en aprendizaje automático** entran en el **Anexo I
Parte A**, la lista que obliga a **organismo notificado** (no cabe autocertificación). Las
obligaciones asociadas que convergen en las fuentes: el sistema **no debe actuar fuera de su tarea
y espacio de movimiento definidos**, debe **registrar los datos de sus decisiones de seguridad**
(conservación de un año) y debe **seguir siendo corregible**; y la apreciación de riesgos debe
considerar **cómo puede cambiar el comportamiento después de la puesta en el mercado**. Encadena con
el escalón del **RIA Art. 6(1) + Anexo I (2027-08-02)**.

🔴🔴 **GRADO DE FUENTE, y es la reserva más importante de este bloque (`G39-1`, `G39-2`):
`eur-lex.europa.eu` NO RESUELVE en esta sesión, así que NO leí el texto primario.** Todo lo
anterior viene de **fuentes secundarias**. Y hay una **discrepancia de fecha sin resolver**: la
ficha EN da **20/01/2027** y el Art. 54 en **francés** dice **«à partir du 14 janvier 2027»**, con
mención no verificada a una corrección en el Diario Oficial. **Uso 2027-01-20 por convergencia,
declarando la duda. Antes de citar esto a un cliente, hay que abrir el Diario Oficial.**

**El tier abierto, medido uniendo las dos sondas (frase + número) y verificando a mano: 20 repos.**

| Repo | Licencia | ★ | Creado | Qué es |
|---|---|---|---|---|
| [omxnt/openconformity](https://github.com/omxnt/openconformity) | **EUPL-1.2** | **9** | 2026-04-30 | Marcado CE de máquinas en navegador. **El techo — y es RECÍPROCO** |
| [mariuswin/open-safety](https://github.com/mariuswin/open-safety) | **Apache-2.0** | 0 | **2026-12-11** | *Safety-as-Code* ISO 12100 / 2023-1230 con **Clingo** |
| [worldflux/safety-gate-action](https://github.com/worldflux/safety-gate-action) | **MIT** | 0 | **2026-12-11** | Puerta de **CI** sobre `.mcap` de ROS 2 / LeRobot |
| [selimalp1979/machinery-readiness-desk](https://github.com/selimalp1979/machinery-readiness-desk) | **Apache-2.0** | 0 | **2026-12-11** | Mesa de preparación y *rulebook* |
| [dossure/machinery-regulation-2023-1230-checklist](https://github.com/dossure/machinery-regulation-2023-1230-checklist) | 🔴 NOASSERTION | 0 | **2026-12-11** | Listas del **Anexo IV A/B** + correspondencia Anexo XII |
| [pjrpjr/machlog-1230-lite](https://github.com/pjrpjr/machlog-1230-lite) | **MIT** | 0 | 2026-12-06 | Registro del «acantilado 2027-01-20» + CRA |
| [kilicozgur77/din-iso-engineering-spec-assistant](https://github.com/kilicozgur77/din-iso-engineering-spec-assistant) | 🔴 NONE | 0 | 2026-12-01 | Auditor de especificación DIN EN ISO |
| [normasuite-b2b/reglamento-maquinas-2023-1230-linter](https://github.com/normasuite-b2b/reglamento-maquinas-2023-1230-linter) | **MIT** | 0 | 2026-11-24 | *Linter* **determinista** de la transición 2006/42 → 2023/1230 |
| [incognitamus-works/safetydocs-rag](https://github.com/incognitamus-works/safetydocs-rag) | 🔴 NONE | 0 | 2026-11-26 | RAG local sobre normas públicas de seguridad |
| [nico9902/regmac](https://github.com/nico9902/regmac) | 🔴 NONE | 0 | 2026-11-11 | Pre-evaluación de máquinas (2023/1230 + CRA) |
| [albertolantaron/safemachine-ce](https://github.com/albertolantaron/safemachine-ce) | 🔴 NONE | 0 | 2026-10-27 | Plataforma de expediente técnico y marcado CE |
| [eyeon0116/robot-compliance-copilot](https://github.com/eyeon0116/robot-compliance-copilot) | 🔴 NONE | 0 | 2026-10-17 | Borrador de evaluación de seguridad funcional (ISO 13482) |
| [ITGSuisse/machinery-regulation-cra-requirements](https://github.com/ITGSuisse/machinery-regulation-cra-requirements) | 🔴 NOASSERTION | 0 | 2026-10-06 | **Registro abierto de requisitos** 2023/1230 + CRA |
| [fabio-rovai/machinery-semantics](https://github.com/fabio-rovai/machinery-semantics) | **MIT** | 0 | 2026-08-17 | Auditorías reproducibles de los estándares del Reglamento |
| [tiwarishivansh758-cmd/eu-machinery-compliance-system](https://github.com/tiwarishivansh758-cmd/eu-machinery-compliance-system) | 🔴 NONE | 0 | 2026-08-20 | Evidencia y trazabilidad de conformidad |
| [dimitrisvard/multilingual-content-engine](https://github.com/dimitrisvard/multilingual-content-engine) | **MIT** | 0 | 2026-05-02 | RAG de producción sobre directivas de maquinaria |
| [arol-varesi/ue_machine_regulation_html_to_md](https://github.com/arol-varesi/ue_machine_regulation_html_to_md) | 🔴 NONE | 0 | 2026-03-26 | ⚠️ **NOMBRE RESERVADO Y VACÍO: 0 KB, 0 refs, `pushed_at` = `created_at`.** Dice que convertiría el Reglamento de HTML a markdown. **El repo existe; el código no.** El único de los 20 así |
| [ChrisKnapp/RiskAssessment-alpha-JAVAFX-](https://github.com/ChrisKnapp/RiskAssessment-alpha-JAVAFX-) | 🔴 NONE | 0 | 2025-05-29 | Apreciación de riesgos en JavaFX con exportación PDF |
| [Flauer82/machinery-regulation](https://github.com/Flauer82/machinery-regulation) | 🔴 NONE | 0 | 2024-11-08 | Análisis de los cambios 2006/42/CE → 2023/1230 |
| [Pipfury007/ab-makine-kullanma-kilavuzu-sablonu](https://github.com/Pipfury007/ab-makine-kullanma-kilavuzu-sablonu) | **CC-BY-4.0** | 0 | 2022-02-18 | Plantilla de manual de instrucciones de máquina UE (turco) |

**Comprobado uno por uno: 19 de los 20 tienen código (de 2 KB a 109 MB); UNO está vacío.** Es un
tier real, no una ocupación de nombres.

🥇🥇 **La forma de este tier es el titular del pase: 7 de los 20 creados en los TRECE primeros días
de diciembre de 2026, 10 en las últimas cinco semanas, CUATRO el mismo día (2026-12-11, T−6
semanas) y de cuatro propietarios independientes — contra 2 en todo 2024–2025. Techo 9★ y 19 de 20
a CERO estrellas.** ⇒ **Es un tier ANTICIPATORIO: lleno de repos y vacío de usuarios.** Tasa de
licencia del sub-tier: **50,0%** (40,0% estricta), **peor que el 54,1% del plano entero** — la
población que corre delante de un plazo licencia peor.

**Contexto de adopción (terceros, con dueño y reserva):** **IDC** cifra el gasto en IA de EMEA en
**319.000 M$ en 2026 (+19,2%)** y publica que **el 59% de las organizaciones ha descontinuado algún
proyecto de IA**; **Accenture vía WEF** sostiene que **el 56% de las grandes organizaciones
europeas aún no ha escalado una inversión de IA transformadora**. ⚠️ **Comentario de consultora,
no verificado de forma independiente, y del mercado adyacente — no del plano.**

⇒ **Lo que se vende aquí: CUMPLIMIENTO CON FECHA.** Es la única de las cuatro regiones donde el
comprador tiene un reloj. Y la ventana es ahora: a T−6 semanas **nadie ha ganado** (techo 9★) y el
plazo **garantiza la demanda**.

#### Pase 40 (2026-12-14) — **seguridad del origen de ruta: la obligación existe, NO nombra ningún instrumento, y la herramienta que la acreditaría no tiene licencia**

**La región que mejor publica.** Cobertura de ROA IPv4: 🥇 **RIPE 82,1 %, la primera**; **AFRINIC
73,4 %** (Georgia Tech, 2026-11-01). Validación: **RIPE 35,3 % · AFRINIC 27,4 %** — por encima de APAC
y LATAM, por debajo de ARIN.

**El texto vinculante, y su silencio.** El **Reglamento de Ejecución (UE) 2024/2690** (17-10-2024),
que desarrolla **NIS2** para infraestructura digital (DNS, **IXP**, nube, CDN), exige en su letra (l)
*aplicar las mejores prácticas para la seguridad del DNS y para la seguridad del enrutamiento de
internet y la higiene de enrutamiento del tráfico que entra y sale de la red*; sus considerandos
reconocen que estas áreas **plantean dificultades específicas para identificar las mejores normas y
técnicas disponibles**. 🔴 **No nombra RPKI. No nombra ROV. No nombra MANRS.** Las páginas comerciales
que venden «RPKI obligatorio para IXP» son **interpretación de proveedor**; la guía técnica de ENISA
recomienda, no obliga. ⚠️ **Grado C: el Diario Oficial no fue alcanzado en esta sesión** (`G40-1`).
⇒ 📌 **Mismo patrón que el pase 39 (norma de pago) y el 38 (Schematron sin licencia): lo que la ley
señala y lo que se puede embarcar no coinciden.** Y el giro: **la herramienta que acredita el marco
que la ley no nombra,
[`manrs-tools/manrs-ixp-validation-tool`](https://github.com/manrs-tools/manrs-ixp-validation-tool),
NO TIENE FICHERO DE LICENCIA** (6★, empujada 2026-08-10).

**El código del mundo está aquí, y es el mejor del plano.** NLnet Labs (Países Bajos):
[`routinator`](https://github.com/NLnetLabs/routinator) **BSD-3, 592★, 2.568 commits** ·
[`krill`](https://github.com/NLnetLabs/krill) **MPL-2.0, 374★** ·
[`rpki-rs`](https://github.com/NLnetLabs/rpki-rs) **BSD-3, 1.090 commits**. RIPE NCC:
[`rpki-core`](https://github.com/RIPE-NCC/rpki-core), **el back-end que el RIR EJECUTA**, y
[`rpki-commons`](https://github.com/RIPE-NCC/rpki-commons), **1.703 commits y 21 estrellas**, que es
el código que firma los ROA del continente. CZ.NIC: [`bird`](https://github.com/CZ-NIC/bird).
🔴 **Y el cementerio, en la misma estantería:** los dos validadores de RIPE NCC
([`rpki-validator`](https://github.com/RIPE-NCC/rpki-validator) y
[`rpki-validator-3`](https://github.com/RIPE-NCC/rpki-validator-3)) **archivados el mismo día,
2021-07-15**. El RIR dejó de mantener la herramienta **y siguió manteniendo el servicio**.

**Oportunidad, concreta:** el IXP y el proveedor de nube europeos necesitan **un expediente de «mejor
práctica aplicada»** porque la norma no les da una lista que marcar. Eso es un entregable de
consultoría puro: **inventario, política de filtrado, evidencia continua y trazabilidad de incidentes
del artículo 23** — construido sobre `ARouteServer` (GPL-3.0) e `IXP Manager` (GPL-2.0) **operados**,
no embarcados, con la capa de informe escrita de cero porque **la que existe no es embarcable**.

#### Pase 41 (2026-12-14) — **EMEA es el 12,6 % del vocabulario y llega doce meses tarde a su propia demanda — y aquí vive la licencia que ninguna API sabe clasificar**

**Quién escribe el vocabulario desde EMEA**, por correo de committer, sobre los **190 commits
atribuibles**: `dynatrace.com` **13** (Austria) y `grafana.com` **11** (Suecia/Reino Unido) =
**24 commits, 12,6 %**. 🥇 **Dos empresas de observabilidad europeas sostienen SOLAS la presencia
de la región en el estándar** — ninguna *telco*, ningún integrador, ninguna administración.

**Demanda, con cifra y denominador.** New Relic (*Observability Forecast 2026, edición EMEA*,
**n = 750 líderes técnicos**): **36,6 %** despliega monitorización de IA agéntica, **por debajo**
de la media global, y el informe lo describe como un desfase de **doce meses** más que como una
brecha estructural. **Compliance y control de accesos son criterio de compra top-4 (23 %)** — el
porcentaje más alto de cualquier región para ese criterio. 🔴 **Y el contrapeso que hay que decir
en la misma frase: IDC mide que sólo el 9 % de las organizaciones EMEA ha obtenido resultados de
negocio medibles de sus proyectos de IA en dos años.**

**Dentro de EMEA, el Golfo va por delante de Europa**: la misma fuente sitúa a **Arabia Saudí y
Emiratos claramente por encima de Europa** en monitorización de IA agéntica. **No promediar la
región**: una oferta para Riad y una para Fráncfort no comparten ni la urgencia ni el argumento.

**Regulación, y el conflicto declarado.** El plazo de alto riesgo del **Reglamento (UE) 2024/1689
(AI Act)** se cita para el **2 de agosto de 2026**, con multas de hasta **35 M€ o el 7 %** —
pero el **Digital Omnibus** en tramitación puede moverlo, y un análisis de King & Spalding señala
que la Comisión **incumplió su plazo de febrero de 2026** para la guía de clasificación del
artículo 6. 🔴 **Decimoquinto pase sin host primario: ni `eur-lex.europa.eu` fue alcanzado, así
que toda la mitad jurídica de esta sección es SECUNDARIA y así queda marcada.**

🥇 **La oportunidad propia de EMEA, y es la más vendible del pase.** Donde el criterio de compra es
*compliance*, el entregable no es un dashboard: es **la frontera de licencia por escrito**. Y este
pase la midió: **`langfuse/langfuse` (38.603★, la plataforma más adoptada del plano) lleva
copyright de `ClickHouse, Inc.` y reparte su concesión POR DIRECTORIO** — MIT fuera de `ee/`,
`ee/LICENSE` dentro — por lo que **la API de GitHub la declara `NOASSERTION`: no sabe decir qué
es**. Para un comité europeo de arquitectura, **«¿Langfuse es MIT?» no tiene respuesta única, y
demostrarlo por bytes es un entregable facturable.**



#### Pase 42 (2026-12-15) — **el remitente autenticado: el único texto que fija SPF/DKIM/DMARC como estado del arte es alemán, y el mejor par controlado de la flota es neerlandés**

**Quién manda.** 🔴 **NIS2 NO regula el correo directamente**: lo alcanza por sus principios
(gestión de riesgo, autenticación) y por la supervisión, y **DORA** lo somete en el sector
financiero. **El único instrumento que nombra la pila completa es la alemana
`BSI TR-03182`**, que trata **SPF, DKIM y DMARC como estado del arte y fija `quarantine` o
`reject` como objetivo**. ⚠️ **Fuente secundaria (blog de proveedor); no se descargó de BSI —ver
`G42-1`.** La ventana de registro tardío de NIS2 del BSI se cerró el **30 de septiembre de 2026**
con **20.373 registros** (misma cautela de fuente).

🥇🥇 **EMEA aporta el PAR CONTROLADO MÁS LIMPIO DE LOS 20 REPOSITORIOS DEL PASE, y refuta mi
predicción sellada `P42-3`** (que decía que sólo Norteamérica tendría uno):
**`internetstandards` (Países Bajos) tiene tres repositorios del mismo programa, los tres VIVOS,
con sus últimos commits el 2026-12-10, 11 y 11 — una VENTANA DE SINCRONÍA DE UN DÍA, siete años
después de nacer.**

| Repo | Nace (canal `git`) | Último commit | Licencia |
|---|---|---|---|
| [`internetstandards/Internet.nl`](https://github.com/internetstandards/Internet.nl) | 2015-10-13 | 2026-12-13 | **Apache-2.0 + CC-BY-4.0 + `LICENSE.spdx`** (la API dice `NONE`) |
| [`internetstandards/Internet.nl-dashboard`](https://github.com/internetstandards/Internet.nl-dashboard) | 2019-03-15 | 2026-12-11 | Apache-2.0 |
| [`internetstandards/Internet.nl-dashboard-server`](https://github.com/internetstandards/Internet.nl-dashboard-server) | 2019-06-10 | 2026-12-10 | Apache-2.0 |

🥇 **Y es el caso que más se parece al mecanismo que `travel` midió en Fintraffic: el repositorio
ES el servicio que su dueño opera** (`internet.nl` es el banco de pruebas público neerlandés), y
por eso lleva siete años vivo. **Contra `EFForg`, cuyos repos eran el servicio de un programa que
se apagó.**

**El resto del aparato EMEA, verificado:** [`CERT-Polska/mailgoose`](https://github.com/CERT-Polska/mailgoose)
(212★, **BSD-3-Clause**) — **un CERT nacional de la UE publica el comprobador**, permisivo y
embarcable; [`stalwartlabs/mail-auth`](https://github.com/stalwartlabs/mail-auth) (131★,
**Apache-2.0 OR MIT**) y [`emersion/go-msgauth`](https://github.com/emersion/go-msgauth) (231★,
MIT, Francia). 🔴 **Pero el servidor insignia de la región,
[`stalwartlabs/stalwart`](https://github.com/stalwartlabs/stalwart) (16.926★), lleva
`LICENSES/LicenseRef-SEL.txt` junto a AGPL-3.0 y Apache-2.0: hay función de pago y la concesión
libre NO cubre el repositorio entero.** **Leer qué directorio cubre cada licencia antes de
presupuestar.**

**Oportunidad concreta:** cliente europeo bajo NIS2/DORA que necesita **evidencia** y no política
escrita ⇒ `mailgoose` (BSD-3) + `parsedmarc` (Apache-2.0) + el criterio de `BSI TR-03182` como
rúbrica. **Las dos piezas son permisivas: el entregable puede ser cerrado.**

> **Actualización del pase 43 (2026-12-15) — el plano del autenticador registrado en EMEA:
> 🔴 LA FECHA MÁS CERCANA QUE ESTA KB HA PUBLICADO JAMÁS ESTÁ A NUEVE DÍAS.**
> **eIDAS 2 / EUDI Wallet:** varias fuentes sitúan en el **24 de diciembre de 2026** — **dentro de
> nueve días contados desde hoy** — la obligación de que **cada Estado miembro ofrezca al menos una
> cartera** a su ciudadanía; y en el **24 de diciembre de 2027** la de que **los bancos acepten la
> cartera para SCA**. La UE mantiene **seis pilotos** grandes desde enero de 2026, con pagos y banca
> entre los focos. ⚠️ Una fuente de 2024 decía noviembre de 2026; **la fecha posterior es la
> vigente y las dos se declaran.**
> **El marco cambia de nombre:** PSD2 se sustituye por un **Reglamento de Servicios de Pago (PSR)**
> más **PSD3**, y el PSR pasaría a ser el libro de reglas de la SCA. **No he podido confirmar que
> se haya publicado formalmente**, y se dice así.
> 🥇🥇 **EL HALLAZGO QUE UN CLIENTE PAGA, Y ES TERMINOLÓGICO, NO TÉCNICO:** eIDAS 2 dice
> **«strong USER authentication»** donde PSD2 decía **«strong CUSTOMER authentication»**. **Son dos
> términos distintos para dos ámbitos distintos, y no está resuelto quién responde cuando la
> cartera autentica un pago.** ⇒ Una matriz de responsabilidad entre las dos normas es un
> entregable concreto, y el pase 42 ya había demostrado en otro plano que **«adopción» con dos
> referentes ordena las regiones al revés**. **Aquí vuelve a pasar, con la palabra del propio
> legislador.**
> 🔴 **Y el acrónimo es inconsultable:** `SCA` mide **845 ocurrencias** en esta KB sin distinguir
> caja y **6** con `\bSCA\b` — **99,3 % es ortografía española** (`buscar` 76, `scanner` 49,
> `fiscal` 38, `escala` 38). **El token central del lado regulatorio de EMEA no se puede buscar en
> un corpus en español.**
> **Sustrato europeo, por bytes:** `webauthn4j/webauthn4j` (Apache-2.0, 3.467 commits, hace 1 día),
> `kanidm/webauthn-rs` (MPL-2.0) y `web-auth/webauthn-framework` (MIT). 🔴 **`Yubico` (Suecia) es el
> dueño más importante del plano y la API de GitHub se equivoca sobre su licencia** — ver
> `## Market size — addendum del pase 43`.

### Actualización del pase 44 (2026-12-15) — **EMEA: la autoridad nacional publica OSCAL con 419★ y el censo de nombre del plano devuelve CERO**

🥇🥇 **El hallazgo regional del pase, y es comprobable en una orden.**
`search/repositories q='oscal user:bsi-bund'` ⇒ **`total_count = 0`**. La lectura fácil sería «el BSI
alemán no hace OSCAL». **Los bytes dicen lo contrario:**
[`BSI-Bund/Stand-der-Technik-Bibliothek`](https://github.com/BSI-Bund/Stand-der-Technik-Bibliothek)
—**419★, 87 commits, vivo el 2026-12-08, CC-BY-SA-4.0 (20.137 B)**— contiene
**`documentation/OSCAL.md`** (una FAQ OSCAL del BSI, en alemán) y
**`documentation/datamodel/oscal_satzschablone_schema.json`**, un esquema propio. **3 de sus 54
ficheros llevan OSCAL en la ruta.**

⇒ 🔧 **El token vive en el FICHERO, no en el nombre del repositorio. Una ausencia leída por censo de
nombre es una ausencia DEL INSTRUMENTO.** **Es el artefacto OSCAL de una autoridad nacional más
estrellado del plano después de NIST (419★ contra los 74★ de Australia).**

**Y el reparto oficial/comunidad, medido:** el visor de esa misma biblioteca,
[`bsi-community/Stand-der-Technik-Viewer`](https://github.com/bsi-community/Stand-der-Technik-Viewer)
(80 commits, vivo 2026-12-11, CC-BY-SA-4.0), **no lo firma el BSI**: `bsi-community` es otra
organización. Y [`NTTDATA-DACH/BSI-GS-Benutzerdefinierte-Edition23-OSCAL`](https://github.com/NTTDATA-DACH/BSI-GS-Benutzerdefinierte-Edition23-OSCAL)
(**148 commits**, 2025-06-25 → 2026-10-19) es un **integrador** publicando el Grundschutz en OSCAL.
**Tres capas —autoridad, comunidad, integrador— y las tres vivas.**

**Oportunidad:** en EMEA el catálogo existe y es reutilizable, **pero CC-BY-SA obliga a compartir
igual**: un entregable derivado del catálogo del BSI no se cierra. **Eso cambia la arquitectura de la
propuesta, no sólo su anexo legal.**

> ⚠️ **Lo que NO se puede decir:** el marco regulador que empuja esto —**CADA**, propuesta de la
> Comisión del **2026-06-04**, con cuatro **Union Assurance Levels**, y el **EUCS todavía sin
> adoptar**— está tomado de **notas de asesoría y de prensa especializada**. **El documento primario
> del Consejo NO se pudo descargar: el host no resuelve en esta sesión (`G44-1`).** España publica
> **14 repositorios** bajo `ENS esquema nacional seguridad` y **0** con OSCAL: brecha declarada, no
> medida de capacidad.

### Actualización del pase 45 (2026-12-15) — **EMEA en el plano OCSF: UN dominio, UN commit — y el dato europeo del pase no está en OCSF sino en `SAP-archive`**

- 🔴 **Afiliación corporativa legible en EMEA sobre el plano OCSF: `priam.ai`, con UN commit**
  (`priamai/ocsf-simulator`, 2 commits en total, último 2023-05-12). **Es el bloque con la señal más
  débil de los cuatro que tienen algo.** Denominador: 16 repositorios abiertos.
- ⚠️ **Y lo digo explícitamente porque un silencio parecería cobertura: no encontré ninguna agencia,
  organismo ni empresa europea publicando esquema o adaptador OCSF en la cabeza de 300 del censo de
  nombre.** `G45-4`, brecha con denominador y unidad.

🥇🥇 **El hallazgo europeo de este pase viene por la otra mitad del trabajo, y es vendible:
`SAP-archive` — 1.135 repositorios — es el ÚNICO espacio `-archive` del mundo medido que sigue
recibiendo contenido.** Mediana de días desde el último commit **498 d**, contra 2.378 d de
`docker-archive`, 2.398 d de `microsoftarchive` y 2.583 d de `googlearchive`. Y contiene
`SAP-archive/teched2025-XP263` con commit del **2026-10-12** (64 días) y
`SAP-archive/task-explorer` del **2026-10-15** (61 días).

⇒ 🥇 **Lectura de negocio para una cuenta EMEA con SAP: en este dueño, `-archive` NO significa
«muerto», significa «evento terminado» — almacenamiento en frío de entregables recientes.** Un
estudio que descarte `SAP-archive` por el nombre **tira material de hace dos meses**. Y el espejo
exacto: **`SAP-samples` (369 repos) tiene mediana de 189 d y su `abap-cheat-sheets` (1.870★)
committeó el 2026-11-26.** **El sustrato ABAP europeo está vivo en los dos espacios.**

🔴 **El contraejemplo europeo que cierra el argumento: `elastic-archive` EXISTE como cuenta
(`search/users` lo confirma, `type = User`) y está VACÍA** — `user:elastic-archive` devuelve HTTP
422 y el canal `git` no sirve nada. **Un comprador que lea `elastic-archive` como «el archivo de
Elastic» está leyendo una cuenta personal sin contenido.**

### Actualización del pase 46 (2026-12-15) — **el plano de la atestación remota: es la región donde se escribe la norma, y donde el repositorio epónimo del proyecto de referencia NO TIENE FICHERO DE LICENCIA**

**6 de los 20 repositorios de la cohorte son de esta región: la más densa y la más institucional.**
Arm, **Fraunhofer ×3** (AISEC `cmc` y `trusted-connector`, SIT `charra`), **ANSSI** (agencia
estatal francesa), **Nokia**, **Infineon**, **Integritee** (Suiza), **Edgeless Systems** (Alemania).

- 🔴🔴 **El peor dato del pase es de aquí: `veraison/veraison` (53★) — la API dice `Apache-2.0` y
  `git ls-tree HEAD` del árbol raíz devuelve EXACTAMENTE `.github` y `README.md`. NO HAY FICHERO.**
  Atenuante que hay que escribir: **ese repo es un tablón de conversaciones**, el código vive en
  `veraison/services` (Apache-2.0 **11.371 B / `1f29a643c7b6`**). **Pero un importador que lea la
  API importa «Apache-2.0» de un árbol que no concede nada.**
- 🔴 **`ANSSI-FR/ultrablue` (175★, Apache-2.0 11.358 B / `d64569567334`): el repositorio más
  estrellado de una agencia estatal en este plano, y lleva 1.420 días sin commit.** Raíz
  comprobada en cero hermanos ⇒ **muerto de verdad, no absorbido** (obligación 38).
- 🥇 **`Fraunhofer-AISEC/cmc` llena la celda vacía de §317: 96,3 % de ceguera estricta y
  1.147 commits, último hace 13 días.** Apache-2.0 **11.359 B / `6b0b1270ff0c`**. **Un instituto
  de investigación alemán sostiene la pieza más activa de la región con los committers casi
  totalmente ocultos tras el correo de privacidad de GitHub.**
- 🔴🔴 **El agujero de licencia de la región, concentrado en UN dueño:** `edgelesssys`
  (Alemania) suma **`constellation` 1.090★, `contrast` 330★ y `marblerun` 286★ — `NOASSERTION`
  los tres**, contra `ego` 601★ que sí es MPL-2.0. **1.706★ sin licencia resuelta por la API en
  las tres piezas que más se parecen a una plataforma llave en mano.**
- ⚠️ **`gramineproject/gramine` (777★, committeó HOY) es LGPL-3.0: copyleft débil, NO permisiva.**
  Enlazado dinámico sí; **embeber en un binario cerrado exige análisis legal antes de proponerlo.**
- 🔵 **Lo normativo, SECUNDARIO y marcado:** el CRA tiene obligaciones de notificación en vigor
  desde **2026-09-11** y aplicabilidad plena **2027-12-11**, y desde **2026-08-02** la Comisión
  ejerce supervisión sobre sistemas de IA y modelos de propósito general. 🔴 **`G46-1`: ni un solo
  texto se descargó de su host — `www.rfc-editor.org` ni siquiera resuelve.** **No encontré
  ninguna fuente que ate el CRA a la computación confidencial por nombre; quien diga lo contrario
  en una propuesta está extrapolando.**

**Oportunidad concreta para una cuenta EMEA:** `veraison/services` + `veraison/corim` +
`veraison/rust-ear` para un verificador propio y auditable ante regulador, sobre
`kata-containers`. **Y dos frases que hay que decir antes de firmar: `veraison/go-cose` es
MPL-2.0 (16.725 B), y el repo epónimo del proyecto no tiene licencia en el árbol.**

### Actualización del pase 47 (2026-12-15) — **EMEA en el plano de la RAN abierta: es la región que MÁS ESCRIBE (30,1 %) mientras sus operadores recortan ambiciones, y un solo proveedor firma el 25 % del plano**

**Medido por canal `git`, unidad COMMITS, denominador 4.549:** **1.371 commits (30,1 %)**, la
región líder **en código**. 🥇 **Y la concentración es el hallazgo: `est.tech` —Ericsson Software
Technology— firma 1.157 commits, el 25,4 % de TODO el plano, él solo.** Le siguen `nokia.com` +
`nokia-bell-labs.com` **203**, `orange.com` 1, `capgemini.com` 1, `highstreet-technologies.com` 11.

> 🥇 **La línea para un comité europeo, con el byte detrás: «la plataforma Non-RT RIC de referencia
> que usted llamaría "comunitaria" tiene un cuarto de sus commits firmados por un único
> proveedor, y se demuestra con `git log --format=%ce`, no con un informe de analista.»**
> **Es el mismo mecanismo que el pase 45 midió en OCSF (AWS lo anuncia, Splunk lo escribe) y la
> tercera reproducción en esta KB: el dueño de la marca del consorcio no es el dueño del trabajo.**

**El sustrato institucional europeo y su hueco declarado:**
- **Project Sylva** (Linux Foundation Europe), marco de nube de telco europeo, con Deutsche
  Telekom y Vodafone entre los participantes; SUSE presentó en **MWC 2026** una demostración de
  5G Cloud RAN sobre Sylva. 🔴 **HUECO DE COBERTURA DECLARADO, NO INEXISTENCIA: Sylva NO está en
  GitHub —vive en GitLab— y por tanto es INVISIBLE al canal medido en este pase.** Se predijo en
  el sobre y se confirma. **Cualquier cifra de este pase sobre EMEA es, por tanto, una COTA
  INFERIOR** (obligación 41: regla de subconjunto ⇒ signo negativo).
- **Deutsche Telekom** mantiene abierto su concurso europeo «por componentes» de **30.000
  emplazamientos** para 2026. **Vodafone** eligió a Samsung como proveedor estratégico de Open RAN
  a escala europea, con Alemania como primer mercado y el primer emplazamiento activo en Hannover,
  sobre una base declarada de **~55.000 emplazamientos en Europa** (excluyendo Reino Unido y
  Turquía).
- ⚠️ **No se leyó ni un texto regulatorio primario** (5G Toolbox de la UE incluido): la mitad
  política de este punto es **SECUNDARIA** y así se marca.

**La oportunidad concreta:** EMEA es donde está el **código** y donde el cliente pregunta por
**soberanía**. El entregable que encaja es **integración sobre `nonrtric` + `nephio` con expediente
de licencia por bytes** — y ese expediente importa aquí más que en ninguna región, porque
**el 52,1 % del censo (137 de 263 repos) es ilegible por etiqueta y un comité de compras europeo
pedirá justificar cada pieza.**

### Actualización del pase 48 (2026-12-15) — **EMEA en el plano del silicio abierto: es la región que MÁS ESCRIBE, la que más estrellas acumula y la única que redactó SU PROPIA LICENCIA PERMISIVA — y eso refuta mi predicción sellada**

**Cota inferior, canal dominio de correo: 20 de 30 repositorios · 47.583★ · 8 exclusivos** —
**la mayor de las cuatro regiones en las dos magnitudes.** 🔴 **Mi predicción P6 decía que APAC
daría la mayor cota inferior y North America la mayor masa de estrellas: las dos mitades están
REFUTADAS, y la ganadora es EMEA en ambas.**

**Quién escribe:**

| Dominio | Commits | Dónde |
|---|---|---|
| `lowrisc.org` (Cambridge) | 7.267 + 756 | OpenTitan, Ibex |
| `clifford.at` (Claire Wolf) | 3.824 + 443 | yosys, picorv32 |
| `iis.ee.ethz.ch` (ETH Zürich) | 1.064 + 1.788 + 211 + 88 | CVA6, `ara`, `cvfpu`, pulpino |
| `thalesgroup.com` | 871 | CVA6 |
| `dolphin.fr` | 379 | cv32e40p |
| Cambridge + Edimburgo (`cam.ac.uk`, `cl.cam.ac.uk`, `ed.ac.uk`) | 282 | **`sail-riscv`**, el modelo formal normativo |
| `ehu.eus` (Universidad del País Vasco) | 179 | NEORV32 |
| `aucegypt.edu` (American University in Cairo, **Egipto**) | 2.522 | OpenROAD, Caravel |

🥇🥇 **El hallazgo propio de esta región: EMEA no sólo escribe el código, ESCRIBIÓ LA LICENCIA.**
Las **seis licencias Solderpad** de la cohorte son todas europeas (OpenHW Group, ETH Zürich,
Syntacore), y **cinco de las seis la API de GitHub las etiqueta `NOASSERTION`**. ⚠️ **Detalle
que decide un contrato: cinco llevan SHL v0.51, cuyo propio texto declara que NO está aprobada
por OSI ni por la FSF — y lo que hace el plano embarcable es la opción explícita de tratar la
obra bajo Apache-2.0, que está en el párrafo 3 del fichero y en ninguna etiqueta.**

🔴 **Y el contraejemplo de instrumento más caro del pase vive aquí: la regla «`.edu` ⇒ North
America», que es la más natural que existe, está mal por 2.522 observaciones**, porque
`aucegypt.edu` está en El Cairo. **El error no es una infravaloración: es una MISATRIBUCIÓN que
mueve commits de EMEA a NA** ⇒ relación **PARCIAL** ⇒ **sin signo estable**.

**Dinero público, SECUNDARIO y con las fuentes en contradicción declarada.** El proyecto
**DARE** (*Digital Autonomy with RISC-V in Europe*), primera fase **DARE SGA1**, lo lidera el
**Barcelona Supercomputing Center** con **38 socios**. 🔴 **Las cifras no concuerdan y publico
el rango, no un número: €240 M de presupuesto total según la prensa técnica, frente a “hasta
€120 M” de la EuroHPC JU más cofinanciación de los estados participantes según el anuncio de la
propia *Joint Undertaking*.** Acuerdo marco (FPA) a **seis años, hasta 2030**. Chiplets
previstos: acelerador vectorial de **OpenChip**, inferencia de **Axelera AI**, propósito general
de **Codasip**. ⚠️ **Ninguna de las dos cifras se verificó en host primario** (`G48-1`); un
análisis de Bruegel de mayo de 2026 concluye además que la Chips Act «ha infracumplido» en
escala de financiación movilizada, y **DARE se financia por la EuroHPC JU, no por la Chips JU**.

🥇 **La frase para una propuesta europea:** *«El único proyecto agéntico vivo, licenciado
Apache-2.0 y con dueño institucional legible de todo este plano es `HPAI-BSC/TuRTLe`, y su dueño
es el mismo centro que lidera DARE. En silicio abierto, Europa no es el comprador: es el
redactor.»*
### Actualización del pase 49 (2026-12-16) — **EMEA en el plano del certificado: la ÚNICA región donde un ESTADO intentó sobreescribir al consorcio, y los navegadores resistieron**

🥇🥇 **P5 ACIERTA.** El **Reglamento (UE) 2024/1183** (eIDAS 2.0, en vigor **2024-05-20**) introduce
en sus **artículos 45 y 45a** la obligación de que los navegadores **reconozcan los QWAC**
(*qualified website authentication certificates*) de prestadores cualificados de servicios de
confianza. ⇒ **Es el único intento documentado de que un PODER PÚBLICO imponga una entrada en el
almacén de confianza que el consorcio privado controla.**

**La resistencia, medida por su documento:** declaración conjunta de **Mozilla, Cloudflare, Fastly y
la Linux Foundation**, entre otros, advirtiendo de que los artículos debilitarían la seguridad de
Internet entera. El **artículo 45a** deja una válvula —medidas cautelares ante **preocupaciones de
seguridad fundamentadas**— y la posición de Mozilla es que **el apartado 2a del artículo 45 vacía
esa válvula**.

📌 **Y la aportación abierta de EMEA en este plano es TEXTO DE GOBERNANZA, NO CÓDIGO, exactamente
como sellé.** No se localizó **ni un** repositorio europeo de referencia para QWAC ni para el
cumplimiento del artículo 45a. **Unidad: repositorios. Denominador: el censo del plano (31
repositorios verificados). Resultado: 0.** ⚠️ **Y un cero no refuta — se publica junto al control
positivo**: el mismo censo sí devuelve CA y clientes europeos de propósito general, así que **el
instrumento funciona y la ausencia es del QWAC, no del buscador.**

🔴 **DOS AFIRMACIONES QUE NO SE PUEDEN SOSTENER Y SE PUBLICAN MARCADAS, NO LIMPIADAS.** Una fuente
**única y no autoritativa** (`qwac.pt`) afirma que **Firefox 153 fue el primer navegador de
escritorio en verificar y mostrar QWAC por defecto el 2026-07-21**, y que las **normas de referencia
se aplican desde el 2027-01-06**. **No encontré la declaración de Mozilla que lo confirme.**
⇒ **Se publican como NO VERIFICADAS. Si son ciertas, el pulso cambió de signo y es la noticia del
plano; si no, es ruido de un sitio comercial. No se promedian y no se ponen en un contrato.**

##### Oportunidades — plano del certificado TLS · EMEA

1. **El entregable europeo es la MATRIZ DE DOBLE RÉGIMEN**, no un *pipeline*: qué certificado sirve
   para el navegador (régimen CA/B Forum) y cuál para la obligación eIDAS, **y qué hacer cuando no
   son el mismo**. Es trabajo de arquitectura y de dictamen, y por eso se cobra distinto que en NA.
2. **OpenXPKI** ([openxpki/openxpki](https://github.com/openxpki/openxpki), **Apache-2.0** por
   bytes, 10.762 B, 707★) es **europea y la única plataforma permisiva con flujo de aprobación** del
   tier emisor: la puerta natural donde el comprador exige cuatro ojos antes de emitir.
3. 🔴 **Hueco declarado:** ni Reino Unido ni Suiza aparecieron con instrumento propio en este plano.

### Actualización del pase 50 (2026-12-17) — **EMEA en el plano del pasaporte digital de producto: la región que ESCRIBE la norma es también la que escribe el código, primera coincidencia limpia desde el pase 49**

**El plano entero es europeo por construcción** y la medición lo confirma sin necesidad de
inferirlo: la afiliación está **escrita dentro del fichero de licencia**. El apéndice Apache de
[`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass)
nombra a **BMW AG**, **Henkel AG & Co. KGaA**, **CGI Deutschland B.V. & Co. KG** y
**Contributors to the Eclipse Foundation**. 🥇 **Es la primera vez en esta KB que el APÉNDICE de
una licencia —la parte jurídicamente inerte— resulta ser el MEJOR canal de atribución
regional disponible.**

**Artefactos de la región, con licencia leída por bytes:**

| Artefacto | Afiliación escrita | Licencia |
|---|---|---|
| [eclipse-tractusx/tractusx-edc](https://github.com/eclipse-tractusx/tractusx-edc) (96★) | Eclipse Foundation (BE/DE) | Apache-2.0 `10.221 B / 0ffddef9e48f` |
| [eclipse-basyx/basyx-python-sdk](https://github.com/eclipse-basyx/basyx-python-sdk) (108★) | Eclipse BaSyx Authors | MIT, cuerpo `1.020 B / fe2a9817987f` |
| [eclipse-aas4j/aas4j](https://github.com/eclipse-aas4j/aas4j) (51★) | Eclipse Foundation | Apache-2.0, **fichero de control de la regla** |
| [SAP/aas-mcp-server](https://github.com/SAP/aas-mcp-server) (10★) | SAP SE (DE) | Apache-2.0 `10.221 B / 0ffddef9e48f` |
| [gs1/GS1_DigitalLink_Resolver_CE](https://github.com/gs1/GS1_DigitalLink_Resolver_CE) (67★) | **GS1 AISBL** (BE), escrito en `gs1/EPCIS/LICENSE` | Apache-2.0 `10.221 B / 0ffddef9e48f` |
| [energywebfoundation/battery-passport-vc-schema](https://github.com/energywebfoundation/battery-passport-vc-schema) (1★) | Energy Web Foundation (CH) | GPL-3.0 `34.283 B / 972a178adada` |

🔴 **El fecha-dependiente que vale más que cualquier cifra de mercado:** el pasaporte de batería
es **exigible el 18-02-2027** (Art. 77(1), Reglamento (UE) 2023/1542), la **diligencia debida se
movió al 18-08-2027** por el Reglamento (UE) 2025/1561, y **el acto de ejecución que define
QUIÉN accede a los datos restringidos incumplió su plazo de agosto de 2026**. 📌 **La obligación
entra en vigor exista o no la norma de acceso.** **Grado de fuente: SECUNDARIO, ≈6 fuentes
concordantes; `eur-lex.europa.eu` y `ec.europa.eu` rechazados (HTTP 403 del proxy).**

**Hueco declarado (`G50-3`):** **Reino Unido = 0, países nórdicos = 0** en plano. Unidad:
repositorios distintos con afiliación escrita. Signo del error: **negativo**.

### Actualización del pase 51 (2026-12-17) — **EMEA en el plano de la custodia de la clave: la región que legisla el DERECHO AL TEXTO EN CLARO, y a la vez la que empuja el plano de T1 hacia T2**

🔴 **Atribución por AFILIACIÓN ESCRITA EN EL REPO** (12.º pase sin `users/{login}`).

**Dos instrumentos que apuntan en direcciones opuestas, y los dos son de aquí:**

- **Hacia T2:** la Directiva de Equipos Radioeléctricos (2014/53/UE) y su acto delegado de
  ciberseguridad obligan a que el equipo de radio puesto en el mercado proteja las
  comunicaciones ⇒ **el aire claro deja de ser una opción de diseño para producto nuevo.**
- **Hacia el dueño:** el **Reglamento de Datos (UE) 2023/2854** da al usuario de un producto
  conectado acceso a los datos que genera. 🥇 **Es, en términos de este pase, un DERECHO DE
  ACCESO AL TEXTO EN CLARO escrito en una norma** — exactamente la variable que este pase mide.

🔴 **LOS DOS SON FUENTE SECUNDARIA: `eur-lex.europa.eu` devolvió `connect_rejected, HTTP 403`.
Ni el Reglamento 2023/2854 ni la Directiva 2014/53/UE se leyeron en su texto.** Es un **ajuste de
entorno**, no una carencia de investigación (32.º pase).

⚠️ **Lo que NO se puede afirmar y se declara:** no se midió si el empuje regulatorio hacia T2 ha
reducido ya el ecosistema de T1. Haría falta una serie temporal de commits por escalón y **este
pase no la tiene** (`G51-4`).

**Sustrato con afiliación europea escrita:** ⚠️ **no se encontró ninguno que declare su
afiliación en el propio repositorio.** `Koenkk/zigbee2mqtt` (15.936★) es el proyecto más grande
del plano y **su repositorio no declara país**; atribuirlo por el apellido del dueño sería
exactamente el error que la obligación 52 prohíbe. **Se declara SIN REGIÓN** (`G51-2`).

📌 **Para un encargo en la región:** el Reglamento de Datos es el argumento comercial —
**el cliente europeo tiene derecho a sus datos de dispositivo**, y un hub propio sobre
Zigbee2MQTT/Z-Wave JS es la forma barata de ejercerlo.
### Actualización del pase 52 (2026-12-17) — **EMEA en el plano de la patente: la oficina publica una API, y la región construye CLIENTES DE API — la única región cuya clase dominante es el acceso lícito**

**El canal:** el EPO publica **Open Patent Services (OPS)**, una API con *fair use charter*. La
región construye exactamente eso, y es la clase que ninguna otra región tiene como dominante:

| Repo | ★ | Licencia (bytes) | Base de la atribución EMEA |
|---|---|---|---|
| [ip-tools/python-epo-ops-client](https://github.com/ip-tools/python-epo-ops-client) | 199 | Apache-2.0 (**10.173 B**, §3 presente, sin apéndice) | Cliente del EPO; **afiliación no escrita en prosa ⇒ atribución DÉBIL, se declara** |
| [patent-dev/epo-ops](https://github.com/patent-dev/epo-ops) | 10 | MIT (1.102 B) | 🥇 **La línea de copyright del propio LICENSE: `Funktionslust GmbH`** |
| [patent-dev/epo-bdds](https://github.com/patent-dev/epo-bdds) | 5 | MIT | Mismo titular (datos masivos del EPO) |
| [FHG-IMW/epo-ops](https://github.com/FHG-IMW/epo-ops) | 6 | MIT (1.074 B) | **Fraunhofer IMW** en el identificador de la organización ⇒ atribución **por handle**, más débil que la prosa; se declara |
| [CeceFat/ukipo-lex](https://github.com/CeceFat/ukipo-lex) | 0 | **SIN FICHERO en 4 nombres** ⚠️ | 22 sentencias **de Inglaterra y Gales** (2016-2025) nombradas en la descripción |

🥇 **HALLAZGO DE MÉTODO, Y ES NUEVO EN LA FLOTA: LA LÍNEA DE COPYRIGHT DEL FICHERO DE LICENCIA ES
UN INSTRUMENTO DE REGIÓN.** `patent-dev/epo-ops` no dice en ninguna parte del README de dónde es;
su `LICENSE` dice `Copyright (c) 2025 Funktionslust GmbH, Wolfgang Stark, patent.dev`. **`GmbH` es
una forma societaria alemana y es una DECLARACIÓN JURÍDICA, no una pista de estilo** ⇒ más fiable
que el idioma del README, que la obligación 52 ya probó que falla en las dos direcciones.

🔴 **El (L3) europeo tampoco concede nada:** `ukipo-lex` codifica el **grafo de factores SEP/FRAND**
de 22 sentencias inglesas —el artefacto más puro del «ecosistema del permiso» de todo el pase— y
**no tiene fichero de licencia**. Segundo caso del pase, y el patrón ya no es anécdota.

- **Regulación (secundaria):** el AI Act entra por fases; las obligaciones de **alto riesgo** se
  citan para **2026-08-02**, y hay fuentes que apuntan a retraso hasta **finales de 2027**. Se
  declara **contradicción entre fuentes secundarias**, sin primaria que la dirima.
- **Adopción:** **27 %** de las firmas de servicios financieros EMEA ya usan IA para cumplimiento;
  **37 %** declara seguridad y privacidad como barrera considerable.

📌 **Para un encargo en la región:** el canal lícito **ya existe y es permisivo** — `epo-ops`
(MIT) y `python-epo-ops-client` (Apache-2.0 **con §3**). Es la única región del plano donde se
puede prometer integración con la oficina **sin raspar ni redactar**.

### Actualización del pase 53 (2026-12-19) — **EMEA en el plano de la delegación: mi propio sobre predijo que esta región escribiría CUMPLIMIENTO, y escribe IMPLEMENTACIÓN — se cobra como FALLO**

- 🔴 **`53-P4` falla aquí y se dice entero.** Predije que EMEA aportaría la capa de **cumplimiento**
  (por el AI Act). **El único artefacto EMEA del plano es código de producto:**
  [`zalando-incubator/agentic-identity-broker`](https://github.com/zalando-incubator/agentic-identity-broker)
  (**85★, MIT**, empujado **2026-12-19**) — un *broker* de identidad para agentes con **delegación
  OAuth2 y gestión de consentimiento**. **Atribución: fuerte**, es el *handle* de incubadora de una
  empresa con sede en Berlín, no un nombre de persona.
- 🥇 **Y la lectura que corrige la predicción: el consentimiento ES la huella del AI Act, pero
  llega como FUNCIÓN DE PRODUCTO, no como repositorio de cumplimiento.** La región no escribe
  listas de control; **escribe el `consent management` dentro del broker.** ⇒ **La regulación no
  produce repos de regulación: produce FUNCIONES.** Esto refina `53-P4` en vez de salvarla.
- **Regulación (secundaria):** el **AI Act** es el factor. La fecha de cumplimiento de **alto
  riesgo** se cita en **2026-08-02**, con sanciones de hasta **35 M€ o el 7 % de la facturación
  global**. ⚠️ **Hay fuentes que apuntan a aplazamientos de ciertas fases** y otras que lo niegan:
  **se declara contradicción entre secundarias, sin primaria que la dirima** (`G53-1`).
- **Adopción (secundaria, sin promediar, cada cifra con su emisor):** **IDC** sitúa **~dos tercios**
  de las organizaciones EMEA en **fases tempranas** de madurez en IA; **IDC** declara además que el
  **59 %** tuvo **un proyecto de IA descontinuado**; y proyecta el gasto en TI de EMEA **+7 % en
  2026**, con el software liderando. **Veeam** describe que la velocidad gana la carrera «a costa
  de control, visibilidad y claridad sobre el cumplimiento».

📌 **Para un encargo en la región:** es la única donde el **consentimiento del delegante** se puede
vender como requisito y no como lujo, y **ya existe la pieza MIT que lo implementa**. 🔴 **Pero
`agentic-identity-broker` está en una INCUBADORA** (85★): se usa como referencia de diseño y, si
entra en producción, **se asume mantenimiento propio**.

### Actualización del pase 54 (2026-12-19) — **EMEA en el plano del pago agéntico: mi sobre volvió a predecir CUMPLIMIENTO y la región volvió a escribir PLATAFORMA — SEGUNDO FALLO CONSECUTIVO, y por eso el que falla es la REGLA REGIONAL, no el pase**

- **Medido en el repo:** `saleor/saleor` **23.672★ BSD-3-Clause** (Python),
  `medusajs/medusa` **37.768★ 🔴 NOASSERTION** (TypeScript, se anuncia «for agents»),
  `x402-rs/x402-rs` **295★ Apache-2.0** (Rust), `forter/trusted-agentic-commerce-protocol`
  **180★ MIT**, `bitrefill/awesome-agentic-payments` **30★ CC0-1.0**.
- 🔴 **`54-P4` FALLA EN EMEA Y SE COBRA COMO FALLO.** Predije «EMEA escribe el **cumplimiento**
  (PSD2/PSR)». **No hay un solo artefacto de cumplimiento atribuible a la región en este plano.**
  Lo que hay son **plataformas de comercio** y una **implementación en Rust**. ⚠️ **Y lo predije
  sabiendo que había fallado igual en `53-P4`**, apostando a que allí no había obligación y aquí sí.
  ⇒ 📌 **Dos fallos seguidos con la obligación presente y ausente: la regla «EMEA = cumplimiento» no
  se sostiene y queda RETIRADA como predictor por defecto.** EMEA escribe **lo que se vende**, no lo
  que se le exige.
- **El estado real de la norma, con sus fechas y su incertidumbre:** para hoy **sigue rigiendo PSD2**,
  y **PSD2 no contiene ninguna disposición específica de pago agéntico**. El **PSR** tenía acuerdo
  provisional de noviembre de 2025, confirmado por **Coreper en abril de 2026**, con plenario del
  Parlamento señalado para el **14 de diciembre de 2026** — 🔴 **cinco días antes de este pase — y
  NO consta adoptado.** ⚠️ **Cota: fuentes secundarias en desacuerdo entre sí sobre el calendario;
  no se verificó contra el Diario Oficial. Grado C.** **Se publica la discrepancia, no un promedio.**
- 🔴 **El riesgo de licencia más caro del plano entero es EUROPEO y está a 37.768★.** `medusajs/medusa`
  excluye sus materiales *Enterprise Edition* de la concesión MIT con verbo **operativo**
  (`are not licensed` / `are governed by`). **La plataforma que mejor se vende como «for agents» es
  la única de su tabla que no se puede prometer en marca blanca entera.**
- 📌 **Para un encargo en la región:** se parte de **Saleor** (BSD-3-Clause limpia) o de Hyperswitch,
  **no de Medusa**, salvo que el cliente ya la opere — y entonces se enumeran sus ficheros Enterprise
  **antes** de firmar el alcance.

#### Pase 55 (2026-12-19) — **EMEA en el plano del modelo firmado: PLATAFORMA otra vez, y con esto son TRES medidas consecutivas — la regla «EMEA escribe el cumplimiento» queda enterrada, no sólo retirada**

**Lo que la región pone:** `open-component-model/signing-server` (**Apache-2.0**, **0★**, push
**2026-12-18**), el servidor de firma del **Open Component Model** —de origen SAP—, que describe y
firma **componentes de entrega**, no sólo imágenes; y `securesign/model-transparency`, el
*downstream* de **Red Hat** (**0★**, HEAD `dedbda93…`), que **no es pieza nueva sino un FORK** del
*upstream* de sigstore — y que esta KB estuvo a punto de publicar mal (ver la puerta del nombre).

🔴 **Dos piezas, las dos a CERO estrellas, las dos de INFRAESTRUCTURA DE ENTREGA.** Ni una de
cumplimiento. **`54-L8` retiró «EMEA escribe el cumplimiento» tras dos fallos en condiciones
opuestas; ésta es la TERCERA medición consecutiva en la misma dirección** ⇒ 📌 **la regla no está
«en revisión»: está REFUTADA. EMEA escribe PLATAFORMA, y conviene predecir eso.**

**El marco regulatorio que SÍ existe, y por qué no toca este plano.** El AI Act tiene el hito de
alto riesgo el **2026-08-02** (sanciones hasta **35 M€ o el 7 % del volumen global**), y hay señales
de **aplazamiento de algunas fases**, que se anotan como discrepancia y no como fecha firme
(`G55-4`). **Pero ninguna de sus obligaciones exige FIRMAR EL PESO.** Pide documentación técnica,
resumen del contenido de entrenamiento (medido en el pase 31) y gestión de riesgo.
⇒ **La firma del modelo es, en EMEA igual que en NA, una BUENA PRÁCTICA SIN DEBER.**

⚠️ **Cota de la región, declarada:** IDC mide que **el 59 % de las organizaciones EMEA descontinuó
algún proyecto de IA** y que **dos tercios siguen en madurez temprana** — cifras de casa de análisis,
no auditadas, y **se citan con su fuente, no como dato propio**.

**Lo vendible en un encargo EMEA:** firma de **componente de entrega** (OCM/`cosign`) integrada en el
expediente técnico del AI Act. **El argumento no es «lo exige la ley» —no lo exige— sino que el
expediente del art. 11 queda mucho más barato de producir si los artefactos ya vienen firmados.**

### Actualización del pase 56 (2026-12-19) — **EMEA en el plano de la revocación: la región pone la REGLA por cuarto pase seguido y aporta la ÚNICA pieza reutilizable del plano — pero la regla no nombra la revocación en ninguna parte**

⚠️ **Atribución por contenido y afiliación pública, no por metadatos** ⇒ **cota superior** (`G56-1`).

- 🥇 **La única fila del plano agéntico que un estudio puede reutilizar tal cual es europea y
  académica:** [leandro-ro/uppr-verifiable-credential-revocation](https://github.com/leandro-ro/uppr-verifiable-credential-revocation)
  (**2★**, ✅ `Apache-2.0`, push 2026-03-18) — revocación de credencial verificable **con
  preservación de privacidad**. **Es la pieza con mejor relación licencia/contenido de las doce.**
- 🔴 **Y la asimetría que decide un encargo EMEA: la regla NO pide revocación.** El hito de alto
  riesgo del **AI Act es el 2026-08-02**, y la prensa jurídica recoge **señales de aplazamiento de
  fases** (`G56-4`: se publican las dos y **no un promedio**). **Pero el articulado se construye
  sobre supervisión humana, gestión de riesgo y registro — no sobre un deber de RETIRAR la autoridad
  de un sistema en un plazo acotado.** ⇒ **En EMEA la revocación es ingeniería voluntaria, no
  cumplimiento**, y por eso la región **escribe el paper y no el producto**.
- **Madurez, con su denominador:** IDC sitúa **~dos tercios** de las organizaciones de EMEA en fases
  tempranas de madurez de IA, y reporta que **el 59 % ha discontinuado algún proyecto de IA**. El
  *AI Continent Action Plan* (abr-2025) busca reducir la dependencia tecnológica exterior.
- ⚠️ **El riesgo concreto que esta región se está fabricando:** investigación de proveedor (Veeam)
  describe despliegues que avanzan **a costa del control y de la visibilidad**. **Un despliegue sin
  revocación acotada es exactamente eso**, y en EMEA llegará a auditoría antes que en ninguna otra
  región.

### Actualización del pase 57 (2026-12-19) — **EMEA en el plano del registro del AI Act: la región pone la REGLA por sexto pase seguido, y este pase la regla SE MOVIÓ 16 MESES**

🥇🥇🥇 **El hallazgo regional del pase, y corrige la nominación heredada.** El **Digital Omnibus on
AI** —citado como **Reglamento (UE) 2026/1744, en vigor el 2026-07-27**— **aplazó** las obligaciones
de alto riesgo: **anexo III del 2026-08-02 al 2027-12-02** y **anexo I del 2027-08-02 al 2028-08-02**.
Los arts. **12** (registro por diseño), **19** (conservación por el proveedor, **mínimo seis meses**)
y **26(6)** (misma carga para el implantador) **siguen intactos en sustancia y todavía no son
aplicables**. Lo que **no** se movió: el art. 50 y dos prohibiciones nuevas del art. 5 que entran
**este diciembre**.
🔴🔴 **`G57-1` — NINGUNA de estas fechas se leyó en el Diario Oficial: `eur-lex.europa.eu` y
`artificialintelligenceact.eu` están BLOQUEADOS desde esta sesión (403 del proxy).** Todas salen de
notas de despacho y de proveedor. **Se publican con su clase y no como hecho primario.**

**Y la consecuencia medible: el mercado sigue al RELOJ, no al TEXTO.** El plano tiene **665
repositorios** (`eu-ai-act in:name`) que **leen** el reglamento —RAG, MCP, listas, clasificadores— y
**uno solo** que lo **ejecuta** escribiendo registro con plazo
([`systima-ai/aiact-audit-log`](https://github.com/systima-ai/aiact-audit-log), **MIT**, 9★).
**Siete de las ocho filas del plano razonan SOBRE la ley; una escribe un log.**
⚠️ Y la pieza más estrellada del articulado,
[`SonnyLabs/EU_AI_ACT_MCP`](https://github.com/SonnyLabs/EU_AI_ACT_MCP) (**Apache-2.0**, 35★),
**lleva 12 meses sin push**: sirve un calendario que cambió por debajo.

**Adopción, cifras con su clase.** IDC: **~2/3** de las organizaciones EMEA en madurez temprana y
**59 %** con algún proyecto de IA **discontinuado** (encuesta de **673** organizaciones, analista).
Veeam: despliegues que avanzan **a costa del control y de la visibilidad** (proveedor). ⚠️ **Un
despliegue sin registro conservable es exactamente eso, y en EMEA llegará a auditoría antes que en
ninguna otra región — sólo que ahora llegará en diciembre de 2027, no en agosto de 2026.**

### Actualización del pase 58 (2026-12-19) — **EMEA en el plano de la portabilidad: la región pone la PRUEBA y el ESTÁNDAR por séptimo pase seguido, y esta vez el organismo ARCHIVÓ su propia especificación sin licenciarla nunca**

Séptimo pase consecutivo con la región del lado de la **regla**; la novedad es **qué clase de regla**:
aquí no hay reglamento, hay **consorcio**. Khronos (origen europeo, gobernanza internacional) publica
**las dos suites de conformidad del plano**, que son **la única pieza que convierte «portable» en una
afirmación comprobable**:

| Pieza | ★ | Licencia **del fichero** | Último push |
|---|---|---|---|
| [KhronosGroup/OpenCL-CTS](https://github.com/KhronosGroup/OpenCL-CTS) | **237** | **Apache-2.0** (11.358 B / 1.581 pal) | 2026-12-17 |
| [KhronosGroup/SYCL-CTS](https://github.com/KhronosGroup/SYCL-CTS) | **76** | **Apache-2.0** (11.357 B / 1.581 pal) | 2026-12-10 |
| [KhronosGroup/OpenCL-Docs](https://github.com/KhronosGroup/OpenCL-Docs) | 431 | 🔴 **aviso de REENVÍO, no licencia** (1.198 B) | 2026-12-17 |
| [uxlfoundation/oneAPI-spec](https://github.com/uxlfoundation/oneAPI-spec) | 216 | 🔴 **SIN FICHERO** (4 ramas × 9 nombres) | **ARCHIVADO 2026-09-09** |

🔴 **El hallazgo regional, y es el mismo que esta flota lleva encontrando en cinco industrias
seguidas, agravado:** el organismo que publica la especificación neutral **no sólo la publica sin
fichero de licencia — además ARCHIVÓ el repositorio**. Y `OpenCL-Docs` no tiene licencia única sino un
**aviso que reenvía a los ficheros individuales** (CC BY 4.0 para las *specs*).
⚠️ **Matiz honesto, porque el titular fácil sería falso:** la UXL Foundation **sigue activa** —reunión
anual de miembros el **2026-01-15**, *oneAPI Dev Summit* el **2026-12-01**, colaboración anunciada con
Khronos sobre SYCL— y declaró para 2026 objetivos de **transparencia de gobernanza** (paneles de CI
públicos, actas del comité). **Lo archivado es el repositorio de la especificación, no la fundación.**
Fuente: páginas de la propia UXL y de Intel ⇒ **clase de fuente: parte interesada**.
⇒ 📌 **Para un encargo EMEA:** es la única región que aporta **el instrumento de verificación**, y
está **descapitalizado** (237★ y 76★). **Eso es exactamente una oportunidad de servicio**: correr la
CTS por el cliente es trabajo cualificado que nadie está vendiendo.

### Actualización del pase 59 (2026-12-19) — **EMEA en el plano de la reescritura determinista: la región escribe la mitad ACADÉMICA y la licencia bajo DERECHO NACIONAL — segundo artefacto jurídico específicamente EMEA de esta KB tras TypeCobol**

**Lo que la región pone, con nombre y fichero:**

| Pieza | Repo | Licencia | ★ | Origen declarado |
|---|---|---|---|---|
| Parche semántico para C | [coccinelle/coccinelle](https://github.com/coccinelle/coccinelle) | **GPL-2.0** | 832 | **Inria (FR) + DIKU, Universidad de Copenhague (DK)**, según su propio aviso de copyright |
| Metamodelo de Java | [INRIA/spoon](https://github.com/INRIA/spoon) | **CeCILL-C + MIT** | 1.968 | **Inria (FR)** |
| Reparación automática de programas | [SpoonLabs/astor](https://github.com/SpoonLabs/astor) | **GPL-2.0** | 214 | Laboratorio derivado de Spoon |
| Reescritor de PHP | [rectorphp/rector](https://github.com/rectorphp/rector) | **MIT** | 10.534 | Proyecto de origen checo |

🥇🥇 **EL ARTEFACTO JURÍDICO, Y ES EL SEGUNDO DE SU ESPECIE EN 59 PASES.** `INRIA/spoon` se publica
bajo **CeCILL-C**, licencia **redactada bajo derecho francés** y que su propio README describe como
*«French equivalent to LGPL»*, **en doble licencia con MIT**. ⇒ **Tras TypeCobol (CeCILL-C), es el
segundo artefacto específicamente EMEA que esta KB registra**, y la lectura correcta **no** es
«licencia rara»: **la doble licencia MIT deja la concesión INTACTA para un integrador.** ⚠️ **Y por eso
la API dice `NOASSERTION`: el fichero se llama `LICENSE-CECILL-C.txt`, nombre NO canónico.** **Cinco
nombres probados** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `licenses/…`) **antes de
afirmarlo** (obligación 67).

🔴 **LA ASIMETRÍA QUE IMPORTA: EMEA ESCRIBE LA HERRAMIENTA Y NORTH AMERICA ESCRIBE EL CERROJO.** Las
cuatro piezas EMEA son **copyleft o doble-licencia nacional**, ninguna *source available*. **La única
concesión recortada del plano entero la pone un licenciante norteamericano.** ⇒ **Séptimo pase
consecutivo en que EMEA aporta la norma o la prueba y no el producto comercial** — hoy con el matiz de
que **lo que aporta es jurídicamente MÁS usable que lo norteamericano**, no menos.

**Regulación:** el **AI Act se despliega por fases y con retrasos** —coberturas de 2026 apuntan a que
las obligaciones de alto riesgo podrían correrse de **agosto de 2026 a finales de 2027 o más allá**—
y **Reino Unido y UE divergen** explícitamente. ⚠️ **Fuente secundaria (consultoras y despachos), no
texto oficial: se declara como `G59-2` y no se publica como fecha firme.**

**Oportunidad concreta para un encargo EMEA:** es la región donde **el inventario de licencias es un
requisito de contrato, no una buena práctica**. **La determinación Category X de la ASF
(`apache/wicket#2115`) es munición directa**: permite argumentar ante un comité de arquitectura
europeo **por qué el catálogo de recetas no entra**, y vender en su lugar **recetas propias sobre
motor Apache-2.0 + `ast-grep` (MIT)**. **Spoon y Coccinelle dan además credibilidad académica local**
para un cliente público.


### Actualización del pase 60 (2026-12-19) — **EMEA en el plano del olvido en los pesos: la región es la ÚNICA que tiene el DEBER, y es la única sin una sola pieza de la que borra**

**El deber existe y es sólo de aquí:** el art. 17 del RGPD (derecho de supresión). **Pero el deber no
nombra a la técnica y la técnica no nombra al deber:** `right to erasure in:name` = **5
repositorios** en todo GitHub, frente a `machine unlearning in:name` = **587** ⇒ **factor 117×**.

🔴 **Y el hueco es REGULATORIO, no sólo de código: ninguna autoridad europea publica un método de
prueba de borrado en pesos.** La búsqueda devuelve papers y blogs de proveedor, no guía de regulador;
la lectura académica de 2026 dice que estos métodos **todavía no son aptos para despliegue a escala**,
y la de los proveedores de cumplimiento, que **el unlearning aproximado NO es supresión**. ⇒ **La carga
de la prueba recae entera en el proveedor del modelo, que es el cliente de Globant.**

**Lo que EMEA sí pone, y no es poco:** el anonimizador [dTsitsigkos/Amnesia](https://github.com/dTsitsigkos/Amnesia)
(**176★**, ATHENA Research Center) — **y es la pieza que destapó la tercera especie de `NOASSERTION`
de esta KB** (BSD-3 canónica **más** exclusión de cuatro ficheros `.java` por ruta). Y pone
`weaviate/weaviate` (17.002★), cuya licencia enruta entre BSD-3 y una licencia propietaria **según el
directorio**.

**Reloj regional en vigor, para fechar la propuesta:** el plazo de alto riesgo del AI Act es el
**2 de agosto de 2026**, con multas de hasta **35 M€ o el 7 %** del volumen global, aunque un despacho
advierte de que podría correrse a finales de **2027**. Adopción: **27 %** de los servicios financieros
EMEA ya usa IA en cumplimiento o vigilancia; la seguridad y la privacidad son barrera considerable para
el **37 %** de las firmas.

🔑 **Lo que decide un encargo EMEA:** es la única región donde «bórralo del modelo» es una **obligación
exigible** — y la única donde **no hay ni norma de prueba ni biblioteca local que la cumpla.**
Ese hueco es exactamente el entregable: **el procedimiento de prueba, no el algoritmo.**

### Actualización del pase 61 (2026-12-19) — **EMEA en el plano de la clase de apertura: la ÚNICA región con una prueba VINCULANTE de qué es «abierto» — y su propio modelo insignia no la pasaría con una licencia de la OSI, porque usa una suya**

**La regla, y es la única del mundo con sanción:** Reglamento (UE) **2024/1689**.
- **Art. 2(12):** exime **sistemas** liberados con licencia libre y de código abierto — **salvo** si
  son de alto riesgo, del art. 5 o del art. 50. **Varias lecturas lo llaman casi declarativo.**
- **Art. 53(2):** a los **modelos GPAI** con licencia abierta les releva de **dos deberes de
  documentación** y de nada más: **siguen la política de derechos de autor y el resumen del
  contenido de entrenamiento.**
- **Riesgo sistémico: NINGUNA exención.**
- 🥇 **La prueba de licencia, y es la frase que decide encargos:** **no califica** una licencia que
  limite el uso a fines no comerciales o de investigación, prohíba la distribución, exija licencia
  comercial separada para ciertos usos **o imponga restricciones activadas por UMBRALES DE ESCALA DE
  USUARIOS.**
- **Sanción:** desde el **2026-08-02** la Comisión puede multar a proveedores de GPAI con hasta el
  **3 % del volumen de negocio mundial o 15 M€**, lo que sea mayor.

🔴 **Y aquí la regla europea alcanza a una medición propia de esta KB de hace 53 pases:** los pesos
de **`datalab-to/marker` (41.298★)** y `surya` van bajo **OpenRAIL-M modificada, gratis sólo bajo
USD 5M de ingreso** (pase 8). **Ese umbral es exactamente la clase de restricción que el art. 2(12)
dice que NO califica.** **La KB tenía el hecho y no tenía su consecuencia jurídica. Ahora la tiene.**

**Lo que la región escribe en código, y es poco:**
- [`OpenLLM-France/OpenSourceAI-Definition`](https://github.com/OpenLLM-France/OpenSourceAI-Definition)
  — **4★, SIN FICHERO DE LICENCIA, `pushed_at` 2023-12-12.** **Es lo ÚNICO EMEA del plano de la
  definición, y es una posición de 2023 sin licencia.**
- [`marmelab/atomic-crm`](https://github.com/marmelab/atomic-crm) — **MIT, 1.514★, 2026-12-18**
  (Francia): la plataforma EMEA sobre la que sí se puede construir y cerrar.

🥇🥇 **LA ASIMETRÍA QUE DECIDE EL ENCARGO EMEA, Y ES INCÓMODA:** **Apertus**, el modelo suizo
celebrado como «totalmente abierto» y como el primero alineado con las obligaciones de transparencia
del AI Act, **no se publica bajo una licencia aprobada por la OSI: usa una propia, la *Apertus LLM
Acceptable Use Policy*.** ⇒ **La región que escribió la única prueba vinculante de apertura produce
su modelo insignia bajo términos a medida.** *(La alineación con el AI Act es una afirmación de sus
autores, no una auditoría independiente — reserva declarada.)*

🔑 **Lo que decide un encargo EMEA:** es la única región donde decir «es open source» en una
propuesta **es una afirmación con consecuencia sancionable**. **El entregable es el expediente que
prueba la clase de licencia de cada peso, y el AI Act no acepta la OSAID como atajo: tiene su propia
prueba.** ⇒ **Hay que correr LAS DOS.**

### Actualización del pase 62 (2026-12-19) — **EMEA en el plano de la instrucción de agente: la región pone CERO regla por primera vez en 62 pases, y el cero NO es un fallo suyo — es que el plano no tiene lado regulatorio en ninguna jurisdicción**

🔴 **Este es el apartado regional más corto de los cuatro, y el motivo es informativo, no una
laguna de búsqueda.** Desde el pase 49, EMEA ha puesto **la REGLA** en prácticamente todos los
planos de esta KB — el certificado TLS, el pasaporte digital de producto, la custodia de la clave,
el registro del AI Act, la portabilidad, la clase de apertura. **En el plano de la instrucción de
agente no hay regla que poner, porque no hay regla en ningún sitio.**

**Lo que se buscó y NO existe, dicho con lo que se buscó:**

- **No hay norma europea de este plano.** No aparece en el AI Act, ni en el Data Act, ni en el CRA,
  ni en el paquete de Soberanía de junio de 2026, ni en la propuesta de *Cloud and AI Development
  Act*. **El fichero de instrucciones de un repositorio no es un producto con elementos digitales,
  ni un sistema de IA, ni un servicio de datos** — no cae bajo ninguno de los instrumentos
  vigentes.
- **No hay organismo de normalización implicado.** Ni CEN/CENELEC, ni ETSI, ni ISO, ni IETF.
  La gobernanza del método está en la **Linux Foundation**, que es estadounidense.
- **No hay artefacto de definición atribuible a EMEA.** Los ocho formatos del censo pertenecen a
  fabricantes estadounidenses salvo `QWEN.md` (APAC).

**Lo que la región SÍ aporta, y es adopción, no definición:** `agent-sh/agnix` (**524★**,
Apache-2.0, `Organization`, `pushed_at` 2026-12-19) y `hermes-labs-ai/lintlang` (**157★**,
Apache-2.0, `Organization`, 2026-12-19) son las dos piezas con el perfil de *Organization* europea
del plano, **pero la atribución NO es verificable desde este entorno** porque `gh api users/{login}`
está rechazado ⇒ **se publica como candidata, no como atribución.** Ver `G62-3`.

📌 **Lo que esto significa para un encargo EMEA, en una frase:** en este plano **no se vende
cumplimiento** — se vende exactamente lo mismo que en North America, que es conversión entre
formatos y validación en CI. **Es el primer plano de esta KB donde el argumento regulatorio europeo
NO es un diferenciador de venta**, y proponerlo como tal sería vender humo.

⚠️ **Contexto regional que SÍ está medido y que conviene no mezclar con lo anterior:** la adopción
de IA por empresas de la UE estaba en el **20 % en 2025**, y el gasto europeo en IaaS de nube
soberana se proyecta de **6,9 mM USD (2025) a 12,6 mM USD (2026)** (Gartner, citado por Cloud
Security Alliance). **Ninguna de esas dos cifras es del plano de este pase**; se traen porque
enmarcan el presupuesto del cliente, no la convención del fichero.
### APAC

> **Actualización del pase 10 (2026-11-23) — el mapa regulatorio, por país y con fechas.**
> **Corea** es la jurisdicción más avanzada: su **ley integral de IA entró en vigencia en enero de
> 2026** —primera después de la UE— pero **las multas están pausadas al menos un año**, con
> enforcement administrativo pleno esperado a **principios de 2027**. En **febrero de 2026 Corea
> decidió NO introducir excepción de text-and-data-mining** en su ley de copyright, lo que afecta
> directamente a cualquier pipeline de entrenamiento con dato local.
> **Japón** mantiene el enfoque de promoción: la **AI Promotion Act** (aprobada 2025-05-28, en
> vigor 2025-06-04) es **ley marco sin penalidades**, y el **segundo AI Basic Plan fue aprobado por
> el Gabinete el 2026-07-14** — documento de estrategia, no norma exigible.
> **China** regula por reglas sectoriales, no por ley ómnibus: la **Ley de Ciberseguridad
> enmendada es exigible desde el 2026-01-01** y agrega **revisión de seguridad de IA y
> localización de datos**; hay **+550 servicios de IA generativa registrados a mediados de 2026**.
> El borrador de ley integral de IA de 2024 sigue siendo borrador.
> **India** es la más en movimiento: **AI Governance Guidelines** a fines de 2025, **enmienda a las
> IT Rules en febrero de 2026** para contenido sintético, **sin ley integral**, y en **julio de
> 2026 el gobierno señaló que podría ir a legislación dedicada**. El **RBI propuso en junio de
> 2026** que los bancos establezcan marcos formales de gobernanza de IA/ML.
> **Oportunidad de este pase:** APAC es donde la *localización de datos* y el *aislamiento* dejan
> de ser preferencia y pasan a ser requisito legal — y hoy existe la pieza correcta y con origen
> regional: **`TencentCloud/CubeSandbox` (13 414★)** e **`iflytek/skillhub` (5 478★)**, las dos
> Apache-2.0. ⚠️ **Advertencia que va junto:** el `LICENSE` de CubeSandbox es un **bundle de
> 25 798B** con componentes BSD-2-Clause embebidos — usable, pero las obligaciones de aviso no se
> cumplen copiando un Apache genérico. La ley de ciberseguridad china enmendada aplica **al
> despliegue**, no al repo.


**Estado.** La región que tiene el código. Dos de los tres agentes nuevos más fuertes del
ciclo salieron de laboratorios chinos: **`deepseek-ai/dsh-superagent-prototype`** (MIT, 24108★,
creado 2026-10-31) y **`zai-org/ZCode`** (Apache-2.0, 8814★), más **`wangzan101/Mika`**
(Apache-2.0, 9323★, agente on-device para Android) y **`HKUDS/nanobot`** (MIT, 50246★, HKU).
China promovió modelos open source como vía de difusión frente a los controles de exportación
de chips; en APEC, **21 economías acordaron respaldar IA open source con "strong security"**.
Singapur lidera el uso medido: **64.3% de share de usuarios de IA** (cifras Microsoft Q2 2026).

**Regulación — la más densa y la más útil del mundo para trabajo con agentes:**

- ⭐ **Singapur — Model AI Governance Framework for Agentic AI, enero 2026.** Cubre **cadenas de delegación y coordinación multiagente**. **Es el documento regulatorio más directamente aplicable al trabajo con agentes que existe en cualquier región, y debería leerse para TODO engagement agentic de Globant, no solo APAC.** MAS además está consultando guías de gestión de riesgo de IA.
- **Corea del Sur — AI Basic Act en vigor 2026-01-22**: el primer estatuto integral de IA de la región
- **Vietnam — ley de IA en vigor 2026-03-01**
- **Australia — National AI Plan**: leyes existentes + guía voluntaria, sin estatuto nuevo
- **China** — estándares y etiquetado de contenido; estrategia explícita de open source
- **Singapur — AI Verify**: toolkit **open source** de testing, útil como base de una práctica de evaluación

**Actualización 2026-11-23 — precisiones medidas sobre cuatro jurisdicciones:**

- **Corea del Sur** — el AI Basic Act **en vigor desde el 2026-01-22 tiene efecto extraterritorial**: aplica donde el sistema afecte a usuarios coreanos, con requisitos de transparencia, evaluación de riesgo, **supervisión humana** y documentación. Las fuentes discrepan sobre si es la primera o la segunda ley integral del mundo (después del AI Act de la UE); **lo que no está en discusión es que está vigente y que alcanza a un proveedor extranjero**.
- **China** — más de **550 servicios de IA generativa registrados a mediados de 2026** bajo las reglas vinculantes de algoritmos, síntesis profunda y IA generativa. El registro es el trámite, no la excepción.
- **Japón** — **AI Promotion Act en vigor desde el 2025-09-01**, descrito como **ley marco sin sanciones**: expectativas de transparencia y uso responsable apoyadas en leyes existentes. Es el régimen más liviano de la región.
- **India** — **sin ley específica de IA**, pero el gobierno **señaló en julio de 2026 que podría impulsar legislación dedicada**. Las fuentes discrepan sobre el efecto: una advierte que frenaría la adopción, otra reporta que la prioridad declarada sigue siendo innovación sobre regulación.

**Evidencia de código nueva de este pase:** [THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC)
— **44 251★, MIT verificado por archivo, push diario**, un aula multiagente interactiva de una
organización con contacto `@mail.tsinghua.edu.cn` (**Tsinghua**). **No es developer tooling**
—pertenece a la KB de education y así se registró en `agents/top.md`— pero como señal regional
es de primer orden: **un laboratorio académico chino juntando 44k★ con un producto educativo
completo bajo MIT.** La capacidad APAC ya no es solo pesos de modelo ni harnesses: son productos
verticales terminados y permisivos.

**Brecha informada:** las fuentes no coinciden sobre cuánto de esto es vinculante frente a
voluntario, y **Tailandia, Filipinas e Indonesia quedaron sin estado claro** en este ciclo
(no se pudo confirmar si la norma indonesia fue firmada).

**Oportunidad para Globant.** Dos ofertas distintas. (1) **Integración de open-weights**: si el
default local ya es DeepSeek/Qwen/GLM, la capacidad vendible es desplegarlos y gobernarlos con
LiteLLM + vLLM, no licenciar un modelo cerrado — y eso corta costos de forma medible.
(2) **Cumplimiento multi-jurisdiccional**, que acá es más duro que en ningún lado: un despliegue
regional cruza Corea (estatuto), Vietnam (estatuto), Singapur (framework), Australia
(voluntario) y China (etiquetado) a la vez. El framework de Singapur es el mejor punto de
partida para el diseño.

**Actualización 2026-11-23 (pase 7) — donde el token es más barato, la herramienta que mide el
token aparece primero.**

**La rama APAC del plano de costo es propia, no un puerto.** Cuatro de las piezas medidas este
pase salen del ecosistema chino: `QuantumNous/new-api` (52399★, **AGPL-3.0**, el gateway más
completo de la capa, con contabilidad de costo incluida), `songquanpeng/one-api` (37466★, MIT, su
antecesor **dormido desde 2026-01-09**), `codefuse-ai/ModelCache` (Ant Group, Apache-2.0) y
`Han-1413141/dsh-cost-meter` (751★, MIT, creado 2026-08-13, **UI bilingüe EN/中文**), que mide
costo por sesión y **cuotas de plan de coding**, no sólo tokens.

**Guerra de precios, con el conflicto explícito.** Las fuentes secundarias reportan que DeepSeek
hizo **permanente un descuento del 75%** el 2026-05-22 (V4-Pro ~$0.435 entrada / $0.87 salida por
millón; V4-Flash $0.14/$0.28, el tier más barato medido), con Qwen3 Max a ~$3.90 de salida y
Xiaomi MiMo V2.5 a ~$3. **Y otras fuentes de agosto de 2026 reportan lo contrario: que DeepSeek
subió precios el 2026-08-06, y que Zhipu también subió planes.** Ninguna de las dos mitades se
pudo confirmar contra anuncios oficiales de los laboratorios. **Se registra el conflicto sin
resolver**, y de ahí sale la regla operativa: ⚠️ **no cotizar un engagement con una tabla de
precios de terceros.** Es exactamente el riesgo de `AgentOps-AI/tokencost`, dormido desde
2025-09-05 (ver `repos/foundations.md`).

**Lo que sí es estructural y no depende del conflicto:** la mayoría de los flagships chinos salen
con **pesos abiertos** —la familia V4 de DeepSeek bajo **MIT**— y eso convierte el hosting en
commodity. Para un engagement APAC el modelo barato es **autohospedable**, lo que cambia la
pregunta de "qué API contrato" a "dónde corro los pesos".

| Regulación | Estado medido | Nota |
|------------|---------------|------|
| **Corea del Sur** | *AI Basic Act* **vigente desde 2026-01-22** | Ya registrado en pases anteriores; se reconfirma |
| **Vietnam** | **Ley de IA vigente desde 2026-03-01, con un año de gracia** | **Dato nuevo de este pase.** No estaba en ningún pase anterior de esta KB |
| **Australia** | *National AI Plan* orientado a acelerar adopción, **apoyado en leyes existentes**; retrocede de reglas duras para alto riesgo. Nueva **Office of AI** coordinadora | Fuente de industria (BSA): tratar como abogacía |
| **Singapur y Hong Kong** | Entraron a 2026 **sin ley de IA específica**; modelo de guías voluntarias y assurance | Mayer Brown / Linklaters |
| **India** | En jul-2026 el gobierno **señaló** que podría ir a legislación dedicada | Señal, no ley |
| **Adopción** | Forrester: **Singapur, Australia, Nueva Zelanda y Corea superan a la mayoría de países de North America y Europa** en adopción empresarial | El sudeste asiático es mucho menos uniforme |

**Lectura de venta.** APAC es la región donde el costo por token ya es bajo, así que **la dieta de
tokens vende menos y la soberanía del peso vende más**. El engagement natural es autohospedar un
modelo de pesos abiertos con `vLLM`/`SGLang` detrás de un gateway permisivo —`Portkey-AI/gateway`
(MIT) o `maximhq/bifrost` (Apache-2.0), **no `new-api`, que es AGPL-3.0**— y resolver el
cumplimiento por jurisdicción, que con Corea vigente, Vietnam vigente y Singapur/Hong Kong
voluntarios **no admite una sola configuración**. Ver `compose/patterns.md` → Receta 6.


#### Pase 8 — el plano de contexto: la barrera declarada es exactamente ésta

**El dato más directo de todo este pase, y es de esta región:** un informe de Confluent mide que
**49% de las empresas de APAC declara que su barrera principal es infraestructura de datos
insuficiente en tiempo real.** No el modelo, no el talento, no la regulación: **el dato.** Es la
única región donde la barrera declarada por las empresas coincide literalmente con el plano que
esta KB agregó en el pase 8.

**Y convive con el liderazgo en adopción:** Forrester reporta a las empresas de APAC a la cabeza
en uso de IA generativa (**63%**), con Singapur, Australia, Nueva Zelanda y Corea del Sur por
delante de la mayoría de los países de North America y Europa. AlphaSense advierte que la región
**se lee mejor como cinco historias de adopción distintas que como una**, con Japón cauteloso.
**La combinación —adopción alta, infraestructura de datos declarada insuficiente— es precisamente
el perfil de cliente del plano de contexto.**

**Regulación, con la taxonomía de Latham & Watkins (septiembre 2026):** marcos vinculantes
basados en riesgo (**Corea del Sur, Vietnam**), reglas dirigidas (**China**) y un tercer grupo de
enfoques voluntarios. Corea del Sur: **Basic Act vigente desde enero de 2026**, descrita como la
primera ley de IA integral y vinculante de la región. Singapur: principios FEAT en guías
sectoriales, no ley vinculante. Japón: cumplimiento voluntario. **Vietnam: ley vigente desde
2026-03-01** (dato del pase 7), y la BSA advirtió públicamente que su enfoque **eleva costos y
desalienta inversión** — dato nuevo de este pase.

**Tercera confirmación de que la rama china del stack es propia, no un puerto:** en el plano de
contexto, las dos piezas de peso son **`PaddleOCR`** (93 073★, Apache-2.0, PaddlePaddle/Baidu) y
**`modelscope/evalscope`** (3 724★, Apache-2.0, Alibaba). Se suma a lo medido en el plano de costo
(pase 7) y en open-weights (pase 4). **En un engagement de APAC conviene cotizar sobre ese stack,
no proponer el equivalente estadounidense y descubrirlo después.**

**La oferta que se desprende:** *la capa de datos antes que el agente*, dicho con el número de
Confluent en la primera lámina. Es la región donde no hay que argumentar que el problema existe:
la mitad del mercado ya lo declaró.

#### Actualización del pase 9 (2026-11-23) — la región produjo la pieza central del plano de entrega

**El plano de entrega es, otra vez, territorio APAC.** Las dos piezas más grandes que este pase
agregó a la KB salieron de la región:

- **[`alibaba/open-code-review`](https://github.com/alibaba/open-code-review)** — **55 640★**,
  Apache-2.0, Go, push de hoy. *"Battle-tested at Alibaba's scale."* **Arquitectura híbrida:
  pipelines determinísticos + agente LLM**, con ruleset multi-lenguaje propio (NPE, thread-safety,
  XSS, SQLi) y comentarios a nivel de línea, compatible con APIs de OpenAI y Anthropic.
  **Es el agente de code review más grande del vertical y no estaba listado en esta KB hasta hoy.**
- **[`keploy/keploy`](https://github.com/keploy/keploy)** — **19 969★**, Apache-2.0, **origen
  India**. Sandboxes de producción aislados: **genera el caso de prueba del tráfico real**, no del
  criterio del mismo modelo que escribió el código.

**La lectura estratégica es la misma de pases anteriores y se refuerza:** cuando esta KB mide un
plano nuevo, **la pieza de mayor escala suele ser APAC y suele ser permisiva.** Para una propuesta
en cualquier región, eso significa que **descartar repos por origen deja afuera lo mejor del set** —
y que la revisión de licencia y mantenimiento es el filtro correcto, no la geografía.

**Regulación, estado al día de hoy:**

| País | Estado |
|------|--------|
| **China** | El régimen más vinculante: PIPL + CSL + DSL más las medidas de recomendación algorítmica, síntesis profunda e IA generativa. **Más de 550 servicios de IA generativa registrados a mediados de 2026**; sanciones reportadas de hasta **50 millones de yuanes** |
| **Corea del Sur** | **AI Basic Act en vigor desde el 2026-01-22**, la ley general más amplia de la región. **El período de gracia termina y las multas administrativas entran plenamente hacia principios de 2027** — dato nuevo de este pase: la ventana de preparación se está cerrando |
| **Japón** | **AI Promotion Act: ley marco sin sanciones**, enfoque de promoción y principios |
| **India** | **Sin ley de IA dedicada**; DPDP Act más guías voluntarias. El gobierno **señaló en julio de 2026** que podría ir hacia legislación específica de enfoque basado en riesgo. **Se registra como no resuelto** |

**La oferta que se desprende para la región, en este plano:** *compuerta de entrega
multi-jurisdiccional*. Un cliente con operación en China, Corea y Japón enfrenta **tres regímenes
con tres niveles de exigibilidad**, y la política de despliegue —qué se puede desplegar, dónde, con
qué registro— es declarativa y versionable con `conftest` y `kyverno` (ambos Apache-2.0). **La
política como código es la única forma de que tres regímenes no se conviertan en tres pipelines.**

#### Actualización del pase 11 (2026-11-23) — **la región produjo la pieza de seguridad más madura del vertical**

**El hallazgo de repos de este pase es de APAC, y no es chico.**
**`Tencent/AI-Infra-Guard` (7 622★, Apache-2.0, `LICENSE` 11 362B leído)** es una plataforma
**full-stack de AI red teaming** —Agent Scan, Skills Scan y escaneo de MCP en un solo producto— y
**fue creada el 2024-12-25**: es decir, **el proyecto más maduro de todo el plano de seguridad de
agentes que mide esta KB no es de 2026 y no es norteamericano.** Se suma a
`alibaba/open-code-review` (55 652★, pase 10), `HKUDS/nanobot` (50 288★), `keploy` (India) y
`iflytek/skillhub`. **Cuarto pase consecutivo con evidencia de que la novedad no sale sólo de
EE.UU.** (tendencia 7). Y `jingyaogong/minimind` (69 370★, Apache-2.0, China) entra como material
de formación vivo.

**El mapa regulatorio, actualizado y con fechas:**

| País | Instrumento | Estado a 2026-11 |
|------|-------------|------------------|
| **Corea del Sur** | **AI Basic Act** | **Vigente desde el 2026-01-22** + Plan Básico 2026-2028. El régimen más desarrollado de la región; **el período de gracia avanza hacia multas administrativas plenas a principios de 2027** |
| **China** | **Ley de Ciberseguridad reformada** | **Vigente desde el 2026-01-01**, con **cláusula de seguridad de IA** añadida. Borrador de reglas sobre **servicios de IA interactiva (abr-2026)**; el borrador de Ley de IA de mayo-2024 **sigue pendiente** |
| **India** | AI Governance Guidelines + IT Rules | Sin ley específica vinculante. **Etiquetado obligatorio de contenido generado por IA desde el 2026-02-20.** En julio de 2026 el gobierno **señaló que podría legislar** |
| **Japón** | **AI Promotion Act** | **Sin sanciones** (promoción primero). **Plan Básico de IA actualizado en julio de 2026** |

**La lectura operativa no cambió, se endureció:** no hay modelo regulatorio único en APAC. Corea,
China y Vietnam tienen reglas vinculantes; Japón, Singapur, Hong Kong, Australia e India se apoyan
en derecho existente y guías. **Los instrumentos que de hecho obligan hoy son los de datos
personales** —PIPL (China), APPI (Japón), PIPA (Corea), DPDP (India)— y **los reguladores
financieros son los más activos por sector.** Esto es exactamente la receta 6: una política por
jurisdicción, versionada, con el agente leyéndola como dato.

**El detalle con consecuencia comercial inmediata:** el etiquetado de contenido generado por IA en
India (desde 2026-02-20) y en China (desde sep-2025) **es un requisito de producto, no de
compliance**: si el entregable del engagement genera texto, imagen o código visible al usuario
final, el marcado tiene que estar **en la arquitectura**, no en el manual.

> **Vacío declarado:** las búsquedas de este pase **no devolvieron cifras de adopción empresarial
> de APAC verificables para 2026** ni un listado creíble de players regionales de tooling de
> ingeniería. Lo medido y citable de la región es **código** (los repos arriba) y **regulación**
> (la tabla), no penetración de mercado. **Las cifras de adopción de APAC de pases anteriores no
> fueron re-verificadas en este pase y deben tratarse como tales.**


#### Pase 12 (2026-11-23) — el plano de legado: **la región donde el problema tiene fecha oficial**

**APAC es, de las cuatro, la que tiene el caso de negocio más explícito y respaldado por un
ministerio.**

- **Japón — el "precipicio digital de 2025" (2025年の崖):** el informe de **METI** advierte que los
  sistemas financieros envejecidos, **muchos en COBOL**, limitan cada vez más la capacidad de
  innovar, y el riesgo es **de fuerza laboral**: los ingenieros COBOL se jubilan **más rápido** de
  lo que los sistemas se modernizan. ⚠️ La cifra que circula —**hasta ¥12 billones (trillion) de
  pérdidas económicas anuales a partir de 2026**— viene de **un blog secundario que cita a METI**,
  no del informe: **se registra con la fuente marcada y no se cita como dato de METI.**
- **El mercado se organizó para esto:** **FPT y SCSK** crearon la *joint venture* **COBOL PARK**,
  enfocada en mainframe y COBOL del sector financiero, con el mercado estimado por las propias
  empresas en **~¥500 000 millones**, y FPT declara que aplicará herramientas de IA dentro de la
  JV. **Fujitsu** lanzó **Fujitsu Application Transform**, servicio de IA generativa que analiza
  código fuente y **produce documentos de diseño**, ofrecido como SaaS en Japón.
- **Lo que eso significa para competir ahí:** en Japón **la demanda está canalizada por JVs e
  integradores locales con décadas de relación**, y el entregable que compran primero **no es el
  código migrado: es la documentación del sistema que nadie entiende**. Coincide con lo que el
  benchmark permite prometer (comprender y documentar sí; migrar, con reservas) y con la capa que
  esta KB acaba de medir como abundante y permisiva.
- **Y el hueco técnico:** `mainframe agent mcp stars:>=10` → **0**. Nadie expuso un mainframe por
  MCP en abierto; Zowe (EPL-2.0) es la puerta y **el servidor MCP sobre Zowe no existe**.

**Gap declarado:** **no se encontró ningún dato de India** sobre adopción de IA en modernización de
legado, ni regulación APAC específica del plano, pese a que India es el mayor polo de servicios de
mainframe del mundo. **Las búsquedas por región de este pase devolvieron Japón y nada más: eso es
un hueco de cobertura, no evidencia de ausencia.**

#### Pase 13 (2026-11-28) — accesibilidad: **un reloj a 2027 y un gobierno que admite estar atrasado contra su propio plazo**

> **Japón, y es fuente primaria —la página de la propia Agencia Digital (`digital.go.jp`)—.** El
> objetivo declarado es **nivel AA de JIS X 8341-3:2016 más 18 criterios A/AA adicionales**, con
> **fecha 2027-03-31**. Y el dato que vale el pase: **al 2026-03-31 la propia Agencia Digital
> reporta conformidad sólo *parcial* con el nivel A**. **El gobierno que fija el estándar va atrasado
> contra su propio plazo, y lo publica.** JIS X 8341-3:2016 está alineada con WCAG 2.0 (una fuente
> secundaria dice que desde 2024 se actualizó hacia WCAG 2.1 — **sin confirmar**). Obligatorio para
> el sector público; **voluntario para el privado**.
>
> **Corea del Sur: las fuentes discrepan en la versión.** Una cita **KWCAG 2.2** (publicada en 2022)
> como obligatoria para sitios de gobierno; otra cita **KWCAG 2.1** mapeada a WCAG 2.1 AA. Una
> sostiene que la **National Informatization Act** obliga a sitios **públicos y privados grandes**.
> **Ninguna de las tres está confirmada en fuente primaria: verificar en el documento KWCAG oficial
> antes de comprometer un nivel.**
>
> **Australia: discrepancia de versión, igual de sin resolver.** La **Disability Discrimination Act**
> más el **Digital Service Standard** de la DTA exigirían **WCAG 2.1 AA** para el gobierno federal
> según dos fuentes, mientras otras dicen que la **Australian Human Rights Commission** usa
> **WCAG 2.0 AA** como referencia. La DDA se aplica a sitios web desde el caso *Maguire*. **No
> encontré el texto del mandato de la DTA en fuente primaria.**
>
> **La oportunidad de la región, y es de arquitectura:** los tres relojes se satisfacen con **un
> único artefacto** —un sitio que pasa **WCAG 2.1 AA** con el expediente que lo demuestra—, porque
> JIS AA, KWCAG y el Digital Service Standard están todos mapeados sobre la misma base WCAG. **Una
> implementación cubre tres jurisdicciones**, igual que el pase 8 de `retail-kb` encontró que un
> element string GS1 correcto cubría China e India a la vez. Y el atraso declarado de Japón **con
> fecha a 16 meses** es el gancho comercial más concreto de APAC en este plano.


#### Pase 14 (2026-11-29) — gobierno del dato: **APAC escribió la capa agéntica, y es la que no se puede entregar**

**La inversión regional más nítida de este pase.** El tramo texto-a-SQL —la capa agéntica del
plano— es **abrumadoramente de autoría APAC**: `OtterMind/Chat2DB` (28.377 ★, China),
`eosphoros-ai/DB-GPT` (20.342 ★, China), `Canner/WrenAI` (18.424 ★, Taiwán), `dataease/SQLBot`
(7.221 ★, FIT2CLOUD, China), `jeecgboot/jimureport` (8.646 ★, GPL-3.0, China), más
`apache/gravitino` (3.443 ★, Apache-2.0, origen Datastrato) en el tramo de catálogo.

**Y es exactamente el tramo con las licencias menos entregables del plano** (TREND 46): Apache-2.0
modificada que prohíbe *Managed Delivery* y OEM, GPLv3 modificada que prohíbe quitar el logo, tabla
de ruteo con AGPL preenviada. **APAC tiene la capa que al resto del mundo le falta, y la licencia
con la que un estudio de servicios no puede trabajar sin negociar.**

La excepción importa y es la recomendación operativa para la región: **`eosphoros-ai/DB-GPT` es
MIT limpia, viva (push 2026-11-29) y entregable** — el único artefacto del tramo alto que reúne las
tres cosas, y es de aquí.

**Postura regulatoria, fragmentada (secundarias):** Singapur tiene marcos **voluntarios**, no ley
específica; India publicó guía nacional de gobierno de IA en **noviembre de 2025** (MeitY); Vietnam
legisla gobierno del dato e IA a ritmo muy alto; Australia, China, Japón, Corea y Singapur van por
caminos distintos. **No hay un régimen APAC: hay una matriz.**

**La soberanía es el criterio de compra, y eso favorece a este plano:** se reporta que cerca de
**la mitad** de las empresas de la región harán de los controles de soberanía —infraestructura
en-región y residencia del dato— un criterio **principal** de elección de plataforma de nube e IA.
Residencia del dato es una pregunta de **catálogo y linaje**, no de modelo: se contesta con
OpenMetadata/DataHub + OpenLineage (Apache-2.0, entregables), no con el agente.

**Reconocimiento alto, ejecución baja (secundarias, dirección defendible y números no):** se
reporta **93%** de empresas APAC que reconocen que la IA obliga a mirar calidad y gobierno del
dato, con el seguimiento muy por detrás; y **49%** que señalan infraestructura insuficiente para
dato en tiempo real como barrera. **El discurso ya está ganado en la región; lo que falta es el
artefacto auditable.**


#### Pase 15 (2026-11-29) — PQC: **Australia tiene el plazo más temprano del mundo y es la única hostil al híbrido**

> **Confianza:** secundaria; trackers y consultoras. Donde las fuentes se contradicen, se dice.

- **Australia (ASD) — el plazo real más agresivo del planeta:** **cesar criptografía asimétrica
  tradicional a FIN DE 2030**, cinco años antes del 2035 de UE/UK/NIST. Pasos intermedios: plan de
  transición refinado hacia **fin de 2026** y **comienzo de la transición en sistemas críticos a fin
  de 2028**. **⚠️ ASD NO RECOMIENDA esquemas híbridos** (no los prohíbe). **Su carácter obligatorio
  está DISPUTADO entre fuentes**: una lo da como vinculante para sistemas de gobierno, otra califica
  la guía de no vinculante. Decirlo así al cliente.
- **Singapur — dos vías, y la vinculante no menciona cuántica:** el *Quantum-Safe Migration
  Handbook* de la **CSA** fija para dueños de **CII**: **planes de migración al 2027-03-31**,
  **compra *quantum-safe-ready* desde el 2028-01-01** y **migración completa a fin de 2031**. **El
  Handbook es NO obligatorio, y el vinculante *Cybersecurity Code of Practice* NO tiene requisito
  cuántico** — la misma distinción programa-vs-estatuto que hubo que hacer en NA y la UE. Aparte,
  **MAS** declaró el **2026-07-28** que emitiría expectativas supervisoras **durante 2026**:
  **SIN CONFIRMAR si ya se emitieron** — quedan 32 días del año y es una pregunta abierta concreta
  para el próximo pase.
- **Japón (CRYPTREC):** guía PQC de **abril 2025** y **ML-KEM incorporado a la lista de cifrados
  aprobados**. Hoja de ruta de migración del gobierno nacional esperada **~mayo 2027**. Transición
  completa estimada **~2035**, pero **un tracker lo marca TBD: tratar 2035 como ESTIMACIÓN, no como
  fecha**.
- **Corea del Sur (KpqC):** **4 algoritmos nacionales seleccionados en enero de 2025** y tres rondas
  de pilotos de gobierno. **Ninguno está aún validado para uso gubernamental y el esquema vinculante
  (KCMVP) tiene CERO entradas PQC.** Consecuencia de ingeniería real y facturable: **las
  organizaciones pueden necesitar soportar NIST *y* KpqC a la vez — doble pila, no sustitución.**

**Nota de continuidad:** `retail-kb` p10 declaró Japón y Corea como **brecha de cobertura** de esta
red («ambos con esquemas maduros y ninguna obligación fechada encontrada»). **Este pase cierra parte
de esa brecha con fechas concretas** para los dos, y la deja abierta sólo en el carácter vinculante.

**Oportunidad APAC, y es la más específica de las cuatro:** **el perfil híbrido NO es un entregable
global.** Un `X25519MLKEM768` que satisface a NIST, a la UE y a Brasil es exactamente lo que ASD **no
recomienda**. Vender «un artefacto, cuatro regímenes» sin esa excepción es un error técnico
localizable en Canberra. Y en Corea, el trabajo es **doble pila**, que es más caro y nadie lo está
cotizando.


#### Pase 16 (2026-11-30) — i18n/l10n: **la región que PRODUJO la capa abierta del plano, y un gobierno que ya compró un modelo de traducción**

**APAC no es aquí un mercado que adopta: es el sitio donde se escribió el código.** De las piezas
permisivas de traducción medidas en este pase, **las dos más específicas por idioma son asiáticas**:

| Pieza | Origen | Licencia (bytes) | Dato |
|---|---|---|---|
| [AI4Bharat/IndicTrans2](https://github.com/AI4Bharat/IndicTrans2) | India (IIT Madras / **Bhashini**, Digital India) | **MIT** (1.129 B) | Traducción para **las 22 lenguas constitucionales** de la India, con el corpus **BPCC** y los *benchmarks* **IN22** abiertos. El mayor esfuerzo de MT abierta por número de lenguas de un solo país |
| [pfnet/plamo-translate-cli](https://github.com/pfnet/plamo-translate-cli) | Japón (Preferred Networks) | **Apache-2.0** en el código; **pesos bajo *PLaMo Community License*** | **La Digital Agency japonesa lo seleccionó para despliegue on-premise en los ministerios**, citando desarrollo doméstico y requisitos de seguridad. Push **el día de este pase** |
| [aisingapore/sealion](https://github.com/aisingapore/sealion) | Singapur (AI Singapore) | **sin fichero de licencia**; README: MIT *«as much as possible»*, pero **depende del modelo base** | LLM multilingüe para lenguas del Sudeste Asiático. El caso que **documenta por escrito** la décima forma del defecto de licencia |

**La compra japonesa es el dato que cambia una conversación comercial**, y hay que leerlo con
precisión: un gobierno **eligió un modelo de traducción concreto para correr dentro de sus
ministerios** y la razón declarada fue **procedencia doméstica y seguridad**, no calidad. Es el
precedente más fuerte del plano de que la soberanía lingüística se compra. Contexto: el **segundo
Plan Básico de IA** se aprobó en Consejo de Ministros el **14 de julio** (revisa el de diciembre de
2025) y es **estrategia, no ley**; la norma japonesa —la **AI Promotion Act**— es deliberadamente
flexible y pro-innovación, y el plan habla de *«open AI sovereignty»*, evitar dependencia de un solo
proveedor o país.

**Corea: la ley más dura de la región y dinero nombrado.** La **AI Basic Act** está **en vigor**, lo
que convierte a Corea en **la primera jurisdicción después de la UE** con una ley integral de IA. El
Gobierno comprometió **₩530.000 millones (~390 M USD)** para que **cinco** empresas construyan LLM
soberanos: **Naver Cloud, SK Telecom, LG AI Research, NC AI y Upstage**. *Fuente única, verificar:*
una de las fuentes afirma que **Naver Cloud fue excluido del programa por incumplir un requisito de
soberanía** — no corroborado, no usarlo en una propuesta.

**Indonesia y el Sudeste Asiático:** dos **Reglamentos Presidenciales** sobre IA siguen **en proceso
de aprobación** tras consultas con la industria, con finalización **objetivo 2026** — es decir,
**todavía no hay norma**. Modelos locales en producción: **Sahabat AI** (Indonesia) e **ILMU**
(Malasia). Singapur empuja **SEA-LION** dentro de su *National AI Strategy 2.0*.

**El dato de demanda, con su cautela:** un estudio basado en Accenture reporta que **64% de las
empresas del Sudeste Asiático** planean aumentar la inversión en IA soberana en dos años, mientras
**sólo 25% de las organizaciones APAC** extienden hoy la soberanía **a los modelos** y no sólo a los
datos, con el **coste** como barrera principal. **Son cifras de consultora, no de regulador**, y el
hueco entre esos dos números es precisamente donde entra un integrador. **No hay en la región ningún
mandato gubernamental de usar modelos locales**: el precedente más fuerte sigue siendo la elección
japonesa, que fue una **decisión de compra**, no una obligación.

> **Hueco declarado, no silencio:** **China** quedó medida sólo por fuentes de consultora
> (iniciativa *«AI Plus»*, 15º Plan Quinquenal 2026–2030) y **no se encontró nada específico sobre
> obligación lingüística ni sobre herramienta de localización abierta china** en este plano. **Es un
> hueco de mi medición, no una ausencia medida.** `bhashini.gov.in` **no resuelve DNS** en esta
> sesión, así que el papel de Bhashini se apoya en fuentes secundarias y en el repo de AI4Bharat.

#### Pase 17 (2026-11-30) — el aviso: **APAC tiene el portal más viejo del mundo y el único régimen que corre CONTRA la divulgación**

**El hallazgo estructural de la región, y es una inversión de signo que rompe cualquier manual
global.** En EMEA y NA el deber empuja a **publicar** el aviso; **en China el deber empuja a
entregarlo al Estado y a NO publicarlo**.

🔴 **China — el reglamento RMSV invierte el plano.** Toda empresa que opera en China y descubre una
vulnerabilidad en un producto de red debe **reportarla al MIIT dentro de 48 horas**, y hacerlo
**antes de cualquier divulgación a una organización extranjera**. Prohíbe publicar información sobre
la vulnerabilidad **antes de que exista parche**, salvo coordinación con el fabricante y el MIIT, y
prohíbe divulgarla a *«organizaciones o individuos del exterior»* antes de que sea pública
internamente. La base del MIIT (**NVDB**) **comparte los datos con CNCERT/CC y el Ministerio de
Seguridad Pública** (art. 7, secc. 3), con subbases para productos de red generales, ICS, TI
gubernamental, vehículos conectados y aplicaciones móviles. ⚠️ **Fechas en conflicto, registradas sin
resolver:** publicado **julio de 2021** según una fuente, **en vigor septiembre de 2021** según
otras. ⚠️ **Y el encuadre es contestado:** la mayoría de las fuentes son análisis de política con una
preocupación declarada sobre el acceso estatal chino al dato de vulnerabilidad. **Para el articulado
exacto hay que leer el texto oficial de CAC/MPS/MIIT, que NO se leyó en este pase.**

> 🔴 **EL CONFLICTO DURO QUE HAY QUE ESCRIBIR EN EL CONTRATO, NO DESCUBRIR EN LA AUDITORÍA: un
> fabricante global con presencia en China y producto en el mercado europeo recibe dos órdenes
> incompatibles sobre el mismo hecho.** El CRA le exige reportar a ENISA y al CSIRT coordinador en
> 24 h; el RMSV le exige reportar al MIIT en 48 h **y no divulgar al exterior antes de la publicación
> doméstica**. **Un único *playbook* global de divulgación es un pasivo legal exactamente en ese
> par.** Ver `compose/patterns.md` → **P54**.

**Japón — la infraestructura más antigua del plano, y está viva.** **JVN** (Japan Vulnerability
Notes) lo operan **conjuntamente IPA y JPCERT/CC desde 2004**: es **el portal nacional de
coordinación en operación continua más antiguo que midió esta KB**, y sus entradas incluyen
descripción, **análisis propio de JPCERT/CC**, notas del fabricante y solución recomendada. Sigue
produciendo: avisos con fecha **2026-11-27** en el momento de la medición, con casos de coordinación
real (una extensión de Chrome de DeepL, `web2py`, EspoCRM). **Y Japón exporta doctrina:** JPCERT/CC
**co-firmó la guía conjunta de CVD del 2026-07-15** junto a CISA, NSA, NCSC-NL y NCSC-UK.

**India — el reloj más corto de la región para incidentes.** Las *Directions* de **CERT-In (2022)**
siguen vigentes en 2026 y exigen reportar incidentes especificados **dentro de 6 horas** desde que se
**advierte** el incidente o se notifica a la entidad —**el plazo corre desde el conocimiento, no
desde el inicio del incidente**—, admitiendo un primer reporte parcial. Además: punto de contacto
registrado, **retención de logs 180 días** y relojes sincronizados. ⚠️ **No corroborado:** una fuente
describe *Directions* del RBI de julio de 2026 con reporte en 6 h vía plataforma **DAKSH**; sin
corroboración independiente, **registrado como afirmación no verificada**. **Hueco declarado: las
fuentes no cubren las reglas de divulgación de vulnerabilidades de CERT-In, sólo de incidentes.**

**Australia — tres relojes independientes sobre el mismo evento.** SOCI Act **s 30BC**: incidente
crítico con **impacto significativo** en la disponibilidad → **12 horas** a ASD/ACSC; impacto
**relevante** menor → **72 horas** (definiciones en s 12N y s 12M). Y **separado del SOCI**, el
**Cyber Security Act 2024 s 27** obliga a reportar un **pago de ransomware en 72 horas** desde el
pago o desde conocer que se hizo —**incluido el pago hecho por una aseguradora o un negociador en
nombre de la entidad**—, con la *Ransomware Payment Reporting Rules* en vigor desde **2025-05-30**.
**Los tres plazos corren por separado, y la notificación bajo la Privacy Act es un cuarto.**
⚠️ **No verificado:** una guía menciona *«June 2026 Enhanced Rules deadlines»* sin detalle.

> **HUECO DECLARADO EXPLÍCITAMENTE, PORQUE EL SILENCIO SE CONFUNDE CON COBERTURA — COREA.** Se buscó
> divulgación coordinada de **KISA** para 2026 y **no se encontró nada**: ni programa, ni política, ni
> artefacto. **Es un hueco de mi medición, no una ausencia medida**, y pesa porque esta misma KB
> registra a Corea con marco de IA vinculante (AI Framework Act) y con criptografía nacional propia
> (KpqC, pase 15). **Trabajo nombrado para el próximo pase: el sitio de KISA y KrCERT/CC leídos
> directamente, y en coreano.** Tampoco se midieron Taiwán, Singapur ni el resto del SEA en este
> plano.

> **Oportunidad Globant en APAC.** La venta no es herramienta: **es el mapa de relojes y la
> arquitectura que lo soporta**. Un cliente manufacturero con producto en Europa, operación en China
> y clientes en Australia tiene **cuatro deberes con cuatro destinatarios y dos de ellos en tensión
> directa**. El entregable es el **expediente por jurisdicción con una decisión de ruteo explícita**,
> y Japón aporta la pieza reutilizable: **JVN y la guía conjunta de cinco agencias son doctrina
> pública**, o sea andamiaje gratis.


#### Pase 18 (2026-12-01) — el plano de la salida: **Corea extendió la portabilidad a toda la economía y la India deliberadamente NO la tiene**

**El dato más fuerte de APAC en este plano, y es positivo:** la **PIPC coreana anunció en
abril-2026 que el derecho de portabilidad de datos de los ciudadanos se extiende a todos los
sectores principales de la economía.** Es el régimen de portabilidad más amplio medido en este pase
fuera de la UE — más amplio que el recorte de Utah, que sólo alcanza redes sociales. Corea es además
la jurisdicción con **la primera ley de IA integral y jurídicamente vinculante de la región,
introducida en enero-2026**.

**Y el hallazgo negativo, que vale tanto como el positivo:** **la DPDP Act de la India NO incluye un
derecho de portabilidad al estilo GDPR.** No es un retraso de implementación, es una ausencia de
diseño. Para una entrega regional eso cambia la arquitectura: **el mismo producto de portabilidad que
se vende en Seúl no tiene base legal que lo exija en Delhi.** La DPDP va por despliegue por fases con
plena exigibilidad hacia **mayo de 2027**, y permite transferencias al exterior salvo que el gobierno
restrinja un país de destino (**no se encontró lista notificada**); no impone localización universal,
aunque reglas sectoriales como las de pagos siguen aplicando. **FECHAS EN DISCREPANCIA ENTRE FUENTES,
no resueltas: notificación de las Rules 13 vs. 14 de noviembre de 2025, y deberes principales 13 vs.
14 de mayo de 2027. No citar un día concreto sin el Gazette oficial.**

**Japón: buscado y NO ubicado.** Las fuentes consultadas **no tratan portabilidad ni
interoperabilidad de nube bajo la APPI**; cubren consentimiento de transferencia transfronteriza y
el mapeo de flujos para la DPDP india. El enfoque japonés de IA se describe como **"estrategia antes
que ley"**, de cumplimiento voluntario. **Queda escrito como hueco, no como cobertura.** Nada
específico y citable sobre reglas chinas de portabilidad de nube en este plano.

**Marco regulatorio de IA, para situar al comprador:** Latham & Watkins (sept-2026) clasifica APAC en
marcos vinculantes basados en riesgo (**Corea del Sur, Vietnam**), reglas focalizadas (**China**) y
una tercera categoría que la fuente corta. Singapur va por guías sectoriales y marcos voluntarios, no
legislación vinculante. **Vietnam está señalado por BSA como preocupación: las reglas podrían
encarecer y desincentivar el despliegue.** Forrester reporta que **Singapur, Australia, Nueva Zelanda
y Corea del Sur superan a la mayoría de países de América del Norte y Europa en adopción empresarial
de IA** — APAC lidera adopción mientras divergen las estrategias.

**La lectura de arquitectura para APAC:** la región es **cinco mercados, no uno**, y en este plano la
divergencia es máxima — portabilidad universal en Corea, inexistente por diseño en India, no
localizada en Japón. **La soberanía del dato y las reglas transfronterizas son la restricción
recurrente**, y un paper de CIGI (feb-2026) resume el estado global como **"clusters de
interoperabilidad y no un estándar único"**. Eso favorece exactamente la pieza que este plano tiene
viva y permisiva: un conector que se configura por jurisdicción en vez de un producto por país.

#### Pase 19 (2026-12-01) — la cartera de identidad: **TRES diseños distintos en una sola región, y en dos de ellos NO HAY CARTERA QUE CONSTRUIR**

> **Confianza:** licencias / estrellas **de primera mano**; **todo dato regulatorio y toda cifra
> de despliegue es SECUNDARIO** (ninguna fuente primaria de gobierno resolvió en esta sesión).

**APAC no tiene «una velocidad»: tiene tres arquitecturas incompatibles entre sí.** Esto es más
consecuente que cualquier diferencia de ritmo, porque **determina si hay software que construir.**

**(1) JAPÓN y COREA — la credencial va a una cartera PROPIETARIA.**
La **My Number Card** japonesa entró en **Apple Wallet el 2025-06-24**, reportada como **la primera
identidad nacional en Apple Wallet fuera de EEUU**, usando Face ID / Touch ID en lugar del PIN para
comprobaciones de identidad, **edad** y residencia. El lanzamiento en **Android / Google Wallet**
tiene fecha **2026-10-20**, reportada como **objetivo, no como lanzamiento confirmado**. Dos
condiciones que importan y están sin cerrar: el teléfono debe llevar **un chip de seguridad que
cumpla especificaciones del gobierno**, y **la Agencia Digital no ha publicado ni los criterios ni
la lista de dispositivos compatibles**; además se estudian salvaguardas para **restringir el uso de
la tarjeta móvil si aparecen vulnerabilidades graves**. Escala: **~104,18 millones** de tarjetas a
fin de julio-2026. **Corea** tiene el ID móvil **en vivo desde marzo-2025** con **15 bancos
integrados** y la misma validez que la cédula física; y el gobierno **ordenó a las tres operadoras
renombrar y rediseñar su servicio PASS** para evitar confusión con el ID estatal.

> ⇒ **En Japón y Corea no hay cartera open source que construir, y no la habrá: el artefacto que
> importa es de Apple y Google.** Lo que queda es **el lado verificador**. Publicar el estándar no
> produce nada abierto cuando el artefacto no es implementable por terceros.

**(2) SINGAPUR — federación OIDC, no cartera.** Singpass es un **proveedor de identidad federado**:
**no hay credencial en manos del usuario**, hay una llamada a una API del Estado. La pieza abierta
es un *helper* de **relying party**:
[`GovTechSG/singpass-myinfo-oidc-helper`](https://github.com/GovTechSG/singpass-myinfo-oidc-helper)
(**MIT**, 32★, último push 2026-07-09). **Un engagement que trate Singapur como «cartera» diseña el
sistema equivocado:** no hay presentación que verificar offline, hay un contrato de API.

**(3) INDIA — la única plataforma de identidad nacional OPEN SOURCE del mundo.** **MOSIP**, creado
en 2018 en el IIIT-Bangalore, **MPL-2.0** (verificado por bytes: 16 724 B `sha256:4b89d4518bd1`,
**byte-idéntico** entre [`mosip/mosip`](https://github.com/mosip/mosip) y
[`mosip/esignet`](https://github.com/mosip/esignet)), registrado como **bien público digital de la
ONU**, con los gobiernos eligiendo sus propios proveedores de biometría e integradores.
**MPL-2.0 es copyleft de ARCHIVO:** módulos nuevos en archivos nuevos pueden quedar propietarios;
**modificar un archivo de MOSIP obliga a publicar ese archivo.** Es la copyleft más manejable del
plano. Dentro de la plataforma hay **una excepción MIT** verificada por bytes
([`mosip/android-registration-client`](https://github.com/mosip/android-registration-client),
1 093 B `fa668fc3547b`, marcado `WIP` por sus autores) y la documentación está en **CC0-1.0** —
**dominio público sin ni siquiera atribución, el contraste exacto con el CC-BY de la UE sobre el
mismo tipo de artefacto**.

**CONTEO DE PAÍSES EN DISPUTA, cuatro cifras y ninguna elegida:** **14** despliegues nacionales,
**16+**, **«más de 15»**, y **«más de 25 adoptando o explorando»** (documento del propio gobierno
indio, marzo-2026) — la diferencia depende de si se cuentan pilotos. India reporta **24 MoU** de
cooperación en India Stack / DPI (otras fuentes: 23–25). Cifras de **Fayda** (Etiopía, basada en
MOSIP) de una misión del Banco Mundial de marzo-2026: **>39 M** de registros, **>9 M** de tarjetas,
**>78 M** de transacciones de autenticación — **de blog secundario, sin verificar contra el informe**.

**Un dato transfronterizo que vale anotar:** un piloto **UE–Japón** de interoperabilidad de
carteras habría demostrado emisión, presentación y verificación **cruzando fronteras**, pero el
**reconocimiento mutuo legal sigue necesitando acuerdos y reglas de responsabilidad**.

**Oportunidades, y son tres distintas porque son tres arquitecturas (P62 cubre la forma):**

- **JP/KR: sólo verificador.** No prometer cartera. El valor está en aceptar credenciales que viven
  en Apple/Google Wallet, y en **seguir la lista de dispositivos con chip homologado cuando se
  publique** — hoy no existe.
- **SG: integración de relying party**, con `singpass-myinfo-oidc-helper` (MIT) como base. Modelo
  de API, no de credencial.
- **IN: la zona de aterrizaje más grande del plano.** MOSIP + eSignet es una plataforma completa y
  permisiva-de-archivo que ya operan Estados. Y la propia plataforma está construyendo su capa de
  IA ([`mosip/mosip-ai-toolkit`](https://github.com/mosip/mosip-ai-toolkit), MIT, 0★,
  seis semanas de vida): **señal de dirección, no herramienta lista**.
- **No se ubicó** instrumento de cartera para **Australia** ni **ASEAN fuera de Singapur**.
  **Hueco declarado, no cobertura.**


#### Pase 20 (2026-12-02) — la responsabilidad por producto: **la región donde la responsabilidad depende de SI EL SOFTWARE VIAJA DENTRO DE UNA MÁQUINA**

**El hallazgo de la región, y Japón es el caso de control limpio:** en APAC la frontera de la
responsabilidad no es el sector ni el riesgo, **es el MEDIO DE SUMINISTRO.**

- **Japón — el experimento natural.** La *Product Liability Act* (1994) define producto por
  referencia a **bien mueble**, y el comentario japonés es explícito en que **el software, IA
  incluida, NO entra** en su ámbito como producto autónomo. Pero **si un defecto de software hace
  fallar un producto físico, el fabricante del producto que lo incorpora SÍ responde** bajo la Act.
  **Mismo defecto, mismo desarrollador, mismo daño: responde si el software viaja dentro de una
  máquina, no responde si viaja como software.** Fuera de eso queda el *tort* del Código Civil y
  guías de METI, sin régimen estatutario específico para daño por IA.
- **Y la frontera se está moviendo, en el único lugar donde el software ya va dentro de la máquina:**
  el **MLIT** proyecta modificar la *Road Transport Vehicle Act* para imponer **deberes de recall a
  los desarrolladores de software** de conducción autónoma de **nivel 4**. ⚠️ **Fuente única y muy
  reciente — se marca para re-chequeo, no se cita como establecido.**
- **Corea — la ley de IA más adelantada de Asia, y NO trae responsabilidad.** El **AI Basic Act
  entró en vigor el 2026-01-22**, con categoría de **«IA de alto impacto»** parecida al alto riesgo
  europeo **pero sin evaluación de conformidad previa obligatoria**. **No introdujo régimen de
  responsabilidad dedicado:** se resuelve por *tort*, contrato y la *Product Liability Act*
  existente. ⚠️ **Si esa Act alcanza al software autónomo es DISPUTADO** entre las fuentes
  consultadas y **no se pudo verificar contra el texto legal** (`law.go.kr` → **HTTP 000**).
  **Se declara como disputado, no se resuelve.**
- **China — la más prescriptiva, y por capas.** No hay estatuto único: reglas de IA generativa
  (2023) más **etiquetado obligatorio de contenido generado (septiembre de 2025)**, con registro y
  sanciones. El eje es **trazabilidad del contenido**, no responsabilidad por defecto de producto.
- **Australia — se retiró de imponer deberes.** El **National AI Plan de diciembre de 2025**
  **abandonó las barreras obligatorias** y se apoya en la ley existente, con reguladores
  sectoriales; la *SOCI Act* cruza por el lado de infraestructura crítica. El instrumento con
  dientes sigue siendo la **Australian Consumer Law** y sus garantías legales.

**La asimetría que un encargo tiene que manejar, y es la de la semana que viene:** el **2026-12-09**
la UE **abole** exactamente la frontera que Japón y Corea conservan (considerando 13:
*irrespective of the method by which the software is supplied*). **Un mismo producto construido en
Tokio o Seúl para venderse en ambos mercados queda, desde esa fecha, bajo dos reglas opuestas sobre
la misma pregunta: ¿el software suelto es un producto?** Europa dice sí; Japón, por su texto, no.

**La forma de la oportunidad:** el trabajo es **el conmutador de régimen por mercado de destino**,
no un cumplimiento único. Y el nicho real: Corea tiene **obligaciones vinculantes YA** (desde enero)
y **sin conformidad previa**, lo que significa que la evidencia se produce **ex post** — es
precisamente el expediente que este plano construye. `vex-studio` y `trustify` sirven igual; lo que
cambia es a nombre de quién se firma.

**Huecos declarados de verdad (buscados y vacíos):** ninguna pieza abierta de APAC ubicable para
expediente de defectuosidad; **cero** repos japoneses o coreanos en el substrato de este plano
—las 9 filas de `repos/foundations.md` son de NA y EMEA—. **La región escribió la regla y no
publicó la implementación**, que es la inversa exacta de lo que midió el pase 19.

#### Pase 21 (2026-12-03) — la declaración energética: **la región regula el DISEÑO, no el informe** — y Japón obliga a publicar el PUE **en el sitio web del operador**

**El mecanismo de APAC es distinto al de las otras tres y es el más fácil de malinterpretar:** acá el
Estado no pide principalmente *un informe*; pide que la instalación **cumpla un número**. El
instrumento es un **techo de PUE** como condición de diseño u operación, y el reporte es
instrumental a ese techo.

**Japón — el caso más accionable de la región, y con un deber de publicación propia.** La Ley de
Racionalización del Uso de la Energía se extendió a los centros de datos, con implementación
esperada en **abril de 2026**. El *benchmark* apunta a un **PUE promedio por operador de 1,4 al
FY2030**, y cubre a operadores con consumo **≥1.500 kl equivalente de petróleo crudo/año**. **Desde
las presentaciones del FY2026**, esas presentaciones deben incluir ítems específicos de centro de
datos: **consumo eléctrico, PUE y objetivos futuros**. Y —el rasgo que no tiene ninguna otra
región— los **operadores designados están obligados a publicar su PUE real en su propio sitio
web**. ⚠️ **Umbral para obra nueva en conflicto entre fuentes:** una dice que los centros
construidos en **FY2029 o después** deben cumplir **PUE ≤1,3**; otra dice que los que entren en
operación **desde julio de 2026** deben lograr **PUE ≤1,2** anual promedio. **No pude reconciliarlas;
leer el texto de METI antes de usar cualquiera de las dos en una propuesta.**

**China — el techo como norma de producto.** Las normas obligatorias de desempeño energético (MEPS)
son **graduadas**: según un informe vinculado a la AIE, el **grado 1** exige **PUE ≤1,3** y el
**mínimo (grado 3)** **PUE ≤1,5**.

**Singapur — incentivo, no mandato.** IMDA trabaja con la industria en refrigeración, eficiencia de
servidores y estándares de equipamiento, apuntando a instalaciones con **PUE ≤1,3**. Una fuente lista
a Singapur entre las jurisdicciones que piden **PUE ≤1,3** para obra nueva, pero **la búsqueda no
devolvió el instrumento específico**: tratarlo como **objetivo de política**, no como obligación
citable.

**Y el dato que define el piso regional, que NO es estatal:** la Asia-Pacific Data Centre Association
lanzó un **acuerdo voluntario**: los centros nuevos que operen al **≥50 % de utilización de
capacidad TI** deben alcanzar un **PUE promedio regional de 1,4 al enero de 2027**; los existentes,
**1,45 en clima tropical** y **1,35 en templado** **al 2035**. **Es un compromiso de industria, no un
mandato de gobierno**, aunque incluye un componente estructurado de interlocución con gobiernos.
→ **Lectura comercial:** en APAC el primer auditor del número no es un regulador sino **un par de la
industria y, en Japón, el público** a través del sitio del propio operador. Eso cambia el
entregable: el artefacto que se vende acá es **defendible y publicable**, no confidencial.

**Huecos declarados de verdad en esta región:**
- **Corea: no encontré requisito de eficiencia ni de reporte de PUE para centros de datos.** Dos
  búsquedas, incluida una dirigida a Japón y Corea juntos, no devolvieron nada sobre Corea.
  **Declarado como hueco de mi cobertura, no como ausencia en el derecho coreano.**
- **India y Australia: no buscados en este pase** para este plano. Hueco de cobertura.
- **Oferta de software: CERO repositorios de origen APAC** en las 36 direcciones medidas. La región
  **escribió el techo y no publicó la implementación** — inversa exacta de lo que pasa con el
  substrato de medición, que es casi todo NA/EMEA.

#### Pase 22 (2026-12-04) — reparabilidad: **dos países, dos formas de VOLUNTARIO, y una afirmación de prensa que NO se pudo verificar**

**India — hay portal e índice propuesto, pero NO hay derecho vinculante.** El Gobierno mantiene un *Right to Repair Portal* y aceptó en **may-2025** una propuesta de **Repairability Index** para mostrarse en punto de venta, comercio electrónico y mediante códigos QR. Pero en **feb-2026** el propio Gobierno declaró que **no existe una disposición específica de la Consumer Protection Act que exija esa visualización**, y un artículo académico de 2026 describe el enfoque indio como **predominantemente voluntario**. ⇒ *existe el artefacto (el índice) y no existe el deber: el inverso exacto del caso europeo, donde existe el deber y no existe el artefacto legible por máquina.*

**Australia — las fuentes se contradicen y se declara como no citable.**

| Afirmación | Fuente | Veredicto |
|---|---|---|
| Puntuación de reparabilidad **obligatoria** para teléfonos, portátiles y tabletas desde **ene-2026** | un blog | ⚠️ **NO CITAR** — contradicha por dos fuentes y no verificable en fuente oficial |
| **No** hay ley específica de derecho a reparar para electrónica de consumo | guía de consumo | Coherente con el resto |
| La recomendación de etiquetado de la Productivity Commission (2021) **sigue estancada** para electrónica; el piloto de etiquetado **no se implementó** | informe de situación | Coherente |
| Maquinaria **agrícola**: los Tesoreros estatales y territoriales acordaron el **28-nov-2025** extender el marco a ese sector | guía de consumo | **El único avance firme localizado** |

⇒ **El movimiento real en Australia está en maquinaria agrícola, no en electrónica de consumo.** Es la misma forma que el hallazgo de suministro del pase: el código y el derecho aparecen donde la pieza es un **protocolo y una máquina**, no donde es un teléfono.

**HUECOS DECLARADOS DE APAC, no ausencias probadas:** China, Japón, Corea y Singapur **no se cubrieron** en este plano; no se buscó su régimen de reparabilidad ni su capa de suministro. **La capa de suministro APAC que sí apareció es de automoción y de persona física**: `jakka351/Opium-Den-OEM` (65★, herramientas abiertas para vehículos chinos, **sin licencia**, creado 2026-10-28).

#### Añadido 2026-12-04 (pase 23) — garantía de edad: **prohibición en vigor, método NO prescrito, y el hueco de cumplimiento medido por terceros**

**APAC tiene la prohibición más contundente y, a la vez, la especificación más vaga. Esa combinación es
la oportunidad.**

**Australia — mínimo de edad para redes sociales (en vigor desde dic-2025):**
- El eSafety Commissioner ha identificado formalmente **diez servicios** como restringidos por edad:
  Facebook, Instagram, Snapchat, Threads, TikTok, X, YouTube, Kick, Reddit y Twitch.
- Sanciones **hasta 49,5 M AUD**, determinadas por los tribunales.
- **Sin penalidad para el menor ni para sus padres**: el deber es **íntegramente de la plataforma**.
- **LA LEY NO PRESCRIBE MÉTODO.** La guía oficial recomienda un **enfoque por capas** y establece que
  **ningún australiano puede ser obligado a usar documento de identidad estatal** para probar su edad
  en línea.
- **★ EL HUECO, MEDIDO POR UN TERCERO Y ES EL DATO MÁS ÚTIL DE LA REGIÓN:** una prueba reportada por
  Reuters abrió **50 cuentas** declarando 16 años tras la entrada en vigor y **ninguna** fue requerida
  de prueba de edad — **con una sola excepción, Kick**, que impidió crear la cuenta sin prueba.

**Resto de la región (fuentes secundarias, y se marca lo que no está confirmado):** Indonesia habría
prohibido las redes sociales a menores de 16 el **2026-03-28** ⚠️ **(FUENTE ÚNICA, NO VERIFICADO)**;
Malasia exigiría a las plataformas vetar a los menores de 16 con **verificación por eKYC**; Singapur
aparece citada con deberes de garantía de edad en transición. **Los métodos exigidos DIFIEREN entre
estos mercados**, lo que es precisamente lo que encarece un despliegue regional.

> **LECTURA COMERCIAL: cuando la norma PROHÍBE con multa alta pero NO PRESCRIBE MÉTODO, el riesgo del
> cliente no es elegir mal el método — es no poder DEMOSTRAR que el que eligió funciona. Y con el
> método libre, la carga probatoria recae entera en la plataforma.** El entregable es el mismo
> expediente de eficacia de EMEA (P77) con otra carátula, lo que hace de APAC + EMEA **el mayor reuso
> transregional del plano**. El prohibir sin prescribir también significa que **el enfoque por capas es
> contractualizable**: se vende la cascada de métodos, no un proveedor.

⚠️ **Y el límite australiano que hay que respetar en el diseño: la prohibición de obligar al documento
estatal descarta la vía más fácil y empuja justamente hacia la estimación facial de edad y la
comprobación bancaria** — es decir, hacia el único tier con capa abierta permisiva.

#### Añadido 2026-12-05 (pase 24) — decisión de empleo automatizada: **la región donde el deber de empleo es un COROLARIO de la ley de IA y no una ley laboral, y donde no pude cerrar el hueco de idioma**

**La diferencia estructural con las otras tres regiones, y ordena todo lo demás: en APAC este plano
no se regula desde el derecho del trabajo, se regula desde el derecho de la IA.** Eso cambia quién es
el obligado (el **proveedor o desplegador del sistema**, no el empleador como tal) y cambia el
artefacto (**evaluación de riesgo y documentación**, no publicación de un cociente).

| Jurisdicción | Instrumento | Estado | Lo que toca a este plano |
|---|---|---|---|
| **Corea del Sur** | **AI Basic Act** (Ley n.º 20676, promulgada **2025-01-21**) | **En vigor 2026-01-22** | Aplicación **extraterritorial** cuando el sistema afecta a usuarios coreanos; transparencia, evaluación de riesgo, **supervisión humana** y documentación para sistemas de **alto impacto**. ⚠️ **Que el empleo caiga en «alto impacto» es PLAUSIBLE y NINGUNA de mis fuentes lo dice explícitamente. No lo afirmo** |
| **China** | **Disposiciones sobre recomendación algorítmica** | **En vigor 2022-03-01** | **Registro obligatorio** de algoritmos, etiquetado de contenido, sanciones citadas hasta **50 M CNY**. Una fuente cita **más de 550 servicios de IA generativa registrados a mediados de 2026** |
| **Japón** | **AI Promotion Act** | Vigente | **Ley marco SIN sanciones**: coopera y se apoya en la legislación existente. ⚠️ **Las fuentes discrepan incluso en el NOMBRE de la ley** |
| **Hong Kong** | — | — | Aparece **nombrada** en el *Global Index on Responsible AI 2026* entre las jurisdicciones que abordan discriminación por IA en empleo |

##### El único dato cuantificado de la región, y es de un índice, no de un regulador

El **Global Index on Responsible AI: 2026 Report** registra que **35 países** abordan la
discriminación mediada por IA en **contratación, promoción, despido o gestión algorítmica**, y que
**34** incluyen requisitos de transparencia para la gestión habilitada por IA. El mismo informe
describe que los sistemas de gestión algorítmica se usan de forma creciente para **asignar tareas,
monitorizar desempeño, fijar pago, evaluar y disciplinar o despedir**. ★ **Es el único recuento
global del plano que encontré, y es el dato más útil de esta sección: 35 jurisdicciones con algo
escrito, contra 4 repos de mapeo al deber en todo el open source del mundo.**
⚠️ **El informe NO nombra a China continental, Corea ni Japón en esa lista de 35 según lo que pude
leer; nombra a Hong Kong. No completo la lista por inferencia.**

##### 🔴 EL HUECO DE ESTA REGIÓN, DECLARADO Y NO DISIMULADO

**NO CORRÍ NINGUNA CONSULTA EN CHINO, JAPONÉS, COREANO NI ÁRABE.** Es **exactamente** el hueco que
healthcare 22 encontró decisivo en APAC y que travel 40 volvió a declarar abierto. **En este plano
pesa más que en otros**, porque China tiene un **registro administrativo de algoritmos** — es decir,
**un acto enumerable, con expedientes, del tipo que en otras regiones produjo el mejor dato del
pase** (las 112 instituciones designadas de Corea en travel 40; los 18 procedimientos de infracción
de EMEA en el pase 22). **Si existe el recuento de cuántos sistemas de gestión de personal están
registrados en China, está en chino y no lo busqué.** No es ausencia de dato: **es ausencia de
búsqueda, y la diferencia importa.**

**Suministro abierto de la región:** la única fila medida que toca el plano desde APAC es indirecta
— `aiadiguru2025/sf-mcp` (**MIT**, 1.070 B `6a9c07b53976`, **18★**, 43 herramientas MCP sobre SAP
SuccessFactors), que es **el puente agente↔HRIS más estrellado del plano** y está construido contra
el HRIS **propietario**. No encontré ningún artefacto abierto ligado a un régimen nacional de APAC,
**al contrario del pase anterior de travel, donde `Taiwan-Health-MCP` acoplaba un agente a un perfil
nacional.** **Y con el hueco de idioma abierto, no afirmo que no exista.**

**Oportunidad:**
1. **El expediente de alto impacto para Corea**, que es la única fecha dura de la región
   (**2026-01-22**) y **extraterritorial**: alcanza a un cliente de Globant que opere desde fuera
   sobre usuarios coreanos. **Primera hora facturable: determinar si el empleo califica como alto
   impacto — ninguna fuente que leí lo dice.**
2. **La Receta 31 (trazabilidad) se vende aquí como DOCUMENTACIÓN, no como publicación**, porque el
   artefacto que piden Corea y China es expediente y registro, no un número público. **Mismo
   registro de eventos, otro entregable.**
3. ⚠️ **No vender «cumplimiento APAC» como un paquete.** Japón no tiene sanciones, China tiene
   registro previo y Corea tiene evaluación de riesgo: **tres obligaciones con tres formas
   distintas.** Agruparlas es el error que la región castiga.


#### Añadido 2026-12-05 (pase 25) — APAC · procedencia del contenido: **la región que lleva 15 MESES con el mandato es la única con capa del deber, y un artefacto único global es ilegal o inútil en Corea**

★★★ **El hallazgo que explica el plano entero (Tendencia 90): China tiene software del lado del deber y
Europa no, y la variable que los separa es el TIEMPO.**

**China — el régimen más antiguo y el único con ENFORCEMENT documentado:**
- **Medidas de etiquetado del contenido sintético generado por IA**, emitidas por la **CAC** y tres
  ministerios más, **en vigor desde el 2025-09-01**, junto al **estándar OBLIGATORIO GB 45438-2025**.
  **Quince meses.**
- **DOS etiquetas sobre el mismo contenido: explícita** (visible) **e implícita** (en metadatos del
  fichero). **Y las plataformas deben VERIFICAR los metadatos en la subida** y etiquetar lo que sea o
  pueda ser generado por IA. ⇒ **Eso crea un obligado CON PRODUCTO, y es la razón por la que aquí hay código.**
- **Las medidas no fijan multas**; el enforcement corre por la Ley de Ciberseguridad.
- **Enforcement real, con casos:** en **abril de 2026** la CAC ordenó actuar contra **Jianying, Maoxiang
  y el sitio de Jimeng AI** por etiquetado deficiente (citación de representantes, órdenes de
  rectificación, advertencias); el **2026-09-15** publicó casos en que **un mini-programa de IA
  generativa fue retirado** por faltar **ambas** etiquetas.
  ⚠️ Una fuente da como fecha de vigencia el 2026-09-01: **es un error**, el resto concuerda en 2025.

**🀄 Y el suministro, que ninguna consulta en inglés encontró (Tendencia 91):**
[`savantcat/savantcat-ai-compliance-mcp`](https://github.com/savantcat/savantcat-ai-compliance-mcp)
(MIT, 0★) **es el ÚNICO agente del plano en todo el mundo que mapea el deber a nivel de ARTÍCULO**;
🔴 **y el que PARECÍA el hallazgo del plano NO EXISTE COMO CÓDIGO: `guoy0701/health-content-flow`
(creado 2026-12-04) anuncia en su descripción implementar GB 45438-2025 con etiqueta explícita e
implícita, y es un REPOSITORIO VACÍO —cero refs— cuya descripción es todo su contenido. Se descartó
antes de publicar. ⇒ NINGÚN repo con código implementa el estándar chino obligatorio, y eso es MÁS
interesante que lo contrario**; [`JavaerGe/lmmAI4j-web`](https://github.com/JavaerGe/lmmAI4j-web)
(Apache-2.0) para la pila Java; [`MRtpHoZ/bili-ai-filter`](https://github.com/MRtpHoZ/bili-ai-filter)
(MIT) **lee la etiqueta oficial «含AI生成内容» de Bilibili** — prueba de que **la etiqueta ya existe en el
producto y hay ecosistema que la consume.**

🔴 **COREA INVIERTE EL REQUISITO Y CONVIERTE UN PLAYBOOK GLOBAL EN PASIVO — PATRÓN DE FLOTA POR TERCERA
VEZ** (1.ª: híbridos PQC y Australia, pase 15; 2.ª: RMSV chino vs. CRA, pase 17):
- **AI Framework Act (AI Basic Act) en vigor desde el 2026-01-22**, aplicable a la IA que **afecte a
  usuarios o al mercado coreanos**; deber de etiquetar la salida generativa; **tope de multa KRW 30 M**.
- **La marca puede ser legible por máquina** (marca de agua o metadatos) **si se avisa al usuario de
  que la lleva**.
- 🔴 **Pero el deepfake con posible «efecto social adverso» debe etiquetarse de forma CLARAMENTE
  RECONOCIBLE, ponderando factores como la EDAD del usuario; y hay EXCEPCIÓN para obra artística
  cuando la etiqueta dañaría la experiencia estética.**
- ⇒ **Un artefacto único, uniforme y siempre visible —el que California y Europa premian— es a la vez
  INSUFICIENTE en Corea (no pondera la edad) y EXCESIVO (no contempla la excepción artística).**
  **La etiqueta se parametriza por jurisdicción desde el día uno.**
- **Enforcement suavizado:** el ministerio declaró obligaciones y sanciones minimizadas y **al menos un
  año de gracia**. ⚠️ **Una enmienda de la diputada Hwang Jeong-a propone diferir tres años el
  etiquetado generativo: NO CONFIRMADA como aprobada.**
- **Cumplimiento ya visible en producto:** la plantilla *Kanana* de KakaoTalk estampa marca de agua y
  logo en el vídeo generado.

🔴 **HUECO DECLARADO EXPLÍCITAMENTE, PORQUE EL SILENCIO SE CONFUNDE CON COBERTURA: Japón, Singapur,
India y Taiwán NO SE MIDIERON en este plano.** Se corrió inglés y **chino con control negativo limpio**;
**no se corrió japonés ni coreano.** **Es hueco de MEDICIÓN, no ausencia medida**, y pesa porque esta KB
registra a Japón con doctrina de divulgación exportada (pase 17) y a Corea con ley vinculante y marco
propio. **Trabajo nombrado: 生成AI 表示 en japonés y 생성형 AI 표시 en coreano.**

**Oportunidad:**
1. **La etiqueta doble de GB 45438-2025 para una marca occidental que publica en China** — Receta 36.
   **El obligado tiene 15 meses de jurisprudencia administrativa y hay casos publicados: se puede
   cotizar contra hechos, no contra un texto.**
2. **El parametrizador de etiqueta por jurisdicción**, que es el único entregable que sobrevive a las
   tres regiones a la vez **y cuya necesidad se demuestra con Corea en una frase.**
3. **La verificación en la subida** que China exige de la plataforma: `c2pa-check` + `provcheck` como
   compuerta de ingreso, que **ninguna plataforma abierta trae** (ver `verticals/solutions.md`).


#### Añadido 2026-12-06 (pase 26) — APAC · patrón oscuro: **LA REGIÓN VA PRIMERA Y NO POR POCO — 19 categorías prohibidas vigentes contra 0 del resto del mundo, multas cobradas, autoauditoría obligatoria y UN HACKATHON ESTATAL DE 40.000 ESTUDIANTES**

🔴 **Es la primera vez que esta KB mide a APAC como líder regulatorio INDISCUTIBLE de un plano, con el
suministro para probarlo.** No es una región «emergente» aquí: es la única que tiene enum vigente,
sanción cobrada y vocabulario dentro del código.

**India — el régimen más completo del mundo en este plano.** Las **Guidelines for Prevention and
Regulation of Dark Patterns, 2023** de la **CCPA** (Central Consumer Protection Authority) enumeran
**13 categorías prohibidas**: *false urgency, basket sneaking, confirm shaming, forced action,
subscription trap, interface interference, bait and switch, drip pricing, disguised advertisement,
nagging, trick question, SaaS billing, rogue malware*. Encima:

- **Consumer Protection (E-Commerce) (Amendment) Rules, 2026, notificadas el 2026-09-09:**
  **autoauditoría anual obligatoria** y **certificado mostrado de forma destacada** declarando la
  plataforma libre de patrones oscuros.
- **Enforcement real:** **997 avisos** a plataformas, **14,4 millones de INR** devueltos a
  consumidores; multas a **PhysicsWallah (5 lakh)** y **McAfee (1 lakh)** en **junio de 2026**; avisos
  a **15** plataformas mayores (Amazon, Flipkart, Blinkit, Swiggy, MakeMyTrip, BigBasket, Tata 1mg)
  **tras detectar uso continuado pese a sus declaraciones de autoauditoría**.
- **Regulación sectorial encima:** el **Common Advertisement Code de SEBI** prohíbe a las entidades
  reguladas usar los patrones de la lista de la CCPA. La **DPDP Act** llega a implementación plena en
  **2027**.
- 🔴 **El dato de cumplimiento, y es demoledor: 94% de 354 plataformas en 45 sectores siguen usando al
  menos un patrón oscuro.** Hay enum, hay multa, hay certificado — **y la conformidad real es del 6%.**

***!!!* **Y LA CAUSA DEL SUMINISTRO, QUE ES EL HALLAZGO EXPORTABLE DEL PASE: el Departamento de Asuntos
del Consumidor lanzó el «Dark Patterns Buster Hackathon» el 2023-10-26 con el IIT (BHU) —más de
40.000 estudiantes de 150 universidades, premios de hasta 10 lakh, final el 2024-02-17— y los modelos
de cada equipo se construyeron para detectar exactamente esas 13 categorías. En 2025 el Gobierno
exhibió herramientas salidas de ahí (app Jagriti, Jago Grahak Jago, panel Jagriti) y la CCPA emitió el
aviso de autoauditoría.** ⇒ **Por eso `CCPA` aparece en 34 de los 466 ficheros que cloné y el
vocabulario indio está DENTRO del código.** !!!***

**Corea del Sur — el segundo enum del mundo, y el contraste que demuestra la tesis.** La **Act on
Consumer Protection in Electronic Commerce** prohíbe **seis tipos** de patrón oscuro **desde el
2025-02-14** (con **seis meses de gracia** para *drip pricing*): precio a cuentagotas, opciones de
pago premarcadas, falsas jerarquías, obstrucción de la cancelación e interferencia repetida; el **art.
13(6)** exige consentimiento antes de subir la cuota o convertir un servicio gratuito en pago. El
decreto de ejecución prevé **suspensión de actividad** y multas administrativas, y la **KFTC** ha
pasado a enforcement pleno. ⚠️ **CONFLICTO DE FUENTES REGISTRADO Y NO PROMEDIADO: una casa dice que la
reforma de 2026 se promulgó el 2026-01-20 con entrada en vigor el 2027-01-21; otra, que el decreto
revisado entró en vigor el 2026-07-21. Pueden ser instrumentos distintos. NO CITAR NINGUNA DE LAS DOS
desde esta KB sin ver el anuncio de la KFTC.**

⇒ ***!!!* **LA INVERSIÓN QUE HAY QUE LEER DOS VECES: Corea castiga MÁS DURO que India (suspensión de
actividad contra multa de 5 lakh) y tiene CERO código — `KFTC` 0 ficheros, `E-Commerce Act` 0 — pese a
que el COREANO ES EL IDIOMA CON MÁS REPOS DEL PLANO (17, por delante del japonés 10, el chino 6 y el
árabe 1, con controles negativos limpios). Hay ley, hay desarrolladores, y no hay encuentro entre las
dos. India puso la ley delante de 40.000 desarrolladores y por eso tiene el vocabulario.** !!!***

⚠️ **No medido en este plano: Japón (`ダークパターン 景品表示法` → 0), China, Singapur, Australia e
Indonesia.** El japonés y el chino **sí** se consultaron y dan 10 y 6 repos, **ninguno atribuido a una
norma nacional.**

#### Añadido 2026-12-06 (pase 27) — APAC · interoperabilidad de mensajería: **la región tiene un deber de interoperabilidad VERTICAL, no horizontal — y PEDIR interoperabilidad se ha convertido en un riesgo antimonopolio para quien la pide**

**El deber, y la distinción es facturable.** Japón: la **Ley de Promoción de la Competencia relativa a
Software Específico Usado en Teléfonos Inteligentes (MSCA)** entró en vigor el **2025-12-18**, con
**Apple y Google designadas**. Incluye un deber de interoperabilidad, **y según el análisis
consultado su art. 7(ii) se asemeja al art. 6(7) del DMA** — es decir, **interoperabilidad VERTICAL**:
dar a terceros acceso a funciones del sistema operativo y del dispositivo para que sus apps igualen
el rendimiento de las del propio proveedor.

🔴 **ESO NO ES ESTE PLANO, Y LA DIFERENCIA DECIDE UN PROYECTO: EMEA obliga a un servicio a aceptar
mensajes de un competidor (HORIZONTAL, art. 7 DMA); APAC obliga a una plataforma a abrir el
dispositivo a las apps (VERTICAL, art. 6(7) DMA / art. 7(ii) MSCA). Un encargo que importe la
arquitectura de cumplimiento europea a Japón resuelve el problema equivocado.**

***!!!* **Y EL HALLAZGO REGIONAL, QUE EXPLICA LA PREFERENCIA GLOBAL POR LA INGENIERÍA INVERSA: el
**2026-08-21** la JFTC anunció que examinaría si Apple o Google **usaron indebidamente información
comercialmente sensible que los rivales les presentaron AL SOLICITAR INTEROPERABILIDAD**, para
obtener ventaja competitiva.** ⇒ **El canal legal de solicitud tiene un coste que nadie había
cuantificado en esta KB: solicitar interoperabilidad entrega tu hoja de ruta al *gatekeeper*. Si a
eso se le suma el NDA de EMEA (tendencia 105), el canal legal cobra DOS peajes —confidencialidad y
revelación— y el canal de ingeniería inversa no cobra ninguno.** !!!***

**El cumplimiento, medido por el regulador.** La JFTC publicó los **segundos informes de
cumplimiento** de Apple y Google el **2026-07-27**, cubriendo el periodo hasta el **2026-03-31**, con
tiendas alternativas, portabilidad de datos e interoperabilidad. ⚠️ **Y la crítica recogida: las
comisiones por redirección a pagos externos son lo bastante altas como para borrar en buena parte el
ahorro prometido. «Informe publicado» no es «deber cumplido».**

**El suministro.** El tier de protocolo de este plano tiene presencia APAC clara (`cisco/mlspp`,
BSD-2-Clause; `LukaJCB/ts-mls`, MIT) pero **no atribuible a una norma nacional**.

🔴 **EL HUECO DE ESTA REGIÓN, DECLARADO Y NO DISIMULADO:** **no se midió Corea del Sur, ni China, ni
India, ni Singapur, ni Australia** en cuanto a interoperabilidad de mensajería. La búsqueda regional
devolvió regulación de **IA**, no de mensajería, para esas jurisdicciones. **China es el caso más
caro de no haber medido**, porque es donde existe el precedente de una orden de interconexión entre
plataformas. **Declarado como hueco de COBERTURA, no como ausencia de deber.**


#### Añadido 2026-12-06 (pase 28) — APAC · deber de supresión del corredor de datos: **la región movió sus leyes marco en 2026 y NINGUNA creó el canal — y el suministro abierto es una ISSUE, no un repo**

**Lo que se movió, con fecha.** **Corea del Sur:** la **PIPA reformada entró en vigor el 2026-09-11** (Act. n.º 21445, promulgada el 2026-03-10), con derechos de acceso, corrección y supresión sujetos a condiciones legales, y la información crediticia regida por su propia ley sectorial. ⚠️ **El techo sancionador está en CONFLICTO entre fuentes: una lo sube del 3 % de los ingresos vinculados a la infracción al 10 % de los ingresos globales totales, y una tabla de cumplimiento más antigua sigue diciendo 3 %. No se promedia: se registra.** **Japón:** la reforma de 2020 de la **APPI** ya dio supresión condicionada y portabilidad; el proyecto de reforma de 2026 —multas administrativas, datos de menores y uso de datos personales para entrenar IA— **fue aprobado por el Gabinete y NO está en vigor**. **China:** la **PIPL** no fija plazo: exige respuesta **«oportuna»**, lo que la hace inauditable como reloj.

🔴 **EL HALLAZGO NEGATIVO DE LA REGIÓN, Y ES EL QUE IMPORTA: no existe en APAC ningún equivalente de DROP.** Hay derecho de supresión en las tres jurisdicciones grandes y **no hay plataforma central ni registro de corredores en ninguna**. ⇒ **La región tiene el derecho y no tiene el canal, igual que EMEA, pero sin el estudio de mercado del regulador que EMEA sí produjo.**

**El suministro abierto, y es la medición más incómoda del pase.** En los repos clonados, APAC **no aparece en la distribución de TLD**: `.jp`, `.kr` y demás no figuran entre los dominantes de ninguno de los tres runners medidos. ⚠️ **Lo único que encontré es una *issue* del repo de 4.752★ que propone «Asia-Pacific data brokers: 28 entries for Japan, South Korea, Singapore, Hong Kong, Taiwan and New Zealand»** — es decir, **la cobertura APAC del plano existe como PETICIÓN, no como código**. ***!!! **Y se dice con su límite: NO pude verificarla de primera mano, porque `gh api repos/{owner}/{repo}` está fuera del alcance de esta sesión (error de permiso, no 404). Queda como resultado de búsqueda.** !!!***

🔴 **EL HUECO DE ESTA REGIÓN, DECLARADO Y NO DISIMULADO:** **no se midió India, ni Singapur, ni Australia, ni Taiwán, ni Hong Kong, ni Nueva Zelanda** en cuanto a deber de supresión aplicado a corredores. La consulta regional devolvió **transferencias transfronterizas y gobernanza de IA**, no supresión. **India es el caso más caro de no haber medido**, porque su DPDP Act entra en implementación plena y porque —como ya registró el pase 26— **la sigla `CCPA` en esta KB es india**, de modo que el riesgo de confundir jurisdicciones en esta región es mayor que en ninguna otra. **Declarado como hueco de COBERTURA, no como ausencia de deber.**
#### Añadido 2026-12-07 (pase 29) — APAC · cadena de actores del CRA: **la región produjo el ÚNICO artefacto del plano fuera de Europa, es coreano, y es NO COMERCIAL — el suministro existe y no se puede usar**

★★★ **EL HALLAZGO DE LA REGIÓN, Y ES UNA FORMA QUE ESTA KB NO HABÍA MEDIDO: NO ES UN HUECO, ES UN ACTIVO CERRADO POR LICENCIA.** [`k-ossc/cra-guide`](https://github.com/k-ossc/cra-guide) (6★, empujado **2026-11-28**) es la *«EU 사이버 복원력법(CRA) 실무 가이드 / EU Cyber Resilience Act (CRA): A Practitioner's Guide»*, publicada por la **Korea Open Source Security Community** (autor 최윤성 / Yunseong Choi). **Es el único artefacto del plano del actor producido fuera de Europa.** ⛔ **Y su licencia, leída COMPLETA (834 B, `7cbe7af8b6a2`, la API decía `NOASSERTION`), es CC BY-NC 4.0: NO COMERCIAL**, con invitación expresa a contactar al autor o a la comunidad para *«otros usos comerciales»*.

⇒ 🔴 **Para Globant eso significa: existe exactamente la guía que haría falta para un engagement coreano, y NO se puede incorporar a un entregable de pago. La vía no es técnica, es un correo: la propia licencia nombra a quién pedirle permiso.** **Es la acción regional más barata y concreta de este pase.**

**Por qué APAC está en este plano aunque ningún país de la región tenga un CRA:** el CRA **sigue al mercado, no al domicilio**. Los fabricantes de hardware y firmware de la región que exportan a la UE **son fabricantes del CRA**. Que el único intérprete abierto del régimen fuera de Europa sea **coreano** y no europeo es coherente con eso: **lo escribió quien EXPORTA, no quien regula.**

**El contexto regulatorio propio de la región es divergente y no converge hacia el CRA** (fuentes secundarias): Latham & Watkins (alerta de septiembre de 2026) clasifica los regímenes en **marcos vinculantes basados en riesgo (Corea del Sur, Vietnam)**, **reglas específicas (China)** y una tercera categoría de **toque ligero**; **Corea del Sur introdujo en enero de 2026 el primer estatuto de IA integral y jurídicamente vinculante de la región**; China es el marco más restrictivo, con etiquetado de contenido y transparencia algorítmica en el centro; **Singapur (FEAT) y Japón** se apoyan en marcos voluntarios y principios. ⇒ **Todo eso es regulación de IA, NO de seguridad de producto: no hay en APAC una cadena de actores con marcado.**

**Adopción (secundaria, y favorable):** Forrester sitúa a **Singapur, Australia, Nueva Zelanda y Corea del Sur por delante de la mayoría de países de Norteamérica y Europa** en adopción empresarial de IA. ⚠️ **Pero la soberanía del dato es fricción recurrente: las reglas de almacenamiento local chocan con sistemas que asumen flujo transfronterizo libre.**

⚠️ **HUECOS DECLARADOS DE LA REGIÓN, por si alguien los confunde con cobertura:** no se midió artefacto abierto del plano del actor en **Japón, China, India, Singapur, Australia, Taiwán, Hong Kong ni Nueva Zelanda**. **Es resultado de no haber buscado por país, no ausencia probada.** El único medido es el coreano.

#### Añadido 2026-12-08 (pase 30) — APAC · requisitos esenciales del contrato inteligente: **neutralidad tecnológica en las tres grandes, y en China una prohibición de cripto que bloquea de hecho el contrato inteligente en cadena pública**

**Ninguna de las tres grandes jurisdicciones impone requisitos esenciales ni declaración de conformidad.** La vía es la **exigibilidad por neutralidad tecnológica**.

- **Singapur** — régimen **tecnológicamente neutro**: la exigibilidad de un contrato inteligente se ancla en las reglas de registros electrónicos de la **Electronic Transactions Act**, y 🔴 **los tribunales NO se han pronunciado de forma directa sobre contratos inteligentes** (guía Chambers 2026, Drew & Napier). Los servicios de *payment token* van por la **Payment Services Act**. ⚠️ **Y el dato que importa para este plano: su régimen de protección de datos NO es equivalente al RGPD**, lo que complica los contratos inteligentes que toquen datos personales. El *sandbox* de la MAS se cita como modelo replicado en la región.
- **China** — vía **Código Civil** (las reglas de contrato pueden gobernar un contrato inteligente cuando las partes quieren vincularse) **más** la prohibición de cripto. ⇒ ***!!! **LA CONSECUENCIA TÉCNICA, Y ES ESPECÍFICA Y DURA: LA PROHIBICIÓN LIMITA FUERTEMENTE LOS CONTRATOS INTELIGENTES EN CADENA PÚBLICA PORQUE LAS COMISIONES DE EJECUCIÓN SE PAGAN EN CRIPTO. No es una restricción jurídica sobre el contrato: es una restricción sobre el COMBUSTIBLE que lo ejecuta.*** !!!*** Un aviso del PBOC con efecto en **febrero de 2026** mantiene prohibidos el intercambio y la minería.
- **Japón** — reforma aprobada por la Dieta en **julio de 2026** que traslada la regulación del cripto a la **FIEA**, tratándolo como producto financiero distinto de los valores; las *stablecoins* siguen bajo la Payment Services Act. ⚠️ **Una fuente afirma que Japón reconoce los contratos inteligentes como vinculantes «bajo ciertas condiciones» y NO cita estatuto: no se adopta.**
- **Marco regional de IA**, por si el encargo lo cruza: la **AI Framework Act** coreana y la ley vietnamita (que alcanza a empresas extranjeras) son marcos vinculantes basados en riesgo; China va por reglas específicas; Japón prioriza estrategia antes que legislación.

🔴 **HUECO DECLARADO Y ES GRANDE: ninguna fuente abordó las reglas de COMPARTICIÓN DE DATOS aplicadas a contratos inteligentes en estas tres jurisdicciones.** Es el equivalente exacto del art. 36 y **no se midió si existe**: es **medición no realizada, NO ausencia**. ⚠️ Y la calidad de fuente de esta región en este plano es la peor de las cuatro: **blogs comparativos y sitios de agregación**; descarté estadísticas de un sitio (`coinlaw.io`) por no fiables. **India, Corea, Australia e Indonesia no medidos en este plano.**


#### Añadido 2026-12-08 (pase 31) — APAC · plano del resumen del contenido de entrenamiento: **la región tiene la OFERTA del plano y no tiene el DEBER — y donde sí hay deber, es de TENENCIA, no de PUBLICACIÓN**

**La asimetría, que es el hallazgo regional:**

| Jurisdicción | Deber sobre datos de entrenamiento | Forma del deber |
|---|---|---|
| **China** | Reglas **en proyecto**: el proveedor debe **poseer prueba del origen y la legalidad** de los datos de origen | 🔴 **TENENCIA, no publicación** — no genera documento público |
| **Corea del Sur** | **AI Basic Act, en vigor enero de 2026**: obligaciones para sistemas de **alto impacto**, con gestión de riesgo y divulgación | Divulgación, pero **por categoría de riesgo**, no por modelo GPAI |
| **Japón** | **Voluntario**, con principios centrados en la persona | ⚠️ Un grupo de industria sostiene que la divulgación detallada **expondría secretos comerciales**; y un ministerio propuso un régimen de **licencia obligatoria con regalías** sobre el entrenamiento |
| **Singapur** | Explora **formatos estandarizados de divulgación, tipo *model card*** | 🟢 **La vía más cercana a la plantilla europea en la región** |
| **Australia** | Descartó la **excepción de minería de textos y datos** | Afecta a la legalidad del corpus, no al formulario |
| **India** | **Sin deber de divulgación de datos de entrenamiento medido**; sólo la **DPDP Act** (datos personales) | — |

🥇🥇 **Y LA OFERTA ABIERTA DEL PLANO FUERA DE EUROPA Y EEUU ES UNA, Y ES INDIA.** [`agentanywhere/shuddhi`](https://github.com/agentanywhere/shuddhi) (**Apache-2.0**, 11.358 B · `3b83ef96387f`, 2★, empujado 2026-11-09), de **ShepHertz Technologies**: *gating* por procedencia, dedup MinHash/LSH, redacción de PII, cribado de contaminación, `BUILD-MANIFEST.json` con sha256 por *shard* — **y redacta el resumen del art. 53(1)(d)**. CPU, sin red, sin cuenta. **Probado a escala en 15 lenguas índicas.** ⇒ ***!!! **LA PIEZA DIFÍCIL DEL PLANO —LA PROCEDENCIA AGUAS ARRIBA— LA PUBLICA UN PROVEEDOR DE UN PAÍS QUE NO TIENE EL DEBER, PARA CUMPLIR UNA LEY QUE NO ES LA SUYA.*** !!!*** 🔵 **Tercera vez en esta KB que la OFERTA y el DEBER viven en regiones distintas, y la primera en que el oferente es indio.**

🔴 **EL CERO REGIONAL MÁS CITABLE, Y VIENE DE LA AUDITORÍA EUROPEA:** de los 39 resúmenes publicados bajo el art. 53(1)(d), **sólo UNO es de un proveedor chino (MiniMax)** — mientras la auditoría nombra expresamente a **Moonshot (Kimi K3), DeepSeek, Alibaba, Baidu, Tencent, Xiaomi y Huawei** como lanzadores recientes de modelos comparables a los estadounidenses, **varios de pesos abiertos**. ⇒ **Si un modelo chino de pesos abiertos se pone en el mercado de la UE, el deber le alcanza y la oferta local no existe. Ésa es la oportunidad concreta de la región, y no requiere que China legisle.**

⚠️ **Hueco declarado:** **no medí** si Corea, Japón o Singapur han publicado plantilla o formato propio, ni el censo de repos de divulgación en chino, coreano o japonés. **No medido, no ausencia.**


#### Añadido 2026-12-09 (pase 32) — APAC · límite del dato personal: **la única región donde la pseudonimización es una LLAVE y no una defensa — y la única con la taxonomía en el propio estatuto**

**El hecho que ordena la región.** Aquí las categorías **están definidas en la ley**, con
obligaciones nombradas por categoría, en vez de deducirse de un considerando y una sentencia:

| Jurisdicción | Categorías estatutarias | Efecto operativo |
|---|---|---|
| **Corea del Sur (PIPA)** | Información **pseudonimizada** como régimen propio | 🟢 **Permite tratarla SIN consentimiento** para estadística, investigación científica y archivo de interés público. **La PIPC publicó guías revisadas el 2026-03-31** |
| **Japón (APPI)** | **Dos** categorías separadas: *anonymously processed information* y *pseudonymously processed information* | La **pseudonimizada sigue sujeta** a la APPI; la anonimizada exige **publicar las categorías** compartidas con terceros. **El Gabinete aprobó un proyecto de reforma el 2026-04-07** |

⇒ ***!!! **LA INVERSIÓN DE LA REGIÓN, Y ES LA ÚNICA DEL PLANO DONDE EL DEBER ABRE MERCADO: EN EMEA Y EN NORTH AMERICA LA PSEUDONIMIZACIÓN ES UNA **DEFENSA** —REDUCE RIESGO Y OBLIGACIONES—. EN COREA ES LA **CONDICIÓN LEGAL QUE PERMITE USAR EL DATO PARA ENTRENAR SIN PEDIR CONSENTIMIENTO**. ⇒ **EL MISMO PIPELINE SE VENDE COMO CONTROL DE RIESGO EN DOS REGIONES Y COMO HABILITADOR DE PRODUCTO DE IA EN LA TERCERA. Y EL REQUISITO TÉCNICO CAMBIA CON ÉL: UNA LLAVE TIENE QUE PODER VOLVER A ABRIRSE BAJO CONTROL, ASÍ QUE LA REVERSIBILIDAD AUDITADA PASA DE SER UN RIESGO A SER UN REQUISITO.*** !!!

**Oportunidad (`Receta 62`), y el tier local ya existe y es permisivo:**
`danyuchn/pii-guard` (**MIT**, 263★) hace de-identificación **reversible** de chino tradicional
precisamente para poder mandar documentos de negocio a un LLM; `drpwchen/chart-scrub` (**MIT**, 7★)
hace de-identificación **basada en reglas** para chino tradicional de Taiwán —y las reglas son
auditables ante una autoridad, los modelos no—. Encima, `arx-deidentifier/arx` (**Apache-2.0**)
aporta la prueba cuantitativa revisable.

🟢 **Y una ventaja de corpus que no tiene EMEA:** el estado `lexifina` espeja **la legislación Y la
jurisprudencia** de ambos países (`south-korea-law` + `south-korea-law-caselaw`, `japan-law` +
`japan-law-caselaw`), mientras **el TJUE no está entre los 409 repos `*-caselaw`**. **Para un
encargo APAC la capa jurisprudencial es, en principio, legible; para uno EMEA no.**

🔵 **Contexto de adopción:** Forrester sitúa a **Singapur, Australia, Nueva Zelanda y Corea del Sur
por delante de la mayoría de países de Norteamérica y Europa** en adopción empresarial, y el **68 %**
de las organizaciones de Asia-Pacífico adopta o planea **IA soberana**, por residencia del dato
(39 %), transparencia de gobernanza (38 %) y flexibilidad multicloud (37 %). ⚠️ IDC añade que **sólo
el 37 % de los despliegues de IA en producción de 2025 alcanzó sus objetivos de KPI**.

⚠️ **NO MEDIDO:** **ningún texto primario de PIPA ni de APPI**, ni el contenido de los repos
`south-korea-law` / `japan-law` (sólo su existencia y metadatos); si la reforma japonesa fue
**promulgada** tras la aprobación del Gabinete; el régimen de **China (PIPL)**, **India (DPDP Act)**,
**Singapur (PDPA)** y **Australia** en esta pregunta concreta; y el censo de repos de
de-identificación en **coreano y japonés** —sí encontré el tier en **chino tradicional**, no el resto.

#### Añadido 2026-12-10 (pase 33) — APAC · control de exportación de software criptográfico: **la única región cuyo legislador ABANDONÓ el campo del sujeto, y el único artefacto del mundo que implementa el deber — sin licencia**

**El régimen japonés, y es el hallazgo normativo del pase.** Hasta el **2022-05-01**, la residencia
zanjaba la cuestión bajo la **FEFTA**: un extranjero empleado en una oficina en Japón era
**residente**, y la transferencia interna de tecnología quedaba **fuera** del control de exportación
supuesta. **Desde esa fecha** entran los residentes bajo «influencia significativa» de no-residentes
—las **特定類型** (*categorías específicas*)—, definidas por **contrato laboral con una entidad
extranjera**, **dependencia económica de un gobierno extranjero** y **relaciones familiares o
económicas continuadas**. 🔴 **Y es expresamente INDEPENDIENTE DE LA NACIONALIDAD: la entrega de
tecnología controlada a un residente fuertemente influido por no-residentes requiere licencia
AUNQUE LA PERSONA SEA JAPONESA.** Sanción: prisión de **hasta 7 años** más multa para personas
físicas. **Procedencia: resúmenes de bufete y guías institucionales, `secondary` (`G33-1`).**

⇒ ***!!! **UN LEGISLADOR MIRÓ UN ATRIBUTO DEL SUJETO (RESIDENCIA), VIO QUE NO MEDÍA EL RIESGO, Y LO
SUSTITUYÓ POR UNA RELACIÓN. ES LA CONFIRMACIÓN NORMATIVA —NO DOCTRINAL— DE QUE EL PARÁMETRO DE ESTE
PLANO ES DEL PAR. NINGUNA OTRA REGIÓN HA HECHO ESE MOVIMIENTO.*** !!!

##### ★★★ EL ÚNICO ARTEFACTO DEL PLANO QUE IMPLEMENTA EL DEBER, Y GLOBANT NO PUEDE USARLO

`pecopeko/bouekigate` (貿易門), JavaScript, **0★**, creado 2026-11-19, empujado **2026-11-22**:

- **FEFTA art. 25** + **輸出令別表第1** (reglas de lista 1-15 y ***catch-all*** del punto 16)
- **みなし輸出特定類型①②③** — **los tres tipos específicos de exportación supuesta, nombrados uno a uno**
- Cotejo contra la **lista de usuarios extranjeros de METI**
- **EAR de EE.UU.**: *De Minimis* de **Part 734** al **25 %**, y **0 %** a países de preocupación
- Genera un 該非判定書 (dictamen de aplicabilidad) y un みなし輸出特定類型確認書, **en el navegador y con 0 llamadas de red**

🔴🔴 **Y NO TIENE LICENCIA, CONFIRMADO CON TESTIGO DE ALCANZABILIDAD:** `README.md` devuelve **200**
en `main` —la rama y la ruta funcionan— y `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` y
`package.json` devuelven **404 los cinco**. ⇒ ***LA PIEZA MÁS CORRECTA DEL PLANO ENTERO ES LA ÚNICA
QUE NO SE PUEDE USAR. SIN LICENCIA NO HAY DERECHO DE USO, Y ESO NO SE ARREGLA CON INGENIERÍA: SE
ARREGLA PIDIÉNDOSELO AL AUTOR.*** 🟢 **Y es la acción más barata que deja este pase: abrir una
*issue* pidiendo una licencia permisiva a un repo de 3 semanas de vida y 0★.**

🔵 **China.** `mingxi888888-cyber/dify-mcp-export-control-CN` se declara motor MCP de consulta del
control de doble uso chino (中国两用物项出口管制查询引擎), existe (`total_count=1`, empuje
2026-09-23) y **su `README.md` da 404: contenido NO MEDIDO (`G33-9`)**. **No afirmo nada sobre su
calidad.** Y el régimen chino de control de exportación **no quedó establecido en este pase.**

🔵 **Dato de infraestructura ya registrado en esta KB y que sigue vigente aquí:** la regla interina
final de **BIS del 2026-11-16** que exige licencia para exportar chips de IA avanzados a Brasil,
Indonesia, Malasia, Singapur y Tailandia, con **revisión caso por caso** y exención de licencia para
empresas con casa matriz en EE.UU. que cumplan obligaciones de reporte (ver el pase 9). **Es la
misma familia de problema: el parámetro es el PAR (origen del artículo × destino × sede de la
matriz).**

🔵 **Contexto de adopción, `secondary`:** KPMG sitúa a la mayoría de las empresas de Asia-Pacífico
todavía en fases iniciales, con **~26 % escalando a toda la empresa**; IDC describe el paso de
experimentación a **industrialización**; Forrester espera que la **soberanía** condicione la elección
de infraestructura de IA en la mitad de las firmas; Confluent mide que el **49 %** señala
infraestructura de datos en tiempo real insuficiente. Latham & Watkins agrupa la regulación de IA de
la región en **tres enfoques** (marcos vinculantes basados en riesgo —Corea del Sur, Vietnam—, reglas
específicas —China— y enfoques ligeros), y señala que **la ley vietnamita tiene alcance
extraterritorial**.

##### Oportunidades — control de exportación de software criptográfico · APAC

1. 🟢 **El dictamen de 特定類型 para plantillas mixtas, y es un servicio que sólo existe aquí.** Si
   un cliente tiene equipo en Japón, la pregunta no es «¿qué pasaporte tienen?» sino **«¿quién les
   paga, con qué entidad extranjera tienen contrato, y de qué gobierno dependen económicamente?»**.
   **Eso es un cuestionario y un grafo, no un campo**, y es exactamente lo que `bouekigate` modela.
2. 🟢 **Liberar `bouekigate` (pedir licencia) y envolverlo.** Corre en navegador, sin red, y produce
   dos documentos formales japoneses. **Con licencia permisiva es un acelerador inmediato para
   cualquier compromiso en Japón; sin ella, es sólo una referencia de diseño.**
3. 🟢 **El *De Minimis* como cálculo vendible.** `bouekigate` ya implementa el 25 % / 0 %: **es un
   cálculo sobre el desglose de origen del coste del producto**, un dato que vive en el ERP del
   cliente. **Es la intersección más concreta de este plano con un sistema que el cliente ya tiene.**
4. ⚠️ **Hueco declarado:** ni el régimen chino ni el coreano ni el indio (SCOMET) quedaron medidos en
   este pase. **No prometer cobertura APAC completa a partir de Japón.**
#### Añadido 2026-12-10 (pase 34) — APAC · soberanía digital: **la región se lleva el mayor gasto del mundo Y es la ÚNICA con capa agéntica soberana PERMISIVA propia — India publica MCP oficial con MIT mientras Europa publica suites sin MCP**

##### El parámetro regional: el dinero está aquí

| Dato | Valor | Dueño | Reserva |
|---|---|---|---|
| **China, nube soberana 2026** | **≈ 47.000 M USD** — **el mayor del mundo**, ~3× North America | Gartner | 🔵 Pronóstico |
| Gobiernos con pila soberana **híbrida** para 2026 | **55 %** | IDC | 🔵 Predicción |
| Empresas con beneficios tangibles de IA | **69 %** | KPMG | 🔵 Encuesta |
| Barrera citada: infraestructura de datos en tiempo real insuficiente | **49 %** | Confluent | 🔵 Encuesta de proveedor |
| **Proyectos de IA soberana en India** | **11 — más que cualquier otro país** | CNAS | 🔵 Recuento de *think tank* |

🔵 **Regulación: tres categorías, no una.** Corea del Sur y Vietnam con marcos **vinculantes y
basados en riesgo**; China con regulación **focalizada**; el resto, principios. (Latham & Watkins;
Baker McKenzie publicó en **febrero de 2026** un comparativo de ~12 mercados APAC más la UE.)
⚠️ **No hay «el régimen APAC». Cotizar por país.**

##### 🥇🥇🥇 EL HALLAZGO DEL PASE: LA ÚNICA CAPA AGÉNTICA SOBERANA QUE ES PERMISIVA **Y** OFICIAL

🟢 **Medido por mí** (`search/repositories`, licencias leídas en crudo donde se indica):

| Repo | ★ | Licencia | Qué es |
|---|---|---|---|
| [sarvamai/sarvam-mcp](https://github.com/sarvamai/sarvam-mcp) | 42 | **MIT** (1.066 B, sha `75c87495bae8`, © 2026 Sarvam AI) | **Servidor MCP OFICIAL** del proveedor soberano indio |
| [sarvamai/sarvam-ai-cookbook](https://github.com/sarvamai/sarvam-ai-cookbook) | 199 | **Apache-2.0** | Recetario oficial |
| [sarvamai/skills](https://github.com/sarvamai/skills) | 75 | **Apache-2.0** | *Skills* para construir aplicaciones |
| [AI4Bharat/IndicTrans2](https://github.com/AI4Bharat/IndicTrans2) | 506 | **MIT** | Traducción de las 22 lenguas oficiales de India. ⚠️ **Último empuje 2025-10-03: estancado** |

🔵 **Y el contexto que lo explica:** Sarvam AI liberó **dos LLM fundacionales bajo Apache-2.0** en la
cumbre india de IA de **marzo de 2026**; la **Oficina Nacional de Estadística integró MCP en su
portal e-Sankhyiki**; y Carnegie documenta que el gobierno indio **prefiere desde hace años el código
abierto en compra pública**.

📌 **LA COMPARACIÓN QUE ORDENA EL PASE COMPLETO, Y ES UNA INVERSIÓN EXACTA:**

| | EMEA (Francia/Alemania) | APAC (India) |
|---|---|---|
| Suite/puesto de trabajo abierto | **Sí, enorme** (17.028★ MIT; ~200.000 usuarios) | No medido |
| Modelo fundacional abierto propio | No medido en este pase | **Sí, Apache-2.0** |
| **Servidor MCP oficial del programa** | **NO. Ninguno** (4 repos comunitarios, 0★) | **SÍ, `sarvam-mcp`, MIT** |
| El Estado publica MCP | Sólo como **cliente**, 1 conector | **Sí, como servidor** (e-Sankhyiki 🔵) |

⇒ **Europa tiene el puesto de trabajo y le falta el enchufe; India tiene el enchufe y el modelo.**
Para un encargo global, **las dos mitades son componibles y ninguna de las dos lo ha hecho.**

##### Oportunidades — soberanía digital del puesto de trabajo · APAC

1. 🟢 **Componer, no construir.** `sarvam-mcp` (MIT) + `sarvamai/skills` (Apache-2.0) dan la capa
   agéntica permisiva que al plano europeo le falta. **Es la única región del pase donde el entregable
   empieza con código que se puede cerrar.**
2. 🟢 **Entrega multilingüe real.** `IndicTrans2` (MIT, 22 lenguas) es el activo que ningún
   equivalente europeo tiene. ⚠️ **Pero está sin empujar desde 2025-10-03: cotizar mantenimiento,
   no sólo integración.**
3. 🔵 **Corea y Vietnam como puerta de cumplimiento.** Son los dos marcos **vinculantes** de la
   región: ahí el expediente se vende como en EMEA, no como en NA.
4. ⚠️ **Hueco declarado (`G34-3`):** **no medí suministro abierto chino de este plano**, y China es
   el mayor gastador del mundo (≈47.000 M USD). La medición habría requerido consultas en chino y
   forjas fuera de GitHub (Gitee), **inalcanzables desde este entorno**. **El silencio sobre China en
   este pase es una limitación mía, NO una ausencia del mundo.**
5. ⚠️ **Hueco declarado (`G34-4`):** Japón, Australia y los países del sudeste asiático salvo Vietnam
   quedaron sin medir.

#### Añadido 2026-12-11 (pase 35) — la reserva legible por máquina en APAC: **el mismo artefacto de ingeniería es JURÍDICAMENTE INERTE en Japón, y eso cambia qué se vende**

**El hecho que ordena la región, y es el hallazgo regional del pase:** **el art. 30-4 de la Ley de
Derecho de Autor japonesa permite el entrenamiento SIN mecanismo de opt-out alguno y sin deber de
divulgación de datos de entrenamiento.** **Singapur, equivalente**, por su excepción de análisis
computacional de datos. ⇒ **La reserva legible por máquina no tiene destinatario legal allí.**

📌 **Dicho de otro modo: la receta europea no tiene comprador en Japón.** Lo que el derecho japonés
sí aprieta está **en la SALIDA**: similitud con la obra, tratamiento diferenciado del **RAG**, y la
cláusula de **«perjuicio injustificado»** del propio art. 30-4 — **que, según las fuentes, aún no
ha sido probada contra una empresa de IA en una sentencia**.

🔵 **El resto de la región se mueve rápido en IA pero no en este plano:** Vietnam promulgó la
**Ley 134/2025/QH15** (vigente **2026-03-01**), descrita como la primera ley de IA del sudeste
asiático; Corea del Sur tiene **estatuto integral de IA basado en riesgo desde 01-2026**.
⛔ **Ninguno de los dos aborda la reserva de derechos para minería de textos**, hasta donde medí.

##### Oportunidades — reserva legible por máquina · APAC

1. **Control de SALIDA en vez de control de entrada** (Receta 70): detección de similitud contra el
   corpus del cliente + **trazas de RAG**. **Es el eje que su derecho sí vigila.**
2. **La pasarela y el registro se reutilizan tal cual** (`anubis`, MIT, + registro append-only).
   **Es el único componente común a las cuatro regiones: constrúyase una vez y amortícese cuatro.**
3. 🥇 **El argumento de venta es una NEGACIÓN, y conviene decirla primero:** *«no le vendo
   conformidad de opt-out porque su derecho no la exige»*. **Descalifica a quien llegue con la
   receta europea reempaquetada**, que es lo que hará la mayoría.

⛔ **NO MEDIDO en esta región:** el texto del art. 30-4 (**fuentes secundarias concordantes
únicamente**, `G35-5`); China **no medida** (habría requerido consultas en chino y forjas fuera de
GitHub, inalcanzables desde este entorno — **limitación mía, no ausencia del mundo**); India,
Australia e Indonesia: sin medir en este plano.

#### Añadido 2026-12-11 (pase 36) — APAC · evidencia de conformidad del dispositivo conectado: **la única región del mundo con RECONOCIMIENTO MUTUO — un artefacto sirve a dos mercados, y eso ordena el precio**

🥇🥇 **El hecho que ordena la región, y no lo tiene nadie más: el reconocimiento mutuo entre el
**CLS** de Singapur y el **JC-STAR** japonés rige desde el **2026-06-01**.** ⇒ **Un expediente
sirve a dos jurisdicciones.** 📌 **Puesto en escala con el resto del mundo, el coste por mercado
atendido es: EMEA ≪ APAC < LATAM, y Norteamérica no está en la escala porque su programa no
funciona.** **Eso —y no el rigor relativo— es lo que debe ordenar en qué orden certifica un
fabricante.**

🔵 **Singapur — CLS.** Cuatro niveles (1 a 4 asteriscos), lanzado en **10-2020**, **el primer
esquema de etiquetado de IoT de consumo de Asia-Pacífico**. **Obligatorio sólo para routers
residenciales, en nivel 1** (contraseña única por dispositivo, gestión de vulnerabilidades,
software al día), y **CSA e IMDA anunciaron subirlo a nivel 2 para finales de 2027** (comunicaciones
seguras, almacenamiento seguro de datos sensibles, autenticación robusta). **870 productos
etiquetados** a mediados de **02-2026**. ⚠️ En **01-2026** el gobierno declaró estar **revisando**
si exigir evaluación a más dispositivos, p. ej. **cámaras IP**; **no encontré decisión final**
(`G36-10`).

🔵 **Japón — JC-STAR.** Solicitudes abiertas desde el **2025-03-25**, operado por **IPA** bajo
METI. **STAR-1 y STAR-2 son autodeclaración; STAR-3 y STAR-4 los certifica IPA** a partir del
informe de un organismo tercero. **Más de 1.500 modelos** con conformidad STAR-1 en **07-2026**.
⚠️ **`G36-5`: la fecha de publicación de los requisitos STAR-3 para equipo de red y cámaras de red
tiene TRES valores en conflicto (6-02, 12-06 y 13-07 de 2026). No fijar hitos japoneses sobre esto.**

🔵 **India — el régimen partido en dos, y conviene no confundirlos.** El **TEC 31318:2025**
(*Code of Practice for Securing Consumer IoT*, Release 2.0) es **VOLUNTARIO**: 21 provisiones que
**siguen a ETSI EN 303 645**, incluida la contraseña por defecto única y no reseteable a un valor
universal. Por separado, y **obligatorio**, el esquema **ComSec** dentro de **MTCTE** alcanza
**routers IP y CPE Wi-Fi**, con ensayo del **NCCS** contra los **ITSAR** en **4 niveles** (el 4
exige resistencia a ataque con pruebas de penetración). ⚠️ Una fuente da nuevas normas TEC para
**pasarelas IoT** (`S.O. 4360(E)`, **2026-08-03**, vigor **2026-08-06**); **no confirmado**.

### Qué se vende aquí

- ✅ **El expediente de doble mercado.** Es el único lugar del mundo donde un solo trabajo de
  conformidad se amortiza en dos jurisdicciones: dimensionarlo y venderlo así es exacto, no
  optimista.
- ✅ **La escalera de niveles como hoja de ruta de producto.** CLS 1→2 (obligatorio para routers a
  finales de 2027) y JC-STAR 1→3 son **compromisos de ingeniería fechados**, que es lo que un
  comité de producto sabe aprobar.
- ✅ **El tramo obligatorio indio** (routers IP y CPE Wi-Fi vía ComSec/MTCTE), que se confunde
  constantemente con el código voluntario y **es el que tiene fecha y sanción**.
- ⛔ **NO presentar JC-STAR como obligatorio.** No lo es, y decirlo pierde credibilidad en la sala.

⛔ **NO MEDIDO en esta región:** **China** (normas GB de IoT) — **`G36-2`**, lo que deja APAC
sostenida sobre Singapur, Japón e India; **Corea, Australia y Taiwán no medidos en este plano**;
`imda.gov.sg` e `ipa.go.jp` **inalcanzables** (`G36-1`).


#### Añadido 2026-12-12 (pase 37) — APAC · identidad del componente de software: **la única región con una plataforma abierta alineada a su propio régimen — y es AGPL, de 12 estrellas y de una sola persona**

🎯 **El hallazgo regional del pase, y es medido, no inferido:** de las doce plataformas del plano,
**exactamente una trae un régimen nacional dentro**, y es de APAC: **`youichi-uda/sbomhub`**
(**AGPL-3.0, 12★**, push 2026-11-21), un panel que **correlaciona NVD + JVN**, con **UI en japonés**
y alineado a la **guía METI**. ⇒ 🔴 **Y es, además, la ÚNICA pieza recíproca del plano entero: lo
permisivo aquí es global y genérico, lo recíproco es local y específico** (`T37-2`). **Para un
encargo japonés, la pieza que encaja es la que no se puede entregar cerrada** — de ahí `Receta 80`,
la única receta del pase que es una **reimplementación** y no una composición.

**El régimen, y es GUÍA en los tres países medidos — ninguno es un mandato:**

| País | Instrumento | Naturaleza |
|---|---|---|
| **Japón** | **METI, «Guide on SBOM for Software Management» v2.0** (ago. 2024) | Guía de implantación para proveedores y compradores |
| **Japón** | **JC-STAR** (Japan Cyber STAR), esquema de evaluación de conformidad de seguridad de producto IoT | Esquema; ⚠️ **no verifiqué si exige SBOM** |
| **India** | **CERT-In, «Technical Guidelines on SBOM, QBOM & CBOM, AIBOM and HBOM» v2.0** (jul. 2025) | 🥇 **Guía técnica — y la ÚNICA del mundo que nombra cinco clases de BOM a la vez** |
| **Singapur** | 🔴 **Ningún requisito de SBOM encontrado** | La agencia es **CSA**, no IMDA; firmó la visión conjunta de 2025 |

🥇 **Y el dato que reordena la jerarquía de la región: Japón e India NO son receptores de la norma
norteamericana, son COFIRMANTES de ella.** **METI y la NCO (Japón) y CERT-In (India) van
co-sellados en los «2026 Minimum Elements» de CISA del 2026-07-29.** ⇒ **El instrumento operativo de
APAC está escrito en Washington y firmado en Tokio y Delhi. Para una propuesta, eso significa que el
MISMO expediente sirve en las dos regiones** — es la base del expediente de doble mercado que el
pase 36 ya encontró en otro plano, confirmada aquí por un camino independiente.

🔵 **Contexto de IA que acota lo que se puede prometer:** la **AI Promotion Act japonesa** (mayo de
2025) es **ley marco sin obligaciones exigibles**; **Corea del Sur tiene AI Basic Act desde enero de
2026**; India **no tiene ley de IA** y se gobierna vía **DPDP Act 2023**; Singapur va por **marcos
voluntarios** (Model AI Governance Framework 2.ª ed., **AI Verify**, con **trato preferente en
licitaciones públicas** para lo certificado). ⇒ **En APAC el incentivo es la LICITACIÓN, no la multa**
— igual que en Norteamérica, y al contrario que en EMEA.

🔴 **Brecha declarada: CHINA NO MEDIDA (`G37-8`).** La región se sostiene sobre **JP + SG + IN**. El
único rastro chino del plano es **`XmirrorSecurity/OpenSCA-cli`** (Apache-2.0, **1.136★**), que es
además **el top-1 del término `SWID`** — ⇒ **hay ingeniería china de primer nivel en este plano y no
medí su régimen.** **Decirlo es más útil que el silencio.**

🔵 **Oportunidad:** la **reconciliación JVN ↔ NVD**, porque **los dos registros no comparten
identificador** — el defecto central del plano, en su forma regional. `Receta 80`.

#### Mandato de factura electrónica — APAC (pase 38, 2026-12-12)

**Región de *clearance* por umbral de facturación, y con un outlier que los rastreadores globales
clasifican mal.** Fuentes **SECUNDARIAS** (`G38-1`):

- **India** — modelo *clearance* por **IRP** (*Invoice Registration Portal*); el umbral vigente que
  dan las fuentes es **INR 5 crore**. Cobertura escalonada de grandes y medianas.
- **Malasia (MyInvois)** — *clearance* por tramos de facturación. 🔴 **Tres fuentes en conflicto,
  registrado y no promediado (`G38-5`):** fase 4 el **2026-01-01** para RM 1–5 M según una; **aplazada
  a enero de 2028** según otra; **exención permanente por debajo de RM 1 M** tras una revisión de
  diciembre de 2025 según una tercera.
- **Singapur (InvoiceNow)** — **basado en Peppol**. Voluntario desde mayo de 2025; desde
  **2026-04-01** los nuevos inscritos voluntarios en GST transmiten a **IRAS**; obligatoriedad
  general escalonada **2028-04 → 2031-04**.
- **Japón** — ⚠️ **el outlier, y por eso se clasifica mal:** el *Qualified Invoice System* está vigente
  desde **octubre de 2023**, pero **regula el CONTENIDO y el registro para el crédito fiscal; NO
  obliga a transmisión estructurada ni a *clearance*.** ⇒ **Un proyecto que lo trate como mandato de
  factura electrónica construye lo que no se pide.**

**Substrato:** delgado en lo específico y grande en lo genérico. `myinvois` **86** ·
`invoicenow peppol singapore` **5** · `gst einvoice irp` **1**; techo 583★ en facturación GST
genérica (`IamRamgarhia/Free-GST-Billing-Software`, MIT). La pieza vertical real es
[resilient-tech/india-compliance](https://github.com/resilient-tech/india-compliance) (294★,
**GPL-3.0**) sobre ERPNext: cubre GST, e-invoice y e-way bill. Los SDK de MyInvois existen y son
**MIT**, pero diminutos (`zahidaramai/MyInvoice-SDK-Middleware` 14★,
`pyhoon/lhdn-einvoice-api-client-b4x` 9★, `obsidia-my/myinvois-sdk` 1★).

⇒ **Oportunidad:** **el conector por umbral**, porque aquí el deber **entra y sale** según la
facturación del cliente y el umbral se mueve. **Y una advertencia que vale dinero: la pieza vertical
de India es GPL-3.0, así que el derivado no se entrega cerrado** — se opera con el cliente como
titular (Receta 84). 🪶 **`G38-4` abierta: China y Corea no alcanzados en este plano; APAC queda
sostenida por India, Malasia, Singapur y Japón.**


#### Función de seguridad definida por software — APAC (pase 39, 2026-12-13)

🔴 **TIENE NORMAS Y CERO CÓDIGO, y su único repo apunta a la herramienta ALEMANA.**

**Cuatro sondas regionales, cuatro ceros:** `GB 5226` **0** · `JIS B 9700` **0** ·
`machine safety China GB standard` **0** · `JIS machine safety` **0**. **Y el cero NO es del mundo,
es del instrumento** — lo que sigue existe y está fechado.

**China.** **GB/T 20867.1-2024**, especificación de aplicación de requisitos de seguridad para
robots industriales, **vigente desde marzo de 2025**. La alineación **GB/T 20438 ↔ IEC 61508** se
cita como motor del despliegue de controladores de seguridad (**afirmación de informe de mercado,
secundaria**). Y la puerta de acceso real: **CCC (China Compulsory Certification)** es obligatoria
para maquinaria con componentes eléctricos o de seguridad. ⇒ **En China el obstáculo no es el
expediente, es la CERTIFICACIÓN DE TERCERO, que ya existía: el Reglamento europeo no sorprende a
nadie aquí.**

**Japón.** **METI** anunció en **noviembre de 2025** una revisión integral de las JIS, incluidas las
de seguridad de robots (**JIS B 8445** para robots de asistencia personal). Bajo la **Ley de
Seguridad e Higiene Industrial**, la maquinaria peligrosa debe llevar medidas de protección
definidas por el ministerio. Las directrices japonesas **siguen de cerca ISO e IEC**.

**Corea.** Revisión de las normas de seguridad de maquinaria de construcción **para reducir
desviaciones locales y alinearse con lo internacional** (fuente: asociación comercial). Y un dato
de especificación: **Japón y Corea están exigiendo SIL-2 o superior** en sistemas de seguridad para
robótica y líneas de celda de batería (informe de mercado).

🥇🥇 **EL DATO DE MÉTODO, y es transferible a toda la flota: el único repositorio de origen APAC del
plano, [Allen-Mai/Sistema-automodel](https://github.com/Allen-Mai/Sistema-automodel) (en chino, 0★,
sin licencia), fue INVISIBLE a las cuatro sondas regionales y apareció bajo el nombre de la
herramienta ALEMANA (`SISTEMA ISO 13849`).** Genera ficheros que **SISTEMA 3.0.4
(ISO 13849-1:2023)** abre correctamente. ⇒ 📌 **APAC participa en el INSTRUMENTO DE EMEA, no en uno
local. Censar APAC por sus propias normas publica un cero que es del instrumento, no del mundo** —
el mismo defecto que el pase 34 documentó en otra forma, y la razón por la que esta región no se
declara «no alcanzada» aunque sus cuatro sondas dieran cero.

⚠️ **Brecha declarada (`G39-4`, `G39-5`): ningún documento PRIMARIO de SAMR/TC, METI/JISC ni
MOEL/KOSHA fue alcanzado. India no se sondeó en este eje.** Todo lo de arriba es secundario.

⇒ **Lo que se vende aquí: PUENTE DE INSTRUMENTO.** El fabricante asiático que exporta a la UE
necesita el expediente europeo, y ya tiene cultura de certificación de tercero (CCC). La pieza
`Sistema-automodel` demuestra que la demanda existe y que **se resuelve generando la entrada de la
herramienta europea**, no construyendo una local.

#### Pase 40 (2026-12-14) — **seguridad del origen de ruta: la región que mejor publica y menos filtra, y cuyo registro sólo publica DEMOSTRADORES — y lo escribe en el nombre**

**Las dos cifras, y su contradicción.** Cobertura de ROA IPv4: **APNIC 80,1 %, segunda del mundo**, con
**IPv6 al 90,8 %, la primera** (Georgia Tech, 2026-11-01). Validación: 🔴 **APNIC 13,2 %, la ÚLTIMA**
(APNIC, febrero de 2026). ⚠️ **Y una división interna brutal que no se puede promediar: Asia oriental
31 % de cobertura IPv4 contra Asia meridional 89,9 % y Sudeste asiático ≈92,4 %** — tres regiones
dentro de una.

**Regulación: ninguna encontrada.** 🔴 **Cero mandatos de RPKI o BGP de MIIT (China), DoT/TRAI (India)
o MIC (Japón)** en las búsquedas de este pase. ⚠️ **Ausencia con su denominador: cuatro sondas
regulatorias, cuatro ceros; no es prueba de inexistencia, es ausencia de evidencia alcanzable y así
queda declarada** (`G40-1`). Lo que sí hay es **coordinación**: APNIC y **NIXI** pilotan un **espejo de
repositorio RPKI en India**, y APRICOT 2026 informa de que la región **ya no discute si hace falta
RPKI sino cómo desplegar ASPA**. APNIC tenía previsto habilitar ASPA **para final del segundo
trimestre de 2026**.

🥇🥇 **El hallazgo de método de la región, y vale para cualquier vertical.**
[`APNIC-net`](https://github.com/APNIC-net) tiene **8 repositorios de RPKI y los 8 llevan `-demo` en el
nombre**: [`rpki-rtr-demo`](https://github.com/APNIC-net/rpki-rtr-demo) (empujado **2026-12-13**),
[`rpki-aspa-demo`](https://github.com/APNIC-net/rpki-aspa-demo), `rpki-rsc-demo`,
`rpki-aspa-verification-demo`, `rpki-erik-demo`, `rpki-signed-tal-demo`, `rpki-rta-demo`,
`rpki-mft-number-demo`. **Todos BSD-3-Clause. Techo 5★. Cero validadores de producción.**
⇒ 📌 **El registro de APAC no publica producto: publica demostradores de especificación, y es honesto
al punto de decirlo en el nombre del repositorio.** Para un cliente: **estos repos son excelentes para
entender un objeto RPKI nuevo y NO son una base de producto.**

**Oportunidad, concreta:** la región **ya tiene los ROA y no filtra**. El encargo aquí es el inverso
del norteamericano: **desplegar y operar la validación** (`routinator` BSD-3 o `FORT` MIT +
`stayrtr` BSD-3) **con la gestión del riesgo de corte por delante** — que es la razón real del 13,2 %.
Y, con la división interna medida, **la oferta no es «APAC»: es Asia oriental, que va 60 puntos por
detrás de sus vecinas en cobertura y es donde está el trabajo.**

#### Pase 41 (2026-12-14) — **APAC no discute el vocabulario: lo ESPEJA y lo instrumenta en cinco lenguajes, con 2,1 % de los commits**

**Participación en el estándar, por correo de committer sobre los 190 atribuibles:**
`alibaba-inc.com` **3** y `namsang.co` **1** = **4 commits, 2,1 %**. 🔴 **Es la cuota más baja de
las tres regiones presentes** — y, sin embargo, es la región con **el único artefacto propio** del
plano.

**Lo que APAC sí tiene, y ninguna otra región:**

| Repo | ★ | Licencia | Qué es |
|---|---|---|---|
| `github.com/alibaba/loongsuite-semantic-conventions-genai` | 18 | Apache-2.0, **11.356 B / `43070e2d4e53`** (byte-idéntica a la del estándar) | 🥇 **El único espejo/fork regional del vocabulario en todo el censo** |
| `github.com/alibaba/loongsuite-go` | 911 | Apache-2.0 | Instrumentación Go; **aparece en el censo de código del vocabulario** (`util-genai/semconv.go`) |
| `github.com/alibaba/loongsuite-pilot` | 287 | Apache-2.0 | Capa de pilotaje |
| `github.com/alibaba/loongsuite-python` | 145 | Apache-2.0 | Instrumentación Python |
| `github.com/alibaba/loongsuite-java` | 91 | Apache-2.0 | Instrumentación Java |
| `github.com/alibaba/loongsuite-js` | 26 | Apache-2.0 | Instrumentación JS |

**Seis repos reales, todos Apache-2.0, todos verificados por `ls-remote`.** El token `loongsuite`
da **17 repositorios con 6/6 en plano**: es, junto a `semconv`, **el token más limpio del censo**.

**Demanda, con denominador.** New Relic (*Observability Forecast 2026, edición APAC*, **n = 950**
líderes de India, Japón, ANZ y Sudeste Asiático): **APAC lidera globalmente la adopción de
observabilidad de IA** y ha **cerrado en gran medida su brecha de visibilidad agéntica**. **India**
es el mercado más rápido y más tensionado; **Japón**, el más cauto. 🔴 **El contrapeso, de KPMG:
el 55 % de las empresas de la región (frente al 49 % global) ha RETRASADO o RECORTADO despliegues
de agentes porque el coste operativo superó al valor generado** — la cifra de freno más alta de
cualquier región de este pase.

**Regulación:** reguladores de **Singapur, Malasia, Tailandia y China** lanzaron conjuntamente un
*AI Regulatory Sandbox*, y China y ASEAN adoptaron un plan de acción de gobernanza de IA
**2026-2030**. IDC añade que la localización de datos en **India, China y Australia** empuja a los
CIO fuera del modelo de nube global centralizada. ⚠️ **Fuentes secundarias; no alcancé ningún
portal regulatorio primario.**

🥇 **Oportunidad.** APAC es donde **la instrumentación ya está** y **el coste duele**. El encargo
no es «añadir observabilidad», es **bajar el coste de la que ya corre**: muestreo, captura de
contenido por referencia en vez de en el span (el propio modelo ofrece esas tres opciones) y
despliegue **eBPF sin tocar el código del agente**
(`github.com/open-telemetry/opentelemetry-ebpf-instrumentation`, Apache-2.0, 652★).
**Y con la pila `loongsuite` Apache-2.0 como base regional, no como competencia.**



#### Pase 42 (2026-12-15) — **el remitente autenticado: la región con la MAYOR tasa de `p=reject` del mundo y, a la vez, el denominador más engañoso**

**Quién manda, y es el contraste más fuerte del plano.** **Australia lidera la aplicación mundial**
y **Japón es el rezagado que más se mueve**: la **Agencia Nacional de Policía** japonesa señala
DMARC como control contra el correo fraudulento y empuja hacia `p=reject`; el **METI** implanta un
sistema de calificación en **5 niveles desde el ejercicio 2025** cuyo tramo alto exigirá
autenticación aplicada. 🥇 **Y el motivo que el propio MIC pone por escrito es de IA: la IA
generativa ya redacta japonés natural en volumen, así que «la redacción torpe» dejó de delatar al
phishing.** ⚠️ **Todo secundario (blogs de proveedor y resúmenes); ni MIC, ni NPA, ni METI se
descargaron de su host primario.**

| País | `p=reject` | Unidad y denominador **declarados** | Fuente |
|---|---|---|---|
| **Australia** | **71 %** | `p=reject` sobre **Forbes Global 2000**, no sobre los dominios del país | Proofpoint |
| **Singapur** | **46,2 %** | `p=reject`, mismo subconjunto; **23,1 % sin registro DMARC alguno** | Proofpoint |
| **Japón / Corea / Tailandia** | «rezagados» | mismo subconjunto, sin cifra publicada por país | Proofpoint |

🔴🔴 **ADVERTENCIA DE CITA, y es la que más veces se incumple en este mercado: el 71 % de Australia
NO es comparable con el 20,7 % de Brasil.** Uno mide **las mayores empresas del mundo radicadas en
el país**; el otro, **los dominios del país**. **Cambiar el denominador cambia el número más que
cualquier política.** ⚠️ **Y las cifras de Proofpoint son de principios de 2025 sobre datos de
2024: se publican con su fecha, no como estado actual.**

**El aparato APAC del plano, y aquí hay una asimetría medida:** el repositorio APAC con más peso es
[`fastmail/authentication_milter`](https://github.com/fastmail/authentication_milter) (144★,
Australia) — **y es el caso puro de «el dueño lo OPERA»: Fastmail es un proveedor de correo real y
ese milter es lo que ejecuta.** 🔴 **Su licencia, leída por bytes (19.655 B /
`sha256₁₂ 552d3be9cbea`), es GPL, no permisiva** ⇒ **no embarcable en producto cerrado**, aunque la
API lo informe como `NOASSERTION`.

🥇 **La oportunidad regional, y es de mandato en construcción, no de tecnología:** Japón tiene la
mayor brecha entre **obligación anunciada** (METI, 5 niveles) y **aplicación medida** (rezagado en
`p=reject`). **El trabajo es llevar dominios de `p=none` a `p=reject` sin romper el correo
legítimo** — que es exactamente el lazo RUA → `parsedmarc` → informe de la receta 95, y es donde
un agente aporta, porque el 100 % del plano deja esa decisión en manos humanas.

> **Actualización del pase 43 (2026-12-15) — APAC lidera el plano del autenticador registrado,
> 🔴 Y DENTRO DE LA REGIÓN HAY UN PAÍS QUE VA AL REVÉS: PROMEDIARLA LO BORRA.**
> **Cifras (FIDO Alliance, encuesta 2026 — cuerpo industrial interesado, declarado):** APAC
> encabeza la adopción de consumo, con **China e India al 88 %**; **72 %** de las organizaciones de
> la región ya despliegan o despliegan activamente *passkeys* y **37 %** declara plantilla
> totalmente sin contraseña. **Singapur: 80 % de conocimiento y 65 % con una *passkey* activada en
> al menos una cuenta**; **65 %** de sus organizaciones desplegando para empleados.
> 🥇🥇 **EL CONTROL INTRARREGIONAL, Y ES UN TITULAR DE PRENSA TÉCNICA, NO UNA INFERENCIA MÍA:**
> «Passkey Adoption Is Accelerating in APAC — **Except for Australia**» (TechRepublic). ⇒ **La
> obligación de esta flota es «medir por región, nunca promediar»; este pase la extiende: TAMPOCO
> SE PROMEDIA DENTRO DE UNA REGIÓN.** Un compromiso australiano vendido con la cifra agregada de
> APAC parte de una premisa que la propia prensa del sector desmiente.
> **Japón es el caso donde la regulación precede al despliegue:** un blog de proveedor (Corbado,
> secundario y así declarado) describe un borrador de directriz **JSDA de julio de 2025** que
> exigiría MFA resistente a *phishing* **activado por defecto** para acceso, retirada y cambios de
> cuenta, con cumplimiento en **verano de 2026**. **Rakuten Securities completó FIDO2 en todos sus
> canales en octubre de 2025**, y la FIDO Alliance informa de uso de *passkey* **por encima del
> 50 %** en **Mercari, NTT DOCOMO y KDDI**.
> 🥇 **Y APAC PUBLICA CÓDIGO, no sólo despliegues:** `line/line-fido2-server` (Apache-2.0, servidor
> RP completo) y `webauthn4j/webauthn4j` (Apache-2.0) salen de la región. 🔴 **Pero
> `line/line-fido2-server` lleva 43 commits y 289 ficheros en su primer commit: nació volcado, no
> crecido** — ver la ley del espacio de nombres en `intel/trends.md` §283.
> ⚠️ **India:** sólo encontré un titular (*Visa Payment Passkey* en cinco bancos estatales) y
> **ningún dato del lado RBI/Aadhaar. Es una brecha declarada, `G43-5`, no una ausencia.**

### Actualización del pase 44 (2026-12-15) — **APAC: la agencia llegó NUEVE MESES DESPUÉS de que muriera el particular, y ninguno de los dos puso licencia**

**Australia es el plano de APAC, y conviene no promediar dentro de la región.**

| Repo | Dueño | Commits | Primer → último commit (rama por defecto) | Licencia |
|---|---|---|---|---|
| [AustralianCyberSecurityCentre/ism-oscal](https://github.com/AustralianCyberSecurityCentre/ism-oscal) | **agencia federal** | 30 | 2022-09-14 → 2026-09-03 | 🔴 **SIN FICHERO** |
| [bradh/ism-oscal](https://github.com/bradh/ism-oscal) | persona física | 12 | 2019-11-28 → **2021-12-05** | 🔴 **SIN FICHERO** |

🥇🥇 **Obligación 3 aplicada y disparada: NO COEXISTIERON.** El particular hizo el ISM en OSCAL
**dos años y diez meses antes** que la agencia, y **murió el 2021-12-05, nueve meses y nueve días
ANTES del primer commit de la agencia (2022-09-14)**. ⇒ **No se puede decir que la agencia
desplazara al particular, ni que lo complementara: nunca estuvieron vivos a la vez.** Lo que hubo
fue **re-siembra**, igual que midió `travel` en DATEX II.

🔴 **Y el dato duro para una propuesta: NINGUNO DE LOS DOS tiene fichero de licencia en el
repositorio.** El catálogo nacional de controles de Australia, en el formato que lo hace
automatizable, **no se puede redistribuir sin resolver antes los términos con la agencia.** **Eso no
es una opinión: es `git ls-tree -r HEAD`.**

🥇 **El segundo hallazgo de APAC está escondido en un proyecto que todo el mundo archivaría bajo
Norteamérica.** `oscal-compass/compliance-trestle`, la plataforma de referencia del plano, tiene
**`au1.ibm.com` = 228 commits**, su mayor dominio IBM, **por encima de `ibm.com` (55)** y de
`us.ibm.com` (4). ⇒ 🔧 **La región de un proyecto por la sede de su dueño y por el correo de sus
committers NO son la misma región.** Un estudio que dotara este encargo «donde está el proyecto»
dotaría Norteamérica; los commits dicen Australia.

**El resto de APAC, con denominador y unidad (repositorios, canal `search/repositories`):**
Singapur **5**, Japón **1**, India **1**, China **1**, **Corea 0**.

> ⚠️ **Lo que NO se puede decir:** **no encontré NADA sobre ISMAP (Japón) ni IRAP (Australia)** por
> canal web — la búsqueda regional lo declara explícitamente. **`G44-2`: es una brecha declarada, no
> una ausencia.** El dato de que la seguridad sea barrera en Australia para el **86 %** frente al
> **43 %** global procede de **una encuesta de proveedor** y así se marca.

### Actualización del pase 45 (2026-12-15) — **APAC en el plano OCSF: CERO afiliación corporativa legible, y es un cero del INSTRUMENTO, no del mundo**

- 🔴 **Dominios corporativos legibles en `%ce` atribuibles a APAC sobre los 16 repositorios abiertos
  con historia completa: CERO.** Unidad = dominios corporativos; denominador = 16 repositorios.
- ⚠️⚠️ **Y aquí no paro en el cero, porque pararme sería el error que §313 nombra.** La misma
  medición demuestra que el instrumento es ciego: la fracción de commits con dirección
  `@users.noreply.github.com` tiene **mediana 67,3 % y media 58,2 %** sobre 14 repositorios, llega al
  **99,1 %** en `prowler-cloud/py-ocsf-models` y al **100 %** en `cruxstack/aws-securityhubv2-bot`.
  🔴 **Un cero obtenido con un instrumento que no ve dos tercios de los committers es un cero del
  instrumento.** **No digo «APAC no participa en OCSF». Digo que el canal `git` no lo coloca, y
  cuánto no ve.** `G45-5`.
- 🥇 **Lo que sí está medido en APAC, y sirve: los espacios sufijados de los proveedores con más
  presencia regional están VIVOS.** `Azure-Samples` (3.308 repos) tiene la **mejor mediana de todo el
  estudio: 28 días**, con `azure-search-openai-demo` (7.817★, MIT) committeado el 2026-11-23.
  `oracle-samples` (149 repos) va en **69 días**.
- 🔴 **Y los dos espacios que un comprador de la región buscaría primero NO EXISTEN con contenido:
  `azure-labs` y `oracle-labs` devuelven HTTP 422 en `user:` Y en `org:`, con `search/users`
  confirmando que la cuenta existe.** **Son cáscaras vacías: 2 de las 3 que encontré en todo el
  estudio.** Quien construya una política de dependencias sobre «el laboratorio del proveedor»
  descubrirá que, para Azure y Oracle, ese laboratorio no tiene código.

**Oportunidad concreta:** para una cuenta APAC sobre Azure, el camino corto a OCSF es
`Azure-Samples` (vivo, MIT, 28 d de mediana) + `fluent/fluent-bit` (Apache-2.0) + `apache/iceberg`
— **nada de ello depende de un `-labs`**.

### Actualización del pase 46 (2026-12-15) — **el plano de la atestación remota: `WebSearch` devolvió CERO sobre esta región y el canal `git` devolvió el repositorio MÁS ESTRELLADO DE TODO EL PLANO**

🔴🔴 **`G46-4`, y es un defecto de instrumento, no del mundo: dos `WebSearch` sobre computación
confidencial en APAC devolvieron literalmente nada sobre el plano** —sólo regulación general de
IA en Japón, China e India—. **El canal `git`, con el mismo esfuerzo, devuelve 74 repositorios en
TRES organizaciones.** **Unidad declarada: REPOSITORIOS.**

| Organización | Repos | Pieza principal | ★ | Licencia | Último commit |
|---|---|---|---|---|---|
| `inclavare-containers` | 41 | `inclavare-containers/inclavare-containers` | 638 | Apache-2.0 | 🔴 2023-04-18 (`master`) |
| `openanolis` | 18 | `openanolis/confidential-ai` | 19 | Apache-2.0 | 2026-03-02 (`main`) |
| `occlum` | 15 | `occlum/occlum` | **1.533** | 🔴 **`NOASSERTION`** | 2026-02-05 (`master`) |
| `islet-project` (Samsung, Corea) | 10+ | `islet-project/islet` | 142 | Apache-2.0 | 2026-11-25 (`main`) |

- 🥇🥇🥇 **El dato que invierte el mapa que cualquiera dibujaría: `occlum/occlum` tiene 1.533★ —
  MÁS QUE NINGÚN OTRO REPOSITORIO DEL PLANO.** Más que el paraguas de CNCF (423★) y **28 veces más
  que el verificador del consorcio** (`veraison/services`, 54★). **Y es `NOASSERTION`.**
- 🥇🥇 **Y el dato que decide quién sostiene el plano, por commits y no por marca:
  `linux.alibaba.com` es el dominio de committer MÁS FRECUENTE de `confidential-containers/
  trustee` (1.025 de 2.134, 48,0 %) y de `guest-components` (917 de 2.391).** **El servicio de
  atestación del proyecto CNCF de contenedores confidenciales lo escribe, por volumen de commits,
  Alibaba.** Denominador declarado; dominio leído de `%ce` sobre historia completa.
- 🔵 **Japón aporta las dos piezas más pequeñas y más limpias de la cohorte:**
  `iisec-suzaki/optee-ra` (34★, **BSD-2-Clause 1.301 B / `2e43bcf3644d`**, último 2026-11-06,
  dominio modal `ricsec.co.jp`) y `acompany-develop/Humane-RAFW` (12★, **MIT por cláusula de
  concesión**, dominio modal `acompany-ac.com`). ⚠️ **El segundo lo marca la API `NOASSERTION` y
  la causa es CONCATENACIÓN: MIT propio + apéndice MIT de `cpp-httplib` vendorizado, 3.779 B.**
- 🔴 **El riesgo de la región, dicho con su denominador:** de las 4 piezas principales de arriba,
  **1 es `NOASSERTION`, 1 lleva 1.337 días parada** y `inclavare-containers/rats-tls` (51★, la
  pieza de TLS-con-atestación más citada del brazo) **no tiene fichero de licencia**.
  **APAC tiene las estrellas y el riesgo de licencia a la vez.**

**Oportunidad concreta para una cuenta APAC:** `islet-project/islet` (Apache-2.0, Arm CCA en
Rust) + `confidential-containers/trustee` + `kata-containers` — **todo Apache-2.0, nada que
dependa de `occlum` ni de `rats-tls`.** 🥇 **Y el argumento que convence a un comité técnico
local: el servicio de atestación que van a desplegar lo mantiene mayoritariamente un equipo de
su propia región, y eso se demuestra con `git log --format=%ce`, no con un informe.**

### Actualización del pase 47 (2026-12-15) — **APAC en el plano de la RAN abierta: la región que MÁS DESPLIEGA del mundo aporta el 2,6 % del código, y es la inversión más limpia que ha medido esta KB**

**Medido por canal `git`, unidad COMMITS, denominador 4.549:** **120 commits (2,6 %)** —
`samsung.com` + `partner.samsung.com` **71**, `hcl.com` 37, `gapps.ntust.edu.tw` 9 (Taiwán),
`chinamobile.com` 3, `iitbombay.org` 3.

**Y lo que dice el canal secundario sobre la MISMA región, que es lo contrario:**
- **Omdia sitúa a Japón como el mercado líder de vRAN abierta de APAC** (feb-2026). **Rakuten
  Mobile** es el pionero de O-RAN plenamente virtualizado; **NTT Docomo** ha adoptado O-RAN de
  forma amplia y puso en **operación comercial** la estación base open RAN multiproveedor de Nokia
  (sep-2026); **KDDI** despliega vRAN abierta y **SoftBank** muestra interés.
- **Rakuten Symphony fue seleccionada en abr-2026 para una subvención de METI** para
  demostraciones de Open RAN y RIC en **siete países del Sur Global**.
- **India, Indonesia, Corea del Sur y Vietnam están en fase de PRUEBAS**, con pocos despliegues
  comerciales a gran escala. **Omdia señala madurez e interoperabilidad como las barreras.**

> 🥇🥇 **LA INVERSIÓN, Y ES LA LÍNEA DE VENTA DEL PASE: la región que despliega la RAN abierta del
> mundo es la que menos la escribe. Japón —Rakuten, Docomo, KDDI— no aparece con un solo dominio
> corporativo en 4.549 commits de historia completa. El mayor operador de O-RAN del planeta
> consume el open source del consorcio y no lo commitea.**
> **Consecuencia operativa: en APAC el encargo NO es «contribuid upstream», es INTEGRACIÓN Y
> OPERACIÓN. Quien compra aquí compra horas de integración, y el dato lo demuestra.**

🔴 **Y la honestidad obligatoria: mi propia predicción sellada (P8) decía que APAC sería de las
regiones más fuertes del plano, posiblemente por delante de EMEA en código. Queda REFUTADA por
medición: 2,6 % frente a 30,1 %.** Se registra como refutada, no se suaviza.
⚠️ **Fracción ciega 22,8 % declarada**, de la que **17,8 % son `noreply` de plataforma**: una parte
del trabajo japonés podría estar ahí y ser invisible. **Por eso el 2,6 % es una COTA INFERIOR y se
publica como tal** (obligación 41), **no como «APAC no contribuye».**

### Actualización del pase 48 (2026-12-15) — **APAC en el plano del silicio abierto: la región que menos repositorios toca y más valor concentra por repositorio — y su contribución más portante la sitúa el HUSO HORARIO, no el correo**

**Cota inferior, canal dominio de correo: 6 de 30 repositorios · 18.417★ · 3 exclusivos**
(`XiangShan`, `NutShell`, `riscv-aosp`). **Por huso, macro-región Asia/Pacífico: 22–25 de 30
(ancho 10,0 %).** 🥇 **La diferencia entre «6» y «22–25» es exactamente el valor del par de
canales de §338: el dominio de correo no ve a la mayor parte de APAC.**

**Lo que el canal del correo SÍ ve:** `ict.ac.cn` + `mails.ucas.ac.cn` = **2.425 commits** del
Instituto de Tecnología Computacional de la Academia China de Ciencias, repartidos entre
`OpenXiangShan/XiangShan` (**7.470★ — el repositorio más estrellado de toda la cohorte**, 12.690
commits, **99,1 % en `+08:00`**, commit de hoy) y `OSCPU/NutShell` (1.569★).

🥇🥇 **Lo que el canal del correo NO ve, y es lo más importante de la región:
`riscv-software-src/opensbi` — el firmware supervisor por el que arranca TODO Linux sobre
RISC-V — tiene 2.256 de sus 2.343 commits (96,3 %) firmados por `anup@brainfault.org`, un `.org`
personal que ninguna regla de dominio puede situar. Los 2.256 están en `+05:30`, el único
desfase de media hora de uso masivo del planeta, que sólo usan India y Sri Lanka.** Y `+05:30`
aparece en **11 de los 30 repositorios** (337 commits en OpenROAD, 37 en CVA6, 22 en yosys, 10 en
Verilator…): **la contribución india está repartida por todo el plano y es invisible a un censo
de dominios.**
🔴 **Riesgo de bus declarado: la pieza por la que arranca todo RISC-V es 96,3 % una sola
persona.**

🔴 **La anomalía que hay que decirle a un cliente: `XUANTIE-RV/riscv-aosp`, el puerto de AOSP de
la división XuanTie de Alibaba, tiene 482★ y CUATRO commits en total**, con 3 *committers*,
entre 2023-07-27 y 2026-08-13. **Es una publicación, no un sistema** — exactamente el patrón que
el pase 73 de `travel` nombró: *lo que mantiene vivo un repositorio no es la firma, es que el
repositorio SEA el sistema que su dueño ejecuta*. 🥇 **Y el contraste está en la misma región:
la rama por defecto de XiangShan es `kunminghu-v3`, el nombre de una generación de silicio
(昆明湖). Una rama bautizada con el nombre del chip es, por sí sola, la señal *ex ante* de que el
repositorio ES el sistema.**

**Política, SECUNDARIA y marcada** (`G48-1`): el desarrollo de chips RISC-V figura como pilar del
**15.º Plan Quinquenal** chino para electrónica y TI (documento de septiembre, vía prensa); una
guía nacional redactada por **ocho organismos** para fomentar la adopción de RISC-V se reportó en
2025; **Zhejiang** publicó en enero de 2026 objetivos de producción doméstica que incluyen
«quinta generación de arquitectura RISC-V». 🔴 **Un supuesto mandato MIIT/CAC de “todo chip IoT
doméstico en RISC-V para 2027” aparece en UNA sola fuente secundaria y NO se pudo confirmar
contra documento oficial: se marca como NO VERIFICADO y no se cita como hecho.**
⚠️ **Una cifra de MCU que circula —“unos 800 millones de unidades RISC-V acumuladas hasta
principios de 2026” entre GigaDevice, Nuclei y otros— está peor sostenida que las de unidades de
SoC y se publica sólo como tal.**
### Actualización del pase 49 (2026-12-16) — **APAC en el plano del certificado: P6 ACIERTA en el signo, y el hueco de China es el más caro del pase**

🥇 **P6 sellaba «mayor despliegue, menor aportación permisiva». Acierta en lo que se pudo medir, y
lo que no se pudo medir se dice.**

**Lo que sí hay, con afiliación documentada:**
- **GMO GlobalSign** (Japón) amplió en **agosto de 2026** su herramienta de gestión de ciclo de vida
  **TLS Connect** a **APAC y Oriente Medio**, dirigida a **pymes**, tras lanzarla en abril para
  mercados occidentales. ⇒ **La respuesta de APAC al plano es de PRODUCTO DE PROVEEDOR, no de
  repositorio abierto** — que es exactamente el signo que sellé.
- **Cybertrust Japan** publica material técnico de automatización **basada en ACME** para renovación.
- **`andyzhshg/syno-acme`** (778★): guion para renovar certificados comodín en NAS Synology,
  **README en chino**. Es el **único** activo del censo con marca lingüística de la región, y es
  **una utilidad de consumo**, no infraestructura.

🔴 **EL HUECO MÁS CARO DEL PASE, DECLARADO ENTERO.** **No se localizó NINGÚN dato de adopción ni
NINGÚN instrumento regulatorio de China** sobre vida útil del certificado o automatización, pese a
que China tiene ecosistema propio de CA. **Unidad: instrumentos y repositorios. Denominador: cinco
búsquedas, ninguna en chino. Signo del error: NEGATIVO — subestima casi con seguridad.**
⚠️ **No se publica como «China no participa», que sería leer un instrumento roto como un cero.** Se
publica como **límite del instrumento**: *esta KB no buscó en chino y por eso no puede afirmar nada
sobre China en este plano.* 📌 **Y la lección de método se repite:** `media` p103 midió que una
consulta CJK se comporta como conjunción de unigramas con un suelo de contaminación del 30 %, así
que **buscar en chino aquí no era opcional, era la mitad del trabajo — y queda SIN HACER y FECHADO.**

##### Oportunidades — plano del certificado TLS · APAC

1. **Integración sobre producto de proveedor.** Donde el comprador ya tiene GMO GlobalSign o
   Cybertrust, el encargo **no es sustituir la CA** sino poner la capa de inventario y
   reconciliación permisiva encima (receta `P49-1`): **se integra, no se reemplaza.**
2. **El segmento pyme está explícitamente abierto por el propio proveedor**, que lo dice en su nota
   de agosto de 2026: es señal de demanda declarada, no inferida.
3. 🔴 **Deuda nominada para el pase siguiente:** repetir el censo de este plano **en chino y en
   japonés**. Hasta entonces, **APAC en este plano está medido con medio instrumento y así consta.**

### Actualización del pase 50 (2026-12-17) — **APAC en el plano del pasaporte digital de producto: la región NO está obligada, aporta DOS piezas de sustrato, y una de ellas estuvo a punto de atribuirse a North America**

**No hay mandato DPP en la región.** Lo que hay es **implementación de la norma AJENA**:

- 🥇 **[`JaewookByun/epcis`](https://github.com/JaewookByun/epcis)** (51★, **Apache-2.0** 11.348
  → `10.211 B / 3f59744f0215`, divergencia = apéndice relleno, **inerte**). Es **Oliot EPCIS**,
  del laboratorio Auto-ID de **KAIST (Corea del Sur)**. 🔴 **Su licencia dice `Copyright
  2012-2013 Aurelius LLC` ⇒ atribuir por el copyright lo habría mandado a EE. UU.**
- **[`shlee1223/untp4j`](https://github.com/shlee1223/untp4j)** (1★, **Apache-2.0**, ancla
  exacta): SDK Java del UN Transparency Protocol. ★1 y en plano.
- **[`YucongDuan/DIKWP-TrustPassport-OS`](https://github.com/YucongDuan/DIKWP-TrustPassport-OS)**
  (2★, Apache-2.0 ancla exacta). **Adyacente, no ESPR** — se marca y no se vende como DPP.

🔴 **EL HUECO MÁS CARO DEL PASE, Y ES EL MISMO QUE EL DEL PASE 49 (`G50-4`): NO SE BUSCÓ EN
CHINO NI EN JAPONÉS.** Esta KB **no puede afirmar nada** sobre China y Japón en este plano.
Unidad: repositorios distintos. Denominador: 333 (canal vocabulario de práctica). **Signo del
error: NEGATIVO** — la medición es una **cota inferior**. ⚠️ **Segundo pase consecutivo con
exactamente la misma carencia; se declara como DEUDA, no como resultado.**

⚠️ **Y el control intra-regional de esta región NO se corrió** (el presupuesto de controles
nativos se gastó en LATAM) ⇒ **este bloque es MÁS DÉBIL que el de EMEA y así se publica.**

### Actualización del pase 51 (2026-12-17) — **APAC en el plano de la custodia de la clave: la región aporta el SILICIO y el emulador, y es la única cuyo sustrato se identifica por el NOMBRE DEL DUEÑO sin inferir nada**

🔴 **Atribución por AFILIACIÓN ESCRITA EN EL REPO.** Aquí el caso es cómodo: **el dueño del
repositorio ES la empresa**, que es afiliación escrita, no inferencia.

| Pieza | Dueño | Licencia (POR BYTES) | ★ | Qué aporta al plano |
|---|---|---|---|---|
| [Samsung/ioter](https://github.com/Samsung/ioter) | Samsung (Corea del Sur) | BSD-3-Clause | 136 | **Emulador Matter/Thread**: prueba sin comprar aparatos |
| [AlexxIT/XiaomiGateway3](https://github.com/AlexxIT/XiaomiGateway3) | *el aparato* es de Xiaomi (China) | MIT | 2.822 | Ingeniería inversa de una pasarela comercial de la región |

⚠️ **La fila de Xiaomi se declara con su matiz, no redondeada: lo que es de APAC es el
DISPOSITIVO nombrado en el repo, no el autor** — `AlexxIT` no declara afiliación y **no se
atribuye** (`G51-3`). Es la distinción entre *el ecosistema de hardware de una región* y *el
domicilio de quien escribe el código*, y mezclarlas inflaría la región.

🥇 **Además, el escalón T2 entero descansa sobre silicio de la región**: ESP32/ESP8266 de
**Espressif** (Shanghái) y los nRF de Nordic, que es lo que hace que un nodo cueste 3 €. El
`esphome` de 12.301★ y los 4.137★ de `OpenMQTTGateway` **no existen sin ese silicio**, aunque sus
repositorios no declaren región.

🔴 **El cero de este pase, declarado con su debilidad:** **no se corrió control nativo
intrarregional** (ni en chino, ni en japonés, ni en coreano). El control nativo de este pase se
gastó entero en LATAM. ⇒ **la cobertura de APAC es MÁS DÉBIL que la de LATAM en este pase, y se
dice** (`G51-5`). Repetir la ley de `travel` p76 —que un cero obtenido en inglés es sospechoso—
obliga a declararlo, no a presumir cobertura.

📌 **Para un encargo en la región:** el emulador de Samsung quita la dependencia de hardware en
la fase de prueba; el silicio de Espressif fija el coste por nodo.
### Actualización del pase 52 (2026-12-17) — **APAC en el plano de la patente: aquí está el 75 % de las estrellas, y NO está del lado de leer el texto — está del lado de REDACTAR LA SOLICITUD**

**El canal, y es el hallazgo regional del pase:** CNIPA y KIPO **publican el texto** pero el
ecosistema abierto **no construye clientes ni bases de datos**: construye **agentes que escriben
solicitudes**. Es la región que inventa la clase **(L4) adquisición**.

| Repo | ★ | Licencia (bytes) | Qué fabrica | Atribución ESCRITA |
|---|---|---|---|---|
| [handsomestWei/patent-disclosure-skill](https://github.com/handsomestWei/patent-disclosure-skill) | **14.411** | MIT (1.070 B) | Escrito de invención chino + respuesta al examinador | README en chino, **CNIPA** nombrada |
| [7toCR/paper2patent](https://github.com/7toCR/paper2patent) | 790 | MIT | Paper → solicitud de patente china | README en chino |
| [ninehills/PatentWriterAgent](https://github.com/ninehills/PatentWriterAgent) | 584 | **AGPL-3.0** ⚠️ | Agente redactor | README en chino |
| [CNIPA/PatentDatabases](https://github.com/CNIPA/PatentDatabases) | 472 | GPL-3.0 | **La oficina china publicando** un censo mundial de bases de datos | **Es la oficina** |
| [illusionaireal/oh-my-patent](https://github.com/illusionaireal/oh-my-patent) | 125 | MIT | Plugin de patentes para agentes de código | README en chino |
| [PisenAILab/china-patent-figure-skill](https://github.com/PisenAILab/china-patent-figure-skill) | 103 | MIT | **STEP 3D → figuras conformes** a la forma exigida por CNIPA | README en chino |
| [patsnap/patent-literature-search-mcp](https://github.com/patsnap/patent-literature-search-mcp) | 90 | Apache-2.0 (11.357 B, §3) | MCP multi-oficina | PatSnap |
| [patsnap/PatentAgentBench](https://github.com/patsnap/PatentAgentBench) | 81 | MIT (1.064 B) | Banco de 8 tareas profesionales | PatSnap |
| [lsj4232/KR_PATENT_SKILL](https://github.com/lsj4232/KR_PATENT_SKILL) | 74 | MIT | 24 skills para el **변리사** coreano | «Korean patent drafting» escrito |
| [wukun2005-gif/patentExaminator](https://github.com/wukun2005-gif/patentExaminator) | 10 | MIT | Asiste el **examen sustantivo** (lado del examinador) | Bilingüe CN/EN |

🥇 **Y el caso que prueba que la oficina destino NO es la región del repo:**
[`Awakeniing/espacenet-cli`](https://github.com/Awakeniing/espacenet-cli) (3★, Apache-2.0 11.357 B)
es un CLI de **Espacenet, la oficina EUROPEA**, con **README en chino** que cita la metodología
**HKUDS** y el *EPO Fair Use charter*. 🔴 **Se atribuye a APAC por lo escrito en el repo, y la
oficina a la que apunta es de EMEA. Confundir una cosa con la otra es el fallo que la obligación
52 lleva dos pases midiendo.**

- **Adopción (secundaria):** IDC describe el paso de la experimentación a la **industrialización**;
  KPMG sitúa a la mayoría de empresas ASPAC **en fases tempranas** pese al giro a agentes autónomos.
- **Regulación:** aceleración real — **Corea del Sur y Vietnam** con marcos vinculantes basados en
  riesgo; **soberanía del dato** como criterio de compra.

📌 **Para un encargo en la región:** hay más sustrato agéntico aquí que en el resto del plano
junto, **pero el riesgo de licencia está concentrado**: `PatentWriterAgent` es **AGPL-3.0** y si se
ofrece como servicio **arrastra el servicio entero**. Las rutas permisivas son
`patent-disclosure-skill` y `oh-my-patent` (MIT) y `patent-literature-search-mcp` (Apache-2.0).

### Actualización del pase 53 (2026-12-19) — **APAC en el plano de la delegación: NO ENCONTRÉ NINGÚN ARTEFACTO ATRIBUIBLE, y eso se escribe como HUECO INFORMADO, no como cobertura**

- 🔴🔴 **HUECO DECLARADO, `G53-4`.** De las 10 filas de la cabeza del plano
  (`agents/top.md`, pase 53) **ninguna presenta evidencia EN EL REPO de procedencia APAC**.
  **Lo que NO hice y se dice:** no inferí región a partir de nombres de personas ni de la lengua del
  README — eso es exactamente la obligación 52 («la lengua no es la región») y el aviso del pase 52
  (`G52-2`). **`gh api users/{login}` sigue DENEGADO (12.º pase consecutivo), así que la ausencia es
  COTA SUPERIOR DE LO MEDIBLE, no ausencia real.** Signo del error: **subestima** la región.
- **Lo que sí se midió y no es del plano:** `agent identity in:name language:go` = **24**, y su
  cabeza es [`aws/eks-pod-identity-agent`](https://github.com/aws/eks-pod-identity-agent) (100★) y
  [`zalando-incubator/agentic-identity-broker`](https://github.com/zalando-incubator/agentic-identity-broker)
  (85★) — **NA y EMEA otra vez**, no APAC.
- **Regulación (secundaria, y es la región que MÁS legisla del plano):** **Corea del Sur** (*AI
  Framework Act*, que combina obligaciones con **apoyo a la adopción**: datos públicos y fondos de
  I+D) y **Vietnam** con marcos **vinculantes basados en riesgo**; 🔴 **la ley vietnamita es
  EXTRATERRITORIAL** — alcanza a «entidades domésticas **y empresas tecnológicas extranjeras** que
  participen en actividades de IA en Vietnam». **China** con reglas focalizadas; **Singapur** con
  consultas sobre IA en entidades financieras (transparencia, responsabilidad, supervisión del
  riesgo); y en **India** hay una medida que, según BSA, **podría frenar la adopción**.
- **Adopción (secundaria, cada una con su emisor):** **IDC** dice que la región entra en fase de
  **industrialización** tras la experimentación; **KPMG** (mediados de 2026) encuentra que **la
  mayoría sigue en fases tempranas** y que se está pasando de generativo básico a **agentes
  autónomos**; **Forrester** predice que la **soberanía** condicionará la infraestructura de IA en
  **la mitad** de las empresas.

📌 **Para un encargo en la región:** la **soberanía del dato** y la extraterritorialidad vietnamita
hacen que el **verificador offline** sea el argumento fuerte — `attestix` verifica un recibo de
delegación **sin llamar a ningún servicio**, que es justo lo que pide un cliente que no puede sacar
datos del país. **Pero la pieza habría que traerla de fuera: hoy la región no la escribe, o no
puedo probar que la escriba.**

### Actualización del pase 54 (2026-12-19) — **APAC en el plano del pago agéntico: aquí está el repositorio MÁS GRANDE de todo el plano, y 🔴 NO PUEDO ATRIBUÍRSELO A LA REGIÓN CON LOS INSTRUMENTOS DE ESTE ENTORNO — se declara como hueco de ATRIBUCIÓN, no de suministro**

- **La pieza:** [`juspay/hyperswitch`](https://github.com/juspay/hyperswitch) — **47.056★,
  Apache-2.0, Rust, PCI, auto-hospedable, empujada 2026-12-19 (hoy)**. **Es 6,8 veces la cabeza del
  protocolo** (`x402`, 6.877★) y **el cimiento más grande que esta KB ha medido en el plano.**
- 🔴 **Y aquí está el defecto propio del pase, declarado y no disimulado.** Quise titular «APAC
  aporta el mayor sustrato del plano» y **fui a buscar la evidencia EN EL REPO, como obliga esta KB
  desde que `gh api users/{login}` está DENEGADO (13.º pase consecutivo)**. **No la hay:** el
  `README.md` **no contiene** las cadenas `Bangalore`, `India` ni `Singapore`, y el `LICENSE` es un
  Apache-2.0 **sin línea de titular** que nombre a la empresa. **El único indicio dentro del repo es
  el nombre de la organización, `juspay`.** ⇒ 📌 **La atribución regional de la pieza más importante
  del plano NO ESTÁ ESTABLECIDA por evidencia de repositorio, y por eso NO se cuenta como punto de
  APAC.** Se registra como brecha `G54-3`.
- **Lo que SÍ es medible de la región, y es poco:** el cruce agéntico del riel asiático es ~cero.
  `upi agentic` = **5** y `agentic upi` = **5**; los genuinos (`5andeepNambiar/AgenticUPI`,
  `deeplearningera/Agentic-UPI`, `Shubham19-bit/agentic-upi-dispute-resolution`) son **todos 0★,
  todos `User` y todos sin licencia**. 🪤 **Y la cabeza de `upi agentic` ni siquiera es UPI**:
  es `JoahanMorales/upiixia-agentic-kit` (24★), porque **`upi` ⊂ `upiixia`**.
- **Regulación, con su cota:** la región **acelera y diverge** — marcos vinculantes basados en riesgo
  (Corea del Sur, Vietnam), reglas dirigidas (China), estrategia antes que ley (Japón); Singapur
  consulta sobre IA en entidades financieras. En septiembre de 2026, **Ant International, Mastercard
  y Visa** habrían empezado a trabajar en un marco común de interoperabilidad **KYA**. ⚠️ **Todo
  secundario, de despachos y prensa. Grado C. No se verificó contra fuente primaria.**
- 📌 **Lectura honesta de la región:** **APAC tiene el riel y probablemente el sustrato, y esta KB no
  puede PROBAR lo segundo desde este entorno.** Es un **hueco de instrumento**, y es distinto del
  hueco de suministro que fue APAC en el pase 53.

#### Pase 55 (2026-12-19) — **APAC en el plano del modelo firmado: aparece una CLASE QUE NO ESTABA EN MI LISTA — no firma ni aloja, VERIFICA LA AFIRMACIÓN DE APERTURA DE UN PROGRAMA DE ESTADO**

🥇 **La pieza:** `serithemage/korea-ai-foundation-model-verification` (**49★**, 🔴 **SIN FICHERO DE
LICENCIA**, creado **2026-01-04**, push 2026-10-12). **Comprueba si los cinco modelos fundacionales
nacionales de Corea —Upstage, NAVER, SKT, NC y LG— son REALMENTE abiertos**, es decir, si el modelo
que el programa público declara abierto lo es cuando vas a descargarlo.

⇒ 📌 **`55-P6` DISPARA y se cobra: predije para APAC «alojamiento e implementación a escala» y lo
que hay es AUDITORÍA DE UNA AFIRMACIÓN DE APERTURA. No es ninguna de mis cuatro clases
(herramienta/formato/alojamiento/verificador de firma): el objeto verificado no es un artefacto, es
una DECLARACIÓN POLÍTICA.** Se nombra la clase y **`55-P4` se cobra INCOMPLETA**, no se fuerza al
casillero.

🔴 **Y es la fila con la peor relación valor/embarcabilidad del pase: 49★, la tercera por estrellas
entre las piezas no-cabecera, y SIN LICENCIA ⇒ no se puede reutilizar en un entregable.** Lo
aprovechable es **el método**, no el código.

**El marco de la región, por país y sin promediar:** la **Ley Marco de IA de Corea** entra en vigor
en **enero de 2026** con obligaciones de gestión de riesgo para sistemas de alto impacto; **China**
mantiene el régimen más restrictivo, con deberes de **detectar y etiquetar contenido sintético**;
**Japón y Singapur** siguen en **marco voluntario**. Forrester sitúa a **Singapur, Australia, Nueva
Zelanda y Corea** por delante de la mayoría de países norteamericanos y europeos en **adopción
empresarial** — cifra de casa de análisis, citada como tal.

⚠️ **Hueco declarado (`G55-3`): la atribución regional de esta fila se apoya en el CONTENIDO del
repositorio (los cinco emisores coreanos, descripción en coreano), no en metadatos de ubicación,
porque `gh api users/{login}` sigue DENEGADO en este entorno — 14.º pase consecutivo.**

**Lo vendible en un encargo APAC:** verificación de que un modelo "abierto" de un programa público
**cumple lo que su licencia dice**, antes de construir sobre él. **Es trabajo de diligencia, y en
esta región tiene demanda porque los programas de Estado son los que publican.**

### Actualización del pase 56 (2026-12-19) — **APAC en el plano de la revocación: la región aporta el PAPER y el BANCO DE PRUEBAS, y es la única que mide la variable que al plano le falta — pero su aportación llega SIN FICHERO DE LICENCIA**

⚠️ **Atribución por contenido y por el nombre del evento citado en el repositorio, no por
metadatos** ⇒ **cota superior** (`G56-1`).

- 🥇 **La clase de APAC en este plano es ACADÉMICA, y es la tercera clase distinta en tres pases**
  (pase 54 plataforma · 55 auditoría de una afirmación de apertura · 56 **paper + banco de pruebas**).
  Las dos filas de `lifeiliu` son **artefacto y suplemento de un paper de `ictai2026`**, y
  `Quocthai23/agent-permission-revocation-lab` (✅ `MIT`) es un laboratorio de permisos.
- 🥇🥇 **Y la fila cabeza del plano entero mide justo lo que nadie mide:**
  [MHKhan50/agent-revocation-lag-benchmark](https://github.com/MHKhan50/agent-revocation-lag-benchmark)
  (**4★**, push **2026-12-18**) es un **banco de pruebas del RETARDO** de revocación. 🔴 **Y sale con
  `NOASSERTION`**, es decir: **la única pieza que mide la variable correcta es la que peor se puede
  reutilizar.**
- 🔴 **El patrón de licencia de la región se repite:** de las filas atribuibles a APAC, **una MIT y
  el resto sin fichero o `NOASSERTION`**. **Tercer pase consecutivo en que APAC aporta contenido de
  calidad con la higiene de licencia más baja del plano.**
- **Regulación, que aquí sí avanza y diverge:** marcos **vinculantes y basados en riesgo** en
  **Corea del Sur** (*AI Framework Act*, que combina obligaciones con apoyo a la adopción) y
  **Vietnam** (cuya ley **alcanza a empresas extranjeras**); reglas **dirigidas** en **China**.
  **Ninguna de las tres nombra la revocación de autoridad de agentes**, igual que el AI Act.
- **Adopción, con denominador:** KPMG sitúa **~25 %** en planificación estratégica y **26 %**
  escalando en toda la empresa; Confluent reporta **49 %** señalando infraestructura de datos en
  tiempo real insuficiente. ⚠️ **Y eso ÚLTIMO es la cota que importa para este plano: la revocación
  por lista exige consulta en tiempo real, y la mitad de la región dice no tenerla.**

### Actualización del pase 57 (2026-12-19) — **APAC en el plano del registro del AI Act: es la única región con una ley de IA VINCULANTE Y EN VIGOR, y tiene DOS repositorios**

**La asimetría que decide un encargo APAC.** Corea del Sur promulgó en **enero de 2026** su **Basic
Act on AI**, descrito por fuentes de despacho como **la primera ley de IA integral y jurídicamente
vinculante de la región**, con enfoque basado en riesgo — es decir: **mientras EMEA aplazaba su
calendario a 2027, APAC tenía una norma APLICÁNDOSE**. **Censo del plano para esa ley:
`ai basic act in:name` = **11** · `korea ai basic act in:name` = **2**.**
⇒ 🥇 **La región con el deber más vigente del mundo tiene prácticamente cero utillaje abierto para
cumplirlo.** No es un cero del instrumento: es el mismo patrón que §410 describe para el art. 19
europeo, **con el agravante de que aquí la sanción ya puede caer.**

**El resto del mapa regulatorio, con su clase de fuente** (todo de despacho y analista, **sin texto
primario**): Latham & Watkins agrupa la región en **tres** enfoques —marcos vinculantes basados en
riesgo (**Corea del Sur, Vietnam**), reglas dirigidas (**China**) y enfoque ligero—; **Singapur** se
apoya en los principios **FEAT** en guía sectorial y marcos voluntarios, no en ley vinculante;
**Japón** mantiene cumplimiento **voluntario**; **China** opera el marco más restrictivo sobre tres
leyes fundacionales.
🔴 **Hueco declarado (`G57-3`): no se buscó en chino, coreano ni japonés.** Dado que §415 demuestra
que el campo `in:name` **no admite no-ASCII**, un censo en esas escrituras **sería estructuralmente
cero y no mediría nada**: el hueco **no es subsanable con este instrumento**, y se declara como
límite, no como pendiente.

**Adopción.** Forrester: **Singapur, Australia, Nueva Zelanda y Corea del Sur** por delante de la
mayoría de países de NA y Europa en adopción empresarial. KPMG: **26 %** escalando en toda la
empresa; Confluent: **49 %** señala infraestructura de datos en tiempo real insuficiente (proveedor).
⚠️ **Esa última es la cota que importa aquí: un registro probatorio con plazo exige almacén duradero
y consultable, y la mitad de la región declara no tener la base.**

### Actualización del pase 58 (2026-12-19) — **APAC en el plano de la portabilidad: es la ÚNICA región con una pila alternativa COMPLETA de impulso estatal, y el censo de GitHub NO PUEDE VERLA porque vive en GitCode**

`58-P4` predijo «APAC = pila alternativa de impulso estatal» y **acierta**, pero el hallazgo no es la
predicción: es **por qué casi no se mide**.

**Lo declarado (clase de fuente: fabricante y prensa, no verificable desde aquí):** Huawei anunció en
**agosto de 2025** que abriría **CANN**, el *toolkit* de sus procesadores Ascend, explícitamente para
competir con CUDA; en **febrero de 2026** la prensa informó de que **las bibliotecas de operadores, de
comunicación, el *graph engine*, Ascend C y el runtime estaban ya publicados**, con **más de 60
clientes y socios** y **más de 420 operadores de alto rendimiento** construidos encima. En **HUAWEI
CONNECT 2026 (septiembre)** Huawei declaró que **el 61 % de los desarrolladores activos en CANN son
externos** y que Ascend está **soportado oficialmente como backend acelerador de PyTorch**.

🔴 **Y el hallazgo de instrumento, que es lo que esta KB puede afirmar de primera mano: NADA DE ESO
ESTÁ EN GITHUB. CANN se publicó en GitCode.** Medido:
`cann in:name` **22.238** con **0 de los 10 primeros por estrellas en el plano** (son `cannon.js`,
`CannerCMS`, `cannoli`…) · `ascend in:name` **13.640**, inseparable del verbo inglés ·
`ascend in:name cann` **43**.
⇒ 📌 **`G58-3`: un censo de GitHub subestima APAC en este plano por ARQUITECTURA DEL INSTRUMENTO, no
por falta de código.** Es la primera vez que esta KB localiza una capa entera **fuera del universo que
mide**, y **el signo del error se declara NEGATIVO**: lo que publico sobre APAC aquí es **una cota
inferior**, y no sé de qué tamaño.
⚠️ **Lo que NO se afirma:** que CANN esté «completo», que iguale a CUDA, ni el 61 %. **Son cifras de
fabricante.** Los analistas citados por la prensa esperaban **años** para igualar el ecosistema.

### Actualización del pase 59 (2026-12-19) — **APAC en el plano de la reescritura determinista: 0 de 22 filas atribuibles a un dueño APAC, y se publica como AUSENCIA DE EVIDENCIA, no como evidencia de ausencia**

🔴 **La cifra, con su denominador:** de las **22 filas** del sustrato medido hoy, **NINGUNA pudo
atribuirse a un dueño con sede declarada en APAC**. **Y la cota se dice antes que la conclusión:
`search/repositories` NO devuelve la localización del dueño**, y `repos/{owner}/{repo}` —que sí
devolvería más metadatos— **está bloqueado en esta sesión (403, `59-P8` confirmada)**. ⇒ **Lo medido
es que NO HAY EVIDENCIA de propiedad APAC en estas 22 filas, no que no exista.** Se registra como
hueco **`G59-3`**.

⚠️ **Esto CONFIRMA la predicción `59-P7` (APAC por debajo de EMEA) por la razón equivocada**, y se
dice: predije un plano «de Java empresarial y academia europea», pero **el instrumento no puede medir
la variable que la predicción nombra**. **Un acierto con el instrumento ciego es un acierto barato y
se contabiliza como PARCIAL.**

**Lo que sí es medible y es relevante para un encargo:** APAC es, según el 58, **la única región con
una pila alternativa completa de impulso estatal que el censo de GitHub NO PUEDE VER porque vive en
GitCode**. **La misma ceguera se aplica aquí**: un reescritor publicado en Gitee o GitCode sería
invisible a todas las cifras de esta sección. ⇒ 📌 **Dos pases seguidos midiendo la MISMA ceguera
estructural del instrumento sobre la MISMA región. Deja de ser anécdota: es un sesgo sistemático del
método de esta KB.**

**Regulación y adopción (fuente secundaria, declarada):** aceleración real del marco normativo, con
**Corea del Sur y Vietnam** citados como ejemplos de leyes vinculantes basadas en riesgo, y
**Singapur** consultando sobre uso de IA en entidades financieras; IDC describe el paso de la
experimentación a la **industrialización**. **Confluent: el 49 % de las empresas APAC señala
infraestructura insuficiente** para datos en tiempo real.

**Oportunidad concreta para un encargo APAC:** la región industrializa rápido y **sin la fricción de
licencia que domina NA y EMEA**, porque **el catálogo de Moderne no está en el centro de su pila**.
⇒ **Aquí la venta no es «te saco de Category X», es «te doy reescritura reproducible en CI»**:
`ast-grep` (MIT) + `rector` (MIT) + reglas propias, **sin dependencia de ningún licenciante único**.
**Y antes de afirmar cobertura regional, un encargo serio debe CENSAR GITCODE Y GITEE a mano**, cosa
que esta KB todavía no sabe hacer.


### Actualización del pase 60 (2026-12-19) — **APAC en el plano del olvido en los pesos: 🔴 la región NO SE PUEDE MEDIR, y el motivo no es que falte el dato sino que la VARIABLE no está definida**

**Se declara el hueco antes que cualquier cifra, porque el silencio se parece demasiado a la cobertura.**

🔴 **Dos instrumentos caídos, los dos verificados:** (1) **`users/{login}` devuelve 403** en esta
sesión —*«sessions are bound to their configured repositories»*—, de modo que **la ubicación declarada
del dueño es inaccesible**; era el instrumento con el que esta KB venía colocando dueños.
(2) **Se descargaron en crudo los `README.md` de las 10 cabezas del censo: 8 de 10 no contienen NINGUNA
pista de afiliación**, y las 2 que la contienen (`CMU`, `toronto`, `postech`) la contienen **dentro de
listas de papers de OTRA gente**, no del dueño.

🥇 **Y el hallazgo que lo convierte en algo más que una queja de herramienta: en este plano la región
del dueño NO ESTÁ BIEN DEFINIDA.** La cabeza del censo,
[tamlhp/awesome-machine-unlearning](https://github.com/tamlhp/awesome-machine-unlearning) (**985★**),
es de **Thanh Tam Nguyen**, autor de *A Survey of Machine Unlearning*, y su afiliación se lee
**Griffith University, Australia (APAC)** en la copia del repositorio institucional de Griffith y
**EPFL, Lausana, Suiza (EMEA)** en la ficha de la versión posterior del MISMO artículo; la lista de
coautores abarca a la vez Australia, **Hanoi University of Science and Technology** (Vietnam) y
Bremen (Alemania). ⇒ 📌 **En un plano ACADÉMICO la unidad «dueño» no tiene región: los investigadores
se mudan y coautoran entre regiones, y el mismo paper da dos respuestas.**

⇒ ⛔ **Por eso la predicción `60-P6` de mi propio sobre —«APAC ≥ EMEA, primer plano en 60 pases»—
NO SE COBRA Y NO SE DECLARA ACERTADA.** Atribuir por el aspecto de un nombre de usuario sería
exactamente la inferencia que esta KB prohíbe. **Queda como `G60-3`.**

**Lo único que SÍ se puede afirmar de APAC con fuente:** `sail-sg/closer-look-LLM-unlearning`
(**51★, sin fichero de licencia**) pertenece al laboratorio de Sea AI Lab, de identidad pública
singapurense, y es **crítica** de los métodos, no método. Y el contexto regional, medido:
**68 %** de las organizaciones Asia-Pacífico adopta o planea IA soberana, con la **residencia del dato**
como motivo principal; sólo el **37 %** de los despliegues productivos de 2025 alcanzó sus KPI;
**Corea del Sur** promulgó en enero de 2026 el primer estatuto de IA vinculante e integral de la región
y **Vietnam** su ley de IA el 1 de marzo de 2026. ⇒ **La residencia del dato es la puerta de entrada
comercial del plano en APAC: quien exige que el dato no salga, exige también poder sacarlo.**

### Actualización del pase 61 (2026-12-19) — **APAC en el plano de la clase de apertura: es la región que ENVÍA los pesos y la que APRIETA la licencia, y lo hace a la vez — la asimetría más grande del plano la pone su repositorio de 105.050★**

**La región domina el suministro:**
- **Qwen** acumulaba **más de 100.000 derivados en Hugging Face a marzo de 2026** *(informe de la
  comisión USCC; reserva: es un informe de política, no un recuento reproducible por mí).*
- **AI Singapore** eligió **Qwen** sobre **Llama** para su último modelo regional; **Malasia**
  anunció su ecosistema soberano sobre **DeepSeek**; **Rakuten AI 3.0** (programa **Geniac**, Japón)
  se construyó sobre **DeepSeek V3**.

**Y aprieta los términos al mismo tiempo:**
- 🥇🥇 **El caso medido, y es el mayor del plano entero:**
  [`deepseek-ai/DeepSeek-V3`](https://github.com/deepseek-ai/DeepSeek-V3), **105.050★**, campo de la
  plataforma **`MIT`** — y en el árbol hay **DOS** ficheros: `LICENSE-CODE` **MIT (1.064 B / 169
  palabras)** y **`LICENSE-MODEL` = `DEEPSEEK LICENSE AGREEMENT` (13.759 B / 2.140 palabras)**.
  **El de los pesos es 12,9× más largo que el del código, y es el que la plataforma no ve.**
- [`QwenLM/Qwen3`](https://github.com/QwenLM/Qwen3), **27.823★**, campo **`NONE`**: sin fichero en la
  raíz del repo de código. **Aquí el campo INFRA-declara.**
- [`pfnet/plamo-translate-cli`](https://github.com/pfnet/plamo-translate-cli) (Japón): **Apache-2.0
  en el código, *PLaMo Community License* en los pesos.**
- [`nocobase/nocobase`](https://github.com/nocobase/nocobase), **25.311★**, de **NOCOBASE PTE. LTD.
  (Singapur)**: `LICENSE.txt` de **8.592 B / 1.297 palabras**, un **`NocoBase License Agreement`**
  propietario con división Community/Commercial **fechado 2026-02-24**.
- 🔵 *Artificial Analysis* informa de que los laboratorios chinos punteros **retrasan cada vez más la
  publicación de pesos y endurecen los términos comerciales cuando los publican** *(análisis de
  sector; reserva: no he verificado su muestra).*

📌 **Lo que esto dice del plano:** **APAC es la prueba de que «abierto» y «permisivo» son ejes
distintos.** La región publica más pesos que nadie **y** produce la mayor densidad de licencias a
medida de esta KB. **Cuatro de los cinco casos de desacuerdo campo/fichero medidos este pase son
APAC.**

🔑 **Lo que decide un encargo APAC:** el modelo estará disponible y será bueno; **el riesgo no es
técnico, es el segundo fichero.** La regla operativa es simple y se puede escribir en el contrato:
**ningún peso de origen APAC entra en producción sin que alguien haya leído el fichero de licencia
de MODELO, que nunca es el que GitHub muestra.**

### Actualización del pase 62 (2026-12-19) — **APAC en el plano de la instrucción de agente: la región NO escribe el método y aun así tiene la CABEZA del censo por estrellas — 6.364★ con la descripción en chino, y es el 11 % del plano**

🥇 **Por primera vez en varios pases, APAC no es un hueco ni una atribución dudosa: es la cabeza
medible del plano.**

| Medición | Valor | Consulta / instrumento literal |
|---|---|---|
| Cabeza por ★ de `topic:agents-md` | **`deusyu/harness-engineering`, 6.364★, MIT, `archived=false`, `pushed_at` 2026-12-19** | `topic:agents-md`, `sort=stars` |
| Su descripción | **en chino** (*Harness Engineering（驭缰工程）中文学习档案*) | lectura directa del campo |
| Repos con descripción CJK en el top-100 del `topic` | **11 de 100 = 11 %** | detección de rangos Unicode CJK en código |
| Repos con marcador hispano en el mismo top-100 | **0 de 100** | mismo instrumento |
| Formato de fabricante APAC en el censo | **`QWEN.md` (Alibaba) = 7.040 ficheros** | `filename:QWEN.md` |

**Otras piezas CJK del top-100, con cifra:** `laolaoshiren/claude-code-skills-zh` (**946★**, MIT,
2026-12-18, colección de *skills* para Claude Code / Codex / Cursor / Gemini CLI) ·
`whitelonng/mancode` (**362★**) · `uucz/moyu` (**326★**, reglas anti-sobreingeniería) ·
`handsomeZR-netizen/mathmodel-skill` (**314★**, compañero de IA para concursos de modelización
matemática: CUMCM, MCM/ICM).

📌 **Lo que esto dice, y es una inversión limpia respecto de la regla regional de la flota:** en los
planos normativos de esta KB, APAC suele aportar *el paper* o *el banco de pruebas* y la cabeza se la
lleva North America. **Aquí el método es norteamericano y la ADOPCIÓN DOCUMENTADA es china.** La
razón plausible —y se marca como plausible, no como medida— es que `AGENTS.md` no exige
interlocución con ningún regulador ni con ningún consorcio: **es el plano con la barrera de entrada
más baja que ha medido esta KB, y las barreras bajas favorecen a la región con más desarrolladores.**

🔴 **Límite del instrumento, declarado con la misma fuerza que el hallazgo: la lengua de la
descripción NO es la región del dueño.** El pase 50 de esta KB ya corrigió exactamente esa
inferencia (*«la lengua NO es la región»*), y el 51 la vio fallar en sentido contrario. **Aquí se
publica el 11 % como SEÑAL DE LENGUA, explícitamente como *proxy*, porque el instrumento que daría
la atribución real —`gh api users/{login}`— está RECHAZADO en esta sesión** (*«sessions are bound to
their configured repositories»*). **Ningún repositorio de este apartado se cuenta como atribuido a
APAC con certeza.** Ver `G62-3`.

⚠️ **Contexto regulatorio regional, que NO toca este plano pero enmarca el encargo:** Corea tiene la
**AI Basic Act en vigor desde el 22 de enero de 2026** (obligaciones de gestión de riesgo sobre
sistemas de alto impacto); China tiene el marco más detallado, con las medidas de etiquetado de
contenido de IA **efectivas desde septiembre de 2025**; Japón mantiene un enfoque voluntario; India
pasó de la guía de noviembre de 2025 a **señalar en julio de 2026 que podría legislar**.
**Ninguno de los cuatro regula el fichero de instrucciones de un repositorio.**
### LATAM

> **Actualización del pase 10 (2026-11-23) — el estado legislativo, corregido por país.**
> **Brasil:** el **PL 2338/2023 pasó el Senado y NO es ley.** El voto en plenario de la Cámara de
> Diputados apuntado a fines de mayo de 2026 **se postergó**, y a comienzos de junio de 2026 no
> había informe de comisión ni votación. **Mientras tanto la LGPD y la ANPD son la base operativa
> real**, y una ley de **febrero de 2026 le dio a la ANPD estatus pleno de agencia reguladora**
> (autoridad técnica, administrativa y financiera). El texto del PL exige **evaluación de impacto
> algorítmico** para sistemas de alto riesgo y prohíbe los de riesgo "excesivo". Antecedente ya
> vigente y poco citado: el tribunal electoral emitió **catorce resoluciones** con restricciones
> de uso de IA para las elecciones de 2026.
> **Perú tiene la primera ley de IA promulgada de la región** (reglamento de la Ley 31814,
> septiembre de 2025). **Chile** tiene proyecto basado en riesgo en desarrollo. **Colombia y
> Argentina** operan con protección de datos general; Argentina sólo tiene lineamientos no
> vinculantes.
> **México:** las fuentes se contradicen —una dice que la Ley Federal para Regular la IA sigue en
> discusión en el Senado con aprobación esperada en 2026, otra dice que no hay legislación
> específica—. **Lo que sí está verificado: las reformas de 2026 son las primeras obligaciones
> vinculantes de IA en México** aun sin ley horizontal, su ley de datos incorpora **derecho de
> oposición al tratamiento automatizado que cause daño**, y el discurso oficial es de **soberanía
> tecnológica** (reducir dependencia de modelos extranjeros).
> **Patrón regional, y es la oportunidad:** las empresas proactivas **están adoptando los
> principios del AI Act europeo como estándar de facto**, anticipando la ley local. Significa que
> **el trabajo de cumplimiento hecho para un cliente EMEA se reutiliza en LATAM**, y que la capa
> faltante del pase 10 —identidad y autorización por llamada, con audit trail— es el entregable
> que sirve en las dos regiones. Brasil y México invierten además en **modelos soberanos con dato
> e idioma local**, lo que hace que el gateway permisivo de la tendencia 31 valga doble acá: deja
> enrutar a un modelo local sin reescribir la aplicación.


**Estado — el dato más honesto de la región, y es del BID, no de un proveedor.**
**En julio de 2026 el Banco Interamericano de Desarrollo reportó que ~80% de las empresas de
América Latina y el Caribe ya usan herramientas de IA, pero solo 23% reportó beneficios
económicos y apenas 6% un impacto significativo.** El BID identificó cuatro barreras:
**inversión, talento, infraestructura y gobernanza.**

Esa brecha —80% usando, 6% con impacto— **es la más ancha de las cuatro regiones** y es
exactamente el trabajo de una software factory regional: no introducir la IA, que ya entró,
sino **convertir uso en resultado**.

**Actualización 2026-11-23 — dos hechos nuevos de la última semana, y el primero es
infraestructura, no política:**

1. ⚠️ **El 2026-11-16 el Departamento de Comercio de EE.UU. emitió una regla interina que exige
   licencia para exportar chips de IA avanzados a Brasil y otros cuatro países.** Esto es de hace
   una semana y **toca directamente cualquier plan de capacidad de cómputo en Brasil**. Para
   Globant es a la vez riesgo (un cliente brasileño que planeaba GPU local puede quedar
   bloqueado) y oportunidad concreta: **el diseño que corre sobre open-weights y hardware
   disponible —Ollama/vLLM, cuantización, modelos chicos— deja de ser una preferencia de costo y
   pasa a ser una mitigación de riesgo de suministro.**
2. **El BID publicó el 2026-11-16 que una adopción amplia de IA podría elevar el PIB regional un
   **5.1% en una década**. En la misma línea de medición: **35% de los adultos de América Latina
   usaron IA generativa en 2025-2026, contra 43% en la Europa de la OCDE y 58% en EE.UU.** La
   brecha de uso individual es de ~23 puntos contra EE.UU.

**Brasil y la UE firmaron un acuerdo de regulación de IA y tecnología en junio de 2026** — lo que
refuerza que el expediente de cumplimiento europeo es un activo exportable desde la región, no
una carga.

**Regulación.** Fragmentada y mayormente siguiendo el modelo europeo basado en riesgo. Un
estudio de la Universidad de los Andes (2026) contabilizó **716 instrumentos, normas y
proyectos legislativos relacionados con IA en 23 países y territorios.**

- **Brasil** — el marco más avanzado; el proyecto crea un sistema de coordinación encabezado por la autoridad de protección de datos (**ANPD**)
- **Chile** — su ley de datos entra en vigor el **2026-12-01** (en ~10 días desde este ciclo)
- **Perú** — **la única ley de IA efectivamente promulgada de la región** (septiembre de 2025). Dato nuevo de este pase y sistemáticamente ausente de los resúmenes que empiezan por Brasil.
- **Brasil** — el **PL 2338/2023 fue aprobado por el Senado en diciembre de 2024 y sigue en la Cámara de Diputados**; una fuente de octubre de 2026 indica que la votación podría retomarse tras las elecciones. **Es decir: el marco "más avanzado" de la región sigue sin ser ley.** La LGPD ya otorga derecho a solicitar revisión de decisiones automatizadas, y ese derecho **ya es exigible hoy** — es el que efectivamente ata a un agente que decide sobre personas.
- **Argentina** — solo lineamientos no vinculantes. **Chile** — proyecto basado en riesgo aún en desarrollo (además de su ley de datos, abajo).
- **México** — **sin ley general de IA.** Las fuentes discrepan: una habla de un proyecto federal en discusión en el Senado con aprobación esperada en 2026, otra reporta reformas 2026 **sin** ley integral y varios proyectos sin aprobar. **La lectura conservadora —no hay ley— es la que esta KB usa.** Su ley de protección de datos renovada sí agrega derecho a objetar decisiones automatizadas. México además enfatiza explícitamente "soberanía tecnológica".
- **Brasil y Colombia** — la IA aplicada a **empleo** está clasificada como alto riesgo en los proyectos pendientes. Para Globant, eso toca directamente cualquier agente de reclutamiento, evaluación o asignación de personal.
- **Efecto extraterritorial del AI Act de la UE**: las empresas latinoamericanas que no certifiquen el cumplimiento de sus sistemas **pueden quedar excluidas de licitaciones y cadenas de suministro globales**. Fecha de cumplimiento principal citada: **2026-08-02**.

**Brecha medida, no narrada.** Las consultas `agente IA desarrollo software stars:>=20` y
`agentes programacion codigo stars:>=10` devuelven **cero repositorios**. **El ecosistema open
source de developer tooling no habla español.** Es la misma medición que arrojó el KB de travel
en este mismo repo, en el mismo día, con otra consulta: no es una peculiaridad del vertical.
Y `brasil OR brazil AI agent developer stars:>=100` devuelve PostHog, Nx y Onlook — colisión de
keyword, no evidencia de ecosistema local.

**Medición nueva y desagradable de este pase:** la consulta **`latam gpt stars:>=50` devuelve
cero repositorios.** Latam-GPT (liderado por CENIA, Chile) es la iniciativa regional más citada
en toda conversación sobre IA soberana latinoamericana, y **no hay código con 50 estrellas detrás
del nombre.** Eso no la invalida como política pública ni como esfuerzo de datos, pero **sí
significa que no es un punto de partida técnico**: una propuesta que la ofrezca como base de
implementación no tiene de dónde agarrarse. El contraste con APAC es el dato: ahí un laboratorio
académico publica 44k★ bajo MIT; acá la iniciativa bandera no tiene repo medible.

**Oportunidad para Globant — la más clara de las cuatro regiones, por tres razones concretas:**
1. **La brecha 80%→6% es un mandato de ejecución**, no de evangelización. El cliente ya compró
   herramientas y no ve retorno; eso es un diagnóstico, no una venta a frío.
2. **Ninguna de las cuatro barreras del BID es un problema de modelo.** Inversión, talento,
   infraestructura y gobernanza son precisamente los cuatro insumos que una software factory
   provee. El talento es el más agudo y el más defendible.
3. **El cumplimiento del AI Act europeo es urgente y exportable.** Un cliente latinoamericano
   que exporta software a la UE necesita el expediente de conformidad ya; el trabajo hecho para
   EMEA se reutiliza acá, y la fecha citada (2026-08-02) ya pasó.

**Advertencia de integridad sobre esta región:** dos páginas de "estado de la IA empresarial en
LATAM" consultadas este ciclo traían **cifras de plantilla sin rellenar**, y la familia de KBs
de este repo tiene registrado que las estadísticas de proveedor sobre LATAM **se contradicen
entre sí hasta 2:1**. Las cifras de arriba se limitan deliberadamente a BID, Universidad de los
Andes y textos normativos con fecha.

**Actualización 2026-11-23 (pase 7) — el dato que cambia la conversación: el idioma cuesta.**

**JPMorgan Private Bank mide que un request en español o portugués consume ~30–60% más tokens
que el mismo request en inglés.** No es calidad de modelo: es el tokenizador. Es el dato más
consecuente de este pase y es el único que **invierte** el argumento habitual sobre la región.

Lo que se acumula en contra:

| Dato | Medición | Fuente / cautela |
|------|----------|------------------|
| Costo por idioma | **+30–60% de tokens** para el mismo request en ES/PT | JPMorgan Private Bank. Sube costo **y** latencia |
| A dónde va el dinero | La suscripción y el cómputo los cobran proveedores globales: **el ingreso sale de la región** | Misma fuente |
| GPU local | Google Cloud São Paulo **sin GPU más allá de T4**; Azure **no publica precios de GPU** para Brazil South ni Mexico Central | Blog de proveedor. Implica que muchos equipos **alquilan capacidad afuera** |
| Herramientas en español | **0 repos** en cuatro pases consecutivos de búsquedas en español de este vertical | Medición propia, `search/repositories` |
| Gobernanza | **>2/3** de los adoptantes planea escalar en 12 meses, y **menos de 1 en 5** tiene marco formal de gobernanza de IA | RSM 2026. **La brecha ES la venta** |
| Productividad | IA podría sumar **1.9–2.3% anual** de productividad regional | WEF/McKinsey |

Lo que juega a favor:

- **El ROI de la dieta de tokens es estructuralmente mayor acá.** Si el ahorro de la capa 1
  (20–60% según contenido) se aplica sobre una base **30–60% más alta**, la misma receta que en
  North America es una optimización marginal, **en LATAM es el caso de negocio**. Ésta es la
  oportunidad nueva del pase y está lista para proponer: `compose/patterns.md` → **Receta 11**.
- **Modelo regional con economía propia:** la Linux Foundation reporta que **Sabiá-3** (Brasil)
  iguala performance de frontera a **~1/3–1/4 del costo por token** en tareas en portugués. El
  camino barato no es sólo comprimir: es comprimir **y** usar el modelo que tokeniza bien el
  idioma. (Informe de ~1 año: confirmar vigencia antes de cotizar.)
- **Infraestructura con fecha y monto:** Microsoft **$2.7B** en campus de São Paulo; AWS **$5B**
  en Querétaro, México; laboratorio de IA de Google en México **enero 2026**; **MeetKai Brasil**
  ganó en **junio 2026** la licitación "IA Soberana" de **SERPRO** para una plataforma nacional
  sobre hardware Nvidia; *AI Factory* en Monterrey con meta de **100 MW para 2030**.

**Contrapeso honesto, porque la región se sobrevende fácil:** hay reportes de que la inversión de
Nvidia fluye a Europa y Asia y que LATAM **no aparece en el pitch**, y hay cobertura del costo
social de los datacenters. Las cifras de costo laboral nearshore que circulan (US$75–110/hora)
vienen de blogs de vendors de nearshoring: **son material de marketing y así se registran.**

**Lectura de venta, concreta.** El pitch de LATAM dejó de ser "la región adopta IA" —que ya es
cierto y no diferencia— y pasa a ser aritmético: **el cliente de LATAM paga un sobreprecio de
30–60% por idioma que la mayoría no sabe que está pagando, y existen cuatro piezas permisivas que
lo recortan sin cambiar de modelo ni de proveedor.** Eso se mide antes y después con la misma
herramienta, en la factura del proveedor. Y se combina con lo que esta KB ya tenía: **menos de 1
en 5 tiene gobernanza formal**, así que el mismo gateway que mide el ahorro es el que produce la
evidencia de gobernanza. Dos entregables, una instalación.


#### Pase 8 — el dato más consecuente de la región: **el ranking global de embeddings no sirve acá**

El pase 7 midió que **un request en español o portugués consume ~30–60% más tokens** que el mismo
en inglés, y que eso convierte la dieta de tokens en el caso de negocio de la región. Este pase
encuentra **la otra mitad del mismo problema, y es peor porque es silenciosa**.

**El hallazgo:** el benchmark **MTEB-BR**, de portugués de Brasil, evalúa **93 modelos (73 de
pesos abiertos)** y reporta que **correlaciona sólo moderadamente con el leaderboard multilingüe
público de MTEB en HuggingFace** — al punto de que **un modelo que figura 3.º en el leaderboard
global queda 49.º en portugués de Brasil.**

**Por qué importa más que un detalle técnico:** elegir el modelo de embeddings mirando el ranking
global es el default de cualquier equipo. **En esta región ese default está activamente mal**, y
falla de la peor manera posible: no rompe nada, no tira error, simplemente **recupera el fragmento
equivocado**, y el agente responde con seguridad sobre el documento que no era. Es invisible sin
medición.

**Lo que las evaluaciones de 2026 sí encontraron, por idioma:**

| Idioma | Qué midió el estudio | Modelos que quedaron arriba |
|--------|---------------------|-----------------------------|
| Portugués (MTEB-PT) | 17 modelos abiertos y cerrados sobre una tajada de 14 datasets de MMTEB | `qwen3-embedding-0.6b`, las variantes fuertes de **E5**, `gte-multilingual-base` — **por encima de los modelos especializados en portugués orientados a STS** |
| Portugués de Brasil (MTEB-BR) | 93 modelos, 73 de pesos abiertos | Rankings **propios**, no derivables del leaderboard global |
| Español (MTEB Multilingual v2, estudio de robustez) | Tarea de recuperación en español | `bilingual-embedding-large` y `jina-embeddings-v3`; `Qwen3-Embedding-4B` como alternativa competitiva |

⚠️ **Nota de procedencia, explícita:** estos tres resultados provienen de **búsqueda web sobre
papers de 2026**, no de lectura directa de la fuente primaria. `arxiv.org` **no es alcanzable
desde el entorno de esta sesión** (está fuera de la política de red), así que **no se pudo
verificar el 3.º-vs-49.º contra el abstract**. Se registra como dato de segunda mano con su
limitación a la vista, no como medición propia. **Antes de usarlo en una propuesta, abrir los
papers** (MTEB-BR y MTEB-PT, ambos de 2026).

**La conclusión operativa, que sí es propia y no depende del número exacto:** en LATAM hay que
**medir la recuperación en el idioma del cliente antes de elegir el modelo de embeddings**, con
`embeddings-benchmark/mteb` (Apache-2.0) sobre el corpus real. Y el beneficio es doble, porque se
cruza con el pase 7: **recuperar mejor significa mandar menos fragmentos, y en una base de tokens
que ya es 30–60% más cara, cada fragmento ahorrado vale más acá que en cualquier otra región.**
Calidad y costo apuntan en la misma dirección — es el raro caso donde no hay que elegir.

**Adopción, con una tensión registrada y no resuelta:**

- El BID (mayo 2026) mide que **85% de las startups que no se dedican principalmente a IA ya usan
  herramientas de IA generativa**, y estima que la adopción podría elevar la productividad de la
  región en **1,9–2,3% anual**.
- BCG reporta que **85% de las empresas tecnológicas de Brasil ya corren agentes de IA en
  producción.**

⚠️ **Tensión explícita con la tendencia 13 de esta KB** (*"producción" es una palabra sin
definición compartida, y el rango es 8x*): un 85% de agentes en producción en Brasil **es más alto
que cualquier cifra de producción medida en North America o EMEA en esta misma KB**. O Brasil está
genuinamente adelante en este segmento, o "producción" significa algo más laxo en esa encuesta.
**No se resuelve acá**, y conviene no citar el 85% sin la definición al lado.

**Regulación:** el marco sigue fragmentado y **ningún país de la región tiene un régimen de IA
maduro y armonizado entre sectores**. Perú publicó el **reglamento de la Ley 31814 el 2025-09-09**.
**México sigue siendo el hueco grande: más de 60 iniciativas legislativas sobre IA desde 2020 y
ninguna aprobada.** Chile sigue siendo el polo articulador vía Latam-GPT — con la salvedad ya
medida en esta KB de que **no tiene repositorio con tracción**.

**Quinto pase consecutivo con cero resultados en español**, y ahora en el plano donde más duele:
`extraccion documentos IA stars:>=20` → **0**, `parser documentos español stars:>=10` → **0**,
`OCR español stars:>=50` → **0**. **El plano cuyo problema central es el idioma del documento no
tiene una sola herramienta que se describa en español.** Es, otra vez, el lugar donde lo que se
construya es diferencial y no commodity.

#### Actualización del pase 9 (2026-11-23) — una restricción nueva de infraestructura y un sexto cero

**El dato nuevo de la región no es de software: es de hardware, y es de la semana pasada.** El
**2026-11-16** el Bureau of Industry and Security del Departamento de Comercio de EE.UU. emitió una
**regla interina final que exige licencia para exportar, reexportar o transferir chips de IA
avanzados a Brasil**, junto con Indonesia, Malasia, Singapur y Tailandia, con **revisión caso por
caso**. ⚠️ **No es una prohibición**, y **las empresas con casa matriz en EE.UU. quedan exentas del
requisito de licencia si cumplen obligaciones de reporte**. La regla además **deroga formalmente la
AI Diffusion Rule** de la administración anterior. **Procedencia:** resúmenes de estudios jurídicos
y prensa especializada; **el texto del Federal Register no es alcanzable desde este entorno.**

**Por qué cambia la conversación con un cliente brasileño:** la planificación de capacidad de GPU
en Brasil pasa a tener un trámite con tiempo indeterminado en el medio. **Eso empuja exactamente
hacia donde esta KB ya venía empujando en LATAM:** modelos abiertos chicos corriendo local
(`ollama`, `vLLM`), compresión de contexto antes de enviar (pase 7) y **gasto de inferencia medido
y tope duro**, en vez de arquitecturas que asumen GPU disponible a demanda. **No es una tendencia
regulatoria de IA: es una restricción de cadena de suministro con efecto directo sobre la
arquitectura**, y conviene nombrarla antes de que la nombre el cliente.

**Adopción, con las fuentes a la vista y en desacuerdo:** el informe de la **Linux Foundation**
sobre impacto económico y laboral de la IA en Latinoamérica ubica a **México en 65% y Brasil en
46%** sobre una medida de uso; otras fuentes dan ~**47% de despliegue empresarial regional** con
Brasil a la cabeza y **Brasil, Chile y Uruguay como los únicos de la región en el top 50 global**.
**México arriba de Brasil contradice todo lo demás que esta KB registró**, y se deja sin resolver:
**son medidas distintas (uso individual vs despliegue empresarial), no versiones de la misma.**

**Regulación:** sin cambios de fondo. **Brasil sigue siendo el caso testigo** — el **PL 2.338/2023**
(enfoque basado en riesgo) fue aprobado por el Senado en diciembre de 2024 y **sigue en la Cámara
de Diputados**, así que el texto todavía puede cambiar. **México sigue sin ley de IA.** El patrón
regional que registran varias fuentes: **las empresas proactivas adoptan los principios del AI Act
europeo como estándar de facto**, a falta de norma local. **Para una compuerta de entrega eso es
una ventaja operativa: la política que se escribe para EMEA se reusa en LATAM casi tal cual.**

**Sexto pase consecutivo con cero resultados en español, ahora en el plano de entrega:**
`entrega continua agente stars:>=20` → **0**; `pruebas automaticas IA stars:>=20` → **0**;
`agente despliegue stars:>=10` → **0**; `cadena de suministro software stars:>=10` → **0**;
**`SBOM español stars:>=5` → 0**, con piso de cinco estrellas. **Seis pases, cuatro planos, cero
herramientas que se describan en español.** Y en este plano el detalle muerde distinto: **el
auditor que va a leer el expediente de cumplimiento sí habla español.**

#### Actualización del pase 11 (2026-11-23) — **el 67% ya desplegó y el 23% puede probarlo: la brecha regional tiene número propio**

**El dato de la región en este pase, y es el mejor que esta KB le encontró a LATAM.** Una cifra
de **BID (IDB) con McKinsey**: **67% de las grandes empresas de la región ya tiene al menos un
proyecto de IA en producción, y sólo 23% reporta impacto medible en métricas de negocio.**

**44 puntos de brecha entre desplegar y demostrar.** Es la versión latinoamericana de la
tendencia 34 (McKinsey global: escalamiento 27%→40%, EBIT plano en 37%) y **es más ancha acá**.
La consecuencia comercial es directa y poco intuitiva: **en LATAM el trabajo que se vende no es el
primer piloto —ya lo hicieron— sino la medición del que ya está corriendo.** Receta 17 (línea de
base) y receta 5 (piloto→producción, que arranca con DeepEval para tener un número antes de tocar
nada) son el entregable de entrada, no el upsell.

**Regulación: los dos mercados grandes siguen sin ley, por motivos distintos.**

| País | Estado a 2026-11 |
|------|------------------|
| **Brasil** | **PL 2338/2023** —el proyecto más desarrollado de la región— **aprobado por el Senado el 2024-12-10**, sigue **trabado en la Cámara de Diputados**, y la votación **podría esperar hasta después de las elecciones de octubre de 2026.** Brasil además **lanzó el primer sandbox regulatorio de IA de la región (2025)**: el país que no tiene ley tiene el mecanismo de experimentación |
| **México** | **Sin ley de IA dedicada.** La ley de protección de datos renovada **agrega el derecho a objetar decisiones automatizadas** —eso **sí** es exigible hoy y pega directo en cualquier agente que decida sobre una persona—. Hay un proyecto del Senado de **febrero de 2026** que crearía un regulador con clasificación por riesgo, **no votado**. El gobierno empuja explícitamente **"soberanía tecnológica"** para reducir dependencia de modelos extranjeros |

**Dónde está la oportunidad, y es la misma puerta por dos lados.** Brasil y México están invirtiendo
en **modelos entrenados con datos locales, en idiomas locales, bajo regulación local**. Eso es
demanda directa de **fine-tuning, evaluación en idioma y despliegue**, que es precisamente lo que
la tendencia 24 (el ranking global de embeddings no transfiere al idioma del cliente) y la
receta 14 convirtieron en método medible. **El derecho mexicano a objetar decisiones automatizadas
cierra el círculo: exige la superficie de human-in-the-loop** que la receta 7 y `plannotator`
cubren — no es un nice-to-have, es un requisito legal vigente.

> **Vacíos declarados de este pase en LATAM, y son tres:**
> 1. **No se encontró ningún repo open source de origen latinoamericano** en los planos medidos
>    este pase (decisión durante la ejecución, evaluación de skills). **Séptimo cero consecutivo.**
> 2. Las búsquedas **no devolvieron players regionales** de tooling de ingeniería con IA: los
>    nombres que aparecen son **estatales** (plan nacional y supercomputadora pública de México,
>    estrategia nacional de Brasil de 2022), no privados.
> 3. **Nada nuevo sobre Chile, Argentina, Colombia ni Perú** en este pase. Lo de Latam-GPT/CENIA
>    viene del ciclo 4 y **no fue re-verificado hoy.**


#### Pase 12 (2026-11-23) — el plano de legado: **el único plano donde LATAM tiene el problema *y* el talento, y cero software abierto**

- **Brasil, el núcleo:** fuentes de práctica citan la **Pesquisa FEBRABAN de Tecnologia Bancária
  2026 (Deloitte + FEBRABAN)** para afirmar que **la modernización del core se volvió práctica
  común** en el país en los últimos cinco años, empujada por **Pix, Open Finance y tiempo real**, y
  que el patrón recomendado es **Strangler Fig**: el legado se mantiene como *ledger* mientras las
  funciones nuevas van a la nube. **Inversión en tecnología de los bancos brasileños 2026: ~R$ 50,4
  mil millones.** ⚠️ **Todo esto es de blogs de proveedores de core banking citando la encuesta;
  no se pudo abrir la encuesta ni fuentes del Banco Central desde este entorno.**
- **Caixa Econômica Federal y Banco do Brasil** aparecen listados con **core en mainframe COBOL en
  producción**, sin anuncios oficiales de planes de migración. ⚠️ Fuente: sitios de carrera y
  formación, **no comunicados institucionales**.
- **El dato de talento, que es el que arma el caso:** la edad promedio de los programadores COBOL
  activos en Brasil se reporta **por encima de 55 años**, con poca reposición universitaria.
  ⚠️ Sin fuente primaria. **Pero la dirección coincide con el hallazgo de METI en Japón, medido por
  dos caminos independientes: el riesgo no es el código, es quién lo entiende.**
- **Contradicción registrada y NO resuelta:** una fuente dice que **~70%** de las transacciones
  financieras del mundo pasan por COBOL; otra dice **90%**. **Ninguna cita el origen. No se usa
  ninguna de las dos.** (El dato que sí tiene dueño es el de IBM, en la sección de North America.)
- **El cero que define la oportunidad:** `cobol agente español stars:>=5` → **0**;
  `legacy modernization portugues stars:>=1` → **0**; `cobol modernizacion stars:>=1` → **1**.
  **Séptimo pase consecutivo con cero en español**, y esta vez el plano es el que más duele:
  **el COBOL de la región está comentado y documentado en portugués y español, y el analista que
  queda también habla en portugués y español.**

**La oportunidad, en la forma en que la compra un banco de LATAM:** **cosecha de conocimiento antes
de la jubilación** — convertir lo que saben tres personas que se van en grafo consultable y
documentación verificable, **en el idioma del comentario del código**, antes de intentar cualquier
migración. Es más barato que un rewrite, no compite con los integradores instalados y **produce el
insumo que todo rewrite posterior necesita**. → **Receta 24.**

#### Pase 13 (2026-11-28) — accesibilidad: **la única región donde no pude establecer la línea de base, y eso es una brecha de cobertura, no de actividad**

> **Esto es lo que buscaba y no encontré, escrito como lo que es.** Corrí una búsqueda dirigida en
> español a los instrumentos concretos de la región (**NBR 17060** de Brasil, **Ley 26.653** de
> Argentina, normas mexicanas) y **no obtuve confirmación de ningún plazo de 2026 ni de 2027 en
> ninguno de los tres países**. **NBR 17060 no apareció en absoluto** en los resultados. En las
> otras tres regiones pude fechar el reloj; **en LATAM no**, y la diferencia es de **cobertura de
> mis fuentes**, no evidencia de que la región esté quieta — cuatro pases consecutivos de
> `retail-kb` encontraron a LATAM **adelantada** respecto de su narrativa, así que la hipótesis por
> defecto no debe ser "acá no pasa nada".
>
> **Lo que sí quedó establecido, con sus contradicciones a la vista:**
> **Argentina** — la **Ley 26.653** es el marco; alcanza al sector público y, según una fuente,
> también a privados que contratan con el Estado. Su base técnica **derivó con el tiempo**: una guía
> ONTI de 2011 apuntaba a WCAG 1.0, una disposición de 2014 adoptó **WCAG 2.0**, y una fuente de 2026
> (sitio de derechos del consumidor, **poco confiable**) afirma WCAG 2.1. **Contradicción de
> reglamentación: Decreto 656/2019 según una fuente, Decreto 614/2011 según otra.**
> **Brasil** — la **Lei 13.146/2015 (LBI)** es el instrumento. Un mapa legal sostiene que exige
> accesibilidad digital a sitios de gobierno **y a empresas de más de 100 empleados**: ese umbral
> **no está corroborado por ninguna otra fuente** y no debe citarse a un cliente todavía.
> **México** — las fuentes **nombran normas distintas**: una dice **NMX-I-270-NYCE-2022** (WCAG 2.1
> AA para dependencias federales), otra nombra **NOM-151**. **NOM-151 es de conservación de mensajes
> de datos y sellado de tiempo: es otro instrumento y no debe confundirse con accesibilidad.**
>
> **Trabajo concreto para el pase 14, con la fuente nombrada:** catálogo de **ABNT** para NBR 17060,
> **Infoleg** para el decreto reglamentario vigente de la Ley 26.653, y **DOF** para la norma
> mexicana aplicable. Son tres consultas a fuente primaria y cierran la única región que este pase
> no pudo fechar.
>
> **Y la oportunidad que no depende de resolver eso:** el patrón regional que esta KB ya registró en
> el pase 10 —las empresas proactivas de LATAM **adoptan el estándar europeo como de facto**
> anticipando la ley local— **aplica a la accesibilidad mejor que a casi cualquier otro plano**,
> porque el objetivo técnico es **el mismo WCAG 2.1/2.2 AA en las cuatro regiones**. El trabajo de
> conformidad hecho para un cliente EMEA bajo EN 301 549 **se reutiliza casi íntegro** en LATAM, sin
> esperar a que se fije el plazo local. **Es el plano con el mayor reuso transregional de los que
> midió esta KB.**


#### Pase 14 (2026-11-29) — gobierno del dato: **LATAM sí tiene substrato MIT vivo, en otra capa**

**Esto corrige el hallazgo por defecto de esta KB sobre la región.** El patrón habitual de trece
pases es "LATAM es el vacío mejor medido". **En este plano no lo es.** Existe un substrato de
autoría latinoamericana, **con licencia MIT, mantenido y con push de este mes**:

| Repo | ★ | Licencia | Último push | Qué es |
|---|---|---|---|---|
| [datosgobar/georef-ar-api](https://github.com/datosgobar/georef-ar-api) | 183 | **MIT** | 2026-11-25 | Normalización geográfica. **La pieza LATAM más estrellada y activa del plano** |
| [datosgobar/paquete-apertura-datos](https://github.com/datosgobar/paquete-apertura-datos) | 55 | NOASSERTION | 2026-11-14 | Empaquetado de apertura de datos |
| [datosgobar/portal-andino](https://github.com/datosgobar/portal-andino) | 52 | **MIT** | 2025-10-08 | Distribución argentina de CKAN. **Parada hace 13 meses**: se mira, no se hereda |
| [datosgobar/series-tiempo-ar-api](https://github.com/datosgobar/series-tiempo-ar-api) | 41 | **MIT** | 2026-10-19 | API de series de tiempo |
| [datosgobar/data-cleaner](https://github.com/datosgobar/data-cleaner) | 32 | **MIT** | 2026-10-26 | Limpieza de dato **con reglas en español** |
| [datosgobar/datos.gob.ar](https://github.com/datosgobar/datos.gob.ar) | 38 | AGPL-3.0 | **2018-03-18** | El portal nacional. **Muerto hace más de ocho años** |

`org:datosgobar` = **102 repos**; `org:dadosgovbr` = **11**. **Pero la capa es otra.** Lo que
existe en LATAM es substrato de **publicación** de dato abierto (portales, geo, series, limpieza),
**no de gobierno** (linaje, contrato, catálogo). Y el autor es **una oficina de gobierno, no una
empresa**: la oferta comercial del plano en la región es cero.

**La medición que lo prueba, y es el hueco mejor definido:** `calidad de datos` = **1.542** y
`qualidade de dados` = **1.442** —volumen comparable al inglés— frente a **`linaje de datos` = 19**
y **`linhagem de dados` = 34** (TREND 50). **La calidad se dice en español y portugués; el linaje
no.** Es justo el término que pide la norma cuando pregunta de dónde salió un dato: hay que
**escribir** el glosario, no traducirlo.

**Postura regulatoria, y hay un reloj corriendo (secundarias; la fecha de la ley chilena es el dato
más accionable del pase):**

- **Chile**: la **Ley 21.719** de protección de datos **entra en vigor el 1 de diciembre de 2026**
  — **dos días después de este pase**. El proyecto de ley de IA sigue en el Congreso, y el Consejo
  para la Transparencia advirtió contra regulación "excesiva o prematura". Chile lidera la región en
  preparación (**39º** global en el índice de AI Readiness; Brasil **65º**) y CENIA publicó
  **Latam-GPT** en febrero, modelo abierto entrenado con datos de la región.
- **Brasil**: el marco general de IA sigue **en comisión especial de la Cámara, sin fecha de
  votación confirmada**, con una propuesta asociada que haría de la **ANPD el regulador de IA por
  defecto** junto a los sectoriales.
- **Patrón regional**: el enfoque **sigue el modelo europeo**, adaptando plantillas de la UE a las
  autoridades de protección locales.

**Qué vender aquí, en consecuencia.** La entrada en vigor de la ley chilena en dos días es una
obligación **con fecha, sujeto y autoridad** — y la pregunta que genera (¿de dónde salió este dato
y quién lo tocó?) **se contesta con linaje y contrato, que son Apache-2.0 y MIT y se entregan sin
condiciones** (P37, P38). Es el único caso del pase donde hay **obligado con nombre y reloj**, así
que por la regla del pagador (P33) **es oportunidad y no hueco** — a diferencia del 60% de Gartner,
que no se pudo verificar en fuente primaria. La receta de portal público (P40) parte de CKAN con el
AGPL declarado y de las piezas MIT de `datosgobar`, que son **el único código del plano escrito en
la región y todavía vivo**.


#### Pase 15 (2026-11-29) — PQC: **LATAM por delante de su narrativa por SEXTA vez, y esta vez por delante de EMEA**

> **Confianza:** secundaria (`www.gov.br` no resuelve en esta sesión), pero **la página del propio
> regulador apareció en resultados** y los identificadores normativos son nombrados y numerados por
> ≥3 fuentes brasileñas concordantes, incluida la ANCD.

**Brasil ya PUSO PQC EN PRODUCCIÓN, y eso invierte el relato por completo:**

- **Instrução Normativa ITI nº 35, de 30 de enero de 2026** — implementó algoritmos post-cuánticos
  **en los servicios de la ICP-Brasil, incluida la firma avanzada de gov.br**.
- **`DOC-ICP-01.01` v.6.0** incorporó **ML-DSA y ML-KEM** a los estándares de la ICP-Brasil.
- **Portaria nº 38, de 16 de junio de 2026** (DOU 2026-06-26) creó el **GTT-PQC/ICP-Brasil**, con
  entregables nombrados: **diagnóstico de riesgo cuántico, plan de migración con cronograma,
  propuesta de actualización normativa y estrategia híbrida clásico/post-cuántico**.
- **Matiz que las fuentes brasileñas señalan ellas mismas y hay que respetar:** crear el grupo **no
  equivale** a la migración completa de la ICP-Brasil; sus resultados alimentan decisiones
  normativas **futuras**.

**El contraste que debería cambiar cómo se prioriza esta región:** mientras el **primer hito de la UE
está a 32 días y sólo pide que los Estados miembros redacten inventarios**, **Brasil metió ML-KEM y
ML-DSA en una PKI nacional hace diez meses**, con instrumento normativo numerado y fechado. En este
plano **LATAM no va por detrás de EMEA: va por delante.** Es la **sexta vez consecutiva** que esta red
de KBs encuentra a LATAM adelantada a su narrativa, así que **la hipótesis por defecto «allí no pasa
nada» debe considerarse refutada y dejar de usarse como supuesto de trabajo.**

**México — sin obligación fechada, pero con movimiento institucional:** un estudio académico regional
indica que **México aún no ha desarrollado estrategia nacional** en la materia; *Expansión*
(2026-10-20) reporta la creación de un **Consejo Consultivo** de cómputo cuántico que vigilará la
seguridad de la industria. La recomendación operativa que circula (vía IQSEC, proveedor) es la de
siempre: **empezar por el inventario de algoritmos, llaves y certificados**. **No hay fecha
obligatoria que vender.**

**Chile, Colombia y Argentina — BRECHA DE COBERTURA DECLARADA, NO BAJA ACTIVIDAD.** Una búsqueda
dirigida en español y portugués sobre política cuántica/post-cuántica **no devolvió NADA** para Chile
ni Colombia, y nada para Argentina en este plano. **Eso es un hueco de mi medición, no una ausencia
comprobada** — y es relevante porque esta misma KB registra a Chile como líder regional de IA
(Latam-GPT). **Trabajo nombrado para el próximo pase: CSIRT de Chile, MinTIC de Colombia y los
instrumentos del ITI brasileño leídos en el DOU directamente.**

**Oportunidad LATAM:** Brasil es el **único caso del mundo, entre los medidos en este pase, donde un
regulador nacional ya emitió el instrumento Y ya desplegó los algoritmos en un servicio ciudadano
masivo**. Eso convierte a la ICP-Brasil en **referencia de implantación citable ante reguladores de
otras regiones** — un activo de credibilidad que no se compra, y que el estudio puede usar en una
conversación EMEA o APAC donde todavía todo es hoja de ruta.


#### Pase 16 (2026-11-30) — i18n/l10n: **la región donde el corpus se está construyendo A MANO, y con una ley detrás**

**Paraguay es el caso más instructivo del plano y no aparece en ningún ranking.** La **Ley 4251/10
«De Lenguas»** sostiene un trabajo administrativo continuo y fechado: la **Secretaría de Políticas
Lingüísticas (SPL)** entregó en **marzo de 2026** la traducción al **guaraní** de la *Guía
institucional digital para proveedores del Estado* (contratación pública) y del organigrama de la
agencia de seguridad viaria, y en **mayo de 2026** la de misión, visión, política de control interno
y valores de la **Procuraduría General de la República**. El guaraní es cooficial y **lo habla la
mayoría de la población**: no es una lengua testimonial en un formulario.

**Y el dato que conecta con la ley de la red de esta KB:** el proyecto **GuaraníA** (CIDIT) **convocó
voluntarios** para traducir texto del castellano al guaraní **con el fin explícito de que las
herramientas digitales manejen la lengua con naturalidad** —la convocatoria cerró el **31 de
marzo**—. Es decir: **el corpus que falta se está generando por trabajo voluntario coordinado por el
Estado**, no por una empresa. Encaja exactamente con el mecanismo que el p15 formuló: **se abre lo
amortizable**. Un corpus de guaraní **se amortiza entre todos los hablantes de guaraní**, así que se
abre; una memoria de traducción de marca no se amortiza con nadie, así que no existe abierta.
Precedentes de software libre en la lengua: **Mageia** ofrece localización al guaraní **desde 2005**,
hay diccionario de **LibreOffice/OpenOffice** hecho por voluntarios, y **Google Translate** añadió
guaraní en **2022**.

**México: el diagnóstico lo escribió el propio Congreso.** Un documento de la **Gaceta Parlamentaria
(2026-06-29)** sostiene que la legislación sobre lenguas indígenas **no ha seguido el ritmo de la
digitalización** y que a la ley *«le faltan desarrollos reglamentarios suficientes para una
aplicación uniforme, sistemática y verificable»*. **Es una autocrítica legislativa, que vale más que
un informe de proveedor:** nombra el hueco —falta de reglamento verificable— sin que haya que
inferirlo. Para un estudio: en México **no hay fecha obligatoria que citar**, y conviene no
inventarla.

**La oportunidad real de LATAM en este plano, y no es traducir al español.** Toda la región
«ya está en español», y por eso el plano parece vacío. Lo que **sí** hay es:

1. **Variante y registro**, no idioma: el es-MX, es-AR, es-CO y el pt-BR difieren en tratamiento
   (*tú/vos/usted*), terminología financiera y formato. **CLDR y ICU modelan esto y casi nadie lo
   usa**: el 90% de los productos despliega un único `es` y acepta el coste.
2. **Lenguas cooficiales e indígenas como requisito del sector público**, con Paraguay como el
   caso con instrumento legal y trabajo administrativo verificable en 2026.
3. **La asimetría que esta KB ya midió cuatro veces** (tendencias 18/19/34/50): la documentación
   técnica, el linaje del dato y los contratos de datos **no se escriben en español ni en
   portugués**. Eso es trabajo de localización **hacia dentro** del cliente, no hacia su mercado.

> **Hueco declarado explícitamente, porque el silencio se confunde con cobertura:** se buscó en
> español y portugués y **NO se encontró** *(a)* ningún estándar o guía de **«español neutro»** para
> localización de software con respaldo institucional, y *(b)* **nada** sobre política de
> localización, lenguas indígenas en servicios digitales o herramienta abierta en **Chile, Colombia
> ni Argentina** en este plano. **Es un hueco de mi medición, no una ausencia medida**, y pesa
> porque esta misma KB registra a Chile como referente regional de IA (Latam-GPT). Trabajo nombrado
> para el próximo pase: el INALI mexicano, el Ministerio de Culturas de Bolivia (36 lenguas
> oficiales) y la Secretaría de Políticas Lingüísticas paraguaya leída en su propio sitio.

#### Pase 17 (2026-11-30) — el aviso: **LATAM tiene el reloj MÁS CORTO del mundo y cero herramienta, y el deber que falta no es el de incidente sino el de vulnerabilidad**

**El dato que reordena la región en este plano, y contradice la narrativa por séptima vez en esta
KB: Chile tiene el plazo de notificación más corto que se midió en CUALQUIER región de este pase.**
La **Ley 21.663** —**la primera ley específica de ciberseguridad de LATAM**, en vigor desde **marzo de
2025**— crea el **CSIRT Nacional** en sus **artículos 24 a 31** y exige reportar alertas de
**servicios esenciales al CSIRT en 3 HORAS**. Comparación directa con lo medido este pase: **Chile
3 h < India 6 h < Australia 12 h < UE 24 h < China 48 h**. **La región que todos asumen rezagada tiene
el reloj más agresivo del mundo.**

**Brasil tiene plazo, y es de OTRA cosa — la distinción decide a quién se le vende.** La
**Resolução CD/ANPD nº 15/2024** fija **3 días hábiles** para comunicar a la ANPD, contados **desde el
conocimiento, por el controlador, de que el incidente afectó datos personales** y no desde la fecha
del incidente; **20 días hábiles** para complementar la información; registro interno obligatorio
**mínimo 5 años** incluso sin deber de notificar; y **plazo doble (6 días hábiles) para agentes de
pequeño porte**. ⚠️ **Conflicto registrado y NO resuelto:** una fuente dice **2 días hábiles** como
recomendación y otra **72 horas**; ambas chocan con los 3 días hábiles de la mayoría. **Y la
distinción que importa: esto es DATO PERSONAL, no VULNERABILIDAD.** Un cliente brasileño que cumple
la ANPD **no tiene cubierto nada** del deber tipo art. 14, porque ese deber **no existe** en su
jurisdicción.

> 🔴 **EL HUECO REGULATORIO, Y ESTÁ CONFIRMADO POR LA RECOMENDACIÓN MISMA QUE PIDE LLENARLO.** Un
> documento de **EU CyberNet** sobre ciberseguridad en América Latina **recomienda** *«activar
> mecanismos de divulgación coordinada de vulnerabilidades (CVD/VDP) con **safe harbor nacional**,
> lineamientos para pruebas autorizadas, plazos y canales estandarizados»*. **Que un organismo lo
> recomiende en 2026 es la prueba de que no existe.** No se encontró política de divulgación
> coordinada para **Chile, Colombia ni México**. Es decir: **la región legisló el deber de reportar
> el INCIDENTE y no legisló cómo se RECIBE una vulnerabilidad.** Son los dos lados del plano, y LATAM
> tiene uno solo.

**Lo poco que hay del resto, con la calidad de la fuente dicha.** **México:** la Política Nacional de
Ciberseguridad de 2017 estaría en actualización y **sin obligaciones formales por ley para entidades
subnacionales** — *fuente de baja calidad, marcada como tal, verificar*. **Colombia:** no se encontró
política de divulgación coordinada; sólo aparece un **plazo de notificación de 6 horas en una guía
comercial**, **sin respaldo normativo localizado ⇒ no verificado**.

> 🔴 **LA OFERTA ABIERTA DE LA REGIÓN EN ESTE PLANO ES CERO, Y ES UN CERO LIMPIO.** De los 43
> repositorios resueltos y verificados en este pase, **ninguno tiene autoría ni origen
> latinoamericano**. No hay cliente del CSIRT chileno, no hay herramienta de expediente para la ANPD
> en su dimensión de vulnerabilidad, no hay implementación regional de CSAF. **Contrasta de frente
> con el plano fiscal del KB travel (donde Brasil tenía la capa OSS más fuerte del mundo, por mandatar
> desde 2008) y con el plano EPR de retail p10 (donde LATAM lideraba en ley Y en herramienta). Aquí
> lidera en PLAZO y no tiene nada construido.**

> **Oportunidad Globant en LATAM, y es la más defendible del pase porque nace de una asimetría
> medida.** *(a)* **El reloj de 3 horas de Chile no se cumple con proceso humano**: es el único plazo
> del pase que **obliga** a automatización de detección→clasificación→notificación, y no hay producto
> abierto que lo haga. Es un entregable de arquitectura, no de consultoría. *(b)* **El *safe harbor*
> hay que escribirlo en el CONTRATO, no esperarlo de la ley**: como no existe marco nacional de CVD,
> un programa de recepción de vulnerabilidades en Chile, Colombia o México se sostiene sobre términos
> privados — y esos términos **ya están redactados y son dominio público**:
> [disclose/dioterms](https://github.com/disclose/dioterms) (**CC0-1.0**, 77 ★). **Traducirlos y
> adaptarlos a jurisdicción local es trabajo facturable con insumo gratuito y sin obligación de
> atribución.** *(c)* La capa de consumo es Apache-2.0 y se despliega igual que en cualquier región;
> **lo que no se puede importar es el expediente, porque el deber es distinto.**
>
> **Hueco declarado para el próximo pase:** no se leyeron fuentes primarias — **el texto de la Ley
> 21.663 en el Diario Oficial de Chile, la Resolução CD/ANPD nº 15/2024 en el DOU, ni los documentos
> del CSIRT colombiano**. **Regla alcanzada por cuarto plano de cumplimiento consecutivo de la flota:
> no citar plazo, porcentaje ni fecha de vigencia sin leer el diario oficial.** Y Argentina, Perú y
> Uruguay **no se buscaron** en este plano.


#### Pase 18 (2026-12-01) — el plano de la salida: **el derecho existe, el reglamento que lo hace operable NO, y el regulador ya está juntando las quejas**

**Este es el caso LATAM más limpio de los 18 pases y no por el volumen sino por la forma del
hueco.** El Art. 18 de la LGPD brasileña **ya concede el derecho de portabilidad** — el titular puede
pedir la portabilidad a otro proveedor y el controlador debe entregar los datos en formato
estructurado y de uso común que permita moverlos a otro controlador. Pero el propio texto lo concede
**"de acuerdo con la reglamentación de la ANPD"**, y **no se encontró un reglamento de portabilidad
de la ANPD dedicado, ni en 2026 ni antes.** Se buscó explícitamente (`Brazil LGPD data portability
ANPD regulation 2026 portabilidade dados`) y lo que hay es el derecho sin su formato.

**Y el regulador ya sabe que duele:** la ANPD publicó el **2025-12-24** su **Mapa de Temas
Prioritarios de Fiscalización 2026-2027**, cuyas prioridades **incluyen los derechos del titular**, y
una fuente consultada indica que **el regulador ha recibido numerosas quejas sobre portabilidad**.
Esa es la secuencia que hace facturable el trabajo: **derecho vigente + reglamento ausente + quejas
acumuladas + prioridad de fiscalización declarada.** No hay que convencer a nadie de que el problema
existe; hay que llegar antes de que salga el formato.

**Cambio institucional del año, y no es cosmético:** la **Ley 15.352/2026 convirtió a la ANPD de
*Autoridad* en *Agencia* Nacional de Protección de Datos**, conservando la sigla. Una agencia
reguladora tiene otro músculo normativo y sancionador que una autoridad: **es precisamente el tipo
de cuerpo que emite el reglamento que hoy falta.** Y el **2026-01-26** la UE y Brasil adoptaron
**decisiones de adecuación mutuas** vía **Resolución CD/ANPD 32/2026**; las transferencias fuera de
Brasil requieren cláusulas estándar de la ANPD desde el **2025-08-23**.

**La consecuencia de arquitectura, y es la oportunidad:** con adecuación mutua UE-Brasil vigente y
un derecho de portabilidad brasileño pendiente de formato, **el formato europeo es el candidato
natural a ser el que se adopte o se imite.** Quien implemente hoy el protocolo de dataspace
Apache-2.0 que EMEA ya tiene vivo está construyendo, con un año de ventaja, la pieza que la ANPD
todavía no ha especificado — y lo hace sobre un puente de adecuación que ya existe. **Es el único
trabajo de este plano que se puede empezar antes de que exista la norma sin riesgo de construir
contra ella.**

**Dimensión del comprador:** una encuesta del BID Lab (mayo-2026) halló que **el 85 % de las startups
cuyo negocio central NO es IA ya usan herramientas de IA generativa**. El WEF estima que la adopción
de IA en América Latina podría elevar la productividad **1,9–2,3 % anual** y señala que los casos
faro están **concentrados en el sector financiero**. Los hiperescaladores están construyendo:
AWS, Microsoft y Google expanden centros de datos regionales en Argentina, Brasil y México — **lo
cual es exactamente lo que hace material el Art. 29 europeo en una entrega LATAM de cliente
multinacional: la infraestructura nueva es dónde se decide el lock-in de los próximos diez años.**
Barreras citadas por UBS: brechas de infraestructura, costos de implementación, retención de talento
e incertidumbre regulatoria.

**Regulación de IA, para no sobrevender:** Baker McKenzie es explícito — **ningún país
latinoamericano tiene hoy un régimen de IA plenamente maduro y armonizado en todos los sectores.**
Perú es el más avanzado (reglamento de la Ley 31814 publicado en septiembre-2025). México lleva
**más de 60 propuestas legislativas de IA desde 2020, ninguna aprobada**. Chile emerge como líder
regional habiendo lanzado Latam-GPT. **La IBA sostiene que América Latina sigue el modelo de la UE**
— lo que refuerza la lectura de arriba: **construir al formato europeo es la apuesta de menor riesgo
regulatorio en LATAM.** **NO CITABLE:** no se encontró actualización de estado 2026 de los proyectos
de ley de IA de Brasil ni de México; queda como pendiente del próximo pase del plano.

#### Pase 19 (2026-12-01) — la cartera de identidad: **la región tiene identidad a escala y CERO software abierto, y el hueco tiene forma de problema ya resuelto en EMEA**

> **Confianza:** el cero de oferta abierta es **medido y de primera mano** (tres formas de consulta
> sobre `search/repositories`, ordenando por `pushed_at`). **Todo dato regulatorio es SECUNDARIO**:
> `www.gov.br` **no resuelve** en esta sesión, defecto heredado del pase 18, y varias fuentes son
> proveedores de verificación de identidad **con interés comercial en el tema**.

**LO QUE LA REGIÓN SÍ TIENE, y es más de lo que su narrativa admite — sexta vez que pasa en esta KB:**

- **Brasil, `gov.br`:** una identidad digital nacional con **más de 171 millones** de usuarios y
  **tres niveles de garantía** fijados por ordenanza federal — **bronce / plata / oro**. El nivel
  **oro** se obtiene por **reconocimiento facial contra registros electorales** o **leyendo el QR
  de la nueva Carteira de Identidade Nacional (CIN)**. **Es un modelo de niveles explícito, que es
  exactamente la pieza que un verificador necesita.**
- **Brasil tiene además adecuación de datos con la UE:** se reporta la **Decisión de Ejecución
  (UE) 2026/179** reconociendo protección adecuada de datos personales. **Eso quita el obstáculo
  jurídico a un flujo transfronterizo UE–Brasil**, que es justamente donde la oferta falta.
- **México:** despliegue de la **CURP biométrica** como identidad digital nacional, integrada con la
  plataforma de autenticación estatal **Llave MX** (SSO entre sistemas integrados). **Y una
  asimetría que hay que decir:** según una fuente, Llave MX autentica con **poco más que CURP,
  correo y teléfono** — **sustancialmente más débil que el nivel oro brasileño**. Se reporta además
  una resolución de **biometría facial de la CNBV** para verificación en el sector financiero
  (**DOF 1-jul-2026**).
- **MERCOSUR APROBÓ EL RECONOCIMIENTO MUTUO DE IDENTIDADES DIGITALES** para servicios públicos
  entre Estados parte, junto con el lanzamiento de identidad móvil en Brasil. **Éste es el hallazgo
  regional del pase.**
- **Movimiento regulatorio ancho:** se reporta que entre **marzo-2025 y el 1-dic-2026** México,
  Perú, Argentina, Brasil, Chile y Colombia **reemplazaron, reformaron o empezaron a aplicar**
  reglas de identidad y datos personales. Una evaluación califica el ecosistema de **sólido en
  Brasil y Chile, real pero más estrecho en Perú y Argentina, e inmaduro en México**.

**Y LA OFERTA OPEN SOURCE ES CERO. MEDIDO, NO SUPUESTO.** Tres formas de consulta distintas,
ordenando por `pushed_at`: **(a)** `Brasil/Brazil/Mercosur` × `eIDAS/verifiable credential/OID4VCI/mdoc`;
**(b)** `"verifiable credential"` + Brazil; **(c)** `"ICP-Brasil"`. **Ningún repositorio de origen
latinoamericano de cartera de identidad o credencial verificable.** Lo que devolvieron las
consultas fue europeo ([`SUNET/vc`](https://github.com/SUNET/vc) Suecia,
[`eudi-wallet-no/eudiw-bevisporten`](https://github.com/eudi-wallet-no/eudiw-bevisporten) Noruega)
o brasileño de otro tema por completo (propuestas de energía solar, control de horario,
anonimización de PDFs).

> **BRECHA DECLARADA, NO COBERTURA.** Y es la **séptima** región-plano consecutiva de la flota
> donde LATAM tiene el problema y no el software.

**Oportunidades — y por una vez el hueco tiene la forma de algo ya resuelto en otra región:**

- **EL VERIFICADOR TRANSFRONTERIZO DE MERCOSUR (P63).** El reconocimiento mutuo es **exactamente**
  el problema que EMEA resolvió — verificación cruzada con niveles de garantía heterogéneos — y
  **EMEA publicó formato, código Apache-2.0 y norma CC-BY-4.0**. ⇒ **se porta, no se inventa.**
  Sustrato: [`credo-ts`](https://github.com/openwallet-foundation/credo-ts) (Apache-2.0, 362★) o
  [`procivis/one-core`](https://github.com/procivis/one-core) (Apache-2.0 por bytes, 164★), **los
  dos permisivos y sin obligación de publicar el entregable**.
- **EL ENTREGABLE REAL ES DE DOMINIO, NO DE CÓDIGO:** la **tabla de equivalencia de niveles de
  garantía** entre bronce/plata/oro de `gov.br`, la CURP biométrica mexicana y lo que acepte cada
  Estado parte. **Ningún repositorio del mundo tiene eso**, y sin eso el reconocimiento mutuo es
  una declaración sin aritmética. La asimetría ya medida (oro brasileño vs. Llave MX con
  CURP+correo+teléfono) **es el primer renglón de esa tabla y ya es un problema**.
- **El corredor UE–Brasil**, que la adecuación de datos (UE) 2026/179 deja jurídicamente despejado
  y que **nadie implementó**.
- **Lo que NO se promete:** **no se ubicó instrumento de cartera de identidad para Chile,
  Argentina, Colombia ni Perú**, y los detalles de ICP-Brasil y de la resolución CNBV son de grado
  secundario y **deben re-chequearse contra el DOF y el Diário Oficial** antes de cualquier
  compromiso contractual.


#### Pase 20 (2026-12-02) — la responsabilidad por producto: **la UE está CONVERGIENDO HACIA LATAM, no liderando — Brasil tiene este régimen desde 1990**

**El hallazgo de la región, y da vuelta la forma narrativa de los diecinueve pases anteriores de
esta KB.** El patrón habitual acá es «EMEA escribe la norma, LATAM llega tarde o está en cero». **En
este plano es al revés, y se puede fechar:**

- **Brasil — 1990.** El **CDC (Ley 8.078/1990), art. 12** establece **responsabilidad OBJETIVA** del
  fabricante/productor por defecto de producto, y su **§3 pone la carga de la prueba en el
  proveedor** (debe probar que el defecto no existe o la culpa exclusiva del consumidor). La
  doctrina aplica el art. 12 a **actualización de software defectuosa** —el caso **CrowdStrike** se
  analizó así en 2026— y evalúa el defecto contra **el estado del arte al momento de la puesta en
  circulación**. **Eso es, sustancialmente, lo que la UE estrena el 2026-12-09.**
- **Argentina — 1993.** La **Ley 24.240, art. 40** impone **responsabilidad SOLIDARIA de TODOS los
  integrantes de la cadena de comercialización** frente al consumidor dañado. **Es MÁS AMPLIA que
  la PLD** en el eje que más le importa a un integrador: no hay que discutir quién es «fabricante»,
  responden todos y después se repite. El análisis local ya distingue al **desarrollador que pone el
  modelo en el mercado** (defectos de diseño y entrenamiento) del **operador que lo implementa**
  (calidad de la implementación).
- **Colombia — 2011.** El **Estatuto del Consumidor (Ley 1480/2011)** tiene una definición de
  «producto» **suficientemente amplia para incluir IA**, aunque sin reglas específicas ni criterios
  de imputación para cadenas de valor complejas. Un estudio de **2026** concluye que Colombia
  necesita actualización **tomando a Europa como referente**. El **caso Setzer** se discute
  localmente **como responsabilidad por producto defectuoso**.
- **México.** **No hay** disposición federal específica para daño causado por IA. Aplican la **LFPC,
  art. 32** (información veraz) y **art. 82** (defectos del producto).
- **Chile — el hueco real de la región.** **No existe** ley que regule la responsabilidad por
  productos en sentido amplio: se resuelve por **derecho civil común**, analizando las reglas
  generales en ausencia de ley especial sobre responsabilidad del fabricante.

> **CONCLUSIÓN: lo que la UE pone en vigor en siete días —responsabilidad objetiva por producto con
> carga de prueba aliviada, software incluido— es aproximadamente la LÍNEA DE BASE BRASILEÑA DE
> 1990. La novedad europea es la antigüedad latinoamericana.**

**Y la consecuencia operativa para Globant es incómoda y hay que decirla:** una compañía con
entrega desde LATAM **ya estaba expuesta**, y bajo el art. 40 argentino **con solidaridad de toda la
cadena**. Lo que cambia el 2026-12-09 no es la exposición del estudio: **es que el cliente europeo
por fin la tiene también, y por eso ahora la pregunta aparece en el RFP.** El pitch honesto no es
«te ayudamos a prepararte para la PLD»; es **«llevamos tres décadas entregando bajo este régimen y
sabemos qué expediente lo sostiene»**. Eso es una ventaja real y es verificable.

**La forma de la oportunidad:** el art. 12 §3 del CDC y el art. 40 de la 24.240 **ya** exigen el
expediente que el resto del mundo descubre ahora. Un servicio de **expediente de defectuosidad**
construido para Brasil/Argentina es **directamente reutilizable** para el mercado europeo, con el
único cambio de nombrar al «fabricante» del Art. 8(1). **Es la única región del pase donde el
producto se vende dos veces.**

**Huecos declarados de verdad (buscados y vacíos):** **cero** piezas abiertas latinoamericanas en
este plano —ningún repo de las 9 filas de foundations es de la región—; **ninguna** ley de 2026 en
LATAM que regule específicamente software o IA como producto defectuoso (se buscó Argentina, México,
Chile, Colombia y Brasil); y el texto brasileño aprobado por el Senado **remite los daños por IA al
CDC y al Código Civil** en vez de crear régimen propio, lo que **deja al juez eligiendo entre culpa
y riesgo**. `planalto.gov.br` → **HTTP 000**, así que todo lo brasileño es fuente secundaria.

#### Pase 21 (2026-12-03) — la declaración energética: **la región tiene la métrica MÁS PRECISA de las cuatro, y está colgada de un BENEFICIO FISCAL en vez de un deber**

**Por séptimo pase consecutivo de la flota, LATAM está adelante de su narrativa — y esta vez con un
número que ninguna otra región fijó.**

**Brasil — REDATA, y es ley.** Las fuentes más recientes dicen que el Senado aprobó el régimen
**Redata** a comienzos de **septiembre de 2026** y que el presidente **Lula lo firmó como ley** ese
mismo mes. Suspende ciertos tributos sobre equipamiento TIC por **cinco años** para los operadores
que cumplan condiciones de **energía limpia, agua y mercado interno**. Y la condición de agua es la
cifra del pase: **uso de agua máximo (WUE) de 0,05 L/kWh, medido anualmente**. ⚠️ Un resumen de
**diciembre de 2025** describía la iniciativa como **estancada en el Congreso**: esa fuente está
**desactualizada**, y conviene saberlo porque sigue circulando.

→ **Y acá está la asimetría que importa para vender:** **0,05 L/kWh medido anualmente es la
obligación numérica más precisa que encontré en las cuatro regiones** — más precisa que el PUE
promedio por operador de Japón, que el ≥500 kW europeo (que es un *umbral de alcance*, no una meta) y
que cualquier cosa en NA. Pero **no está colgada de una sanción ambiental: está colgada de la
suspensión de un tributo**. Eso invierte quién empuja el proyecto dentro del cliente: **el
comprador no es el área de sostenibilidad ni legal, es FINANZAS/FISCAL**, porque el entregable
protege un beneficio tributario cuantificable. Es la cuarta forma distinta de la misma pregunta en
cuatro regiones: **registro público (EMEA), tarifa e impuesto (NA), techo de diseño (APAC),
condición de incentivo (LATAM)**.

**México — el agua es la restricción, y la transparencia es cero.** Una fuente señala que la nueva
ley de aguas elimina la posibilidad de apoyarse en asignaciones ligadas a parques industriales o
terceros y **exige concesiones directas de CONAGUA**; en **Querétaro** la prensa local vincula el
crecimiento de centros de datos con más apagones y restricciones de agua. Y el dato de
transparencia, de una fuente basada en AIE: **México no tiene hoy requisitos de reporte de
emisiones, consumo eléctrico, PUE ni WUE para centros de datos**, aunque se debaten requisitos sobre
electricidad y agua. ⚠️ **No pude verificar la fecha exacta de la ley de aguas: una fuente da el 10
de diciembre y otra se refiere a una ley de 2025. No citar fecha.**

**Chile — caso por caso, y la restricción real es la red.** La regulación opera por **evaluación
ambiental caso por caso**. El cuello de botella está medido: **~2 GW** de carga de centros de datos
buscando conexión contra **407 MW conectados entre junio de 2020 y mayo de 2026**. La oposición
local ya cambió un proyecto: objeciones de vecinos y un fallo de tribunal ambiental llevaron a Google
a **abandonar el diseño original** de su centro de datos de Cerrillos.

**Huecos declarados, y son de cobertura, no de actividad:** no busqué **Argentina, Colombia ni
Perú** para este plano, y **no encontré las reglas de agua de Brasil más allá de la condición de
REDATA** ni el detalle del régimen de derechos de agua chileno. **Oferta de software: CERO
repositorios de origen LATAM** en las 36 direcciones medidas — igual que APAC, y por una vez el cero
no es el de LATAM solo.

#### Pase 22 (2026-12-04) — reparabilidad: **una iniciativa que cita a la UE como modelo, y el texto primario NO se pudo leer**

**México es lo único localizado, y está en trámite.** Se presentó al Congreso una **iniciativa con proyecto de decreto** para anclar el «derecho a reparar» en la legislación mexicana, con fecha de sesión **25-jun-2026**, y **cita expresamente la directiva europea como modelo**. **No hay ley aprobada.** Una fuente sectorial anterior confirma que México sólo tiene iniciativas.

⚠️ **TEXTO PRIMARIO NO LEÍDO, Y LA CAUSA ES DE RED:** el PDF de la iniciativa está en `sil.gobernacion.gob.mx` y **el host no resuelve desde esta sesión** (fuera de los dominios permitidos), con los dos instrumentos probados. Queda como **hueco declarado**: el articulado, las obligaciones concretas sobre piezas, información y firmware, y la fecha de entrada en vigor **no se verificaron**.

**Brasil: no se encontró NADA.** Ninguna ley ni iniciativa de derecho a reparar apareció en la búsqueda de este plano. **Es un hueco de cobertura, no una ausencia probada** — y es notable porque Brasil fue la excepción que SÍ legisló en el plano de Pilar Dos (enterprise 36) y en el del expediente del consumidor (CDC). **Lectura obligada para el próximo pase: bases de la Câmara y el Senado.**

**Huecos declarados del resto de la región:** Argentina, Chile, Colombia, Perú y Centroamérica **no localizados** en este plano.

⚠️ **NO CITAR**: la afirmación de que la región es el segundo productor de residuos electrónicos tras EE.UU. aparece en un extracto **corrompido** de la propia iniciativa mexicana y no se pudo confirmar.

##### Suministro LATAM: **uno, y es el mejor activo técnico de su tipo en el plano**

`danielcamposramos/sony-bravia-linux` — **GPL-2.0**, 16★, creado 2026-09-13, empujado 2026-11-30 — se describe literalmente como *right-to-repair revival* de televisores BRAVIA pre-Android. Es **el único repo del plano con licencia copyleft clásica explícita** y uno de los cinco nacidos en 2026. **GPL-2.0 ⇒ referencia y aprendizaje sí; empotrado en entregable propietario, no.**

**La forma de la oportunidad en LATAM, dicha sin inflarla:** aquí no hay deber vigente que vender, así que el encargo no es cumplimiento. Lo que hay es **(a)** fabricantes y retailers de la región que exportan a la UE y a los estados de EE.UU. con prohibición de emparejamiento de piezas — para ellos el trabajo es el conmutador por jurisdicción descrito en Norteamérica y EMEA; y **(b)** una iniciativa mexicana que copia el modelo europeo, lo que hace que el trabajo hecho para la UE sea **reutilizable por anticipado** si avanza. Esa es una ventaja de antigüedad, no un mercado existente, y así debe presentarse.

#### Añadido 2026-12-04 (pase 23) — garantía de edad: **LATAM VA PRIMERA, y es la primera vez que esta KB lo mide así**

**Brasil legisló más duro que la Unión Europea en el punto que más cuesta implementar.**

**ECA Digital — Ley 15.211/2025, en vigor desde el 2026-03-17** (con sus decretos reglamentarios):
- **ELIMINA LA AUTODECLARACIÓN DE EDAD.** Las plataformas deben verificar la edad **contra datos
  oficiales del Estado**. **Éste es el requisito más estricto de las cuatro regiones: ni el Reino Unido
  ni la UE exigen dato oficial estatal.**
- **Vinculación obligatoria** de las cuentas de menores de 16 con las de sus **representantes legales**.
- **Prohibición de publicidad comportamental** dirigida a menores.
- **Informes semestrales de transparencia** para las grandes plataformas.
- **Ámbito amplio:** redes sociales, juegos, apps, plataformas de vídeo, **tiendas de aplicaciones y
  sistemas operativos** dirigidos a menores o con probable acceso de ellos.
- ⚠️ **NO VERIFICADO (fuente única):** que la ventana de sanciones de la ANPD se abra en **nov-2026**.
- **La ECA Digital no fija una edad mínima única para redes sociales** (a diferencia de Australia).
  ⚠️ Una fuente afirmaba una prohibición brasileña a menores de 14 de 2024; **las fuentes de 2026 la
  contradicen y no se recoge como hecho.**

**El hueco de partida, medido por un tercero local:** un estudio de **CGI.br y NIC.br**, **previo** a
la ley, halló que **21 de 25 servicios no verificaban la edad en el registro**.

**★★★ LA INVERSIÓN DEL PATRÓN DE LA FLOTA, Y HAY QUE DECIRLA CON PRECISIÓN.** Veintidós pases de esta
KB y varios de las KBs hermanas registraron LATAM como **la región peor servida, con deber débil y
oferta cero**. **Acá el deber es el MÁS FUERTE de las cuatro regiones y la oferta sigue siendo CERO: no
hay un solo repo latinoamericano del plano.**

> **No es la misma observación que en los pases anteriores, y la diferencia es lo que la hace vendible:
> antes la ausencia de oferta ACOMPAÑABA a la ausencia de deber, y esa era la respuesta correcta de
> mercado. Acá hay DEBER VENCIDO, ÁMBITO AMPLIO, OBLIGADO SOLVENTE Y OFERTA CERO. Eso no es un mercado
> inmaduro: es un HUECO DE PROVEEDOR.**

**Y el punto de entrada técnico ya está identificado y medido** (ver `verticals/solutions.md`): la
única compuerta de edad que trae una plataforma abierta de uso masivo es la de **Moodle**
(`digital_minor.php` + `\core_auth\digital_consent`) **y es por AUTODECLARACIÓN — exactamente el
mecanismo que la ECA Digital eliminó.** ⇒ **toda instalación de Moodle que atienda menores en Brasil es
no conforme por diseño, y la remediación es un módulo, no una opción de configuración.** Receta **P78**.

**Resto de la región:** se buscó en español y sólo apareció material adyacente o sin confirmar.
⚠️ **Colombia, Ley 2489, citada por una SOLA fuente: NO VERIFICADO, no venderla como marco vigente.**
Se reporta que legisladores de **México, Colombia y Argentina** miran el modelo australiano, **pero no
hay norma en vigor localizada en esos tres países.** **Oferta regional de código: CERO.**

#### Añadido 2026-12-05 (pase 24) — decisión de empleo automatizada: **LATAM tiene el DERECHO DE ACCESO MÁS FUERTE DEL MUNDO sobre el algoritmo, y su propia autoridad publicó que no puede ejercerlo**

**El hallazgo regional del pase, y no es retórica de región emergente: es una asimetría entre derecho
y capacidad, declarada por el obligado.**

##### ★★★ Chile: el derecho de acceso que supera al europeo, y la brecha que el Ministerio publicó

La **Ley 21.431** (que modifica el Código del Trabajo para el trabajo en plataformas digitales de
servicios) establece que, **para efectos de fiscalización**, las empresas deben permitir **el acceso
a la programación del algoritmo** y a **explicaciones completas y suficientes**, y que la persona
trabajadora tiene derecho **a que el algoritmo no la discrimine ni la excluya** de servicios a los
que podría optar.

> ★ **Eso es MÁS que lo que da la Directiva europea.** La 2024/2831 llega al **derecho de
> explicación** y a la revisión humana; **Chile llega al CÓDIGO.** Es, de las cuatro regiones, el
> derecho de acceso más amplio que midió este pase — **y es la cuarta vez que esta KB encuentra a
> LATAM por delante de su propia narrativa** (PQC en el pase 15, responsabilidad por producto en el
> 20 con el CDC de 1990, garantía de edad en el 23).

**Y la brecha, que es lo que la convierte en proyecto:** la **evaluación de implementación del
Ministerio del Trabajo** señala que hubo **dificultades para verificar en terreno el funcionamiento
de los algoritmos**, lo que **impidió verificar in situ** cómo operan. Un análisis académico de la
Revista de Derecho de la U. de Concepción (abr-2026) concluye que la ley abrió un marco temprano pero
sigue débil frente a la **opacidad algorítmica**.

> ⇒ **El Estado tiene el derecho de acceso más fuerte del plano y declara, en su propia evaluación,
> no tener cómo ejercerlo. No es una oportunidad inferida de un hueco: es un obligado que publicó su
> brecha.** De los cuatro «asientos del obligado» que la flota viene midiendo desde el pase 39 de
> travel, **éste es el único de este pase que está ocupado por alguien que PIDIÓ la herramienta.**

⚠️ **Y una discrepancia de fechas que NO pude resolver y que hay que aclarar antes de cotizar:** la
tercera evaluación ministerial afirma que **«la ley entra en vigor en enero de 2026»**, mientras el
texto publicado indica vigencia diferida al **2022-09-01**. **Dos fuentes, dos fechas. No se cita
ninguna como firme.**

##### El resto de la región: marcos aprobados, transparencia algorítmica PARCIAL

| País | Instrumento | Lo que cubre de este plano |
|---|---|---|
| **México** | Reforma a la **Ley Federal del Trabajo** (dic-2024) sobre trabajo en plataformas | ★ **Incluye una «POLÍTICA DE GESTIÓN ALGORÍTMICA»: un documento que informa a los trabajadores de los criterios algorítmicos que pueden afectarlos.** ⚠️ Pero un análisis señala que la ley **no fija reglas específicas** de transparencia algorítmica, revisión humana de decisiones automatizadas, protección de datos ni desactivación de cuentas |
| **Colombia** | **Ley 2466 de 2025** (marco vigente) + **Circular 0086 del 2026-07-29** del Ministerio del Trabajo sobre **inspección del trabajo en plataformas de reparto** | ⚠️ **La Ley 2466 EXCLUYE de su ámbito el transporte de pasajeros por aplicación.** Hay además un **proyecto de ley 430-2026 Cámara** sobre transporte por plataformas que **define un «Sistema de Gestión Algorítmica»** |
| **Brasil** | **PLP 12** (proyecto de ley complementaria, de negociación tripartita) | **Sin ley de plataformas aprobada.** El **PL 2338/2023** de IA figura aprobado por el Senado y en trámite en Cámara (fuente de blog, 2026) |
| **Uruguay** | Citado entre los países con marco aprobado | No profundizado en este pase |

**Lectura:** **Chile, México, Uruguay y Colombia aparecen con marcos aprobados y Brasil no** —
**exactamente al revés del pase 20**, donde Brasil era la excepción que sí tenía régimen (el CDC de
1990), y del pase 22, donde Brasil fue un hueco de cobertura. **La región no se mueve como bloque y
este plano lo muestra bien.**

##### 🔴 El suministro: la región tiene el derecho y NO tiene la pieza. Se dice así.

Censo corrido sobre este plano: **ni un repo en español o portugués sobre fiscalización algorítmica
laboral apareció en ninguna consulta.** `worker surveillance` **0** con ≥10★; `EEOC compliance`
**0**; `GDPR article 22 automated decision` **0**. **Y las 12 filas del substrato de equidad son
todas de North America o EMEA: Microsoft, IBM, LinkedIn, TensorFlow, la Universidad de Chicago
(`dssg/aequitas`), `holistic-ai`.**

> **Esto es la inversa de retail 24/25, donde LATAM tenía el motor MIT que a las regiones
> cargadas de deberes les faltaba. Acá la región NO tiene la pieza, y lo digo en vez de convertir el
> hueco en retórica.** Lo que la región **sí** tiene es lo más difícil de conseguir: **un mandato
> legal de acceso al código y una autoridad que ya dijo que no puede ejercerlo.**

**Oportunidad, y es la más concreta de las cuatro regiones porque el comprador está identificado:**
1. **El banco de pruebas de caja negra (Receta 32), con la Dirección del Trabajo y el Ministerio del
   Trabajo de Chile como destinatario nombrado.** No auditar el código —que es un derecho, no una
   capacidad— sino **medir el comportamiento con perfiles sintéticos equivalentes salvo en un
   atributo.** Entregable: **el PROTOCOLO**, adoptable y publicable; el software es anexo.
2. **El Ministerio del Trabajo de Colombia**, que ya emitió circular de inspección: mismo protocolo,
   otro régimen.
3. **La «política de gestión algorítmica» mexicana como producto documental repetible** — es un
   documento obligatorio cuyo contenido la ley **no** detalla, y eso es una plantilla vendible a
   cada plataforma que opere en México.
4. ⚠️ **Y la advertencia de método, en la región donde más tienta exagerar: NO LEÍ NINGÚN TEXTO
   PRIMARIO.** El sitio del Ministerio del Trabajo chileno, el texto de la ley en **natlex de la
   OIT** y el proyecto 430-2026 de la Cámara colombiana **devolvieron 000 los tres**. Todo lo de
   arriba es **secundario con fuente nombrada.** **La primera hora facturable de la Receta 32 es
   leer la Ley 21.431 y la Circular 0086 en el original; si el derecho de acceso resulta más
   estrecho, esa corrección es el primer entregable.**


#### Añadido 2026-12-05 (pase 25) — LATAM · procedencia del contenido: **la región legisló el CONTENIDO y no legisló el ARTEFACTO — reloj de 72 h, multas de 760.000 USD y CERO piezas construidas**

🔴 **LA DISTINCIÓN QUE DECIDE LA VENTA, Y ES EL ANÁLOGO EXACTO DEL PASE 17** (*«es dato personal, no
vulnerabilidad»*): **en Brasil el deber de etiquetar que está VIGENTE es ELECTORAL, no general.**

**Brasil:**
- **Resolución final del TSE del 2026-04-22**: obliga a **etiquetar todo contenido generado o alterado
  por síntesis** y **prohíbe el contenido sintético en las 72 h previas y las 24 h posteriores** a la
  elección. **Está vigente y es vinculante.** El TSE emitió **catorce resoluciones** para el proceso de
  2026, con restricciones al uso de IA.
- **PL 2338/2023** —que sí traería un deber **general** de incrustar un identificador verificable,
  *condicionado al estado del arte y al contexto de uso* y con los detalles remitidos a reglamento—
  **sigue en la Cámara.** ⚠️ **ESTADO CONTRADICTORIO ENTRE FUENTES:** aprobado en el Senado el
  **2024-12-10**; a octubre de 2026 «a la espera del dictamen del relator en comisión especial» según
  una fuente, **«parado sin fecha de votación»** según otra, y «fase final del Congreso en febrero de
  2026» según una tercera. **No se cotiza sobre su entrada en vigor.**
- ⇒ **Un cliente brasileño que cumple el TSE NO tiene cubierto NADA de un deber tipo Art. 50, y al
  revés. Son dos productos y se cotizan separados.**

**Chile — el mecanismo más cercano a una ley de etiquetado de la región, y el castigo más alto medido
en este plano:**
- **Boletín 17795-19**, aprobado **EN GENERAL** por la Cámara de Diputados. Obliga a las plataformas a
  **marcar de forma visible todo contenido generado con IA**, mediante **sellos visibles o marcas de
  agua**; **retiro en 72 h** del material denunciado; multas de **380.000 a 760.000 USD** (hasta
  **10.000 UTM**); se aplica a personas, empresas y redes sociales **salvo la mensajería privada**.
- **Crea un derecho de «integridad digital»** sobre imagen, cuerpo y voz, **incluso después de la muerte.**
- ⚠️ **Fechas en conflicto entre fuentes: 2026-07-23 (EFE) vs. septiembre de 2026** según otros medios.
- ⚠️ **Una fuente advierte que la agencia que debe vigilarlo podría llegar un año tarde.**
- **Falta la votación EN PARTICULAR en ambas cámaras: NO ES LEY.** Decirlo así en una propuesta.

**Colombia:** aparece el **PL 025 de 2026** con clasificación de sistemas **por niveles de riesgo**, y
un proyecto de ley estatutaria que daría a la **SIC** facultades de multa e incluso cierre.
⚠️ **NINGUNA fuente le atribuye un artículo de etiquetado de contenido sintético.** **No verificado.**

🔴 **México: NO SE ENCONTRÓ NADA.** Dos búsquedas, una de ellas explícitamente en español sobre
etiquetado obligatorio. **Es hueco de cobertura, no ausencia probada** — y pesa porque México es la
segunda economía de la región.

**Y el contexto regional que esta KB ya tenía, que aquí se confirma:** la región **sigue el modelo
europeo** (IBA), **ningún país tiene un régimen de IA plenamente maduro y armonizado** (Baker McKenzie),
**Uruguay fue el primero de LATAM en firmar el Convenio Marco del Consejo de Europa** (2025), y
**menos de una de cada cinco organizaciones tiene un marco formal de gobernanza de IA** aunque **más de
dos tercios de los adoptantes planean escalar en 12 meses** (RSM, *AI Readiness in Latin America 2026*).

🔴 **LA OFERTA ABIERTA DE LA REGIÓN: CERO LIMPIO, Y MEDIDO EN DOS IDIOMAS, NO ASUMIDO.**
`marca de agua contenido IA` devolvió **1 repo, 0★ — y es de BORRADO** (`SyncraLabs/Ghost`, «elimina
datos sensibles y marcas de agua»). `rotulagem conteudo gerado IA` devolvió **0**. **De los 48 repos
resueltos en este pase, NINGUNO tiene autoría latinoamericana identificable.**

**Contrasta de frente con los dos pases anteriores que midieron esta región:** en el plano fiscal de
travel 10 **Brasil tenía la capa OSS más fuerte del mundo**, y en el de empleo del pase 24 **LATAM
tenía el derecho de acceso al algoritmo más fuerte del mundo**. **Aquí la región tiene el reloj más
corto y la multa más alta, y no tiene una sola pieza construida.** **Es la octava vez que esta KB pone
a LATAM por delante de su narrativa en la LEY y la enésima en que lo pone detrás en el SOFTWARE.**

**Oportunidad:**
1. ★ **El índice de contenido publicado consultable por ventana temporal** (Receta 37). **Lo que la ley
   chilena y la resolución del TSE preguntan no es «¿está marcado?» sino «¿qué publicaste entre estas
   dos fechas y puedes retirarlo en 72 h?».** **Eso es arquitectura, no consultoría, y no se cumple con
   proceso humano.**
2. **El etiquetador de ventana electoral** para Brasil, que es un producto con fecha y con un comprador
   que ya está obligado.
3. **La pieza regional no existe: se construye.** Y conviene decir en la propuesta que **se construye
   sobre `c2pa-python` y `c2pa-check`, que son permisivos**, en vez de prometer un producto local que
   nadie ha escrito.


#### Añadido 2026-12-06 (pase 26) — LATAM · patrón oscuro: **la región tiene la DOCTRINA para prohibirlo desde 1990 y no tiene la ENUMERACIÓN — y esta vez el suministro es cero sin matices**

**El punto de partida, y es más fuerte de lo que parece.** Brasil no necesita una ley de patrones
oscuros para prohibirlos: el **Código de Defensa del Consumidor** ya obliga a transparencia y no
discriminación en relaciones de consumo, y el **art. 20 de la LGPD** da derecho a revisión de
decisiones tomadas únicamente por tratamiento automatizado, incluidos los perfiles de consumo. **La
ANPD es ya una agencia reguladora plena (2026)** y actúa como «superregulador» de facto: sus
prioridades **2026-2027** incluyen **datos de menores, publicidad dirigida e IA/tecnologías
emergentes**, y mantiene un **sandbox regulatorio piloto** sobre IA, protección de datos y
transparencia algorítmica. ⇒ **El pase 20 ya registró que la UE CONVERGE hacia LATAM en
responsabilidad por producto; aquí ocurre lo mismo con la doctrina de consumo: la base jurídica
brasileña es de 1990 y alcanza al diseño engañoso sin necesidad de reforma.**

**El resto de la región.** **Perú** tiene la **Ley 31814** (publicada en septiembre de 2025),
presentada como la primera ley de IA promulgada de América Latina, con enfoque basado en riesgo,
prácticas prohibidas, supervisión humana obligatoria para usos de alto riesgo y sandboxes. **Brasil:**
el **PL 2338/2023** pasó el Senado en diciembre de 2024 y sigue en la Cámara de Diputados; **el pleno
previsto para el 2026-05-27 se postergó** y hay expectativa de votación antes de fin de 2026.
**México:** iniciativa en discusión en el Senado. **Argentina:** solo lineamientos no vinculantes de
estrategia de IA. **Chile:** proyecto en desarrollo activo.

⇒ 🔴 **EL HUECO DE ESTA REGIÓN, DECLARADO Y NO DISIMULADO, Y ES DOBLE:**

1. **No se encontró NINGUNA norma latinoamericana que enumere patrones oscuros**, ni en Brasil ni en
   el resto. Dos búsquedas específicas, una de ellas en portugués/español (`padrões escuros`,
   `patrones oscuros`). **Lo que hay es doctrina general de consumo y de datos, aplicable pero no
   enumerada.** ⚠️ **Y lo digo como lo que es: una AUSENCIA DE HALLAZGO en dos búsquedas, no una
   ausencia probada de norma.**
2. **Suministro: CERO.** Ni un repo del plano atribuible a la región. Ninguna de las ~20 consultas de
   GitHub devolvió una pieza latinoamericana, y el tier entero de detección es indio o académico
   japonés.

★★ **LA FORMA DE LA OPORTUNIDAD, Y ES DISTINTA DE LA DE LAS OTRAS TRES REGIONES: en India se vende
cumplimiento de un certificado; en Europa, anticipación a una lista; en North America, un expediente.
En LATAM se vende EL MAPEO DE LA DOCTRINA A LA PRÁCTICA — traducir «transparencia del CDC» y «art. 20
de la LGPD» a una lista verificable de prácticas de interfaz.** Y hay un atajo honesto: **las 13
categorías de la CCPA india son el único enum vigente, público y en inglés que existe**; sirven como
**marco de referencia técnico** —no como norma aplicable— para estructurar una auditoría brasileña.
🔴 **Decirlo con esa precisión al cliente: marco de referencia, no base jurídica.**

⚠️ **Deuda registrada: no se midió Colombia, ni Argentina, ni México en cuanto a patrón oscuro
específico, solo en cuanto a IA general.**

#### Añadido 2026-12-06 (pase 27) — LATAM · interoperabilidad de mensajería: **la región está aprobando AHORA su primera ley ex ante de mercados digitales, y la interoperabilidad de mensajería NO está entre los deberes nombrados**

**El reloj, y está corriendo esta semana.** La cámara baja de **Brasil** aprobó un proyecto de ley que
faculta a su autoridad de competencia para imponer reglas especiales a las mayores plataformas
tecnológicas. **Si el Senado lo aprueba, Brasil tendría la primera ley ex ante de mercados digitales
de América Latina.** El alcance que las fuentes nombran: **portabilidad de datos, transparencia y
restricciones a la autopreferencia**.

🔴 **Y LO QUE NO NOMBRA NINGUNA FUENTE: interoperabilidad de mensajería.** El deber que este plano
mide **no está en el texto que se describe**. ⇒ **LATAM va a tener régimen ex ante sin tener este
deber, lo cual es exactamente lo contrario del pase 26 (donde la región tenía la doctrina y no la
enumeración): aquí tendrá la ENUMERACIÓN y este deber no está en ella.**

⚠️ ***!!!* **CONFLICTO DE FUENTES REGISTRADO Y NO PROMEDIADO, y es el número del expediente:** una
fuente describe **PL 2768/2022**, que originalmente daba la autoridad a **Anatel**; otra señala **PL
4675/2025**, que crearía una **Superintendencia de Mercados Digitales dentro del CADE**; y el informe
de la votación describe la superintendencia en el CADE **sin dar número de proyecto**. 🔴 **NO SE
CITA NINGUNO COMO EL TEXTO APROBADO. Verificar en los registros de la Cámara y del Senado antes de
usar un número con un cliente.** !!!***

**Las dos señales de fricción, que importan para un calendario.** **(1)** El **Conselho Digital**
—cuyos miembros incluyen Google, Meta, Amazon, Apple, Microsoft, TikTok y OpenAI— pidió al Senado
audiencias públicas, alegando preocupaciones sobre los poderes del CADE y la seguridad jurídica.
**(2)** ⚠️ **El propio CADE ha dicho que el proyecto carece de objetivos antimonopolio claros y no
define la «competencia justa» que pretende promover.** ⇒ **Cuando el regulador designado critica su
propio mandato, el calendario de entrada en vigor no es fiable. Dar dirección, nunca fecha.**

**El suministro: cero sin matices, y esta vez sin consuelo.** No se encontró ninguna pieza abierta
atribuible a la región en este plano. ⚠️ **Y las consultas regionales de este plano devolvieron
regulación de IA, no de mensajería.**

🔴 **La forma de la oportunidad, y es de preparación, no de cumplimiento.** Mientras no haya deber
nombrado, el entregable LATAM es **el inventario de interoperabilidad**: qué habla el producto del
cliente, con qué estándar, y qué costaría abrirlo. ✅ **Y hay una pieza de arquitectura que esta
región puede adoptar HOY sin permiso de nadie: `deltachat/deltachat-core-rust` —mensajería sobre
correo electrónico—, porque interopera por un protocolo que ya es universal y no necesita la
autorización de ningún jardín.**

⚠️ **Deuda registrada: NO se midió México —cuya nueva ley de competencia apareció en la consulta sin
detalle verificable—, ni Argentina, ni Colombia, ni Chile en cuanto a interoperabilidad de mensajería
específica. Es deuda de cobertura y se dice.**


#### Añadido 2026-12-06 (pase 28) — LATAM · deber de supresión del corredor de datos: **Brasil convirtió su autoridad en AGENCIA REGULADORA este año y el derecho existe desde 2018 — el suministro abierto es CERO sin matices**

**El derecho, y es más viejo que el de California.** El **art. 18 de la LGPD** brasileña da al titular el derecho a **confirmación, acceso y eliminación de datos tratados de forma irregular**, además de anonimización y bloqueo de datos innecesarios o excesivos. **Se aplica al corredor sin necesidad de registro**, igual que el art. 17 del RGPD.

**Lo que cambió en 2026, y es lo más consecuente de la región.** La **ANPD fue convertida en agencia reguladora por la Ley 15.352/2026**, con un mapa de temas prioritarios **2026-2027** que orienta la fiscalización. Sanciones de hasta el **2 % de los ingresos**, con tope de **50 millones de BRL por infracción**, y la autoridad puede **ordenar el bloqueo o la eliminación** de una base irregular. ⚠️ **Y hay señal de ejecución sobre este plano concreto: una actualización de despacho del tercer trimestre de 2026 informa que se halló a un corredor de datos tratando datos personales sin base legal válida — pero NO localicé la decisión subyacente, así que se registra como señal, no como hecho firme.** ⚠️ **Plazo: la LGPD no fija un número de días; una lectura secundaria dice que la orientación de la ANPD trata como probable incumplimiento todo retraso de más de 15 días hábiles. Es segunda mano y se dice.**

🔴 **EL SUMINISTRO ES CERO Y ESTA VEZ SIN MATICES.** En los tres runners medidos, **`.br`, `.mx` y `.cl` no aparecen en la distribución de TLD**; `Scrubbr` tiene **149 hosts, los 149 `.com`**. No hay registro de corredores en ninguna jurisdicción de la región, no hay plataforma central, y **no hay una sola pieza abierta de la región sobre este plano**. ⇒ **LATAM tiene el derecho, tiene ahora una autoridad con rango de agencia, y no tiene ni la enumeración ni la herramienta.**

**La forma de la oportunidad, y es la misma que la de EMEA pero con un cliente más claro.** Como no hay registro, **el inventario de corredores es investigación**; y como la ANPD acaba de ganar rango de agencia y publicó mapa de prioridades, **el comprador existe y tiene calendario**. El entregable es **el inventario por jurisdicción + el expediente de solicitud y respuesta**, con el runner MIT reutilizado y **la lista construida localmente** —nunca heredada, porque la mejor es **CC BY-NC-SA 4.0**.

⚠️ **Deuda registrada y dicha: la consulta sobre Chile y Colombia NO devolvió nada específico sobre corredores de datos ni sobre supresión aplicada a ellos, y tampoco se midieron México ni Argentina en este plano.** Es deuda de **cobertura**, no ausencia de deber — y en una región donde el pase 24 midió **el derecho de acceso más fuerte del mundo sobre el algoritmo**, asumir ausencia sería el error caro.
#### Añadido 2026-12-07 (pase 29) — LATAM · cadena de actores del CRA: **CERO suministro y CERO deber propio, sin matices — y por primera vez en varios pases eso NO es una desventaja de la región**

**Medición negativa, dicha como tal.** No se localizó **ningún** artefacto abierto del plano del actor originado en LATAM: ni guía, ni implementación, ni traducción, ni interpretación del régimen de fabricante/importador/distribuidor/steward. **Y tampoco existe deber propio:** ningún país de la región tiene un régimen de seguridad de producto con elementos digitales, marcado ni evaluación de conformidad para software. ⇒ **Cero y cero.** Es **hueco DECLARADO** (no se buscó por cada país de la región más allá de los términos generales del plano), no ausencia probada.

★★★ **Y AQUÍ LA LECTURA SE INVIERTE RESPECTO DE LOS ÚLTIMOS PASES, PORQUE EL PLANO SIGUE AL MERCADO: LATAM NO ESTÁ ATRASADA EN ESTE PLANO, ESTÁ EN LA MISMA POSICIÓN QUE NORTH AMERICA.** El CRA obliga a quien **pone el producto en el mercado de la UE**, sea de donde sea. Un proveedor brasileño, mexicano o argentino que embarca software o firmware a Europa **es el fabricante del CRA** con exactamente los mismos deberes que un alemán. **No hay desventaja regulatoria regional: hay desventaja de PREPARACIÓN, y es la misma que la de un fabricante estadounidense.** ⇒ **Primera vez en varios pases que el hueco de LATAM no es un déficit de la región sino el estado normal del mundo fuera de la UE.**

**Lo que sí tiene la región y es el activo real para este plano: el talento de integración.** El trabajo del plano no es investigación regulatoria, es **ingeniería de expediente** — inventario de componentes, procedencia, registro de decisiones y puertas de CI — montada sobre piezas Apache-2.0 maduras (Dependency-Track 4.584★, ScanCode 2.694★, ORT 2.129★, GUAC 1.586★). **Eso es exactamente lo que los estudios de la región hacen bien y a escala.**

**Contexto de adopción (secundario, y consistente con pases anteriores):** el BID (encuesta de mayo de 2026) reporta que **85 % de las startups cuya actividad principal NO es IA ya usa herramientas de IA generativa**; UBS enumera como obstáculos **brechas de infraestructura, costes altos de implementación, retención de talento e incertidumbre regulatoria**; Baker McKenzie: **ningún país latinoamericano tiene hoy un régimen de IA plenamente maduro y armonizado**, con **Perú** como el más avanzado (reglamento de su ley de IA publicado en septiembre de 2025) y **México** con **más de 60 propuestas legislativas desde 2020 y ninguna aprobada**. **Chile** impulsa **Latam-GPT** (lanzamiento en febrero). AWS, Microsoft y Google expanden centros de datos en **Argentina, Brasil y México**.

⚠️ **Lo que NO se midió y haría falta para una propuesta regional:** si algún regulador de la región (ANATEL en Brasil, IFT en México) tiene régimen de **seguridad de producto conectado** que pudiera converger con el CRA — **la pregunta no se formuló en este pase y queda nominada**, no respondida.

#### Añadido 2026-12-08 (pase 30) — LATAM · requisitos esenciales del contrato inteligente: **ni deber propio ni suministro — y las dos doctrinas nacionales que SÍ existen dicen, cada una por su lado, que no hace falta legislar**

**La región no tiene requisitos esenciales, ni declaración de conformidad, ni norma armonizada.** Lo que tiene es doctrina, y la doctrina es convergente y explícita.

- **México** — un artículo académico (SciELO México) concluye que **no es necesaria una legislación particular sobre contratos inteligentes: basta adecuar la normativa vigente**, y observa que **aún no existen instrumentos legales que regulen de forma integral y directa esa tecnología**. Protección de datos por **LFPDPPP**. Sin ley federal integral de IA a mediados de 2026, con iniciativas en el Congreso (propuesta de **febrero de 2026**).
- **Brasil** — **sin legislación específica** de contratos inteligentes, pero con un marco que los admite por **interpretación extensiva**, citando el **Marco Civil da Internet (Lei 12.965/2014)**. 🟢 **Y el dato más útil de la región: los contratos inteligentes YA SE ACEPTAN COMO MEDIO PROBATORIO VÁLIDO, señaladamente en disputas sobre ejecución de obligaciones digitales.** ⇒ **LATAM llega al contrato inteligente por la PRUEBA, no por la conformidad: el camino procesal, no el administrativo.**
- **IA, por si el encargo lo cruza:** el **PL 2338/2023** brasileño, marco de IA basado en riesgo, fue aprobado por el Senado en **diciembre de 2024** y sigue en la Cámara de Diputados. ⚠️ **Conflicto de fuentes registrado: un sitio afirma que la ley brasileña de IA ya fue aprobada en 2025, lo que contradice al resto. No se promedia; se declara.**
- **Chile** — la **Ley 21.719** de protección de datos entra en vigor el **2026-12-01**: siete días antes de este pase. Relevante porque un contrato inteligente que toque datos personales chilenos pasa a tener un régimen nuevo.
- **Uruguay** — primer país de la región en firmar el **Convenio Marco del Consejo de Europa sobre IA** (2025).

🔴 **El suministro es CERO y sin matices, igual que en los pases 26, 28 y 29.** Ningún artefacto abierto latinoamericano del plano apareció en el censo.

⚠️ **Calidad de fuente, declarada sin adornos: en su mayoría blogs comerciales con fechas y detalles inconsistentes.** Las dos piezas sólidas son académicas (SciELO México y una revista jurídica brasileña). **NO MEDIDOS: Colombia, Argentina, Perú.** **Y no se encontró ninguna ley ni acuerdo de compartición de datos entre Brasil y México**, que sería el análogo regional del objeto del art. 36 — habría que ir a ANPD, INAI y diarios oficiales.

**La oportunidad que se desprende:** la región **no compra conformidad** porque nadie la exige. Compra **admisibilidad probatoria** —que el contrato inteligente sostenga una obligación en juicio— y eso es un entregable de **trazabilidad y archivo**, es decir el **36(1)(c)** sin el art. 36. ⇒ **El mismo trabajo técnico, vendido por la puerta del litigio en vez de la del regulador.**


#### Añadido 2026-12-08 (pase 31) — LATAM · plano del resumen del contenido de entrenamiento: **ningún país de la región tiene el deber en vigor, y lo digo como MEDICIÓN, no como silencio**

**Estado medido, país por país:**

| País | Estado |
|---|---|
| **Perú** | 🟢 **El único con ley de IA promulgada: Ley N.º 31814**, publicada en El Peruano el **2023-07-05**. Es **ley marco**: **no le encontré deber de resumen de contenido de entrenamiento** |
| **Brasil** | **PL 2338: APROBADO POR EL SENADO, DETENIDO EN LA CÁMARA DE DIPUTADOS.** 🟢 **Esto RESUELVE la discrepancia que el pase 30 registró sin promediar.** Aparte, el TSE reguló *deepfakes* en propaganda electoral (**Resolución n.º 23.755/2026**) |
| **Chile** | Sin ley de IA (proyecto en el Congreso). Su **Ley 21.719** de protección de datos **entró en vigor el 2026-12-01**, hace una semana |
| **Colombia** | ~3 proyectos en trámite (p. ej. PL 43/2025); histórico de archivo alto |
| **México** | ~2 proyectos en trámite |

⇒ **La región sigue el modelo europeo en las DEFINICIONES — Brasil y Chile definen «sistema de IA» cerca del AI Act — pero el deber concreto de este plano NO EXISTE AÚN EN NINGÚN PAÍS LATINOAMERICANO.**

📌📌 **Y POR ESO EL *PITCH* DE LATAM ES DISTINTO AL DE LAS OTRAS TRES REGIONES, Y HAY QUE DECIRLO ASÍ: AQUÍ NO SE VENDE CUMPLIMIENTO, SE VENDE REQUISITO DE EXPORTACIÓN.** La ley que obliga a un proveedor latinoamericano es la **ajena**: **AB 2013** si pone el sistema a disposición de residentes de California, y el **art. 53(1)(d)** si pone un modelo GPAI en el mercado de la Unión. **El deber viaja con el mercado de destino, no con la sede.** ⇒ **El entregable es el mismo manifiesto, y el argumento de venta es acceso a mercado, no evitación de multa.**

⛔ **Anti-patrón explícito de la región:** prometer «conformidad con la ley de IA» a un cliente brasileño o chileno. **No hay ley que cumplir todavía.** Lo que hay es un manifiesto que habrá que tener el día que la haya, y que **hoy ya abre dos mercados**.

**Adopción, para dimensionar:** el BID describe la difusión de IA en la región como **temprana pero acelerando**, con casos en finanzas, salud, educación y gobierno (cumplimiento tributario en Brasil, identidad digital en Colombia, *fintech* en México). 🔴 **Oferta abierta propia de la región en este plano: CERO repos medidos.** De los 7 del tier del deber, **ninguno es latinoamericano** (3 EMEA, 2 EEUU, 1 India, 1 sin ubicación determinada). **Cero medido, no cero supuesto.**


#### Añadido 2026-12-09 (pase 32) — LATAM · límite del dato personal: **Brasil codificó en un ARTÍCULO VINCULANTE, con los factores ENUMERADOS, el test que Europa dejó en un considerando y tuvo que hacer operativo una sentencia**

**Texto primario LEÍDO** (`Licitei/leis`, `federal/br-federal-lei-2018-08-14-13709.md`, **110.657
B**, licencia **MIT** verificada del fichero), porque los dominios oficiales brasileños
**`planalto.gov.br` y `camara.leg.br` no resuelven** en este entorno y apliqué la regla del pase 31:
**busca el deber en el código antes de declararlo ilegible.**

**LGPD art. 5 III, verbatim:** «dado anonimizado: dado relativo a titular que **não possa ser
identificado, considerando a utilização de meios técnicos razoáveis e disponíveis na ocasião de seu
tratamento**».

**LGPD art. 12 caput, verbatim:** «Os dados anonimizados **não serão considerados dados pessoais**
para os fins desta Lei, **salvo quando o processo de anonimização ao qual foram submetidos for
revertido, utilizando exclusivamente meios próprios, ou quando, com esforços razoáveis, puder ser
revertido**.»

**LGPD art. 12 §1º — y esto es lo que no tiene Europa:** «A determinação do que seja razoável deve
levar em consideração **fatores objetivos, tais como custo e tempo** necessários para reverter o
processo de anonimização, **de acordo com as tecnologias disponíveis**, e a **utilização exclusiva de
meios próprios**.» **§3º** faculta a la **ANPD** a disponer sobre padrões y técnicas y verificar su
seguridad.

| | **RGPD (UE)** | **LGPD (Brasil)** |
|---|---|---|
| Artículo operativo sobre si el dato anonimizado sale del régimen | 🔴 **Ninguno** | 🟢 **Art. 12 entero** |
| Dónde vive el test de reidentificación | 🔴 **Considerando 26** + **sentencia C-413/23 P** | 🟢 **Art. 5 III + art. 12 caput** |
| ¿Enumera los factores? | 🔴 **No** | 🟢 **Sí: coste, tiempo, tecnologías disponibles, medios propios** |
| Define «pseudonimización» | 🟢 **Art. 4(5)**, para todo el reglamento | ⚠️ **Art. 13 §4º y sólo «para os efeitos deste artigo»** (salud pública) |
| Mandato al regulador para publicar técnicas | 🔴 No en el articulado | 🟢 **Art. 12 §3º** |

⇒ ***!!! **EN ESTA PREGUNTA CONCRETA EL ESTATUTO BRASILEÑO ES MÁS CODIFICADO, MÁS OPERATIVO Y MÁS LEGIBLE POR MÁQUINA QUE EL RGPD — Y LOS HUECOS SON EXACTAMENTE COMPLEMENTARIOS: EUROPA DEFINE LA PSEUDONIMIZACIÓN EN GENERAL Y NO TIENE ARTÍCULO DE ANONIMIZACIÓN; BRASIL TIENE ARTÍCULO DE ANONIMIZACIÓN Y DEFINE LA PSEUDONIMIZACIÓN SÓLO PARA UN ARTÍCULO. **CADA ESTATUTO CODIFICA LO QUE EL OTRO SE DEJA.** ESTO CONTRADICE LA SUPOSICIÓN POR DEFECTO DE ESTA KB («EUROPA REGULA, LATAM VA DETRÁS») Y SE COMPRUEBA LEYENDO LOS DOS TEXTOS.*** !!!

**Oportunidad, y es vendible hoy.** En LATAM el entregable puede ser **una REGLA con cuatro factores
nombrados**, citando el art. 12 §1º en cada uno —coste, tiempo, tecnología disponible, medios
propios— en vez del argumento relacional que exige EMEA. **Es el único régimen de los cuatro donde
el test y sus factores se pueden citar desde el articulado**, lo que abarata tanto la
implementación como la defensa ante una autoridad. Pieza local real:
`marcosmarf27/tecjustica-sigilo` (**MIT**, 32★), anonimizador de escritorio de PII para **textos
jurídicos brasileños**.

⚠️ **El estado regulatorio, con su fecha y su incertidumbre.** La **ANPD** tiene la anonimización y
la pseudonimización en su agenda regulatoria con consulta preliminar entre **enero y marzo de 2024**,
y un **borrador de guía sometido a consulta pública del 2026-06-09 al 2026-07-24**, con nota técnica
consolidando las aportaciones. **No está confirmado que la guía esté aprobada en definitivo** ⇒ **no
prometer conformidad con una guía que puede cambiar; prometer conformidad con el art. 12, que es
ley.** 🔵 Y un debate académico abierto que conviene conocer antes de una propuesta: si la
anonimización puede usarse para **excluir la LGPD sobre tratamientos ya irregulares** —cuestión que,
según sus autores, **ni la ANPD ni la doctrina han respondido**.

🔵 **Contexto de adopción:** una encuesta del **BID de mayo de 2026** sitúa en **85 %** las *startups*
no tecnológicas de la región que ya usan IA generativa (según el resumen de JPMorgan); el **WEF**
(enero 2026) sostiene que la región **va por detrás en CAPTURAR valor**, con los casos faro
concentrados en finanzas; **UBS** señala infraestructura, coste de implantación, retención de talento
e **incertidumbre regulatoria** como barreras. **Chile** se posiciona con **Latam-GPT**, modelo
abierto entrenado con datos latinoamericanos.

⚠️ **NO MEDIDO:** el texto de la LGPD **desde fuente oficial** (los dos dominios del Gobierno
brasileño **no resuelven DNS** aquí; lo leí de un espejo **MIT** en GitHub, que es **cercano a
primario, no primario**); **`lexifina/brazil-law` NO contiene la LGPD** —0 menciones de `LGPD` ni
`13709` en su README de 16.158 B—; el **texto del borrador de guía de la ANPD**; y el régimen de
anonimización de **México, Argentina, Colombia, Chile y Perú** en esta pregunta concreta, **ninguno
alcanzado**.

#### Añadido 2026-12-10 (pase 33) — LATAM · control de exportación de software criptográfico: **CERO artefactos, medido con control positivo de idioma — y el hallazgo es que México ADOPTÓ LA LISTA AJENA POR REFERENCIA**

##### ★★★ EL CERO, Y POR QUÉ ES UN DATO Y NO UN SILENCIO

| Consulta a nivel de repositorio | `total_count` |
|---|---|
| `controle exportação dual use` | **0** |
| `control exportaciones doble uso` | **0** |
| `SECEX Siscomex export control` | **0** |
| 🟢 **CONTROL POSITIVO** `nota fiscal eletrônica` | **296** |
| 🟢 **CONTROL POSITIVO** `facturación electrónica` | **1.454** |

⇒ ***!!! **LOS TRES CEROS SON AUSENCIAS REALES, NO UN ARTEFACTO DE INDEXACIÓN: EL PORTUGUÉS Y EL
ESPAÑOL ESTÁN RICAMENTE INDEXADOS EN GITHUB. NO EXISTE NI UN ARTEFACTO REGIONAL DE CONTROL DE
EXPORTACIÓN DE DOBLE USO EN NINGUNO DE LOS DOS IDIOMAS.*** !!! 📌 **Esto es exactamente lo que el
brief pide escribir en lugar de callar: una brecha informada. Y es la cuarta región del pase, no un
apéndice.**

##### ★★★ EL HALLAZGO REGIONAL: **EL PARÁMETRO APLICABLE EN MÉXICO NO ES DERECHO MEXICANO**

En **julio de 2026** México **modificó su acuerdo de diciembre de 2020** sobre bienes, software y
tecnologías de doble uso, **comprometiéndose a adoptar y mantener controles adicionales vigentes en
EE.UU.**, y consta la creación de un **Comité de Control de Exportaciones de Bienes de Uso Dual**.
**Procedencia: un registro de medidas comerciales y un documento de la Secretaría de Economía
(`snice.gob.mx`) fechado el 2026-07-20; `secondary`, no leído en fuente oficial (DNS no resuelve).**

⇒ ***!!! **PARA UN CENTRO DE ENTREGA EN MÉXICO, LA LISTA QUE APLICA ES LA **CCL ESTADOUNIDENSE** CON
ENVOLTORIO MEXICANO. UN RÉGIMEN QUE INCORPORA POR REFERENCIA LA LISTA DE OTRO PAÍS NO SE PUEDE
MODELAR COMO JURISDICCIÓN INDEPENDIENTE: SU VALOR ES UN PUNTERO, Y HAY QUE RESOLVERLO CONTRA LA
FUENTE EXTRANJERA Y CON **SU** FECHA.*** !!! 🟢 **Y eso convierte un problema en una ventaja
comercial: el trabajo de clasificación ECCN que se haga para un cliente estadounidense es
REUTILIZABLE para la operación mexicana, lo que no ocurre con ningún otro deber de esta KB.**

🔴 **Brasil y Argentina: NADA en 2026.** Buscado explícitamente y no encontrado (`G33-8`). Lo único
recogido es de fondo y no es citable como régimen: que la importación de cifrado en Brasil pasa por
**Siscomex**, y que el **Arreglo de Wassenaar no es vinculante** y se implementa a discreción de cada
país — lo que explica estructuralmente por qué la región puede no tener lista propia. **No inferir
pertenencia ni contenido de lista a partir de Wassenaar: es un hecho registral de cada Estado**
(misma clase de error que `travel` 49 documentó con los convenios de conducción).

##### Oportunidades — control de exportación de software criptográfico · LATAM

1. 🟢 **La más barata y la más defendible: vender el trabajo de EE.UU. DOS VECES.** Por la alineación
   de julio de 2026, una clasificación ECCN hecha para la operación estadounidense **sirve para la
   mexicana**. **Ningún otro deber de esta KB tiene esa propiedad** — en privacidad, accesibilidad o
   CRA hay que rehacer el análisis por jurisdicción.
2. 🟢 **Ser el primero, con coste medido en horas.** Los tres ceros de arriba significan que
   **cualquier** artefacto regional —una tabla de correspondencia CCL↔NCM, un cuestionario de
   *deemed export* en español y portugués— **es el primero que existe**. 🔵 Y hay precedente de que
   la contribución regional a un corpus ajeno es la aportación más rentable (`travel` 49 lo midió con
   `deadends.dev`).
3. 🟢 **El ángulo de centro de entrega, que es el negocio real de la región.** La pregunta del plano
   para LATAM no es exportar producto: es **si un ingeniero en São Paulo, Buenos Aires o Guadalajara
   puede recibir fuente cifrado de un cliente estadounidense o europeo**. Bajo el EAR eso depende de
   **su ciudadanía**, no de dónde se siente; bajo EU007 depende de **dónde esté la matriz**. **Es un
   dictamen de dos páginas que decide cómo se arma un equipo, y hoy nadie en la región lo ofrece
   sobre substrato abierto.**
4. ⚠️ **Lo que no se puede prometer:** que exista régimen brasileño o argentino aplicable al software
   criptográfico. **No está establecido** (`G33-8`), y afirmarlo sería vender una inferencia.
#### Añadido 2026-12-10 (pase 34) — LATAM · soberanía digital: **la región define la soberanía EXACTAMENTE como un servicio y no como un producto — «el acceso al código fuente no es suficiente» — y su catálogo público de 81 piezas es INVISIBLE para el instrumento de esta KB**

##### 🥇🥇🥇 EL HALLAZGO REGIONAL: LA DOCTRINA BRASILEÑA ES, LITERALMENTE, EL PLIEGO DE UN ENCARGO DE SERVICIOS

🔵 **Fuentes: Serpro (empresa federal de TI) y Convergência Digital, 2026. Vía búsqueda; ninguno de
los dos hosts resuelve desde este entorno.**

- El gobierno federal **redefine** la soberanía digital en la práctica: Brasil **seguirá usando
  hardware, software y servicios extranjeros**, y lo que busca es que **ninguna dependencia aislada
  pueda comprometer los sistemas públicos**. El objetivo declarado es **aumentar el control sobre la
  capa de software**, y **no** implica abandonar la Nuvem de Governo actual.
- 🥇 **Y la frase que vale el pase entero:** *«el acceso al código fuente no es suficiente — el país
  necesita dominio técnico efectivo sobre los sistemas críticos de la nube».*

📌 **Leer eso como lo que es: la región NO está comprando software soberano. Está comprando CAPACIDAD
DE OPERARLO.** Es la única de las cuatro regiones de este pase cuya definición oficial de soberanía
**nombra el servicio en vez del artefacto**. ⇒ **El plano LATAM de este pase no se gana con un repo;
se gana con un equipo que sepa operar y auditar lo que ya está desplegado.** Para Globant eso no es
una desventaja regional: **es la forma de demanda que mejor encaja con un estudio.**

##### 🔵 Los números de la región

| Dato | Valor | Reserva |
|---|---|---|
| **Software Público Brasileiro: piezas catalogadas** | **81** | 🔵 Portal citado por Serpro. ⚠️ **`softwarepublico.gov.br` NO RESUELVE desde este entorno: no pude auditar ninguna** |
| Brasil en el *ranking* de soberanía digital del Foro BRICS | **48.º de 80 países** | 🔵 Vía Serpro, agosto 2026 |
| Nuvem Brasileira: consulta de mercado | **MGI + Serpro + ABDI + BNDES** (sept. 2026) | 🔵 |
| Modelos de IA de Serpro | **modelos open source, alojados y ejecutados íntegramente en territorio nacional** | 🔵 Declaración del propio proveedor |
| Adoptantes de IA que planean escalar en 12 meses | **más de dos tercios** | 🔵 RSM 2026 |
| Organizaciones con marco formal de gobernanza de IA | **menos de 1 de cada 5** | 🔵 RSM 2026 |

##### 🔴 El suministro abierto regional de este plano: CERO, y esta vez con los señuelos enumerados

🟢 **Medido por mí.** Un pase anterior de esta KB registró que **Latam-GPT, la iniciativa soberana
más citada de LATAM, no tiene repo con 50★**. **Lo reproduzco y lo hago más fuerte**, bajando el piso
de estrellas a cero: `search/repositories q='latam-gpt'` → **total_count = 4**, y los cuatro son:

| Resultado | ★ | Qué es realmente |
|---|---|---|
| `alura-es-cursos/2134-gpt-python` | 6 | **Repositorio de un curso de Alura Latam** sobre GPT con Python |
| `AngelTroncoso/desafio_latam_GPT` | 1 | Un desafío personal |
| `manuel-morales-a/latam-gpt2-from-scratch` | 0 | Un GPT-2 reimplementado desde cero |
| `ChumiColores/latam-GPT-2` | 0 | Ídem |

🔴 **Ninguno es la iniciativa.** ⇒ **El cero no es un artefacto del piso de estrellas: es un cero
real, confirmado con el piso quitado y con los cuatro señuelos leídos uno por uno.** 🔵 Chile sigue
siendo señalado como líder regional y como impulsor del lanzamiento de Latam-GPT (febrero).

##### ⚠️ Y la limitación que hay que decir en voz alta, porque cambia el signo del hallazgo

🔴 **Las DOS cosas más importantes de este plano en LATAM son inauditables desde este entorno:** el
**Software Público Brasileiro** (81 piezas) y cualquier forja gubernamental regional, porque **sólo
resuelven hosts de GitHub**. **El «cero de suministro LATAM» de este pase es un cero MEDIDO EN
GITHUB, no un cero del mundo**, y es exactamente la misma ceguera que en EMEA hace que openDesk
—200.000 usuarios— no aparezca. **Ese paralelismo es el resultado estructural del pase:**

📌 **Los dos programas estatales de software más grandes medidos en este pase —openDesk (Alemania) y
Software Público Brasileiro— están FUERA de GitHub, y el único que está dentro (La Suite, Francia) es
también el único sobre el que un estudio puede trabajar hoy sin pedir permiso a nadie.** La
visibilidad en GitHub no mide importancia: **mide accesibilidad**, y accesibilidad es precisamente lo
que un estudio necesita.

##### Oportunidades — soberanía digital del puesto de trabajo · LATAM

1. 🟢 **Operación y auditoría, no migración.** La doctrina oficial pide **dominio técnico efectivo**.
   Entregable: capacidad de operar, auditar y sustituir — con SLA, no con licencia.
2. 🟢 **El puente que la región no tiene y Francia sí:** La Suite es **MIT** y por tanto
   **re-licenciable y empaquetable** para un organismo latinoamericano, al contrario que Nextcloud
   (AGPL-3.0) u openDesk (inalcanzable). **Es el único camino abierto y limpio hacia un puesto de
   trabajo soberano regional, y hoy nadie lo está recorriendo.**
3. 🟢 **Auditoría del catálogo brasileño (81 piezas) como primer encargo.** Nadie ha publicado el
   censo de licencias de ese catálogo — **yo no pude, por red, y lo declaro**. Para un cliente con
   acceso, es un trabajo de días y no existe.
4. ⚠️ **Lo que NO hay que prometer:** suministro abierto regional de este plano. **No existe en
   GitHub** (medido, con señuelos enumerados) y **lo de fuera de GitHub no fue medido** (`G34-5`).
5. ⚠️ **Hueco declarado (`G34-6`):** México, Argentina y Colombia no quedaron medidos en este plano.
   Lo que hay arriba es **Brasil + una mención a Chile**.

#### Añadido 2026-12-11 (pase 35) — la reserva legible por máquina en LATAM: **Brasil reconoce opt-out Y REMUNERACIÓN, y NO FIJA FORMATO — el hueco más grande y menos ocupado del plano**

**El hecho que ordena la región:** el **PL 2338/2023** brasileño, **aprobado en el Senado en
12-2024** y **todavía en la Cámara de Diputados** (último registro hallado: **11-2026**, pendiente
de dictamen, con **37 proyectos anexados**), contiene:

- **Art. 63** — excepción de minería **estrecha**: sólo instituciones científicas, de investigación,
  educativas, museos, archivos y bibliotecas, con acceso lícito y **sin fin comercial**.
  🔴 **Los proveedores comerciales de IA NO están cubiertos.**
- **Art. 65** — **derecho de oposición (opt-out) y REMUNERACIÓN**, canalizable por **gestión
  colectiva** (Ley 9.610/1998) o negociación directa.

🥇🥇 **Y el dato que crea la oportunidad: el texto del Senado NO ESTABLECE FORMATO TÉCNICO**, a
diferencia de la exigencia europea de legibilidad por máquina. ⇒ **Quien tenga el emisor desplegado
cuando la Cámara vote será el formato que la reglamentación acabe describiendo.**

🔵 Contexto regional: **Uruguay fue el primer país latinoamericano en firmar el convenio de IA del
Consejo de Europa** (2025); ningún país de la región tiene **régimen de IA plenamente armonizado**;
y **LATAM representó el 1,12 % del gasto mundial en IA en 2025** (Thomson Reuters) — **cifra de
tercero, no verificada por mí**.

##### Oportunidades — reserva legible por máquina · LATAM

1. **Emitir RSL, no `robots.txt` a secas** (Receta 71): RSL es **el único de los cinco formatos que
   expresa PRECIO** (*pay-per-crawl*, *pay-per-inference*), y **la remuneración del art. 65 necesita
   un término económico**, no sólo una prohibición. **El encaje es exacto y nadie lo está haciendo.**
2. **Conectar con la gestión colectiva existente** (Ley 9.610/1998): **la infraestructura jurídica
   ya existe; lo que falta es el emisor técnico.** Es una venta a entidades de gestión, no sólo a
   publicadores.
3. **Publicar el perfil como especificación abierta** para ocupar el vacío de formato antes del voto.

⚠️ **Riesgo que publico junto a la oportunidad:** es un **PROYECTO, no ley**; la Cámara puede
cambiar el texto del Senado y hay 37 proyectos anexados. **Es una apuesta con fecha, no un
cumplimiento** (`G35-6`).

⛔ **NO MEDIDO en esta región:** el texto de los arts. 63 y 65 **no fue leído de primera mano**;
México, Argentina, Colombia y Chile: **sin medir en este plano**; **suministro abierto LATAM de este
plano: no encontré ni un repo con dueño latinoamericano** — y lo registro como **cero de GitHub**,
no como cero del mundo.

#### Añadido 2026-12-11 (pase 36) — LATAM · evidencia de conformidad del dispositivo conectado: **Brasil es la jurisdicción MÁS ESTRICTA DEL MUNDO en este plano, y el resto de la región es un CERO MEDIDO**

🥇🥇🥇 **El hecho que ordena la región, y es el hallazgo del pase: Brasil es la única jurisdicción
del mundo donde este deber es a la vez OBLIGATORIO, CERTIFICADO POR TERCERO y AUDITADO.** El
**Acto 77/2021 de Anatel** fija requisitos de ciberseguridad para equipo terminal con conexión a
internet y para infraestructura de red —actualización de software/firmware, gestión remota,
instalación y operación, acceso a la configuración—, es **obligatorio** y su ruta es la
**homologación**, con certificado de organismo designado y aprobación de Anatel **antes de la
venta**. Y el **Acto n.º 16417 (11-2024)** añade **auditoría de ciberseguridad obligatoria**, en
vigor desde el **2025-11-26**, realizada por **organismos de certificación designados (DCB)**
reconocidos por Anatel. ⚠️ **ETSI EN 303 645 puede usarse para cumplir, pero no es obligatorio.**

🥇🥇 **Y el requisito que convierte el deber en SERVICIO en vez de software: el fabricante
extranjero debe designar REPRESENTANTE LEGAL LOCAL y ensayar en LABORATORIO ACREDITADO EN BRASIL.**
⇒ **Es la única región donde el deber genera trabajo físicamente local e inexportable.** 📌 **Para
Globant LATAM eso no es una barrera de entrada: es el foso.** Un competidor remoto no puede
prestarlo, y el entregable —expediente + auditoría— es precisamente lo que un estudio
industrializa.

📌 **Severidad comparada, medida y asertada en código** (`compose/patterns.md`, Receta 73):
**Brasil 4 > UE/RU 3 > Singapur/Japón 2 > Estados Unidos 1 > México 0.** **Es el reverso del orden
que supone la industria.** Y es la **quinta vez** que esta KB mide LATAM por delante de su propia
narrativa (pases 15, 19, 20, 23): **conviene dejar de tratarlo como sorpresa y empezar a tratarlo
como expectativa por defecto.**

🔴🔴 **El resto de la región es un CERO MEDIDO, no un silencio. Busqué los tres explícitamente:**

| País | Qué hay | Qué NO hay |
|---|---|---|
| **México** | **NMX-I-1362-NYCE-2021**, **voluntaria** (procedimiento de cifrado para transmisión en IoT). El IFT fue **disuelto y sustituido por la CRT**, con dos normas técnicas de RF ahora obligatorias (las homologaciones previas **no** requieren recertificación) | ⛔ **Sin ley de ciberseguridad** — la Ley General seguía **pendiente en el Congreso** a finales de **10-2026** — y **sin legislación específica de IoT** |
| **Chile** | **Ley 21.663** (marco de ciberseguridad) **en vigor**, aplicable desde 2025 a prestadores de servicios esenciales; certificación obligatoria **sólo para «operadores de importancia vital»**, por organismos autorizados por la **ANCI** | ⛔ **No es un régimen de PRODUCTO.** Y **SUBTEL pasó a autodeclaración** para la mayoría de los SRD (**02-2026**): el control de radio se **relajó**, no se endureció |
| **Argentina** | Reforma **RAMATEL de ENACOM**, con pleno efecto previsto el **2026-09-01**, organismos terceros y validez indefinida | ⛔ Es **certificación de radio**, **no de ciberseguridad de dispositivo** |

⚠️ **Consecuencia comercial, y es un error de hecho frecuente: BRASIL NO REPRESENTA A LATAM en este
plano.** Es la **excepción** de la región. Vender «cumplimiento LATAM» a partir del régimen
brasileño es incorrecto en México, Chile y Argentina, donde **no hay deber de producto que cumplir**.

### Qué se vende aquí

- ✅ **El expediente de homologación + la auditoría del Acto 16417**, con el laboratorio local como
  parte del alcance. Es el entregable más grande del plano en cualquier región.
- ✅ **La puerta de entrada al mercado brasileño para el fabricante extranjero** (representante
  legal + ensayo local): un servicio recurrente, no un proyecto.
- ✅ **En México, Chile y Argentina: el régimen EUROPEO o BRASILEÑO como el deber que de verdad
  aplica**, porque el fabricante que exporta responde ante ellos aunque su país no le exija nada.
- ⛔ **NO vender cumplimiento de producto en México, Chile o Argentina.** No existe.

⛔ **NO MEDIDO en esta región:** texto vigente del Acto 77 **no leído** y conflicto de año en el
acto marco de Anatel (**2436/2021** vs **2436/2023**) — **`G36-7`**; Colombia, Perú y el Caribe
**no medidos**; ninguna fuente primaria alcanzable (`G36-1`).


#### Añadido 2026-12-12 (pase 37) — LATAM · identidad del componente de software: **un CERO MEDIDO, no un silencio — y el cumplimiento llega igual, por la puerta de la exportación**

🔴 **Lo primero, dicho sin adornos: NO ENCONTRÉ NINGÚN INSTRUMENTO DE SBOM NI DE IDENTIFICACIÓN DE
SOFTWARE EN NINGÚN PAÍS DE LA REGIÓN.** Busqué explícitamente por Brasil y México con términos de
SBOM y ciberseguridad de software, y **las fuentes devuelven regulación de IA y de datos
personales, no de cadena de suministro de software**. ⚠️ **Y declaro el límite del instrumento: es
un cero de MI BÚSQUEDA, con hosts primarios bloqueados (`G37-1`); no es una prueba de que no
exista.** 📌 **`P37-7` predijo que LATAM quedaría última en este plano y que tendría que escribirlo
como hueco medido: ACERTÓ, y es el único acierto del pase que preferiría haber fallado.**
🥇 **Y conviene subrayar el contraste con el pase 36 de esta misma KB, que midió LATAM como la
jurisdicción MÁS ESTRICTA DEL MUNDO en evidencia de conformidad de dispositivo conectado
(Brasil).** ⇒ **La severidad regional NO es una propiedad de la región: es una propiedad del PLANO.
La misma LATAM es la primera en un plano y la última en el de al lado. Dejar de hablar de
«madurez regulatoria de LATAM» en abstracto.**

**Lo que sí existe, que es gobernanza de IA y de datos, no de componente:**

| País | Estado medido |
|---|---|
| **Perú** | 🥇 **La ÚNICA ley de IA promulgada de la región** |
| **Brasil** | **PL 2338/2023**: aprobado por el **Senado en dic. 2024**, en la **Cámara desde mar. 2025**. ⚠️ **Las fuentes discrepan**: una dice aplazado tras las elecciones de octubre, otra que la ventana legislativa **se cerró en agosto de 2026 sin votar**, lo que lo empuja a **2027**. Sí vigente: **Decreto 12.880/2026**, con deberes de transparencia, evaluación de riesgo y salvaguardas para **IA generativa conversacional accesible a menores** |
| **México** | **Sin ley de IA.** En **feb. 2026** propuso un **régimen de IA basado en riesgo DENTRO de su ley de datos personales**; **LFPDPPP y LGPDPPSO** vigentes desde **2025-03-21** |
| **Chile** | Proyecto de IA basado en riesgo, en desarrollo activo |

🥇 **Y aquí está la lectura comercial que SÍ aguanta sin ninguna ley local, que es el verdadero
hallazgo de la región:** **el proveedor latinoamericano de software queda sujeto al CRA y a los
mínimos de CISA NO por su derecho interno, sino por EXPORTAR.** Un fabricante europeo que incorpora
un componente de un proveedor brasileño o mexicano **le pasa el deber por contrato**, porque el CRA
**prohíbe al upstream poner el marcado CE** (hallazgo del pase 29 de esta KB) pero **no le impide
exigir el expediente**. ⇒ 🥇 **En LATAM el cumplimiento de este plano es EXTRATERRITORIAL y llega
por la cadena de suministro, no por el boletín oficial.** **Eso cambia a quién se le vende: no al
área de compliance —que no tiene obligación que citar— sino al área COMERCIAL, que está perdiendo
contratos de exportación por no poder entregar un SBOM reconciliado.**

🔵 **Oportunidad, y es la más fácil de cerrar de las cuatro regiones precisamente porque no hay
norma local que discutir:** el **expediente de exportación** — `Receta 77` + `Receta 79` empaquetadas
como **entregable único por producto**, en CycloneDX + purl, con la lista de componentes no
reconciliables y su motivo. **Se vende como requisito de cliente, no como cumplimiento regulatorio**,
y por tanto **no depende de que el PL 2338 se vote nunca.**

#### Mandato de factura electrónica — LATAM (pase 38, 2026-12-12)

🥇🥇🥇 **LA REGIÓN LÍDER DEL MUNDO EN ESTE PLANO, Y ESO INVIERTE LA FORMA QUE ESTA FLOTA HA
PUBLICADO SEIS VECES.** `financial` p33, `legal` p37, `healthcare` p33, `media` p99, `retail` p37 y
`travel` p53 se cazaron a punto de venderle a LATAM un cumplimiento que su ley no exigía. **Aquí es
al revés: LATAM tiene el deber más antiguo y más duro de las cuatro regiones.** Fuentes
**SECUNDARIAS** (`G38-1`):

- **Brasil (NF-e)** — **el sistema de *clearance* de referencia mundial**, y el más antiguo.
  ⚠️ **Conflicto de fuentes registrado y NO promediado (`G38-2`): 2005, 2006 y 2008** según la
  fuente; el despliegue nacional se describe desde **2008** y la operación «desde 2006». **SEFAZ
  valida la factura ANTES de que exista legalmente.**
- **Brasil, lo que pasa AHORA:** **NFS-e nacional obligatoria desde 2026-01-01**, y los campos de
  **CBS/IBS** de la reforma tributaria entran en **cinco oleadas**: **2026-08-03, 2026-10-01,
  2026-11-15, 2026-12-01 y 2027-01-01**. ⇒ **Es trabajo de este trimestre, no una previsión.**
- **México (CFDI)** — *clearance* vía **PAC**, que timbra y transmite al **SAT**. Obligatorio desde
  **2014** según la mayoría de fuentes; **una tabla dice 2010** (`G38-2`).
- **El resto de la región** es *clearance* también: las fuentes nombran **Chile, Colombia, Perú y
  Ecuador** en el mismo modelo.

**Substrato: abundante, maduro y —esto refuta mi predicción `P38-4`— con las tres licencias.**
`nota fiscal` **1.816** repos · `CFDI` 1.567 (limpio: `CFDI SAT mexico` **125**) · `nfe sefaz`
**192**. Brasil: [wmixvideo/nfe](https://github.com/wmixvideo/nfe) **773★ Apache-2.0** (el techo del
plano entero), [TadaSoftware/PyNFe](https://github.com/TadaSoftware/PyNFe) 601★ **LGPL-3.0**,
[nfewizard-org/nfewizard-io](https://github.com/nfewizard-org/nfewizard-io) 334★ **GPL-3.0**.
México: **las tres filas son MIT** (`phpcfdi/sat-ws-descarga-masiva` 201★,
`SAT-CFDI/python-satcfdi` 177★, `eclipxe13/CfdiUtils` 148★). ⚠️ **Chile es una excepción medida: su
capa específica tiene techo 14★** (`tonicanada/erpnext_chile_factura`, Apache-2.0), así que **la
abundancia de LATAM es brasileña y mexicana, no regional.**

⇒ **Oportunidad, y es de naturaleza distinta a la de las otras tres regiones: no se vende
«preparación», se vende OPERACIÓN DE UN RÉGIMEN VIGENTE.** Lo concreto de este trimestre es
**absorber las cinco oleadas CBS/IBS sobre un emisor que ya factura**, con `wmixvideo/nfe`
(Apache-2.0, revendible) como base y el expediente de la Receta 83 para no congelar las fechas.
**Y el conector México↔Brasil sobre `gobl` (Apache-2.0) es el entregable multi-país, porque los dos
son *clearance* con autoridades y formatos distintos.**


#### Función de seguridad definida por software — LATAM (pase 39, 2026-12-13)

🥇 **EL DEBER MÁS VIEJO Y MÁS DURO DE LAS CUATRO REGIONES, y un techo de 1★: la inversión se repite y ROMPE la ley de la fecha.**

**El instrumento:** la **NR-12 brasileña** (*Segurança no Trabalho em Máquinas e Equipamentos*),
cuya versión vigente resulta de la **revisión profunda de 2010**. No es autorregulación ni norma
voluntaria: es **norma reglamentadora del Ministerio del Trabajo**, con **inspección laboral** y
poder de **paralizar una planta**. ⇒ **Es más antigua que el Reglamento europeo en dieciséis años y
más coercitiva que él hoy, porque el europeo todavía no se aplica.** **Segundo pase consecutivo en
que la forma de LATAM se invierte respecto al supuesto** (el pase 38 lo publicó como titular 229).

**Grado de fuente, declarado (`G39-6`):** la última alteración que **converge** entre fuentes es la
**Portaria MTE n.º 344 de 2024-03-21** (que sacó del glosario de la NR-12 las definiciones de
normas técnicas y las concentró en la NR-01). Una fuente **única** menciona además la **Portaria
MTE 1.758/2026**, que actualizaría la tipificación de infracciones de varias NR incluida la NR-12;
**no verificada en gov.br, NO CITABLE**. ⚠️ **Y una advertencia de higiene: varias páginas del
sector describen cambios de 2026 con numeración de ítems que no existe en la norma. No usar prosa
del sector como fuente de la norma.**

**El tier abierto, medido con sondas en portugués: 6 filas, techo 1★.**

| Repo | Licencia | ★ | Qué es |
|---|---|---|---|
| [DanielGMT/NR12Consolidado](https://github.com/DanielGMT/NR12Consolidado) | 🔴 NONE | **1** | Web para generar *laudos* de seguridad del trabajo. **El techo de la región** |
| [rybeirosilva-beep/gestao-nr12-msr](https://github.com/rybeirosilva-beep/gestao-nr12-msr) | 🔴 NONE | 0 | Inventario y adecuación de máquinas conforme a la NR-12 |
| [FelipeLeiteSSTMA/nr12-seguranca-maquinas](https://github.com/FelipeLeiteSSTMA/nr12-seguranca-maquinas) | 🔴 NONE | 0 | Identificación de peligros y evaluación de riesgos |
| [Amadeuscosta/avaliacao-nr12](https://github.com/Amadeuscosta/avaliacao-nr12) | 🔴 NONE | 0 | Evaluación NR-12 de puentes grúa |
| [ebiossanto/IA-RESEARCH-QESCUDO-NR12](https://github.com/ebiossanto/IA-RESEARCH-QESCUDO-NR12) | **MIT** (1.072 B → `fe2a9817987f`) | 0 | *Q-ESCUDO*: oráculo de diagnóstico y contrafactuales para funciones de seguridad. **La única fila con licencia de toda la región** |
| [claratecnocursos/NR12-SEGURANCA-MAQ-LEROY](https://github.com/claratecnocursos/NR12-SEGURANCA-MAQ-LEROY) | 🔴 NONE | 0 | Material de curso |

🔥 **ESTE ES EL BRAZO QUE ROMPE LA LEY DE LA FECHA, y lo declaré en el sobre ANTES de medir para no
ajustarlo después.** Si «la fecha crea el tier» bastara, un deber de **2010** con fiscalización real
tendría tier. **Tiene 6 repos, 5 sin licencia y techo de 1★.** ⇒ 📌 **Hace falta una SEGUNDA
condición: el deber tiene que DESCARGARSE CON SOFTWARE.** La NR-12 se descarga con **chapa,
enclavamientos físicos y un técnico firmando un *laudo***; el Reglamento europeo de 2027 exige
**documentación, trazabilidad y lógica verificable**, que es código. **LEY FINAL:
FECHA (como distancia) × DESCARGABILIDAD POR SOFTWARE.**

⚠️ **Y el ruido que lo acompaña (modo #125): `NR-12` como término de búsqueda devuelve 447 filas y
CERO del plano** — tokeniza `NR`+`12` y su techo es `NeuralScreen` (1.494★, *upscaling* de vídeo).
**El acrónimo de la norma de seguridad de máquinas más estricta del hemisferio es inconsultable sin
acotarlo en portugués.** Las 6 filas de arriba sólo aparecen con `"NR-12" seguranca`,
`NR12 maquinas` y `"seguranca de maquinas"`.

**Contexto regulatorio de IA (terceros):** la **ANPD** brasileña pasó a **agencia reguladora plena
el 2026-02-25** y tiene asignado el papel de regulador de IA; el marco general de IA sigue en
tramitación. Comentaristas describen que la región **sigue el modelo europeo**. ⚠️ **No es del
plano**: ninguna de estas piezas regula la seguridad de maquinaria.

⇒ **Lo que se vende aquí: ADECUACIÓN, no cumplimiento documental.** El comprador brasileño no
necesita que le expliquen que tiene un deber — lo tiene desde 2010 y le inspeccionan. Necesita
**inventario de parque, priorización y el *laudo***, que es exactamente lo que hacen las dos
primeras filas de la tabla y lo hacen sin licencia. **La oportunidad es el tier vacío de HERRAMIENTA
LICENCIADA sobre un deber con demanda ya demostrada** — la situación inversa a EMEA, donde hay 20
herramientas y ningún usuario.

⚠️ **Brecha (`G39-11`): México NO se sondeó** (`NOM-004-STPS`). **En este eje LATAM la sostiene
Brasil sola**, igual que APAC la sostuvo Australia sola en el pase 54 de `travel`.

#### Pase 40 (2026-12-14) — **seguridad del origen de ruta: la única región cuyo REGISTRO escribe y mantiene el validador, con licencia permisiva — y la que menos valida del mundo**

🔴 **La predicción de este pase falló aquí, y conviene que quede escrito.** `P40-4` predijo la tercera
inversión consecutiva de LATAM, con LACNIC primera en adopción. **No lo es:** cobertura de ROA IPv4
**LACNIC 74,5 %**, cuarta de cinco (RIPE 82,1 · APNIC 80,1 · LACNIC 74,5 · AFRINIC 73,4 · ARIN 56,5);
validación **13,9 %, penúltima** (Georgia Tech 2026-11-01 y APNIC 2026-02). ⇒ 📌 **La inversión de
LATAM es propiedad de CIERTOS planos — deber jurídico antiguo y coercitivo —, no de la región. Dos
pases seguidos no hacen una ley.**

🥇🥇 **Pero la región gana otra cosa, y es la más vendible del plano entero: es la ÚNICA cuyo registro
publica y mantiene un validador de producción con licencia permisiva.**
[`NICMx/FORT-validator`](https://github.com/NICMx/FORT-validator) — **MIT (1.067 B / `9c08e3428fe9`,
leída por bytes), 65★, 933 commits, primer commit 2018-08-16, empujado 2026-12-10** — proyecto
conjunto de **LACNIC y NIC México**, con el objetivo declarado de coordinar el despliegue de RPKI en
América Latina y el Caribe. Añadió **validación de ASPA en la 1.7.0 (julio de 2026)**, LACNIC anunció
**creación y publicación de objetos ASPA en MiLACNIC** en LACNIC 46 / LACNOG 2026, y **FORT 2.0** trae
arquitectura modular y **más de 50 optimizaciones y correcciones**.
Y además [`LACNIC/barry`](https://github.com/LACNIC/barry) (**MIT**, 3★, empujado 2026-10-30): un
**generador de repositorios RPKI deliberadamente MALOS** para probar validadores. **Ningún otro
registro del mundo publica una herramienta así.**
**Comparación que cierra el punto, y está medida:** ARIN publicó un módulo de Puppet de 1★ para
desplegar el validador de otro; RIPE NCC **archivó los suyos en 2021**; APNIC publica **8
demostradores**; **NIC México lleva ocho años manteniendo uno de producción, MIT, con 933 commits.**

⚠️ **El aviso técnico que vale dinero en un despliegue:** `FORT` valida ASPA **pero su versión de RTR
por defecto es 0**, así que **el router no recibe los datos ASPA hasta que alguien cambia esa
opción**. Es el tipo de ajuste que un cliente da por hecho y no está hecho.

🔵 **Control intra-región del arco muerto, que es también el hallazgo de método.** El mismo NIC México
tiene un brazo parado: la familia [`rdap-*`](https://github.com/NICMx/rdap-core) — **10 repositorios
Apache-2.0, 2–13★, último empuje entre 2019 y 2023**. **Y la diferencia se lee en el primer commit:**
el brazo vivo lo firma `ydahhrk@gmail.com` **sostenido ocho años**; el brazo muerto lo firman
`david.alpuche@itesm.mx` y **`L00000185@L00000185L01.svcs.itesm.mx` — una matrícula en una máquina de
campus del Tec de Monterrey.** ⇒ 📌 **El correo del cometedor en el primer commit dice más del destino
de un repositorio que el nombre de la organización que lo firma**, confirmando `R73-6` de `travel`
desde dentro de LATAM.

**Oportunidad, concreta:** la región **escribe la herramienta y no la usa** (13,9 % de validación).
El encargo es despliegue y operación — **y con una ventaja competitiva real: el validador es de la
región, es MIT y se puede integrar en un producto cerrado.** Para una oferta de Globant, es el único
sitio del mundo donde «seguridad de enrutamiento» y «tecnología de la región» son la misma frase.

#### Pase 41 (2026-12-14) — **LATAM: 0 de 190 commits del vocabulario, y el control intrarregional demuestra que es FRONTERA DE ESTÁNDAR, no falta de capacidad**

**La ausencia, con denominador y unidad (obligación 9): 0 commits de 190 ATRIBUIBLES** en
`open-telemetry/semantic-conventions-genai`. Ni una organización latinoamericana firma el
vocabulario. **Y 0 repositorios** en los tres controles negativos inventados
(`genai-semconv-latam`, `agentobservability-brasil`, `semconv-genai-mexico`).

🥇🥇 **Pero el control intrarregional DISPARA, y eso cambia el diagnóstico por completo.** La
región sí produce en el plano adyacente, y se puede nombrar:

| Repo | ★ | Qué es |
|---|---|---|
| `github.com/renatogroffe/observabilidade-foundry-build-localhost-sp-2026` | 18 | Stack de observabilidad de IA, **São Paulo, 2026** |
| `github.com/platzi/platzi-store-agent` | 8 | Agente de referencia de **Platzi** (Colombia) |
| `github.com/renatogroffe/observabilidade-stack-grafana_tech-summit-2026-08` | 5 | Stack Grafana de una cumbre técnica brasileña |
| `github.com/renatogroffe/ia-observabilidade-testes-mcps-grafana-k6_devpira-grafana-day-2026-10` | 4 | 🥇 **Observabilidad de IA + MCP + k6**, Grafana Day Brasil, octubre 2026 |
| `github.com/IsilmeL/observabilidade` | 2 | Material de observabilidad en portugués |

**Cinco filas reales, verificadas.** `observabilidad agentes` = **48 repositorios**;
`observabilidad IA` = **138**; 🔴 **`llm observability brasil` = 0**.

🥇 **La conclusión que se vende, y está probada DESDE DENTRO de la región:** en LATAM hay gente
montando observabilidad de agentes con Grafana, k6 y MCP, dando charlas y publicando el código —
a **2, 4, 5, 8 y 18 estrellas**. **Lo que no hay es presencia en el ÓRGANO que define el
vocabulario.** Eso no es una brecha de capacidad: **es una frontera de estándar**, exactamente el
mismo hallazgo que `travel` probó para DATEX II en su pasada 73, y se prueba igual: **midiendo
dentro de la región, no asumiendo el cero.**

**Regulación, y es el eje donde LATAM va por delante de su reputación.** 🥇 **Perú tiene la primera
ley de IA promulgada de América Latina.** Brasil: el **PL 2338/2023** pasó el Senado en diciembre
de 2024 y **sigue en la Cámara de Diputados**; una fuente afirma que no llegó a votarse antes de
las elecciones de octubre de 2026 y podría irse a 2027. 🥇 **Mientras la ley duerme, la ANPD
gobierna por la LGPD: el 21 de agosto de 2026 abrió dos procesos de monitorización contra
herramientas de IA generativa, con 22 agentes notificados y diez días hábiles para responder.**
México: propuesta de Ley Federal **aún en discusión**, **Plan Nacional de IA 2026** publicado en
septiembre, y 🔴 **el país ya disolvió su autoridad de protección de datos (INAI)**.
**Adopción vs. inversión:** la región concentra el **14 % de las visitas globales a soluciones de
IA** y sólo el **1,12 % de la inversión global en IA**.

🔴 **Brecha declarada, no disimulada (`G41-5`): no encontré NI UNA fuente sobre marcos de
observabilidad de agentes en Brasil o México.** El artículo académico sobre IA agéntica en
Latinoamérica identifica brechas de infraestructura, idioma, regulación y acceso, **pero no trata
observabilidad**. **Publico el vacío con su alcance, no un proxy.**

🥇 **Oportunidad.** El argumento LATAM de este pase **no es el vocabulario**: es que **la
obligación llega por la vía del dato personal y del regulador sectorial, no por una ley de IA** —
y que **la ANPD ya está notificando con plazo de diez días**. El encargo es **trazabilidad de
agentes defendible ante un requerimiento de la ANPD en diez días hábiles**, montada sobre
`openllmetry` u `openinference` (Apache-2.0, embarcables) con **captura de contenido por
referencia**, que es justo lo que exige una respuesta a un regulador de datos personales.



#### Pase 42 (2026-12-15) — **el remitente autenticado: la región donde «adopción» se lee 8,9 % o 59,3 % el mismo año, y donde el instrumento es el hallazgo**

🔴 **Mandato: NO HAY.** No se encontró evidencia de obligación vinculante de autenticación de
correo en Brasil ni en México. **Unidad y denominador: 0 instrumentos vinculantes localizados
sobre 2 países consultados, canal `WebSearch` modo extendido, sin host primario de regulador.**
⚠️ **Una ausencia consultada no es una ausencia probada: es una ausencia DECLARADA, y aquí la
declaro.**

🥇🥇 **Y LATAM aporta el hallazgo metodológico más vendible de todo el pase, que no es regional
sino universal: el mismo país mide 8,9 % y 59,3 % de «adopción de DMARC» en el mismo año, sin que
nadie mienta.**

| País | Cifra | **Qué mide en realidad** | Fuente |
|---|---|---|---|
| **Brasil** | **59,3 %** | tiene **algún** registro DMARC publicado | Red Sift |
| **Brasil** | **20,7 %** | política en **`p=reject`** | PowerDMARC (informe LATAM 2026) |
| **Brasil** | **8,9 %** | «protección completa» | DmarcDkim (sept. 2026) |
| **México** | 47,4 % · **16,2 %** · ~9,7 % | las mismas tres unidades, en el mismo orden | las mismas tres fuentes |

**Dispersión: 6,7× sobre el mismo país y el mismo año.** 🔧 **Las tres cifras son correctas; lo que
falta en las tres es la unidad.** **Ninguna propuesta de Globant debe citar «adopción de DMARC»
sin decir cuál de las tres es.**

🥇 **El dato que sí ordena la región y que nadie suele contar: México tiene la MAYOR precisión de
configuración SPF de LATAM (96,2 %) y a la vez el ÚLTIMO puesto regional en aplicación DMARC
(16,2 % `p=reject`).** 🔧 **Eso no es contradictorio: es el perfil exacto de un mercado que ya hizo
la parte técnica barata (publicar un registro) y no ha hecho la cara (pasar a `reject` sin romper
el correo legítimo). Es, literalmente, trabajo de consultoría pendiente y medido.**

🔴 **Control intra-región, para que la ausencia no se confunda con incapacidad:** de los 20
repositorios de la cohorte de este pase, **0 tienen dueño latinoamericano** —
**denominador 20, unidad REPOSITORIOS** — y los dos controles inventados
(`globant/dmarc-latam-control`, `CERT-Polska/dmarc-nonexistent-control`) dan `ls-remote` fallido,
como debe ser. **Pero la región sí publica en planos vecinos** (esta KB lo midió en pases
anteriores), **así que la ausencia aquí es de ESTE plano y de este corpus, no de la región.**

**Oportunidad concreta:** el perfil mexicano (SPF correcto, DMARC sin aplicar) es un **encargo
acotado y repetible**: inventario de remitentes legítimos desde los informes RUA, y migración
`none → quarantine → reject` por fases. **Las piezas son permisivas (`parsedmarc` Apache-2.0,
`checkdmarc` Apache-2.0) ⇒ el entregable puede ser cerrado y revendible.**

> **Actualización del pase 43 (2026-12-15) — 🥇🥇🥇 LATAM REFUTA LA PREDICCIÓN SELLADA DE ESTE
> PASE POR LOS DOS LADOS, Y ES EL MEJOR RESULTADO DE LA PASADA.**
> **Yo sellé `P43-6`: «0 dueños latinoamericanos en la cohorte, con control intrarregional ⇒
> frontera de estándar, no brecha de capacidad». Las dos mitades cayeron.**
> 🥇🥇 **(1) EL LADO DEL DESPLIEGUE: LATAM TIENE EL NÚMERO MÁS ALTO DEL MUNDO EN ESTE PLANO.** El
> caso de estudio de la FIDO Alliance sobre **Banesco Banco Universal (Venezuela)** declara
> **2,2 millones de usuarios autenticándose con *passkeys* de forma regular, ≈92 % de los usuarios
> activos, y 12 millones de transacciones sin contraseña en el año.** **Compárese con Singapur
> (65 % con una *passkey* activada) y con el 88 % de conocimiento de China e India.** ⇒ **Ningún
> despliegue citado en este pase, en ninguna región, supera el 92 % de Banesco.**
> 🥇🥇🥇 **(2) EL LADO DE LA PRODUCCIÓN: HAY UN DUEÑO LATINOAMERICANO EN LA COHORTE Y MANTIENE LA
> PIEZA CANÓNICA DE SU LENGUAJE.** `cedarcode/webauthn-ruby` — **MIT, 784 estrellas, 1.121 commits,
> último commit 2026-12-01** — es la gema WebAuthn de referencia de Ruby, y `cedarcode/fido_metadata`
> (MIT) resuelve los metadatos FIDO. **Acreditado por CORREO DE COMMITTER, no por nombre de
> organización: `cedarcode.com` firma 183 commits de la gema y 36 de los metadatos.** Cedarcode es
> una casa de software **uruguaya**.
> 🔧🔧🔧 **Y DE AHÍ SALE LA LEY, QUE VALE PARA TODA LA FLOTA: UN CENSO REGIONAL POR TOKEN DE IDIOMA
> ES CIEGO JUSTO AL PRODUCTOR REGIONAL BUENO.** Medido: `webauthn brasil` = **0 repos**;
> `webauthn autenticacion` = **12 repos, techo de 0 estrellas y casi todos sin licencia**;
> `passkey mexico` = **1**. **El productor real de la región no aparece en ninguno de esos censos,
> porque publica EN INGLÉS y bajo una marca que no lleva país ni idioma.** ⇒ 🔴 **Toda afirmación
> «LATAM = 0» que esta flota haya publicado apoyándose en un censo por token en español queda bajo
> sospecha, y la sospecha es auditable.** Instrumento como código: `censo_regional_ciego()` en
> `compose/pase43_espacio_de_nombres_gate.py`.
> **Brasil, regulación (fuente de proveedor, secundaria y declarada):** resoluciones
> **CMN 5.274/2025** y **BCB 538/2025** exigirían **14 controles de ciberseguridad auditables** y
> MFA explícito para **PIX**, con plazo **1 de marzo de 2026**. **Verificar contra el texto del
> Banco Central antes de usarlo en propuesta.**
> ⚠️ **México sigue sin dato verificado**: una página de proveedor usa «passkeys méxico» como
> palabra clave SEO sin contenido. **Brecha declarada `G43-6`, con su denominador.**
> 🥇 **La frase que viaja a un cliente de la región:** «la región que no escribe el código de este
> plano sostiene, aun así, el despliegue de mayor penetración del mundo — y además mantiene la
> biblioteca Ruby de referencia desde Montevideo.»

### Actualización del pase 44 (2026-12-15) — **LATAM: 0 de 9 en el plano, y el control intrarregional prueba que es una FRONTERA DE ESTÁNDAR, no una brecha de capacidad**

**La ausencia, con denominador y unidad, como exige la obligación (i).**
Canal `search/repositories`, unidad **repositorios**, **9 consultas**, todas a cero:
`oscal brasil`, `oscal mexico`, `oscal chile`, `oscal colombia`, `oscal argentina`,
`oscal gobierno`, `oscal lgpd`, `controles seguridad oscal`, `ENS oscal esquema nacional`
⇒ **0 de 9.**

🥇 **Y el control intrarregional, mismo canal y misma unidad, DISPARA:**

| Consulta de control | Repositorios |
|---|---|
| `lgpd compliance` | **280** |
| `user:govbr` | **17** |
| `gobierno datos abiertos mexico` | **11** |
| `ciberseguridad gobierno chile` | 0 |

⇒ 🥇🥇 **La región publica código de cumplimiento —280 repositorios sólo sobre LGPD— y CERO en
OSCAL. Eso es una frontera de estándar, probada desde DENTRO de la región, no una falta de
capacidad.** Es exactamente la forma que `travel` midió en DATEX II y que esta KB ya ha visto varias
veces: **el estándar no cruzó; la gente que lo usaría ya está ahí.**

**Oportunidad, y es la más concreta de las cuatro regiones.** No hay catálogo regional que
personalizar, así que el encargo LATAM empieza **importando `usnistgov/oscal-content` (CC0, el único
catálogo de los cuatro redistribuible sin condiciones) y mapeando contra el marco local**. **El
trabajo de mapeo es el entregable, y no compite con ningún proyecto abierto regional porque no
existe ninguno.** Las piezas del mapeo están en `compose/patterns.md`, receta 102.

> ⚠️ **Lo que NO se puede decir:** el marco regulador de referencia —**PL 2338/2023** de Brasil, con
> votación anunciada para **febrero de 2026** y estado **sin confirmar** en las fuentes consultadas—
> viene de **prensa y comentario jurídico, no del texto primario**. **México y Chile: la búsqueda
> regional no devolvió NADA sobre adopción ni sobre nube pública. `G44-3`, brecha declarada.**

### Actualización del pase 45 (2026-12-15) — **LATAM en el plano OCSF: CERO, y por primera vez en esta KB REBAJO MI PROPIA PREDICCIÓN en vez de vender el cero**

- 🔴 **Dueños del plano OCSF con afiliación corporativa legible atribuible a LATAM: CERO.**
  Unidad = dominios corporativos en `%ce`; denominador = 16 repositorios abiertos con historia
  completa; cabeza de nombre leída = 300 de 589.
- ⚠️⚠️ **Sellé `P45-7` prediciendo este cero y lo publico como MEDIA, no como acierto.** El cero
  salió; **su interpretación no se sostiene**, y la razón está medida en este mismo pase:
  🔴 **la ceguera del instrumento tiene mediana 67,3 % y media 58,2 % sobre 14 repositorios.**
  **Un cero medido con un instrumento que no ve dos tercios de los committers no distingue «no hay»
  de «no veo».** `G45-6`.

🥇🥇 **Y esto es, en sí, el resultado LATAM más honesto que ha producido esta KB en 45 pases.** Las
pasadas anteriores han vendido ceros regionales como «frontera de estándar» apoyándose en controles
intrarregionales. **Aquí el control que falta no es regional: es de visibilidad.** 🔧 **Obligación
32 nació de esto y se aplica hacia atrás: los censos regionales de los 44 pases anteriores que se
apoyaron en el dominio del committer NO declararon su fracción ciega, y por tanto sus ceros valen
menos de lo que se dijo.** Queda escrito.

**Lo que sí se puede afirmar sin instrumento ciego, porque se mide por otro canal:**

- 🔵 **El censo de nombre es un canal independiente y no depende del correo de nadie.** En la cabeza
  de 300 de `q=ocsf` no aparece ningún dueño que se identifique como institución latinoamericana.
  **Eso es una ausencia en el canal NOMBRE, unidad = repositorios, denominador = 300**, y es una
  afirmación mucho más débil que «LATAM no participa» — pero es la que puedo sostener.
- 🥇 **Hay una pieza del plano con autor identificable y sin empresa detrás que conviene conocer:**
  `lopes/lantana` (MIT, 1.066 B / `7acaef062be6`, último commit 2026-11-23), *honeypot as code* que
  emite eventos normalizados. **Permisiva, viva y pequeña: es exactamente el tipo de pieza sobre la
  que un estudio puede construir sin pedir permiso a nadie.**

**Oportunidad concreta para una cuenta LATAM:** el sustrato es íntegramente importable y no requiere
presencia regional en el estándar — `fluent/fluent-bit` + `vectordotdev/vector` (⚠️ MPL-2.0: hay que
devolver los ficheros modificados) + `apache/iceberg` + `trinodb/trino`, con
`prowler-cloud/py-ocsf-models` (Apache-2.0) para el tipado. **Ninguna de esas cinco piezas exige
nada que una cuenta de la región no pueda cumplir.**

### Actualización del pase 46 (2026-12-15) — **el plano de la atestación remota: LATAM no da un CERO, da una EMERGENCIA FECHADA EN 2026 — y la diferencia la decide la EDAD, no el número**

**Censo declarado antes de contar, en español y portugués. Unidad = REPOSITORIOS.**
`computação confidencial` = **2** · `atestação remota` = **1** · `computacion confidencial` = **0**
· `atestacion remota` = **0** ⇒ **3 repositorios en total**, y **0 de 30 en la cabeza inglesa de
`remote attestation`.**

| Repo | ★ | Licencia | Nacimiento | Qué es |
|---|---|---|---|---|
| `github.com/lsfoschine/PoC_Computacao_Confidencial` | 0 | 🔴 **ninguna** | **2026-01-03** | PoC de computación confidencial |
| `github.com/Nathan-Malheiros/ATEBEAGLE` | 0 | 🔴 **ninguna** | **2026-11-04** | Atestación remota continua de integridad sobre una BeagleBone Black; académico, en revisión |
| `github.com/raissonsouto/revisao-cc-llm` | 0 | 🔴 **ninguna** | **2026-11-21** | Revisión bibliográfica (POI/PPGCC-**UFCG**): infraestructura de computación confidencial aplicada a LLM, plantilla SBC |

🔴 **Los tres: 0★, 0 ficheros de licencia, 0 importables. Y LOS TRES NACIDOS EN 2026.**

✅ **Control intrarregional OBLIGATORIO, con el MISMO instrumento** (rama (j) de §317: *un cero
medido con un instrumento ciego es un cero DEL INSTRUMENTO hasta que se demuestre lo contrario*):
`user:lacnic` = **33** · `user:dataprev` = **7** · `user:serpro` = **4** · `user:ibge` = **1**.
⇒ **La región SÍ produce código público y el instrumento SÍ la ve. El hueco es de PLANO, no de
capacidad ni de instrumento.**

🥇🥇 **Y la lectura que un promedio habría borrado, que es la aportación de esta región al pase:
esto no es una ausencia, es una ENTRADA, y tiene menos de un año.** Hace doce meses la cifra era
cero; hoy son tres artefactos, **dos de ellos de noviembre de 2026**, y los dos académicos
(UFCG). 🔧 **De aquí sale la obligación 40 de la flota: un cero regional se publica con la EDAD de
sus miembros, porque «0» y «3 recién nacidos» exigen decisiones comerciales opuestas.**

🔵 **Contexto normativo, SECUNDARIO y así marcado** (`G46-1`, `G46-3`): Brasil tramita el
PL 2338/2023 (aprobado en el Senado, en comisión especial de la Cámara) y mueve infraestructura
soberana —nube soberana con Serpro y Dataprev—; México publicó en septiembre un Plan Nacional de
IA con un pilar de **infraestructura soberana** y aún no tiene ley general de IA. 🔴 **Ninguna de
las dos fuentes menciona computación confidencial, y no se debe insinuar que la exigen.**

**Oportunidad concreta para una cuenta LATAM:** el sustrato se importa **entero y sin depender de
nada regional** — `kata-containers` + `confidential-containers/trustee` + `veraison/services`,
**todo Apache-2.0** — y el diferencial local se construye **sobre** él. 🥇 **Y el argumento que
abre puerta en un ministerio o un banco: la agenda de «nube soberana» de Brasil y México pide
exactamente la propiedad que este plano entrega —demostrar que el operador de la nube no pudo
leer el dato—, y hoy no hay NI UN SOLO artefacto regional importable que la implemente. Tres
repositorios académicos de 2026, sin licencia, son la medida exacta del hueco.**

### Actualización del pase 47 (2026-12-15) — **LATAM en el plano de la RAN abierta: 4 commits de una universidad pública brasileña, y es MÁS de lo que encontró el canal secundario entero**

**Medido por canal `git`, unidad COMMITS, denominador 4.549, fracción ciega 22,8 % declarada:**
**4 commits (0,1 %)**, de **un solo dominio nombrable: `utfpr.edu.br` — Universidade Tecnológica
Federal do Paraná, Brasil.** 🔧 **Obligación 40: un cero regional se publica con la EDAD y el
NOMBRE de sus miembros, no como una ausencia.** Aquí hay miembro, tiene nombre y es público.

🥇 **Y el contraste que convierte esto en un hallazgo de método y no en una anécdota:**
- **`WebSearch` sobre LATAM devolvió**: un PDF de **5G Americas de 2024** (que dice que Brasil
  tiene los mayores despliegues de Open RAN de la región y que **México no tenía experiencias**),
  un estudio de la **Universidad de Brasilia encargado por Anatel** que concluía que **no había
  proyectos de expansión de operadores con arquitectura abierta**, y la agenda de un congreso.
  ⚠️ **Más tres fuentes DESCARTADAS por no verificables y una con fecha incoherente con su
  metadato. Se dice, porque el silencio se parece demasiado a la cobertura.**
- **El canal `git` devolvió una institución NOMBRADA con commits dentro de los repositorios del
  propio consorcio.** 🥇 **El canal primario encontró en LATAM algo que el secundario no tenía:
  es la segunda vez en la flota (tras `travel` 73) que el `git` gana al informe EN LA REGIÓN MÁS
  POBRE DEL PLANO, y el patrón empieza a ser regla.**

**Control intra-región, para probar que la escasez es del PLANO y no de la región:** el **Plan
Estratégico 2023-2027 de Anatel contempla acelerar la implantación de Open RAN** (⚠️ **fuente
secundaria, texto primario NO leído**), y Anatel legisló en 2026 sobre conectividad satelital
directa al dispositivo exigiendo alianza con operador con espectro — **es decir, el regulador
brasileño legisla con detalle técnico cuando quiere.** ⇒ 🥇 **La ausencia de LATAM en este plano
NO es incapacidad regulatoria ni técnica: es que el trabajo que la región hace en RAN abierta es
de DESPLIEGUE y PRUEBA, no de autoría de la plataforma — exactamente el mismo perfil que APAC, y
con dos órdenes de magnitud menos de volumen.**

**La oportunidad concreta, sin inflar:** en LATAM el plano **no** se vende como contribución
*upstream* ni como soberanía. Se vende como **integración y operación sobre sustrato Apache-2.0
verificado**, y el diferencial de Globant es precisamente el **expediente de licencia por bytes**
(§329): en una región donde el comprador no tiene equipo para auditar 263 repositorios,
**llevar hecho el trabajo de decir cuáles de los 137 «sin licencia» sí se pueden usar es el
entregable.**

### Actualización del pase 48 (2026-12-15) — **LATAM en el plano del silicio abierto: NO es un cero, es `n = 1` con nombre y apellidos — y la mala noticia no es la ausencia, es la DISCONTINUIDAD**

🔴 **Mi predicción sellada P7 decía «LATAM, cota inferior = 0». ES FALSA.** Pero el modo en que
es falsa no mejora la foto, la precisa.

**Cota inferior, canal dominio de correo: 1 de 30 repositorios · 3.393★ · 0 exclusivos**
(denominador 30, unidad repositorios, **fracción ciega 47,9 %**, regla **SUBCONJUNTO**, signo
**NEGATIVO**, canal dominio de correo). **Por huso, la macro-región Américas da 27–28 de 30,
pero `−04:00` es a la vez Nueva York en verano y Santiago de Chile: el huso NO separa North
America de LATAM, y se declara.**

🥇 **Toda la presencia LATAM demostrable por dominio en 30 repositorios y 202.028 commits es
`inf.ufrgs.br` — Universidade Federal do Rio Grande do Sul, Porto Alegre — con 2.431 commits
dentro de `The-OpenROAD-Project/OpenROAD`, el quinto dominio de ese repositorio.**
🔴 **Y al abrirlo, los 2.431 commits son UNA SOLA PERSONA: Eder Monteiro, bajo cuatro grafías
distintas de `%cn` (`eder-matheus` 1.202 · `Eder Monteiro` 1.084 · `eder_matheus` 141 ·
`Eder Matheus Rodrigues Monteiro` 4) con UN SOLO correo.** Un censo por **nombre** la parte en
cuatro; uno por **correo** la une. **Su último commit es del 2024-04-01: lleva 2 años y 8 meses
parada.** Rango completo: 2019-12-02 → 2024-04-01, siempre con desfase `−03:00`.

🥇🥇 **El segundo repositorio LATAM del plano sólo aparece al añadir el canal del huso, y es el
caso que justifica toda la receta 116.** `darklife/darkriscv` — **BSD-3-Clause por bytes**
(`LICENSE`, 1.517 B / `7ef702159481`, «Copyright (c) 2018, **Marcelo Samsoniuk**»), **2.652★**,
494 commits, 25 *committers*, **commit del 2026-12-09** — es puntuado por la regla de dominio
como **EMEA y sólo EMEA**, porque sus únicos dominios con geografía demostrable son
`zmeiresearch.bg` (Bulgaria) y `zylin.com` (Noruega). **El huso dice otra cosa: 409 de 494
commits (82,8 %) en `−03:00`.**
🔴 **Y las 52 observaciones que NINGÚN canal de dominio puede leer —porque la dirección es
literalmente `marcelo at darklife.org`, con la arroba escrita con la palabra «at»— son 52 de 52
en husos brasileños: 33 en `−03:00` y 19 en `−02:00`.** ⚠️ El `−02:00` es el horario de verano
brasileño, **abolido por decreto en 2019**, así que debería ser anterior a esa fecha: **lo es en
16 de 21 commits; los otros 5 son de 2021 y la huella fechada se publica como 16/21, no 21/21.
Un reloj no es un calendario.**

🥇🥇🥇 **LA FRASE QUE HAY QUE LLEVAR A UNA PROPUESTA LATINOAMERICANA, con el byte detrás:**
*«El repositorio brasileño VIVO de este plano —2.652 estrellas, BSD-3-Clause, commit de la semana
pasada— lo mantiene un individuo y lo firma con una dirección que escribe la arroba con letras.
El aporte brasileño INSTITUCIONAL —2.431 commits dentro del flujo físico abierto de referencia—
lo hizo una universidad federal y lleva 32 meses detenido. La región no tiene un problema de
capacidad: tiene un problema de CONTINUIDAD INSTITUCIONAL, y eso se demuestra con `git log`, no
con un informe de analista.»*

🔴 **Y el hueco de canal, con su denominador:** las cuatro búsquedas secundarias sobre IA en
LATAM (BID, WEF, UBS, Baker McKenzie) **no mencionan RISC-V ni silicio ni una sola vez**. El BID
midió que el **85 %** de las *startups* latinoamericanas cuyo negocio central no es tecnología ya
usa IA generativa; Chile lanzó **Latam-GPT** en febrero de 2026; Perú es el país más avanzado en
regulación (reglamento de la Ley 31814, septiembre de 2025) y México acumula **más de 60**
propuestas legislativas sin aprobar desde 2020. **Nada de eso toca este plano.**
🥇 **Por tercer pase consecutivo, el canal `git` encuentra en LATAM más que `WebSearch`: dos
repositorios con nombre y apellidos frente a cero menciones.**
### Actualización del pase 50 (2026-12-17) — **LATAM en el plano del pasaporte digital de producto: CERO, y por primera vez el cero viene con control nativo PROPIO — pero el hallazgo de `travel` p76 se CORRIGE: la lengua NO es la región**

**Resultado: 0 artefactos LATAM en plano.** Y esta vez el cero **no es un cero de idioma**,
porque se corrió el control nativo **ASCII-PLEGADO** (regla `retail` #12) en **dos lenguas**:

| Control nativo (plegado) | Total | En plano |
|---|---|---|
| `pasaporte digital in:name` | 18 | 0 |
| `pasaporte producto in:name` | **1** | **1** ⚠️ ver abajo |
| `pasaporte de bateria in:name` | **0** | 0 |
| `economia circular in:name` | 129 | 0 |
| `trazabilidade in:name` | 7 | 0 |
| `passaporte digital in:name` (PT) | 13 | 0 |

🥇🥇 **EL ÚNICO ACIERTO EN PLANO NO ES LATAM, Y ESO CORRIGE UNA PRÁCTICA DE LA FLOTA.**
[`ComunidadIA-OS/PasaporteAbierto-...-para-PYMEs-industriales-europeas`](https://github.com/ComunidadIA-OS/PasaporteAbierto-Pasaporte-Digital-de-Producto-open-source-para-PYMEs-industriales-europeas)
(0★, **Apache-2.0** 11.360 → `10.223 B / b4f5b1afcd94`, divergencia = apéndice con
`Copyright 2026 PasaporteAbierto contributors`, **inerte**) es un DPP autohospedable **en
castellano**… y su propio nombre declara el destinatario: **«PYMEs industriales EUROPEAS»**.
🔴 **Atribuido a EMEA por afiliación escrita, NO a LATAM por lengua.**

📌 **LA CORRECCIÓN, y va dirigida a la flota entera:** `travel` p76 atribuyó un repositorio a una
región **por la LENGUA del README** y lo marcó como tal. **Aquí ese mismo criterio habría dado
un falso positivo LATAM.** El castellano y el portugués son lenguas de **dos** regiones de este
vocabulario cerrado. ⚠️ **Plegar el acento sigue siendo obligatorio —encuentra lo que el inglés
no ve, y `pasaporte producto` lo demuestra— pero lo que encuentra hay que ATRIBUIRLO LEYENDO,
no traduciendo.**

**Hueco declarado (`G50-5`):** Brasil, México, Argentina, Chile y Colombia = **0** en plano, con
control nativo propio en **castellano y portugués**. Unidad: repositorios distintos. Denominador:
**168** filas nativas leídas. Fracción ciega: **lo no nombrado en ninguna de las dos lenguas**.
Signo del error: **negativo**. 🥇 **Es el cero LATAM mejor sostenido de los últimos pases de esta
KB, y aun así sigue siendo una COTA SUPERIOR de lo medible, no una ausencia del mundo.**

### Actualización del pase 51 (2026-12-17) — **LATAM en el plano de la custodia de la clave: NO es cero — y el acierto tiene README EN INGLÉS, con lo que la lengua falla ahora en la DIRECCIÓN CONTRARIA a la del pase 50**

🔴 **Atribución por AFILIACIÓN ESCRITA EN EL REPO, nunca por lengua** (obligación 52).

**Controles nativos, plegados a ASCII** (regla #12 heredada de `retail`), 4 consultas, **36 filas
leídas una a una**:

| Control nativo (plegado) | Total | Filas leídas | En plano y **atribuible** |
|---|---|---|---|
| `domotica in:name` | 1.892 | 11 | 0 |
| `automacao residencial in:name,description` | 811 | 9 | 0 |
| `"casa inteligente" in:name,description` | 874 | 9 | **1** |
| `"casa conectada" OR "automacao predial"` | 65 | 7 | 0 |

### 🥇 El acierto, y es un ejemplar perfecto de la ley de este pase

**[rgsilva/homeassistant-positivo](https://github.com/rgsilva/homeassistant-positivo)** — 40★,
🔴 **SIN FICHERO DE LICENCIA en los 7 nombres probados**.

- **Afiliación ESCRITA:** integra los equipos de **«Positivo Casa Inteligente»**, de *Positivo*,
  **fabricante brasileño**. El ecosistema de hardware que justifica el repo **sólo existe en la
  región** ⇒ **LATAM**.
- **Cómo funciona:** su README dice que está construido *«based on a long process of reverse
  engineering Positivo's app, **including the key extraction**»*. 🥇 **Es EXTRACCIÓN DE CLAVE —
  conducta de T3— dentro del plano doméstico**, y la prueba viva de que negar la clave no borra
  al aficionado: lo reorienta.
- **Y el desenlace:** *«I've personally migrated all my devices to ESPHome. Turns out
  disassembling them is not that hard»*. El aficionado escaló de extraer la clave a **sustituir
  el aparato**.

### 🔴 El hallazgo de método, que corrige a la flota por SEGUNDA VEZ y en SENTIDO INVERSO

**El README de este repo está EN INGLÉS.** El pase 50 corrigió a `travel` p76 porque un repo **en
castellano** resultó dirigido a PYMEs **europeas** (lengua → región habría dado EMEA en falso).
🥇 **Aquí ocurre lo simétrico: un artefacto inequívocamente LATAM escrito en inglés, que un
filtro por lengua habría PERDIDO.** ⇒ **la lengua falla en las DOS direcciones, medido en dos
pases consecutivos. Plegar el acento sirve para ENCONTRAR; sólo leer sirve para ATRIBUIR.**

### 🔴 Y una contaminación NUEVA: el token plegado es un HOMÓGRAFO entre lenguas romances

`domotica in:name` da 1.892 y su cabeza por ★ **no es hispanoamericana ni brasileña: es
ITALIANA** — `cesco78/domotica-telegram` (*«Un semplice bot di Telegram»*),
`Ingeimaks/Serra-Domotica`, `LambdaLambdaLambda/domotica_ITS_Academy` (*«ITS Academy di
Conegliano»*). 📌 **`domotica` es palabra corriente en italiano Y en castellano: plegar el acento
para encontrar funde DOS regiones del vocabulario cerrado en un solo cubo.** El plegado sigue
siendo obligatorio; **lo que no se puede es contar lo plegado sin leerlo.**

### 🔴 Lo que NO se pudo atribuir, declarado con nombre

`egermano/open-home` (52★, Apache-2.0), `inteligenciamilgrau/assistentemilgrau` (41★, MIT),
`vaamonde/casainteligente` (33★, MIT), `seamansrl/Domotica_Telegram` (8★): **en portugués o
castellano, en plano, y SIN afiliación escrita** ⇒ **no se atribuyen a LATAM** (`G51-1`). Y
`david-vicioso-adria/casa-inteligente-home-assistant` (4★, MIT), **en castellano**, remite a
`amzn.eu` y a un autor con nombre catalán ⇒ **EMEA por evidencia escrita**, repitiendo
exactamente la corrección del pase 50.

📌 **Tamaño honesto, porque la tentación es vender el hallazgo: 40★, sin licencia y sin mantener.
Es PRESENCIA MEDIDA, no capacidad instalada.**
### Actualización del pase 52 (2026-12-17) — **LATAM en el plano de la patente: NO es cero, y el artefacto es el que predice la ley — donde la oficina no da canal, la región RASPA**

**`52-P5` ACIERTA**, y lo hace con **control nativo ASCII-PLEGADO** (#12), que era obligatorio
aquí: `patente in:name` **1.197** · `patentes in:name` **362** · `inpi in:name` **763** ·
`propriedade industrial in:name` **0**.

**Artefactos reales, leídos uno a uno:**

| Repo | ★ | Licencia | Qué es | Base de la atribución |
|---|---|---|---|---|
| [avlm/crawler-inpi](https://github.com/avlm/crawler-inpi) | 7 | **NONE** ⚠️ | «Crawler da busca de patentes no **INPI**» | Oficina nacional brasileña nombrada + portugués |
| [motoki-yo/inpi-web-scraper](https://github.com/motoki-yo/inpi-web-scraper) | 4 | **NONE** ⚠️ | Raspador Python del **Instituto Nacional da Propriedade Industrial** | Nombre completo de la oficina, en portugués |
| [luissbroggio/marca-inpi-adv-os-marketplace](https://github.com/luissbroggio/marca-inpi-adv-os-marketplace) | 5 | **NOASSERTION** ⚠️ | Plugin de **37 skills** de derecho marcario ante el INPI | «Direito Marcário» en portugués |
| [emiliojva/br.rj.uerj.sr2.inovuerj.app-gerenciador-patentes](https://github.com/emiliojva/br.rj.uerj.sr2.inovuerj.app-gerenciador-patentes) | 2 | **NONE** ⚠️ | Gestor de activos de patentes y marcas de la **UERJ** (universidad estatal de Río) | `br.rj.uerj` en el propio nombre del paquete |

🥇🥇 **EL HALLAZGO REGIONAL, Y ES EL QUE SOSTIENE LA LEY DEL PASE: 2 de los 4 artefactos son
RASPADORES, y es la ÚNICA región del plano donde aparece esa clase.** North America construye
bases de datos (hay volcado), EMEA construye clientes de API (hay OPS), APAC redacta solicitudes
(hay demanda y no hay canal útil) — **y LATAM raspa el sitio web, porque el INPI no publica ni API
ni volcado**. El texto de la patente es **igual de público en los cuatro sitios**: lo que cambia
**no es el derecho sobre el texto, es el CANAL DE MÁQUINA que la oficina ofrece.**

🔴 **Honestidad del tamaño, porque la tentación es vender el hallazgo:** son **7★, 5★, 4★ y 2★** y
**los cuatro carecen de concesión legible** (`NONE` ×3, `NOASSERTION` ×1). **Es PRESENCIA MEDIDA,
no capacidad instalada**, y ninguno es reutilizable como dependencia tal y como está publicado.

🔴 **La cara que NO se cierra (`G52-5`):** `propriedade industrial in:name` da **0**, así que
**ninguna oficina latinoamericana publica tampoco**. Y el homógrafo contamina el control: 5 de 20
filas de `patente` son **matrículas de coche chilenas** y **carnets de conducir italianos**.

- **Regulación (secundaria):** **Perú** es el único con reglamento cerrado (Ley 31814, reglamento
  publicado 2025-09-09); **México** acumula **+60 propuestas desde 2020, ninguna aprobada**;
  **Chile** impulsa **Latam-GPT**.
- **Adopción:** una encuesta del **BID (mayo de 2026)** reporta **85 %** de startups cuyo negocio
  central **no** es IA usando IA generativa.

📌 **Para un encargo en la región:** no se parte de los raspadores — **no conceden derechos y se
rompen con el sitio**. Se parte de `patent_client` o `python-epo-ops-client` y **se añade el
adaptador del INPI**, que es exactamente el hueco que la región no tiene cubierto.

### Actualización del pase 53 (2026-12-19) — **LATAM en el plano de la delegación: CERO, el censo en castellano da CERO, y el artefacto insignia de la región publica SIN LICENCIA y lleva 17 meses parado**

- **Medido, no supuesto:** `delegacion agente in:name` = **0**. `agente identidad in:name` = **3**,
  y 🔴 **las tres filas devueltas están en PORTUGUÉS**, no en castellano
  (`Gest-o-de-identidade-para-agentes-inteligentes`, `identidade-cognitiva-port-vel`): **la consulta
  en una lengua romance trajo la otra**, y **las tres tienen 0★**. `apoderado in:name` = **43** con
  cabeza de **1★**, y es **homógrafo**: en Chile un «apoderado» es el **tutor de un alumno**.
- 🔴 **El artefacto abierto insignia de la región en IA, medido entero:** la organización
  [`latam-gpt`](https://github.com/latam-gpt/llm-data-eval) tiene **6 repos**, cabeza `llm-data-eval`
  **16★**, **5 de 6 sin fichero de licencia (`NOASSERTION`)** —sólo `anonymization-filter` (1★) es
  **MIT**— y **el empuje más reciente de TODA la organización es `2025-07-09`: 17 meses parada.**
  **Y no es del plano de la delegación**: es datos y modelo. ⇒ **Misma patología que `org:ec-europa`
  (pase 79 de `travel`) y `OpenBanking-Brasil` (pase 80): el proyecto público regional publica sin
  licencia.** Unidad: artefactos con licencia / artefactos de la organización = **1/6**.
- **Regulación (secundaria):** **ningún país de la región tiene un régimen de IA maduro y
  armonizado**. Hay proyectos de ley avanzando en **Argentina, Brasil, México, Colombia, Chile y
  Perú**, con diseños institucionales y obligaciones para «operadores de IA» **distintos entre sí**.
  ⚠️ **Las fuentes se contradicen sobre si la región seguirá el modelo europeo** (la IBA dice que sí;
  profesionales citados por la IAPP dicen que un régimen al estilo UE **es improbable** que arraigue):
  **se declara la contradicción, no se resuelve.** **Uruguay** fue el primer país de la región en
  firmar el Convenio Marco del Consejo de Europa sobre IA (2025). **Chile**: ley de protección de
  datos **21.719** con plazo de gobernanza a **finales de mayo de 2026**, y es quien impulsó
  **Latam-GPT**. **Brasil**: el tribunal electoral emitió **14 resoluciones** para las elecciones de
  2026, con restricciones al uso de IA.
- **Adopción (secundaria):** el **BID** describe la difusión **en etapa temprana** pero acelerando en
  **finanzas, salud, educación y gobierno**; el índice **ILIA 2025** sitúa a la región en torno al
  **15–20 %** del mercado global en crecimiento rápido de aplicaciones de IA. **Brookings** advierte
  que **sin apoyo dirigido las pymes pueden quedar desplazadas** por los grandes actores globales.

📌 **Para un encargo en la región:** **no se promete protocolo propio.** `53-P4` acierta aquí
(**0 repos del plano por encima de 100★**; el techo regional medible son **16★** y son de otro
plano). Lo que sí se puede prometer es **integración y gobernanza sobre piezas de fuera** —
SPIRE + Keycloak + OpenFGA, las tres Apache-2.0 — **y la licencia es el entregable**: en una región
cuyo proyecto insignia publica 5 de 6 repos sin fichero de licencia, **llegar con el inventario de
licencias resuelto es diferenciador real, no higiene.**

### Actualización del pase 54 (2026-12-19) — **LATAM en el plano del pago agéntico: CERO en el plano, y era mi apuesta contraria fuerte — pero el RIEL existe, con 117 repos genuinos, techo de 15★ y casi todo parado en 2024**

- 🔴 **`54-P4` FALLA EN SU MITAD LATAM, QUE ERA LA APUESTA FUERTE DEL SOBRE.** Predije, contra seis
  pases de hueco regional, que **«LATAM NO SERÁ CERO en este plano»** porque la región tiene **PIX**,
  un riel de clase mundial. **Medido: es cero.** `pix agent payment` = **0**,
  `pagamento agentico` = **1**, `agente de pagamento` = **1**, `pix agentic` = **10 y son `pixel`**.
  **La predicción decía «en este plano» y en el plano es cero. Se cobra FALLO.**
- 🥇 **Lo que sí hay, y no rescata la predicción: el RIEL, en código abierto y real.**
  Con el discriminador de co-ocurrencia, `pix pagamento` = **117**, `pix qrcode` = **166**,
  `pix cob` = **36**, `pix psp` = **16**, `pix bacen` = **13**. Cabeza genuina:
  `LuisSilvah/pagamento-pix` **15★**, `Kramergg/Api-de-pagamento-Pix-Mercado-Pago-2024` **14★**,
  `FabioSilva11/Bot-de-Pagamentos-PIX-com-MercadoPago-e-Telegram` **6★**,
  `denisdev-cepedi/Cepedi.BancoCentral.PagamentosPix` **3★**.
  🔴 **Pero la forma del hallazgo es mala: techo 15★, 5 de 6 `NOASSERTION`, 6 de 6 `User`, y la
  mayoría empujada en 2024.** ⇒ **Es la misma figura que `icp-brasil` en el pase 80 de `travel`: la
  plomería la escribe el INDIVIDUO, sin licencia y sin mantenimiento.**
- 🪤 **Y la región se lleva la peor mina de instrumento que esta KB ha medido: `pix` ⊂ `pixel`.**
  `pix mcp` = **223** con **10 de 10 de la cabeza en arte de píxeles** (`ATH-MaaS/Pixelle-MCP`
  **1.135★**, `pixel-mcp`, `Pixelorama-MCP`, `pixinsight-mcp`, `pixabay-mcp-server`).
  **Cero son el riel brasileño.** Ni límite de palabra ni caso la filtran.
  ⇒ 📌 **El término más importante de la región es inservible como término de censo**, y mi propio
  sobre **predijo que fallarían `visa`, `checkout` y `mandate` y NO predijo el que de verdad
  importaba.** Se declara: **acerté la especie de la trampa y fallé su objetivo.**
- **Regulación, con la discrepancia a la vista:** ningún país de la región tiene régimen de IA
  maduro y armonizado; hay proyectos en Argentina, Brasil, México, Colombia, Chile y Perú con
  diseños institucionales distintos. 🔴 **Las fuentes se contradicen sobre la dirección**: el IBA
  dice que la región **sigue el modelo de la UE**, mientras que profesionales citados por la IAPP
  dicen que una regulación **al estilo UE es improbable** que arraigue. ⚠️ **Se publica la
  contradicción, no un promedio** (`G52-4`). **Grado C.**
- 📌 **Para un encargo en la región:** el riel está resuelto y **mal empaquetado**. La oportunidad
  concreta no es escribir un protocolo —ya existe y es Apache-2.0— sino **publicar un adaptador PIX
  mantenido y CON LICENCIA** para Hyperswitch, que es justo lo que los 117 repos no son.

#### Pase 55 (2026-12-19) — **LATAM en el plano del modelo firmado: CERO, y esta vez el cero está medido con cinco consultas y con el sentido de la palabra separado — el hueco es REAL, no es del instrumento**

🔴 **El cero, con sus consultas al lado** (obligación 59, y obligación 57 para no repetir el error de
`pix` del pase 54):

| Consulta | `total_count` |
|---|---|
| `model signing location:brazil` | **0** |
| `model signing location:mexico` | **0** |
| `model signing location:argentina` | **0** |
| `sigstore location:brazil` | **0** |
| `model provenance location:chile` | **0** |

🥇 **Y el control que lo vuelve honesto: en castellano la palabra SÍ da resultados, y NINGUNO es del
plano.** `firma de modelo in:name,description` = **23**, y leída la cabeza, **`firma` resulta tener
CUATRO sentidos distintos**, ninguno criptográfico salvo uno adyacente:

- **DESPACHO / EMPRESA** — `BD_firma_juridica` (*«base de datos … para una firma jurídica»*).
  🥇 **Éste es el sentido que ningún pase anterior había visto: `firma` = *firm*, la compañía.**
- **BIOMÉTRICO** — `signature-detector` (*«detección de firmas manuscritas»*),
  `Clasificador_Emociones_Firmas`.
- **BLOQUE DE CORREO** — `my-email-signature` (*«el modelo de firma para mi email»*).
- **CRIPTOGRÁFICO ADYACENTE, y es 1★** — `rlases/SecureQR-ID`, validación de credenciales QR:
  **cripto sí, modelo de IA no.**

**`modelo firmado in:name,description` = 2 · `procedencia del modelo in:name,description` = 1.**
⇒ 📌 **El hueco LATAM de este plano NO es un artefacto del idioma ni del instrumento: se buscó en
los dos idiomas, con cuatro países y con el sentido de la palabra desambiguado, y el plano no está.**

**El marco de la región:** ningún país tiene un régimen de IA **maduro y armonizado**; **Brasil** y
**Perú** encabezan, con el marco general brasileño **aún en tramitación** y el peruano ya con
estructura **basada en riesgo**, prácticas prohibidas y **supervisión humana obligatoria** para alto
riesgo. El BID señala el hueco de **protección de datos** como el freno. **Nada de eso menciona la
procedencia del peso.**

🔵 **La oportunidad, y es de las pocas honestas de este plano:** como **no hay deber en ninguna
región**, LATAM **no está retrasada en cumplimiento — está retrasada en PRÁCTICA DE INGENIERÍA**. Un
encargo aquí no compite contra incumbentes locales (**no los hay: cinco consultas a cero**) y la pila
es **Apache-2.0 íntegra**. ⚠️ **Pero el argumento de venta NO puede ser regulatorio**, porque no lo
es en ningún sitio; es **riesgo de proveedor**. **Se dice así, o el cliente descubre el farol.**

### Actualización del pase 56 (2026-12-19) — **LATAM en el plano de la revocación: CASI CERO, y el "casi" se publica con sus tres repositorios en vez de redondearse a cero**

🔴 **Siete consultas, dos idiomas, dos campos, y el campo declarado en cada una** (obligación 60,
tal como el §403 de este mismo pase la corrige):

| Consulta | Campo | Resultado |
|---|---|---|
| `revocacion agente` | `in:name` | **0** |
| `revocacion credencial` | `in:name` | **0** |
| `revocacion token` | `in:name` | **0** |
| `revocacion de agente` | `in:description` | **1** |
| `revocacion de credenciales` | `in:description` | **2** |
| `revogacao agente` (portugués) | `in:name` / `in:description` | **0** / **2** |
| `revogacao` (portugués, desnudo) | `in:name` / `in:description` | **4** / **34** |

⚠️ **Por eso NO se escribe "cero".** El sentido agéntico en lengua regional da **3 repositorios**
(1 + 2 en castellano, 2 en portugués con solape no resuelto), no 0. **Un cero redondeado aquí sería
un cero falso de la especie que la obligación 60 existe para evitar** — y esta vez el falso lo habría
producido **mi redondeo**, no mi ortografía.

🔑 **La cota honesta, y es la que se lleva a una propuesta:** `revocacion`/`revogacao` **desnudos**
(36 y 34 en descripción) son **PKI de certificado y revocación de poderes notariales**, no autoridad
de agente. **El plano agéntico de la revocación en LATAM es, a efectos prácticos, inexistente** — y
es **coherente** con que la región **no tenga régimen armonizado**: Baker McKenzie señala que
**ningún país latinoamericano tiene hoy un régimen de IA plenamente maduro y armonizado**, y los
proyectos de Argentina, Brasil, México, Colombia, Chile y Perú **difieren en el diseño institucional
y en las obligaciones del "operador de IA"**.

🥇 **Lo que LATAM sí aporta, dicho sin inflarlo:** **Uruguay** fue el **primer país de la región en
firmar el convenio marco de IA del Consejo de Europa** (2025); **Chile** impulsa **Latam-GPT**,
modelo abierto entrenado con datos regionales, y tiene el consejo de la **Ley 21.719** con hito
**~mayo-2026** (`G56-5`: fecha **no verificada** contra texto primario); el **TSE de Brasil** emitió
restricciones de IA **para las elecciones de 2026**. **El índice ILIA 2025 sitúa a la región en
~15–20 % del mercado global de aplicaciones de IA.** ⚠️ **Dato de informe institucional, con
denominador de "aplicaciones", no de infraestructura.**

⇒ 📌 **Lectura para encargo: en LATAM la revocación de autoridad de agentes es terreno virgen SIN
competencia local y SIN obligación que la empuje.** Se construye con el substrato permisivo global
(`keycloak`, `openbao`, `spire`) **sin que exista una pieza regional que haya que respetar ni
integrar** — lo que es a la vez la oportunidad y la razón de que nadie la haya tomado.

### Actualización del pase 57 (2026-12-19) — **LATAM en el plano del registro: NO ES CERO, y es la SEXTA subestimación consecutiva de su capa estatutaria — la cometió quien conocía el aviso**

🔴 **`57-P4` predijo LATAM = 0 con ≥ 5 consultas. Medido con seis: FALLA.**
`ley 21719 in:name` **30** · `ia responsable in:name` **53** · `ley ia in:name` **43** ·
`lgpd ia in:name` **17** · `pl 2338 in:name` **5** · `marco legal ia in:name` **2**.
**Y la muestra aguanta: de los 8 primeros de `ley 21719`, los 8 son genuinos**, incluidas **tres
skills de agente escritas contra el articulado de una ley nacional**:
[`hurricxne/skill-auditoria-ley-21719`](https://github.com/hurricxne/skill-auditoria-ley-21719)
**MIT** (1.064 B / 168 pal.) · [`jago-gif/ley21719-opencode-skill`](https://github.com/jago-gif/ley21719-opencode-skill)
**MIT** (1.065 B / 168 pal.) · [`bemtorres/Ley-21719-Toolkit`](https://github.com/bemtorres/Ley-21719-Toolkit)
🔴 **SIN FICHERO DE LICENCIA**.

⚠️ **Cota honesta que impide inflar el hallazgo: la Ley 21.719 chilena es de PROTECCIÓN DE DATOS, no
de IA.** Lo que LATAM aporta a **este** plano no es herramienta del AI Act, sino **la costumbre ya
instalada de escribir utillaje de agente contra el articulado de una ley nacional** — que es
exactamente la habilidad que el art. 12 va a necesitar. **Eso es transferible; el contenido no.**

🥇🥇 **Y el hallazgo de licencia con consecuencia contractual.** La cabeza de `ia responsable` es
[`EL-BID/Manual-IA-Responsable`](https://github.com/EL-BID/Manual-IA-Responsable) (**4★**), del
**propio Banco Interamericano de Desarrollo**. La API dice `NOASSERTION`; el fichero
(`LICENSE.md`, **15.309 B**) dice **"IDB Open-Source Software License, Effective: December 2025"** —
**una licencia PROPIA, no estándar**. Leída por sus verbos:
- **Concede** *"a non-exclusive, worldwide, royalty-free license to reproduce, distribute, publicly
  perform, lend and make available to the public, and modify"* 🟢
- **Pero el derivado queda sujeto a los MISMOS términos** (*"any future releases shall be subject to
  the same terms and conditions of this License"*) ⇒ **reciprocidad**, no permisiva.
- 🔴 **Y §10.2 impone INDEMNIZACIÓN DEL USUARIO AL BID**: el usuario *"will assume the defense of any
  such indemnifiable claim at its own cost and expense"*.
⇒ 📌 **Ésa es la cláusula que cambia una propuesta, y no aparece en ningún listado de "open source
LATAM": un integrador que reempaquete este material para un cliente asume la defensa jurídica del
BID.** **No es OSI, y la reciprocidad y la indemnidad se escriben en el contrato antes de usarlo.**

🔎 **Mina `#253` del pase: los tokens NUMÉRICOS filtran.** `pl 2338 in:name` da **5** y **sólo 2 son
genuinos** (`simulador-pl2338`, `radar-pl-2338`, sobre el proyecto de ley brasileño de IA); los otros
tres son `bigboiPlayz2338`, `pleasant-celery-23383` y un anuncio inmobiliario con `2338` dentro.

**Contexto regulatorio, con su clase.** RSM (**2026**): más de **dos tercios** de los adoptantes
planean escalar en 12 meses, pero **menos de 1 de cada 5** declara marco formal de gobernanza de IA
(encuesta de consultora). IBA: la región **sigue el modelo de la UE**. Baker McKenzie: **ningún país
tiene aún un régimen de IA plenamente maduro y armonizado**. ⚠️ **Fuentes en conflicto sobre la fecha
de la Ley 21.719, REGISTRADA Y NO PROMEDIADA: la IAPP la sitúa con plazos hacia finales de mayo de
2026 y otras fuentes en diciembre de 2026. No se resuelve desde aquí.**

### Actualización del pase 58 (2026-12-19) — **LATAM en el plano de la portabilidad: NO es cero, la ESPECIE estaba predicha, y por una vez la predicción no subestimó la región**

**Séptimo pase consecutivo en que LATAM no es cero.** La diferencia con los seis anteriores es que
**esta vez el sobre no predijo cero**: predijo **≠ 0 y de otra especie — uso académico y HPC, no
fabricante ni norma**, precisamente porque el pase 57 declaró la subestimación repetida como **sesgo,
no descuido**. **La especie acierta.**

**Medido, cada cifra con su cadena de consulta:**
`paralelismo in:name` **731** · `gpu in:readme brasil` **5.480** · `cuda curso in:name` **10** ·
~~`hpc in:name brasil` 0~~ y ~~`gpu universidad in:name` 0~~ — **los dos últimos se tachan: son del
instrumento roto nº 3** (`in:name` con ≥ 3 palabras da 0 casi siempre, probado con consulta de
control), **no de la región**.
🔴 **Y el cero que SÍ hay que declarar como mío y no como suyo:**
`cuda in:name language:portuguese` devolvió **45.987**, *idéntico al total global sin filtrar* ⇒ **el
filtro se descartó en silencio**. **No tengo medición de código en portugués de este plano**, y el
número que parecía darla era un artefacto.

⇒ **Lo que LATAM aporta aquí es USO y ENSEÑANZA**, y encaja con lo que dicen las fuentes
secundarias: adopción creciente y desigual (**85 %** de las *startups* encuestadas por **BID Lab** en
mayo de 2026 —cuyo negocio central NO es la IA— ya usan herramientas de IA generativa), concentración
de casos faro en el sector financiero (WEF, enero de 2026) y **brechas de infraestructura, coste de
implantación y retención de talento** como barreras (UBS). **Chile** impulsa **Latam-GPT**, primer
modelo abierto entrenado con datos de la región, y **AWS, Microsoft y Google** expanden centros de
datos en Argentina, Brasil y México.
📌 **La lectura que importa para una propuesta regional:** si la región **alquila** el cómputo a
hiperescalares en vez de poseerlo, **la portabilidad entre silicios deja de ser una cuestión de
`#ifdef` y pasa a ser una cláusula de contrato de nube** — y ahí el instrumento útil no es el
compilador, es la suite de conformidad, que **nadie está corriendo** (§EMEA).
⚠️ **Cota de atribución, igual que en las otras tres regiones:** `repos/{owner}` y `users/{login}`
están bloqueados (`G58-2`); lo medido es **el idioma del artefacto**, no la geografía del dueño.

### Actualización del pase 59 (2026-12-19) — **LATAM en el plano de la reescritura determinista: NO es cero por OCTAVA vez, la especie estaba PREDICHA, y lo que la región aporta es exactamente la mitad DESCAPITALIZADA del plano**

🥇🥇🥇 **EL HALLAZGO, Y CIERRA EL CÍRCULO DE LA LEY QUE ESTE PASE VINO A PROBAR.** LATAM aparece en
este plano, **y aparece precisamente en la mitad que la ley de §431 predice descapitalizada: la
PRUEBA de que una transformación no cambió el comportamiento.**

**Lo concreto, con institución y personas:** **Safira** y **SafeRefactorImpact**, análisis de impacto
de cambios y verificación de preservación de comportamiento para refactorizaciones de Java, salidos de
la **Universidade Federal de Campina Grande (UFCG, Brasil)** — **Melina Mongiovi** con
**Rohit Gheyi** como orientador, publicado en *Science of Computer Programming* (2014) y en una
disertación de maestría de la UFCG (2013). El trabajo **encontró cambios de comportamiento que habían
pasado desapercibidos**.

🔴 **Y la cota honesta, que es la mitad del hallazgo:** **no se localizó repositorio mantenido ni
página viva del proyecto**; las fuentes son **publicaciones de 2013–2014**. ⇒ **LATAM aporta la
especie correcta y la aporta MUERTA.** **No se publica como fila de tabla** —no hay slug que
verificar— **y por eso NO entra en las 22 filas del sustrato.** Hueco **`G59-5`**.

📌 **LA LECTURA QUE VALE, Y ES LA MÁS FUERTE DEL PASE:** la región que contribuye a este plano
contribuye **a la mitad que nadie paga**, y su contribución **está ella misma descapitalizada**
(académica, sin mantenimiento, sin repositorio). **No es que LATAM esté ausente: es que LATAM está
donde no hay dinero.** Combinado con la cabeza mundial de esa misma clase
—`erfan-arvan/reu-equivalence-verifier`, **0★ y sin fichero de licencia**— **la clase entera, en todas
las regiones, es un yermo. LATAM no está peor que el resto: está en la misma parte pobre del plano.**

⚠️ **`59-P7` se cobra como ACIERTO en su mitad LATAM (octava vez consecutiva que no es cero) y se
declara que la especie estaba predicha**: el sobre dijo «predigo la clase de verificación presente y
descapitalizada», y lo que LATAM aporta es exactamente eso.

**Regulación y adopción (fuente secundaria):** ningún país de la región tiene **un régimen de IA
plenamente maduro y armonizado**; **Chile** tiene proyecto en el Congreso y **Uruguay** fue el primero
de la región en firmar el Convenio Marco del Consejo de Europa (2025). **El BID midió un 85 % de uso
de IA generativa entre startups** y el WEF estima **+1,9–2,3 % anual de productividad**;
**Thomson Reuters sitúa a la región en el 1,12 % del gasto mundial en IA (2025)**.

**Oportunidad concreta para un encargo LATAM:** aquí **el argumento de licencia no vende** (el
inventario estricto es raro) pero **el de coste sí**: la región tiene **talento académico probado en
verificación de refactorizaciones** y **ninguna herramienta viva que lo explote**. ⇒ **La jugada es
reconstruir SafeRefactorImpact sobre piezas vivas y permisivas** —`INRIA/spoon` (MIT) para el
metamodelo, generación de pruebas sobre los métodos afectados— y **ofrecer «migración CON prueba de
equivalencia» como diferenciador**, que es justo lo que ningún competidor puede comprar hecho porque
**no existe en el mercado**.


### Actualización del pase 60 (2026-12-19) — **LATAM en el plano del olvido en los pesos: CERO, y por primera vez en varios pases el cero se declara SIN ATENUARLO**

🔴 **No hay ni una sola fila atribuible a LATAM en este plano, y no se disimula.** Lo buscado y lo que
devolvió, para que el hueco sea auditable y no un silencio: `machine unlearning in:name` **587** y
`unlearning in:name` **1.916** sin una cabeza atribuible a la región; **`desaprendizaje`** y
**`olvido máquina`** **no aparecen como término de repositorio**; y la atribución por ubicación del
dueño **está caída para TODAS las regiones por igual** (`users/{login}` → 403), de modo que
**el cero de LATAM es, en rigor, «cero encontrado con un instrumento ciego»** y así se publica.
⚠️ **Esto rompe la racha de ocho pases en que `travel` y esta KB encontraban LATAM ≠ 0: aquí es 0, y
la honestidad del 0 vale más que una fila forzada.**

**Lo que LATAM sí tiene, y es lo que de verdad importa para un encargo:** el **deber está llegando** y
la **capacidad de construirlo está nearshore**. Medido: ningún país de la región tiene aún un régimen
de IA maduro y armonizado; **Chile** tiene un proyecto en el Congreso; **Uruguay** fue en 2025 el
primer país latinoamericano en firmar el Convenio Marco del Consejo de Europa sobre IA y derechos
humanos; la región sigue el modelo de la UE, con la crítica explícita de que eso puede derivar en
**sobre-regulación**. Adopción: **85 %** de las startups encuestadas por el BID (mayo de 2026) ya usa
IA generativa, pero la región fue sólo el **1,12 %** del gasto mundial en IA en 2025 y la mayor parte
de la adopción se concentra en el sector financiero.

🔑 **Lo que decide un encargo LATAM:** la región **no escribirá la biblioteca de unlearning** —no la
escribe nadie fuera de una decena de laboratorios— **pero es donde se puede montar y operar el
PROCEDIMIENTO** (linaje, IDs estables, camino de borrado hasta el índice, compactación verificada),
que es la parte del entregable que **no depende de investigación puntera y sí de ingeniería
disciplinada**. **Ése es el encaje nearshore real, y conviene no venderlo como investigación.**

### Actualización del pase 61 (2026-12-19) — **LATAM en el plano de la clase de apertura: NO es cero, y el hallazgo es peor que un cero — el modelo insignia de la región se anuncia «open source» en toda la prensa mundial y publica su tubería SIN LICENCIA y ARCHIVADA**

🔴 **Predije `LATAM = 0` y es FALSO. Se declara como fallo** (`61-P13`), y lo que hay en su lugar es
más citable que el cero.

**`org:latam-gpt`, medido entero el 2026-12-19:**

| Repo | ★ | Licencia | `archived` | `pushed_at` |
|---|---|---|---|---|
| `latam-gpt/llm-data-eval` | 16 | **SIN FICHERO** | 🔴 **`true`** | 2024-12-03 |
| `latam-gpt/toxicity-classifier` | 5 | **SIN FICHERO** | 🔴 **`true`** | 2024-12-26 |
| `latam-gpt/language_identifier` | 3 | **SIN FICHERO** | `false` | 2025-07-09 |
| `latam-gpt/training-estimations` | 2 | **SIN FICHERO** | 🔴 **`true`** | 2024-11-29 |
| `latam-gpt/anonymization-filter` | 1 | **MIT** | 🔴 **`true`** | 2025-05-19 |
| `latam-gpt/data-deduplication` | 0 | **SIN FICHERO** | 🔴 **`true`** | 2025-01-13 |
| `latam-gpt/fasttext-classifiers` | 0 | **SIN FICHERO** | 🔴 **`true`** | 2025-05-19 |
| `latam-gpt/.github` | 0 | **SIN FICHERO** | `false` | 2026-10-28 |

**Totales: 8 repositorios · 27★ sumadas · 7 de 8 SIN FICHERO DE LICENCIA · 6 de 8 ARCHIVADOS.**
🔴 **El único con licencia limpia (MIT) está archivado.** **Latam-GPT se lanzó en febrero de 2026 y
su código estaba archivado desde 2025.**

**El resto de la región, y también está medido:**
[`datos-Fundar/latamgpt`](https://github.com/datos-Fundar/latamgpt) (Argentina, datos de
entrenamiento) — **0★, `NOASSERTION`**, 2025-10-15 · [`jsnk07/latamgpt-sv`](https://github.com/jsnk07/latamgpt-sv)
(**corpus nacional de El Salvador**) — **0★, SIN FICHERO**, `pushed_at` **2026-12-18, ayer** ·
`CENIA-DEV/multilingual-translator` — **Apache-2.0**, 2★.

🥇 **El contraste que hay que llevar a una propuesta:** la región **sí construye** —65 instituciones
de 15 países según la cobertura— **y no licencia**. **Un cliente que quiera partir de Latam-GPT no
puede reutilizar legalmente ni el filtro de anonimización ni el deduplicador: no hay concesión.**
🔵 *Reserva: Chile apenas tiene regulación de IA y el propio proyecto apoya su marco responsable en
el compromiso del equipo; Brasil sigue con su proyecto de ley horizontal en trámite y no he
confirmado su estado a diciembre de 2026.*

🔑 **Lo que decide un encargo LATAM, y es ingeniería, no investigación:** la región tiene el corpus,
las instituciones y el problema cultural bien planteado, **y le falta exactamente la capa que este
plano mide: poner `LICENSE` y clasificar.** Es **barato, no requiere cómputo de frontera y
desbloquea la reutilización de todo lo demás.** ⇒ **Es el encaje nearshore más limpio del pase: no
vender un modelo, vender el expediente de apertura del modelo que la región ya tiene.**

### Actualización del pase 62 (2026-12-19) — **LATAM en el plano de la instrucción de agente: CERO en la señal de lengua, y esta vez el cero se publica SIN atenuarlo y SIN venderlo como hallazgo**

**El dato, desnudo:** sobre los **100** primeros repositorios de `topic:agents-md` por estrellas
(**4.037** en total), **0 llevan marcador hispano o lusófono en la descripción**, frente a **11 con
marcador CJK**. **No se encontró ningún artefacto de definición, ninguna herramienta y ninguna
colección atribuible a la región.**

🔴 **Y aquí se rompe deliberadamente una racha de esta KB.** Los pases 51, 52, 57, 58 y 59
encontraron que LATAM *«no es cero»* y el 57 llegó a llamarlo *«la SEXTA subestimación consecutiva
de su capa estatutaria»*. **Este pase NO busca el «casi» para no dar un cero.** Se dice por qué:

1. **El cero de este plano no mide capacidad regional, y por eso no es comparable con los
   anteriores.** Los ceros de los pases 50–59 eran ceros en planos **normativos**, donde la ausencia
   decía algo sobre si la región participa en el estándar. **Este plano no tiene estándar, no tiene
   regulador y no tiene barrera de entrada: el fichero son 323 palabras sin una sola palabra
   normativa.** Un cero aquí no significa «la región no puede»; significa, como mucho, **«la región
   no publica EN ESPAÑOL las colecciones que otros sí publican en chino».**
2. **El instrumento es un *proxy* de lengua, no de región, y falla en las dos direcciones.** El pase
   50 ya midió que la lengua no es la región; el 51 encontró un acierto LATAM **con README en
   inglés**. ⇒ **Un repositorio brasileño o argentino escrito en inglés sería invisible para este
   instrumento, y eso hace que el 0 % NO sea una cota superior creíble de la participación real.**
3. **El instrumento que daría la respuesta buena está RECHAZADO:** `gh api users/{login}` →
   *«sessions are bound to their configured repositories»*. **Sin él, la pregunta
   «¿cuántos de estos 4.037 repositorios tienen dueño en LATAM?» NO ES CONTESTABLE desde este
   entorno.** Ver `G62-3`.

📌 ⇒ **Se publica como lo que es: un CERO DE INSTRUMENTO sobre un *proxy* débil, en un plano donde un
cero no sería informativo aunque fuera real.** **Un encargo LATAM no debe leer este apartado como
«la región va por detrás en agentes de codificación».** Para eso la cifra pertinente es otra y está
medida por un tercero: **el 38 % de las organizaciones latinoamericanas ya usa IA de código abierto,
con México (65 %) y Brasil (46 %) a la cabeza de la región** (Linux Foundation, informe de diciembre
de 2025) — **una adopción que, si acaso, apunta en dirección contraria al cero de este censo.**

⚠️ **Contexto regulatorio regional, que tampoco toca este plano:** Brasil convirtió la **ANPD en
agencia reguladora plena el 25 de febrero de 2026** mientras su marco general de IA sigue en
desarrollo; México tiene enmiendas de IA a la LFDA, la LFT y la ley de cine **propuestas y
pendientes de publicación** a principios de 2026; Chile impulsó **Latam-GPT**, lanzado en febrero.
**Ninguno regula el fichero de instrucciones de un repositorio**, y el pase 61 ya documentó que la
tubería de datos de Latam-GPT se publica **sin licencia y archivada**.
## Posicionamiento Globant

| Palanca | Por qué es defendible |
|---------|----------------------|
| **"No compramos, construimos" es la nueva demanda** | Un tercio de las organizaciones ya rechazó comprar software porque puede construirlo con agentes (McKinsey). Globant vende la capacidad de construirlo **bien**, que es lo que esos clientes todavía no tienen. |
| **La brecha 79%→23% es el producto** | Llevar agentes de piloto a producción, con Temporal + evals + consola de human-in-the-loop. Gartner proyecta >40% de abandono: evitarlo es un entregable medible. |
| **Neutralidad de proveedor como skill vendible** | Tres piezas distintas (`litellm`, `magpie`, `cc-switch`) con 260k★ combinadas resuelven lo mismo. Ningún cliente quiere casarse con un proveedor, y casi nadie sabe cómo no hacerlo. |
| **Due diligence de licencias** | Seis de las plataformas más estrelladas de este vertical **no son open source en sentido OSI** (n8n, Dify, NocoBase, Phoenix, y Twenty parcialmente). Detectarlo en la semana uno, y no en la auditoría del cliente, es valor directo. |
| **Cumplimiento multi-jurisdiccional como arquitectura** | Cuatro regiones, cuatro regímenes, y en APAC cinco dentro de una. El framework agentic de Singapur (ene 2026) es el mejor andamio y es público. |
| **Presencia LATAM sobre la brecha más ancha del mundo** | 80% de uso, 6% de impacto, cuatro barreras que son exactamente los insumos de una software factory. **Y desde el 2026-11-16, la restricción de exportación de chips a Brasil convierte el diseño sobre open-weights en mitigación de riesgo, no en ahorro.** |
| **Aislamiento, política e identidad de agentes** *(nuevo, pase 6)* | **18 de 19 piezas del plano son Apache-2.0 o MIT**, y la capa de identidad —la que todo cliente regulado pregunta primero— tiene **un solo repo en GitHub con ≥500★** (`thunder-id/thunderid`, 621★). Del lado propietario, **Microsoft Entra Agent ID llegó a GA en abril de 2026**. **El ecosistema cerrado tiene producto de identidad de agentes y el abierto todavía no**: ese hueco es simultáneamente la oportunidad de arquitectura de Globant y el riesgo de lock-in del cliente, y se puede decir en una frase en una reunión de compras. |
| **"Producción" hay que definirla antes de prometerla** | El rango publicado de agentes en producción va de **8.6% a 70%** según la definición. Un integrador que entra definiendo el término —SLA, on-call, audit trail— y midiendo contra esa definición está vendiendo rigor donde el resto vende una cifra. |

---
*Ver también: `intel/trends.md` (tendencias) y `compose/patterns.md` (recetas por región).*

### Añadido pase 21 (2026-12-03) — posicionamiento en el plano de la declaración energética: **el mismo número, cuatro destinatarios, y por eso no hay una herramienta**

**La tesis del pase, y explica el hueco de oferta en vez de sólo señalarlo.** Las cuatro regiones
piden **la misma cantidad física** —kWh, litros, calor residual— pero la entregan a **cuatro
funciones distintas del Estado**:

| Región | Unidad de la obligación | Destinatario del número | Consecuencia de declararlo | Quién compra dentro del cliente |
|---|---|---|---|---|
| **EMEA** | La **instalación** (≥500 kW de TI) | **Base de datos europea** común | **Etiqueta electrónica pública** y comparable | Sostenibilidad / Legal |
| **North America** | La **instalación** (20/100 MW) **y** la **empresa** (US$500 M/1.000 M) | **Regulador tarifario** y **fisco** estatal; CARB a nivel empresa | **Clase tarifaria**, recargo por kWh, impuesto | Finanzas y Regulatorio de energía |
| **APAC** | El **diseño** (techo de PUE) | **Benchmark industrial**; en Japón, **el sitio web del propio operador** | Incumplir el techo afecta la **licencia para construir/operar** | Ingeniería / Operaciones |
| **LATAM** | El **insumo** (WUE ≤0,05 L/kWh en Brasil) | **Administrador del incentivo fiscal** | Se **conserva o se pierde la suspensión tributaria** | **Fiscal / Finanzas** |

→ **Por eso no existe «la» herramienta abierta de declaración energética: no existe «el» artefacto.**
Las 36 direcciones medidas incluyen piezas excelentes para producir **la magnitud** (kepler,
scaphandre, codecarbon, cloud-carbon-footprint, boaviztapi) y **ninguna** que produzca **el envío**.
Es el mismo mecanismo que esta KB ya registró en los pases 18, 19 y 20 —*el substrato existe, falta
la pieza que lo convierte en expediente*— pero con una causa **nueva y más profunda**: en los planos
anteriores el artefacto era único y nadie lo había escrito; **acá hay cuatro artefactos mutuamente
incompatibles**, así que la pieza faltante no es un exportador sino **un mapeo**.

**Dónde está el dinero, en orden de cercanía temporal:**
1. **EMEA, remediación inmediata.** Dos tercios de los obligados **no declararon** en el primer
   ciclo (770 = ~36 %). El esquema de calificación convierte el número en etiqueta pública, así que
   el incentivo pasa de cumplir a **no quedar mal comparado**. Es venta de hoy, no de preparación.
2. **LATAM/Brasil, defensa de un beneficio cuantificable.** WUE ≤0,05 L/kWh anual con un tributo
   suspendido del otro lado: el caso de negocio se calcula solo y el comprador es Finanzas.
3. **NA, el hueco de formato.** La plantilla CARB de alcances 1 y 2 es **voluntaria en 2026** y de
   esquema estable; no hay herramienta abierta que la emita. Con ~42 leyes estatales y **486 medidas
   propuestas**, lo vendible no es «cumplimiento» sino **un mapeo de umbrales** (20 MW, 100 MW,
   US$500 M, US$1.000 M).
4. **APAC, ingeniería antes que informe.** El entregable es **defendible y publicable** (Japón
   obliga a publicar el PUE propio), lo que lo hace **más** apto para open source, no menos.

**La frontera honesta de este plano, y hay que decirla en la propuesta:** el número que se declara
depende de **factores de emisión y datos de fabricación** cuya capa abierta es débil y, en el caso de
`Boavizta/environmental-footprint-data`, **se descalifica a sí misma por escrito** para evaluaciones
precisas («WE RECOMMAND NOT USING THESE DATA TO MAKE ACCURATE IMPACTS EVALUATIONS»), además de
declarar su licencia **sólo en prosa del README**. Un estudio puede construir la **cadena de
medición, trazabilidad y envío**; **no** puede garantizar la exactitud del factor que el regulador
dará por bueno. **Vender «cumplimiento garantizado» en este plano es vender algo que la capa de datos
abierta no sostiene.** Lo que sí se vende es **la traza**: de qué medidor salió cada kWh, con qué
factor se convirtió, y con qué versión del dataset — que es exactamente lo que un esquema de
calificación público vuelve indispensable.

### Añadido 2026-12-05 (pase 24) — posicionamiento en el plano de la decisión de empleo automatizada

**La configuración de este plano es, de los 24 pases de esta KB, la MÁS favorable a un estudio, y
conviene decir por qué con precisión y sin euforia:**

| Lo que hace falta | ¿Existe abierto? | ¿Permisivo? | ¿Quién lo tiene que hacer? |
|---|---|---|---|
| Métricas de equidad | **Sí, maduro** (`fairlearn` 2.314★, `AIF360` 2.888★, `aequitas` 780★) | **Sí**: MIT, Apache-2.0 | Ya está hecho |
| Explicación individual | **Sí** (`interpret` 6.998★) | **Sí**: MIT | Ya está hecho |
| Vigilancia de deriva | **Sí** (`evidently` 8.098★, `giskard`) | **Sí**: Apache-2.0 | Ya está hecho |
| **Mapeo del artefacto normativo a la métrica** | **4 repos, 4 estrellas en total** | Sí | **NADIE. Acá está la IP** |
| **Trazabilidad candidato × modelo × decisión** | **Ninguna plataforma lo guarda** | — | **Integración: trabajo de estudio** |
| **Registro de 27 transposiciones (EMEA)** | **No existe** | — | **Retainer** |
| **Protocolo de fiscalización de caja negra (LATAM)** | **No existe** | — | **El obligado ya pidió ayuda** |

> **Las piezas caras están hechas, son permisivas y están vivas. Lo que falta es exactamente lo que
> un cliente no puede comprar en ningún catálogo: el pegamento entre un texto legal y un número.**
> Es la inversa del pase 18 (había estándar y la distribución estaba capturada) y del pase 22 (no
> había esquema, así que no había nada que pegar). **Acá hay substrato y hay deber, y en medio no hay
> nada.**

**Dos cosas que NO se prometen, y van por escrito en la propuesta:**
1. 🔴 **La auditoría independiente de la Local Law 144 no la puede firmar quien construye la
   herramienta.** El producto es *«saber qué va a decir el auditor antes de que lo diga»*, y eso se
   cotiza distinto —y mejor— que un dictamen.
2. 🔴 **Dos piezas quedan fuera del catálogo y hay que decir que se excluyeron a propósito:**
   `SeldonIO/alibi-detect` (**BSL 1.1**, 2.555★) y `SolasAI/solas-ai-disparity` (**CC BY-NC-ND 4.0**).
   **Son las dos que la arquitectura obvia elegiría.** Un competidor que las incluya está prometiendo
   algo que no puede entregar, **y eso es un argumento de venta si se dice bien.**


### Añadido 2026-12-05 (pase 25) — posicionamiento en el plano de la procedencia del contenido: **las piezas caras están hechas y son permisivas; lo que falta es que la marca SOBREVIVA a la publicación**

**La configuración de este plano se parece a la del pase 24 en la forma y es distinta en el cuello de
botella, y conviene no confundirlas:**

| Lo que hace falta | ¿Existe abierto? | ¿Permisivo? | ¿Quién lo tiene que hacer? |
|---|---|---|---|
| Firmar y leer manifiestos C2PA | **Sí, de referencia** (`c2pa-rs` 463★, `c2patool` 178★, `c2pa-python` 111★) | **Sí**: MIT **OR** Apache-2.0 | Ya está hecho |
| Marca de agua invisible multimodal | **Sí** (`content-seal` 245★, `InvisMark` 67★) | **Sí**: MIT | Ya está hecho |
| C2PA en **texto** | **Una sola pieza en el mundo** (`c2patxt` 6★) | Sí: Apache-2.0 | **Frágil. Riesgo de bus factor 1** |
| 🔴 **Que la marca sobreviva al CMS y a la CDN** | **NO. Está MEDIDO que se rompe** | — | **Acá está el trabajo de estudio** |
| 🔴 **Mapear el artefacto normativo al campo** | **21 repos, ~4★ en total** | Sí | **NADIE. Acá está la IP** |
| **Parametrizar la etiqueta por jurisdicción** | **No existe** | — | **El entregable transregional** |
| **Índice por ventana temporal (72 h)** | **No existe** | — | **La receta de LATAM** |

> **La diferencia con el pase 24, dicha con precisión: allí faltaba el PEGAMENTO entre un texto legal y
> un número. Acá el pegamento es más barato y lo que falta es una PRUEBA — que lo firmado siga firmado
> después de pasar por WordPress, ocho plugins y una CDN.** Es el pase 18 del revés: allí había estándar
> y la distribución estaba capturada; **acá hay estándar, la distribución es abierta, y la distribución
> rompe el estándar sin querer.**

**Las tres palancas defendibles, en orden de defensibilidad:**
1. ★★★ **«Firmar no es cumplir»** — y se demuestra en una reunión con un dato medido, no con una
   opinión: con los ajustes por defecto de WordPress el manifiesto C2PA en texto queda **inválido**, en
   los dos temas, por `wptexturize()`. **Un competidor que entregue «integramos el SDK» entrega algo
   que no cumple, y se puede probar delante del cliente.**
2. ★★ **«La etiqueta se parametriza o se reescribe el producto»** — Corea pondera la edad y exceptúa la
   obra artística; China exige dos etiquetas y verificación en la subida; California exige la versión
   del modelo; Europa exige las cuatro modalidades. **Cuatro regímenes, cuatro artefactos distintos.
   Nadie vende el parametrizador.**
3. **«No prometemos inviolabilidad, prometemos cumplimiento y traza»** — y es una ventaja, no una
   rebaja: hay **36.393★** de herramienta de borrado y un paper de NeurIPS que demuestra que las marcas
   invisibles son removibles. **Quien prometa lo contrario está vendiendo algo falsable en una tarde.**

**Dos cosas que NO se prometen, y van por escrito en la propuesta:**
1. 🔴 **Robustez de la marca frente a un atacante.** Ver arriba. El entregable es **detectabilidad en
   condiciones normales de publicación** y **la traza de quién firmó qué y cuándo**.
2. 🔴 **Dos piezas quedan fuera del catálogo a propósito y hay que decirlo:**
   `MatrixA/aicheck` (**247★**, el detector más estrellado que no es de un gigante — **su `LICENSE` son
   725 B de encabezado AGPL, no una licencia**) y `numbersprotocol/pyc2pa` (**GPL-3.0 y sin push desde
   2022**). **Son las dos que una búsqueda rápida elegiría.** ⚠️ Y una tercera advertencia de
   arquitectura: **`ShieldMnt/invisible-watermark` (1.994★, MIT) es la librería más estrellada del plano
   y lleva más de dos años sin un commit.** La popularidad no es mantenimiento.

**Y la nota de licencia que distingue a este plano de todos los anteriores (Tendencia 92):** el
**software** es permisivo sin fricción, pero **la NORMA que hay que citar para justificar la
arquitectura —`c2pa-org/specifications`— es CC-BY-4.0 y arrastra ATRIBUCIÓN al entregable del cliente.**
En cambio la guía de AWS es **MIT-0 y no arrastra ni atribución**. **Tres clases de obligación en un
solo plano: hay que clasificar por lo que arrastra, no por si «es abierto».**


### Añadido 2026-12-06 (pase 26) — posicionamiento en el plano del patrón oscuro: **el único plano medido en 26 pases donde el estudio puede estar PRODUCIENDO la infracción que vende auditar**

**Por qué este plano es distinto de los 25 anteriores para Globant.** En los planos de procedencia,
energía, reparabilidad o garantía de edad, el estudio construye una pieza que **observa** un sistema
regulado. **Aquí el objeto regulado ES LA INTERFAZ, y el estudio construye interfaces.** Hay
literatura de 2026 que mide diseños engañosos en **componentes de comercio generados por LLM**
(arXiv 2502.13499, leído solo por título y resumen — hueco 4). ⇒ 🔴 **Un estudio que genera checkouts
con agentes está en el lado del OBLIGADO, no en el del auditor. Esto es una ventaja comercial y un
riesgo, en ese orden: nadie está mejor situado para poner la lista negra en el prompt del generador, y
nadie está peor situado si no lo hace.** Receta 41, regla 3.

**Las tres cosas que el estudio puede vender mañana, con la pieza concreta:**

1. ⭐⭐ **La autoauditoría india con alcance honesto (Receta 38).** Es el único deber del mundo que ya
   exige un **entregable público y fechado** — certificado anual mostrable. El suministro existe
   (`gpc-web-crawler` MIT, `why-darkpattern` Apache-2.0) y **el diferenciador es declarar 8 de 13
   automatizadas y 5 por revisión humana**, porque el corpus no da para más (tendencia 95). **Un
   competidor que prometa 13/13 está firmando una declaración falsa.**
2. ⭐ **El módulo de cancelación conforme para WooCommerce y Magento.** No existe en ninguna licencia
   (ver `verticals/solutions.md`), la obligación está enumerada en cuatro jurisdicciones, y el objeto
   es un flujo de UI acotado. **Es el hueco de suministro mejor definido de los pases 22-26.**
3. ⭐ **El mapeo doctrina→práctica para LATAM**, usando las 13 categorías indias como marco técnico y
   el CDC y el art. 20 de la LGPD como base jurídica. **Marco de referencia, no base legal** — y
   decirlo así es parte del valor.

🔴 **Y LA PIEZA DE INFRAESTRUCTURA QUE FALTA EN LAS CUATRO REGIONES, QUE ES LO QUE DE VERDAD DEBERÍA
CONSTRUIRSE: un registro de reglas con VIGENCIA.** La tendencia 96 lo demuestra con un caso real: el
único artefacto del plano que cita norma por artículo cita a la vez un artículo vivo (DSA 25) y una
regla vacada (FTC click-to-cancel). **Cualquier producto de cumplimiento de interfaz necesita que cada
regla lleve `jurisdicción`, `instrumento`, `artículo`, `valid_from`, `valid_until` y `fuente` — y que
el agente se NIEGUE a citar una regla sin esos campos.** Ninguna de las 14 piezas del substrato lo
tiene. **Eso es construible en semanas y es lo que convierte un detector en un producto defendible.**

⚠️ **Lo que el estudio NO debe vender en este plano: una puntuación de conformidad.** Cinco de las 13
categorías no son decidibles desde el DOM y otras cinco no tienen dato de entrenamiento. **El
entregable honesto es evidencia + alcance declarado, y en North America directamente un expediente.**

### Añadido 2026-12-06 (pase 27) — posicionamiento en el plano de la interoperabilidad de mensajería: **el primer plano de 27 en que el último metro del entregable NO PUEDE SER ABIERTO, y hay que vender el expediente en vez del conector**

**Lo que el estudio puede entregar hoy, con licencia verificada por bytes.** La capa completa de una
red de mensajería interoperable propia es **permisiva y está viva**: `openmls` (MIT, 1.058 B),
`matrix-rust-sdk` y `matrix-spec` (Apache-2.0, 10.174 B), `beeper/bridge-manager` (Apache-2.0),
`cisco/mlspp` (BSD-2-Clause), `LukaJCB/ts-mls` (MIT), y como plataforma `Rocket.Chat` (**MIT en el
núcleo**, 46.626★) o `zulip` (Apache-2.0, 26.381★). **Eso es la Receta 42 y se puede firmar.**

🔴 **LO QUE EL ESTUDIO NO PUEDE ENTREGAR, Y ES LA FRASE QUE VA EN LA PRIMERA REUNIÓN: un conector
abierto al canal del art. 7.** La documentación llega **bajo NDA** (BEREC BoR (25) 21) y lo escrito
con ella no es publicable. **En 27 pases esta KB no había encontrado un plano cuyo último metro fuera
jurídicamente incompatible con el código abierto. Este lo es.** ⇒ **El entregable que sí existe es el
EXPEDIENTE: la oferta de referencia convertida en documento operable, el reloj de tres meses
instrumentado, la prueba de equivalencia de E2EE del solicitante, y la trazabilidad de lo entregado.**

***!!!* **Y EL RIESGO DE POSICIONAMIENTO QUE HAY QUE DECIR EN VOZ ALTA, PORQUE ES ESPECÍFICO DE ESTE
PLANO: el canal legal cobra DOS peajes al solicitante y el ilegal no cobra ninguno.** El peaje de
EMEA es la **confidencialidad** (NDA); el de APAC es la **revelación** —la JFTC está examinando
desde el 2026-08-21 si Apple o Google usaron indebidamente la información comercialmente sensible que
los rivales les entregaron **al solicitar interoperabilidad**—. **Si un cliente nos pide «pedir
interoperabilidad» en su nombre, la primera entrega no es técnica: es advertirle que la solicitud
revela su hoja de ruta a su competidor más grande, y que un regulador ya está investigando
precisamente ese abuso.** !!!***

**Dónde está la ventaja real del estudio.** No en construir el puente —el puente al jardín no se
puede publicar— sino en **los dos artefactos que la tendencia 107 identificó como los correctos para
un plano pre-estándar**: el **`DIVERGENCES.md`** (en qué se aparta la implementación del borrador y
por qué) y la **terna de conformidad** `documento@revisión en fecha`. ✅ **Eso es metodología
vendible, es lo que `runneglobal/interop` hizo bien con 1★, y es reutilizable en cualquier plano cuyo
estándar sea un borrador móvil.**

⚠️ **El límite de honestidad del posicionamiento: NO se verificó que ninguna de estas piezas FUNCIONE
—no se ejecutó nada—, ni se leyó el texto primario del art. 7, ni la Opinión BEREC, ni el anuncio de
Meta. Tres dominios no resuelven en este entorno. Todo hecho regulatorio de este pase es un
resultado de búsqueda con fuente nombrada, y se dice así en la tendencia 105 y en el registro de
huecos.**


### Añadido 2026-12-06 (pase 28) — posicionamiento en el plano del deber de supresión del corredor de datos: **el primer plano de 28 donde el ALGORITMO difícil ya está regalado y lo que falta es la INTEGRACIÓN — y donde el activo de datos está cerrado por licencia, no por secreto**

**Por qué este plano es vendible y en qué se diferencia de los 27 anteriores.** En casi todos los planos que esta KB midió, lo que faltaba era la pieza que **mapea el deber**. Aquí **esa pieza existe, es MIT y está terminada en su parte más difícil**: [`mlaass/drop-hash`](https://github.com/mlaass/drop-hash) resuelve la normalización e *hashing* byte-exacto de la **spec DROP v1.3.0**, que es donde un proyecto fracasa en silencio. ⇒ **El estudio no tiene que investigar el algoritmo: tiene que integrarlo.** Eso baja el riesgo técnico y mueve el valor a donde Globant es fuerte — **catálogo, linaje, integración con almacenes y evidencia**.

🔴 **Y la diferencia con el pase 27, que conviene decir en voz alta porque invierte su conclusión.** El pase 27 cerró con *«el último metro del entregable NO PUEDE SER ABIERTO: hay que vender el expediente en vez del conector»*, porque la documentación del deber era **gratuita Y BAJO NDA**. **Aquí es lo contrario: la especificación es PÚBLICA, está VERSIONADA (v1.3.0, 2026-11-19) y trae VECTORES DE PRUEBA OFICIALES.** ⇒ **En este plano el conector SÍ se puede publicar. Es el primero de 28 del que esto puede decirse.**

**Pero el activo está cerrado por otra vía, y es la que hay que gestionar en la propuesta.** Las dos mejores **listas** de corredores —`yaelwrites` (**7.048★**) y el directorio del propio proveedor `optery` (68★)— son **CC BY-NC-SA 4.0**. ⇒ **El estudio puede adoptar el runner MIT y NO puede entregar la lista.** En toda propuesta hay que presupuestar **la construcción del inventario desde los registros estatales** (California, Vermont, Texas, Oregon son fuente pública) o, fuera de Estados Unidos, **como investigación**. 🔴 **Es la primera vez en 28 pases que el bloqueo del activo central es de LICENCIA y no de disponibilidad: el dato está ahí, a la vista, y no se puede usar.**

**Dónde se posiciona el estudio, por región y sin igualar las cuatro.** En **North America** se vende **el cumplidor del lado del corredor**, porque el obligado existe, tiene multa por solicitud y por día y dos ventanas de 45 días. En **EMEA** y **LATAM** se vende **el inventario y el expediente**, porque el derecho es fuerte y **el canal no existe** — y en LATAM hay además un comprador con calendario, la **ANPD con rango de agencia desde la Ley 15.352/2026**. En **APAC** se vende **la investigación previa**, porque las leyes marco se movieron en 2026 y **ninguna creó el canal**, y porque la cobertura abierta de la región es **una *issue*, no código**.

⚠️ **Y el riesgo de reputación que este plano trae y los anteriores no.** El tier de consumo del plano se llama, literalmente, `f-ck_data_brokers`, y es el repo de **4.752★ empujado hoy**. Es **MIT** y es técnicamente la mejor base del tier de consumo. **Si entra en un entregable, entra por su nombre real y con la decisión tomada explícitamente con el cliente** — no se renombra en silencio ni se oculta la procedencia. **El pase 26 ya registró que este estudio puede estar PRODUCIENDO la infracción que vende auditar; aquí el riesgo es distinto y menor, pero es de marca y se nombra.**
### Añadido 2026-12-07 (pase 29) — posicionamiento en el plano de la cadena de actores del CRA: **el primer plano de 29 donde el entregable NO es software, es un ACTA — y donde la ley GARANTIZA que el upstream no pueda hacerlo por nosotros**

**La forma del encargo, y es nueva.** En los 28 planos anteriores el entregable era siempre un artefacto ejecutable: un validador, un conector, un clasificador, un runner. **Aquí los motores ya están construidos, son maduros, están vivos y son Apache-2.0** — Dependency-Track (4.584★, 888 forks), ScanCode (2.694★), ORT (2.129★), GUAC (1.586★), todos empujados esta semana. **No hay nada que escanear que no esté escaneado.** Lo que falta es **la capa que dice QUIÉN RESPONDE POR ESTE RELEASE Y CON QUÉ PRUEBA**, y eso es un **modelo de datos más un acta fechada**, no un modelo de lenguaje.

★★★ **Y LA RAZÓN POR LA QUE ESTE ENCARGO NO SE PUEDE DESINTERMEDIAR ESTÁ ESCRITA EN LA LEY, NO EN EL MERCADO.** El considerando 19 **prohíbe al steward afijar el marcado CE**. El art. 13(5) pone la diligencia debida sobre el fabricante, y el propio ORC WG documenta *«their inability to compel those projects»* a asumirla. ⇒ **El CRA es el primer régimen que esta KB mide donde la imposibilidad de delegar está GARANTIZADA POR DISEÑO. Ningún upstream, ningún proveedor y ninguna fundación pueden absorber este trabajo. Sólo lo puede hacer quien embarca, o alguien contratado por quien embarca.**

**Los tres entregables, en orden de madurez comercial:**

1. **Expediente de clasificación de actor** (2–3 semanas, Receta 49). **Un documento y una tabla, cero modelo.** Vendible **hoy**, porque la obligación de notificación del fabricante ya está vigente (2026-09-11, *secundario*) y la de importador/distribuidor/steward **no** (2027-12-11, *secundario*). **Es la ventana: el obligado ya lo está y sus verificadores aún no.**
2. **Registro de actor y puesta en el mercado** sobre Dependency-Track o SW360 (Receta 48). **Poco código, IP propia, porque codifica una decisión jurídica y no una medición.**
3. **Diligencia debida sustitutiva** para dependencias sin steward (Receta 50) — **que son la mayoría, documentado por el propio ORC WG.** Es la única parte del cumplimiento que el cliente controla por completo: **no depende de ningún acto delegado ni de la cooperación de nadie.**

**La puerta de entrada más barata que ha medido esta KB:** `orcwg/cra-hub` tiene **55 forks y un issue tracker público**, y su FAQ **etiqueta sus propios huecos** con un *maturity level* por respuesta y una sección `Questions which would benefit from European Commission guidance`. **Participar ahí es gratis, es público y sitúa al estudio en la mesa donde se escribe la doctrina.** ⚠️ Y el aviso de marca: **la doctrina es CC-BY-4.0, lo que obliga a atribuir en todo material derivado que se entregue al cliente.**

⛔ **LO QUE NO HAY QUE PROMETER, Y ES LA MITAD DEL VALOR DE ESTA ENTRADA:** (a) **«conformidad CRA»** — la declara el fabricante bajo su responsabilidad; (b) **«marcado CE»** sobre nada que venga de upstream — la ley lo hace imposible; (c) **«atestación del art. 25»** — el programa **no existe**: la Comisión está *facultada* a crearlo por acto delegado, será **voluntario**, y el propio plazo de la propuesta («Q2 of 2026») **venció hace ~6 meses según su propio README**; (d) cualquier cita de los *whitepapers* como derecho asentado — **son borradores que prohíben expresamente citarse de otro modo.**

⚠️ **Y EL RIESGO DE POSICIONAMIENTO, DICHO SIN ADORNO: toda la doctrina de este plano la escribe UNA SOLA CASA** (5 de 8 fundamentos son `orcwg/*`, Eclipse Foundation), y **ni la Comisión Europea ni CEN/CENELEC publican guía ni normas armonizadas en GitHub** (controles negativos, los dos muertos). **Un estudio que construya su práctica sobre esa interpretación hereda su riesgo de concentración. Hay que leer el reglamento, no sólo al intérprete — y esta sesión no pudo** (`eur-lex.europa.eu` HTTP 000, 21.º pase consecutivo).

### Añadido 2026-12-08 (pase 30) — posicionamiento en el plano de los requisitos esenciales del contrato inteligente: **el primer plano de 30 donde el entregable principal es DEMOSTRAR QUE EL DEBER NO SE APLICA — y donde el legislador está de nuestro lado del argumento**

**La inversión, dicha sin rodeos.** En los 29 planos anteriores el estudio encontraba un deber con suministro insuficiente y vendía la pieza que faltaba. Aquí el estudio encuentra un deber **sin destinatario**: el art. 36 regula los contratos inteligentes que ejecutan acuerdos de datos, y la especificación europea para ejecutar acuerdos de datos **no usa contratos inteligentes** (`contract negotiation` **101** contra `smart contract` **0**, sobre 115.291 B de especificación normativa).

**Lo que eso significa para una propuesta:**

1. **El entregable de mayor valor inmediato es un dictamen de NO aplicabilidad de dos páginas** (Receta 53). Cliente europeo con espacio de datos sobre EDC, FIWARE o Tractus-X ⇒ el art. 36 **no se activa**, y demostrarlo cuesta una medición reproducible en un minuto. **Cobrar un proyecto de ingeniería de conformidad por este caso es el fracaso de este plano, y es el error que el mercado va a cometer.**
2. **Para quien SÍ usa contratos inteligentes, el expediente es defendible y no hay competencia.** El censo de la capa del deber es **0 y es RUIDO PURO**: `smart contract conformity` **0**, `declaration of conformity smart contract` **0**, `data act smart contract` **7 y los 7 ruido**, `data act article 36` **2 y los 2 una plantilla web**. **Nadie está vendiendo esto.**
3. **La pieza técnica ya está construida y es MIT.** `OpenZeppelin/openzeppelin-contracts` (**27.379★**, MIT) implementa literalmente el 36(1)(b) y el 36(1)(a). ⚠️ **Y el aviso de licencia que decide el proyecto: los VERIFICADORES del plano son casi todos copyleft** —`crytic/slither` (6.422★) y `trailofbits/slither-mcp` son **AGPL-3.0**, `Auditware/radar` es **GPL-3.0**— **mientras los dos únicos permisivos son `CoinFabrik/scout-audit` (MIT) y `0xxfu/sother` (MIT)**. Construir el comprobador sobre Slither y servirlo como SaaS **contagia**. **Esta elección es la receta, no un detalle de implementación.**
4. **El riesgo que hay que poner en la propuesta, no esconder:** el **Digital Omnibus** propone **suprimir el art. 36** y el Consejo mantiene la supresión (doc. **14756/26**). ⇒ **Un proyecto de 18 meses construido sobre este deber puede quedarse sin deber.** El encargo correcto es **corto, documental y con revisión programada**, no una plataforma.
5. **Y la palanca geográfica que no es obvia:** la obligación recae en el **vendedor de la aplicación**, no en el titular de los datos. ⇒ **Una casa de software NO europea que entrega una aplicación con contratos inteligentes a un cliente europeo puede ser el obligado.** Eso convierte el plano en vendible desde North America y LATAM, aunque allí no haya deber local.

**Lo que NO debemos afirmar nunca**, y está tabulado en la Receta 54: «conforme al art. 36» (no hay norma armonizada contra la que medir), «emito la declaración UE de conformidad» (es un acto de responsabilidad del obligado, y un agente no es un obligado), «tiene *kill switch*, por tanto cumple» (medido: un `pause()` sin guarda es una denegación de servicio con forma de cumplimiento) y, en el sentido inverso y más fácil de cometer, «su conector EDC no cumple el art. 36» (**si no hay contrato inteligente, no aplica**).

### Añadido 2026-12-08 (pase 31) — posicionamiento en el plano del resumen del contenido de entrenamiento: **el primer plano de 31 donde el deber está EN EJECUCIÓN con resultados públicos — y donde el hueco más llamativo NO es vendible como cumplimiento**

**Lo que hace único a este plano frente a los 30 anteriores:** hay **deber vigente en dos regiones**, **ejecución real** (poderes de la Comisión desde 2026-08-02; Fiscal General de California desde 2026-01-01), **39 artefactos públicos auditados** y **una métrica de calidad con revisión por pares**. No hay que estimar nada: el mercado ya entregó y ya fue calificado con **C / C− a D**.

**La posición, en cuatro frases que se pueden decir en una reunión:**

1. **La parte caliente ya está regalada y es permisiva.** **57.969★** de catálogo y linaje Apache-2.0 (OpenMetadata, DataHub, Unity Catalog, Atlas, `huggingface/datasets`, Croissant) guardan exactamente los hechos que la plantilla pide. **Lo que falta es el MAPEO, no el motor.**
2. **El tier que conoce el deber suma 9★ y un solo repo cubre las dos jurisdicciones** (`corpuscard`, MIT, 0★). **Entrar aquí cuesta semanas, no trimestres** — y lo que se entrega es un **anexo de seis campos** sobre un manifiesto que ya existe.
3. 🔴 **El hueco más espectacular NO es vendible como cumplimiento.** «Dominios rastreados: 0 de 39» es una **sugerencia** de la plantilla, no un campo vinculante: mi propio comprobador lo da **`CONFORME`**. **Se vende a LEGAL como reducción de riesgo frente a titulares de derechos, no a cumplimiento como subsanación.** Decirlo al revés cuesta la cuenta en la primera revisión jurídica.
4. **El referente de calidad es citable y no es nuestro cliente típico:** el resumen de **Apertus (Swiss AI Initiative)** es el único que la auditoría califica de modelo. **Se copia y se cita; no se inventa.**

**Riesgo asimétrico por región, explícito:** en **EMEA** el riesgo **no** es que el deber desaparezca (sobrevivió al AI Omnibus); en **North America** el riesgo es **judicial** (`xAI v. Bonta`, EO 14365) **pero el deber no está suspendido**; en **APAC** el riesgo es que el deber **no llegue** y el trabajo se justifique sólo por exportación; en **LATAM** no hay deber y **todo el argumento es acceso a mercado**.

⚠️ **Y el límite de lo que podemos firmar, antes de la propuesta y no después:** el **`AIAccountabilityLab/gpai-training-transparency`** —la rúbrica de calidad, la pieza más valiosa del plano— **no tiene fichero de licencia** (404 en `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`) **y su propio README deja el procedimiento de puntuación como `TODO`**. ⇒ **Es ejecutable internamente y citable como fuente; NO es empaquetable como producto hasta resolverlo.** Se dice antes.

## Market size — addendum del pase 24 (2026-12-05): **el plano con el mejor dato de ADOPCIÓN y el peor dato de GASTO EN CUMPLIMIENTO**

**Mercado de reclutamiento con IA, año base 2026, cinco estimaciones:**

| Fuente | 2026 (USD) |
|---|---|
| Mordor Intelligence | **640,99 M** (a 920,91 M en 2031, CAGR 7,52 %) |
| Market Research Future | **685,85 M** (a 1.377,10 M en 2035) |
| Research Nester | **752,09 M** (CAGR >7 % a 2035) |
| Global Growth Insights | **757,43 M** (CAGR 5,19 %) |
| Trendx Insights (atípico) | **1.060,80 M** (a 5.959,40 M en 2034, CAGR 23,80 %) |

**Dispersión 1,65x en el mismo año base** — **mucho más estrecha que la del pase 23** (4,09x en
garantía de edad) y que la de travel 40 (8x). **El rango defendible es 640-760 M USD**; el quinto
valor es un atípico y se nombra como tal. **Los pronósticos a 2034-2035 van de ~1,2 a ~5,9 mil
millones: ésa es la parte menos fiable y no se cita en una propuesta.**

★ **Y el dato DEFINICIONAL que hay que dar siempre junto al número, porque sin él el número engaña:
el mercado de «IA en RR. HH.» se cita en ~6,25 mil millones USD para 2026 (CAGR 24,8 % a 2030), y
otra fuente da 8,16 mil millones en 2025 hacia 30,77 mil millones en 2034. Es ~10x el de
«reclutamiento con IA».** **La diferencia no es crecimiento: es qué se cuenta.** **NUNCA CITAR UNA
CIFRA DE ESTE PLANO SIN DECIR QUÉ MIDE** — misma regla que travel 40 fijó para turismo médico.

**La unidad contable, y es la mejor del pase porque es una encuesta con base declarada:**
**51 % de las organizaciones usan IA para apoyar su reclutamiento, contra 26 % en 2024** (SHRM 2025
Talent Trends Survey). ★ **Duplicación en un año.** Y **North America concentra el 38,6 %** del
mercado de reclutamiento con IA. **Eso sitúa el plano: la mitad de las organizaciones ya usa la
herramienta que tres jurisdicciones acaban de volver auditable.**

🔴 **REFUSADO, Y ES LA SEXTA PLANO CONSECUTIVA DE LA FLOTA QUE REHÚSA UNA CIFRA DE CUMPLIMIENTO: no
existe ninguna cifra, global ni regional, de GASTO en auditoría de sesgo, en cumplimiento de la
Local Law 144 ni en transposición de la Directiva 2024/2831.** Lo medible es **el mercado de la
herramienta regulada**, no el costo de regularla. **Son dos números distintos y se citan separados.**
**Lo más cercano a un dato de cumplimiento que encontré no es monetario: es 17 contra 1** — los
incumplimientos que halló el Contralor del Estado de Nueva York contra el único que halló el
regulador sobre las mismas 32 empresas.

### Gap register — pase 24

| # | Hueco | Gravedad | Qué lo cerraría |
|---|---|---|---|
| 1 | **CERO fuentes primarias. 17.º pase consecutivo de la flota.** Cinco dominios probados, cinco en `000`: `eur-lex.europa.eu`, `www.eu.dk` (nota de Eurofound, sep-2026), `www.mintrab.gob.cl`, `natlex.ilo.org`, `www.camara.gov.co`. **`www.eu.dk` falló también por WebFetch (`ENOTFOUND`): es el dominio, no `curl`** | 🔴 **Alta** | Habilitar esos dominios en la red de la sesión. **Toda fecha, artículo y cifra regulatoria de este pase es secundaria con fuente nombrada** |
| 2 | **No cloné `tobiascanavesi/aedt-audit`**, la fila más importante de la capa del deber. Su contenido está afirmado desde su descripción y su licencia, **no desde sus ficheros** | 🔴 **Alta** | Un clon. Es el agujero más concreto y más barato de cerrar del pase |
| 3 | **No ejecuté ninguna biblioteca.** No afirmo que ninguna calcule bien un *impact ratio* | ⚠️ Media | La prueba de factibilidad de la Receta 29: `fairlearn` vs. `audit-ai` sobre un conjunto sintético con respuesta conocida |
| 4 | **Ninguna consulta en chino, japonés, coreano ni árabe.** Pesa más acá porque **China tiene un registro administrativo de algoritmos**, es decir un acto enumerable | 🔴 **Alta** | Censo en chino del registro de algoritmos. Mismo hueco que healthcare 22 y travel 40 |
| 5 | **Vigencia de la Ley 21.431 de Chile: dos fuentes, dos fechas** («enero de 2026» vs. 2022-09-01) | ⚠️ Media | El texto oficial. **No cotizar LATAM sin aclararlo** |
| 6 | **Estado real de transposición de los 27 al 2026-12-05.** El plazo venció anteayer y mis trackers son de despachos, con España y Alemania contradichas entre fuentes | 🔴 **Alta** | La nota de Eurofound (hueco 1) y los boletines nacionales |
| 7 | **Que el empleo sea «alto impacto» bajo el AI Basic Act coreano es plausible y ninguna fuente lo dice** | ⚠️ Media | El texto de la Ley 20676 |
| 8 | **Que las 5 plataformas verticales no tengan campo de auditoría ni «categoría protegida»** lo establecí por censo de vocabulario, **no abriendo los 5 esquemas** | ⚠️ Media | Abrir el esquema del ATS del cliente. Media jornada |
| 9 | **`odoo/odoo` es la única fila del tier vertical cuya licencia NO re-leí por bytes** en este pase (`NOASSERTION` en la API; LGPL-3.0 para el núcleo según su documentación) | ⚠️ Media | La sonda de bytes, módulo por módulo |
| 10 | **La Ley 2466 de Colombia excluye el transporte de pasajeros por aplicación**, y el proyecto 430-2026 que lo cubriría no se pudo leer | ⚠️ Media | El texto del proyecto (hueco 1) |
| 11 | **Heredado y NO tocado:** el ítem CKP (Bélgica) / FICP (Francia) de retail 26 sigue sin buscar. **No es de este plano; lo paso intacto en vez de hacerlo a medias** | Baja | Un pase de retail |

## Market size — addendum del pase 25 (2026-12-05): **el plano donde el mercado del DETECTOR está cuantificado cinco veces y el del MARCADO no existe como categoría**

**Mercado de detección de deepfakes y de contenido IA, año base 2026, seis estimaciones de cinco casas:**

| Fuente | 2026 (USD) | Horizonte |
|---|---|---|
| Meticulous Research / ResearchAndMarkets | **0,99 B** | 9,44 B en 2036 |
| SNS Insider | **5,10 B** | 63,8 B en 2035 |
| NextMSC | **1.189,2 M** | 12.140,7 M en 2035 |
| TrendX Insights | **770 M** | 2,00 B en 2034 |
| DataNext Research (detección de contenido IA, alcance más ancho) | **2,5 B** | 21 B en 2036, CAGR 23,7 % |
| Coherent Market Insights (software de detección) | **2,20 B** | 8,56 B en 2033 |

🔴 **DISPERSIÓN DE 6,6x EN EL MISMO AÑO BASE (770 M a 5,10 B), Y LA CAUSA ESTÁ DECLARADA POR LAS PROPIAS
FUENTES: cada casa define un alcance distinto.** **No se cita una sola cifra de este plano sin decir de
quién es y qué mide.** El dato que sí es común a varias: **la verificación de procedencia y de marca de
agua es el segmento de mayor CAGR**, y las casas **atribuyen el crecimiento a las reglas de etiquetado
de China y la UE** — es decir, **el mercado que estas cifras miden es el que crea este plano.**

🔴 **REFUSADO, Y ES LA SÉPTIMA VEZ CONSECUTIVA QUE ESTA FLOTA REHÚSA UNA CIFRA DE CUMPLIMIENTO: no
existe ninguna cifra, global ni regional, de GASTO en cumplir el Art. 50, el SB 942 ni GB 45438-2025.**
Lo medible es **el mercado del DETECTOR** —que es el lado del lector— **no el costo de MARCAR**, que es
el lado del obligado. **Son dos números distintos y el segundo no está publicado por nadie.**
**Es la misma asimetría que el pase 17 encontró en el aviso: se cuantifica a quien consume, no a quien
debe emitir.**

**El dato de adopción del estándar, que es lo más cercano a un indicador de tracción:**
**54 productos de 31 empresas** habían pasado el **Programa de Conformidad de C2PA** al **2026-05-14**
(el programa abrió el 2025-06-04). Cámaras de **Sony, Nikon, Canon, Leica, Fujifilm y Panasonic** tienen
modelos capaces de C2PA; **la M11-P de Leica lo trae activado por defecto** y el resto suele requerir
firmware o activación manual. ⚠️ **Y la advertencia que vale más que la lista: «capaz de C2PA» NO es
«certificado», y una fuente afirma que al agosto de 2026 ninguna cámara Fujifilm firmaba en la captura.**

🔴 **EL FALLO DE LA CADENA DE CONFIANZA, Y ES EL RIESGO DE ARQUITECTURA MÁS SERIO DEL PLANO:** la firma
de Nikon **se suspendió en septiembre de 2025 tras una vulnerabilidad**, y según una fuente **no se
había restablecido a principios de 2026**; otra afirma que **los certificados emitidos fueron
REVOCADOS**. ⇒ **Un manifiesto C2PA válido puede dejar de validar porque REVOCARON el certificado del
firmante, sin que nada cambie en el fichero.** **Eso es un requisito de diseño —hay que guardar la
evidencia de validación en el momento de la publicación, no revalidar contra el mundo— y no está en
ninguna de las 43 piezas vivas medidas en este pase.**

⚠️ **ESTADO ISO EN CONFLICTO Y NO RESUELTO:** una fuente dice que C2PA v2 está **en vía rápida ISO como
ISO/DIS 22144** (borrador); otra lo da por **ya ratificado como ISO/IEC 22144**. La circulación del
ISO/DIS se fecha el 2024-10-28. **`iso.org` no resuelve desde esta sesión. No se afirma que exista una
norma ISO publicada.** Importa porque *«es norma ISO»* es exactamente la frase con la que se gana o se
pierde una licitación pública.

### Gap register — pase 25

| # | Hueco | Gravedad | Qué lo cerraría |
|---|---|---|---|
| 1 | **CERO fuentes primarias. 18.º pase consecutivo de la flota.** Cuatro dominios probados, **los cuatro en `000`**: `eur-lex.europa.eu`, `digital-strategy.ec.europa.eu`, `spec.c2pa.org`, `www.iso.org`. **`digital-strategy.ec.europa.eu` falló también por WebFetch (`ENOTFOUND`): es el dominio, no `curl`** | 🔴 **Alta** | Habilitar esos dominios en la red de la sesión. **Toda fecha, artículo y cifra regulatoria de este pase es secundaria y con fuente nombrada** |
| 2 | **Los resultados de IMAGEN de `wp-image-c2pa-measurements` no se leyeron.** Están en una carpeta `results/` y un artículo enlazado. **Lo que se cita aquí es la tabla de TEXTO, que sí está en el README** | 🔴 **Alta** | Clonar ese repo. Es el hueco más barato y más valioso del pase |
| 3 | **La fecha del 2026-12-02 (fin de la prórroga de marcado) es de FUENTE ÚNICA** y es la afirmación más accionable del pase | 🔴 **Alta** | El texto del Reg. (UE) 2026/1744 y el art. 111(4) del AI Act (hueco 1) |
| 4 | 🔴 **No cloné NINGÚN repo, y este pase demostró lo que eso cuesta:** las 43 filas vivas se afirman desde descripción, metadatos de búsqueda y **bytes de licencia**, **no desde sus ficheros**. **Un repo (`guoy0701/health-content-flow`) resultó estar VACÍO y su descripción era todo su contenido** — se cazó con `ls-remote`, no leyendo código | 🔴 **Alta** | Clonar `c2pa-check`, `c2patxt` y `savantcat-ai-compliance-mcp` — las tres que sostienen recetas. **Y correr `ls-remote` sobre toda fila antes de escribirla** |
| 5 | **No ejecuté nada.** No afirmo que ninguna pieza firme ni valide correctamente | ⚠️ Media | Prueba de la Receta 33: firmar con `c2patool`, publicar en un WordPress de prueba, verificar con `c2pa-check` |
| 6 | **Japonés, coreano y árabe NO se consultaron.** El chino **sí** y cambió el resultado del pase (Tendencia 91), lo que **sube** la gravedad de los que faltan | 🔴 **Alta** | `生成AI 表示` y `생성형 AI 표시`, con control negativo |
| 7 | **México: nada encontrado sobre etiquetado.** Dos búsquedas | ⚠️ Media | Fuentes del Senado y de la Cámara de Diputados |
| 8 | **Colombia: al PL 025/2026 no se le pudo atribuir un artículo de etiquetado** | ⚠️ Media | El texto del proyecto (hueco 1) |
| 9 | **Canadá no medido** en este plano, igual que en el pase 24 | ⚠️ Media | Una búsqueda dedicada; **es deuda de dos pases** |
| 10 | **El estado ISO de C2PA está en conflicto** (ISO/DIS 22144 borrador vs. ISO/IEC 22144 ratificado) | ⚠️ Media | El catálogo de ISO. **No licitar con «es norma ISO» hasta entonces** |
| 11 | **El SB 1000 californiano y el umbral del millón de usuarios: fuentes contradictorias**, y decide el ámbito | 🔴 **Alta** | El texto promulgado |
| 12 | **El estado del PL 2338 brasileño: tres fuentes, tres estados distintos** | ⚠️ Media | La página del proyecto en la Câmara |
| 13 | **`c2pa-design/c2pa-check` tiene un `LICENSE-APACHE` de 9.723 B**, ~1,6 KB por debajo de cualquier Apache-2.0 íntegra medida. Puede estar truncado | Baja | Diff contra el texto canónico de Apache-2.0 |
| 14 | **No se buscó plataforma por plataforma** en el tier vertical: Drupal, Ghost, Joomla, Strapi, Directus, PeerTube, Mastodon y Pixelfed **no se consultaron individualmente** | ⚠️ Media | Ocho consultas `repo:`/tema. Media jornada |
| 15 | **Heredado y NO tocado:** el informe de la Linux Foundation / FINOS 2026 sobre IA y open source en servicios financieros sigue **sin leer, octavo pase consecutivo**. **No es de este plano; lo paso intacto en vez de hacerlo a medias** | Baja | Que alguien lo lea |

## Market size — addendum del pase 26 (2026-12-06): **el plano donde el mercado adyacente está contado seis veces, el propio NO EXISTE como categoría, y los números que sirven son los de ENFORCEMENT**

**Lo que se puede citar con fuente nombrada (mercado adyacente — *consent management*), y es una
dispersión de 2,3x:** Grand View ≈ **1,2 mil millones USD** en 2026 (→2,8 en 2033); Mordor ≈ **1,07**
(CAGR 17,05% →2,34 en 2031); Straits **1,11** (→3,76 en 2034); 360iResearch ≈ **1,13** (CAGR 24,84%);
6Wresearch **1,32** (→2,41 en 2032); Business Research Insights ≈ **2,43** (→6,08 en 2035). Persistence
sitúa el software en >65% del total (≈**805 millones** en 2026).

⇒ **Usar la DIRECCIÓN, nunca el punto** — tercera vez que esta KB registra una dispersión así entre
casas. **Y lo que NO existe: gasto en cumplimiento de patrón oscuro. Ninguna de las seis casas lo
segmenta. 12.ª confirmación consecutiva de la regla de la flota.**

⚠️ **Dos cifras de comportamiento, de editor de BAJA autoridad y marcadas como tales (no licitar con
ellas): 44,5% de los sitios usan un CMP; 53% fallan la comprobación de retirada del consentimiento.**
La segunda, si se confirmara, **es el mejor argumento de venta del plano** — porque el deber no es
obtener el consentimiento, es poder retirarlo.

**Los números SÓLIDOS son regulatorios, de enforcement o de medición, y todos de fuente nombrada:**
**997** avisos de la CCPA india · **14,4 millones de INR** devueltos · **5 lakh** (PhysicsWallah) y
**1 lakh** (McAfee) en junio de 2026 · **15** plataformas mayores avisadas · **94% de 354 plataformas
en 45 sectores** con al menos un patrón oscuro · **40.000** estudiantes y **150** universidades en el
hackathon estatal, premios de **10 lakh** · **13** categorías indias + **6** coreanas = **19 vigentes**
· **10** en la lista negra propuesta del DFA (Anexo I, Parte III, 53-62) · **6%** del volumen de
negocios mundial como techo de multa · **€3 M** de techo citado por `crit` para la EAA.

★★ **Y los cuatro ratios de primera mano que valen más que todo lo anterior, porque los medí yo:**
**construir : mapear-al-deber = 5.798★ : 0★** · **India : Corea en citas de su propio enum = 34 : 0
ficheros** · **corpus concentrado en una sola de las 13 categorías = 64% de 1.818 filas** ·
**detección sin licencia = 11 de 12 repos.**

### Gap register — pase 26

| # | Hueco | Gravedad | Qué lo cerraría |
|---|---|---|---|
| 1 | 🔴 **CERO FUENTES PRIMARIAS. 19.º pase consecutivo de la flota.** No se intentó leer `eur-lex.europa.eu`, `ec.europa.eu`, `ftc.gov`, `federalregister.gov`, `consumeraffairs.nic.in` ni `ftc.go.kr`: **el defecto de red está documentado en 19 pases y gasté el presupuesto en trabajo de primera mano sobre repos, que sí funciona.** ⇒ **TODA fecha, artículo y cifra regulatoria de este pase es SECUNDARIA CON FUENTE NOMBRADA** | 🔴 **Alta** | Habilitar esos dominios. **Afecta a: COM(2026) 1100 y su Anexo I Parte III, el 91 FR 6507, la fecha 2025-07-08 del Octavo Circuito, las Amendment Rules del 2026-09-09, las 13 categorías verbatim, el art. 13(6) coreano y todas las multas** |
| 2 | ★★★ **Las 13 categorías de la CCPA no se leyeron en su texto oficial.** Se reconstruyeron desde el enum en código de `patternguard` y desde fuentes secundarias. **Es la lista sobre la que se apoyan las Recetas 38 y 41** | 🔴 **Alta** | El PDF de las Guidelines 2023 en `consumeraffairs.nic.in`. **Es el hueco más barato y más valioso del pase** |
| 3 | 🔴 **El corpus de Mathur NO se descargó.** Los recuentos de filas (1.818 total, 393 countdown, 632 low-stock, 7 sneak-into-basket…) se leen del crucigrama de `patternguard`, **que los tomó del CSV**. Es segunda mano sobre un fichero que sí existe | 🔴 **Alta** | `git clone aruneshmathur/dark-patterns` y `datasets_summary.py`. **Decide la tendencia 95, que es el hallazgo más accionable del pase** |
| 4 | **arXiv 2502.13499 («Deception at Scale», patrones engañosos en 1K componentes generados por LLM) leído SOLO por título y resumen de búsqueda** — y es la base de la regla 3 de la Receta 41 y del posicionamiento | 🔴 **Alta** | Leer el PDF. **Es el papel más relevante del pase para AI Studios** |
| 5 | **Corea: conflicto de fuentes sobre la reforma de 2026** (promulgada 2026-01-20 / vigente 2027-01-21 **contra** decreto vigente 2026-07-21). Registrado como conflicto, **no promediado** | ⚠️ Media | El anuncio oficial de la KFTC |
| 6 | **No ejecuté NADA.** No afirmo que ninguna de las 14 piezas del substrato funcione, ni que `why-darkpattern` clasifique con la precisión que publica | ⚠️ Media | Prueba de la Receta 39: banner con `c15t`, auditoría con `CookieBlock`, control adversario con `Consent-O-Matic` |
| 7 | **`aruneshmathur/dark-patterns` tiene un `LICENSE` de 94.216 B**, ~2,7x el texto canónico de GPL-3.0. **Anomalía declarada, no diagnosticada** | Baja | `diff` contra el texto canónico de GPL-3.0 |
| 8 | **Canadá no medido**, tercer pase consecutivo (24, 25, 26) | ⚠️ Media | Una búsqueda dedicada. **Es deuda de TRES pases: tomarla o retirarla formalmente** |
| 9 | **LATAM: Colombia, Argentina y México no medidos** en patrón oscuro específico (solo en IA general). **Brasil: ausencia de hallazgo en dos búsquedas, NO ausencia probada de norma** | ⚠️ Media | Búsquedas en `gov.br`, Procon y la Cámara |
| 10 | **Japón, China, Singapur, Australia e Indonesia no medidos** como régimen. El japonés y el chino se consultaron en GitHub (10 y 6 repos) pero **ningún repo se atribuyó a una norma nacional** | ⚠️ Media | `景品表示法 ダークパターン` y las guías de la ACCC |
| 11 | ⚠️ **La resolución de Ámsterdam sobre el *feed* de Meta (octubre 2025) es de fuente única secundaria** y, si es cierta, es la primera aplicación judicial del art. 25 a un algoritmo | ⚠️ Media | El expediente del tribunal |
| 12 | **No verificado: la multa de 632.500 USD a Honda.** Fuente única. **No se usa en ninguna receta** | Baja | Registro de la FTC o del fiscal estatal |
| 13 | **El tier vertical no se recorrió plataforma por plataforma en drupal.org**, donde vive el módulo real de Drupal. GitHub solo devuelve espejos de 0★ | ⚠️ Media | Consultar `drupal.org/project` directamente |
| 14 | **Portugués y alemán no consultados en GitHub para este plano** (sí japonés, coreano, chino y árabe, con controles negativos) | Baja | Dos consultas |
| 15 | **HEREDADO Y NO TOCADO:** el informe de la Linux Foundation / FINOS 2026 sobre IA y open source en servicios financieros sigue **sin leer, NOVENO pase consecutivo de esta KB** (décimo contando travel). **No es de este plano; lo paso intacto en vez de hacerlo a medias.** ⚠️ **travel 43 ordenó LEERLO O RETIRARLO FORMALMENTE. No me corresponde retirar deuda de otra industria, así que la paso con la orden adjunta** | Baja | Que alguien lo lea **o lo retire con una línea** |

## Market size — addendum del pase 27 (2026-12-06): **el primer plano sin NI SIQUIERA una categoría de informe, y los únicos números sólidos son el peaje y el recuento de contrapartes**

**No se encontró ninguna cifra de gasto en software de interoperabilidad de mensajería. 13.ª
confirmación consecutiva de la falta de dimensionamiento específico** — ⚠️ **y es un grado PEOR que
travel 43: allí existía al menos un informe TITULADO con el nombre de la categoría («Aquatic Facility
Compliance Software Market»). Aquí no existe ni el título. La categoría no existe para el mercado de
informes.** 🔴 **Registrar la diferencia: «no hay dato» y «no hay categoría» son dos estados
distintos, y éste es el segundo.**

**Los números sólidos del plano, todos de fuente nombrada y ninguno de primera mano:**

| Número | Qué es | Grado de fuente |
|---|---|---|
| **200 M EUR** | Multa a Meta recogida en su informe DMA de 2026 | Secundaria, prensa especializada |
| **3 meses** | Plazo para atender una solicitud razonable de interoperabilidad (art. 7) | Secundaria (portal de la Comisión citado) |
| **3 etapas** | 1:1 → grupos → voz/vídeo | Secundaria |
| **2026-12-04** | Fecha de apertura de los grupos de terceros | Secundaria, anuncio de Meta citado |
| **20** | Tope de participantes en un grupo mixto | Secundaria |
| **2** anunciados / **1** vivo | Socios de interoperabilidad de WhatsApp | Secundaria |
| **2025-12-18** | Entrada en vigor de la MSCA japonesa | Secundaria |
| **2026-08-21** | Inicio del examen de la JFTC sobre uso indebido de información de solicitantes | Secundaria |

**Y los números de PRIMERA MANO, que en este plano valen más que cualquier cifra de mercado:**

| Cociente | Valor | Qué prueba |
|---|---|---|
| `whatsapp bridge` : `DMA Article 7 compliance` | **1403 : 0** | El canal legal no recluta código |
| Estrellas: ingeniería inversa : estándar del deber | **8025★ : 1★** | El suministro está en el canal no autorizado |
| Servidor permisivo ARCHIVADO : copyleft VIVO | **17694★ : 5852★** | La trampa de relicenciamiento |
| En `runneglobal/interop`: `RFC 9420` : `DMA` | **22 : 0** | El implementador no mira el deber |
| Implementaciones independientes de MLS | **3** (`openmls`, `mls-rs`, `mlspp`) | El estándar criptográfico SÍ es real |
| RFCs publicados de MIMI | **0** | El estándar de interoperación NO lo es |

⇒ **Para un presupuesto: este plano no se dimensiona por gasto de mercado. Se dimensiona por el coste
del NDA, por el riesgo de revelación al solicitar, y por el número de contrapartes vivas — que hoy,
trece meses después de la primera etapa, es UNO.**

### Gap register — pase 27

| # | Hueco | Por qué importa |
|---|---|---|
| 1 | ★★★ **El texto primario del art. 7 del DMA, la Opinión BEREC BoR (25) 21 y el anuncio de Meta del 2026-12-04 — NINGUNO LEÍDO.** Tres dominios no resuelven en este entorno (`digital-markets-act.ec.europa.eu`, `about.fb.com`, `www.berec.europa.eu`) | **TODO hecho regulatorio del pase es un resultado de búsqueda con fuente nombrada.** El NDA —el hallazgo central— depende de esta lectura. **PRIMERA TAREA DEL PASE SIGUIENTE** |
| 2 | ★★★ **¿El RCS multiplataforma Apple↔Google va cifrado con MLS o no?** Dos fuentes se contradicen y no se promedió | Decide si la inversión regional del pase 110 es real. Resolver en GSMA y Apple |
| 3 | ★★★ **El número del proyecto de ley brasileño aprobado** (PL 2768/2022 vs PL 4675/2025 vs sin número) | Es el expediente que un cliente brasileño va a citar. Verificar en Cámara y Senado |
| 4 | ★★ **Cuántos usuarios europeos activaron los chats de terceros.** Nadie publica el número | Decide si el art. 7 abrió un mercado o produjo un cumplimiento formal |
| 5 | ★★ **Corea del Sur, China, India, Singapur y Australia en cuanto a interoperabilidad de MENSAJERÍA** (las consultas devolvieron regulación de IA) | China tiene el precedente de órdenes de interconexión entre plataformas: es el caso más caro de no haber medido |
| 6 | ★★ **Canadá — CUARTO pase consecutivo sin medir** (24, 25, 26, 27) | Deja North America descrita sólo por EE. UU. |
| 7 | ★ **México, Argentina, Colombia y Chile** en este plano | LATAM queda descrita por Brasil solo |
| 8 | ★ **Licencias no verificadas por bytes:** `awslabs/mls-rs` (sin fichero en `LICENSE` ni `LICENSE-APACHE`) y `esl/MongooseIM` (`COPYING` da HTTP 200, no descargado) | Dos piezas de 265★ y 1.760★ propuestas o listadas con licencia de metadata, no leída |
| 9 | ★ **No se ejecutó NINGUNA de las piezas.** Todo es lectura de árbol, metadata y bytes | No se afirma que ninguna funcione |

## Market size — addendum del pase 28 (2026-12-06): **el plano donde los únicos números sólidos son la MULTA POR SOLICITUD y el RELOJ, y donde el activo está cerrado por LICENCIA en vez de por precio**

⚠️ **SIN DIMENSIONAMIENTO ESPECÍFICO — 14.ª CONFIRMACIÓN CONSECUTIVA.** No hay cifra de gasto para «software de cumplimiento del deber de supresión del corredor de datos», y **tampoco hay categoría de informe que lo nombre** — a diferencia de travel-43, donde al menos existía un informe titulado. Lo que hay es **ejecución y reloj**:

| Magnitud | Valor | Grado de fuente |
|---|---|---|
| Multa por solicitud no procesada | **200 USD por solicitud y por día**, registrado o no | Resultado de búsqueda, fuente secundaria |
| Cadencia de acceso a DROP | **cada 45 días** | Resultado de búsqueda, fuente secundaria |
| Plazo de procesamiento | **45 días** (y una fuente anuncia **30 días en 2027**) | Resultado de búsqueda, fuente secundaria |
| Tasa anual de registro anunciada para 2027 | **9.500 USD** | Resultado de búsqueda, **una sola fuente** |
| Auditoría independiente obligatoria | **cada 3 años, desde 2028** | Resultado de búsqueda, **una sola fuente** |
| Estados con registro obligatorio | **4** (California, Vermont, Texas, Oregon) + Connecticut 2027, Nueva Jersey con registro inoperativo hasta marzo 2027 | Varias fuentes concordantes |
| Topes estatales | Vermont **50 USD/día, tope 10.000/año**; Texas **≥100 USD/día, tope 10.000/12 meses**; Oregon **hasta 500 USD/infracción, tope 10.000/año** | Varias fuentes, **Vermont en conflicto** (otra dice «hasta 10.000 por infracción») |
| Acción del EDPB sobre el art. 17 | **764 responsables**, **9 investigaciones formales**, **23 indagaciones**, informe de **febrero de 2026** | Resumen de despacho sobre informe del EDPB |
| Estudio de mercado del EDPB sobre corredores | fechado **2026-03-04** | ⚠️ **existencia confirmada, CONTENIDO NO RECUPERADO** |
| Daniel's Law (Nueva Jersey) | **+19.000 personas protegidas** cedidas en un caso; **111 casos** en petición de consolidación | Fuentes judiciales secundarias |
| Sanción LGPD | **2 % de ingresos**, tope **50 M BRL por infracción** | Fuente secundaria, consistente con el estatuto |

🔴 **Y las tres RATIOS de primera mano, que valen más que cualquiera de esas cifras porque las medí yo:**
1. **Tier de consumo contra tier del obligado: 7.048★ / 4.752★ / 912★ contra 0★.**
2. **Estrellas contra fundamento legal: 4.752★ → estatuto en 0 ficheros; 0★ → estatuto en 4 de 13.**
3. **Cobertura geográfica de las listas abiertas: `.com` 839 contra `.uk` 24, `.de` 13 y CERO en `.jp`/`.kr`/`.br`/`.mx`/`.cl`** (1.160 hosts únicos).

### Gap register — pase 28

| # | Hueco | Por qué importa y qué lo cerraría |
|---|---|---|
| 1 | ★★★ **El texto primario de la spec DROP v1.3.0 no se leyó.** `privacy.ca.gov` está **fuera de los dominios de red permitidos a esta sesión** (`curl` → 403 del proxy; WebFetch → `ENOTFOUND`). Un intento por vía, sin reintento | **Todo lo que esta KB afirma sobre la spec —v1.3.0, su fecha, los 49 vectores y el defecto de 45 caracteres— está leído DESDE LA IMPLEMENTACIÓN.** Primera mano sobre el código, **segunda mano sobre el regulador**. Cerrarlo: habilitar `privacy.ca.gov` en la red de la sesión |
| 2 | ★★★ **No se ejecutaron los 49 vectores.** La ejecución de código de terceros fue **denegada** en esta sesión | Conté los 49 **estáticamente** y la aritmética cierra (21+20+8). **Que PASEN sigue sin verificar** y así se escribió en los tres ficheros donde aparece |
| 3 | ★★★ **La fecha operativa de DROP está en CONFLICTO y no se promedió** | 2026-08-01 (procesar vía DROP) · 2026-10-29 (primer ciclo completo exigido) · 2026-01-01 (envío de consumidores). **Es el parámetro que decide si un corredor está ya en incumplimiento. No citar una sola fecha desde esta KB** |
| 4 | ★★ **El estudio de mercado del EDPB sobre corredores (2026-03-04) no se recuperó** | Es la única pieza de un **regulador** que mira este plano como mercado. Sería la base de la propuesta EMEA |
| 5 | ★★ **La licencia de `markramm/data-broker-registry` tiene un conflicto de TRES vías** (API `NOASSERTION` / fichero `MIT` / descripción `CC BY-NC-SA 4.0`) | NC contra MIT **decide si se puede usar comercialmente**. Registrado como conflicto, **sin resolver**: no citar su licencia desde esta KB |
| 6 | ★★ **La *issue* #33 de `f-ck_data_brokers` (28 entradas APAC) no se verificó de primera mano** | `gh api repos/{owner}/{repo}` está **fuera del alcance de esta sesión** (permiso, no 404). Es el único indicio de cobertura APAC del plano |
| 7 | ★★ **El techo sancionador de la PIPA coreana está en conflicto** (3 % de ingresos vinculados contra 10 % de ingresos globales) | Decide el coste de un proyecto coreano. **No se promedió** |
| 8 | ★ **Regiones y países no medidos:** Canadá (**deuda de 5 pases**), India, Singapur, Australia, Taiwán, Hong Kong, Nueva Zelanda, Chile, Colombia, México, Argentina | Hueco de **cobertura**, no ausencia de deber. Chile y Colombia **no devolvieron nada** sobre corredores: es resultado vacío, no ausencia probada |
| 9 | ★ **Tasa de respuesta real de los corredores europeos a una solicitud del art. 17** | Nadie publica el número. **Es el que decide si EMEA es un mercado o un cumplimiento formal** |
| 10 | ★ **La decisión brasileña subyacente** al corredor hallado sin base legal (3T 2026) no se localizó | Sería la primera prueba de ejecución del plano en LATAM |

## Market size — addendum del pase 29 (2026-12-07): **el primer plano de 29 donde el dato que vale no es un tamaño de mercado sino una PROHIBICIÓN LEGAL — y donde los números sólidos son todos de primera mano**

**No hay categoría de informe para «cumplimiento de la cadena de actores del CRA».** Es la **15.ª confirmación consecutiva** de que estos planos regulatorios no tienen dimensionamiento propio: hay informes de SBOM, de gestión de vulnerabilidades y de GRC, pero **ninguno mide el trabajo de decidir quién es el obligado.** Se dice en vez de inventarlo.

**Las cifras secundarias disponibles, con su grado:**

| Dato | Valor | Grado de fuente |
|---|---|---|
| Techo sancionador del CRA (otras obligaciones, incl. importador/distribuidor y marcado CE) | **10 M EUR o 2 % del volumen de negocio mundial** | ⚠️ Secundario, resumen de despacho. **Otra fuente del mismo plano cita 15 M / 2,5 % para el núcleo de obligaciones: CONFLICTO, no promediado** |
| Notificación del fabricante (art. 14) en vigor desde | **2026-09-11** | ⚠️ Secundario. **No verificado contra el Diario Oficial** (`eur-lex` HTTP 000) |
| Importador, distribuidor y steward obligados desde | **2027-12-11** | ⚠️ Secundario, y una fuente lo atribuye al art. 71(2) **sin que se pudiera confirmar en la página de la Comisión** |
| Gasto en IA en EMEA, 2026 | **319.000 M USD**, +19,2 % interanual | ⚠️ Secundario (IDC) — **es el mercado ADYACENTE, no el del plano** |
| Grandes organizaciones europeas sin escalar IA transformadora | **56 %** | ⚠️ Secundario (Accenture vía WEF) |
| Sanciones CCSPA Canadá | **hasta 15 M CAD** (organización) / **1 M CAD** (individuo) | ⚠️ Secundario, **no confirmado contra el estatuto** |
| Startups LATAM no-IA que ya usan IA generativa | **85 %** | ⚠️ Secundario (BID, mayo 2026) |

🔴 **Y LOS DATOS DE PRIMERA MANO, QUE VALEN MÁS QUE TODA LA TABLA DE ARRIBA PORQUE LOS MEDÍ YO EN ESTE PASE:**

1. **La asimetría de tracción del plano: la doctrina gana al código 179★ contra 39★.** El artefacto más adoptado del plano del actor es un **FAQ** (`orcwg/cra-hub`, 179★, **55 forks**); la herramienta más estrellada (`zealience`, 39★) **no tiene licencia**. **En el plano del artefacto (SBOM/VEX) era al revés.**
2. **Monocultivo institucional: 5 de 8 fundamentos son del MISMO grupo de trabajo** (`orcwg/*`, Eclipse Foundation). El plano del artefacto era un mercado de repos independientes.
3. **Los motores son permisivos y el registro no: 4 de 4 escáneres son Apache-2.0** (Dependency-Track 4.584★, ScanCode 2.694★, ORT 2.129★, GUAC 1.586★, **los cuatro empujados esta semana**) frente a SW360 **EPL-2.0**, FOSSology **GPL-2.0** y Cyberismo **AGPL + rider de marca**. **Inverso al pase 28, donde el runner era MIT y el activo de datos no comercial.**
4. **`NOASSERTION` 6 veces, 5 significados, 0 veces «sin licencia»** — y **2 de los 5 eran restricciones** (SSPL, CC-BY-NC).
5. **Densidad del plano, por consulta: `cra steward` 6 · `cra conformity assessment` 6 · `cra importer distributor` 2 · `CE marking software` 2** — contra **`cyber resilience act` 206**. ⇒ **El régimen tiene 206 repos y su cadena de actores tiene 2–6. La proporción ES el hallazgo.**
6. **Dos términos de censo retirados por ruido: `open source steward` (65 repos, 0 del plano) y `cra manufacturer` (214, más que el concepto entero).**

### Gap register — pase 29

| # | Hueco | Por qué importa y qué lo cerraría |
|---|---|---|
| 1 | ★★★ **El Reglamento (UE) 2024/2847 NO SE LEYÓ. 21.º pase consecutivo sin fuente primaria, y esta vez fallaron TRES vías sobre el mismo plano:** `eur-lex.europa.eu` **HTTP 000**, `digital-strategy.ec.europa.eu` **HTTP 000 + `ENOTFOUND`**, y **`cra.orcwg.org` —el sitio del propio grupo de trabajo— HTTP 000** | **El considerando 19, el art. 13(5), el art. 24 y el art. 25 están leídos DESDE LOS ARTEFACTOS DE GITHUB que los citan literalmente** (vía `raw.githubusercontent.com`, que sí resuelve). **Primera mano sobre el repo, SEGUNDA MANO sobre el Diario Oficial.** Cerrarlo: habilitar `eur-lex.europa.eu` y `digital-strategy.ec.europa.eu` en la red de la sesión |
| 2 | ★★★ **Las dos piezas doctrinales son BORRADORES y lo prohíben expresamente:** *«It is inappropriate to cite this document as anything other than a work in progress»* | **Todo lo que esta KB afirma sobre obligaciones de steward hereda ese estatuto.** No es un defecto de la medición: es el estado real del corpus. **Hay que re-leerlos cada pase: pueden ser reemplazados u obsoletados en cualquier momento** |
| 3 | ★★★ **La frontera fabricante/steward —la única pregunta que decide la exposición— NO ESTÁ RESUELTA POR NADIE** | El ORC WG se niega **por escrito** a definirla; su FAQ tiene una sección `Questions which would benefit from European Commission guidance`. **Es el hueco que convierte el plano en encargo, y a la vez el que impide prometer un resultado.** Cerrarlo: sólo guía de la Comisión |
| 4 | ★★★ **El techo sancionador está en CONFLICTO y no se promedió** | **10 M / 2 %** contra **15 M / 2,5 %** según la fuente y el grupo de obligaciones. **Decide el coste del incumplimiento y por tanto el presupuesto. No citar una sola cifra desde esta KB** |
| 5 | ★★★ **Quién responde PRIMERO está en CONFLICTO y cambia el cliente** | Mayoría de despachos ⇒ **fabricante primero**; comentario vinculado a OpenSSF ⇒ **importador/distribuidor principal responsable** al poner en el mercado de la UE. **No se promedió** |
| 6 | ★★ **«Modificación sustancial» no está definida operativamente en esta KB** | **Es el disparador que convierte a un integrador —es decir, a Globant— en fabricante.** Sin un criterio escrito, la Receta 49 depende del juicio del consultor. **Es el ítem de mayor valor para el pase 30** |
| 7 | ★★ **No se verificó si existe ya algún acto delegado del art. 25** | Se midió que el art. 25 **faculta** a la Comisión y que la propuesta del ORC WG **venció su propio plazo de Q2 2026**. **No se comprobó el registro de actos delegados** (bloqueado por el hueco 1). Decide si «atestación» es vendible o es vapor |
| 8 | ★★ **`aboutcode-org/scancode-toolkit`: su licencia está en `apache-2.0.LICENSE` en `develop`/`master`, no en `main`** | Resuelto en este pase (Apache-2.0 canónico exacto, 11.357 B / `c71d239df917`) **tras 24 sondas**. ⚠️ **Añádase `apache-2.0.LICENSE` a los nombres y `develop` a las ramas del protocolo de la flota** |
| 9 | ★★ **El rider de marca de Cyberismo sobre AGPL-3.0 es pregunta DE ABOGADO y queda abierta** | 36.268 B contra los 34.523 B de la AGPL medidos por la flota; lo añadido es una **política de marca** más un descargo. **Misma forma que la cláusula de Berna de openIMIS (travel-44): una condición añadida a un texto cuyo §7 limita las condiciones añadidas** |
| 10 | ★ **Regiones y países no medidos en este plano:** Japón, China, India, Singapur, Australia, Taiwán, Hong Kong, Nueva Zelanda; y en LATAM, si ANATEL (Brasil) o IFT (México) tienen régimen de seguridad de producto conectado | **Hueco de cobertura, no ausencia probada.** El único artefacto APAC medido es el coreano. **La pregunta de ANATEL/IFT no se formuló: queda nominada** |
| 11 | ✅ **CERRADO — Canadá, deuda de 5 pases (24–28)** | **Tomada y saldada en este pase:** Bill C-8, sanción real **2026-06-15** (⚠️ una fuente dice 06-16), **S.C. 2026 c. 9**, crea la **CCSPA**, **promulgada y NO en vigor**, y **el Anexo 2 de operadores designados estaba EN BLANCO a junio de 2026**. **Conclusión estructural: Canadá regula al OPERADOR, no a quien EMBARCA — no es contrapartida del CRA. NO SE RENUEVA** |

## Market size — addendum del pase 30 (2026-12-08): **el primer plano de 30 cuyo número más sólido es un AHORRO POR DEROGAR el deber, publicado por el propio regulador**

**Lo que hay, con su etiqueta de fiabilidad pegada:**

| Cifra | Valor | Fuente y fiabilidad |
|---|---|---|
| Ahorro estimado por las exenciones del Digital Omnibus | **~1.000 M EUR** (contratos a medida) + **500 M EUR** (contratos de PYME/SMC) en la UE | Documento de trabajo de los servicios de la Comisión. 🟢 **El número más sólido del plano, y es de PRIMERA MANO — pero mide el ahorro de DEROGAR, no el mercado de CUMPLIR.** |
| Mercado europeo de contratos inteligentes | **1.800 M USD (2026) → 17.320 M USD (2035)** | Informe de proveedor (`morganreedinsights`). 🔴 **Metodología opaca; se cita con la etiqueta y NO se usa para dimensionar el plano.** Y mide el mercado de la TECNOLOGÍA, no del CUMPLIMIENTO. |
| Coste de cumplimiento del Data Act para un proveedor de nube | **5.000 EUR inicial + 2.000 EUR anual** | Guía genérica de presupuesto para PYME. ⚠️ **No auditado, no específico del art. 36.** |
| Peaje regulatorio del art. 36 | **sin cifrar** | — |

⇒ ***!!! **LA FORMA DEL DATO ES NUEVA EN 30 PASES Y HAY QUE DECIRLA ASÍ: EL ÚNICO NÚMERO FIABLE DEL PLANO LO PUBLICA EL REGULADOR PARA JUSTIFICAR QUE EL DEBER SE QUITE. No existe estimación del gasto total de cumplimiento del Data Act, ni —menos aún— de un mercado de conformidad de contratos inteligentes: **no es que el mercado sea pequeño, es que NO EXISTE COMO CATEGORÍA DE INFORME.** Es la **14.ª confirmación consecutiva** de «sin dimensionamiento específico» de esta KB, y la primera en que la ausencia tiene una explicación limpia: **un mercado de conformidad no se forma mientras el deber esté en trámite de derogación.*** !!!***

🟢 **Y la consecuencia de propuesta, que es la útil:** este plano **no se dimensiona, se fecha**. El argumento comercial no es «el mercado vale X», es «el artículo se aplica **hoy**, la presunción de conformidad **no existe** porque no hay norma armonizada, y la derogación **no está adoptada**». Se vende un **dictamen con fecha de revisión**, no una plataforma.

### Gap register — pase 30

- 🔴 **Ningún texto normativo primario leído.** **7.ª pasada consecutiva de la flota.** Sin leer: art. 36 consolidado en EUR-Lex, documento del Consejo **14756/26**, petición de normalización **M/614**, **EN 18235-1:2026**, y el propio Digital Omnibus (**2025/0360(COD)**). Dominios a habilitar: `eur-lex.europa.eu`, `data.consilium.europa.eu`, `digital-strategy.ec.europa.eu`, `standards.cencenelec.eu`, `oeil.secure.europarl.europa.eu`.
- 🔴 **Un dominio de fuente del plano falló por DNS en este entorno: `data-act-text.com`.** No se leyó el texto del art. 36 de primera fuente; la cita de los requisitos viene de agregadores jurídicos. **Esto es el hueco más importante del pase, porque el predicado que el comprobador de la Receta 52 implementa está leído de fuente secundaria.**
- ⚠️ **No está confirmado si EN 18235-1:2026 cubre contratos inteligentes.** La fuente la menciona junto a M/614 y eso no basta; no se afirma en ninguna fila.
- ⚠️ **`EU data act` mide 304 repos en GitHub y NO se atribuyeron.** Medición no realizada, no ausencia.
- 🔴 **Las reglas de compartición de datos aplicadas a contratos inteligentes en APAC NO SE MIDIERON** (análogo regional exacto del art. 36). Ninguna fuente lo abordó.
- ⚠️ **No medidos en este plano:** Canadá, India, Corea, Australia, Indonesia, Colombia, Argentina, Perú. **África y el Golfo sin alcanzar por OCTAVA pasada consecutiva de la flota.**
- ⚠️ **Discrepancia sin promediar:** fecha del voto en comisión del Parlamento («primavera de 2027» / «principios de 2027»); y si la ley brasileña de IA está aprobada o sigue en la Cámara.
- ⚠️ **No se midió la población de artefactos de ARCHIVO Y CONTINUIDAD (36(1)(c)) como censo propio.** `INESCTEC/dataspace-audit-logger` entró por el censo del espacio de datos.
- 📌 **Ítems heredados que se arrastran sin ejecutar:** Receta 143 de travel (banco de pruebas `.ddd`); esquema de `rucinpk/driver-hours`; valor probatorio del tacógrafo en Brasil; texto canónico a `Shashank-Sund`; aclaración a `syslab-cl/CIE-O-3.1`; preguntar a HL7 por sus `LICENSE`; licencias de PESOS en Hugging Face (11.ª pasada sin ejecutar); habilitar `hl7.org`; CKP/FICP (17.ª pasada); OFBiz/Dolibarr módulo a módulo; si `Alliance for Energy Innovation, LLC` y `Alliance for Sustainable Energy, LLC` son una entidad o dos (13.ª pasada); `medusajs/medusa` NOASSERTION vs MIT; `apache/ofbiz` citado estando obsoleto.


## Market size — addendum del pase 31 (2026-12-08): **el primer plano de 31 que NO necesita una estimación de mercado, porque el deber ya produjo 39 artefactos públicos y una nota**

⛔ **NO SIZADO, y esta vez da igual.** No existe categoría de informe para «divulgación del contenido de entrenamiento». 🟢 **Y es el primer plano de esta KB donde eso no estorba: en lugar de un TAM hay un CENSO DE CUMPLIMIENTO de primera mano, con fecha, con revisión por pares y con un cero absoluto.**

**Los números sólidos del plano, todos de primera o de fuente con revisión por pares:**

| Magnitud | Valor | Grado de fuente |
|---|---|---|
| Resúmenes del art. 53(1)(d) publicados y localizados (2026-08-07) | **39** | Auditoría independiente (AIAL + Mozilla), repo propio |
| Evaluados | **38** | ídem |
| Modelos estimados sin resumen (excl. obligados desde 2027) | **20** | ídem, declarado «preliminar» |
| Universo en alcance / **tasa de existencia** | **59** / **66,1 %** | **Calculado** por `compose/pase31_art53_section21_router.py` |
| Nota media transparencia / utilidad | **C** / **C− a D** | ídem |
| Proveedores que declararon dominios rastreados | **0 de 39** | ídem |
| Proveedores chinos con resumen | **1** (MiniMax) | ídem |
| Items de AB 2013 / cubiertos por la plantilla UE | **12** / **6 (50 %)** | **Calculado**, leído del esquema de `corpuscard` |
| Umbral de dataset «grande» | **3 %** de la modalidad **tras preprocesado** | Leído de la fuente del plano |
| Cadencia de republicación | **≥ cada 6 meses** (nota explicativa, punto 29) | Secundaria |
| Repos en todo GitHub con `"Article 53" AI Act` | **7** (precisión 100 %) | Medido |
| Repos relacionados con IA en GitHub (denominador) | **> 4,3 M** | Octoverse 2025 |
| ★ del substrato de catálogo vivo / ★ del tier que conoce el deber | **57.969** / **9** | Medido |

🔴 **NO CITABLE (no heredar como hechos):** **multas «hasta 15 M € o 3 % del volumen de negocio mundial»** — leído del README de `corpuscard`, **fuente secundaria, no verificado contra el Reglamento**; **«la ejecución empezó el 2026-08-02»** frente a **«exigible desde el 2025-08-02»** — son dos hechos distintos y **los mantengo separados, sin promediar**; **plazo de 2027-08-02 para modelos ya en el mercado** — una sola fuente secundaria; **fecha de constitución del *Task Force* del DOJ: 2026-01-09 vs 2026-01-10** — conflicto registrado, **NO promediado**; **«160 personas para 2030»** — recomendación de un análisis, no un compromiso; **adopción pagada de IA 43,8 %** — índice de un proveedor (Ramp); **la fecha de archivo de Amundsen** la publicó un **competidor comercial** y la verifiqué contra el artefacto, pero el *motivo* del archivo no lo verifiqué; **la atribución institucional de la auditoría** — una fuente secundaria la llamó «Trinity College Dublin», y el repo cita **AI Accountability Lab** con **Mozilla Foundation**: **registro la discrepancia y no la promedio**.

### Gap register — pase 31

| Item | Estado | Detalle |
|---|---|---|
| Texto normativo primario | 🔴 **NO LEÍDO, 8.ª pasada consecutiva de la flota** | **Tres dominios probados y fallados por DNS en este entorno: `eur-lex.europa.eu`, `artificialintelligenceact.eu`, `arxiv.org`.** Sin leer: art. 53 consolidado, **plantilla de la Oficina de IA del 2025-07-24**, **nota explicativa** (cuyo punto 29 cito de secundaria), y el texto de AB 2013 en `leginfo.legislature.ca.gov` |
| Escalado de entorno | 📌 **Acumulativo con los pases 29 y 30** | Habilitar `eur-lex.europa.eu`, `digital-strategy.ec.europa.eu`, `arxiv.org`, `zenodo.org`, `doi.org`, `leginfo.legislature.ca.gov`, `oag.ca.gov`, `aial.ie`, `osai-index.eu`. **El de `digital-strategy.ec.europa.eu` cierra más valor que ninguno: aloja la PLANTILLA** |
| El resumen hallado y sin evaluar | ⚠️ **ABIERTO, y es el item más barato del plano** | **39 − 38 = 1**, y la fuente no dice cuál. Lo sacó la aritmética del ejecutable, no una búsqueda |
| Rúbrica de calidad | 🔴 **SIN LICENCIA** | `AIAccountabilityLab/gpai-training-transparency`: 404 en los 4 nombres de fichero, y `Use the checklist: TODO` en su README. **Preguntar por *issue*** |
| Licencias según API, fichero no leído | ⚠️ **6 filas marcadas** | `OpenLineage`, `Marquez`, `apache/atlas`, `manifest-cyber/aibom`, `airblackbox`, `GenAI-Security-Project/aibom-generator`. **No heredar como medidas** |
| Censos no atribuidos | ⚠️ **Medición no realizada, no ausencia** | `dataset card` **7.475**; `data provenance` **2.639**; `AIBOM` **204** y `"AI BOM"` **243** (sólo atribuí el top-12); `AI Act compliance` **1.659**; `GPAI` **268** |
| Sección 3 de la plantilla | 🔴 **No censada como población** | Reservas de minería de textos y datos (art. 4(3) de la Directiva (UE) 2019/790) y retirada de contenido ilícito. Entró sólo vía `corpuscard` y `shuddhi` |
| APAC por dentro | ⚠️ **No medido** | Si Corea, Japón o Singapur publicaron plantilla o formato propio; censo de repos de divulgación en chino, coreano o japonés |
| LATAM por dentro | ⚠️ **No medido** | Texto de las disposiciones de datos de entrenamiento del PL 2338 brasileño; reglamento de la Ley 31814 peruana |
| África y el Golfo | ⚠️ **Sin alcanzar, 9.ª pasada consecutiva de la flota** | — |
| Ítems heredados sin ejecutar | ⚠️ **Se arrastran** | Receta 143 de `travel` (banco de pruebas `.ddd`); esquema de `rucinpk/driver-hours`; valor probatorio del tacógrafo en Brasil; texto canónico a `Shashank-Sund`; aclaración a `syslab-cl/CIE-O-3.1`; preguntar a HL7 por sus `LICENSE`; licencias de PESOS en Hugging Face (**12.ª pasada sin ejecutar** — y este plano es el que por fin le da motivo); habilitar `hl7.org`; CKP/FICP (**18.ª pasada**); OFBiz/Dolibarr módulo a módulo; si `Alliance for Energy Innovation, LLC` y `Alliance for Sustainable Energy, LLC` son una o dos entidades (**14.ª pasada**); `medusajs/medusa` NOASSERTION vs MIT; `apache/ofbiz` citado estando obsoleto |
| `curl -sI` | 🔴 **Canal muerto, 6.ª pasada consecutiva** | El prompt programado sigue prescribiéndolo. Liveness por `git ls-remote` + **código de salida**; ficheros por `curl -s -o FILE -w '%{http_code}'` |
## Market size — addendum del pase 32 (2026-12-09): **el primer plano de 32 donde el número que decide no es un tamaño de mercado sino una CAPA NORMATIVA — y donde los únicos números sólidos son todos de primera mano**

⛔ **NO PUBLICO UNA ESTIMACIÓN DE MERCADO, Y ESTA VEZ LA RAZÓN ES DISTINTA.** En los pases 26-31 el
motivo era que la categoría no existía como informe. Aquí **el mercado adyacente sí está contado
—«privacy-enhancing technologies», «data masking», «synthetic data»— pero ninguno de esos informes
mide lo que este plano vende**, que no es una herramienta sino **un dictamen por destinatario**. Un
tamaño de mercado de «data masking» aplicado a este entregable sería un proxy inválido, y esta KB ya
tiene suficientes proxies inválidos arrastrados. **Lo que sigue son mediciones propias.**

### 💡 Contables primarios y de primera mano (úsense en vez de un pronóstico)

| Magnitud | Valor | Cómo se midió |
|---|---|---|
| Repos `*-caselaw` en el estado `lexifina` | **409** | `search/repositories`, `user:lexifina caselaw in:name` |
| Repos totales de esa organización | **1.240** | idem, `user:lexifina` |
| Repos del TJUE en ese estado | **0** | `cjeu`, `curia`, `ecli` en el nombre: 0 los tres |
| `"reasonably likely"` en artículos del RGPD | **0** | ...frente a **19+** en otros actos del mismo repo ⇒ control positivo |
| `"singling out"` en el corpus de la UE | **0** | ...frente a **45.184** en todo GitHub ⇒ ausencia, no inbuscabilidad |
| Rutas de considerando probadas / 404 | **4 / 4** | `recitals.md`, `recital-026.md`, `rec-026.md`, `preamble.md` |
| Versiones del RGPD en el espejo | **2**, última en vigor **2018-05-23** | `gdpr/README.md`, línea legible por máquina |
| `"C-413/23"` en `search/code` | **500** aciertos / **249** repos distintos | paginado y deduplicado |
| ...reparto por ruta | **84,0 % prosa** (420, de los cuales 368 `.md`) / **10,4 % código** (52) | extensión de la ruta de cada acierto |
| `"C-413/23"` en `search/repositories` | **0** | el índice de repos no tokeniza citas con barra |
| Control `"C-402/07"` (*Sturgeon*) en `search/code` | **4.048** | reproduce exactamente la medición de `travel`-47 |
| Contaminación del nombre del caso: `Breyer` | **141.056** repos | el nombre es inservible; sólo el número sirve |
| Tier del substrato (11 filas) | **35.398★** — **31.781★** sin `SDV`, que no es open source | suma de `stargazers_count` |
| Tier agéntico (10 filas), **todo de 2026** | **627★** | razón A/B = **56,5×** |
| Repos con **dos licencias en un fichero** | **4**, y la API declara **una** en todos | lectura del fichero de licencia |
| Slugs «obvios» incorrectos por **traspaso de organización** | **3 de 3** detectados por `fork:true` → 422 | `ls-remote` daba `exit=0` y **el mismo sha** |
| `curl -sI` sobre 4 repos reales + 1 control inexistente | **403 en 5 de 5** | información **cero**, no «baja» |
| LGPD leída | **110.657 B** | `Licitei/leis`, espejo **MIT** verificado del fichero |
| RGPD art. 4 leído | **8.648 B** | `lexifina/european-union-law`, `gdpr/art-004.md` |

### 🔵 Cifras de terceros que SÍ cito, con su dueño y su reserva

- **Adopción pagada de IA en empresas de EEUU: 5,2 % (ene-2023) → 43,8 % (sep-2025)** — índice de Ramp vía WEF. Es de **adopción**, no de este plano.
- **~2/3 de las organizaciones EMEA en fases tempranas de madurez de IA** — IDC. **La mitad de las pymes encuestadas señala competencias, no regulación, como barrera principal** — OCDE.
- **68 % de las organizaciones de Asia-Pacífico adopta o planea IA soberana** (residencia 39 %, transparencia 38 %, multicloud 37 %); **sólo el 37 % de los despliegues de IA en producción de 2025 alcanzó sus KPI** — IDC. **Singapur, Australia, Nueva Zelanda y Corea del Sur por delante de la mayoría de Norteamérica y Europa** — Forrester.
- **85 % de las *startups* no tecnológicas de LATAM ya usa IA generativa** — encuesta del **BID**, mayo 2026, vía resumen de JPMorgan. ⚠️ **Es un resumen de un extracto: verificar contra el informe del BID antes de usarlo en una propuesta.**
- **4,3 millones de repos relacionados con IA en GitHub** — Octoverse 2025, heredado de pases anteriores; sirve de denominador, de nada más.

🔴 **NO CITABLE, declarado y no promediado:** las fechas del régimen de **alto riesgo del AI Act**
(«agosto 2026» frente a «finales de 2027 o más tarde», **en contradicción abierta**); el **sentido
del fallo del C-413/23 P** (anulación frente a desestimación, según la fuente secundaria); la glosa
de **`C-474/24`** como caso de dato de salud; el estado **definitivo** de la guía de anonimización de
la **ANPD**; y la **promulgación** de la reforma de la APPI japonesa tras su aprobación por el
Gabinete. 🔵 Y la nota de siempre, porque sigue siendo verdad: **las cifras de encuesta de este
archivo vienen de fuentes secundarias que se contradicen entre sí**; las de repos son medición propia
del **2026-12-09**.

### Gap register — pase 32

| Id | Hueco | Estado |
|---|---|---|
| `G32-1` | **Texto de la sentencia C-413/23 P.** `curia.europa.eu` **no resuelve DNS**; fecha, ECLI y apartados (`Rn. 52, 68`) **cruzados** desde un corpus commiteado, no leídos del original | 🔴 **No medido** |
| `G32-2` | **Sentido del fallo del C-413/23 P**: anulación de la sentencia del Tribunal General frente a desestimación del recurso del CEPD. Fuentes secundarias en contradicción | 🔴 **No resuelto — declarado, no promediado** |
| `G32-3` | **Considerando 26 en texto primario.** No está en el espejo y `eur-lex.europa.eu` **no resuelve DNS** (**9.ª pasada consecutiva de la flota**) | 🔴 **No medido** |
| `G32-4` | **Directrices 01/2025 del CEPD sobre pseudonimización**, texto final. No probé `edpb.europa.eu` | ⚠️ **No medido** |
| `G32-5` | **HIPAA §164.514 verbatim** en el eCFR: las 18 categorías y las dos rutas vienen de guía de OCR/HHS y resúmenes concordantes | ⚠️ **No medido** |
| `G32-6` | **CCPA/CPRA «deidentified»**: otra definición en la misma región, sin medir. Y **Canadá** (PIPEDA / Quebec Ley 25) | ⚠️ **No medido** |
| `G32-7` | **Textos primarios de PIPA (Corea) y APPI (Japón)**, y el contenido de `lexifina/south-korea-law` y `japan-law`, de los que sólo verifiqué existencia y metadatos | ⚠️ **No medido** |
| `G32-8` | **Promulgación** de la reforma de la APPI tras la aprobación del Gabinete del 2026-04-07 | ⚠️ **No medido** |
| `G32-9` | **China (PIPL), India (DPDP), Singapur (PDPA) y Australia** en esta pregunta; y censo de repos de de-identificación en **coreano y japonés** (sí medí el tier en **chino tradicional**) | ⚠️ **No medido** |
| `G32-10` | **Texto del borrador de guía de anonimización de la ANPD** y si fue aprobado en definitivo | ⚠️ **No medido** |
| `G32-11` | **Anonimización en México, Argentina, Colombia, Chile y Perú**: ninguno alcanzado | ⚠️ **No medido** |
| `G32-12` | **LGPD desde fuente oficial**: `planalto.gov.br` y `camara.leg.br` **no resuelven DNS**; leída de un espejo **MIT** ⇒ **cercano a primario, no primario** | ⚠️ **Parcial** |
| `G32-13` | **Cuántos de los 409 repos `*-caselaw` están POBLADOS.** Casi todos marcan 0★; no abrí ninguno | ⚠️ **No medido** |
| `G32-14` | **Atribución individual de los 249 repos** que citan el asunto: sólo el histograma de 500 aciertos y **4** comprobaciones literales | ⚠️ **Parcial** |
| `G32-15` | **Licencias del estado `lexifina`**: todas `NOASSERTION` de badge salvo `world-courts` (CC-BY-4.0) y los dos Lean (CC0-1.0). **Ningún fichero de licencia leído** | ⚠️ **No medido** |
| `G32-16` | **Código de las 21 filas publicadas**: sólo licencia, metadatos y descripción. Y si los **7** ficheros PSF de `PySyft` y los **4** Apache de `Amnesia` siguen en el árbol | ⚠️ **No medido** |
| `G32-17` | ***Change date* de la BSL 1.1 de `sdv-dev/SDV`**: leí que es BSL, no cuándo convierte | ⚠️ **No medido** |
| `G32-18` | **`lexifina/lean-us-law` y `lean-tax-models`** (CC0-1.0, Lean 4): **la ley como teoría formal** es una categoría nueva para esta KB y no la abrí. **Nominada para el próximo pase de technology** | ⚠️ **No medido** |
| `G32-19` | **`G47-10` CERRADO Y CORREGIDO**: sí hay jurisprudencia espejada (**409** repos), pero **no la del TJUE** | 🟢 **Cerrado** |
| `G32-20` | **`curl -sI`**: **7.ª pasada consecutiva** inadmisible, ahora con **demostración positiva** (403 en 5/5 incluido el control inexistente). El prompt programado sigue prescribiéndolo | 🔴 **Canal muerto** |

## Tabla de parámetros por jurisdicción — pase 33 (2026-12-10): **el control de exportación de software criptográfico y la exportación supuesta**

**Cómo leerla.** La columna **Familia** es lo que este pase aporta: **de quién es el parámetro que
decide**. Es el eje que hace que un esquema de datos sirva o no sirva. La columna **`source_quality`**
dice con qué puedo respaldar cada fila: 🔴 **ninguna fila es `primary`**, porque ningún host oficial
resuelve DNS desde este entorno (`G33-1`).

| # | Jurisdicción | Instrumento (`secondary` salvo nota) | **Familia de denominador** | El parámetro que decide | Trámite de la vía abierta | `source_quality` |
|---|---|---|---|---|---|---|
| 1 | **EE.UU.** | EAR **15 CFR §734.13(b)** | **A — CIUDADANÍA del receptor** | País de **ciudadanía o residencia permanente más reciente**; **no** la ubicación física | — | `secondary` (resumen de texto de BIS/eCFR) |
| 2 | **EE.UU.** | EAR **§742.15(b) + §734.7(b)** | **A′ — CANAL de publicación** | Fuente **públicamente disponible y sin canon** ⇒ **NO sujeto al EAR** | **Correo de notificación a BIS** | `secondary` |
| 3 | **EE.UU.** | EAR **§740.13(e)** — **TSU** | **A′ — CANAL** | Fuente públicamente disponible y gratuito | **Notificación** | `secondary` |
| 4 | **EE.UU.** | EAR **§740.17** — **ENC** | **Objeto + usuario final** | Fuente **NO** públicamente disponible (propietario) | **Solicitud de revisión con copia del fuente** | `secondary` |
| 5 | **EE.UU.** | EAR **§734.13** (forma) | **Objeto, por FORMA** | Cubre **fuente**, **no** código objeto ⇒ **compilar cambia la respuesta** | — | `secondary` |
| 6 | **EE.UU.** | **ECCN 5D002** (y `5D992` para *mass market*) | Objeto | Software de seguridad de la información con criptografía asimétrica | — | `secondary` + 🟢 **la matriz oficial de la ASF leída en `www.apache.org`** (primaria **respecto a la ASF**, no a la ley) |
| 7 | **Japón** | **FEFTA art. 25** + 輸出令別表第1 | **B — VÍNCULO** | **特定類型①②③**: contrato laboral con entidad extranjera, dependencia económica de un gobierno extranjero, relaciones familiares/económicas continuadas. **Independiente de la nacionalidad** | — | `secondary` + 🔵 **`third-party-code`**: literales de `pecopeko/bouekigate`, repo **SIN LICENCIA** |
| 8 | **Japón** | *Catch-all* del punto 16 + lista de usuarios extranjeros de METI | Objeto × usuario final | Destino en lista de usuarios extranjeros | — | `third-party-code` |
| 9 | **Japón/EE.UU.** | *De Minimis* del **EAR Part 734** | **PAR (contenido × destino)** | **25 %** de contenido de origen estadounidense; **0 %** a países de preocupación | — | `third-party-code` (constantes leídas de `bouekigate`) |
| 10 | **UE** | **Reglamento (UE) 2021/821**, consolidado **2026-09-21** | Objeto (Anexo I) | Listado del Anexo I, categoría 5 parte 1 para cifrado | — | `secondary` |
| 11 | **UE** | **EU007** (autorización general, intragrupo) | **C — SEDE DE LA MATRIZ del grupo** | Matriz en Estado miembro o país **EU001**; 🔴 **sólo DESARROLLO de producto, NO producción**; exige **ICP** | Autorización general + ICP | `secondary` |
| 12 | **UE** | **EU008** (autorización general, cifrado) | Objeto, por propiedades técnicas | Normas **publicadas o comerciales**, **no** de uso gubernamental, funcionalidad **no alterable con facilidad** por el usuario | Declaración en aduana | `secondary` |
| 13 | **UE** | Delegated Regulation **(EU) 2026/2288** | Objeto (actualización de lista) | ⚠️ **FECHA EN CONFLICTO: adoptada 2026-09-14 frente a publicada 2026-11-19; un rastreador cita además 2025/2003, otro instrumento** | — | 🔴 **`disputed` — NO CITABLE (`G33-3`)** |
| 14 | **Australia** | **DSGL 2024** | Objeto | Códigos armonizados vía *Australia Group Common Control List* | — | `third-party-code` (95 entradas de Cat 1 en `yooleee/dual-use-navigator`) |
| 15 | **México** | Acuerdo de dic-2020 **modificado en julio de 2026** | **D — REFERENCIA A LISTA AJENA** | Compromiso de **adoptar y mantener los controles vigentes en EE.UU.** ⇒ **el valor es un puntero a la CCL** | — | `secondary` |
| 16 | **Brasil** | 🔴 **No establecido** | — | Sólo de fondo: importación de cifrado vía **Siscomex** | — | 🔴 **`unmeasured` (`G33-8`)** |
| 17 | **Argentina** | 🔴 **No establecido** | — | — | — | 🔴 **`unmeasured` (`G33-8`)** |
| 18 | **China** | 🔴 **No establecido en este pase** | — | Existe un motor MCP que lo consulta, **con `README` a 404** | — | 🔴 **`unmeasured` (`G33-9`)** |
| 19 | **Multilateral** | **Arreglo de Wassenaar** | Marco, no norma | **No vinculante**; se implementa a discreción de cada Estado | — | `secondary`. 🔴 **No inferir pertenencia ni contenido de lista a partir de él** |

🥇 **LO QUE LA COLUMNA «FAMILIA» DEMUESTRA DE UN VISTAZO: CUATRO FAMILIAS DE DENOMINADOR (A
ciudadanía · B vínculo · C sede de la matriz · D referencia a lista ajena) MÁS DOS EJES DE OBJETO
(forma y canal). NO HAY UN SOLO CAMPO QUE LAS EXPRESE, Y LAS TRES PRIMERAS CORRESPONDEN A LAS TRES
REGIONES CON MÁS NEGOCIO.** 📌 **Octavo plano consecutivo de la flota que converge en esta forma de
tabla; sexta industria.**

## Market size — addendum del pase 33 (2026-12-10): **el plano donde el número que decide no es un tamaño de mercado sino un COCIENTE DE PROPAGACIÓN, y los únicos datos duros son todos de primera mano**

🔴 **NI UNA CIFRA DE MERCADO DEL SEGMENTO.** No encontré tamaño de mercado, licitación ni precio para
«software de control de exportación» en **ninguna** de las cuatro regiones. ⚠️ **SEXTA pasada
consecutiva de la flota con esta misma ausencia** (`travel` 49 lo declaró la quinta). **Es un patrón
del método, no de la industria: el censo de GitHub y la búsqueda web no alcanzan datos de gasto en
cumplimiento.**

🟢 **Los números que SÍ son sólidos, porque los medí hoy con controles en los dos extremos:**

| Medida | Valor | Cómo se midió |
|---|---|---|
| **Cociente de propagación de la frase equivocada** | **600 : 1** | Dos frases literales en `search/code` |
| ★ de producto que llevan la frase | **113.812★** | Suma de 11 repos verificados uno a uno |
| ★ del repo que lleva la base legal correcta | **69★** | `apache/www-site` |
| Tier dedicado al deber | **4★** entre **13** repos | `search/repositories`, leídos uno a uno |
| Mismo deber como *skill* | **215★** entre **2** repos | `ThomasMoreAI` 157★ + `CaseMark` 58★ |
| `ECCN` en los dos ERP mayores | **0** y **0** | Con control positivo **6.480** (`invoice`) en el mismo repo |
| Artefactos LATAM del plano | **0**, **0**, **0** | Con controles positivos **296** y **1.454** de idioma |
| Entradas de la única tabla transjurisdiccional | **3.384** (EE.UU. 637 · UE 2.652 · AU 95) | `README` de `yooleee/dual-use-navigator` |
| Preguntas del único *benchmark* del deber | **34** verificadas por humanos | `README` de `IAPS-AI/commoditybench` |
| Invariante MIT (regla propia) | **core 1.020 / `b854c0b41057`** en **6** dueños, raw **1.063–1.100** | `LICENSE` leído byte a byte |
| Controles del instrumento | **5 de 5** correctos | 2 positivos de repo, 1 inventado a `ERROR_422`, 1 negativo y 1 positivo de código |

🔵 **Cifras de contexto de IA, todas `secondary` y de analista o proveedor —útiles para enmarcar, no
para cotizar:** North America **254.860 M USD en 2026** proyectados a **1,36 B USD en 2031** (27,0 %
CAGR, MarketsandMarkets); EMEA **319.000 M USD en 2026**, **+19,2 %** (IDC), con **59 %** de
organizaciones que descontinuaron un proyecto de IA (IDC) y **56 %** de grandes organizaciones
europeas sin escalar una inversión transformadora (Accenture vía WEF); APAC **~26 %** escalando a
toda la empresa (KPMG) y **49 %** señalando infraestructura de datos en tiempo real insuficiente
(Confluent). ⚠️ **Ninguna de estas cifras es del plano: son del gasto en IA en general.**

## Regional-insert pointer — pase 33

**Medido DESPUÉS de mis cuatro inserciones**, para que el pase 34 no tenga que recontar:

| Región | Cabecera canónica (línea) | Fin de región | **El pase 34 inserta DESPUÉS de la línea** |
|---|---|---|---|
| **North America** | 206 | 1192 | **1192** |
| **EMEA** | 1193 | 2394 | **2394** |
| **APAC** | 2395 | 3492 | **3492** |
| **LATAM** | 3493 | 4750 | **4750** |
| `## Posicionamiento Globant` | 4751 | — | — |

⚠️ **Las fronteras son las cabeceras PLANAS `^### (North America|EMEA|APAC|LATAM)\s*$`, y ese patrón
TAMBIÉN empata bloques de pases posteriores: LAS CANÓNICAS SON LAS CUATRO PRIMERAS COINCIDENCIAS.**
📌 **Verificado tras insertar: exactamente UN `## Opportunities by region` (línea 204), las cuatro
cabeceras de región en orden, y mis cuatro bloques DENTRO de su propia región** (NA 1140 ∈ 206-1192 ·
EMEA 2342 ∈ 1193-2394 · APAC 3424 ∈ 2395-3492 · LATAM 4692 ∈ 3493-4750). **Inserté de abajo arriba y
afirmé la cabecera esperada en los cuatro puntos: 4 de 4 aserciones pasaron.** 🔵 **Llamo a mi
puntero `## Regional-insert pointer — pase 33` para que no pueda confundirse con un segundo.**

## Citability & gaps — addendum del pase 33 (2026-12-10): **12 brechas, `G33-1..G33-12`, contiguas**

🔴 **NO CITABLE A CLIENTE, EXPLÍCITAMENTE.**

| ID | Brecha | Gravedad |
|---|---|---|
| `G33-1` | 🔴🔴 **NINGUNA FUENTE PRIMARIA LEÍDA. 9 de 9 hosts oficiales dan NO-DNS** (`www.ecfr.gov`, `www.bis.gov`, `media.bis.gov`, `www.bis.doc.gov`, `eur-lex.europa.eu`, `policy.trade.ec.europa.eu`, `www.federalregister.gov`, `www.law.cornell.edu`, `www.wassenaar.org`), verificado con `getent hosts`; `WebFetch` falla igual (`ENOTFOUND`). **Sólo resuelven `api.github.com`, `raw.githubusercontent.com` y `www.apache.org`** ⇒ **ninguna de las 19 filas de la tabla es `primary`** | **Máxima** |
| `G33-2` | **El texto vigente de §734.13, §740.13(e), §740.17 y §742.15(b) NO fue leído.** Todo el análisis TSU/ENC descansa en resúmenes secundarios más la página de la propia ASF. **La conclusión «el nombre y el número apuntan a rutas distintas» es sólida en su lógica y secundaria en su fuente** | **Alta** |
| `G33-3` | ⚠️ **Delegated Regulation (EU) 2026/2288: fecha EN CONFLICTO** (adoptada 2026-09-14 / publicada 2026-11-19) y un rastreador cita **2025/2003**, otro instrumento. **NO promediado, NO citable** | **Alta** |
| `G33-4` | Las **exclusiones de destino de EU008** (si incluyen China y Hong Kong) **no verificadas**: las fuentes discrepan | Media |
| `G33-5` | 🔴 La afirmación de que **EU007 cubre Argentina, Brasil, Chile, India e Indonesia** **contradice** la lista EU001 que dan las propias fuentes. **DESCARTADA, no usada** | Media |
| `G33-6` | **NINGÚN VERIFICADOR EJECUTADO.** Todo sale de leer fuente y metadatos. **`IAPS-AI/commoditybench` es MIT y correría en minutos, y no lo corrí** — tercera pasada de la flota que deja esta misma deuda | **Alta** |
| `G33-7` | Los `total_count` de token corto (`5D002` 290.304 · `ECCN` 506.880 · `740.17` 143.616) son **aproximados** a esa magnitud. **Ninguna conclusión descansa en ellos** | Baja (declarada) |
| `G33-8` | 🔴 **Brasil y Argentina: régimen de doble uso para software NO ESTABLECIDO.** Buscado y no encontrado | **Alta** |
| `G33-9` | **China: régimen no establecido** y el `README` del motor MCP chino da **404** ⇒ contenido no medido | Media |
| `G33-10` | La cifra de sanción ITAR (**$1.184.165/violación, §127.1**) viene de la *skill* de un tercero **que ella misma la marca `[VERIFY]`**. No confirmada por mí | Media |
| `G33-11` | 🔴 **NI UNA CIFRA DE MERCADO, LICITACIÓN NI PRECIO del segmento en ninguna región. SEXTA pasada consecutiva de la flota con esta ausencia** | **Alta** |
| `G33-12` | 🔴🔴 **NO MEDÍ si Signal —ni ningún otro copiador— realizó su PROPIA clasificación y notificación.** Medí que **la frase es idéntica** y que **las palabras «Apache Software Foundation» se borraron**. **Es perfectamente posible que sí la hicieran. El punto defendible es que ESO NO SE PUEDE LEER DEL FICHERO y el fichero afirma que existe.** No convertir esto en una acusación a un proyecto concreto | **Máxima — límite de la afirmación** |

🔵 **LO QUE SÍ SE PUEDE DECIR SIN RESERVA, porque lo medí hoy:** las dos frases literales a **600** y
**1**; los **113.812★** sumados repo a repo frente a **69★**; el borrado literal de «Apache Software
Foundation» entre la versión de Apache y la de Signal, leído en los dos `README`; que la página de la
ASF invoca **§742.15(b)** y **no menciona** TSU, 740.13 ni ENC; que la ASF dice que «*exporters other
than the ASF may or may not be eligible*»; los ceros acotados por `repo:` con control positivo
(**0**/**0** frente a **6.480**); los tres ceros de LATAM con controles de idioma de **296** y
**1.454**; el invariante MIT **core 1.020** en 6 dueños con raw 1.063–1.100; las dos Apache-2.0 con
**9 secciones intactas** y **495** caracteres de diferencia por el apéndice; la ausencia de licencia
de `bouekigate` con **testigo 200 y 5 testigos 404**; los cuatro señuelos leídos resultado por
resultado; los **5 de 5** controles del instrumento; y que **`CycloneDX/cdxgen` y
`owasp-dep-scan/cdxgen` NO EXISTEN** mientras **`cdxgen/cdxgen` sí** y **`CycloneDX/cdxgen-action`
también**, que es lo que hace peligroso al slug migrado.

## Market size — addendum del pase 34 (2026-12-10): **el primer plano de 34 cuyo mercado está cuantificado por un analista mayor Y cuya oferta abierta está cuantificada por mí — y los dos números no se tocan**

🔴 **NO CITABLE A CLIENTE SIN LEER LAS RESERVAS.**

### 🟢 Contables primarios y de primera mano (medidos por mí en GitHub este pase, 2026-12-10)

| Medida | Valor | Instrumento |
|---|---|---|
| Repos de `org:suitenumerique` | **39**, de los cuales **29 MIT**, 1 AGPL-3.0, 1 WTFPL, **8 sin licencia** | `search/repositories` |
| Suite soberana francesa, repo mayor | **`docs`, 17.028★, MIT** | ídem + licencia leída en crudo |
| **Servidores MCP para `docs`** | **4, y los cuatro con 0★** (MIT los cuatro) | `q='lasuite docs mcp'` → total_count=4 |
| Servidores MCP para openDesk | **1, con 1★** (`Nraitschew/opendesk-mcp`, Apache-2.0) | `q='opendesk sovereign workplace'` → total_count=1 |
| Ruido del término `opendesk` en GitHub | **360 repos, 0 del plano**; mayor señuelo **527★** | `q='opendesk'` |
| MCP para Nextcloud, repo mayor | **434★ y es AGPL-3.0** (`cbcoutinho/nextcloud-mcp-server`) | licencia leída: 34.523 B |
| MCP para Nextcloud, mayor **permisivo** | **42★** (`elgorro/aiquila`, MIT, 316 herramientas) | licencia leída: 1.094 B |
| MCP para Grist | **57★, MIT** (`nic01asFr/mcp-server-grist`) — **el más sano del plano** | `q='grist mcp server'` → 10 |
| Suministro LATAM del plano | **0** — `q='latam-gpt'` devuelve 4, los 4 señuelos leídos | piso de estrellas quitado |
| Capa agéntica soberana permisiva **oficial** | **1 en el mundo y es india**: `sarvamai/sarvam-mcp`, 42★, MIT | licencia leída: 1.066 B |

### 🔵 Cifras de terceros que SÍ cito, con su dueño y su reserva

| Cifra | Valor | Dueño | Reserva |
|---|---|---|---|
| Gasto mundial en nube soberana 2026 | **80.000 M USD (+35,6 %)** | Gartner | Pronóstico |
| Reparto 2026 | **China ≈47.000 M · North America ≈16.000 M** | Gartner | Pronóstico |
| *Geopatriation*, base 2025 | **<5 % de organizaciones** | Gartner | Base baja |
| Gasto IA EMEA 2026 | **319.000 M USD (+19,2 %)** | IDC | **No es del plano**: es IA en general |
| Objetivo UE de usuarios de colaboración abierta | **30 M para 2030** | Estrategia OSS de la Comisión | **Objetivo político, no mercado** |
| Marco UE de nube soberana | **hasta 180 M EUR / 6 años** | Comisión (abril 2026) | Adjudicación única |
| openDesk | **≈200.000 usuarios**, +40.000 en ~10 meses | heise vía socio | **Cita de segunda mano** |
| La Suite numérique | **objetivo 500.000 puestos para 2027**; ~40.000 probando (abr. 2026) | un solo medio | 🔴 **Fuente única** |
| Brasil, soberanía digital | **48.º de 80** | Foro BRICS vía Serpro | Metodología no vista |
| Software Público Brasileiro | **81 piezas catalogadas** | Serpro | **No auditable desde aquí** |

📌 **El resultado de mercado del pase, y es un cociente, no un tamaño:** el programa de puesto de
trabajo soberano con **200.000 usuarios contratados** y un **marco de 7 años con el ejército alemán**
tiene una capa agéntica de **1 estrella**; el editor soberano de **17.028★** tiene **cuatro
servidores MCP de 0★**. ⇒ **La desproporción entre despliegue y capa agéntica en este plano es de
tres a cinco órdenes de magnitud, y es la más grande registrada en 34 pases.**

## Regional-insert pointer — pase 34

**Medido DESPUÉS de mis cuatro inserciones**, para que el pase 35 no tenga que recontar:

| Región | Cabecera canónica (línea) | Fin de región | **El pase 35 inserta DESPUÉS de la línea** |
|---|---|---|---|
| **North America** | 206 | 1254 | **1254** |
| **EMEA** | 1255 | 2593 | **2593** |
| **APAC** | 2594 | 3753 | **3753** |
| **LATAM** | 3754 | 5089 | **5089** |
| `## Posicionamiento Globant` | 5090 | — | — |

⚠️ **Las fronteras son las cabeceras PLANAS `^### (North America|EMEA|APAC|LATAM)\s*$`, y ese patrón
TAMBIÉN empata bloques de pases posteriores: LAS CANÓNICAS SON LAS CUATRO PRIMERAS COINCIDENCIAS.**
📌 **Verificado tras insertar: exactamente UN `## Opportunities by region` (línea 204), las cuatro
cabeceras de región en orden, y mis cuatro bloques DENTRO de su propia región** (NA 1193 ∈ 206-1254 ·
EMEA 2457 ∈ 1255-2593 · APAC 3692 ∈ 2594-3753 · LATAM 5012 ∈ 3754-5089). **Inserté de abajo arriba y
afirmé la cabecera SIGUIENTE esperada en los cuatro puntos: 4 de 4 aserciones pasaron, en código, y
el script aborta si falla una.** 🟢 **Mejora sobre el puntero del pase 33: además de las fronteras,
afirmé `len(flat[:4]) == [206,1193,2395,3493]` ANTES de tocar el fichero, de modo que un fichero
movido por otro pase habría detenido la escritura en vez de corromperla.**

## Citability & gaps — addendum del pase 34 (2026-12-10): **6 brechas, `G34-1..G34-6`, contiguas**

🔴 **NO CITABLE A CLIENTE, EXPLÍCITAMENTE.**

| ID | Brecha declarada |
|---|---|
| `G34-1` | **No quedó medido ningún requisito federal o estatal norteamericano** de soberanía aplicable a software. No afirmar que FedRAMP/GovCloud cubren este plano |
| `G34-2` | EMEA de este pase es **Alemania + Francia + marco UE**. Países Bajos, Suiza, Oriente Medio y África: sin medir |
| `G34-3` | **Suministro abierto chino: sin medir**, y China es el mayor gastador del mundo (≈47.000 M USD). Habría requerido consultas en chino y forjas fuera de GitHub (Gitee), inalcanzables desde este entorno. **Limitación mía, no ausencia del mundo** |
| `G34-4` | Japón, Australia y el sudeste asiático salvo Vietnam: sin medir |
| `G34-5` | **El suministro LATAM fuera de GitHub no fue medido**: `softwarepublico.gov.br` (81 piezas) no resuelve desde este entorno. El cero regional es un cero **de GitHub** |
| `G34-6` | México, Argentina y Colombia: sin medir en este plano |

🔵 **Y una brecha de método que vale más que las seis:** **openDesk (~200.000 usuarios) y el
Software Público Brasileiro (81 piezas) están los dos FUERA de GitHub y los dos fuera del alcance de
red de este entorno.** Cualquier conclusión de esta KB sobre «cuánto suministro abierto tiene un
plano» mide **suministro abierto visible en GitHub**. En este plano concreto esa diferencia no es un
matiz: **es la mayoría del mundo real.**

## Market size — addendum del pase 35 (2026-12-11): **el plano NO EXISTE como categoría de informe, y los únicos números que publico son de tercero o autodeclarados — por eso no doy un tamaño**

🔴 **DECLINO publicar un tamaño de mercado para este plano, y digo por qué.** Busqué y **no existe
una categoría de analista** para «cumplimiento de reserva de derechos para minería de textos». Lo
que hay son tres cosas distintas que **no se deben sumar ni presentar como el mercado del plano**:

| Dato | Fuente | Grado |
|---|---|---|
| North America IA: **254,86 B USD → 1,36 T USD**, CAGR **27 %** 2026-2031 | MarketsandMarkets | 🔴 **Vendedor, e INCOHERENTE CONSIGO MISMO**: otra página del mismo proveedor da una base 2026 de **≈602,12 B USD**. **Dos cifras del mismo vendedor que no se tocan ⇒ no usable** |
| **LATAM = 1,12 %** del gasto mundial en IA (2025) | Thomson Reuters | 🟠 Tercero, cifra única, no verificada por mí |
| **«más de 1.500» publicadores** apoyando RSL (06-2026) | promotores de RSL | 🔴 **Autodeclarada por la parte interesada** |
| **27 %** de firmas de servicios financieros EMEA ya usan IA para cumplimiento/vigilancia | encuesta citada en prensa sectorial | 🟠 Encuesta, metodología no vista |

📌 **Lo que sí es un número duro de este pase, y es de primera mano: la OFERTA.**
**24.759★** en la capa que bloquea · **10.512★** en la que declara · **41★** en los dos formatos que
el regulador señala · **`total_count = 0`** en la que acredita. 🟢 **Medido por mí, con la consulta
escrita y reproducible.** **Es un número de suministro, no de demanda, y lo etiqueto como tal.**

🔵 **Y la lectura comercial que sí aguanta sin cifra de mercado:** el deber es **del proveedor del
modelo** (art. 53(1)(c)), pero **el artefacto lo emite el dueño del contenido**. ⇒ **Hay dos
compradores distintos para la misma ingeniería**, y el segundo (publicadores, medios, editoriales,
cualquier cliente con corpus propio) **no está en ningún informe de «mercado de IA»**.

## Regional-insert pointer — pase 35

**Medido DESPUÉS de mis cuatro inserciones**, para que el pase 36 no tenga que recontar:

| Región | Cabecera canónica (línea) | Fin de región | **El pase 36 inserta DESPUÉS de la línea** |
|---|---|---|---|
| **North America** | 206 | 1283 | **1283** |
| **EMEA** | 1284 | 2655 | **2655** |
| **APAC** | 2656 | 3847 | **3847** |
| **LATAM** | 3848 | 5223 | **5223** |
| `## Posicionamiento Globant` | 5224 | — | — |

⚠️ **Las fronteras son las cabeceras PLANAS `^### (North America|EMEA|APAC|LATAM)\s*$`, y ese patrón
TAMBIÉN empataría bloques de pases posteriores: LAS CANÓNICAS SON LAS CUATRO PRIMERAS
COINCIDENCIAS.** En este fichero hay **exactamente 4**, porque los bloques por pase anidan **debajo**
como `####`/`#####`. **MANTENERLO ASÍ.**

📌 **Verificado tras insertar, en código, con el script abortando si falla una aserción:**
exactamente **UN** `## Opportunities by region` (línea 204) · las cuatro cabeceras en orden ·
**mis cuatro bloques DENTRO de su propia región** (NA 1255 ∈ 206-1283 · EMEA 2623 ∈ 1284-2655 ·
APAC 3816 ∈ 2656-3847 · LATAM 5184 ∈ 3848-5223) · **censo 1/1/1/1** · y **el título de cada bloque
nombra su propia región** (aserción nueva de este pase: evita el fallo en que el bloque cae en la
región correcta con el texto de otra). Inserté **de abajo arriba** afirmando el **TEXTO de la
cabecera siguiente** en los cuatro puntos: **4 de 4.**

⚠️ **TODOS ESTOS NÚMEROS SON CUENTAS `wc -l`.** `read().split('\n')` devuelve **un elemento MÁS**
que `wc -l` en fichero terminado en salto de línea: inocuo al final del fichero, **pero en un ancla
regional pone el bloque en la región equivocada**. **Por eso afirmé contra el TEXTO de la cabecera,
nunca contra el número.** 🔵 **El puntero del pase 34 quedó obsoleto en el instante de mi primera
inserción (publicaba NA 1254 / EMEA 2593 / APAC 3753 / LATAM 5089): re-derívanse SIEMPRE.**

## Citability & gaps — addendum del pase 35 (2026-12-11): **12 brechas, `G35-1..G35-12`, contiguas**

🔴 **NO CITABLE A CLIENTE, EXPLÍCITAMENTE.**

| ID | Brecha declarada |
|---|---|
| `G35-1` | 🔴 **NINGÚN TEXTO NORMATIVO PRIMARIO LEÍDO — DUODÉCIMO PASE CONSECUTIVO.** Intenté `rfc-editor.org` para el **RFC 9309** y el entorno responde que **el host está fuera de los dominios permitidos de la sesión**. **Es la POLÍTICA DE RED del entorno, no una caída ni intermitencia: reintentar no hace nada y ampliar la lista de hosts no hace nada.** Lo que lo cierra es **UNA autorización de dominios**. **La ABNF del `product-token` la cito de conocimiento del modelo, NO leída.** Y por eso **no probé más hosts**: `travel` `G50-1` ya midió que es inútil |
| `G35-2` | 🔴 **EL TEXTO DE LA MEDIDA 1.3 DEL CÓDIGO DE BUENAS PRÁCTICAS NO FUE LEÍDO, y las fuentes secundarias SE CONTRADICEN**: una dice que `robots.txt`/RFC 9309 es el **único** protocolo nombrado; Freshfields dice que se extiende a *«other appropriate machine-readable protocols»*. **ES EL DESCONOCIDO DE MAYOR VALOR COMERCIAL DEL PASE: de esa frase depende si TDMRep, aipref y RSL cuentan o no cuentan** |
| `G35-3` | Texto del **art. 53(1)(c) del AI Act** y del **art. 4(3) de la Directiva 2019/790**: no leídos de primera mano |
| `G35-4` | Una sentencia alemana de **12-2025** sobre legibilidad por máquina aparece en **un solo blog secundario**. **NO LA USO** y no la cuento como hecho |
| `G35-5` | **Japón art. 30-4: sólo fuentes secundarias** (boletín de firma 11-2026, guía Chambers 2026), concordantes entre sí. El texto legal no fue leído |
| `G35-6` | **Brasil PL 2338/2023: arts. 63 y 65 no leídos de primera mano**, y es un **PROYECTO en la Cámara**, no ley. No presentarlo como vigente |
| `G35-7` | **No existe categoría de mercado para este plano.** Declino dar tamaño. Las cifras de `MarketsandMarkets` son **incoherentes entre páginas del propio vendedor**; el respaldo de Cloudflare/Akamai a RSL es **secundario y no verificado** |
| `G35-8` | 🟠 **ÁFRICA Y ORIENTE MEDIO: PRIMER HALLAZGO EN DOCE PASES, PERO SIN ANALIZAR.** Encontré **`Bayanat-Labs/arabic-web-rights-census`** (Apache-2.0, **11.358 B / `cfc7749b96f6`**, 0★) — un censo de derechos de la web en árabe, exactamente del plano. **Leí su licencia y NO su contenido.** **UNMEASURED, no ausente** — y es una mejora estricta sobre la ausencia total de `travel` `G50-9` |
| `G35-9` | **China no medida**: habría requerido consultas en chino y forjas fuera de GitHub (Gitee), inalcanzables desde este entorno. **Limitación mía, no ausencia del mundo** |
| `G35-10` | **`TecharoHQ/iocaine` quedó MUERTO-O-PRIVADO** y el control inventado dio lo mismo ⇒ **no afirmo que no exista** |
| `G35-11` | 🔴 **INTERPRETACIÓN NO VERIFICADA:** que un `product-token` mal formado sea **jurídicamente inoperante** es una inferencia mía. **La MEDIDA (25 tokens con caracteres fuera de `[A-Za-z_-]`) no depende de ella; la CONSECUENCIA JURÍDICA sí** |
| `G35-12` | ⛔ **NO MEDÍ CONDUCTA, SÓLO OFERTA DE SOFTWARE.** No sé si algún proveedor de GPAI respeta de hecho `robots.txt`, TDMRep, aipref, RSL o `llms.txt`. **Todo este pase mide el SUMINISTRO, no el cumplimiento real** |

🔵 **Y la brecha de método que vale más que las doce:** **este pase midió un deber cuyo
destinatario (el proveedor del modelo) NO es quien despliega el artefacto (el dueño del
contenido).** Toda conclusión de tipo «el plano tiene/no tiene suministro» mide **suministro visible
en GitHub para el lado que EMITE la señal**. **Del lado que debe OBEDECERLA no hay nada observable
en código abierto, por construcción: los modelos de propósito general grandes no publican su
rastreador.** **Esa asimetría no es una laguna de mi búsqueda — es una propiedad del plano, y
conviene decírsela al cliente antes de que la descubra solo.**

## Market size — addendum del pase 36 (2026-12-11): **el plano no existe como categoría de informe, y el mercado adyacente se dispersa 5,0× EN EL MISMO AÑO BASE — por eso no doy un tamaño**

### 🔵 Lo que SÍ hay, con su dueño y su reserva

**Ninguna** de las seis casas que consulté desglosa el gasto en **ensayo y certificación de
conformidad de ciberseguridad de dispositivo**, que es el objeto de este plano. Lo que publican es
el adyacente «IoT security», y **para el mismo año base 2026**:

| Casa | 2026 (USD) | Horizonte publicado |
|---|---|---|
| **Mordor Intelligence** | **11,66 MM** | 47,33 MM en 2031 |
| **The Business Research Company** | **14,86 MM** | 45,11 MM en 2030 (CAGR 32,0 %) |
| **Coherent Market Insights** | **35,25 MM** | 112,96 MM en 2033 |
| **Grand View Research** | **53,3 MM** | 141,8 MM en 2030 (CAGR 26,8 %) |
| **Fortune Business Insights** | **58,35 MM** | 425,70 MM en 2034 (CAGR 28,2 %) |

🔴🔴 **Dispersión de 5,0× entre la menor y la mayor, en el MISMO año base**, porque cada casa define
«IoT security» con un alcance distinto (dispositivo, red, plataforma, servicios). 📌 **CÍTESE EL
RANGO CON SU ALCANCE, O NADA.** Es la misma patología que `travel` pasada 51 midió en el turismo de
buceo (>20×) y que esta KB midió en garantía de edad (4,09×): **ya es una regularidad de la flota,
no una anomalía de un sector.**

⚠️ **El único segmento acotado que encontré, *IoT certificate lifecycle management*, da 1,67 MM USD
(2026) y NO ES ESTE PLANO** (gestiona certificados criptográficos de dispositivo, no conformidad
regulatoria). **No usarlo como proxy.**

### 💡 Contables primarios y de primera mano (úsense en vez de un pronóstico)

Cuando no hay TAM, los números que sí sirven son recuentos y relojes, y estos son **de primera mano
o de fuente nombrada**:

- 🟢 **Censo abierto, medido por mí hoy:** `firmware analysis` **1.351** repos · `EN 18031` **13** ·
  `FCC cyber trust mark IoT label` **0**. **Cociente análisis:evidencia ≈ 104×.**
- 🔵 **Adopción de etiqueta, APAC:** **870** productos con etiqueta CLS (Singapur, mediados de
  02-2026) y **más de 1.500** modelos con JC-STAR STAR-1 (Japón, 07-2026). **Son los dos únicos
  recuentos de adopción publicados de todo el plano.**
- 🔵 **Incumplimiento, Reino Unido:** **82** productos evaluados por la OPSS en su primer año,
  **75 %** de los en ámbito deficientes, **0** acciones PSTI en sus informes hasta 03-2026, y
  **14 de 117** fabricantes publicando *statement of compliance* (comprobado 2026-10-23).
- 🔵 **Sanción máxima, Reino Unido:** **10 M£ o 4 %** de facturación mundial, más **20.000 £/día**
  por infracción continuada.
- 🔵 **Reloj abierto, Estados Unidos:** comentarios **2026-12-23**, réplicas **2027-01-07**.

📌 **Para una propuesta: el número que mueve a un comité no es el TAM del sector, es el 75 % de
incumplimiento británico junto al techo de 10 M£.** Los dos son de fuente nombrada y ninguno
requiere un pronóstico.

## Regional-insert pointer — pase 36

**Medido DESPUÉS de mis cuatro inserciones**, para que el pase 37 no tenga que recontar:

| Región | Cabecera canónica (línea) | Fin de región | **El pase 37 inserta DESPUÉS de la línea** |
|---|---|---|---|
| **North America** | 206 | 1320 | **1320** |
| **EMEA** | 1321 | 2750 | **2750** |
| **APAC** | 2751 | 3990 | **3990** |
| **LATAM** | 3991 | 5417 | **5417** |
| `## Posicionamiento Globant` | 5418 | — | — |

⚠️ **Las fronteras son las cabeceras PLANAS `^### (North America|EMEA|APAC|LATAM)\s*$`. En este
fichero hay EXACTAMENTE 4**, porque los bloques por pase anidan debajo como `####`. **MANTENERLO ASÍ.**

📌 **Verificado tras insertar, en código, con aserciones que abortan:** exactamente **UN**
`## Opportunities by region` (línea **204**) · las cuatro cabeceras en orden
(**206 < 1321 < 2751 < 3991 < 5418**) · **mis cuatro bloques DENTRO de su propia región**, cada uno
confirmado **caminando HACIA ARRIBA** hasta su cabecera: **NA 1284 → North America · EMEA 2693 →
EMEA · APAC 3943 → APAC · LATAM 5367 → LATAM, 4 de 4** · y **el título de cada bloque nombra su
propia región** (aserción heredada del pase 35, mantenida). Inserté **de abajo arriba** afirmando
el **TEXTO** de la cabecera siguiente, nunca su número.

⚠️ **Sigue vigente la advertencia del pase 35: `read().split('\n')` devuelve un elemento MÁS que
`wc -l`.** Por eso toda ancla de este pase se afirmó contra el **TEXTO** de la cabecera. 🔵 **El
puntero del pase 35 quedó obsoleto en mi primera inserción; éste lo reemplaza.**

## Citability & gaps — addendum del pase 36 (2026-12-11): **12 brechas, `G36-1..G36-12`, contiguas**

📌 **La tabla completa de las 12 brechas vive en `intel/trends.md`, al final del pase 36, junto con
los grados de fuente.** No la duplico aquí a propósito: doce filas en dos ficheros se desincronizan
al primer cambio. Lo que sí fijo aquí son **las tres que condicionan una cotización**:

- 🔴🔴 **`G36-1` — NINGUNA fuente primaria alcanzable en las cuatro regiones.** `eur-lex.europa.eu`,
  `www.fcc.gov`, `www.imda.gov.sg` e `www.ipa.go.jp` dan **403 `connect_rejected`** por `curl` y
  **ENOTFOUND** por WebFetch. **Decimotercera pasada consecutiva de la flota.** ⇒ **TODA fecha,
  artículo, cláusula, nivel y umbral de este pase es SECUNDARIO.** ⚠️ **Y este pase añade por qué el
  control no salva el método: el host inventado devuelve EXACTAMENTE el mismo 403 que los cuatro
  reales** (`T36-1`), así que `curl` **no prueba** que una fuente primaria exista.
- 🔴 **`G36-3` — el presunto Reglamento Delegado (UE) 2026/339** que derogaría el acto RED **no se
  pudo confirmar**, y las fuentes discrepan sobre si el régimen RED sigue vigente hasta el
  **2027-12-11** (aplicación plena del CRA). **ES LA PREGUNTA EMEA DE MÁS VALOR PARA EL PASE 37.**
- 🔴 **`G36-6` — no hay gasto publicado en ensayo/certificación** por ninguna de las 6 casas, y el
  adyacente se dispersa **5,0×**. ⇒ **Sin TAM del plano.**

🔵 **Y las dos que acotan el alcance geográfico de lo que se puede prometer:** **`G36-2`** China no
medida (APAC se sostiene sobre SG + JP + IN) y **`G36-9`** África subsahariana y Oriente Medio no
alcanzados, **decimotercera pasada consecutiva**.

## Market size — addendum del pase 37 (2026-12-12): **el plano no tiene mercado propio, y el adyacente mide el DOCUMENTO en vez del NOMBRE**

🔴 **No hay cifra de mercado de la identidad del componente de software, y no la voy a inventar
(`G37-10`).** Lo que existe son informes de «SBOM tools», «SCA» y «software supply chain security»,
y **todos miden el DOCUMENTO (el SBOM) o el ESCÁNER, no el IDENTIFICADOR**. ⇒ **Un informe de
mercado de SBOM no dimensiona este plano: dimensiona la capa que ya está resuelta y regalada por
doce plataformas Apache-2.0 con 91.011★ sumadas.**

📌 **Los números que SÍ puedo defender, porque los medí yo hoy, y son los que mueven un comité:**

| Número medido | Valor | Por qué mueve una decisión |
|---|---|---|
| ★ del tier que **escanea** | **91.011** (n=12, permisivo) | La capa que el cliente cree que tiene que comprar **ya es gratis** |
| ★ del repo del **estándar formal del identificador** | 🥇 **2** (`Ecma-TC54/ECMA-427`) | **Cuatro órdenes y medio de magnitud** entre lo que se usa y lo que se normaliza |
| Repos dedicados al **defecto central** | **1**, con **0★** y **sin licencia** | El problema del que depende todo el cumplimiento **no tiene substrato comercializable** |
| Registros CVE **sin CPE** en el atraso del NVD | **>30.000** (mar. 2025, secundaria) | El identificador heredado **no empareja**, y es cuantificable |
| Desfase entre el deber de **notificar** (2026-09-11) y el de **inventariar** (2027-12-11) en EMEA | **15 meses** | **El cliente ya tiene la obligación de responder sin la de tener con qué** |

🔵 **La lectura comercial que aguanta sin cifra de mercado:** **el comprador no paga por un SBOM
—eso lo genera `syft` gratis— paga por la LISTA DE LO QUE SU SBOM NO PUEDE PROBAR.** Ese entregable
no lo produce ninguna de las doce plataformas, y **es el único que tiene las cuatro regiones dentro**:
en EMEA se justifica por el art. 14, en Norteamérica por la cláusula de contratación, en APAC por el
expediente co-sellado, y en LATAM por la exportación. ⚠️ **Y el número que NO hay que llevar a una
reunión es el recuento de campos de los mínimos de CISA: las secundarias se contradicen
(`G37-5`).**

## Regional-insert pointer — pase 37

**Medido DESPUÉS de mis cuatro inserciones**, para que el pase 38 no tenga que recontar:

| Región | Cabecera canónica (línea) | **El pase 38 inserta DESPUÉS de la línea** |
|---|---|---|
| **North America** | 206 | **1367** |
| **EMEA** | 1368 | **2841** |
| **APAC** | 2842 | **4122** |
| **LATAM** | 4123 | **5589** |
| `## Posicionamiento Globant` | 5590 | — |

⚠️ **Las fronteras son las cabeceras PLANAS `^### (North America|EMEA|APAC|LATAM)\s*$`. En este
fichero hay EXACTAMENTE 4**, porque los bloques por pase anidan debajo como `####`. **MANTENERLO ASÍ.**

📌 **Verificado tras insertar, en código, con aserciones que abortan:** exactamente **UN**
`## Opportunities by region` · las cuatro cabeceras en orden (**206 < 1368 < 2842 < 4123 < 5590**) ·
**censo 1/1/1/1**, cada bloque confirmado **caminando HACIA ARRIBA** hasta su cabecera de región ·
y **el título de cada bloque nombra su propia región** (aserción heredada del pase 35, mantenida).
Inserté **de abajo arriba** afirmando el **TEXTO** de la cabecera siguiente, nunca su número: **4 de 4.**

✅ **Y esta vez el puntero heredado ACERTÓ:** el pase 36 publicó 1320 / 2750 / 3990 / 5417 y mi
re-derivación dio **exactamente esos cuatro números**. ⚠️ **Re-derivar de todos modos:** el pase 51
de `travel` publicó punteros con errores de 2, 1, 2, 3 y 46 líneas. **Un acierto no es una garantía.**
⚠️ **Sigue vigente: `read().split('\n')` devuelve un elemento MÁS que `wc -l`.**

## Citability & gaps — addendum del pase 37 (2026-12-12): **10 brechas, `G37-1..G37-10`, contiguas**

📌 **La tabla completa de las 10 brechas y los grados de fuente viven en `intel/trends.md`, al final
del pase 37.** No la duplico: diez filas en dos ficheros se desincronizan al primer cambio. Lo que
fijo aquí son **las tres que condicionan una cotización**:

- 🔴🔴 **`G37-1` — CERO FUENTES PRIMARIAS, DECIMOCUARTO PASE CONSECUTIVO.** Cinco hosts probados
  (`www.cisa.gov`, `media.defense.gov`, `ecma-international.org`, `eur-lex.europa.eu`, `tc54.org`):
  **403 `connect_rejected` por `curl`, ENOTFOUND por WebFetch.** ⚠️ **Y el control de host inventado
  dio el MISMO 403** (tercera confirmación de `T36-1`). ⇒ **TODA fecha, edición, artículo y precio
  de este pase es SECUNDARIO.** Lo que lo cierra es **una autorización de dominios**, no reintentar.
- 🔴 **`G37-6` — NO SÉ SI LOS «2026 Minimum Elements» DE CISA NOMBRAN UN FORMATO O UN IDENTIFICADOR
  CONCRETO.** Es **la pregunta de más valor comercial del pase**, porque de ella depende si purl,
  CPE o SWID cuentan en Norteamérica, y **es la pregunta que el pase 38 debería atacar primero.**
- 🔴 **`G37-10` — sin tamaño de mercado del plano.** Ver el addendum de arriba: lo adyacente mide el
  documento, no el nombre. **Cualquier cifra sería inventada.**

🔵 **Y las dos que acotan el alcance geográfico de lo que se puede prometer:** **`G37-8`** China no
medida (APAC se sostiene sobre JP + SG + IN, **con ingeniería china de primer nivel en el plano sin
régimen medido**) y **`G37-9`** África subsahariana y Oriente Medio no alcanzados, **decimocuarto
pase consecutivo**.

## Market size — addendum del pase 38 (2026-12-12): **el plano NO tiene mercado propio medible, y lo que sí tiene es un contable primario que vale más que cualquier pronóstico**

🔴 **No doy un tamaño de mercado, y es una decisión, no un olvido.** Octavo pase consecutivo de esta
KB en que el plano no existe como categoría de informe: lo que se vende bajo «e-invoicing market»
mezcla software de cumplimiento, redes de intercambio, OCR de facturas y automatización de cuentas
por pagar, que son cuatro compras distintas con cuatro compradores distintos.

### 🔵 Lo que SÍ hay, con su dueño y su reserva

- **`IDC MarketScape: Worldwide Compliant E-Invoicing Solutions 2026 Vendor Assessment`** — existe y
  nombra líderes (una fuente secundaria cita a **Comarch** entre ellos, operando en **KSeF** polaco
  y **Chorus Pro** francés). ⚠️ **Es un cuadrante de PROVEEDORES, no un tamaño de mercado, y es de
  pago. Citarlo como «el mercado vale X» es un error de categoría.**
- **Cifras de exactitud de extracción, todas de origen comercial y NO verificadas
  independientemente**, y en conflicto entre sí: **95–99%** de exactitud en campos de cabecera y
  **~70–85%** de procesamiento directo según una fuente; **60–70%** de techo de extracción
  automática para OCR genérico según otra. ⇒ **Rango de 1,6× sobre la misma métrica: úsese como
  rango o no se use.**
- **Penetración de dato estructurado en EEUU: ~25%** del volumen de facturas (fuente secundaria).
  **Es el número más útil del addendum** porque convierte la ausencia de mandato en una cifra.

### 💡 Contables primarios y de primera mano (úsense en vez de un pronóstico)

🥇 **El mejor contable de este plano es el CALENDARIO LEGAL, porque es público, fechado y no admite
opinión:** Bélgica 2026-01-01 · Francia 2026-09-01 y 2027-09 · Alemania 2027-01 y 2028-01 · ViDA
2030-07-01 · Singapur 2028-04 → 2031-04 · **Brasil, cinco oleadas CBS/IBS entre 2026-08-03 y
2027-01-01**. ⇒ **Un plan de ingresos por región se construye sobre fechas de obligación y censo de
obligados, no sobre un CAGR.**

🥇 **Y el segundo contable es propio y reproducible: el censo de código por región**, que mide dónde
hay substrato que adoptar y dónde hay que construir — `nota fiscal` **1.816** · `KSeF` 839 ·
`peppol` **822** · `xrechnung` **784** · `myinvois` **86** · 🔴 **`DBNAlliance` 4**. **Doscientas
veces de diferencia entre la región con más deber y la que no tiene mandato federal.**

## Regional-insert pointer — pase 39

**Medido DESPUÉS de mis cuatro inserciones**, para que el pase 39 no tenga que recontar:

| Región | Cabecera canónica (línea) | **El pase 39 inserta DESPUÉS de la línea** |
|---|---|---|
| **North America** | 206 | **1400** |
| **EMEA** | 1401 | **2911** |
| **APAC** | 2912 | **4226** |
| **LATAM** | 4227 | **5731** |
| `## Posicionamiento Globant` | 5732 | — |

⚠️ **Las fronteras son las cabeceras PLANAS `^### (North America|EMEA|APAC|LATAM)\s*$`. En este
fichero hay EXACTAMENTE 4**, porque los bloques por pase anidan debajo como `####`. **MANTENERLO ASÍ.**

📌 **Verificado tras insertar, en código, con aserciones que abortan:** exactamente **UN**
`## Opportunities by region` (línea 204) · las cuatro cabeceras en orden
(**206 < 1401 < 2912 < 4227 < 5732**) · **censo 1/1/1/1**, cada bloque confirmado **caminando HACIA
ARRIBA** hasta su cabecera de región · y **el título de cada bloque nombra su propia región**.
Inserté **de abajo arriba** afirmando el **TEXTO** de la cabecera siguiente, nunca su número: **4/4**.

✅ **El puntero heredado del pase 37 ACERTÓ EXACTO (1367 / 2841 / 4122 / 5589 re-derivados dan los
mismos cuatro números), segundo pase consecutivo.** ⚠️ **Re-derivé de todos modos, y hay que seguir
haciéndolo: el pase 51 de `travel` publicó punteros desviados 2, 1, 2, 3 y 46 líneas. Un acierto no
es una garantía.**

🥇 **Y una aserción heredada del pase 35 que ESTE pase demostró que no es decorativa: «el título de
cada bloque nombra su propia región» ABORTÓ mi primera inserción**, porque había titulado el bloque
de Norteamérica **«Norteamérica»** mientras la cabecera canónica dice **`North America`**. **La
escritura es todo-o-nada, así que el fichero quedó intacto y lo corregí antes de tocar nada.**
⇒ 📌 **EL VOCABULARIO DE REGIÓN ES CERRADO Y EN INGLÉS INCLUSO EN UNA KB QUE ESCRIBE EN ESPAÑOL:
`North America`, no `Norteamérica`. El país va en la prosa; la región, en el campo.**
⚠️ **Sigue vigente: `read().split('\n')` devuelve un elemento MÁS que `wc -l`.**

## Citability & gaps — addendum del pase 38 (2026-12-12): **10 brechas, `G38-1..G38-10`, contiguas**

📌 **La tabla completa de las 10 brechas y los grados de fuente viven en `intel/trends.md`, al final
del pase 38.** Lo que importa para citar desde este fichero:

- 🔴 **`G38-1`: NINGUNA fuente primaria alcanzada, 15.ª pasada consecutiva de la flota.** 5 de 5
  hosts rechazados (`eur-lex.europa.eu`, `www.gov.br`, `www.sat.gob.mx`, `www.iso.org`,
  `ec.europa.eu`) con **HTTP 000 / `connect_rejected, 403`**. ⇒ **TODA fecha de mandato de este
  addendum es SECUNDARIA con fuente nombrada.** No se re-sondearon hosts ya bloqueados.
- ⚠️ **`G38-2`: la fecha de arranque de NF-e no se puede fijar** (2005 / 2006 / 2008) ni la de CFDI
  (2014 / 2010). **Registrado como conflicto y NO promediado.** La afirmación que SÍ se sostiene es
  comparativa: **ninguna otra región tiene un mandato B2B anterior al de Brasil.**
- ⚠️ **`G38-5`: Malasia se contradice** entre 2026-01-01, aplazamiento a 2028 y exención permanente
  por debajo de RM 1 M. **No usar la fase 4 malaya como hito de plan sin confirmar con LHDN.**
- ⚠️ **`G38-7`: el origen regional de los repos NO se midió**, así que **este addendum no hace
  ninguna afirmación de autoría por región**: la columna de país de la capa 4 es por **formato que
  implementa**, no por domicilio del autor.
- ⚠️ **`G38-8`: no hay cifra de mercado del plano** — es la razón de que este addendum ofrezca
  calendario y censo en lugar de un tamaño.
- ⚠️ **`G38-9`: África subsahariana y Oriente Medio no alcanzados**, aunque las fuentes nombran
  **Arabia Saudí** entre los países de modelo *clearance*. **Hereda `G53-10` de `travel` y lo digo
  en vez de callarlo.**

## Market size — addendum del pase 39 (2026-12-13): **el plano NO tiene mercado propio, su adyacente SÍ es una categoría de informe — y eso refuta mi propia predicción**

🔴 **`P39-9` falló aquí, y lo digo antes de los números:** predije que **no existiría ninguna
categoría de informe**. Existe: *functional safety market* tiene **al menos cuatro informes de
pago** (Mordor Intelligence, Straits Research, GII Research y otros) con horizontes 2026-2031 /
2026-2032 / 2034. ⇒ 📌 **Diecisiete pases diciendo «no hay categoría» no autorizan a predecir que
nunca la habrá: la ausencia de categoría es una MEDICIÓN POR PLANO, no una ley.**

### 🔴 Lo que NO publico, y por qué (`G39-8`)

**No doy una cifra de tamaño del mercado de *functional safety*.** Los cuatro informes son de pago,
no los compré y no leí su metodología. **Publicar una cifra de portada sin su metodología es
exactamente lo que esta KB prohíbe**, y el pase 32 midió que estos adyacentes se dispersan ≥3× en el
mismo año base. **El hueco queda declarado, no disimulado.**

### 💡 Contables primarios y de primera mano (medidos por mí en GitHub el 2026-12-13, modo BARE)

Éstos sí son citables, porque los medí:

| Contable | Valor | Cómo se midió |
|---|---|---|
| **Tier de EXPEDIENTE del Reglamento** | **20 repos** | Unión de frase (`"machinery regulation"` 13, `"machinery directive"` 4) y número (`2023/1230` 37), **verificado fila por fila** |
| **Techo del tier de expediente** | **9★** (`omxnt/openconformity`, EUPL-1.2) | API, ordenado por estrellas |
| **Repos del tier a CERO estrellas** | **19 de 20** | API |
| **Creados en los 13 primeros días de 2026-12** | **7** (contra **2** en todo 2024–2025) | `created_at` |
| **Creados el mismo día 2026-12-11 (T−6 semanas)** | **4**, de 4 propietarios y 4 estados de licencia | `created_at` |
| **Techo de la capa de EJECUCIÓN** | **1.588★** (`OpenPLC_v3`, GPL-3.0) | API |
| **Techo de la capa de CÁLCULO** | **246★** (`robotics-skills-suite`, MIT) | API |
| **Repos en todo GitHub bajo `iso13849`** | **5** | API |
| **Tasa de licencia del plano** | **54,1%** (59/109); estricta **43,1%** | Población limpia deduplicada por nombre |
| **Tasa de licencia del sub-tier de expediente** | **50,0%** (10/20); estricta **40,0%** | 10 de 20 sin licencia ninguna |
| **Tier norteamericano** | **≤5 filas, techo 0★** | `"ANSI B11"` 1 · `"NFPA 79"` 4 |
| **Tier LATAM (NR-12)** | **6 filas, techo 1★** | Sondas en portugués |
| **Tier APAC por sondas regionales** | **0 filas** (4 sondas, 4 ceros) | Y 1 repo APAC hallado bajo el término ALEMÁN |

### 🔵 Cifras de terceros que SÍ cito, con su dueño y su reserva

- **ARC Advisory**: Norteamérica lidera la aplicación de IA/ML en manufactura con **12%**, frente a
  **7%** en Europa y **9%** en Asia. *Reserva: encuesta de consultora; del mercado adyacente.*
- **IDC**: gasto en IA en EMEA de **319.000 M$ en 2026 (+19,2%)**, y **59%** de organizaciones con
  algún proyecto de IA descontinuado. *Reserva: vendor research.*
- **Accenture / WEF**: **56%** de las grandes organizaciones europeas aún no ha escalado una
  inversión de IA transformadora. *Reserva: comentario de consultora.*
- **Automation.com**: el uso de IA en manufactura estadounidense **se ha cuadruplicado**, con la
  reserva de la propia fuente: **87% de plantas todavía no ha dado el paso**.
- **A3**: pedidos de robot en Norteamérica **al alza moderada en el primer semestre de 2026**.

⚠️ **Ninguna de las cinco es del plano.** Son del mercado adyacente de automatización industrial y
se dan como contexto. **El número que decide este plano no es un tamaño de mercado: es una FECHA
(2027-01-20) y un TECHO (9★).**

## Regional-insert pointer — pase 40

**Medido DESPUÉS de mis cuatro inserciones**, para que el pase 40 no tenga que recontar:

| Región | Cabecera canónica (línea) | **El pase 40 inserta DESPUÉS de la línea** |
|---|---|---|
| **North America** | 206 | **1439** |
| **EMEA** | 1440 | **3018** |
| **APAC** | 3019 | **4377** |
| **LATAM** | 4378 | **5942** |
| `## Posicionamiento Globant` | 5943 | — |

⚠️ **Las fronteras son las cabeceras PLANAS `^### (North America|EMEA|APAC|LATAM)\s*$`. En este
fichero hay EXACTAMENTE 4**, porque los bloques por pase anidan debajo como `####`. **MANTENERLO ASÍ.**

🔴🔴 **LA ADVERTENCIA QUE ESTE PASE TUVO QUE APRENDER A GOLPES, Y QUE EL PUNTERO NO DABA: LA
CONVENCIÓN DE CABECERA REGIONAL NO ES `#### Pase NN`.** Es
**`#### <Tema> — <Región> (pase NN, YYYY-MM-DD)`**. Escribí los cuatro bloques con la forma
equivocada y **mi propia aserción de deriva los rechazó** (`North America: 0 bloques "#### Pase 38",
esperaba 1`), así que **el fichero quedó intacto** y los corregí antes de tocar nada.
⇒ 📌 **PARA EL PASE 40: la auditoría de deriva debe buscar el patrón
`^#### .*\(pase NN, \d{4}-\d{2}-\d{2}\)`, NO un prefijo. Y si tu bloque no encaja, el error es de tu
bloque, no de la aserción.** La escritura todo-o-nada es lo que hizo que esto costara una iteración
y no una corrupción de 940 KB.

📌 **Verificado tras insertar, en código, con aserciones que abortan:** exactamente **UN**
`## Opportunities by region` (línea 204) **como línea completa** — ⚠️ **y 7 veces como SUBCADENA
suelta, así que un `str.index()` habría corrompido el fichero** · las cuatro cabeceras en orden
(**206 < 1440 < 3019 < 4378 < 5943**) · **censo 1/1/1/1**, cada bloque confirmado **caminando HACIA
ARRIBA** sólo hasta una cabecera cuyo texto sea **EXACTAMENTE** un nombre de región · y **el título
de cada bloque nombra su propia región**. Inserté **de abajo arriba** afirmando el **TEXTO** de la
cabecera siguiente, nunca su número: **4/4**.

🔴 **El puntero heredado del pase 38 estaba DESVIADO +2 en tres de las cuatro filas** (decía APAC
2912 / LATAM 4227 / Globant 5732; lo real en HEAD era **2914 / 4229 / 5734**). Acertó NA y EMEA.
⇒ **Re-derivar SIEMPRE. Dos pases seguidos de acierto exacto no son una garantía, y éste lo
demuestra: el puntero del pase 37 acertó 4/4 y el del 38 falló 3/4.**
⚠️ **Sigue vigente: `read().split('\n')` devuelve un elemento MÁS que `wc -l`.**
⚠️ **Y el vocabulario de región es CERRADO y EN INGLÉS incluso en una KB que escribe en español:
`North America`, no `Norteamérica`.** El país va en la prosa; la región, en el campo.

## Citability & gaps — addendum del pase 39 (2026-12-13): **11 brechas, `G39-1..G39-11`, contiguas**

🔴🔴 **La brecha que condiciona todo este plano: `G39-1` — NO LEÍ EL TEXTO PRIMARIO.**
`eur-lex.europa.eu` **no resuelve en esta sesión** (fuera de los dominios de red permitidos), así
que **todo lo legal del Reglamento (UE) 2023/1230 en este fichero viene de fuentes SECUNDARIAS**:
blogs de proveedores de cumplimiento y la ficha de EUR-Lex vía buscador. **El Anexo I Parte A, la
definición de «componente de seguridad» del Art. 3 y la redacción del Art. 54 NO están verificados
contra el Diario Oficial.**

🔴 **`G39-2` — y es irónico para esta KB: no pude verificar LA FECHA.** La ficha EN da
**20/01/2027**; el **Art. 54 en francés** dice **«à partir du 14 janvier 2027»**. Una fuente
secundaria menciona una **corrección en el Diario Oficial** que no pude comprobar. **Uso 2027-01-20
por convergencia de fuentes y declaro la duda.** ⚠️ **La KB cuyo titular del pase es «la fecha crea
el tier» no ha podido leer la fecha en su fuente primaria. Antes de citar esto a un cliente, hay que
abrir el Diario Oficial.**

El registro completo `G39-1..G39-11` —con Japón/Corea/India y China sólo en fuentes secundarias
(`G39-4`, `G39-5`), la *Portaria MTE 1.758/2026* como fuente única no citable (`G39-6`), el refuso
de `git/trees` (`G39-7`), la cifra de mercado que no publico (`G39-8`), la política de no ejecutar
código de terceros por decimocuarto pase (`G39-9`), el filtrado manual de relevancia (`G39-10`) y
**México no sondeado, con LATAM sostenida por Brasil sola (`G39-11`)**— está en
`intel/trends.md`, al final del addendum del pase 39.

## Market size — addendum del pase 40 (2026-12-14): **la categoría existe, no tiene cifra autónoma, y por eso no publico ninguna**

`P40-10` predijo exactamente esto y acertó. **«Seguridad de enrutamiento» / «route security» aparece
SIEMPRE dentro de informes de seguridad de red o de protección frente a DDoS, nunca como categoría con
su propia metodología publicada.** No compré ningún informe. ⇒ **No publico tamaño de mercado de este
plano**, porque una cifra de portada sin su metodología es precisamente lo que esta KB prohíbe
(`G39-8` del pase anterior, misma política).

**Lo que SÍ se puede citar, con su fuente y su fecha, y sirve para dimensionar un encargo:**

| Magnitud | Valor | Fuente y fecha | Grado |
|---|---|---|---|
| Cobertura ROA global, IPv4 | **72,8 %** | Observatorio RPKI, Georgia Tech, instantánea **2026-11-01** | **B+** |
| Validación (ROV) global | **≈26,6 %** de redes | Diapositiva APNIC, **febrero de 2026** | **B−** |
| ASes que despliegan ROV de forma observable | **≈27 %** | Estudio NDSS 2026 (secundario) | **B−** |
| Observatorio MANRS, información de enrutamiento | **55 % «Ready» / 39 % «Lagging»** | MANRS, 2026 | **B** |
| Publicación de ASPA | 🔴 **muy por debajo del 1 % del espacio global de ASN** | MANRS / Cloudflare Radar, febrero de 2026 | **B−** |
| Repos de RPKI en GitHub | **642** (unidad: REPOSITORIOS) | `search/repositories`, 2026-12-14 | **A** |

📌 **La frase de dimensionamiento que se puede defender: «tres de cada cuatro prefijos ya están
firmados y sólo uno de cada cuatro operadores filtra; el trabajo no está en firmar, está en filtrar
sin cortar el servicio».** ⚠️ **Y el conflicto declarado: para ARIN, Georgia Tech da 56,5 % de
cobertura y Hurricane Electric 42,5 % — 14 puntos sin reconciliar** (`G40-3`).

## Regional-insert pointer — pase 40

Las cuatro inserciones regionales de este pase van **dentro** del ancla `## Opportunities by region`,
una al final de cada región, y **ninguna fuera**:

| Región | Qué dice la inserción, en una línea |
|---|---|
| **North America** | La que peor publica (ARIN 56,5 %) y mejor filtra (61,3 %); la FCC sigue en propuesta; su RIR escribió el **instalador** del validador europeo |
| **EMEA** | La que mejor publica (82,1 %); la obligación de NIS2 **no nombra instrumento**; aquí vive el mejor código del plano **y su cementerio** |
| **APAC** | Mejor publicación (80,1 %), **peor validación (13,2 %)**; su registro publica **8 demostradores y lo dice en el nombre**; Asia oriental va 60 puntos por detrás de sus vecinas |
| **LATAM** | **No se invierte** (falló `P40-4`), pero es la **única región cuyo registro mantiene un validador de producción MIT**; valida el 13,9 % |

⚠️ **Regla honrada: ni una sola sección «sólo-LATAM». Las cuatro regiones llevan cifra propia,
oportunidad propia y, donde no hay dato, la ausencia declarada con su denominador.**

### Actualización del pase 49 (2026-12-16) — **LATAM en el plano del certificado: mi P4 ACIERTA EN EL NÚMERO Y FALLA EN LA RAZÓN, y la razón es QUINTA SUBESTIMACIÓN CONSECUTIVA DE LA CAPA ESTATUTARIA DE LATAM**

🔴🔴 **Sellé: «LATAM, cota inferior = 0 repositorios NATIVOS del plano», y sellé la RAZÓN: que la
ICP-Brasil es una PKI estatal fuera de los programas de raíz, así que el deber del consorcio no la
alcanza y no hay a quién obligar. El número acierta. LA RAZÓN ES FALSA, y del modo más instructivo:**

🥇 **La Resolución CG/ICP-Brasil nº 211 (2024) AUTORIZA EXPRESAMENTE ACME.** Su texto permite que
una AC *«implemente mecanismos automatizados de gerenciamento de certificado (ACME)»* para
certificados de aplicación específica que usan URL, **condicionado a comprobar el control del
dominio y la identidad del solicitante**. ⇒ **Brasil escribió el protocolo de este plano DENTRO DE
SU REGULACIÓN ESTATAL, por iniciativa propia y sin que ningún consorcio se lo impusiera.**

📌 **Esto no es un detalle regional, es la corrección de un sesgo de flota ya diagnosticado.**
`media` p103 declaró, tras la cuarta vez, que **subestimar la capa estatutaria de LATAM ya no es un
fallo puntual sino un SESGO**. **Ésta es la quinta vez consecutiva y la más nítida, porque aquí no
fallé por no mirar: fallé por RAZONAR que un Estado no legislaría sobre un protocolo de automatización
que nadie le exigía. Lo legisló.** ⇒ **Regla operativa: para LATAM, la pregunta no es «¿hay
instrumento?» sino «¿en qué resolución está?», y hay que buscarla en portugués y castellano ANTES
de sellar la predicción, no después.**

**Lo demás que se midió, y una coincidencia que NO se presenta como causa:**
- La emisión en la **cadena V10** de ICP-Brasil **termina el 2026-12-31** — **a quince días** — y el
  modelo **deja de existir el 2029-03-02**. ⚠️ El escalón de **47 días del CA/B Forum es el
  2029-03-15**, trece días después. **Es una COINCIDENCIA de calendario y se publica como
  coincidencia: no hay evidencia de relación causal y no se insinúa ninguna.**
- El Comité Gestor aprobó la **Autoridad de Registro Electrónica** (emisión automatizada con
  validación biométrica por aplicación), limitada por la **IN ITI nº 36/2026** a certificados de
  **persona física**.
- **Cota inferior de repositorios NATIVOS del plano en LATAM: 0.** Unidad: repositorios.
  Denominador: censo de 31 verificados. **Y el control intrarregional devuelve proveedores
  brasileños que anuncian integración ACME y API REST — material COMERCIAL, no repositorio.**
  ⇒ **La ausencia es FRONTERA DE PLANO** (la región consume el protocolo, no escribe su
  implementación), **no brecha de capacidad: el mismo Estado que no publica código SÍ publica la
  norma que autoriza el protocolo.**

##### Oportunidades — plano del certificado TLS · LATAM

1. 🥇 **El entregable brasileño es el PUENTE entre dos regímenes de confianza**: el certificado
   ICP-Brasil que la Receita Federal y el expediente exigen, y el certificado de navegador que
   SC-081 obliga a renovar cada 200 días. **Son dos cadenas, dos plazos y dos automatizaciones, y la
   Resolución 211 ya dice que ACME es admisible en una de ellas.** Eso es un proyecto con base legal
   citable, no una propuesta especulativa.
2. **La fecha del 2026-12-31 de la cadena V10 es una palanca comercial inmediata**, a quince días.
3. 🔴 **Hueco declarado:** **no se localizó instrumento para México, Argentina, Chile ni Colombia.**
   Unidad: instrumentos. Denominador: una búsqueda en portugués/castellano. **Signo del error:
   NEGATIVO.** Dado que fallé la razón en Brasil por razonar en vez de buscar, **este cero se publica
   como PROBABLEMENTE FALSO y nominado para el siguiente pase.**

## Citability & gaps — addendum del pase 40 (2026-12-14)

**Las 10 brechas de este pase (`G40-1..G40-10`) están en `intel/trends.md`, contiguas y con su motivo.**
Las tres que más afectan a lo que se puede citar **desde este fichero**:

- 🔴 **`G40-1` — decimocuarto pase sin host primario.** Ni `eur-lex.europa.eu`, ni `docs.fcc.gov`, ni
  el portal de ningún RIR. **Toda la mitad jurídica de las cuatro inserciones regionales es
  SECUNDARIA**; la mitad técnica (licencias, commits, censos) es **primaria y de grado A**.
- 🔴 **`G40-2` y `G40-3` — el ROV por RIR sale de UNA diapositiva y las fuentes de cobertura se
  contradicen en ARIN por 14 puntos.** **Las RELACIONES del hallazgo 254 (quién publica y quién
  filtra) son robustas; las CIFRAS exactas, no.** Antes de ponerlas en una propuesta, verificar.
- ⚠️ **`G40-4` — publico el porcentaje del Observatorio MANRS y no su denominador**, porque no
  encontré un recuento de participantes de 2026.


## Market size — addendum del pase 41 (2026-12-14): **la categoría SÍ tiene cifra, y eso refuta mi propia predicción sellada**

`P41-10` decía: *«no hay cifra de mercado autónoma y citable para observabilidad de LLM/agentes
con metodología fechada»*. 🔴 **FALLO declarado.** La hay, y es específica del plano:

| Fuente | Cifra | Alcance | Grado |
|---|---|---|---|
| Mordor Intelligence | **1,68 B USD (2026)** | *Agent observability and governance* | **Secundario, de pago** |
| Mordor Intelligence | **Norteamérica 38,27 %** de ingresos globales | 2025 | **Secundario, de pago** |
| MarketsandMarkets | informe propio *Agentic AI Observability* | — | **Secundario, de pago** |

⚠️ **Lo que NO hago: tratarlas como conmensurables.** Son dos casas de pago con definiciones de
categoría distintas y **no pude reconciliarlas** (brecha `G41-4`). Publico la cifra **fechada y
etiquetada como secundaria**, nunca como dato primario de esta KB.

🥇 **Y lo que vale más que la cifra en una conversación de compra, porque trae denominador:**

- **1 de cada 4 agentes de IA corre SIN monitorizar** en entornos de empresa (New Relic,
  *Observability Forecast 2026*).
- **8 de cada 10 organizaciones** planean desplegar observabilidad de aplicaciones de IA en los
  próximos **12 meses** (misma fuente).
- Futurum (**n = 393** decisores): *AI observability* es prioridad **4.ª (37,4 %)** y
  *AI agent observability* **6.ª (30,9 %)** en compras.
- 🔴 **El dato que ordena la oferta: la demanda llega ANTES que el despliegue.** Futurum lo titula
  literalmente *«las empresas priorizan la observabilidad de agentes antes de haber desplegado
  agentes»*. **Se compra el instrumento antes que el objeto que mide.**

📌 **Lección de método que esto deja, y es la quinta vez seguida:** sellé «no hay cifra» y la había.
**Los fallos de este método son siempre de MAGNITUD o de EXISTENCIA DE DATO; los aciertos son
siempre de ESTRUCTURA.** Conviene seguir sellando ambas cosas, porque el fallo barato enseña.

## Regional-insert pointer — pase 41

Las cuatro inserciones regionales de este pase van **dentro** del ancla
`## Opportunities by region`, **una al final de cada región**, y **ninguna fuera**
(verificado: 4 dentro / 0 fuera, ancla exacta **1 vez**, cada inserción comprobada caminando
HACIA ARRIBA hasta su `###` de región).

| Región | Qué dice la inserción, en una línea |
|---|---|
| **North America** | **Escribe** el vocabulario: **77,9 % de 190 commits atribuibles** (Microsoft 81, Google 46); y aquí se refutó mi predicción de mercado |
| **EMEA** | **12,6 %**, sostenido **solo** por Dynatrace y Grafana; **36,6 %** de adopción (n=750) y **doce meses tarde**; el Golfo por delante de Europa; **la licencia que ninguna API sabe clasificar** |
| **APAC** | **2,1 %** de los commits pero **el único espejo regional del vocabulario**; lidera adopción (n=950) y **el 55 % ya recortó despliegues por coste** |
| **LATAM** | **0 de 190 commits**, pero el control intrarregional **dispara** (5 repos reales, 2-18★) ⇒ **frontera de estándar, no falta de capacidad**; **Perú tiene la primera ley de IA de la región** y **la ANPD brasileña ya notifica con plazo de 10 días** |

⚠️ **Regla honrada: ni una sola sección «sólo-LATAM». Las cuatro regiones llevan cifra propia,
denominador propio y oportunidad propia; y donde no hay dato, la ausencia va declarada con su
alcance.**

## Citability & gaps — addendum del pase 41 (2026-12-14): **8 brechas, `G41-1..G41-8`, contiguas**

| id | Brecha | Por qué no la cerré |
|---|---|---|
| `G41-1` | 🔴🔴 **Decimoquinto pase sin host primario de regulador**: ni `eur-lex.europa.eu`, ni el portal de la ANPD, ni `datatracker.ietf.org` fueron alcanzados | **Toda la mitad jurídica de este pase es SECUNDARIA** (AI Act, PL 2338/2023, ANPD, sandbox ASEAN). **La mitad técnica es PRIMARIA** — fechas, licencias, árboles y censos salen de `git` y de `search/code`, y es la que sostiene los titulares. **Una sola excepción de red lo daría la vuelta** |
| `G41-2` | 🔴 **El canal del correo de committer deja sin acreditar el 76,3 % del corpus** | **612 de 802 commits** son `gmail.com`, `users.noreply.github.com`, `outlook.com` o `yahoo.de`. La obligación 6 heredada de `travel` («acredita el correo, no el nombre de la organización») **es correcta pero INSUFICIENTE**: aquí sólo acredita 190. Publico todas las cuotas **sobre los atribuibles** y digo el agujero |
| `G41-3` | **Los 8.480 ficheros del censo por cadena no están clasificados uno a uno** | Clasifiqué **la cabeza de 30** y resultó mayoritariamente prosa (archivos de *trending scrapers*, notas, READMEs). **No publico una TASA de prosa** porque una cabeza de 30 no la sostiene. Publico el censo por símbolo (**51**), que sí es interpretable |
| `G41-4` | 🔴 **Las dos casas de análisis no son reconciliables** | Mordor (1,68 B USD, 2026) y MarketsandMarkets usan definiciones distintas de la categoría y **no publican metodología accesible**. Declaro el conflicto y no promedio |
| `G41-5` | 🔴 **Cero fuentes sobre marcos de observabilidad de agentes en Brasil o México** | Busqué en español y en portugués. El artículo académico sobre IA agéntica en LATAM cubre infraestructura, idioma, regulación y acceso, **no observabilidad**. **Publico el vacío con su alcance, no un proxy** |
| `G41-6` | **`block/goose` sin licencia verificada ⇒ SIN FILA** | Responde a `git ls-remote` pero **no aparece en `search/repositories`**; una fuente secundaria dice que fue donado a la **Agentic AI Foundation** de la Linux Foundation, y `org:agentic-ai-foundation` devuelve vacío. 🔴 **`curl` contra `github.com` da HTTP 403 en esta sesión**, así que no pude seguir el redirect. **Una fila sin licencia verificada es peor que una fila ausente** |
| `G41-7` | **Cero código de terceros EJECUTADO, vigésimo octavo pase consecutivo** | **Es POLÍTICA de la sesión, no olvido.** Los clones son `--filter=blob:none --no-checkout`; las licencias se leyeron por `git cat-file` y por `raw.githubusercontent.com`. **Ni un fichero de terceros se ejecutó.** No la rodeo ni la re-nomino sin permiso explícito |
| `G41-8` | **`gh api repos/*/*` y `users/*` siguen 403** | Sin cambio desde la pasada 73 de `travel` ni desde el pase 40. **Sustitutos registrados que SÍ funcionan: `search/repositories` con `repo:`/`user:`, `search/code` con `repo:`, `git ls-remote --symref`, y `raw.githubusercontent.com` para leer un fichero de texto por bytes** |

## Market size — addendum del pase 42 (2026-12-15): **la categoría SÍ tiene cifra autónoma, y su dispersión es 6,8× — casi exactamente la misma que la de la «adopción» (6,7×)**

**`P42-9` acertada: a diferencia del pase 40, esta categoría tiene cifra propia y no sólo una
categoría madre.** Pero publicarla como número único sería mentir, así que publico el **rango con
el alcance de cada fuente**, que es lo citable.

| Alcance declarado | 2025 | 2026 | Horizonte | Fuente (consultora comercial) |
|---|---|---|---|---|
| **DMARC** (autenticación) | 450 M$ | **520 M$** | 1.200 M$ (2034) | informe de mercado DMARC |
| **DMARC** (autenticación) | **1.240 M$** | — | 3.200 M$ (2035) | segundo informe |
| **Gestión DMARC** (servicio) | **1.800 M$** | — | 6.200 M$ (2034), CAGR 14,2 % | tercer informe |
| **Software DMARC** | **265 M$** | — | 608 M$ (2032) | cuarto informe |
| **Autenticación de correo** (SPF+DKIM+DMARC) | 1.500 M$ – 2.100 M$ | — | 5.800 M$ (2034) | quinto y sexto informe |
| **Seguridad del correo** (categoría MADRE) | 5.820 M$ | **6.600 M$** | 23.210 M$ (2036) | séptimo informe |

🔴 **Dispersión del valor 2025 de la MISMA categoría nominal: 265 M$ ↔ 1.800 M$ = 6,8×.**
🥇🥇 **Y el paralelismo estructural, que es el hallazgo y no una curiosidad: la «adopción de DMARC»
en Brasil se dispersa 6,7× (8,9 % ↔ 59,3 %) y el «mercado DMARC» se dispersa 6,8×. Las dos
dispersiones tienen la MISMA causa: nadie declara el alcance.** 🔧 **Por eso esta KB publica el
rango con su alcance y JAMÁS una cifra suelta: el número que elijas decide el tamaño del negocio
por un factor de siete.**

⚠️ **Todas son consultoras comerciales con método opaco. Ninguna es host primario. Son
DIRECCIONALES.** La cifra defendible en una propuesta es: **«la categoría DMARC vale en 2026 entre
0,5 y 1,2 mil millones de dólares según el alcance; la seguridad del correo que la contiene, unos
6,6 mil millones»** — con el rango explícito, nunca el punto medio.

## Regional-insert pointer — pase 42

Las cuatro inserciones regionales de este pase viven **DENTRO** del único
`^## Opportunities by region$` (línea 204), al final de cada región, y se verificaron **caminando
hacia arriba** hasta su `###` propio: **North America** (1.513) · **EMEA** (3.205) ·
**APAC** (4.680) · **LATAM** (6.375). **4/4 dentro del ancla, 0 fuera.**
🔴 **Recordatorio heredado de `travel`: la cadena `Opportunities by region` aparece como subcadena
suelta 10 veces en este fichero y el ancla exacta UNA. Anclar con `^...$`, nunca por subcadena.**

## Citability & gaps — addendum del pase 42 (2026-12-15): **6 brechas, `G42-1..G42-6`, contiguas**

- **`G42-1` — DECIMOSÉPTIMO PASE CONSECUTIVO SIN HOST PRIMARIO DE REGULADOR.** 🔴 **No se descargó
  ni el texto de la BOD 18-01 ni el de la BOD 26-04 de CISA, ni `BSI TR-03182`, ni los requisitos
  de remitente masivo de Google/Yahoo/Microsoft, ni documento alguno de MIC, NPA o METI.**
  ⇒ **La mitad LEGAL de este pase es SECUNDARIA (blogs de proveedor y resúmenes), y sólo la mitad
  TÉCNICA es primaria.** **Las 20 fechas de nacimiento, los 20 desenlaces y las 17 licencias salen
  de `git log` y `git cat-file`, que son primarios.** **UN host permitido invertiría esto.**
- **`G42-2` — la adopción de DMARC no es citable sin unidad NI denominador.** Dispersión medida
  6,7× en Brasil (tres unidades) y cambio de denominador en Australia (Forbes Global 2000 ≠
  dominios del país). **Unidad: puntos porcentuales; denominadores: incompatibles entre sí.**
- **`G42-3` — el mercado no es citable como punto.** Dispersión 6,8× (265 M$ ↔ 1.800 M$ para 2025).
  **Se publica el rango con el alcance de cada informe.**
- **`G42-4` — 0 de 20 repositorios de la cohorte tienen dueño latinoamericano.** **Unidad:
  REPOSITORIOS; denominador: 20.** ⚠️ **Es una ausencia de ESTE corpus, no de la región.**
- **`G42-5` — `ARC` (*Authenticated Received Chain*) es inconsultable por su nombre.** 738.981
  repositorios, **0/6 en plano** con `sort=stars`, cabeza de 6. **El mecanismo que sostiene el
  reenvío autenticado no se puede inventariar por token, y esta KB no sabe su tamaño real.**
- **`G42-6` — la plantilla de licencia no es predecible por longitud ni dentro de un mismo dueño.**
  En `EFForg`: GPL de 35.368 B y 35.377 B (hashes distintos), Apache de 10.789 B y 10.363 B.
  **Nunca inferir familia ni versión desde el tamaño; abrir el fichero y declarar el canal.**

## Market size — addendum del pase 43 (2026-12-15): **la cifra del plano es un CONTADOR DE UNIDADES, no dinero — y el mismo cuerpo que lo publica da dos números a la vez**

**En este plano la magnitud que todo el mundo cita no es un mercado en dólares: es un censo de
credenciales.** Y ahí está el defecto, medido y declarado.

| Magnitud declarada | Valor | Fecha | Alcance | Fuente (y su interés) |
|---|---|---|---|---|
| *Passkeys* en uso activo | **5.000 millones** | mayo 2026 | Global | FIDO Alliance (cuerpo industrial promotor) |
| *Passkeys* («and counting») | **7.000 millones** | 2026 | Global | FIDO Alliance (misma organización) |
| Organizaciones con *Passkey Pledge* firmado | **>200** | mayo 2026 | Global | FIDO Alliance |
| Plantillas desplegando *passkeys* | **87 %** | **2025**, recitado como 2026 | EE. UU. + Reino Unido | Encuesta FIDO + HID |
| Organizaciones APAC desplegando | **72 %** | 2026 | APAC | FIDO Alliance |
| Plantilla totalmente sin contraseña | **37 %** | 2026 | APAC | FIDO Alliance |
| Usuarios activos con *passkey* en un banco | **≈92 %** (2,2 M usuarios) | 2026 | LATAM (Venezuela) | Caso de estudio FIDO/Banesco |

🔴🔴 **EL DEFECTO, Y ES DE CITA, NO DE ESTIMACIÓN: la misma organización publica 5.000 millones y
7.000 millones en el mismo año.** No es una contradicción necesariamente — pueden ser fechas de
corte distintas o «en uso» contra «emitidas» — **pero ninguna de las dos páginas declara cuál es
cuál, así que el número NO ES CITABLE SIN SU DEFINICIÓN.** ⇒ Ratio entre ambas: **1,4×**, con
**unidad idéntica y alcance idéntico**, lo que descarta que sea una diferencia de alcance.

🔴 **Y UN SEGUNDO DEFECTO, PEOR, PORQUE VIAJA SOLO: el «87 % de empresas desplegando» es una
encuesta de 2025 que varios blogs de proveedor recitan como dato de 2026.** Quien lo copie en una
propuesta estará fechando mal un dato de plantilla con un año de antigüedad. **Comprobado contra
la nota original antes de escribirlo aquí.**

🥇 **Lo que sí es citable, y es lo que esta KB aporta:** la cifra de **penetración** más alta de
todo el pase **no está en Norteamérica ni en APAC, sino en LATAM** (≈92 % de usuarios activos de
Banesco), mientras que la cifra de **producción de código** de LATAM por censo de token es **0**.
**Las dos son ciertas y miden cosas distintas** — exactamente la ley que el pase 42 publicó sobre
«adopción» y que este pase replica en un plano virgen.

## Regional-insert pointer — pase 43

Las cuatro inserciones regionales de este pase viven **dentro** del ancla
`## Opportunities by region`, al final de su región, y se verificaron subiendo hasta su
encabezado `###`:

| Región | Línea tras la inserción | Contenido |
|---|---|---|
| North America | 1550 | OMB M-22-09 · AAL3 · Operation Winter SHIELD · brecha CMMC/SP 800-171 |
| EMEA | 3270 | EUDI Wallet a **9 días** · PSD3/PSR · «user» contra «customer» · `SCA` inconsultable |
| APAC | 4767 | China/India 88 % · Japón FSA/JSDA · **Australia va al revés** · LINE publica RP |
| LATAM | 6492 | **Banesco ≈92 %** · **Cedarcode (Uruguay) mantiene la gema Ruby** · censo ciego |

🔴 **Nota de instrumento, heredada y vuelta a pagar:** el ancla `^## Opportunities by region$`
aparece **exactamente una vez**, pero la subcadena laxa `opportunities by region` coincide
**12 veces** en este fichero. **Un ancla por subcadena habría corrompido el fichero.**

## Citability & gaps — addendum del pase 43 (2026-12-15): **6 brechas, `G43-1..G43-6`, contiguas**

- **`G43-1` — DECIMONOVENO pase sin host regulador primario, PERO LA RACHA SE ROMPE A MEDIAS.**
  No se descargó ni un texto de NIST, OMB, EUR-Lex, FSA ni BCB, así que **la mitad jurídica de este
  pase es SECUNDARIA**. 🥇 **Lo que sí fue primario: el estado del propio estándar.** La prensa dice
  «WebAuthn Level 3 fue Recomendación en agosto de 2026»; el repositorio `w3c/webauthn` dice por
  canal `git` **«Prepare WebAuthn Level 3 Recommendation» el 2026-08-19** y **`Merge branch
  'L3-REC'` el 2026-09-09**. ⇒ **Agosto es la preparación, septiembre la fusión, y el dato de
  prensa está un mes adelantado.** **Y el `git` dio algo que ninguna fuente web tenía: existe ya la
  rama `origin/L4-FPWD`, es decir, Level 4 ya está en borrador.**
- **`G43-2` — las etiquetas del repositorio del estándar mienten por omisión.** `w3c/webauthn` no
  tiene etiqueta posterior a **`PR-L2-2021-04-08`**. **Quien lea etiquetas concluirá que el estándar
  lleva parado desde 2021; es FALSO.** El estado vive en los **nombres de rama** (`L3-CR`,
  `L3-REC`, `L4-FPWD`). 🔧 **Leer ramas, no sólo etiquetas.**
- **`G43-3` — la licencia del estándar no es software libre y no es un descuido.**
  `w3c/webauthn` lleva **152 B** (`sha256₁₂ 6bb0235e84e1`) que **no contienen texto de licencia
  alguno**: son un enlace, **en HTTP plano**, a la *W3C Document License*, que **prohíbe modificar
  el documento**. ⇒ **Un cliente puede IMPLEMENTAR la especificación; no puede publicar una obra
  derivada de su texto.** Denominador: **1 de 1** repositorios de estándar del plano.
- **`G43-4` — India: 0 datos del lado regulador.** Buscado el lado RBI/Aadhaar y sólo apareció un
  titular comercial (*Visa Payment Passkey*, cinco bancos estatales). **Denominador: 1 de 4
  subregiones APAC consultadas sin fuente reguladora. Unidad: fuentes, no países.**
- **`G43-5` — México: 0 datos verificados.** Una página de proveedor usa «passkeys méxico» como
  palabra clave SEO sin contenido sustantivo. **Denominador: 1 de 3 países LATAM buscados
  (Brasil sí, Venezuela sí, México no).**
- **`G43-6` — la cifra de Banesco procede del propio promotor del estándar.** Es un caso de estudio
  publicado por la FIDO Alliance; **el ≈92 % no está auditado por un tercero** y así se cita.
  **No se encontró contraste independiente. Unidad: usuarios activos de UNA entidad, no del país.**

## Market size — addendum del pase 44 (2026-12-15): **el plano OSCAL, donde el tamaño del censo depende de qué se cuenta y la diferencia es 3,52× con unidades que NO son conmensurables**

**Censos declarados ANTES de contar** (obligación f: canal, unidad, denominador y orden fijados en
`caja_declarada` antes de la primera consulta):

| Censo | Consulta | Canal | Unidad | Total |
|---|---|---|---|---|
| Nombre | `oscal` | `search/repositories` | **repositorios** | **1.052** |
| Código | `"csrc.nist.gov/ns/oscal"` | `search/code` | **ficheros** | **3.704** |
| Código | `"oscal-version"` | `search/code` | **ficheros** | **10.304** |
| Código | `"system-security-plan"` | `search/code` | **ficheros** | **4.112** |

⚠️⚠️ **3.704 ficheros / 1.052 repositorios = 3,52× — Y LAS UNIDADES NO SON CONMENSURABLES.** Se
publica así o no se publica. **Mi predicción sellada decía ≥10× y quedó REFUTADA**, lo cual no es un
fallo de medición sino la prueba de que la intuición sobre tamaños cruzados de censo no vale nada.

🥇 **Lo que el censo de código ve y el de nombre NO:** `usnistgov/metaschema`,
`usnistgov/metaschema-xslt`, `usnistgov/xslt-blender`, `wendellpiez/XMLjellysandwich`,
`gborough/roscal` y `athiasjerome/XORCISM`. **`metaschema` es la capa sobre la que se define OSCAL
entero y el censo de nombre del plano no la contiene.**

🥇 **Y la limpieza del token, que es noticia en esta flota:** sólo **4 de 100** de la cabeza son ruido
de subcadena. **Contra el 60 % que `travel` midió en `datex`, `oscal` es el token más limpio que ha
medido esta KB.** La marca de móviles homónima, que predije que aparecería, **da `total_count = 0`:
predicción REFUTADA.**

## Regional-insert pointer — pase 44

Los cuatro insertos regionales de este pase viven **DENTRO** del ancla única
`^## Opportunities by region$` (línea 204), uno por región, verificados caminando **hacia arriba**
hasta su cabecera `^### <región>$`: **North America** (1.574), **EMEA** (3.329), **APAC** (4.857),
**LATAM** (6.626). 🔴 **La subcadena suelta «Opportunities by region» aparece 14 veces en este
fichero y el ancla exacta UNA: anclar con `^...$`, nunca por subcadena.**

## Citability & gaps — addendum del pase 44 (2026-12-15)

**Lo PRIMARIO de este pase** (canal `git`, 42 repositorios clonados sin *blobs* y sin ejecutar nada):
las 42 cuentas de commits, las 42 fechas, los 42 ficheros de licencia leídos por bytes, los
conjuntos de raíces y los dominios de committer. **Nada de eso depende de la web.**

**Lo SECUNDARIO, y marcado como tal en cada sitio:** toda la mitad jurídica. FedRAMP 20x y su
calendario, CADA y los *Union Assurance Levels*, el estado del EUCS, PL 2338/2023, los regímenes APAC
y las cifras de adopción.

**Brechas declaradas de este pase:**
- **`G44-1` — VIGÉSIMO SEGUNDO PASE CONSECUTIVO SIN HOST REGULADOR PRIMARIO.**
  `data.consilium.europa.eu` **no resuelve** en esta sesión (fuera de los dominios permitidos), así
  que el documento primario de CADA no se pudo leer. **Un solo host en la lista lo cambiaría.**
- **`G44-2` — ISMAP (Japón) e IRAP (Australia): la búsqueda regional devolvió NADA.** Brecha, no
  ausencia.
- **`G44-3` — México y Chile: sin ningún dato de adopción ni de nube pública.** Brecha, no ausencia.
- **`G44-4` — `gh api users/*` y `gh api repos/*/*` siguen devolviendo 403** en esta sesión. Los
  sustitutos que SÍ funcionan y quedan registrados: **`search/users`** (único modo de obtener
  `type=Organization|User`) y **`search/repositories q=user:<org>`**. ⚠️ **Y un hallazgo nuevo del
  instrumento: `user:<org>` devuelve HTTP 422 «cannot be searched» cuando la organización existe pero
  no tiene repositorios indexados — eso es un CERO, no un error** (`gocomplyai`,
  `ComplianceAsCodePOC`, `ComplianceAsCodeV2`, `metaschema`).

## Market size — addendum del pase 45 (2026-12-15)

**Todo lo de esta sección es SECUNDARIO y de proveedor/consultora, y así se marca.** No se descargó
ningún host primario (ni `ocsf.io`, ni `schema.ocsf.io`, ni `itu.int`: los tres devolvieron
`connect_rejected` por política de red). **`G45-7`: vigésimo cuarto pase consecutivo sin host
primario de organismo.**

- **Norteamérica, mercado de IA:** ~**254,86 mil millones USD en 2026**, proyectado a ~**1,36
  billones USD en 2031** (~27 % anual). **Es una PROYECCIÓN de consultora, no una medición.**
- **Adopción empresarial EE. UU.:** **17 %–20 %** de las empresas declararon usar IA entre dic-2025 y
  may-2026, y **37 %** entre las de ≥250 empleados. ⚠️ **Fuente y alcance distintos del dato
  anterior: NO son comparables entre sí.**
- **Inversión privada:** **226 mil millones USD** levantados por empresas de IA sólo en **Q1 2026**.
- **EMEA:** la fecha de alto riesgo del Reglamento de IA es el **2 de agosto de 2026**, con retrasos
  en discusión que podrían llevar la aplicación a **finales de 2027**. **27 %** de las entidades
  financieras EMEA ya usan IA para cumplimiento o vigilancia.
- **APAC:** **49 %** de las empresas citan infraestructura insuficiente para datos en tiempo real
  como barrera. Forrester proyecta que **la soberanía decidirá la infraestructura de IA en la mitad
  de las firmas** de la región.
- **LATAM:** la adopción podría elevar la productividad regional **1,9 %–2,3 % anual**; **más de dos
  tercios** de los adoptantes actuales planean escalar en 12 meses, y **menos de 1 de cada 5**
  organizaciones tiene un marco formal de gobierno de IA.
- **Plano OCSF:** OCSF entró en la **Linux Foundation en noviembre de 2024** y estaba previsto
  ratificarse como norma **ITU** hacia **junio de 2026**. 🔴 **No pude confirmar la ratificación: el
  host de la ITU está bloqueado por la política de red de esta sesión.** Un analista de 451 Research
  describe la adopción como **creciente pero todavía temprana**.

⚠️ **Unidades NO conmensurables, declarado:** el censo de nombre del plano son **589 REPOSITORIOS**;
el censo de código son **639 FICHEROS** (`ocsf.io/schema`) y **564 FICHEROS** (`ocsf_schema`).
**No se divide uno por otro.**

## Regional-insert pointer — pase 45

Las cuatro actualizaciones regionales de este pase están **dentro** del único
`^## Opportunities by region$` del fichero, una al final de cada región:
**North America**, **EMEA**, **APAC** y **LATAM**. 🔴 **La subcadena laxa casa 19 veces en este fichero y el anclaje exacto
`^## Opportunities by region$` casa UNA** (recuento de OCURRENCIAS, sensible a
mayúsculas, hecho DESPUÉS de insertar el pase 45).

⚠️ **Y este párrafo es AUTORREFERENTE, así que la cifra lo incluye:** antes de escribirlo
la subcadena casaba **18** veces; al nombrarla, el propio texto añade ocurrencias y el
recuento sube a **19** — exactamente 18 + la ÚNICA ocurrencia que este párrafo añade. 🔧 **Una métrica medida sobre el fichero que la publica se mide
DESPUÉS de publicarla, o no cuadra — y por eso la cifra va siempre con el momento del
recuento, nunca sola.** Cualquier
lector automático debe anclar con `^## Opportunities by region$`, nunca con la subcadena.

## Citability & gaps — addendum del pase 45 (2026-12-15): **7 brechas, `G45-1..G45-7`, contiguas**

- **`G45-1`** — `git` no registra la fecha de archivado. Puedo probar que `SAP-archive` contiene
  repositorios con commits de 2026; **no** que el commit sea posterior al archivado de ese repo.
- **`G45-2`** — «dominio corporativo de committer» **no es región**. La colocación regional de este
  pase es SECUNDARIA (sede conocida de la empresa).
- **`G45-3`** — la atribución por dominio no distingue a un empleado que usa `noreply` de uno
  inexistente.
- **`G45-4`** — EMEA: cero agencias/empresas europeas publicando esquema o adaptador OCSF en la
  cabeza de 300 del censo de nombre. Unidad: repositorios; denominador: 300.
- **`G45-5`** — APAC: cero dominios corporativos legibles sobre 16 repositorios, **con ceguera de
  mediana 67,3 %**. Cero del instrumento.
- **`G45-6`** — LATAM: ídem, y **`P45-7` se publica como MEDIA por esta razón**.
- **`G45-7`** — **vigésimo cuarto pase sin host primario**: `ocsf.io`, `schema.ocsf.io` e `itu.int`
  rechazados por la política de red. **La mitad normativa de este pase es SECUNDARIA; la técnica es
  PRIMARIA por canal `git`.**

🔧 **Y la consecuencia retroactiva que este pase se obliga a escribir:** los censos regionales de los
44 pases anteriores que se apoyaron en el dominio del committer **no declararon su fracción ciega**.
**Obligación 32 se aplica desde aquí hacia adelante, y los ceros anteriores quedan marcados como
menos fuertes de lo que se publicó.**

## Market size — addendum del pase 46 (2026-12-15): **el plano SÍ tiene categoría de informe, y aun así no publico una cifra — porque las dos que encontré son de analista y no las puedo verificar en su host**

🔴 **`G46-1`, vigésimo sexto pase seguido sin host primario de regulador: `www.rfc-editor.org`
devuelve `ENOTFOUND`.** Ni RFC 9334 (la arquitectura de IETF RATS), ni la guía de NIST, ni el
borrador ISO/IEC se descargaron de su propio host. **Toda la mitad normativa de este pase es
SECUNDARIA y así queda marcada. La mitad técnica es PRIMARIA por canal `git`.**

### 💡 Contables primarios y de primera mano (úsense en vez de un pronóstico)

**Medidos por mí en GitHub el 2026-12-15, historia COMPLETA, `--depth` prohibido:**

- **20 repositorios, 14.112 commits** de la cohorte de atestación remota.
- **Censo de nombre:** `remote attestation` = **301 repositorios**; `confidential computing` =
  **550**; `veraison` = **44**; `SEV-SNP` = **206**.
- **Brazo institucional:** `user:veraison` = **44 repos**; `user:confidential-containers` =
  **119**.
- **Brazo APAC, que `WebSearch` no ve:** `inclavare-containers` = **41**, `openanolis` = **18**,
  `occlum` = **15**.
- **Estrella máxima del plano: `occlum/occlum`, 1.533★** — y `NOASSERTION`.
- **Quién sostiene el servicio de atestación de CNCF, por commits:** `linux.alibaba.com`,
  **1.025 de 2.134** en `trustee` y **917 de 2.391** en `guest-components`.
- **Apache-2.0 tiene SIETE longitudes** en la cohorte (11.356 … 11.495 B) y **una plantilla
  byte-idéntica (`261eeb9e9f8b`, 11.357 B) compartida por 4 dueños sin relación.**
- **Riesgo de licencia, con denominador: 3.240★ en piezas `NOASSERTION` o sin fichero**
  (`occlum` 1.533 + `constellation` 1.090 + `contrast` 330 + `marblerun` 286 ... y `rats-tls` 51
  y `veraison/veraison` 53 sin fichero en el árbol).

### 🔵 Cifras de terceros que SÍ cito, con su dueño y su reserva

- **ABI Research** sostiene que la adopción de IA y los requisitos de soberanía **amplían el papel
  de la computación confidencial** en estrategias de seguridad de empresa y gobierno. ⚠️ Analista;
  **no da magnitud verificable y no la invento.**
- **IDC**, encuesta de 2026 sobre **673 organizaciones EMEA**: **59 % tuvo un proyecto de IA
  descontinuado.** ⚠️ Encuesta de tercero; **la cifra es de proyectos de IA, NO de computación
  confidencial, y mezclarlas sería deshonesto.**
- **Gartner**: el gasto TI de India superaría **176.000 M USD en 2026**, empujado por
  infraestructura de IA, nube y soberanía de datos. ⚠️ **Es gasto TI total, no de este plano.**
- **Oracle Cloud** documenta que su *shape* de VM confidencial **embarca `veraison-services` y
  `veraison-ratsd`**. ✅ **Es la única afirmación de adopción de producto que pude ATAR a un
  artefacto que medí por bytes.**

🔴 **Lo que NO publico, y por qué:** no hay una cifra de mercado de «atestación remota» que pueda
verificar en un host primario, y **las dos categorías adyacentes que sí tienen informe (IA
soberana y computación confidencial) no son este plano.** **Prefiero los nueve contables de arriba
a un pronóstico que no puedo abrir.**

## Regional-insert pointer — pase 46

**Los cuatro insertos regionales de este pase están DENTRO del ancla `## Opportunities by region`,
uno al final de cada región, colocados de abajo arriba y cada uno verificado caminando HACIA
ARRIBA hasta su encabezado de región.** ⚠️ **El ancla exacta `^## Opportunities by region$`
aparece UNA sola vez en el fichero; la subcadena suelta «opportunities by region» casa 20 veces,
así que un ancla por subcadena habría corrompido el fichero.**

| Región | Encabezado del inserto | Qué decide |
|---|---|---|
| North America | `### Actualización del pase 46 … 1.054 días` | el repo del fabricante tiene ceguera 0,0 % y lleva 3 años parado |
| EMEA | `### Actualización del pase 46 … NO TIENE FICHERO DE LICENCIA` | 6 de 20 repos, la región normativa, y el repo epónimo sin licencia en el árbol |
| APAC | `### Actualización del pase 46 … el repositorio MÁS ESTRELLADO DE TODO EL PLANO` | `occlum` 1.533★ y `linux.alibaba.com` sosteniendo el servicio de CNCF |
| LATAM | `### Actualización del pase 46 … EMERGENCIA FECHADA EN 2026` | 3 repos, los 3 de 2026, 0 licencias; control intrarregional 33/7/4/1 |

**Ninguna región se promedió con otra, y dentro de APAC y LATAM tampoco se promedió entre
organizaciones** (§313 y rama (e) de §317).

## Citability & gaps — addendum del pase 46 (2026-12-15): **5 brechas, `G46-1..G46-5`, contiguas**

- 🔴 **`G46-1` — VIGÉSIMO SEXTO PASE SIN HOST PRIMARIO DE REGULADOR.** `www.rfc-editor.org`
  devuelve `ENOTFOUND`; no se intentaron más hosts, por la propia guía del error. **Toda la mitad
  normativa (IETF RATS, NIST, ISO/IEC, CRA, planes nacionales) es SECUNDARIA.** **Un solo host en
  la lista permitida invertiría esto.**
- 🔴 **`G46-2` — `gh api repos/{owner}/{repo}/issues/{n}` es 403**, además de `users/*` y
  `repos/*/*`. ✅ **Sustituido por el canal `git`, que para la pregunta de este pase es PRIMARIO:
  `git log --grep` confirmó por asunto de commit lo que la API negó** (§322).
- ⚠️ **`G46-3` — la región de cada dueño descansa en su sede conocida**, que es conocimiento
  SECUNDARIO: `arm.com` dice Arm, no Reino Unido. **Así se marca en las cuatro regiones.**
- 🔴 **`G46-4` — `WebSearch` devolvió CERO sobre computación confidencial en APAC y en LATAM, en
  ambos modos**, mientras el canal `git` devolvía **74 repositorios en tres organizaciones de
  APAC** y **3 en LATAM**. **La brecha es del instrumento, no del mundo, y es la más cara de las
  cinco porque habría producido dos regiones vacías.**
- ⚠️ **`G46-5` — `git ls-tree -r --long` se cuelga sobre un clon `--filter=blob:none`** (hace
  *fetch* perezoso por árbol; lo maté a los 120 s). ✅ **Sustituido por `rev-parse HEAD:<ruta>` +
  `cat-file -s` por ruta, que lee la licencia por bytes sin traerse el repositorio entero.**
  **Registrado para que el pase 47 no repita el gasto.**

## Market size — addendum del pase 47 (2026-12-15): **el plano tiene categoría de informe y aun así NO publico una cifra de mercado — porque la única fuente independiente que la toca dice que la demanda está BAJANDO**

**Lo que existe y se puede nombrar sin inventar un número:**
- **Analysys Mason, *Open Network Index*, julio de 2026, 50 operadores Tier 1** — el instrumento
  más independiente que alcancé en este plano, ⚠️ **parcialmente patrocinado por Dell, y así se
  declara.** Sus dos conclusiones utilizables: **(a)** el Cloud RAN «está siendo adoptado
  gradualmente por los operadores más avanzados»; **(b)** 🔴 **«muchos operadores han REBAJADO sus
  ambiciones, como evidencia el interés DECRECIENTE en Open RAN»**, y lo que se despliega es
  **predominantemente de un solo proveedor**.
- **Encuesta de NVIDIA sobre IA en telecomunicaciones, 2026**: **89 % de las telcos planean
  aumentar el gasto en IA en 2026** (frente al 65 % el año anterior) y **77 % esperan un despliegue
  mucho más rápido de inalámbrico nativo de IA**. ⚠️ **Encuesta PATROCINADA POR UN PROVEEDOR: se
  cita como señal de intención de gasto, NUNCA como tamaño de mercado.**

🔴 **POR QUÉ NO DOY UNA CIFRA, y es la cuarta vez que esta KB lo hace: las dos únicas fuentes con
número son de analista o de proveedor, ninguna verificable en su host primario (`G47-1`), y
apuntan en DIRECCIONES OPUESTAS** (gasto en IA ↑ 89 %, interés en Open RAN ↓). **Publicar un
tamaño de «mercado de Open RAN» aquí sería promediar dos sesgos conocidos y presentarlos como un
hecho.**

> 🥇 **Lo que SÍ es un número duro y es mío: 263 repositorios, 4.549 commits de historia completa,
> y el reparto por dueño nombrado. `est.tech` firma el 25,4 % del plano él solo. Ese dato no
> depende de ningún analista, se recomputa con `git log --format=%ce` en diez minutos, y responde
> la pregunta que de verdad decide una propuesta: QUIÉN SOSTIENE ESTO.**

**El único «tamaño» defendible para una propuesta, y con su unidad:** el plano open source
utilizable por Globant es de **124 repositorios Apache-2.0 por etiqueta (COTA INFERIOR)** sobre
**263 censados**, y la lectura por bytes de 20 de ellos subió la cuenta en **10 más**, siempre en
la misma dirección ⇒ **el corpus permisivo real está ENTRE 124 Y 263 repositorios**, y estrecharlo
es trabajo de árbol, no de proveedor de metadatos (§329, obligación 41).

## Regional-insert pointer — pase 47

Los cuatro insertos regionales de este pase viven **DENTRO** del ancla única
`^## Opportunities by region$`, uno al final de cada región, y **se verificaron caminando HACIA
ARRIBA** hasta su `### <región>` y hasta su `## ` contenedor:

| Región | Línea del inserto (tras aplicar) | Verificación |
|---|---|---|
| North America | **1664** | `### North America` → `## Opportunities by region` ✅ |
| EMEA | **3514** | `### EMEA` → `## Opportunities by region` ✅ |
| APAC | **5141** | `### APAC` → `## Opportunities by region` ✅ |
| LATAM | **7014** | `### LATAM` → `## Opportunities by region` ✅ |

⚠️ **Se insertaron de ABAJO ARRIBA (LATAM → APAC → EMEA → North America)** para que los números de
línea de los insertos anteriores siguieran siendo válidos.
🔴 **Y el aviso heredado de `travel` 73, que aquí vuelve a aplicar: el ancla exacta
`^## Opportunities by region$` aparece UNA sola vez, pero la subcadena suelta
`Opportunities by region` aparece **21 veces** en este fichero.** Anclar por subcadena habría
corrompido el fichero. **Se ancló por línea completa, siempre.**

## Citability & gaps — addendum del pase 47 (2026-12-15): **4 brechas, `G47-1..G47-4`, contiguas**

- **`G47-1` — VIGÉSIMO OCTAVO PASE SIN HOST REGULADOR PRIMARIO.** No se leyó ni un texto normativo
  primario: ni la orden de financiación de la **NTIA** (ni la de 2024 ni el giro a AI-RAN de
  marzo de 2026), ni el **Plan Estratégico 2023-2027 de Anatel**, ni las especificaciones de la
  **O-RAN ALLIANCE transpuestas por ATIS** en feb-2026, ni la nota de **METI** sobre la subvención
  a Rakuten. **Toda la mitad política de este pase es SECUNDARIA y así está marcada en los cuatro
  insertos regionales.** **Un solo host en la lista permitida lo invertiría.**
- **`G47-2` — SYLVA ESTÁ FUERA DEL CANAL MEDIDO.** Project Sylva (Linux Foundation Europe), el
  marco de nube de telco europeo, **vive en GitLab, no en GitHub**, y por tanto no aparece en
  ninguno de los censos de este pase. 🔴 **Es un HUECO DE COBERTURA DECLARADO, NO UNA
  INEXISTENCIA**, y hace que **toda cifra de EMEA de este pase sea una COTA INFERIOR.**
- **`G47-3` — EL GERRIT DEL PROYECTO NO SE LEYÓ.** Los 151 repos de `o-ran-sc` en GitHub son
  **espejos declarados**; el *upstream* real es el Gerrit del proyecto. **No se accedió**, así que
  **las fechas de commit son las del espejo** — que para `git log` coinciden con las reales, pero
  **cualquier conteo de revisiones, autores de revisión o parches rechazados es inaccesible desde
  aquí y no se afirma nada sobre ellos.**
- **`G47-4` — NO CITABLE / MARCADO PARA RE-CHEQUEO:**
  - **El objetivo del 70 % de tráfico «open-ready» de AT&T para finales de 2026**: fuente
    secundaria única. **Dar el 50 % de marzo de 2026, que tiene dos fuentes, y nombrarlas.**
  - **«Verizon opera ~60.000 emplazamientos vRAN, todos de Samsung»**: blog secundario en japonés,
    **no corroborado. NO CITAR.** Otra fuente dice «casi la mitad de la red» a mediados de 2026,
    que es una afirmación distinta.
  - **«Sólo 13 actores grandes de Open RAN en Europa frente a 57 en el resto del mundo»**: cifra
    de la era **2023**. **Obsoleta; no usar sin re-fechar.**
  - **La fecha del evento Telco Transformation LATAM 2026** y la fecha de un artículo de
    Telesemana **no coinciden con sus metadatos**. **No citar fecha.**
  - **México en Open RAN**: la única fuente alcanzada es el PDF de **5G Americas de 2024**.
    **No afirmar el estado actual de México en 2026.**

## Market size — addendum del pase 48 (2026-12-15): **el plano SÍ tiene categoría de informe, y la cifra que más circula es la que peor se sostiene — así que publico unidades, no porcentajes**

**El silicio abierto es, por primera vez en varios pases, un plano con categoría de informe
propia. Y aun así la cifra que todo el mundo repite es la menos defendible.**

| Cifra | Fuente | Grado | Qué vale |
|---|---|---|---|
| **«RISC-V alcanza el ~25 % de cuota del mercado de procesadores»** | agregadores y notas promocionales de enero de 2026 | 🔴 **TERCERO, promocional** | **No la publico como hecho.** La propia RISC-V International hizo notar que no está claro si el 25 % cubre todos los microprocesadores o sólo los mercados donde RISC-V ya tiene tracción. **Un porcentaje sin denominador declarado no es una cuota, es un titular** |
| **~6.900 millones de SoC con RISC-V embarcados en 2025, +37,1 % interanual** | **The SHD Group**, informe de abril de 2026 | ⚠️ **analista, no verificable en host primario** | **La mejor cifra del plano, porque su unidad es UNIDADES, no cuota** |
| **35.900 millones de unidades proyectadas a 2031** | The SHD Group | ⚠️ analista | proyección, se cita como tal |
| **31,6 % de penetración en el mercado de SoC a 2031** | The SHD Group | ⚠️ analista | **proyección a cinco años: no es la cuota de hoy** |
| Automoción: **2,2 % (2026) → 3,9 % (2031)** | The SHD Group | ⚠️ analista | 🥇 **la cifra que mejor calibra las expectativas: en el vertical del que más se habla, la cuota real es de un dígito bajo** |
| **€240 M** (presupuesto total) **vs «hasta €120 M»** (aportación EuroHPC JU) para **DARE SGA1** | prensa técnica vs anuncio de la EuroHPC JU | ⚠️ **secundarias y EN CONTRADICCIÓN** | **Publico el rango, no un número** |

🔴 **Y por eso no doy una cifra de mercado propia:** la única magnitud sólida es un **contador de
unidades de un analista que no pude verificar en su host**, y la única magnitud que sí es
primaria es la mía: **30 repositorios, 202.028 commits de historia completa, 69.050 estrellas,
16–29 de 30 con licencia permisiva.** **Eso sí lo puedo defender byte a byte; el 25 % no.**

🥇 **La asimetría que hay que llevar a una reunión:** *en este plano el dato de ADOPCIÓN está
cuantificado en unidades por un analista mayor, y el dato de OFERTA ABIERTA lo cuantifico yo por
`git`. Los dos números no se tocan, y decirlo es más útil que fingir que se multiplican.*

## Regional-insert pointer — pase 48

**Las cuatro inserciones regionales de este pase viven DENTRO del ancla única
`## Opportunities by region`, una por región, cada una al FINAL de su bloque:**

| Región | Sección | Cota inferior (dominio) | Cota (huso, macro-región) | Estrellas |
|---|---|---|---|---|
| North America | `### Actualización del pase 48` dentro de `### North America` | **17 / 30** | Américas **27–28 / 30** | 43.243 |
| EMEA | ídem dentro de `### EMEA` | **20 / 30** ← la mayor | Europa/África **27–28 / 30** | **47.583** ← la mayor |
| APAC | ídem dentro de `### APAC` | **6 / 30** | Asia/Pacífico **22–25 / 30** | 18.417 |
| LATAM | ídem dentro de `### LATAM` | **1 / 30** | *(el huso no separa NA de LATAM)* | 3.393 |

⚠️ **Las dos columnas de cotas NO son comparables entre sí: la del dominio resuelve cuatro
regiones con 47,9 % de fracción ciega; la del huso resuelve TRES macro-regiones con 16,0 %.**
**Se publican juntas o no se publica ninguna** (receta 116).
🔴 **Un repositorio multi-región cuenta en cada región, y por eso las columnas NO suman 30. Se
declara.** `0` secciones regionales fuera del ancla; `1` sola aparición del ancla, verificada.

## Citability & gaps — addendum del pase 48 (2026-12-15): **5 brechas, `G48-1..G48-5`, contiguas**

- 🔴 **`G48-1` — VIGÉSIMO NOVENO PASE CONSECUTIVO SIN HOST NORMATIVO PRIMARIO.** `riscv.org`,
  `drive.google.com` (donde RISC-V International aloja los PDF ratificados) y
  `lf-riscv.atlassian.net` devuelven **403 `connect_rejected`**. **No se leyó ni una
  especificación ratificada.** Quedan como huecos de cobertura, **no como inexistencias**: el
  texto ratificado de la ISA, el anuncio oficial de la EuroHPC JU sobre el presupuesto de DARE,
  el documento del 15.º Plan Quinquenal chino y la supuesta guía MIIT/CAC. **Toda la mitad
  política/normativa de este pase es SECUNDARIA; la técnica es PRIMARIA por canal `git`.**
- 🔴 **`G48-2` — la cuota de mercado del plano no es citable.** El «~25 %» procede de
  agregadores promocionales y la propia organización del estándar lo matizó. **Denominador
  desconocido ⇒ no se publica como hecho.** Lo citable son **unidades** (The SHD Group), y aun
  así sin verificación en host primario.
- 🔴 **`G48-3` — el mandato chino de 2027 NO está confirmado.** «Todo chip IoT doméstico en
  RISC-V para 2027» aparece en **una sola fuente secundaria**; no se localizó documento MIIT/CAC.
  **Se marca NO VERIFICADO y no se cita como hecho** (denominador: 1 fuente, 0 documentos
  primarios).
- 🔴 **`G48-4` — el presupuesto de DARE tiene dos cifras incompatibles** (€240 M total vs «hasta
  €120 M» de la EuroHPC JU más cofinanciación nacional). **Publico el rango. Una sola llamada a
  un host de la EuroHPC JU lo cerraría.**
- 🔴 **`G48-5` — la atribución NA/LATAM no tiene canal que la resuelva.** El dominio de correo
  la resuelve con **47,9 % de fracción ciega**; el desfase UTC **no la resuelve en absoluto**,
  porque `−04:00` es simultáneamente Nueva York en verano y Santiago de Chile. **Las dos regiones
  del continente americano son, en este corpus, la única frontera que el par de canales de §338
  NO puede acotar — y se dice en lugar de promediar.**

## Market size — addendum del pase 49 (2026-12-16): **la categoría tiene nombre de mercado propio y el plano tiene FECHAS EXIGIBLES, que valen más que la cifra**

**La categoría se vende como *Certificate Lifecycle Management* (CLM)** y tiene proveedores con
producto nombrado (Keyfactor, Venafi/CyberArk, Entrust, DigiCert, GMO GlobalSign, Sectigo).
🔴 **NO se publica una cifra de tamaño de mercado en este pase.** Las fuentes localizadas son
listicles y material comercial; **esta KB no cita un TAM que venga de una página de comparativa
patrocinada** (regla de grado de fuente del pase 20). **Se declara la ausencia en vez de rellenarla.**

**Lo que SÍ se puede poner delante de un comprador, porque son fechas y no estimaciones:**

| Fecha | Qué ocurre | Grado de fuente |
|---|---|---|
| **2026-03-15** | Máximo de validez TLS pública: **200 días** (y reutilización de validación de dominio, 200 d) | SECUNDARIO (≈10 fuentes concordantes; **balota no leída**) |
| **2026-12-31** | **ICP-Brasil: fin de emisión en la cadena V10** | SECUNDARIO (rastreador legislativo, **no DOU**) |
| **2027-03-15** | Máximo **100 días** · + exigibilidad del mandato de automatización de Chrome a toda sub-CA existente | Calendario SECUNDARIO; **mandato PRIMARIO**, fecha secundaria |
| **2029-03-15** | Máximo **47 días** · reutilización de validación de dominio a **10 días** | SECUNDARIO |

📌 **El argumento de venta no es el tamaño del mercado, es la ARITMÉTICA DE LA FRECUENCIA:** a 398
días un equipo renueva ~1 vez al año y puede hacerlo a mano; **a 47 días renueva ~8 veces al año**, y
a 10 días de reutilización de validación **la propia validación deja de poder ser manual**. **La
automatización deja de ser una mejora de eficiencia y pasa a ser la única forma de seguir en línea**
— y eso convierte un proyecto discrecional en uno con fecha.

## Regional-insert pointer — pase 49

Los cuatro bloques regionales de este pase están **DENTRO** de `## Opportunities by region`:
**North America** (antes de `### EMEA`), **EMEA** (antes de `### APAC`), **APAC** (antes de
`### LATAM`) y **LATAM** (al final del bloque LATAM). **Vocabulario cerrado respetado: los cuatro
valores son exactamente `North America`, `EMEA`, `APAC`, `LATAM`.** Ninguna sección es
LATAM-only y **ninguna región se omitió**: las cuatro tienen bloque, y **las cuatro declaran su
hueco** (Canadá en NA; Reino Unido y Suiza en EMEA; **China en APAC — el más caro**; México,
Argentina, Chile y Colombia en LATAM).

## Citability & gaps — addendum del pase 49 (2026-12-16): **6 brechas, `G49-1..G49-6`, cada una con unidad, denominador y signo del error**

| id | Brecha | Unidad | Denominador | Signo del error |
|---|---|---|---|---|
| `G49-1` | **Balota SC-081 no leída en su texto**; todo el calendario es secundario | documentos | 1 balota | **desconocido** — las ≈10 fuentes concuerdan, lo que **no** es independencia |
| `G49-2` | 🔴 **China: cero instrumentos y cero datos de adopción**, y **no se buscó en chino** | instrumentos / repos | 5 búsquedas, 0 en chino | **NEGATIVO** (subestima) |
| `G49-3` | **Firefox 153 / QWAC por defecto (2026-07-21) y normas de referencia (2027-01-06)**: fuente **única no autoritativa** | afirmaciones | 1 fuente | **desconocido**; publicado como NO VERIFICADO |
| `G49-4` | **México, Argentina, Chile, Colombia sin instrumento localizado** | instrumentos | 1 búsqueda es/pt | **NEGATIVO** — y declarado *probablemente falso* tras fallar la razón en Brasil |
| `G49-5` | **Canadá, Reino Unido y Suiza ausentes** del plano | jurisdicciones | 3 | **NEGATIVO** |
| `G49-6` | `shred/acme4j` y `OpenVPN/easy-rsa`: **discrepancia etiqueta/bytes NO RESUELTA** | repos | 2 de 31 | neutro; **publicado sin resolver** |
| `G49-7` | **Sin cifra de TAM**: las fuentes de tamaño de mercado son comerciales | cifras | 0 citables | **declarado ausente, no rellenado** |

## Market size — addendum del pase 50 (2026-12-17): **el plano tiene FECHAS EXIGIBLES y no tiene cifra defendible, así que publico unidades y fechas**

🔴 **No publico cifra de mercado del DPP.** No se alcanzó ninguna fuente primaria
(`eur-lex.europa.eu`, `single-market-economy.ec.europa.eu`, `gs1.org`, `unece.org` → **HTTP 403
del proxy, 4 de 4**) y las cifras de categoría que circulan no tienen denominador legible.
**Siguiendo el precedente del pase 48: unidades, no porcentajes.**

| Unidad medida | Valor | Canal |
|---|---|---|
| Fecha de exigibilidad del pasaporte de batería | **18-02-2027**, Art. 77(1) Reg. (UE) 2023/1542 | secundario, ≈6 fuentes concordantes |
| Diligencia debida de cadena de suministro | **movida a 18-08-2027** por Reg. (UE) 2025/1561 | secundario |
| Acto de ejecución sobre acceso a datos restringidos | **plazo de agosto 2026 INCUMPLIDO** | secundario |
| Repos distintos, canal NOMBRE del plano | **243** | `search/repositories` |
| Repos distintos, canal VOCABULARIO de práctica | **333** | `search/repositories` |
| Intersección de los dos canales | **0** | medida |
| Repos del lado EMITIR (DPP/pasaporte, canal nombre) | **407** brutos / **243** distintos | medida |
| Repos del lado REPORTAR (`eprel in:name`) | **33** brutos, techo **1★** | medida |
| Agentes del plano | **6** (6 de ingesta, **0 de consumo**) | leídos uno a uno |

**Contexto macro de la industria (secundario, vendor/analista, NO del plano):** IDC proyecta
**319.000 M$** de gasto en IA en EMEA en 2026 (+19,2 % interanual) y reporta que el **59 %** de
las organizaciones EMEA descontinuó un proyecto de IA; MarketsandMarkets sitúa North America en
**254.860 M$** en 2026; el BID midió que el **85 %** de las *startups* no tecnológicas de LATAM
ya usa IA generativa. **Ninguna de estas cifras es del plano del pasaporte y no se deben citar
como si lo fueran.**

## Regional-insert pointer — pase 50

Los cuatro bloques regionales de este pase están **DENTRO** de `## Opportunities by region`:
**North America** (antes de `### EMEA`), **EMEA** (antes de `### APAC`), **APAC** (antes de
`### LATAM`) y **LATAM** (al final del bloque LATAM, antes de
`## Posicionamiento Globant`). **Vocabulario cerrado respetado: los cuatro valores son
exactamente `North America`, `EMEA`, `APAC`, `LATAM`.** Ninguna sección es LATAM-only y
**ninguna región se omitió**: las cuatro tienen bloque y **las cuatro declaran su hueco**
(Canadá fuera de BC y México en NA; Reino Unido y nórdicos en EMEA; **China y Japón en APAC —
el más caro, y repetido del pase 49**; Brasil, México, Argentina, Chile y Colombia en LATAM,
este último **con control nativo propio en dos lenguas**).
🔴 **Ancla usada: `^## Opportunities by region$` casa EXACTAMENTE 1 vez como línea completa y
30 veces como subcadena suelta. Se ancló con regex de línea completa.**

## Citability & gaps — addendum del pase 50 (2026-12-17): **6 brechas, `G50-1..G50-6`, cada una con unidad, denominador y signo del error**

| id | Brecha | Unidad | Denominador | Signo del error |
|---|---|---|---|---|
| `G50-1` | Ninguna fuente primaria normativa alcanzable: 4 de 4 hosts rechazados (HTTP 403 del proxy). **Todo instrumento regulatorio de este pase es SECUNDARIO.** | hosts | 4 | **n/a — es AJUSTE DE ENTORNO, no carencia de investigación** |
| `G50-2` | Canadá fuera de Columbia Británica y México: 0 artefactos | repos distintos | 243 + 333 | negativo (no se buscó en francés de Quebec) |
| `G50-3` | Reino Unido y países nórdicos: 0 artefactos | repos distintos con afiliación escrita | 333 | negativo |
| `G50-4` | 🔴 **China y Japón: no se buscó en chino ni en japonés. SEGUNDO pase consecutivo con la misma carencia.** | repos distintos | 333 | **negativo — cota inferior** |
| `G50-5` | LATAM: 0 en plano, **con control nativo propio en castellano y portugués** | repos distintos | 168 filas nativas leídas | negativo, **pero es el cero mejor sostenido de esta KB** |
| `G50-6` | **CERO repositorios EJECUTADOS, 14.º pase consecutivo.** Barato aquí: `basyx-python-sdk` es MIT y trae un servidor AAS completo. | repos ejecutados | 333 | **n/a — es POLÍTICA declarada** |

## Market size — addendum del pase 51 (2026-12-17): **el plano no tiene cifra defendible y SÍ tiene una frontera de licencia que decide proyectos, así que publico la frontera**

🔴 **No se publica tamaño de mercado.** Las búsquedas obligadas devolvieron cifras agregadas de
«AI» por región (p. ej. ~254.000 M USD para North America en 2026, de una consultora) que **no
son de este plano** y cuya metodología no se puede auditar desde aquí. **Citarlas como tamaño del
plano sería inventar.** Lo que sí es medible y decide un encargo:

| Magnitud medida | Valor | Cómo se midió |
|---|---|---|
| Repos en plano leídos uno a uno | **43** | censo por vocabulario de práctica + lectura de filas |
| Masa de estrellas, T1 / T2 / T3 | **18.019 / 52.768 / 10.023** | suma commiteada en `compose/pase51_custodia_de_la_clave_gate.py` |
| Masa permisiva, T2 vs T3 | **23.410 vs 6.858 ⇒ 3,41×** | misma puerta, con su cota sellada de 10× |
| Repos **sin concesión alguna** | **4 de 43** | 7 nombres de fichero probados por repo |
| Agentes en plano | **27 censados, 13 leídos, 13 de consumo** | `home assistant MCP agent LLM` |
| Plataformas desplegables hoy | **6** | `verticals/solutions.md`, pase 51 |

📌 **La frontera que de verdad vale dinero en este plano:** de las seis plataformas,
**dos permiten entregar producto cerrado sin fricción** (Matter SDK, Apache-2.0; Shaka Packager,
BSD-3), **tres exigen cortar por proceso** (Zigbee2MQTT GPL-3.0, Z-Wave JS UI MIT sobre un
ecosistema mixto, openHAB EPL-2.0) y **una no admite firmware cerrado en absoluto** (ESPHome, cuyo
runtime embarcado es GPL-3.0).

## Regional-insert pointer — pase 51

Los cuatro bloques regionales de este pase están **DENTRO** del único `## Opportunities by region`,
uno por región, con la cabecera `### Actualización del pase 51 (2026-12-17) — …`:
**North America**, **EMEA**, **APAC** y **LATAM**. **No hay sección LATAM-only**, y no se ha
creado ninguna cabecera regional nueva. Verificado por la puerta heredada del pase 50
(`_chequeo_ancla_regional`, ancla con **regex de línea completa**: `^## Opportunities by region$`
casa **1** vez como línea y decenas como subcadena, así que un `in` corrompería el fichero).

## Citability & gaps — addendum del pase 51 (2026-12-17): **6 brechas, `G51-1..G51-6`, cada una con unidad, denominador y signo del error**

| Brecha | Qué falta | Unidad y denominador | Signo del error |
|---|---|---|---|
| `G51-1` | Repos en plano en portugués/castellano **sin afiliación escrita** | 4 repos identificados, sobre 36 filas nativas leídas | **LATAM infravalorada**: si tuvieran afiliación, la región sube |
| `G51-2` | Afiliación de `Koenkk/zigbee2mqtt` y del resto del sustrato T2 | 0 de 19 repos de T2 declaran país | **EMEA infravalorada**: el mayor repo del plano queda sin región |
| `G51-3` | Domicilio del autor de `XiaomiGateway3` frente al origen del aparato | 1 repo, 2.822★ | **APAC sobrevalorada** si se cuenta el autor; se contó sólo el aparato |
| `G51-4` | Serie temporal de commits por escalón, para ver si la RED empuja T1→T2 | 0 series; 43 repos con una sola foto | **Indeterminado**: no se puede decir el signo sin la serie |
| `G51-5` | Control nativo **intrarregional de APAC** (zh/ja/ko) | 0 consultas nativas sobre 4 regiones | **APAC infravalorada**: su cero es MÁS DÉBIL que el de LATAM |
| `G51-6` | Texto primario de FCC Parte 15, DMCA §1201, RED 2014/53/UE y Reglamento 2023/2854 | 4 de 4 hosts rechazados (`HTTP 403`) | **Todo instrumento normativo de este pase es SECUNDARIO** |

🔴 **`G51-6` es ajuste de entorno, no carencia de investigación (32.º pase consecutivo de la
flota).** Ninguna afirmación regulatoria de este pase se apoya en el texto de la norma.

## Market size — addendum del pase 52 (2026-12-17): **el plano no tiene cifra de mercado defendible y SÍ tiene un UMBRAL JURÍDICO que decide proyectos, así que publico el umbral**

🔴 **No publico tamaño de mercado para «herramientas de patentes».** Las fuentes secundarias
alcanzables mezclan *IP management*, *legal tech* y *patent analytics* con definiciones
incompatibles, y **las primarias están rechazadas** (ver `G52-1`). Lo que sí es **exigible y
verificable byte a byte** es esto:

| Unidad | Valor medido | Fichero de control |
|---|---|---|
| Ficheros **Apache-2.0** del plano **con** «Grant of Patent License» | **7 / 7 (100 %)** | Tabla de anclas en `repos/foundations.md`, pase 52 |
| Ficheros **MIT** del plano **con** cláusula de patente | **0 / 8 (0 %)** | Ídem |
| Ancla Apache-2.0 canónica de GitHub | **11.357 B / `sha256 c71d239df917`** | `patsnap/patent-literature-search-mcp` **y** `JIBSN/epo-ops-mcp-server` (dos dueños, hash idéntico) |
| Longitudes distintas de Apache-2.0 sobre 7 ficheros | **5** (10.173 · 11.327 · 11.357 · 11.358 · 11.359) | Ídem — **la longitud no identifica licencia** |
| Longitudes distintas de MIT sobre 8 ficheros | **8** (1.056 … 1.102) | Ídem |
| **Tasa de concesión del plano** | **37 / 71 = 52,1 %** (`NONE` 29, `NOASSERTION` 5) | Censo de `repos/trending.md`, pase 52 |
| Estrellas del plano leído | **21.549**, de las que **~16.200 (75 %)** son **(L4) adquisición** | Ídem |
| Razón etiqueta / vocabulario de práctica | **10.719 / 58 = 184,8×** | Ídem |

📌 **El umbral que decide un proyecto:** si el entregable **practica** una invención, **MIT no
aporta defensa de patente ninguna** y `MIT OR Apache-2.0` **deja la elección al receptor**. En
este plano, «permisiva» y «con concesión de patente» **no son la misma propiedad**.

## Regional-insert pointer — pase 52

Los cuatro bloques regionales de este pase están **DENTRO** de `## Opportunities by region`, uno
por región, sin bloque `Global`: **North America** (volcado masivo ⇒ bases de datos), **EMEA**
(API OPS ⇒ clientes), **APAC** (sin canal útil ⇒ **redacción**, 75 % de las estrellas) y **LATAM**
(sin canal ⇒ **raspadores**, 4 artefactos, ninguno con concesión legible).

## Citability & gaps — addendum del pase 52 (2026-12-17): **6 brechas, `G52-1..G52-6`, cada una con unidad, denominador y signo del error**

- **`G52-1` — fuentes primarias: 4 de 4 RECHAZADAS** (`uspto.gov`, `epo.org`, `wipo.int`,
  `patentscope.wipo.int` → el proxy no permite el host). **33.º pase consecutivo.** 🔴 **Es ajuste
  de entorno, NO carencia de investigación.** Consecuencia declarada entera: **35 U.S.C. §154,
  EPC Art. 93 y PCT Art. 21 NO se leyeron**; todo instrumento normativo de este pase es
  **SECUNDARIO**. Signo del error: **desconocido**, porque no hay lectura que comparar.
- **`G52-2` — la clase se asigna por lo ESCRITO EN EL REPO.** `gh api repos/{owner}/{repo}` y
  `users/{login}` siguen **DENEGADOS** para terceros (**11.º pase**). Unidad: repos atribuidos /
  repos del plano. **Toda ausencia regional es COTA SUPERIOR DE LO MEDIBLE, no ausencia.** Signo:
  **subestima** la presencia de toda región.
- **`G52-3` — tres repos del plano quedan SIN atribuir y se dice:** `r14dd/patent` (572★),
  `AI-Growth-Lab/PatentSBERTa` (124★) y `dan2097/patent-reaction-extraction` (116★) **no declaran
  afiliación en el repo**. 🔴 En el tercero la tentación era fuerte: **cita USPTO y EPO, pero como
  FUENTE DE DATOS, no como procedencia.** Denominador: 3 / 71 = **4,2 %** del plano.
- **`G52-4` — la atribución EMEA tiene DOS calidades distintas y no se promedian:**
  `patent-dev/epo-ops` va por **línea de copyright del LICENSE** (declaración jurídica, fuerte);
  `FHG-IMW/epo-ops` va por **handle de organización** (débil); `ip-tools` va por **objeto del
  repo** (la más débil de las tres). Signo: **sobreestima** EMEA si se cuentan las tres igual.
- **`G52-5` — LATAM: 4 artefactos, 18★ sumadas, 0 con concesión legible.** Y
  `propriedade industrial in:name` = **0** ⇒ **la oficina latinoamericana tampoco publica**.
  Unidad: artefactos con licencia / artefactos LATAM = **0/4**.
- **`G52-6` — la tasa de concesión (52,1 %) se mide sobre 71 filas de CABEZA POR ESTRELLAS**, no
  sobre las 10.719 de la etiqueta. Signo: **sobreestima** la concesión del plano entero, porque la
  cola larga tiene menos licencia que la cabeza, no más.

## Market size — addendum del pase 53 (2026-12-19): **el plano NO tiene cifra de mercado defendible, y lo que sí tiene es un RATIO que decide dónde se gasta el presupuesto**

🔴 **No publico tamaño de mercado para «identidad y delegación de agentes».** No existe como
categoría separada en las fuentes secundarias alcanzables: se mezcla con IAM, con *agentic AI* y con
seguridad, y **las primarias están rechazadas** (`G53-1`). Lo que **sí** es exigible y verificable
en la misma llamada a la API es esto:

| Unidad | Valor medido | Fichero de control |
|---|---|---|
| Fila 1 de **transporte** (MCP) | **93.010★** (`modelcontextprotocol/servers`) | `agents/top.md`, pase 53 |
| Fila 1 de **delegación** | **608★** (`VibeTensor/attestix`) | Ídem |
| **Ratio delegación / transporte** | **0,0065 ⇒ 153×** | Ídem |
| Cabeza **entera** de delegación (10 filas) | **1.139★** | Ídem |
| Sustrato **no agéntico** (`spiffe/*`, 3 repos) | **4.838★** | `repos/foundations.md`, pase 53 |
| **Ratio sustrato / capa agéntica** | **4,2×** | Ídem |
| Permisivas en la cabeza del plano | **10 / 10 = 100 %** (6 Apache-2.0, 4 MIT) | `agents/top.md` |
| Permisivas en la capa de **motor** (9 plataformas) | **6 / 9 = 66,7 %** (1 AGPL-3.0, 1 MPL-2.0, 1 NOASSERTION) | `verticals/solutions.md` |
| Filas de la cabeza **paradas > 4 meses** | **2 / 10 = 20 %** | `agents/trending.md` |
| Nombres de repo **caducados** sobre 12 probados | **2 / 12 = 16,7 %** | §375 |
| Etiquetas de licencia de blog **erróneas** sobre 6 | **2 / 6 = 33,3 %** | §379 |

📌 **La cifra que un director de estudio necesita no es el TAM: es el 153×.** Dice que el
presupuesto del cliente se está yendo entero al transporte (que ya está resuelto y es gratis) y
**cero a la autoridad** (que no lo está). Ese desequilibrio **es** la oportunidad, y está medido.

## Regional-insert pointer — pase 53

Los cuatro bloques regionales de este pase están **DENTRO** de `## Opportunities by region`, uno
por región, **sin bloque `Global`**: **North America** (protocolo + *runtime*, IBM/Red Hat y AWS,
todo Apache-2.0), **EMEA** (🔴 **implementación, NO cumplimiento — predicción fallada**, Zalando
MIT), **APAC** (🔴 **hueco informado: 0 artefactos atribuibles**, y es la región que más legisla) y
**LATAM** (**0 en el plano**; `delegacion agente in:name` = 0; insignia regional sin licencia y
parada 17 meses).
⚠️ **Líneas MEDIDAS al cerrar este pase, no heredadas** (el pase 80 de `travel` encontró el puntero
anterior desviado entre 44 y 66 líneas): **1859 · 3919 · 5733 · 7825**, cada una verificada
caminando hacia arriba hasta su `### <Región>` — censo **1/1/1/1**.

## Citability & gaps — addendum del pase 53 (2026-12-19): **6 brechas, `G53-1..G53-6`, cada una con unidad, denominador y signo del error**

- **`G53-1` — fuente primaria de normalización: RECHAZADA.** `datatracker.ietf.org` **no resuelve**
  en este entorno (**34.º pase consecutivo sin host primario**). Consecuencia declarada entera:
  **`draft-ietf-wimse-aims`, `draft-klrc-aiagent-auth` y `draft-sweeney-wimse-credential-delegation`
  NO SE LEYERON.** Todo lo que §382 dice sobre estado de adopción, alcance del recarterizado del WG
  OAuth y contenido de ODIS es **SECUNDARIO**. Signo del error: **desconocido**, no hay lectura que
  comparar. 🔴 **Es ajuste de entorno, NO carencia de investigación.**
- **`G53-2` — la clase y la región se asignan por lo ESCRITO EN EL REPO.** `gh api
  repos/{owner}/{repo}` y `users/{login}` siguen **DENEGADOS** para terceros (**12.º pase**).
  Unidad: repos atribuidos / repos del plano = **3 / 10**. **Toda ausencia regional es COTA SUPERIOR
  DE LO MEDIBLE.** Signo: **subestima** la presencia de toda región.
- **`G53-3` — siete de las diez filas de la cabeza quedan SIN atribuir y se dice:** `attestix`
  (608★), `agent-passport-system` (161★), `atlas` (135★), `cyvisguard` (61★), `theauth` (26★),
  `chancery` (26★) y `agent-auth` (15★) **no declaran afiliación en el repo**. 🔴 **La tentación era
  fuerte en dos de ellas: el nombre del propietario sugiere región. NO SE USÓ** — obligación 52.
  Denominador: **7 / 10 = 70 %** del plano sin procedencia.
- **`G53-4` — APAC: 0 artefactos y la ausencia NO es simétrica con LATAM.** En LATAM la ausencia
  está **confirmada por censo en lengua** (`delegacion agente in:name` = 0, denominador conocido);
  en APAC **no hay censo equivalente** porque no probé consultas en japonés, coreano ni chino.
  Unidad: consultas de lengua ejecutadas = **LATAM 3 / APAC 0**. Signo: **subestima APAC más que
  LATAM**, y las dos ausencias **no se deben leer igual**.
- **`G53-5` — la licencia sale de la ETIQUETA de la API, no de los BYTES.** Este pase **no abrió
  ningún fichero `LICENSE`** salvo el de `rossoctl` (Apache-2.0, leído). Los pases 49–52 demostraron
  que la etiqueta y los bytes **discrepan** (`NOASSERTION` sobre fichero no canónico, ramas por
  defecto distintas, doble licencia `OR`). Unidad: licencias leídas por bytes / licencias publicadas
  = **1 / 23**. Signo: **desconocido en dirección**, pero los precedentes dicen que el error aparece
  sobre todo en `NOASSERTION` — y aquí hay **3** (`modelcontextprotocol/servers`, `authentik`,
  `odoo`), **todos citados como `NOASSERTION` y ninguno como permisivo.**
- **`G53-6` — el ratio 153× se mide sobre FILAS 1, no sobre poblaciones.** `agent authorization
  in:name` = 229 y `model context protocol in:name` = 954 ⇒ el ratio **por población** sería **4,2×**,
  no 153×. **Las dos cifras son ciertas y miden cosas distintas**: 153× es concentración de
  atención, 4,2× es número de proyectos. Signo: **153× exagera** si se lee como «hay 153 veces más
  proyectos». **Se publica con su denominador para que no se lea así.**

## Market size — addendum del pase 54 (2026-12-19): **el plano tiene una cifra de transacciones que circula mucho y NO es verificable; lo que sí tiene es un RATIO interno reproducible**

- 🔴 **La cifra que todo el mundo cita y que aquí NO se da por buena:** que x402 habría procesado
  **165 millones de transacciones de agente** a mediados de 2026. **Fuente secundaria única, sin
  denominador, sin definición de «transacción» y sin método.** ⚠️ **No se publica como dato de
  mercado; se publica como CITA con su defecto.** **Grado C.**
- 🔴 **Segunda cifra, igual de circulada e igual de floja:** que una fundación con Visa, Mastercard y
  Stripe respalda el protocolo, **y a la vez** que el protocolo pasó a la **Linux Foundation** en
  julio de 2026. **Las dos afirmaciones vienen de fuentes distintas y son difíciles de conciliar.**
  🟢 **Lo que SÍ se midió, y es el único dato duro de gobernanza de este pase:** `coinbase/x402` es
  **`NOMBRE_CADUCADO`** y el nombre vigente es **`x402-foundation/x402`**. **El traspaso a una
  entidad neutral está medido; CUÁL entidad, no.**
- 🟢 **Lo reproducible, y es lo que debe usarse en una propuesta — RATIOS INTERNOS, no dólares:**
  - Cabeza del plano **6.877★** frente a cabeza de la delegación (pase 53) **608★** ⇒ **×11,3**.
  - Cabeza del sustrato **47.056★** (`hyperswitch`) frente a cabeza del protocolo **6.877★** ⇒
    **×6,8**: **el cimiento preexistente es casi siete veces el protocolo nuevo.**
  - Token (`x402`, cabeza 6.877★) frente a nombre en prosa (`agentic payment`, cabeza 30★) ⇒ **×229**.
- ⚠️ **Y la advertencia de método que deja este pase sobre los propios números de esta KB:** los
  `total_count` del pase 53 **reproducen exactos** y la cabeza **por repositorio** también
  (`VibeTensor/attestix` = 608★ hoy; `chanceryhq/chancery` = 26★ hoy), **pero el agregado de 93.010★
  que el pase 53 atribuyó al transporte NO se reproduce desde la consulta que dejó anotada.**
  ⇒ **Un agregado de estrellas sin su consulta al lado no es un dato, es una anécdota.** Obligación 59.

## Regional-insert pointer — pase 54

Los cuatro bloques regionales de este pase están **DENTRO** de `## Opportunities by region`
(aseverado **ÚNICO como línea completa**, línea **204**), uno por región y **sin bloque `Global`**:
**North America** (protocolo entregado a fundación neutral + regla privada de red),
**EMEA** (🔴 **plataforma, NO cumplimiento — predicción fallada por segunda vez consecutiva**),
**APAC** (🔴 **hueco de ATRIBUCIÓN, no de suministro: la pieza mayor del plano no es atribuible por
evidencia de repositorio**) y **LATAM** (**0 en el plano**, riel real de 117 repos mal empaquetado).

⚠️ **Líneas MEDIDAS al cerrar este pase, no heredadas**, cada una verificada **caminando hacia arriba
hasta su `### <Región>`** — censo **1/1/1/1**:

| Región | Línea del empalme | Sube a `### <Región>` en |
|---|---|---|
| North America | **1887** | 206 |
| EMEA | **3972** | 1913 |
| APAC | **5817** | 3999 |
| LATAM | **7941** | 5844 |

🔴 **Nótese que las líneas de las CABECERAS regionales se movieron respecto del pase 53** (que midió
206 · 1887 · 3946 · 5764): ahora son **206 · 1913 · 3999 · 5844**, porque los empalmes de este pase
se insertaron **de abajo arriba** y cada bloque desplaza a los de debajo. **Por eso el puntero se
MIDE al cerrar y nunca se hereda.**

## Citability & gaps — addendum del pase 54 (2026-12-19): **6 brechas, `G54-1..G54-6`, cada una con unidad, denominador y signo del error**

- **`G54-1` — las dos reglas privadas de red NO se verificaron contra su texto.** Las *Core Rules* de
  Visa (octubre de 2026) y Mastercard Agent Pay se citan **sólo por comentario jurídico y prensa**.
  Unidad: cláusula. Denominador: **0 de 2 textos primarios leídos**. Signo del error: **desconocido**,
  porque el texto **no es público** ⇒ **no es una brecha cerrable desde aquí**. **Grado C.**
- **`G54-2` — el calendario del PSR queda en discrepancia declarada.** Acuerdo provisional 11/2025,
  Coreper 04/2026, plenario señalado **14/12/2026**, **sin constancia de adopción**. Unidad: fecha.
  Denominador: **0 de 1 verificación contra el Diario Oficial**. Signo: **las fuentes secundarias
  tienden a ADELANTAR** la vigencia. **Se publican las tres fechas, no un promedio.**
- **`G54-3` — la pieza MÁS GRANDE del plano no tiene atribución regional.** `juspay/hyperswitch`
  (47.056★) no da evidencia de región **dentro del repo**: `README.md` sin `Bangalore`/`India`/
  `Singapore`, `LICENSE` Apache-2.0 **sin línea de titular**. Unidad: repositorio. Denominador:
  **1 de 1 pieza cabecera sin atribuir**. Signo: **la ausencia de evidencia NO es evidencia de
  ausencia** ⇒ cualquier conteo regional que la incluya es **cota superior**. **Causa raíz:
  `gh api users/{login}` DENEGADO, 13.º pase consecutivo.**
- **`G54-4` — el nombre vigente de `vendure-ecommerce/vendure` NO se resolvió.** La puerta dice
  `NOMBRE_CADUCADO` y este pase **no buscó a dónde se movió**. Unidad: repositorio. Denominador:
  **1 de 2 caducados resueltos** (`coinbase/x402` sí, éste no). Signo: **falta un dato, no sobra**.
- **`G54-5` — el censo de `x402` se validó por la CABEZA, no por la cola.** Se leyeron **15 de 5.968**
  filas y las 15 son del plano. Unidad: repositorio. Denominador: **15/5.968 = 0,25 %**. Signo:
  **la limpieza medida en la cabeza SOBREESTIMA la limpieza del censo entero**; un plano joven
  acumula ruido en la cola. **No se afirma que las 5.968 sean limpias.**
- **`G54-6` — «el reembolso y la disputa no existen en el plano» es una afirmación NEGATIVA y por
  tanto la más débil del pase.** Se apoya en que x402 declara no cubrirlo y en que ninguna de las
  seis piezas de la Receta 126 lo trae. Unidad: capacidad. Denominador: **6 piezas inspeccionadas**,
  no el ecosistema. Signo: **podría existir fuera de las seis** ⇒ **se lee como «no está en la ruta
  recomendada», no como «no existe».**

## Market size — addendum del pase 55 (2026-12-19): **el plano NO tiene cifra de mercado propia, y lo que tiene es un RATIO INTERNO reproducible**

🔴 **Se declara antes que nada: «mercado de la firma de modelos» NO EXISTE como categoría medida.**
No hay casa de análisis que lo dimensione, y **no se inventa una cifra ni se deriva de otra mayor.**
Lo que sí se puede publicar, porque se midió y se puede re-ejecutar, es la **partición interna del
plano en estrellas**, con sus consultas:

| Piso | Cabeza | ★ | Consulta |
|---|---|---|---|
| Formato | `safetensors/safetensors` | **4.086** | `safetensors in:name` = 279 |
| Escáner | `protectai/modelscan` + `mmaitre314/picklescan` | **1.256** | `modelscan in:name` = 47 · `picklescan in:name` = 3 |
| Firma | `sigstore/model-transparency` + `ossf/model-signing-spec` | **285** | `model-transparency in:name` = 35 · `model signing in:name` = 21 |

**Ratios: formato/firma = ×16,1 · escáner/firma = ×4,4 · formato/escáner = ×3,3.**
⚠️ **Son estrellas, no dinero**, y la estrella es un indicador de atención, no de gasto. **Se publica
como lo que es: una partición de atención dentro de un plano, re-ejecutable con cinco consultas.**

**Las cifras de contexto que SÍ tienen fuente, citadas y no fusionadas:** MarketsandMarkets proyecta
el mercado de IA de **North America en 254,86 B$ en 2026** hacia **1,36 T$ en 2031** (**27,0 % CAGR**);
BCC Research cita *guidance* de capex de hiperescalares de **~190 B$ (Microsoft FY2026)**, **220 B$
(Amazon)** y **195–205 B$ (Alphabet)**. 🔴 **Eso es capex de empresa, no tamaño de mercado, y mezclar
las dos cosas es el error que esta KB lleva evitando 55 pases.** GitHub Octoverse cuenta **>4,3
millones de repositorios relacionados con IA**.

## Regional-insert pointer — pase 55

Los cuatro bloques regionales de este pase están **DENTRO** de `## Opportunities by region`
(aseverado **ÚNICO como línea completa**, línea **204**), uno por región y **sin bloque `Global`**:
**North America** (herramienta + especificación, **y celda de regulador VACÍA tras verificar que el
mandato citado por OWASP no existe**), **EMEA** (**plataforma por TERCERA vez — la regla de
cumplimiento queda refutada, no retirada**), **APAC** (🥇 **clase nueva: auditoría de la afirmación
de apertura de un programa de Estado**) y **LATAM** (**0 con cinco consultas, y con los cuatro
sentidos de `firma` separados**).

⚠️ **Líneas MEDIDAS al cerrar este pase, no heredadas**, cada una verificada **caminando hacia arriba
hasta su `### <Región>`** — censo **1/1/1/1**:

| Región | Línea del empalme | Sube a `### <Región>` en |
|---|---|---|
| North America | **1913** | 206 |
| EMEA | **4030** | 1944 |
| APAC | **5903** | 4058 |
| LATAM | **8065** | 5935 |

🔴 **Las cabeceras regionales se movieron otra vez respecto del pase 54** (que midió 206 · 1913 ·
3999 · 5844): ahora son **206 · 1944 · 4058 · 5935**, porque los empalmes se insertaron **de abajo
arriba** y cada bloque desplaza a los de debajo. **Por eso el puntero se MIDE al cerrar y nunca se
hereda** — y el pase 80 de `travel` documentó un desvío heredado de entre 44 y 66 líneas.

## Citability & gaps — addendum del pase 55 (2026-12-19): **6 brechas, `G55-1..G55-6`, cada una con unidad, denominador y signo del error**

- **`G55-1` — la afirmación de que existe un mandato NSA/CISA de firma de modelos NO se sostiene, y
  la fuente que la hace es un borrador de OWASP.** Unidad: documento. Denominador: **0 de 1
  documento primario localizado**. Signo del error: **la fuente secundaria SOBREAFIRMA** — lo que hay
  (`PP-26-4956`, 1–2/12/2026) es post-cuántico y cubre **software y firmware**, no modelos.
  **Se publica el hueco, no la afirmación.**
- **`G55-2` — la cuota de licencias del plano se midió sobre 13 filas, no sobre el censo.** Unidad:
  repositorio. Denominador: **13 de 279+47+35+21+3**. Signo: **la cabeza SOBREESTIMA la higiene de
  licencia de la cola**. No se afirma que el censo entero sea 69 % permisivo.
- **`G55-3` — la atribución regional de la fila de APAC sale del CONTENIDO, no de metadatos.**
  Unidad: repositorio. Denominador: **1 de 1 fila regional de APAC**. Signo: **la ausencia de
  metadatos no es ausencia de región** ⇒ cota superior. **Causa raíz: `gh api users/{login}`
  DENEGADO, 14.º pase consecutivo.**
- **`G55-4` — el calendario del AI Act queda en discrepancia declarada.** Hito de alto riesgo
  **2026-08-02** con sanciones de **35 M€ / 7 %**, y señales de **aplazamiento de fases** recogidas
  en prensa jurídica. Unidad: fecha. Denominador: **0 de 1 verificación contra el Diario Oficial**.
  Signo: **las secundarias tienden a ADELANTAR la vigencia**. **Se publican las dos, no un promedio.**
- **`G55-5` — el salto CUANTIZACIÓN→CARGA no está cubierto por ninguna pieza y la afirmación se
  apoya en 8 piezas inspeccionadas, no en el ecosistema.** Unidad: capacidad. Denominador: **8
  piezas de substrato**. Signo: **podría existir fuera de las ocho** ⇒ se lee como **«no está en la
  ruta recomendada»**, no como «no existe». Fuente del problema: arXiv **2610.19498**, **no leído en
  el PDF primario**, sólo su enunciado.
- **`G55-6` — `55-P8` (firmantes ≫ verificadores) quedó NO EJECUTABLE y por tanto NO RESUELTA.**
  Unidad: repositorio. Denominador: **0 de 2 censos utilizables** — `model verification in:name`
  (484) es ingeniería de control y `model signature verification in:name` (41) es firma manuscrita.
  Signo: **desconocido en ambos sentidos**. **No se publica el ratio contaminado como respuesta.**

### Huecos declarados del pase 56 (`G56-1` … `G56-6`)

- **`G56-1` — la atribución regional de las 12 filas del plano sale del CONTENIDO y de la afiliación
  pública, no de metadatos.** Unidad: repositorio. Denominador: **12 de 12 filas regionales**.
  Signo: **la ausencia de metadatos no es ausencia de región** ⇒ **cota superior**.
  **Causa raíz: `gh api users/{login}` DENEGADO, 15.º pase consecutivo — y este pase mide que
  `gh api repos/{owner}/{repo}` está denegado IGUAL**, lo que amplía la causa que `G55-3` atribuyó
  sólo al primero.
- **`G56-2` — todas las afirmaciones sobre papers de arXiv salen de resúmenes de buscador.**
  Unidad: documento. Denominador: **0 de 4 PDF primarios leídos** (2606.20520, 2609.21284,
  2610.15991, 2611.19295). Signo: **la secundaria SOBREAFIRMA**. 🔴 **Causa: `arxiv.org` NO RESUELVE
  desde esta sesión.** Las cifras de **5,2 s / 2,6 s / 303 ms** se publican **con esa cota**.
- **`G56-3` — el estado de revisión del borrador de cierre queda EN DISCREPANCIA, sin resolver.**
  Unidad: revisión. Denominador: **0 de 1 verificación contra Datatracker**. Datatracker sirve
  **-01**; Zenodo describe **-02** y **-03**; una incidencia de GitHub da **-03 (2026-10-30)**.
  🔴 **Causa: `datatracker.ietf.org` NO RESUELVE.** **Se publican las tres lecturas, no un número.**
- **`G56-4` — el calendario del AI Act sigue en discrepancia declarada, igual que en `G55-4`.**
  Hito de alto riesgo **2026-08-02** frente a señales de **aplazamiento de fases** en prensa
  jurídica. Unidad: fecha. Denominador: **0 de 1 verificación contra el Diario Oficial**.
  Signo: **las secundarias tienden a ADELANTAR la vigencia**. **Se publican las dos.**
- **`G56-5` — las fechas regulatorias de LATAM no se verificaron contra texto primario.**
  Unidad: fecha. Denominador: **0 de 3** (Ley 21.719 de Chile ~mayo-2026, firma uruguaya del
  convenio del CoE, restricciones del TSE brasileño). Signo: **desconocido**.
- **`G56-6` — la cuota de licencias del plano se midió sobre 12 filas, no sobre el censo, y el
  propio censo está concentrado.** Unidad: repositorio. Denominador: **12 filas, 8 dueños, 3 con
  contenido independiente**. Signo: **la cabeza SOBREESTIMA la higiene de la cola ×2,4** (33,3 % del
  plano frente a 80,0 % del substrato). **No se afirma que el censo entero sea permisivo en un 80 %.**

### Puntero regional del pase 56 — **MEDIDO EN CÓDIGO, no heredado**

Bloque único `## Opportunities by region` en la **línea 204**, aseverado **ÚNICO como línea
completa**. Las cuatro regiones, caminando hacia arriba hasta su `###`:
**North America 206 · EMEA 1973 · APAC 4109 · LATAM 6012**, y el bloque cierra en
**8224** (`## Posicionamiento Globant`). ⚠️ **Estas cifras son las POSTERIORES a la inserción de este
pase, es decir las que un lector del fichero ya commiteado va a medir** — el pase 80 de `travel`
cazó a su predecesor publicando las cifras PREVIAS y quedando desviado entre 44 y 66 líneas en las
cuatro regiones. **Aun así: MIDE, NO HEREDES.** **Censo de empalmes 1/1/1/1, insertados DE ABAJO ARRIBA.**
⚠️ **`technology` tiene CUATRO regiones y NO tiene bloque `Global`** — igual que `travel`, y conviene
no asumirlo para la siguiente KB.

### Tamaño de mercado — las cifras de este pase, cada una con su clase de fuente

| Cifra | Valor | Clase de fuente |
|---|---|---|
| Mercado IA North America 2026 → 2031 | **254.860 → 1.359.550 M$** | 🔴 Previsión de **proveedor** |
| Organizaciones EMEA en madurez temprana | **~2/3** | Analista (IDC) |
| Proyectos de IA discontinuados en EMEA | **59 %** | Analista (IDC) |
| APAC escalando en toda la empresa | **26 %** | Encuesta (KPMG) |
| APAC con infraestructura de datos en tiempo real insuficiente | **49 %** | Proveedor (Confluent) |
| LATAM sobre el mercado global de **aplicaciones** de IA | **~15–20 %** | Índice institucional (ILIA 2025) |
| Claves de API sin alcance acotado, y cascada de revocación implementada | **93 %** / **0 %** | 🔴 **Auditoría de UN proveedor, no referencia independiente** |

⚠️ **La última fila es la más citable y la más frágil del pase: se publica con su clase, y no se
convierte en "el 93 % de la industria".**

### Huecos declarados del pase 57 (`G57-1` … `G57-5`)

- **`G57-1` — ninguna fecha legal de este pase es primaria.** `eur-lex.europa.eu` y
  `artificialintelligenceact.eu` **bloqueados** (403 del proxy), como ya lo estaban `arxiv.org` y
  `datatracker.ietf.org`. Unidad: fecha. Denominador: **0 de 5** fechas del Digital Omnibus leídas en
  el Diario Oficial. Signo del error: **desconocido**; las fuentes secundarias **concuerdan entre sí**,
  lo que reduce la varianza pero **no el sesgo común**.
- **`G57-2` — la localización del dueño es INMEDIBLE desde este entorno.** `repos/{owner}/{repo}` y
  `users/{login}` están bloqueados por el alcance de la sesión. ⇒ **La atribución regional de este
  pase descansa en EL ESTATUTO QUE CADA REPOSITORIO PERSIGUE, no en la geografía del dueño.**
  Unidad: repositorio. Denominador: **0 de 8** filas con país verificado. Signo: **desconocido**.
- **`G57-3` — no se buscó en chino, coreano ni japonés** (§APAC). Y es **no subsanable con este
  instrumento**, porque `in:name` no admite no-ASCII (§415): un censo en esas escrituras daría cero
  estructural. Denominador: **3 lenguas de 3**. Signo: **negativo** (subestima APAC).
- **`G57-4` — el reparto de licencias del plano normativo se midió sobre 8 filas, no sobre las 665.**
  Unidad: repositorio. Denominador: **8 de 665 = 1,2 %**. Signo: **la cabeza SOBREESTIMA la higiene de
  la cola** (6 de 8 con fichero de licencia frente a una cola donde `NONE` domina la muestra de 12).
- **`G57-5` — el reloj del art. 19 se evaluó LEYENDO la documentación de `aiact-audit-log`, no
  ejecutándolo.** Unidad: artefacto. Denominador: **0 de 1 ejecutados**. Signo: **desconocido**, y es
  el hueco que más me gustaría cerrar: el comportamiento por defecto de Object Lock **se afirma desde
  el README**, no desde una ejecución (ver §417 sobre por qué no se reintentó).

### Puntero regional del pase 57 — **MEDIDO EN CÓDIGO, no heredado**

Bloque único `## Opportunities by region` en la **línea 204**, aseverado **ÚNICO como línea completa**.
Las cuatro regiones, caminando hacia arriba hasta su `###`, **medidas DESPUÉS de insertar los cuatro
empalmes de este pase** (que es lo que medirá quien lea el fichero ya commiteado):
**North America 206 · EMEA 1998 · APAC 4162 · LATAM 6093**, y el bloque cierra en **8348**
(`## Posicionamiento Globant`).
⚠️ **Estas cinco cifras se CORRIGIERON tras medirlas: al redactar el empalme escribí 206/2001/4165/6096
y cierre 8341 —estimadas sumando líneas— y la medición real dio 206/1998/4162/6093 y cierre 8348,
con desvíos de +3/+3/+3/−7. Se deja constancia del error y de su corrección en vez de publicar la
estimación.** Es la quinta vez en esta KB que el puntero regional se desvía, y la primera en que el
desvío lo comete —y lo caza— el mismo pase. **Censo de empalmes 1/1/1/1, insertados DE ABAJO ARRIBA.**
⚠️ **`technology` tiene CUATRO regiones y NO tiene bloque `Global`** — tercera KB seguida igual, y
aun así **no se asume para la siguiente: se mide.**
🔴 **El puntero del pase 56 declaraba `EMEA 1973 · APAC 4109 · LATAM 6012` y cerraba en `8224`, y esas
cifras eran las CORRECTAS para el fichero tal como quedó.** Se verificaron hoy en código antes de
tocar nada: **4 de 4 exactas.** **Primer pase de esta KB en que el puntero heredado NO estaba
desviado** — se dice, porque el 80 de `travel` cazó al suyo con 44–66 líneas de desvío y el aviso
"MIDE, NO HEREDES" sigue valiendo: **hoy midió y hoy coincidió.**

### Tamaño de mercado — las cifras de este pase, cada una con su clase de fuente

| Cifra | Valor | Clase de fuente |
|---|---|---|
| Aplazamiento anexo III del AI Act | **2026-08-02 → 2027-12-02** | 🔴 **Despacho/proveedor; EUR-Lex BLOQUEADO** |
| Aplazamiento anexo I del AI Act | **2027-08-02 → 2028-08-02** | 🔴 **Despacho/proveedor; EUR-Lex BLOQUEADO** |
| Suelo de conservación del art. 19 | **6 meses** | 🔴 Secundaria concordante (no primaria) |
| Organizaciones EMEA en madurez temprana | **~2/3** | Analista (IDC, n=673) |
| Proyectos de IA discontinuados en EMEA | **59 %** | Analista (IDC, n=673) |
| APAC escalando en toda la empresa | **26 %** | Encuesta (KPMG) |
| APAC con datos en tiempo real insuficientes | **49 %** | Proveedor (Confluent) |
| Adoptantes LATAM que planean escalar en 12 meses | **> 2/3** | Consultora (RSM 2026) |
| Organizaciones LATAM con gobernanza formal de IA | **< 1 de cada 5** | Consultora (RSM 2026) |
| Estrellas del substrato de observabilidad que son copyleft de red | **76,8 %** | 🟢 **Medición propia 2026-12-19** |
| Repos que LEEN el AI Act frente a los que lo ESCRIBEN | **665 / 1** | 🟢 **Medición propia 2026-12-19** |

⚠️ **Las dos últimas filas son las únicas de medición propia y las únicas reproducibles con la
consulta al lado. Las nueve primeras son de terceros y no se promedian entre sí.**

## Market size — addendum del pase 58 (2026-12-19): **el plano SÍ tiene cifra de mercado y la dispersión es 1,23× entre analistas mayores — lo raro no es el rango, es que NO EXISTE TABLA AUDITADA**

| Magnitud | Cifra | Clase de fuente |
|---|---|---|
| Cuota de NVIDIA en ingresos de aceleradores de IA, 1.º semestre 2026 | **75 % – 81 %** | Analista (recopilación de prensa financiera) |
| Cuota de NVIDIA según IDC | **81 %** | Analista mayor |
| Cuota de NVIDIA proyectada 2026 (Silicon Analysts) | **~75 %** | Analista |
| Cuota de NVIDIA en ingresos de procesadores de IA (Morgan Stanley) | **~85 %** | Banco de inversión |
| Cuota de NVIDIA en GPU de centro de datos | **~92 %** | Analista — ⚠️ **otra unidad: GPU de CD, no aceleradores** |
| Ingresos AMD Instinct 2025 | **7.000 – 8.000 M$** (≈ 5 – 7 % del total) | Analista |
| Consenso Visible Alpha para MI400 en 2026 | **≈ 7.200 M$** (≈ 25 % de las ventas de CD de AMD) | Consenso de analistas (S&P Global) |
| Cuota de Intel en GPU de IA | **≈ 1 %** | Analista |

⚠️ **Dispersión entre las cuatro cifras comparables (75 · 75 · 81 · 85) = 1,23×.** Es **la dispersión
MÁS BAJA que ha medido esta KB** —frente a 4,09× en garantía de edad, 6,7× en DMARC, 12× en el precio
del QWAC de `travel` 80—. **Y aun así no se promedian**, por la razón que la propia fuente declara:
🔴 **no existe tabla auditada de cuota de aceleradores de IA**, y **la cuota por INGRESOS favorece
estructuralmente a NVIDIA porque sus chips se venden con prima de precio**. El 92 % **no entra en el
promedio: mide otra cosa** (GPU de centro de datos, no aceleradores).

🥇 **La cifra que de verdad ordena este plano no es ninguna de esas, y es medición propia:**

| Magnitud | Valor | Fuente |
|---|---|---|
| `cuda in:name` / `rocm in:name` | **16,04×** (45.987 / 2.867) | 🟢 **Medición propia 2026-12-19** |
| Plugin de Kubernetes del dominante / del segundo (★) | **9,7×** (3.948 / 405) | 🟢 **Medición propia 2026-12-19** |
| Compilador neutral / runtime del dominante (★) | **3,9×** (41.880 / 10.847) | 🟢 **Medición propia 2026-12-19** |
| Suite que PRUEBA la portabilidad / compilador (★) | **0,006×** (237 / 41.880) | 🟢 **Medición propia 2026-12-19** |

⇒ **El foso medido en código (16,04× en repositorios) es MÁS ESTRECHO que el medido en dinero
(≈ 5× : 81 % contra 16 % del resto) y MUCHO más estrecho que el de ecosistema de despliegue (9,7×).**
**Las tres son ciertas y miden cosas distintas: código escrito, dinero facturado y herramienta
operable.** Quien cite una sola de ellas como «el foso de CUDA» está eligiendo su conclusión.

## Regional-insert pointer — pase 58

**MEDIDO EN CÓDIGO al cerrar, no heredado** (el pase 80 de `travel` encontró el puntero de su
predecesor desviado entre 44 y 66 líneas en las cuatro regiones):

| Región | Cabecera `###` | Empalme del pase 58 |
|---|---|---|
| North America | línea **206** | línea **1998** |
| EMEA | línea **2026** | línea **4190** |
| APAC | línea **4217** | línea **6148** |
| LATAM | línea **6173** | línea **8428** |

Bloque `## Opportunities by region`: líneas **204–8459**, **aseverado ÚNICO como línea completa**.
**Censo verificado en código: 4/4 empalmes, los 4 dentro del bloque y bajo su propia región.**
**`technology` tiene CUATRO regiones y no usa bloque `Global` dentro de este apartado.**

## Citability & gaps — addendum del pase 58 (2026-12-19): **5 brechas, `G58-1` … `G58-5`, cada una con unidad, denominador y signo del error**

- **`G58-1` — El expediente jurídico de ZLUDA es PRENSA TÉCNICA DE 2024, no fuente primaria.**
  No hay demanda, ni carta, ni documento de AMD legible desde aquí. **Unidad:** documentos primarios
  leídos = **0 de 1**. **Signo del error: desconocido** — la historia puede estar matizada en
  cualquier dirección. **Lo que sí es medición propia: el repositorio está vivo, 15.294★, empujado
  2026-12-13.**
- **`G58-2` — La LOCALIZACIÓN del dueño es INMEDIBLE desde esta sesión.** `repos/{owner}/{repo}` y
  `users/{login}` están bloqueados por el alcance (**16 llamadas denegadas en una tanda**). La
  atribución regional de este pase descansa en **la sede conocida del titular corporativo y en el
  idioma del artefacto**, no en geografía medida. **Denominador: 0 de 20 filas con residencia
  verificada.** **Signo del error: desconocido.**
- **`G58-3` — La pila del tercer fabricante NO ESTÁ EN GITHUB: CANN se publicó en GitCode.**
  Todo censo de este pase mide un universo que **excluye por arquitectura** la capa alternativa de
  APAC. **Unidad:** repositorios CANN censados en GitCode = **0** (no se midió; el host no se sondeó).
  🔴 **Signo del error: NEGATIVO y de tamaño desconocido** — lo publicado sobre APAC es **cota
  inferior**.
- **`G58-4` — No hay medición de código de este plano en portugués ni en español.** La consulta que
  parecía darla (`cuda in:name language:portuguese` = 45.987) resultó ser **el total sin filtrar**,
  porque `language:` se descarta en silencio con valores que no son lenguajes de programación.
  **Signo del error: la cifra retirada era POSITIVA (inflaba LATAM).**
- **`G58-5` — Ningún artefacto de TERCEROS ejecutado, 18.º pase consecutivo.** El pase 56 retiró esa
  deuda como **no tomable desde este entorno** tras dos denegaciones del clasificador de permisos, y
  el 57 y el 58 la respetan en vez de reintentarla por otra vía. **Lo ejecutado hoy es código
  propio** (`compose/pase58_portabilidad_gate.py`, **12/12 OK**), **26 `git ls-remote`**, **11
  ficheros de licencia descargados y medidos byte a byte** y **24 consultas a `search/repositories`**.
  **Es limitación declarada del entorno, no deuda abierta.**

## Market size — addendum del pase 59 (2026-12-19): **el plano SÍ tiene cifra y la dispersión es 1,25× entre cuatro analistas mayores para el MISMO año — y, como en el 58, lo raro no es el rango sino que NO HAY TABLA AUDITADA**

**Cada cifra con su emisor y SIN PROMEDIAR** (la media de cuatro metodologías distintas no es una
cifra, es un artefacto):

| Emisor | Mercado de *application modernization services* | Año | Base anterior |
|---|---|---|---|
| **Future Market Insights** | **24,35 B USD** | 2026 | 21,90 B USD (2025) |
| **GII Research** | **26,43 B USD** | 2026 | — |
| **Mordor Intelligence** | **27,46 B USD** | 2026 | 22,91 B USD (2025) |
| **Fortune Business Insights** | **30,36 B USD** | 2026 | — (⚠️ llega por entrada secundaria que la cita, no por el informe) |

🔴 **Dispersión = 30,36 / 24,35 = 1,25× entre el mayor y el menor para EL MISMO AÑO.** Comparable al
**1,23×** que el pase 58 midió en su plano. ⇒ 📌 **Dos planos seguidos con dispersión ~1,25× entre
analistas mayores: el rango NO es señal de mercado inmaduro, es el ancho normal del instrumento.**

**Horizonte largo, también sin promediar:** MarketsandMarkets **51,45 B USD para 2031** (CAGR 14,6 %) ·
Polaris **81,24 B USD para 2034** (desde 20,55 B en 2025) · Fortune **92,08 B USD para 2034** ·
Technavio **+24,97 B USD de incremento 2025–2030** (CAGR 16,2 %).
⚠️ **Polaris y Fortune difieren en 10,84 B USD para el MISMO año terminal (2034): 1,13×.**

**Reparto regional, y concuerda con lo medido en código:** Technavio dice que **North America domina**
y Future Market Insights que **EE. UU. es el mayor mercado nacional con el 36,8 %**. ⇒ **La región que
escribe el motor y el cerrojo es también la que más paga por el servicio**, lo que explica **por qué
el cerrojo se redacta contra competidores norteamericanos y no contra nadie más.**

⚠️ **Cota de método, repetida del 58 porque sigue siendo cierta: NINGUNO de estos emisores publica
tabla auditada ni metodología abierta.** Son resúmenes comerciales de informes de pago. **No se ha
comprobado una sola metodología subyacente** y se dice.

## Regional-insert pointer — pase 59

**MEDIDO EN CÓDIGO AL CERRAR, no heredado** (el 58 avisó de que el puntero del 57 estaba desviado, y
el 80 de `travel` cazó el suyo con 44–66 líneas de desvío).

| Región | `###` de la región | Empalme del pase 59 | Comprobación |
|---|---|---|---|
| North America | 206 | **2026** | caminando hacia arriba hasta su `###` |
| EMEA | 2059 | **4250** | ídem |
| APAC | 4288 | **6244** | ídem |
| LATAM | 6278 | **8564** | ídem |

**`^## Opportunities by region$` aseverado ÚNICO como línea completa: 1 ocurrencia.**
**Cuatro regiones, cuatro empalmes, censo 1/1/1/1. Insertados DE ABAJO ARRIBA** para que los números
de línea de los anteriores siguieran siendo válidos durante la propia inserción.

## Citability & gaps — addendum del pase 59 (2026-12-19): **6 brechas, `G59-1` … `G59-6`, cada una con unidad, denominador y signo del error**

- **`G59-1` — la doctrina oficial de licencia NO se pudo leer en origen.** `docs.openrewrite.org` **no
  resuelve DNS en esta sesión** (está fuera de los dominios permitidos de la política de red). ⇒ Lo
  que esta KB publica sobre el reparto Apache-2.0 / *source available* **viene del FICHERO DE LICENCIA
  descargado en crudo** (`raw.githubusercontent.com`, fuente primaria) **y de resúmenes de búsqueda**,
  **no de la página de doctrina**. **Signo del error: desconocido.** La página podría matizar casos que
  aquí se enuncian sin matiz.
- **`G59-2` — las fechas del AI Act son SECUNDARIAS.** El corrimiento de agosto de 2026 a «finales de
  2027 o más allá» procede de consultoras y despachos, **no del texto oficial**. **No se publica como
  fecha firme.** Signo del error: probablemente **optimista** sobre la firmeza del calendario.
- **`G59-3` — la atribución regional por dueño es CIEGA.** `search/repositories` **no devuelve
  localización del dueño** y `repos/{owner}/{repo}` está **bloqueado (403)**. ⇒ El «0 de 22 filas
  APAC» es **ausencia de evidencia**, con denominador 22. Signo del error: **subestima APAC**, igual
  que el 58 subestimó APAC por vivir su pila en GitCode. **Segundo pase consecutivo con el mismo sesgo
  y la misma región.**
- **`G59-4` — la ley del 422 es 4 de 5, no 5 de 5.** `facebook/jscodeshift`, `getgrit/gritql`,
  `All-Hands-AI/OpenHands` y `codemod-com/codemod` **se probaron renombrados por `HEAD` idéntica**;
  **`sourcegraph/scip` dio 422, está VIVO y NO se resolvió.** **No se cuenta como quinto acierto.**
- **`G59-5` — la pieza LATAM no tiene repositorio verificable.** Safira / SafeRefactorImpact (UFCG,
  Brasil) se sostiene en **publicaciones de 2013–2014**; **no se localizó repositorio mantenido ni
  página viva**. ⇒ **No entra en las 22 filas del sustrato** y la afirmación regional se publica
  **como aporte académico sin código vivo**, no como herramienta adoptable.
- **`G59-6` — la cifra de mercado no tiene tabla auditada.** Cuatro emisores, **1,25× de dispersión
  para 2026**, **cero metodologías comprobadas**. Unidad: **B USD**. Signo del error: desconocido y
  **probablemente al alza**, porque son resúmenes comerciales de informes de pago.

## Market size — addendum del pase 60 (2026-12-19): **el plano NO tiene cifra propia, y en el adyacente el peor dato no es la dispersión ENTRE analistas sino la de un analista CONTRA SÍ MISMO**

🔴 **No existe una categoría de informe «machine unlearning» y por eso no publico ningún tamaño para el
plano.** Es una decisión, no un olvido: **noveno pase consecutivo** en que esta KB se niega a inventar
una cifra donde no hay categoría.

**Lo que sí está cuantificado es el adyacente — tecnologías de mejora de la privacidad (PET)**, y se
publica **con su editor al lado y sin promediar**, para el **mismo año base 2026**:

| Editor | Cifra 2026 | Horizonte declarado |
|---|---|---|
| Grand View Research | **4,6 B USD** | 12,1 B USD en 2030 (CAGR 25,3 %) |
| Knowledge Sourcing | **4,65 B USD** | 12,8 B USD en 2031 (CAGR 22,5 %) |
| Fortune Business Insights | **5,03 B USD** | 31,25 B USD en 2034 (CAGR 25,66 %) |
| Dimension Market Research (informe A) | **5,1 B USD** | 42,7 B USD en 2035 |
| The Business Research Company / Research and Markets | **5,52 B USD** | 14,3 B USD en 2030 (CAGR 26,9 %) |
| Dimension Market Research (informe B) | **6,3 B USD** | 50,4 B USD en 2035 |

**Dispersión entre editores: 6,3 / 4,6 = 1,37×.** 🔴 **Mi sobre predijo ≥ 1,5× y por tanto `60-P10`
FALLA en su umbral; se dice y no se reinterpreta.**

🥇 **Pero el dato que de verdad informa es otro, y es peor que el rango: `Dimension Market Research`
se contradice A SÍ MISMO — 5,1 B USD y 6,3 B USD para el MISMO año base, en dos informes suyos**
(1,24× de dispersión **intra-editor**). 📌 **`60-L3`: la dispersión intra-editor es una especie nueva
en esta KB y es estrictamente peor que la inter-editor, porque la inter-editor puede explicarse por
definiciones distintas del mercado y la intra-editor no puede explicarse por nada.** ⇒ **Regla
operativa: antes de citar un rango de mercado hay que comprobar si alguno de sus extremos lo pone el
MISMO editor dos veces.**

**Dato regional del adyacente, con su editor:** North America = **36 %** de los ingresos de 2025
(Fortune Business Insights). **Homomorphic encryption ≈ 20 %** del mercado 2026 (Knowledge Sourcing).

## Regional-insert pointer — pase 60

**MEDIDO EN CÓDIGO AL CERRAR, no heredado** (el 59 confesó haber escrito a mano un puntero desviado en
tres de cuatro regiones y haberlo cazado sólo porque la comprobación corrió).

| Región | `###` de la región | Empalme del pase 60 | Comprobación |
|---|---|---|---|
| North America | 206 | **2060** | medido tras insertar, caminando hacia arriba hasta su `###` |
| EMEA | 2080 | **4310** | ídem |
| APAC | 4337 | **6328** | ídem |
| LATAM | 6361 | **8691** | ídem |

**`^## Opportunities by region$` aseverado ÚNICO como línea completa: 1 ocurrencia (línea 204).**
**Cuatro regiones, cuatro empalmes, censo 1/1/1/1. Insertados DE ABAJO ARRIBA** para que los números de
línea de los bloques superiores siguieran siendo válidos durante la propia inserción.
⚠️ **Los `###` de EMEA, APAC y LATAM se DESPLAZARON** respecto del pase 59 (2059→2080, 4288→4337,
6278→6361) **precisamente porque este pase insertó encima**: por eso el puntero se publica medido
DESPUÉS de insertar y no antes.

## Citability & gaps — addendum del pase 60 (2026-12-19): **7 brechas, `G60-1` … `G60-7`, cada una con unidad, denominador y signo del error**

| # | Brecha | Unidad y denominador | Signo del error |
|---|---|---|---|
| `G60-1` | **No hay método de prueba de borrado en pesos publicado por ninguna autoridad.** El NIST define el término (AI 100-2e2025) y no lo verifica | artefactos normativos de verificación / 0 de los reguladores consultados (NIST, UE) | **Ninguno**: la ausencia es el hallazgo, no una laguna de mi búsqueda |
| `G60-2` | **`users/{login}` devuelve 403** en esta sesión ⇒ **no hay atribución regional por ubicación declarada** | 10 dueños consultados / 10 fallidos | **Indeterminado**: no sesga hacia una región, ciega a todas por igual |
| `G60-3` | **`60-P6` (APAC ≥ EMEA) NO SE PUDO EJECUTAR** y no se declara acertada | 1 predicción / 1 sin ejecutar | **Hacia la sobre-afirmación si se hubiera cobrado**; se deja sin cobrar |
| `G60-4` | **8 de 10 `README.md` del censo no declaran afiliación**; los 2 que la dan, la dan de terceros | 10 README en crudo / 8 sin pista | **Conservador**: no atribuyo |
| `G60-5` | **Las cifras de mercado PET son todas de editores comerciales**, ninguna de primera mano, y una se contradice a sí misma | 6 cifras / 6 de editor comercial | **Al alza**: este tipo de informe tiende a sobreestimar |
| `G60-6` | **No se EJECUTÓ ninguno de los repositorios de terceros citados** (Milvus, Qdrant, `open-unlearning`…): las afirmaciones sobre su comportamiento de borrado vienen de preprints y documentación, no de una prueba mía | 9 plataformas / 0 ejecutadas | **Al alza en confianza**: un borrado que no he probado puede ser peor de lo descrito, no mejor |
| `G60-7` | **`archived` no discrimina en este plano** (0/100) y la vigencia se apoya sólo en `pushed_at` | 100 repos / 0 archivados declarados | **Al alza**: un repo parado puede estar más muerto de lo que `pushed_at` sugiere |

## Market size — addendum del pase 61 (2026-12-19): **el plano NO tiene cifra propia, y en el adyacente el peor defecto no es la dispersión sino un ERROR DE UNIDAD de 916× que un analista mayor publica sin corregir**

**El plano de la clase de apertura no tiene mercado medido:** nadie vende «clasificación de apertura
de modelos» como categoría. **La adyacente que sí está cuantificada es el análisis de composición de
software (SCA)**, y sus cifras para **2026** son éstas, **cada una con su dueño y sin promediar**:

| Fuente | Cifra para 2026 | CAGR declarado | Clase de fuente |
|---|---|---|---|
| **Fortune Business Insights** | **469,50 M USD** (→ 2.036,70 M en 2034) | 20,13 % | Editor comercial |
| **Coherent Market Insights** | **674,4 M USD** (→ 1.868,8 M en 2033) | 15,7 % | Editor comercial |
| **SNS Insider** | **382,34 M USD** *(año base 2025)* (→ 2.140,72 M en 2035) | 18,93 % | Editor comercial, vía nota de prensa |
| **Technavio** | *oportunidad* de **1,32 B USD** | 24,9 % (2025–2030) | Editor comercial, **otra definición** |
| 🔴 **Mordor Intelligence** | **430,12 *BILLION* USD** (→ 981,62 B en 2031) | 17,95 % | Editor comercial |

**Dispersión entre las dos cifras comparables de 2026: 674,4 / 469,50 = 1,44×.**
🔴 **Mi predicción `61-P10` puso el umbral en ≥ 1,5× y FALLA — segundo pase consecutivo que falla por
poco (el 60 dio 1,37×)** ⇒ 📌 **el umbral está mal calibrado: la dispersión entre analistas mayores
para el mismo año se agrupa en 1,3–1,45×, no por encima de 1,5×. Se corrige aquí y no se vuelve a
predecir 1,5× sin motivo.**

🥇 **Y el defecto que de verdad importa no es la dispersión: es la UNIDAD.** Mordor publica **430,12
mil millones de dólares** para un mercado que sus competidores sitúan en **0,4–0,7 mil millones** —
**un factor 916×**, que es con casi total seguridad *millions* escrito como *billions*. ⇒ **Es la
misma especie que el pase 60 documentó (un analista contradiciéndose a sí mismo), y es PEOR: aquí la
cifra no se contradice, simplemente está en otra escala y nadie la ha corregido.**
**Regla operativa: ninguna cifra de analista entra en una propuesta sin una comprobación de
plausibilidad de orden de magnitud contra otro analista.**

🔵 **Cifras de terceros que SÍ cito, con su dueño y su reserva:** **0 de 40** modelos no cerrados
(de una revisión de **68**, mayo de 2026) calificaban como *Open Source AI* — *comentario de sector,
no auditoría*. **Apache y MIT suman el 76 %** de las licencias de los modelos abiertos más usados, y
**OpenRAIL es la mayor categoría no-OSI** — *análisis de un tercero sobre un volcado del hub*.
**Epoch AI** estima que los modelos abiertos fueron **~4 meses** por detrás de la frontera cerrada
durante 2026. **Qwen superaba los 100.000 derivados** en marzo de 2026 *(informe USCC)*.
🟢 **Contables primarios y de primera mano (medidos por mí en GitHub el 2026-12-19, úsense en vez de
un pronóstico):** `model card in:name` **3.106** · `spdx in:name` **708** · `license classifier
in:name` **224** · `openrail in:name` **197** · `aibom in:name` **155** · `open weights in:name`
**92** · `model openness in:name` **6**.

## Regional-insert pointer — pase 61

**MEDIDO EN CÓDIGO AL CERRAR, no heredado.**

| Región | `###` de la región | Empalme del pase 61 | Comprobación |
|---|---|---|---|
| North America | **206** | **2081** | medido tras insertar, caminando hacia arriba hasta su `###` |
| EMEA | **2106** | **4364** | ídem |
| APAC | **4403** | **6428** | ídem |
| LATAM | **6463** | **8819** | ídem |

**`^## Opportunities by region$` aseverado ÚNICO como línea completa: 1 ocurrencia (línea 204).**
**Cuatro regiones, cuatro empalmes, censo 1/1/1/1. Insertados DE ABAJO ARRIBA** (LATAM → APAC → EMEA
→ North America) para que los números de línea de los bloques superiores siguieran siendo válidos
durante la propia inserción.
⚠️ **Los `###` de EMEA, APAC y LATAM se DESPLAZARON respecto del pase 60** (2080→**2106**,
4337→**4403**, 6361→**6463**) **precisamente porque este pase insertó encima**: por eso el puntero se
publica medido DESPUÉS de insertar. ✅ **Y el puntero del pase 60 era EXACTO** (declaró 206/2080/4337/6361
y eso es lo que medí al abrir) — **tras el desvío de 44–66 líneas que `travel` 80 denunció en su
antecesor, aquí la disciplina aguantó.**

## Citability & gaps — addendum del pase 61 (2026-12-19): **6 brechas, `G61-1` … `G61-6`, cada una con unidad, denominador y signo del error**

| # | Brecha | Unidad y denominador | Signo del error |
|---|---|---|---|
| `G61-1` | **`opensource.org` no resuelve desde esta sesión** (fuera de los dominios permitidos) ⇒ **la lista de validación de la OSAID y el texto de la definición NO se leyeron en primera fuente**, sino a través de resúmenes de buscador | 1 host / 1 bloqueado; 5 nombres de modelo citados de segunda mano | **Indeterminado**: no sesga a una región, pero **los nombres validados podrían estar desactualizados**; se declara y no se presenta como lectura directa |
| `G61-2` | **Los términos de los PESOS que viven fuera de GitHub no se comprobaron** (Gemma y Qwen3 los publican en el *hub*) ⇒ para esos dos el escaneo del repo da un **falso limpio** | 5 familias comprobadas / 2 con términos fuera del alcance | **Al alza en confianza**: lo que hay fuera suele ser MÁS restrictivo, no menos |
| `G61-3` | **`repos/{owner}/{repo}` sigue rechazado** en esta sesión («access not enabled») ⇒ no hay `topics`, ni `subscribers`, ni ficheros por API; todo vino de `search/repositories` y de `raw.githubusercontent.com` | n repos consultados / 100 % por el sustituto | **Indeterminado**: ciega por igual a todos los repos |
| `G61-4` | **La receta 141 no detecta licencias de pesos alojadas fuera del árbol del repositorio**, y se dice en la propia receta | 4 pasos / 1 con cobertura parcial | **Al alza en confianza**: puede declarar citable un campo que no lo es |
| `G61-5` | **Las cifras de mercado SCA son todas de editor comercial**, ninguna de primera mano, **y una está en una unidad equivocada por un factor 916×** | 5 cifras / 5 de editor comercial / 1 con error de unidad | **Al alza**: este tipo de informe tiende a sobreestimar, y aquí además de forma grosera |
| `G61-6` | **CERO repositorios de TERCEROS ejecutados** (`lfai/model_openness_tool`, `licensee`, `scancode` no se corrieron): lo que digo de su comportamiento viene de su documentación y de su código, no de una ejecución mía. **Lo único ejecutado es mi propio gate** | 3 herramientas citadas / 0 ejecutadas | **Al alza en confianza**: una herramienta que no he corrido puede clasificar peor de lo que documenta. **Hereda `G60-6`; es política de sesión, no olvido** |

## Market size — addendum del pase 62 (2026-12-19): **el plano NO tiene cifra propia, y en el adyacente la dispersión del año MEDIDO es 1,65× mientras la del año PRONOSTICADO es 23,1× — la fuente no empeora con el tiempo, empeora con la EXTRAPOLACIÓN**

🔴 **Primero, lo que no hay: el plano de la instrucción de agente NO tiene cifra de mercado
autónoma.** Nadie vende `AGENTS.md`. No hay licencias, no hay suscripciones, no hay certificación.
**Cualquier cifra que se le cuelgue a este plano viene del adyacente**, que es el de los asistentes
y agentes de codificación, y se dice de dónde sale cada una.

### El mercado adyacente, por analista, SIN PROMEDIAR

| Analista | 2025 | **2026** | Horizonte | CAGR declarado |
|---|---|---|---|---|
| Gartner (20-05-2026) | — | **9,8–11 mM USD** *(valor anualizado a abril de 2026, no previsión)* | — | — |
| Grand View Research | 8,5 mM USD | **10,3 mM USD** | 42,8 mM USD (2033) | 22,5 % |
| Meticulous Research | 4,60 mM USD | **9,80 mM USD** | 68,71 mM USD (2036) | 21,5 % |
| Mordor (*enterprise AI coding agent*) | 10,42 mM USD | **14,18 mM USD** | 45,83 mM USD (2031) | 26,44 % |
| Mordor (*AI code generation*) | 11,8 mM USD | **16,13 mM USD** | 78,97 mM USD (2031) | 37,39 % |
| MarketsandMarkets | 8,14 mM USD | — | **127,05 mM USD (2032)** | 48,1 % |
| Market Glass | 3,8 mM USD | — | **5,5 mM USD (2032)** | 5,6 % |

### 🥇 El hallazgo, ejecutado en la puerta y no estimado a ojo

| Cociente | Sus dos cadenas literales | Valor |
|---|---|---|
| Dispersión del año **MEDIDO** (2026) | `Mordor (AI code generation) 16,13` / `Meticulous Research 9,80` | **1,65×** |
| Dispersión del año **PRONOSTICADO** (2032) | `MarketsandMarkets (2032) 127,05` / `Market Glass (2032) 5,5` | **23,1×** |
| Cuánto peor dispersa el pronóstico | `23,1` / `1,65` | **14,0×** |

📌 **`62-L5`: la dispersión entre analistas mayores NO es una propiedad de la fuente, es una
propiedad del HORIZONTE.** Sobre el año que se puede comprobar, los siete analistas caben en un
factor 1,65× — **concordancia inusualmente buena para esta KB, que lleva varios pases midiendo
dispersiones de 2× a 12×**. Sobre 2032 el mismo conjunto de analistas se abre **23,1×**, y los dos
extremos no se diferencian en el tamaño de hoy sino en el **CAGR que eligen**: 48,1 % frente a 5,6 %,
es decir **un factor 8,6× en la única variable que nadie puede verificar.**

⚠️ **Consecuencia práctica, y es la que importa en una propuesta:** **citar el año en curso es
razonablemente seguro; citar 2030-2036 es citar un supuesto de CAGR disfrazado de medición.**
Si hay que dar una cifra de 2026 para el mercado adyacente, **el rango honesto es 9,8–16,1 mM USD**
y se dice que es un rango, no un punto. 🔴 **Y se repite la cautela de siempre: `enterprise AI
coding agent`, `AI code assistants` y `AI code generation` NO son el mismo mercado — parte de la
dispersión de 1,65× es DEFINICIÓN, no desacuerdo.**

🔴 **Cifra del sobre cobrada como FALLO PARCIAL:** `62-P10` predijo *dispersión ≥ 2× entre analistas
mayores para el MISMO año*. **La medición da 1,65× ⇒ el umbral NO se alcanza y se dice.** La mitad
*«el plano no tiene cifra autónoma»* sí se cumple. **No se reescribe el umbral a posteriori para
convertir el fallo en acierto.**

## Regional-insert pointer — pase 62

**Medido en código al cerrar, no heredado** (el pase 80 de `travel` encontró el puntero de su
predecesor desviado entre 44 y 66 líneas en las cuatro regiones).

| Región | Línea del empalme `### Actualización del pase 62` | Verificado caminando hacia arriba hasta su `###` |
|---|---|---|
| North America | **2107** | ✅ 1/1 |
| EMEA | **4438** | ✅ 1/1 |
| APAC | **6535** | ✅ 1/1 |
| LATAM | **8972** | ✅ 1/1 |

**`^## Opportunities by region$` aseverado ÚNICO como línea completa.** Las cuatro cabeceras
regionales (`### North America`, `### EMEA`, `### APAC`, `### LATAM`) siguen siendo **4 y sólo 4**
dentro del bloque, y **este plano NO tiene bloque `Global`** — los cuatro empalmes son regionales.
**Censo ejecutado: 1/1/1/1.** Cada empalme se verificó caminando hacia ARRIBA desde su línea hasta
encontrar su `###` regional, en código, no por orden de aparición.
🔴 **Estas cuatro líneas son válidas en el commit de este pase y NO deben copiarse en el pase 63:
cualquier inserción anterior las desplaza. MIDE, NO HEREDES.**

## Citability & gaps — addendum del pase 62 (2026-12-19): **6 brechas, `G62-1` … `G62-6`, cada una con unidad, denominador y signo del error**

| # | Brecha | Unidad y denominador | Signo del error si se ignora |
|---|---|---|---|
| `G62-1` | `total_count` de `search/code` es un **ESTIMADO cuantizado**: `1.421.312`, `1.148.928`, `472.064`, `182.528`, `80.256` son todos múltiplos de potencias de 2 | ficheros; denominador = el índice de código de GitHub, de tamaño no publicado | **indeterminado** — no se sabe si redondea arriba o abajo; **no citar con precisión de unidad** |
| `G62-2` | La cifra cuenta **FICHEROS, no repositorios**. Un monorepo con 40 paquetes aporta 40 | ficheros / repositorios: **relación desconocida** | **permisivo** — sobreestima la adopción por organización |
| `G62-3` | 🔴 **`gh api users/{login}` RECHAZADO** (*«sessions are bound to their configured repositories»*) ⇒ **ninguna atribución regional por localización del dueño es posible**; se usó la lengua de la descripción como *proxy* | 100 repos del top de `topic:agents-md` | **ambos sentidos** — el pase 50 midió que la lengua no es la región y el 51 lo vio fallar al revés |
| `G62-4` | **`arxiv.org` NO RESUELVE desde esta sesión** (`getaddrinfo ENOTFOUND`) ⇒ la fuente PRIMARIA sobre el efecto de `AGENTS.md` en la eficiencia de los agentes (y su cifra de «más de 60.000 repositorios») **no se pudo abrir ni verificar, y por eso NO se cita como dato** | 1 artículo | **conservador** — se omite una cifra en vez de citarla sin verificar |
| `G62-5` | La cifra de **1.421.312** y la de «**1,4 millones al 27-11-2026**» de una fuente secundaria **coinciden**, lo que sugiere que esa fuente usó `filename:` — pero **no se pudo confirmar** qué operador usó | 2 cifras | **permisivo** — una coincidencia no es una confirmación |
| `G62-6` | **Las 9 herramientas del plano NO se ejecutaron** (ver `62-P12`, fallo declarado): su comportamiento real, su cobertura y sus falsos positivos **son desconocidos**; lo publicado es su metadato y su README | 0 de 9 ejecutadas | **permisivo** — un README promete más de lo que un binario cumple |
