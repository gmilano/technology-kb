---
industry: technology
region: Global
updated: 2026-12-24
---

# 🏭 Verticales de partida — Technology

> Plataformas reales y funcionales, customizables con una capa agentic arriba.
> Modelo: partir de algo que ya opera un equipo de ingeniería, no de un framework vacío.
> Todas re-verificadas el **2026-11-23**: existencia, estrellas y **licencia leída del archivo**.
>
> **Este archivo reemplaza una fila de ejemplo** (`| — | — | — | — | Por completar |`) que
> estuvo publicada como dato 142 días y se compila como entidad literal. **17 filas reales en el pase 8, cero
> filas de ejemplo.**
>
> **Pase 10:** cinco plataformas del **plano de ejecución** —Casdoor, OpenFGA, SPIRE,
> MCP Context Forge y SkillHub, **las cinco Apache-2.0**— porque la capa que este pase encontró
> faltante (autorizar e identificar al agente **en el momento de la llamada**) no se resuelve con
> una librería: se resuelve con sistemas que un equipo opera. **Y dos trampas nuevas donde más
> duele:** `netbird` (31 231★) es BSD-3-Clause **excepto su control plane, que es AGPL-3.0**, y
> `mksglu/context-mode` (34 419★) es **Elastic License 2.0**, no open source. **27 filas reales en el pase 10,
> cero filas de ejemplo.**
>
> **Pase 12:** **tres plataformas nuevas del plano de legado**, y por una vez **no son de 2026 ni
> son de un autor solo**: **Zowe** (EPL-2.0) y **Galasa** (EPL-2.0) son de la **Open Mainframe
> Project / Linux Foundation**, y **GnuCOBOL** es el compilador libre que permite correr el COBOL
> del cliente en CI. **Las tres tienen entre 16 y 139 estrellas** — contra 152 472★ del grafo de
> código que no toca el mainframe. **El respaldo institucional y la tracción social apuntan para
> lados opuestos, y acá conviene el institucional.** ⚠️ Ninguna de las tres es MIT ni Apache:
> dos EPL-2.0 y una **GPL+LGPL+GFDL**. **30 filas reales, cero filas de ejemplo.**
>
> **Pase 11:** no se agregan plataformas —**ninguna de las piezas medidas este pase es un sistema
> que un equipo opera**, son librerías y CLIs, y se listan en `repos/foundations.md` donde
> corresponde—. Lo que sí entra son **tres trampas de licencia nuevas**, y dos caen justo encima
> del plano que al cliente le falta: `FailproofAI/failproofai` (10 135★) es **MIT + Commons
> Clause**, que **bloquea la consultoría misma**, y `hardenrun/aif` (1 963★) es un **binario
> propietario en beta con recall remoto**. Más `debpalash/VoiceStudio` (117 079★, **AGPL-3.0**).
> **27 filas reales, cero filas de ejemplo — y la honestidad de no inflar la tabla.**
> **Pase 9:** cinco plataformas del **plano de entrega** —Woodpecker CI, Dependency-Track,
> Apache DevLake, Keploy y Chainloop, **las cinco Apache-2.0**— porque la compuerta que agrega
> este pase necesita sistemas que un equipo opera, no librerías que se importan. Y **dos trampas
> nuevas en la capa donde más duelen**: las dos plataformas de feature flags más citadas del
> mercado son copyleft (**Unleash AGPL-3.0**, **Flipt con GPL-3.0 en su `LICENSE`**), y los feature
> flags son justamente la forma estándar de desplegar código escrito por un agente sin apostar
> todo. **22 filas reales, cero filas de ejemplo.**
> **Pase 8:** **RAGFlow**, la plataforma desplegable del plano de contexto — el equivalente a Odoo
> para "del documento del cliente al agente", y faltaba. Apache-2.0, 94 593★. Y dos trampas nuevas
> en la tabla de abajo: **Morphik** (BUSL-1.1 con techo de **USD 2 000/mes**) y **Airbyte**
> (Elastic License 2.0, prohíbe el servicio gestionado a terceros).
> **Pase 7:** tres plataformas de **costo y medición** —Helicone, OpenMeter y OptScale, las tres
> Apache-2.0— porque el plano de costo que agrega este pase necesita una consola, y la más citada
> del segmento (Arize Phoenix) está bloqueada por licencia para una oferta gestionada.
> **Pase 6:** Odoo, que era la referencia canónica de ERP open source y faltaba.

## Plataformas recomendadas

| Plataforma | Repo | Licencia (verificada) | Stars | Stack | Caso de uso |
|------------|------|----------------------|-------|-------|-------------|
| **Backstage** | [backstage/backstage](https://github.com/backstage/backstage) | **Apache-2.0** | 34904 | TypeScript, Node, Postgres | Portal de developers: catálogo de servicios, dueños, plantillas, TechDocs. **La base más valiosa del vertical para AI**: su catálogo es el grafo de "quién es dueño de qué", que es exactamente el contexto que a un agente le falta para saber a quién rompe un cambio. CNCF, licencia limpia. |
| **Supabase** | [supabase/supabase](https://github.com/supabase/supabase) | **Apache-2.0** | 115376 | Postgres, Go, TypeScript | Backend completo self-hostable: Postgres + auth + storage + realtime. El atajo honesto de PoC a producción sin reescribir el backend. |
| **Grafana** | [grafana/grafana](https://github.com/grafana/grafana) | **AGPL-3.0** | 78050 | Go, TypeScript | Observabilidad y dashboards. **AGPL-3.0: se despliega como servicio separado, no se incorpora al producto.** Es la superficie donde un cliente *ya* mira sus métricas — enchufar ahí es más rápido que construir una consola nueva. |
| **Gitea** | [go-gitea/gitea](https://github.com/go-gitea/gitea) | **MIT** | 59222 | Go | Forge de Git self-hosted (repos, PRs, Actions, registry). **MIT puro y liviano**: la opción cuando el cliente no puede mandar código a un SaaS. Es donde se enganchan los agentes de review. |
| **Langflow** | [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | **MIT** | 156878 | Python, React | Constructor visual de flujos de agentes. **El único builder visual de este segmento con licencia permisiva real** — n8n y Dify, sus dos competidores obvios, no lo son (ver trampas abajo). Si hace falta que un cliente no-técnico edite el flujo, empieza acá. |
| **Appsmith** | [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | **Apache-2.0** | 41292 | Java, TypeScript | Herramientas internas sin escribir frontend. **La consola de human-in-the-loop**: donde un operador aprueba, corrige o revierte lo que hizo el agente. |
| **Temporal** | [temporalio/temporal](https://github.com/temporalio/temporal) | **MIT** | 24568 | Go, Java/TS/Python SDKs | Workflows durables. Convierte un agente que falla a veces en un proceso reintentable y auditable. Sin esto, "agente de larga duración" es una promesa sin respaldo. |
| **LibreChat** | [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat) | **MIT** | 47451 | TypeScript, Node, Mongo | Front-end de chat multi-proveedor con agentes, MCP y skills, self-hostable. **MIT**: la cáscara conversacional lista para marcar con la identidad del cliente. |
| **Onlook** | [onlook-dev/onlook](https://github.com/onlook-dev/onlook) | **Apache-2.0** | 27823 | TypeScript, React | Editor visual AI-first para diseñadores sobre código real. Cubre el hueco diseño↔código del engagement. |
| **ERPNext** | [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | 41574 | Python, MariaDB | ERP completo para el back-office de una software factory (proyectos, timesheets, facturación). **GPL-3.0, no LGPL**: a diferencia de Odoo, acá los módulos propietarios **sí** son problema. Revisar con legales antes de extender. |
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** (archivo leído, 43 529B, rama `master`) | 56040 | Python, Postgres, OWL | ERP/CRM modular: ventas, compras, inventario, contabilidad, RRHH. **La referencia canónica del vertical, y faltaba en esta KB hasta el pase 6.** **La licencia es el dato que importa y GitHub la reporta como `NOASSERTION`:** el archivo dice **LGPL-3.0** para Odoo Community. Al ser LGPL y no GPL, **un módulo propietario que se enlaza con Odoo Community es viable** — exactamente la diferencia con ERPNext (GPL-3.0), donde no lo es. Odoo Enterprise es otra cosa y es propietaria: no mezclar. Para una capa agentic encima, Community + módulo propio es el camino limpio. |
| **RAGFlow** | [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | **Apache-2.0** | 94593 | Python, TypeScript, Elasticsearch/Infinity | Motor RAG completo **desplegable como plataforma**: parsing profundo de documentos propio, gestión de knowledge bases, UI con citas trazables al fragmento de origen y API. **Es el "Odoo" del plano de contexto: se instala, el cliente lo ve funcionando sobre sus propios documentos en días, y se customiza encima.** Agregada en el pase 8, cuando esta KB midió por primera vez cómo entra el material del cliente. Apache-2.0 sin carve-out: **se puede ofrecer gestionado.** La alternativa a armar el pipeline pieza por pieza — útil justamente para el PoC que tiene que convencer. |
| **Krayin CRM** | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** | 24198 | PHP, Laravel, MySQL | CRM open source con **licencia MIT** — la rareza del segmento. Twenty (el CRM más citado) es AGPL-3.0 con archivos comerciales; Krayin no tiene esa carga. |
| **AureusERP** | [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp) | **MIT** | 12278 | PHP, Laravel, FilamentPHP | ERP moderno **MIT**. Más chico (12.3k★) pero es la única base de ERP del set sin copyleft: si el cliente exige licencia permisiva, es la única puerta. |
| **Keploy** | [keploy/keploy](https://github.com/keploy/keploy) | **Apache-2.0** (11 341B) | 19969 | Go, Docker | Plataforma de **sandboxes de producción aislados** para tests de API, integración y E2E: **genera el caso de prueba a partir del tráfico real**, no del criterio del modelo que escribió el código. Es la respuesta desplegable a la pregunta que ningún agente contesta solo: *¿este test prueba algo?* Origen **India (APAC)**. Apache-2.0 sin carve-out. |
| **Woodpecker CI** | [woodpecker-ci/woodpecker](https://github.com/woodpecker-ci/woodpecker) | **Apache-2.0** (11 380B) | 8274 | Go, Docker | CI/CD liviano self-hosted. **El par natural de Gitea**: Gitea guarda el código, Woodpecker lo construye, **y ninguno de los dos necesita salida a internet.** Es el pipeline para el cliente que no puede usar un SaaS — EMEA soberano, banca, defensa, salud. Alternativa más pesada y nativa de Kubernetes: `tektoncd/pipeline` (Apache-2.0, 9 113★, CD Foundation). |
| **Dependency-Track** | [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | **Apache-2.0** (`LICENSE.txt`) | 4507 | Java, Postgres | Plataforma de inteligencia de componentes con UI: **guarda el SBOM de cada versión desplegada y avisa cuando una dependencia vieja se vuelve vulnerable.** Es la única pieza medida que responde *"¿qué desplegamos hace seis meses que hoy es un problema?"* — **la pregunta exacta del artículo 14 del CRA, cuyo plazo de alerta temprana es de 24 horas y está vigente desde el 2026-09-11.** |
| **Apache DevLake** | [apache/devlake](https://github.com/apache/devlake) | **Apache-2.0** (25 182B) | 3205 | Go, Python, MySQL | Ingiere Git, Jira, GitHub/GitLab y CI y calcula las **métricas DORA** sobre datos del cliente, con dashboards. **Proyecto graduado de la ASF**: gobernanza de fundación, no de vendor. ⚠️ **El slug canónico es `apache/devlake`**; `apache/incubator-devlake` redirige pero está excluido del índice de búsqueda. Sustituye a `dora-team/fourkeys`, que está **archivado desde 2024-01-23**. |
| **Chainloop** | [chainloop-dev/chainloop](https://github.com/chainloop-dev/chainloop) | **Apache-2.0** (`LICENSE.md`, 11 358B) | **616** | Go, gRPC, Postgres | **La plataforma más chica de esta tabla y la más estratégica.** Se autodescribe como *infraestructura de SDLC agentic*: **registros firmados de lo que hicieron los agentes de código y los pipelines**, contrastados contra política como código. Ingiere **sesiones de IA, SBOMs, VEX, SARIF y procedencia SLSA**, sobre Sigstore. **Es el único proyecto open source medido que trata "lo que hizo el agente" como evidencia firmable**, contra un 81% de organizaciones que no sabe dónde se usa IA en su SDLC. **Se lista con la advertencia de tamaño a la vista: 616★ es poca comunidad, y conviene proponerlo sabiendo que el soporte lo pone Globant.** |
| **Helicone** | [Helicone/helicone](https://github.com/Helicone/helicone) | **Apache-2.0** (201 líneas, sin modificar) | 6293 | TypeScript, Postgres, ClickHouse | Plataforma de observabilidad y **costo por request** de LLM, self-hostable. **Agregada en el pase 7 y es la alternativa permisiva al hueco que deja Arize Phoenix** (Elastic License 2.0, ver trampas abajo): Apache-2.0 sin carve-out, así que **sí** se puede ofrecer como servicio gestionado. Es la consola donde el cliente ve lo que cuesta cada agente. |
| **OpenMeter** | [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | **Apache-2.0** | 2463 | Go, Postgres, Kafka | Medición de uso y **billing** basado en consumo. La pieza que falta cuando el cliente no sólo quiere *ver* el gasto de tokens sino **facturárselo a sus propios clientes**. ⚠️ **Ojo con el slug: `openmeter/openmeter` es un stub de 1★ sin push desde 2020-12-25.** El repo real es `openmeterio/openmeter`. |
| **OptScale** | [hystax/optscale](https://github.com/hystax/optscale) | **Apache-2.0** (`LICENSE.md`, rama `master`) | 2257 | Python, React, MongoDB | FinOps y optimización de costo multi-cloud (AWS, Azure, GCP, Alibaba, Kubernetes) **con el modelo multi-cloud ya armado**. La base para un engagement de FinOps de IA sin construir la ingesta de facturas desde cero. |
| **Casdoor** | [casdoor/casdoor](https://github.com/casdoor/casdoor) | **Apache-2.0** (`master`, 11 357B) | 14931 | Go, Vue, Postgres/MySQL | **IAM "agent-first"**: OAuth 2.0/OIDC/SAML, SSO, MFA, y por su propia descripción gateway MCP y de agentes. **Nacido en 2020 como IAM clásico (familia Casbin), así que la madurez es de IAM real** y no de un proyecto de 2026 que descubrió OAuth. Es la plataforma a desplegar cuando el cliente pregunta *"¿con qué identidad actúa el agente?"* y no tiene Entra. |
| **OpenFGA** | [openfga/openfga](https://github.com/openfga/openfga) | **Apache-2.0** (10 176B) | 6184 | Go, Postgres/MySQL | **Autorización relacional (ReBAC, estilo Zanzibar), CNCF.** Contesta *"¿este usuario puede ver este objeto?"*, que es la pregunta que OPA contesta peor. **Entra por una ruta medida, no por lista: es el motor que `stacklok/toolhive` ya consulta antes de reenviar cada tool call de MCP.** |
| **IBM MCP Context Forge** | [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | **Apache-2.0** (11 357B) | 4876 | Python | Gateway + **registry** + proxy delante de MCP, A2A y REST/gRPC, con respaldo de IBM. **Duplica la tracción de ToolHive.** Donde ToolHive aísla cada server, esto centraliza el catálogo: **se despliegan juntos, no se eligen.** |
| **SkillHub** | [iflytek/skillhub](https://github.com/iflytek/skillhub) | **Apache-2.0** (11 346B) | 5478 | — | **Registry de skills de agentes self-hosted para empresa**: publicar, versionar, auditar qué skill corre en qué agente. La contraparte de catálogo del escaneo (SkillSpector). Origen iFlytek — **relevante para un despliegue APAC con localización de datos.** |
| **SPIRE** | [spiffe/spire](https://github.com/spiffe/spire) | **Apache-2.0** (11 358B) | 2633 | Go | Implementación de referencia de **SPIFFE**, **CNCF graduado**: emite identidad de workload verificable (SVID) sin secretos estáticos. **Es el supuesto de base de todos los borradores IETF de identidad de agentes.** Se despliega, se opera y **exige expertise propia** — no es un `docker run` y listo. |
| **Zowe** | [zowe/zowe-cli](https://github.com/zowe/zowe-cli) | **EPL-2.0** | 139 | TypeScript, Node, z/OSMF | **Pase 12.** El marco open source de la **Open Mainframe Project (Linux Foundation)** para hablarle a z/OS: CLI, API y plugins. Es la puerta por la que un agente puede leer datasets, enviar jobs y consultar CICS/Db2 **sin credenciales de operador pegadas en un script**. **La plataforma de entrada del plano de legado.** Copyleft por archivo: los plugins propios se pueden mantener separados. |
| **Galasa** | [galasa-dev/galasa](https://github.com/galasa-dev/galasa) | **EPL-2.0** | 16 | Java, Kubernetes | **Pase 12.** Pruebas **de integración** automatizadas contra z/OS, también de la Open Mainframe Project. **Es la pieza operable más cercana a "probar que el sistema migrado hace lo mismo"** — el hueco que dejó `cobol-check` al ser archivado. 16★: tracción social mínima, respaldo institucional máximo. |
| **GnuCOBOL (OCamlPro)** | [OCamlPro/gnucobol](https://github.com/OCamlPro/gnucobol) | ⚠️ **GPL-3.0 (compilador) + LGPL-3.0 (runtime) + GFDL (docs)** | 72 | C, COBOL | **Pase 12.** Compilador COBOL libre: permite **correr y testear el COBOL del cliente fuera del mainframe**, en un contenedor de CI, sin licencias por MIPS. **Es lo que hace posible el expediente de equivalencia de la receta 22.** ⚠️ La API declara sólo `LGPL-3.0`: el compilador es **GPL-3.0**, leído de `COPYING`. Sin extensiones específicas de z/OS. |


## ⚠️ Lo que los listados recomiendan y no conviene tomar

| Plataforma | Por qué aparece | Por qué no |
|------------|-----------------|------------|
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | 211567★, primera opción en toda búsqueda de "automatización open source" | **Sustainable Use License — NO aprobada por OSI.** `LICENSE.md` (4445B) además establece que los archivos `.ee.`/`.ee` requieren licencia Enterprise y que **las ramas distintas de `master` no están licenciadas**. No es una base sobre la que Globant pueda construir y revender. |
| [langgenius/dify](https://github.com/langgenius/dify) | 161598★, se describe como Apache 2.0 | **Apache-2.0 modificada**: operar un **entorno multi-tenant** exige licencia comercial escrita de Dify. Un SaaS multi-cliente es precisamente el caso prohibido. |
| [nocobase/nocobase](https://github.com/nocobase/nocobase) | 24974★, aparece en listados de "open source no-code / ERP / CRM" | **Licencia propietaria** — "NocoBase License Agreement", NOCOBASE PTE. LTD. (Singapur), `LICENSE.txt` 8592B actualizado 2026-02-24. GitHub la reporta `NOASSERTION`. No es open source. |
| [twentyhq/twenty](https://github.com/twentyhq/twenty) | 61274★, el CRM open source más citado de 2026 | **AGPL-3.0** + archivos marcados `/* @license Enterprise */` bajo licencia **comercial** + algunos paquetes MIT. Tres licencias en un repo. Usable, pero exige auditoría por archivo. Krayin (MIT) evita todo el problema. |
| [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | 12367★, se lista como "open source observability" | **Elastic License 2.0**: prohíbe ofrecerlo como **servicio gestionado a terceros**. Si la oferta de Globant es observability gestionada, está bloqueado. Usar MLflow, Opik u OpenLLMetry. |
| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 31 195★, el badge de GitHub dice `NOASSERTION` y los listados lo tratan como open source | **Apache-2.0 modificada** (`LICENSE` 3298B, leído completo). Bloquea **multi-tenant** —definido como dos o más partes fuera de tu organización con workspaces separados, **cobres o no**— y la **redistribución comercial**, y prohíbe quitar el logo de la CLI y de los reportes generados. **El carve-in es preciso y conviene conocerlo: usarlo para el trabajo de tu propia organización, "incluido trabajo comercial y trabajo hecho para tus clientes", y los despliegues single-tenant operados por y para una organización, SÍ están permitidos.** Para Globant: **single-tenant por cliente es viable; SaaS multi-cliente operado por Globant, no.** Tercera variante del patrón Dify que registra esta familia de KBs. |
| [morphik-org/morphik-core](https://github.com/morphik-org/morphik-core) | 3721★, se lista como "open source multimodal RAG" y es de lo más citado para documentos visuales | **BUSL-1.1** (archivo leído). El Additional Use Grant permite uso en producción **sólo si el ingreso bruto atribuible es menor a USD 2 000 por mes**; Change Date 2029-06-18, Change License Apache-2.0. **Es el umbral más bajo medido en esta KB** y excluye cualquier engagement real. Segundo BUSL del vertical tras `rtk` (pase 7). Alternativa: RAGFlow (Apache-2.0). |
| [airbytehq/airbyte](https://github.com/airbytehq/airbyte) | 22435★, el estándar de facto de conectores de datos (~600), aparece en toda arquitectura de ingesta | **Elastic License 2.0** (archivo leído): *"You may not provide the software to third parties as a hosted or managed service"*. **Si Globant opera la plataforma para el cliente, está bloqueado**; si el cliente la opera él mismo, es viable. Misma forma que `rtk` y Arize Phoenix. Salida limpia: `dlt-hub/dlt` (Apache-2.0). |
| [Unleash/unleash](https://github.com/Unleash/unleash) | 14 337★, la plataforma de feature flags más citada, presentada como "open source" a secas | **AGPL-3.0** (`LICENSE` 34 524B leído, "GNU AFFERO GENERAL PUBLIC LICENSE"). **La trampa cae justo en la capa de mitigación**: los feature flags son *la* forma estándar de desplegar código escrito por un agente sin apostar todo. Usable desplegada como servicio separado; **no se incorpora a un producto distribuible.** Salida permisiva: `open-feature/flagd` (Apache-2.0, estándar CNCF). |
| [flipt-io/flipt](https://github.com/flipt-io/flipt) | 4 953★, la alternativa "open source" a Unleash; la API de GitHub dice `NOASSERTION` | **El `LICENSE` de `main` es el texto completo de la `GPL-3.0`** (35 150B leído). **El proyecto cambió de licencia más de una vez**, así que cualquier recuerdo de su licencia anterior está vencido: **vale el archivo de hoy.** Misma conclusión que Unleash. |
| [dora-team/fourkeys](https://github.com/dora-team/fourkeys) | La implementación de referencia de las métricas DORA, de Google, Apache-2.0 | **ARCHIVADO, sin push desde 2024-01-23.** Casi dos años muerta, justo mientras la industria discute si los agentes mejoran la entrega. Usar **Apache DevLake**. |
| [qodo-ai/qodo-cover](https://github.com/qodo-ai/qodo-cover) | 5 691★, "el agente de generación de tests", primera opción en toda lista del tema | **AGPL-3.0** y **sin push desde 2026-04-05**. Licencia copyleft *y* proyecto detenido: la peor combinación para una pieza de pipeline. La capa se cubre con mutation testing clásico (Stryker, PIT, mutmut, Infection, cargo-mutants — Apache/BSD/MIT, todos vivos). |
| [apache/ofbiz](https://github.com/apache/ofbiz) | ERP de la Apache Software Foundation, citado como "el ERP Apache" | **ARCHIVADO.** 804★, último push **2020-04-27**. Seis años sin movimiento. |
| [netbirdio/netbird](https://github.com/netbirdio/netbird) | 31 231★, red zero-trust que conecta "personas, máquinas y **agentes AI**"; se cita como BSD | **BSD-3-Clause *excepto* `management/`, `signal/`, `relay/` y `combined/`, que son AGPL-3.0** — lo dice la primera línea del `LICENSE` (1 788B). **`management/` es el control plane**, o sea la pieza que hay que desplegar. Para una oferta gestionada, el carve-out cae justo encima del producto. |
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | 34 419★, el repo más grande que devuelve `agent sandbox`; se presenta como *"free, local plugin"* | **Elastic License 2.0** (3 840B): **prohíbe ofrecerlo como servicio gestionado a terceros** y prohíbe circunvalar su license key. La API dice `NOASSERTION`, así que **ningún badge avisa**. No es base de plataforma. |
| [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | **117 079★** y push de hoy; alternativa local completa a ElevenLabs (clonado y diseño de voz, doblaje de video), aparece en todo ranking de "AI open source" de 2026 | **AGPL-3.0** (`LICENSE` 34 523B, leído: *"GNU AFFERO GENERAL PUBLIC LICENSE Version 3"*). **Copyleft fuerte con cláusula de red.** Por estrellas entraría entre los 15 repos más grandes de todo el vertical y **ningún listado menciona la licencia.** Desplegable como servicio separado para el cliente; **no se incorpora a un producto distribuible ni a una oferta gestionada de Globant sin liberar el código.** Trampa nueva del pase 11. |
| [FailproofAI/failproofai](https://github.com/FailproofAI/failproofai) | **10 135★**, *"observability and enforcement for AI agent harnesses"*; **la primera línea de su `LICENSE` dice `MIT License`** y la API dice `NOASSERTION` | **MIT + `Commons Clause v1.0`** (`LICENSE` 1 988B, leído completo). Prohíbe *"Sell"*, definido para incluir *"**fees for hosting or consulting/support services** related to the Software"*. **Es la única trampa medida por esta KB que bloquea específicamente la consultoría** y no el SaaS multi-tenant. Trampa nueva del pase 11 — y la más consecuente para el modelo de negocio de Globant. |
| [hardenrun/aif](https://github.com/hardenrun/aif) | **1 963★**, el resultado más grande de `agent firewall stars:>=200`: *"On device Firewall for Coding and Personal Agents"* | **No es open source.** `LICENSE.txt` (7 872B) es el **"AIF Beta License Agreement v1.0"** de VizopsAI, Inc.: licencia **revocable, no transferible, sólo binario**, para evaluación interna durante el beta; **prohíbe servicio hosteado o gestionado a terceros** y **construir un producto competidor**; documenta un **mecanismo de recall de versiones** (`RECALL.md`) — el proveedor puede retirar la versión que el cliente está corriendo. Trampa nueva del pase 11. |
| [abshkbh/arrakis](https://github.com/abshkbh/arrakis) | 897★, "sandbox self-hosted totalmente customizable", en todo listado de microVM | **AGPL-3.0 (34 523B) y sin push desde 2025-06-02 — 17 meses.** Copyleft fuerte **y** abandonado. |
| [mcp-router/mcp-router](https://github.com/mcp-router/mcp-router) | 2 126★, router de MCP para operar varios servers | **ARCHIVADO**: el repo declara fin de desarrollo, soporte **y updates de seguridad** el 2026-09-18. Un router de MCP sin parches de seguridad es peor que no tener router. |
| [superhq-ai/superhq](https://github.com/superhq-ai/superhq) | 295★, "plataforma de orquestación de agentes sandboxeados" | **AGPL-3.0** (34 453B). Se registra por el contraste: **`superhq-ai/shuru`, del mismo autor, es Apache-2.0.** Misma org, dos licencias — **no se asume la licencia por organización.** |

## Cómo customizar con AI

El patrón que funciona con estas plataformas, en orden:

1. **Empezar por el catálogo, no por el agente.** Backstage primero: sin el grafo de servicios
   y dueños, el agente no sabe a quién afecta lo que toca. Es el paso que más se saltea y el
   que más retrabajo causa.
2. **Exponer la plataforma como MCP server antes de escribir el agente.** Gitea, Grafana y
   Backstage tienen APIs maduras pero no tools tipadas. **Ese adaptador es el trabajo real del
   engagement**, y es donde queda la IP reutilizable.
3. **Agentes sobre tools tipadas, nunca sobre la base de datos.** El agente llama
   `get_service_owner`, no escribe SQL contra el catálogo.
4. **Appsmith para el human-in-the-loop desde el día uno.** No al final. Si no hay consola
   donde un humano vea y revierta lo que hizo el agente, no hay despliegue en producción —
   y la evidencia del ciclo lo confirma: solo ~31% de quienes embeben agentes los tienen
   en producción (ver `intel/trends.md`).
5. **Temporal alrededor de todo lo que dure más de un request.** Un agente sin workflow
   durable no es un proceso de negocio, es un script con suerte.
6. **Decidir la licencia antes de la arquitectura.** La mitad de las plataformas más
   estrelladas de este vertical no son open source en sentido OSI. Esa verificación es de
   la primera semana, no de la última. **Y la distinción LGPL/GPL decide la arquitectura, no
   solo el papeleo:** sobre Odoo (LGPL-3.0) un módulo propietario se enlaza; sobre ERPNext
   (GPL-3.0) no. Es la misma funcionalidad y dos diseños distintos.
7. **Encerrar el agente antes de conectarlo a la plataforma.** Un MCP server sobre Gitea o
   Backstage con credenciales del operador es una escalada de privilegios esperando ocurrir.
   `stacklok/toolhive` (Apache-2.0) corre cada MCP server en contenedor aislado con política
   por request; es el paso que `repos/foundations.md` agrega en este pase y el que convierte
   "instalamos 30 MCP servers" en "operamos 30 MCP servers".
8. **La compuerta de entrega se monta antes de soltar la flota, no después.** Si el agente
   escribe en el repo, lo primero que hay que instrumentar **no es el review del código de
   aplicación**: es la política sobre el Terraform, el Dockerfile y el pipeline, porque **ésa es la
   categoría que los modelos escriben peor** (IOActive, mayo 2026). `conftest` en CI es el paso más
   barato de toda esta lista y el que más riesgo saca. Después vienen firma, admisión y canary.
   Receta 15.
9. **Tomar la línea base de entrega ocho semanas antes del primer agente.** DevLake sobre el CI que
   el cliente ya tiene. **Después del despliegue, cualquier número es una opinión**, y la evidencia
   de DORA dice que lo esperable es throughput arriba **y** estabilidad abajo al mismo tiempo:
   quien no midió antes va a atribuir a la IA lo que ya creía. Receta 17.

---
*Ver también: `repos/foundations.md` (infraestructura) y `compose/patterns.md` (recetas concretas).*

## ♿ Plataformas donde la accesibilidad se remedia de verdad — **sección nueva (pase 13)**

La accesibilidad no se vende como producto nuevo: **se remedia sobre la plataforma que el cliente ya
opera**. Las tres superficies de abajo concentran la mayor parte del web público regulado, y las
tres son copyleft —lo cual **no es un problema acá**, porque el entregable de Globant es el tema,
el módulo y la configuración, no un fork del core.

| Plataforma | Repo | Licencia (leída del archivo) | ★ | Default branch | Por qué es la superficie de remediación |
|---|---|---|---|---|---|
| **Drupal** | `github.com/drupal/drupal` | **GPL-2.0** (`core/LICENSE.txt`, 18.001 B) | 4.305 | `main` 2026-11-28 | El CMS del sector público en EMEA y NA. Su licencia **no está en la raíz** sino en `core/`, que es por qué la API la reporta `NULL`. |
| **WordPress** | `github.com/WordPress/WordPress` | **GPL-2.0** (`license.txt` en minúscula, 19.902 B) | 21.569 | `master` 2026-11-27 | La base instalada más grande del web público. La API dice `NOASSERTION`. |
| **Moodle** | `github.com/moodle/moodle` | **GPL-3.0** | 7.657 | `main` 2026-11-24 | El LMS del sector educativo público: cae bajo EAA en EMEA y bajo ADA Title II en NA **a la vez**. |

### El monitoreo continuo, que es lo que convierte una auditoría en un contrato

| Plataforma | Repo | Licencia | ★ | Default branch | Rol |
|---|---|---|---|---|---|
| **Pa11y Dashboard** | `github.com/pa11y/pa11y-dashboard` | **GPL-3.0** | 1.098 | `main` 2026-11-03 | Dashboard web de monitoreo a11y sobre pa11y. Es el "antes y después" que el cliente mira. |
| **Testaro + Testilo** | `github.com/jrpool/testaro`, `github.com/jrpool/testilo` | **MIT** (ambos, © CVS Health) | n/d, 2 | `main` 2026-11-28 / 2026-08-30 | **El par MIT**: 1.300 pruebas de 12 motores y el procesamiento de sus reportes. Lo único permisivo y completo del plano. |

### Cómo customizar con AI sobre esto, sin vender la pieza que se demanda

1. **El gate, no el overlay.** `eslint-plugin-jsx-a11y` (MIT) en el lint, `pa11y-ci` o Lighthouse CI
   en el pipeline, y Testaro para el reporte normalizado. El agente **propone un diff al código
   fuente** y un humano lo aprueba —exactamente el modelo de `508-Agent` y de `ally`—. **No** una
   capa de IA que reescribe el DOM en runtime: ese es el producto con 20–27% de los demandados
   encima (`agents/top.md`, trampa 2).
2. **El expediente, que es el entregable que sobrevive a la auditoría.** `GSA/openacr` define el
   formato abierto de ACR/VPAT y **su mainline está muerto desde 2024-03-12**: el formato sirve, el
   repo no se mantiene. `zivtech/accessibility-skills` (GPL-3.0) ya redacta borradores en ese
   formato. Para documentos, `veraPDF` con la **opción MPL-2.0** valida PDF/UA 1 y 2.
3. **El oráculo humano sigue siendo obligatorio.** Los motores cubren **30–40% de los tipos** de
   incumplimiento. NVDA (GPL-2.0+, se *usa*, no se enlaza) y los assessments guiados de
   `accessibility-insights-web` (MIT) cubren la parte que decide un humano. **Presupuestar esa
   parte explícitamente** es la diferencia entre una auditoría que cierra y una que rebota.

---

## Pase 14 (2026-11-29) — plataformas reales del plano del dato

El "Odoo" de este plano no es uno: son **dos familias con licencias opuestas**. La de visualización
y portal es copyleft o ELv2; la de catálogo es Apache-2.0. Esa frontera decide la arquitectura de
un encargo antes que cualquier criterio técnico.

### Plataformas desplegables y personalizables con IA encima

| Plataforma | Repo | ★ | Licencia (leída por bytes) | Push | Qué es y qué implica |
|---|---|---|---|---|---|
| Apache Superset | [apache/superset](https://github.com/apache/superset) | 75.729 | **Apache-2.0** | 2026-11-29 | BI/exploración. **La plataforma más estrellada del plano y la más permisiva**: se empaqueta, se rebrandea y se entrega sin condiciones. El default de este plano |
| Grafana | [grafana/grafana](https://github.com/grafana/grafana) | 78.314 | **AGPL-3.0** | 2026-11-29 | Observabilidad. Es **una app web**: alojarla para un cliente activa la cesión de fuente de las modificaciones. Operar sí; derivada distribuida, con abogado |
| Metabase | [metabase/metabase](https://github.com/metabase/metabase) | 50.662 | **Tabla de ruteo**, 855 B | 2026-11-29 | AGPL fuera de `enterprise/`; **Metabase Commercial License dentro**. Adoptable si se excluye ese árbol |
| Airbyte | [airbytehq/airbyte](https://github.com/airbytehq/airbyte) | 22.460 | **Elastic License 2.0**, 3.793 B | 2026-11-26 | El estándar de hecho de ingesta EL — **y no es open source**. ELv2 prohíbe ofrecerlo como servicio gestionado. **Punto de bloqueo más probable de todo el plano** |
| Cube | [cube-js/cube](https://github.com/cube-js/cube) | 21.313 | **Tabla de ruteo de 254 B** | 2026-11-29 | Capa semántica. El `LICENSE` raíz dice "Apache-2.0 por defecto salvo que la cabecera o el `LICENSE` del paquete diga otra cosa": hay que enumerar paquetes |
| lakeFS | [treeverse/lakeFS](https://github.com/treeverse/lakeFS) | 5.594 | **BUSL-1.1**, 7.475 B | 2026-11-26 | Versionado tipo git sobre el lago. **Business Source License: no es open source.** El `NOASSERTION` de la API lo ocultaba |
| CKAN | [ckan/ckan](https://github.com/ckan/ckan) | 5.170 | **AGPL-3.0-or-later** (aviso, 2.504 B) | 2026-11-25 | **El portal de datos abiertos del sector público mundial.** Open Knowledge Foundation. Para encargos de gobierno es la pieza, con el AGPL asumido y declarado |
| Soda Core | [sodadata/soda-core](https://github.com/sodadata/soda-core) | 2.466 | **Elastic License 2.0**, 3.804 B | 2026-11-28 | Calidad de dato como código — **tampoco open source**. Sustituir por `pandera` (MIT) o Great Expectations (Apache-2.0) |
| Dataverse | [IQSS/dataverse](https://github.com/IQSS/dataverse) | 1.081 | **Apache-2.0** (10.889 B) | 2026-11-27 | Repositorio de datos de investigación (Harvard IQSS). Permisivo y vivo |

### El patrón de licencia de este plano, y es nuevo en esta KB

**`NOASSERTION` en la API cambia de significado según la altura del stack:**

- **Abajo** (substrato): `NOASSERTION` es casi siempre **falso negativo** y esconde algo
  permisivo. `IQSS/dataverse` es Apache-2.0 íntegra y la API no la ve **porque el fichero
  antepone una frase de concesión antes del texto** — exactamente la quinta causa de falso
  NOASSERTION que nombró el ciclo 13 de `healthcare-kb`, confirmada aquí en otra industria.
- **Arriba** (producto desplegable): `NOASSERTION` esconde **lo contrario** — BUSL-1.1 (lakeFS),
  Elastic License 2.0 (Airbyte, Soda Core) o una tabla de ruteo (Metabase, Cube, WrenAI).

**Es la primera vez que esta KB mide un plano donde el falso `NOASSERTION` apunta en la dirección
CARA.** En `healthcare-kb` el error estaba en marcar como prohibido lo que era adoptable; aquí el
error es el inverso y peor: **un filtro por `license=NOASSERTION` que descarte por prudencia habría
descartado Dataverse (usable) y un filtro que acepte lo no-SPDX habría aceptado Airbyte y lakeFS
(no usables).** Ninguna heurística sobre el campo `license` resuelve este plano: hay que leer el
fichero.

### Lo que esto fija para un encargo

1. **Ingesta**: no empezar por Airbyte. Es ELv2. Alternativa permisiva: conectores propios sobre
   el substrato Apache-2.0, o Airflow/Dagster como orquestador con operadores propios.
2. **Catálogo**: OpenMetadata o DataHub, ambos Apache-2.0 íntegra. Sin discusión de licencia.
3. **Visualización**: Superset (Apache-2.0) si hay que rebrandear o entregar; Grafana/Metabase sólo
   con la frontera AGPL/`enterprise/` entendida y presupuestada.
4. **Versionado de lago**: lakeFS está vetado para entrega. Iceberg + Delta (Apache-2.0) cubren
   snapshot y time-travel sin salir de lo permisivo.

---

## Pase 15 (2026-11-29) — **PKI y ciclo de vida de certificados**: donde la migración PQC aterriza de verdad

La migración post-cuántica no se ejecuta en la librería de cripto: se ejecuta en **la plataforma que
emite, rota y revoca certificados**. Ése es el sistema personalizable sobre el que el estudio pone
IA y automatización, igual que Odoo en ERP u OpenMRS en salud. Licencias **leídas en bytes**, fecha
= **HEAD de la rama por defecto**.

| Plataforma | Repo | Licencia (bytes leídos) | HEAD rama def. | Qué es y qué implica para el estudio |
|---|---|---|---|---|
| **step-ca** | [smallstep/certificates](https://github.com/smallstep/certificates) | **Apache-2.0** íntegra (11.351 B) | 2026-11-26 | **La opción permisiva del tier y la recomendada por defecto.** CA online con ACME, provisioners y automatización. Rama `master` |
| **cert-manager** | [cert-manager/cert-manager](https://github.com/cert-manager/cert-manager) | **Apache-2.0** íntegra (11.357 B) | **2026-11-29 (el día del pase)** | El controlador de certificados de facto en Kubernetes (proyecto CNCF). **Es el punto donde un perfil PQC se aplica a miles de workloads sin tocar las apps.** Rama `master` |
| **OpenBao** | [openbao/openbao](https://github.com/openbao/openbao) | **MPL-2.0** (15.958 B) | 2026-11-26 | Custodia de claves y secretos. **El fork de la Linux Foundation que SÍ es open source** — ver la trampa de abajo |
| **EJBCA Community** | [Keyfactor/ejbca-ce](https://github.com/Keyfactor/ejbca-ce) | **LGPL** (26.436 B) | 2026-08-31 | La PKI empresarial open source más completa (CA, VA, RA, soporte HSM). **Copyleft LGPL**: se enlaza, no se absorbe. 3 meses sin mover |
| **Dogtag PKI** | [dogtagpki/pki](https://github.com/dogtagpki/pki) | **LGPL** (18.092 B) | 2026-11-25 | La PKI del ecosistema Red Hat/IdM. **LGPL** también. Rama `master` |

> **El tier de plataformas PKI está dominado por LGPL, no por MIT/Apache** — al contrario que la capa
> de algoritmos, que es permisiva entera. Para un encargo de Globant eso define la arquitectura: **el
> motor PQC (MIT/Apache) se compone libremente; la PKI copyleft se enlaza y se habla por API**, y las
> dos piezas Apache-2.0 del tier (`step-ca` y `cert-manager`) son por donde se entra cuando el cliente
> no quiere copyleft en su árbol.

### ⚠️ La trampa de licencia de este tier: **`UNRECOGNISED` de 4.942 B no es «falta licencia», es «source-available»**

El clasificador por bytes devolvió **`UNRECOGNISED`** sobre
[`hashicorp/vault`](https://github.com/hashicorp/vault) (4.942 B). No es un fallo del clasificador:
es **BUSL-1.1 (Business Source License)**, y los parámetros del fichero dicen exactamente lo que un
estudio de servicios necesita saber:

- **`Licensor: International Business Machines Corporation (IBM)`** — no HashiCorp. IBM es ahora el
  licenciante del producto.
- **`Additional Use Grant`**: permite uso en producción **siempre que no se ofrezca el software a
  terceros «on a hosted or embedded basis in order to compete with IBM Corp's paid version(s)»**.

Es decir: **Vault no es adoptable para un servicio gestionado ni para embeberlo en un producto del
cliente que compita con la versión paga.** Y el sustituto no se busca, ya existe y es un **fork de
fundación**: `openbao/openbao`, **MPL-2.0**, cuyo propio `LICENSE` sigue abriendo con
*«Copyright (c) 2015 HashiCorp, Inc.»* — el punto de bifurcación, visible en los bytes.

**REGLA: cuando el clasificador diga `UNRECOGNISED` sobre un repo famoso, sospechar un
RE-LICENCIAMIENTO a source-available y BUSCAR EL FORK DE FUNDACIÓN.** `UNRECOGNISED` es una señal
para leer, no un fallo para ignorar. Es la misma avería que `technology-kb` p14 midió arriba del
stack (lakeFS BUSL-1.1, Airbyte y Soda con Elastic License 2.0): **el piso de producto desplegable
es donde vive lo no-open-source.**

### Y la confirmación cruzada del arreglo *Mozilla-primero*

`openbao/openbao` **nombra «GNU Affero General Public» en su línea 77**, dentro de la definición de
*Secondary License* que todo MPL-2.0 incluye. El clasificador lo leyó **correctamente como MPL-2.0
porque prueba Mozilla ANTES que Affero** — el arreglo que `retail-kb` p10 encontró en `ecologits`.
**Primera validación del arreglo fuera de retail, en otra industria y sobre otro repo.** Sin ese
orden, la plataforma de custodia de claves del tier quedaría condenada como copyleft de red.

---

## Pase 16 (2026-11-30) — el tier vertical del plano i18n/l10n: **el TMS, la plataforma en la que entran humanos**

Esto es el equivalente de Odoo o OpenMRS para este plano: **sistemas reales, desplegables y
personalizables con IA encima**. Y es exactamente la capa donde **se concentra todo lo no permisivo**
del plano, igual que el p15 midió en el *suelo de producto desplegable* (Vault BUSL, Airbyte
Elastic-2.0) — pero **por un mecanismo distinto: aquí es copyleft, no *source-available*.**

| Plataforma | Repo | Licencia **leída de los bytes** | ★ | Push | Qué es y qué implica desplegarla para un cliente |
|---|---|---|---|---|---|
| **Weblate** | [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | **GPL-3.0** (35.149 B) — **NO es AGPL**, ver abajo | **6.193** | **2026-11-30** | El TMS open source dominante: *continuous localization* atada a git, 10+ formatos, sugerencias de MT, control de calidad. **GPL-3.0 no tiene cláusula de red**, así que **hospedarlo como servicio no dispara por sí mismo obligación de entregar fuente** |
| **Pontoon** | [mozilla/pontoon](https://github.com/mozilla/pontoon) | **BSD-3-Clause** (1.525 B) | 1.682 | 2026-11-27 | El TMS con el que Mozilla localiza Firefox. **La única pieza del tier con licencia permisiva de verdad**: modificable y redistribuible sin obligación recíproca. Traducción en contexto |
| **Tolgee** | [tolgee/tolgee-platform](https://github.com/tolgee/tolgee-platform) | **Apache-2.0 en la raíz** (11.865 B) **+ `ee/` y `/webapp/src/ee` bajo *Tolgee EE License v1*: SÓLO NO COMERCIAL** | 4.166 | **2026-11-30** | TMS orientado a *developers*, con traducción en contexto desde el propio UI. **Leer la nota de abajo antes de proponerlo** |
| **LibreTranslate** | [LibreTranslate/LibreTranslate](https://github.com/LibreTranslate/LibreTranslate) | **AGPL-3.0** (34.523 B) | **17.886** | 2026-11-25 | El API de traducción autoalojada más popular del plano (y el repo con más estrellas de todo el plano). **Copyleft de RED**: si se expone por red a terceros, la obligación de fuente alcanza las modificaciones |
| **inlang** | [opral/monorepo](https://github.com/opral/monorepo) | **MIT** (1.082 B) | n/d (422) | — | TMS *git-native*: el catálogo es un fichero del repo y la revisión de traducción es un PR. El encaje natural si el cliente ya vive en GitHub |
| **Pootle** *(fin de vida)* | [translate/pootle](https://github.com/translate/pootle) | **GPL-3.0** (35.147 B) | 1.501 | 2024-08-26 | **No proponer**: su README pide mantenedores y **redirige explícitamente a Weblate** |
| **Okapi Framework** | [okapiframework/okapi](https://gitlab.com/okapiframework/okapi) *(GitLab)* | **Apache-2.0** íntegra (11.372 B) | 10 ★ / 20 forks | 2026-11-25 | No es un TMS sino **la capa de filtros** que alimenta a cualquiera de ellos. **La pieza que un estudio puede incrustar en un producto propio sin obligación recíproca** |

### Las dos trampas de este tier, y ambas se leen en los bytes

**1) Weblate es GPL-3.0, no AGPL — y yo mismo lo clasifiqué mal antes de corregirlo.** Mi
clasificador por bytes, el que cinco pases han afinado, leyó **AGPL-3.0** porque el fichero contiene
`Affero`. La causa: **la §13 de la GPL-3.0 se TITULA literalmente «Use with the GNU Affero General
Public License»** — es la cláusula de compatibilidad, no el objeto de la licencia. La línea 1 del
fichero dice `GNU GENERAL PUBLIC LICENSE / Version 3`. **Y el campo SPDX de GitHub decía GPL-3.0,
es decir, la API tenía razón y mi lectura de bytes estaba equivocada.** Afectaba a cuatro repos:
Weblate, Translate Toolkit, amagama y translation-finder. **Consecuencia comercial de la corrección,
que es lo que importa: el TMS dominante del sector SÍ se puede hospedar para un cliente** — la
conclusión contraria, que es la que estaba a punto de escribir, habría descartado la pieza central
del plano por un error de instrumento. *Discriminador correcto: la §13 de la AGPL-3.0 se titula
«Remote Network Interaction»; la que **menciona** Affero en su §13 **no es** Affero.*

**2) «Tolgee es Apache-2.0» es media verdad, y la otra mitad es exactamente el caso de uso de un
estudio de servicios.** El `LICENSE` de la raíz **empieza con un preámbulo** antes del texto Apache:
*«Tolgee monorepo uses multiple licenses… All content that resides under the "ee/" and
"/webapp/src/ee" directory… is licensed under the license defined in "ee/LICENSE"»*. Y ese
`ee/LICENSE` (4.640 B) es la **Tolgee EE License version 1**, que dice:

- *«You can use software made available under this license for **non-commercial purposes only**»*
- *«**You may not provide the software to third parties as a hosted or managed service**, where the
  service provides users with access to any substantial set of the features or functionality»*
- prohíbe mover, desactivar o eludir la funcionalidad de **clave de licencia**

Es **la misma forma** que el p15 documentó en HashiCorp Vault (BUSL con *Additional Use Grant* que
veta ofrecerlo hospedado), ahora en un repo cuyo badge público dice Apache-2.0. **Y la API de GitHub
lo da `NOASSERTION`**, porque el preámbulo del monorepo le impide detectar la licencia. Tolgee es
proponible **sólo si el despliegue excluye `ee/`**; con `ee/` incluido, hospedarlo para un cliente
está vetado por el propio fichero. *Nota aparte: un comparativo de vendedor consultado en la
investigación afirma que «Tolgee es MIT con 4.500 estrellas». **Ni la licencia ni la cifra.***

### El AGPL cae exactamente donde más duele, y no es casualidad

De las siete piezas del tier, **la única con copyleft de red es LibreTranslate** — es decir,
**precisamente el componente cuyo propósito entero es ser llamado por red**. El TMS donde entran
personas es GPL-3.0 (hospedable), la capa de filtros es Apache-2.0 (incrustable), y el *endpoint* de
traducción es AGPL-3.0. Quien monte «MT autoalojada para el cliente» con LibreTranslate sin leer la
licencia está construyendo la obligación recíproca sobre el único componente que la dispara. **La
salida existe y es permisiva:** `argos-translate` (MIT, 6.701 ★) sirve el mismo caso offline, y
`LTEngine` **también es AGPL-3.0**, así que no es la salida.

## Pase 17 (2026-11-30) — la plataforma de gestión de vulnerabilidad: **la capa que un estudio desplegaría es la que no puede revender**

Este es el *tier* adoptable del plano del aviso: sistemas reales, con UI y base de datos, que se
personalizan y sobre los que se pone IA encima —el equivalente a Odoo en ERP u OpenMRS en salud—.
**Y aquí el gradiente de licencia es brutal y decide la arquitectura comercial, no el papeleo.**

| Plataforma | Repo | Licencia (leída del archivo, bytes) | ★ | Stack | Qué resuelve, y qué permite el contrato |
|---|---|---|---|---|---|
| **DefectDojo** | [DefectDojo/django-DefectDojo](https://github.com/DefectDojo/django-DefectDojo) | **BSD-3-Clause** (1 494 B) | 5 304 | Python/Django, Postgres | **La pieza más estrellada del tier y la ÚNICA con licencia permisiva clásica.** Orquestación de gestión de vulnerabilidad: ingiere la salida de ~200 escáneres, deduplica, asigna y mide. **Es la base por defecto de un entregable de Globant: BSD-3 permite hospedarlo, rebrandearlo y venderlo como servicio gestionado.** Rama `master` |
| **OpenCVE** | [opencve/opencve](https://github.com/opencve/opencve) | 🔴 **Business Source License 1.1** (4 687 B) — campo API `NOASSERTION` | 2 997 | Python, Postgres | Monitoreo y alerta de CVE por vendor/producto, autoalojable. **PROHIBIDO para el caso de uso del estudio:** ver bloque rojo |
| **cve-search** | [cve-search/cve-search](https://github.com/cve-search/cve-search) | **AGPL-3.0** (34 521 B) | 2 677 | Python, MongoDB | Base local e interrogable de CVE/CPE sin depender de la API del NVD. **Copyleft de red: hospedarlo para un cliente obliga a ofrecer el fuente de las modificaciones.** De CIRCL (Luxemburgo) |
| **Vulnerability-Lookup** | [vulnerability-lookup/vulnerability-lookup](https://github.com/vulnerability-lookup/vulnerability-lookup) | **AGPL-3.0** (`LICENSE.md`, 34 282 B) | 624 | Python | **La pieza europea viva del plano**: correlaciona fuentes múltiples (CVE, GHSA, EUVD, CSAF) y permite comentar/anotar. Push el día de la medición. De **CIRCL**. ⚠️ Su predecesor `CIRCL/cve-portal` (88 ★) está **ARCHIVADO** |
| **VINCE** | [CERTCC/VINCE](https://github.com/CERTCC/VINCE) | **«MIT (SEI)»** (2 817 B) | 113 | Python/Django | **El gestor de casos de divulgación coordinada del CERT/CC**, el software con el que un coordinador nacional lleva un caso multi-vendor. **Licencia efectivamente permisiva**, y es la única pieza desplegable del lado RECEPTOR del plano |
| **Secvisogram** | [BSI-Bund/secvisogram](https://github.com/BSI-Bund/secvisogram) | **Apache-2.0** (11 400 B) | 34 | JS, web | El editor de avisos CSAF. **Apache-2.0 del BSI alemán: adoptable sin reservas**, y es la pieza que materializa la obligación de publicar un aviso legible por máquina |
| **Dependency-Track** | [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | **Apache-2.0** (`LICENSE.txt`) | 4 507 | Java, Postgres | *(ya tabulada en el pase 9, se referencia por su rol aquí)* Guarda el SBOM de cada versión desplegada y avisa cuando una dependencia vieja se vuelve vulnerable. **Responde la pregunta exacta que dispara el reloj del art. 14** |

> 🔴 **LA RESTRICCIÓN DE COMPRA DEL PASE, Y ESTÁ ESCRITA EN EL PÁRRAFO QUE NADIE LEE: `opencve/opencve`
> (2 997 ★) ES BSL 1.1 Y SU CLÁUSULA PROHÍBE EXACTAMENTE EL MODELO DE NEGOCIO DE UN ESTUDIO.** El
> *Additional Use Grant* dice, literalmente, que se puede usar **siempre que NO se use para un
> «Security Monitoring and Alerting Service»**, definido en el propio archivo como *«a commercial
> offering that allows third parties (other than your employees and contractors) to access the
> functionality of the Licensed Work so that such third parties directly benefit from the security
> monitoring and alerting features»*. **Un cliente es un tercero.** Es decir: se puede usar
> internamente para Globant, y **no** se puede montar «monitoreo de CVE gestionado» para un cliente
> sobre OpenCVE. Licensor `Opencve.io`, texto (c) MariaDB Corporation Ab, y el aviso propio del BSL:
> *«The Business Source License is not an Open Source license»*. **La salida existe y hay que
> fecharla: Change Date 2030-08-14, Change License Apache-2.0** — a diferencia de `akaunting` (retail
> p11), donde la licencia diferida era GPLv3 y por tanto la salida tampoco era permisiva, **aquí la
> salida SÍ es permisiva, pero faltan casi cuatro años.**

> **CONFIRMACIÓN Y EXTENSIÓN DEL DETECTOR DE BSL DE RETAIL p11.** Esa KB propuso *«`NOASSERTION` a
> ~3,6 KB = firma de BSL»*. Aquí dispara correctamente con **4 687 B**, así que la banda se extiende a
> **≈3,6–4,7 KB** y el detector **sobrevive a su segunda industria**. Sigue por encima de MIT
> (1,0–1,2 KB) y por debajo de Apache (11,3–11,4 KB), o sea que la banda sigue siendo propia y
> discriminante. **Segundo acierto independiente ⇒ promoverlo de «detector nuevo» a regla de la
> flota.**

> **EL GRADIENTE, DICHO COMO DECISIÓN DE ARQUITECTURA Y NO COMO ANÉCDOTA.** En la capa de
> *plataforma* de este plano: **una sola pieza permisiva clásica** (DefectDojo, BSD-3), **dos AGPL**
> (cve-search y Vulnerability-Lookup, las dos de CIRCL, o sea que el software europeo del plano es
> copyleft de red), **una BSL que prohíbe el caso de uso** (OpenCVE) y **una MIT-con-apéndice**
> (VINCE). **Traducción comercial: el núcleo del entregable es DefectDojo, el enriquecimiento
> europeo entra como servicio externo consultado y NO como código embebido, y OpenCVE no entra.**

## Pase 18 (2026-12-01) — el tier vertical del plano de la salida: **la plataforma que un estudio desplegaría es, otra vez, la que no puede revender**

**Hay vertical real en este plano** — a diferencia de travel pase 18, donde la recomendación fue «no
uses la vertical del sector» porque *no existía*. Aquí existe, está viva, y se parte en dos por la
licencia.

### Desplegables y personalizables con IA encima — **verificados y entregables**

| Plataforma | Repo | ★ | Licencia (bytes leídos) | Qué es, en una línea |
|---|---|---|---|---|
| **Eclipse EDC** | [eclipse-edc/Connector](https://github.com/eclipse-edc/Connector) | 429 ★ | Apache-2.0 (10.172 B) | El conector de dataspace de referencia: contrato de uso + transferencia controlada |
| **FIWARE Data Space Connector** | [FIWARE/data-space-connector](https://github.com/FIWARE/data-space-connector) | 61 ★ | Apache-2.0 (11.357 B) | Distribución integrada y opinada; la ruta más corta a un dataspace que arranca |
| **Tractus-X SDK** | [eclipse-tractusx/tractusx-sdk](https://github.com/eclipse-tractusx/tractusx-sdk) | 15 ★ | Apache-2.0 (11.560 B) | Middleware de dataspace e industria (linaje Catena-X) |
| **MDS Connector** | [Mobility-Data-Space/mds-edc](https://github.com/Mobility-Data-Space/mds-edc) | 8 ★ | Apache-2.0 (11.357 B) | EDC adaptado a un dataspace sectorial **en producción real** |
| **Minimum Viable Dataspace on AWS** | [awslabs/minimum-viable-dataspace-on-aws](https://github.com/awslabs/minimum-viable-dataspace-on-aws) | 11 ★ | **MIT-0** (947 B) | Dataspace mínimo desplegable; **MIT sin ni siquiera deber de atribución** |
| **Prometheus-X Connector** | [Prometheus-X-association/dataspace-connector](https://github.com/Prometheus-X-association/dataspace-connector) | 17 ★ | MIT (1.059 B) | Conector de un consorcio europeo de dataspaces de educación/skills |

### ⚠️ Las dos que NO se pueden entregar, y ninguna de las dos lo dice en la etiqueta de GitHub

**1. `sovity/edc-ce` — 96 ★, la distribución EDC más estrellada. GitHub: `NOASSERTION`.**
El `LICENSE` son **440 bytes** y dice que el código está bajo **(i) Elastic License 2.0** o
**(ii) Apache-2.0**, «según indique el encabezado aplicable» para `*.java, *.kt, *.kts, *.ts, *.tsx`
y el `NOTICE` en los demás casos, y que **«el defecto en todo el repositorio es la Elastic License
2.0»** salvo indicación en contrario. El `NOTICE` nombra **exactamente seis directorios** como
Apache-2.0, que producen **exactamente cuatro paquetes publicados** usables bajo Apache-2.0
(3 Maven + 1 NPM: `de.sovity.edc:client`, `:mappers-lib`, `:jsonld-lib`, `@sovity.de/edc-client`).
**Todo lo demás es Elastic License 2.0**, que prohíbe ofrecer el software como servicio gestionado
a terceros — que es precisamente lo que hace un estudio.

> **La lectura correcta, y es una frontera que corre POR DENTRO del repo:** **el CLIENTE es
> Apache-2.0, el SERVIDOR es Elastic 2.0.** Se puede construir contra él; no se puede hospedarlo
> para un cliente. **Y la trampa de muestreo es real y la documentamos porque caímos en ella:** se
> muestrearon cinco ficheros `.java` y **los cinco traían encabezado Apache-2.0** — porque los cinco
> caían dentro de los seis directorios exentos. **Muestrear encabezados CONFIRMA lo que el repo
> niega.** La única lectura válida es el `NOTICE`, que enumera las excepciones de forma cerrada.

**2. `realopslabs/kubeledger` — 486 ★, contabilidad de recursos de Kubernetes. GitHub:
`NOASSERTION`. Es Business Source License 1.1, y el archivo contiene el texto de Apache-2.0.**
El `LICENSE` mide **2.103 B** cuando el Apache-2.0 canónico mide 11.357 B. Esa anomalía de tamaño es
lo que lo delató. Dentro: parámetros BSL 1.1 con `Change License: Apache License, Version 2.0` y
`Change Date:` el **cuarto aniversario** de la publicación de cada versión — y un
**Additional Use Grant** que permite uso en producción **salvo** para prestar un SaaS/PaaS/IaaS
**que compita con los productos de RealOps Labs**. Debajo de los parámetros, el fichero **adjunta el
texto íntegro de Apache-2.0**.

> **Patrón nuevo, y es el más engañoso de las once formas de la puerta de licencia: un fichero de
> licencia puede CONTENER el texto permisivo que NO ES.** Un `grep "Apache License 2.0"` sobre este
> fichero devuelve **verdadero**. La concesión operativa es BSL 1.1 con cuatro años de retardo; el
> Apache-2.0 que aparece es **la licencia FUTURA, no la vigente**. Las diez formas anteriores
> fallaban por ausencia, abreviatura, ubicación, metadatos, titular sin rellenar o cuerpo dañado.
> **Esta falla por INCLUSIÓN: el texto correcto está ahí, y no rige.** Lo que lo detecta no es el
> grep sino **el recuento de bytes** — y en esta KB el control de 11.357 B acaba de pagar por
> segunda vez.

### Lo que esto fija para un encargo

1. **El conector se toma de `eclipse-edc` o de `FIWARE`, no de la distribución más estrellada.**
   La más estrellada (`sovity/edc-ce`, 96 ★) es la que no se puede hospedar.
2. **La pila entregable del plano:** `eclipse-edc/Connector` (Apache-2.0) como motor de contrato y
   transferencia + `opencost` (Apache-2.0) como prueba de coste + `crossplane` (Apache-2.0) como
   plano de control multi-proveedor + `opentofu` (**MPL-2.0: inventario de ficheros tocados**) como
   materializador. **Nunca `sovity/edc-ce` del lado servidor, nunca `kubeledger` como servicio.**
3. **El perfil ODRL de Catena-X (`catenax-eV/cx-odrl-profile`) es CC-BY-4.0: es TEXTO.** Si el
   entregable incluye una copia adaptada del perfil, **la obligación viaja con el DOCUMENTO, no con
   el binario** — exactamente el reparto código/especificación que travel pase 18 encontró en
   Signal K (Apache-2.0 el código, CC BY-SA la especificación). **Segunda confirmación del mismo
   reparto en una industria distinta: dentro de un mismo estándar, la licencia se parte.**
4. **`fundacionctic/connector-building-blocks` es EUPL-1.2 y eso no es permisivo: es recíproco.** Su
   `LICENSE` de 13.826 B incluye el apéndice de licencias compatibles (por eso un grep encuentra
   AGPL, GPL, EPL y CC dentro del mismo fichero **sin que el repo sea ninguna de ellas** — es la
   lista de compatibilidad de la EUPL, no una licencia múltiple). **Falso positivo documentado.**

## Pase 19 (2026-12-01) — el tier vertical del plano de la cartera de identidad: **el IAM que ya opera el cliente es la zona de aterrizaje, y el puente a la cartera es AGPL-only**

Modelo de este archivo: plataformas que **un equipo ya opera**, no frameworks vacíos. En este
plano hay cuatro reales y entregables, y **tres trampas que la etiqueta de GitHub no declara**.

### Desplegables y personalizables con IA encima — **verificados y entregables**

| Plataforma | Repo | Licencia (verificada) | Stars | Stack | Caso de uso |
|------------|------|----------------------|-------|-------|-------------|
| **Keycloak** | [keycloak/keycloak](https://github.com/keycloak/keycloak) | **Apache-2.0** | 38161 | Java, Quarkus, Postgres | El IAM open source que **ya está desplegado** en buena parte del parque empresarial. Es la zona de aterrizaje natural: la cartera no reemplaza el IAM, **se enchufa como un método de autenticación más**. Pero ver la trampa 1: el puente a OID4VP **no** es Apache. |
| **MOSIP** | [mosip/mosip](https://github.com/mosip/mosip) | **MPL-2.0** (16 724 B, `4b89d4518bd1`) | 90 | Java, Spring, Kubernetes | Plataforma de identidad nacional **modular**, bien pública digital de la ONU. **MPL-2.0 es copyleft de ARCHIVO**: un módulo nuevo en archivos nuevos puede quedar propietario; **modificar un archivo de MOSIP obliga a publicar ese archivo**. Es la licencia más manejable de las copyleft del plano. Desplegada en 14–25 países (el conteo está en disputa, ver `intel/market.md`). |
| **eSignet** | [mosip/esignet](https://github.com/mosip/esignet) | **MPL-2.0** (16 724 B, `4b89d4518bd1` — **byte-idéntico a `mosip/mosip`**) | 43 | Java, Spring | El servicio **OIDC** de MOSIP: convierte una identidad nacional en un proveedor de identidad estándar. Es la pieza que un engagement de APAC integra, y la que hace de puente entre el modelo federado y el de credencial. |
| **Procivis One** | [procivis/one-core](https://github.com/procivis/one-core) + [one-wallet](https://github.com/procivis/one-wallet) | **Apache-2.0** (11 339 B `44a04dda1e44` / 10 930 B `12bcdde1c829`, `Copyright 2024 Procivis AG`) | 164 + 154 | Rust, React Native | **La implementación más completa y permisiva del plano**: eIDAS 2, ISO 18013-5 mdoc, IETF SD-JWT VC, OID4VC. Un proveedor comercial publicando su núcleo en Apache-2.0 **con el titular relleno**. Es el camino corto si el cliente acepta una base de proveedor. |

### ⚠️ Las tres que NO se pueden entregar tal cual, y ninguna lo dice en la etiqueta de GitHub

| Plataforma | Repo | Lo que dice la API | Lo que dice el ARCHIVO (leído por bytes) | Consecuencia |
|---|---|---|---|---|
| **Keycloak + OID4VP** | [ADORSYS-GIS/keycloak-oid4vp-plugin](https://github.com/ADORSYS-GIS/keycloak-oid4vp-plugin) | `NOASSERTION` | **AGPL-3.0-only** (680 B, `3834d3d87634`, con `SPDX-License-Identifier: AGPL-3.0-only` al pie) | **La trampa más cara del plano.** El plugin que conecta el IAM que el cliente ya opera con la cartera es **AGPL-3.0-*only*** (ni «or later»). El límite HTTP/RPC **no salva acá**: un plugin corre **dentro** del proceso de Keycloak. ⇒ o se opera Keycloak entero como servicio con su fuente disponible, o **se escribe el puente de cero**. Presupuestarlo desde el día uno. |
| **Sphereon Web Wallet** | [Sphereon-Opensource/web-wallet](https://github.com/Sphereon-Opensource/web-wallet) | `NOASSERTION` | **Apache-2.0 *y* AGPL-3.0 partidos POR PAQUETE** (2 036 B, `8751fef199dc`) | El propio archivo dice: *«our web wallet is licensed **AGPL**. Contrary to most of our libraries, SDK modules and the mobile wallet, which are more liberal licensed»*. **El artefacto que da nombre al repo es el AGPL; el aviso Apache de arriba es el de las *otras* carpetas.** ⇒ tomar `packages/` elegidos, nunca el monorepo. |
| **NL Wallet** | [MinBZK/nl-wallet](https://github.com/MinBZK/nl-wallet) | `NOASSERTION` | **Tres vías declaradas con REUSE** (477 B, `a62aa09563f6`): código **EUPL-1.2**, documentación **CC0-1.0**, y carpetas `non-free` **que NO son libres** (logos, capturas) | La declaración **mejor hecha de todo el plano** —por archivo, legible por máquina, con `.reuse/dep5`— y la API la reporta como si no existiera. ⇒ se puede partir de la base, **pero hay que purgar `non-free/` antes de cualquier captura o demo con marca**. Y EUPL obliga reciprocidad sobre el código. |

### Y las carteras oficiales de la UE, que son EUPL-1.2 por convención de nombre

Las apps de referencia de la Comisión — [eudi-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui)
(244★), [eudi-app-ios-wallet-ui](https://github.com/eu-digital-identity-wallet/eudi-app-ios-wallet-ui)
(93★), [av-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui)
(309★) — son **todas EUPL-1.2, verificadas por bytes**, mientras **todas** las librerías
`*-lib-*` y servicios `*-srv-*` de la misma organización son **Apache-2.0**. No es azar: **el
prefijo del nombre del repo es la licencia** (ver `repos/trending.md` §1).

### Lo que esto fija para un encargo

**La división facturable es la misma que encontraron los pases de education y automotive, y por
tercera vez:** estas plataformas **administran la identidad** (cuentas, credenciales, emisión,
federación) y **ninguna determina el deber** — si este Estado miembro ya ofrece cartera, si la
presentación recibida es **admisible** y no sólo parseable, qué nivel de garantía exige el flujo,
y qué pasa cuando un agente de IA actúa por la persona. **Eso es lo que no viene en la caja**, y
es exactamente el contenido de P60–P63.

---

## Pase 20 (2026-12-02) — el tier vertical del plano de la responsabilidad: **la plataforma de retención de traza, y la licencia que depende de un DIRECTORIO**

La plataforma que este plano exige no es un ERP ni un CRM: es **dónde vive la traza que el Art. 9 de
la PLD vuelve exhibible por orden judicial**, con retención suficiente para el régimen —
**10 años** de responsabilidad general y hasta **25 años** para daño latente. Un estudio que entrega
un agente y retiene la traza 30 días **no tiene defensa**: tiene un log rotado.

### Desplegables y personalizables con IA encima — **verificados y entregables**

| Plataforma | Repo | ★ | Licencia (leída por bytes) | Por qué entra acá | Push |
|---|---|---|---|---|---|
| Logfire | https://github.com/pydantic/logfire | 4 575 | **MIT** — 1 099 B `035507b8a1e7` | Observabilidad de LLM y agentes en producción. **La más limpia del tier: MIT puro, sin capa dual** | 2026-12-01 |
| future-agi | https://github.com/future-agi/future-agi | 2 307 | **Apache-2.0** — 11 308 B `31d1553aa55e` (+ NOTICE 614 B) | Evaluación + observación de agentes de extremo a extremo. Apache-2.0 con NOTICE: **la atribución es cláusula §4(d), no cortesía** | 2026-12-02 |
| trustify | https://github.com/guacsec/trustify | 92 | **Apache-2.0** — 11 357 B `c71d239df917` | El lado «¿este CVE me afecta?» del deber posterior a la venta | 2026-12-02 |

### ⚠️ Las dos que NO se pueden entregar tal cual, y **la primera es un tipo de trampa nuevo**

**SigNoz — `https://github.com/SigNoz/signoz` (32 776★) — `NOASSERTION` en la API, y la razón es
estructural: LA LICENCIA ESTÁ DELIMITADA POR DIRECTORIO Y CONDICIONADA A QUE EL DIRECTORIO EXISTA.**

El `/LICENSE` (1 589 B `449417bc4e96`) dice, textual: *«All content that resides under the "ee/" and
the "cmd/enterprise/" directory of this repository, **if that directory exists**, is licensed under
the license defined in "ee/LICENSE"»*, y el resto queda bajo **«MIT Expat»**. Verificado por bytes:

- `ee/LICENSE` → **HTTP 200, 2 167 B `f98f80465c27`** = **SigNoz Enterprise License**, propietaria:
  *«may only be used in production, if you (and any entity that you represent) have agreed to…»*.
- `cmd/enterprise/LICENSE` → **HTTP 404** (cuerpo de 14 B, `d5558cd419c8`, que es literalmente
  `404: Not Found`). **La licencia delega en DOS rutas y UNA NO EXISTE** — de ahí el hedge
  *«if that directory exists»*.

**Por qué esto es una forma nueva y no «dual licensing» a secas:** la concesión de un archivo **no
se puede determinar leyendo `/LICENSE`**. Hay que saber **en qué directorio vive el archivo** y
después buscar un **segundo** fichero de licencia. Un lector de bytes del `/LICENSE` raíz —el método
de esta KB desde el pase 14— **devuelve «MIT» y se equivoca para todo `ee/`.** Y el `404` muestra
que la delegación puede apuntar a la nada **sin que eso sea un error**: está pre-cubierto por la
condicional. **REGLA: ante un `LICENSE` que nombre rutas, resolver CADA ruta y distinguir 404 de
200 — el mismo test de código-más-tamaño, aplicado a la delegación.**

**Parseable — `https://github.com/parseablehq/parseable` (2 591★) — `AGPL-3.0`, 34 523 B
`8486a10c4393`.** Es la pieza técnicamente mejor encajada del plano (observabilidad unificada en
Rust sobre S3, pensada para retención larga y barata — exactamente el requisito de 10/25 años), **y
es la que no se puede revender.** AGPL en un servicio alcanza al usuario por red. Se usa como
**almacén operado por el cliente en su cuenta**, nunca como componente del entregable.

### El patrón de licencia de este tier, dicho con honestidad

Los pases 18 y 19 cerraron su tier vertical con la frase «la plataforma que un estudio desplegaría
es, otra vez, la que no puede revender». **Acá eso NO se repite, y conviene decirlo:** el tier tiene
**tres filas permisivas y entregables** (Logfire MIT, future-agi Apache-2.0, trustify Apache-2.0) y
la pieza AGPL es una **alternativa**, no el único camino. **La racha de tres pases se corta.**

Lo que sí se mantiene, y es el patrón real: **la etiqueta de GitHub no anticipa ninguno de los dos
problemas.** `SigNoz` dice `NOASSERTION` y es MIT-más-propietario-por-directorio; `Parseable` dice
`AGPL-3.0` y eso sí es exacto. **La etiqueta falla justo donde la estructura es compuesta.**

### Lo que esto fija para un encargo

1. **La retención es un requisito contractual, no una decisión de plataforma.** Si el SOW no fija
   horizonte de retención de traza, el entregable no tiene defensa bajo el Art. 9. Fijarlo
   explícitamente, con el régimen (10 años / 25 para latente) citado como razón.
2. **La frontera de despliegue es la frontera de licencia.** Parseable en la cuenta del cliente;
   Logfire o future-agi dentro del entregable. Escribirlo en el diagrama de despliegue, no sólo en
   el inventario de dependencias.
3. **Presupuestar la atribución.** `future-agi` y `caura` traen `NOTICE`: Apache-2.0 §4(d) obliga a
   propagarlo. Es una partida de trabajo.

## Pase 21 (2026-12-03) — el tier vertical de la declaración energética: **la plataforma que ya opera el cliente es un DCIM, y la que apunta al KPI regulatorio es GPL**

El patrón de esta KB se repite por cuarto pase: **la zona de aterrizaje no se compra, ya está
instalada**. En este plano la plataforma preexistente no es un ERP ni un IAM: es el **DCIM/NMS** que
el cliente ya usa para operar la instalación, porque es el único sistema que ya tiene el inventario
de activos, la lectura de PDU y el histórico — los tres insumos del numerador y del denominador de
un PUE.

| Plataforma | Licencia (medida) | ★ | Último push | Qué aporta a este plano | Reventa |
|---|---|---|---|---|---|
| [netbox-community/netbox](https://github.com/netbox-community/netbox) | **Apache-2.0**, `LICENSE.txt` 10.174 B `0d542e0c8804` | 22.004★ | 2026-12-03 | Fuente de verdad de inventario: racks, PDU, circuitos de alimentación, *tenancy*. El denominador por instalación | **Sí — permisiva** |
| [zabbix/zabbix](https://github.com/zabbix/zabbix) | **AGPL-3.0** | 6.643★ | 2026-12-02 | Telemetría de PDU/UPS por SNMP a escala, con histórico y *trends* | Operar, no revender |
| [librenms/librenms](https://github.com/librenms/librenms) | **GPL-3.0 con excepciones**, `LICENSE.txt` 35.337 B `67c255477940` | 5.052★ | 2026-12-03 | Descubrimiento automático SNMP; el camino más corto a leer una flota de PDU | Operar, no revender |
| [netxms/netxms](https://github.com/netxms/netxms) | **mixta**: `netxmsd` y módulos **GPL**, librerías **LGPL-3.0+** | 437★ | 2026-12-02 | **La única que apunta al set de KPI del Anexo II** (issue #3624: PUE, WUE, ERF, REF) | **Servidor GPL: operar sí, producto propietario no** |
| [grafana/grafana](https://github.com/grafana/grafana) | **AGPL-3.0** | 78.432★ | 2026-12-03 | La capa donde el número se vuelve informe legible y auditable | Operar, no revender |
| [opendcim/openDCIM](https://github.com/opendcim/openDCIM) | **ningún archivo de licencia resuelve** (15 nombres probados); `spdx: null` | 372★ | 2026-11-21 | DCIM clásico orientado a espacio/energía por rack | **No construible: sin concesión legible** |

### La conclusión del tier, y es la misma forma que el pase 18 y el pase 19 encontraron

**La plataforma que un estudio desplegaría es, otra vez, la que no puede revender.** La única
permisiva del tier (NetBox, Apache-2.0) es la que tiene el **inventario** y **no** calcula el KPI;
la única que calcula el KPI regulatorio (NetXMS) es **GPL en la capa servidor**, exactamente donde
viviría el motor. Y la de licencia más laxa aparente (openDCIM) **no tiene concesión legible** con
15 nombres de archivo probados, así que no es construible.

→ **La arquitectura que esto dicta, y conviene decirla antes de que un equipo la descubra tarde:**
inventario en **NetBox** (Apache-2.0, revendible), lectura en **Zabbix o LibreNMS** desplegados
**en la infraestructura del cliente y operados para el cliente** (AGPL/GPL sin distribución, que es
la salida limpia de pase 20 reaplicada), y el **cálculo del KPI como código propio del estudio**
—no como *fork* de `netxmsd`— porque el KPI es lo único que el cliente paga y es justamente lo que
la licencia GPL de NetXMS impediría empaquetar.

### Y la plataforma que el plano **no** tiene

Ningún sistema abierto de este tier **emite el envío** a la base de datos europea. El FAQ austríaco
sobre la base de datos europea describe un camino de carga **masiva por archivo**, que sería el punto
natural de integración, y **no encontré esquema público ni herramienta abierta que lo produzca**.
`OpenRemote/openremote` entró en la medición por el lado de gestión energética y es un caso de
instrumento: el buscador devuelve **422 — cannot be searched** y el repo **está vivo** en
`ls-remote`, así que queda registrado como vivo y **sin métricas obtenibles**.

## Pase 22 (2026-12-04) — el tier vertical de la reparabilidad: **el ERP abierto SÍ gestiona la reparación como TRABAJO y no sabe nada de ella como OBLIGACIÓN**

Y esto **invierte el resultado del pase 36 de enterprise**, donde el mismo ERP daba cero. El método es idéntico; la respuesta es la contraria. Por eso se mide, no se asume.

| Plataforma | Repo | Licencia (API) | ★ | Push | Qué cubre del plano |
|---|---|---|---|---|---|
| Odoo | https://github.com/odoo/odoo | NOASSERTION | 56313 | 2026-12-04 | **CINCO addons de reparación reales**: `addons/repair/`, `addons/mrp_repair/`, `addons/pos_repair/`, `addons/purchase_repair/`, `addons/l10n_din5008_repair/`, con modelos Python verificados (`models/repair.py`, `models/repair_service_line.py`) |
| GLPI | https://github.com/glpi-project/glpi | GPL-3.0 | 6708 | 2026-12-03 | Inventario de activos y mesa de ayuda: el lado de *qué equipos hay y cuándo caducan*, no el de reparabilidad |
| ERPNext | https://github.com/frappe/erpnext | GPL-3.0 | 41851 | 2026-12-04 | Mantenimiento de activos y órdenes de trabajo |
| Snipe-IT | https://github.com/grokability/snipe-it | AGPL-3.0 | 15327 | 2026-12-03 | Gestión de activos de TI. **OJO AL SLUG: la organización se renombró de `snipe/` a `grokability/`**; el slug viejo devuelve 422 |

### Lo que el tier SÍ tiene y lo que NO, medido con sondas separadas

| Sonda sobre `odoo/odoo` | `total_count` | Veredicto tras MUESTREAR |
|---|---|---|
| `repair` | 677 | **REAL**: devuelve `addons/mrp_repair/models/repair.py` y cuatro addons más |
| `repair_order` | 197 | **CONTAMINADO**: los 8 primeros aciertos son **todos `i18n/*.po`** (fr_BE, fr_CA, es_CL, pl, my, mn, sl, hi) |
| `spare part` | **0** | No existe |
| `repairability` | **0** | No existe |

⇒ **El ERP abierto más implantado del mundo gestiona la reparación como una ORDEN DE TRABAJO y no tiene un solo campo sobre reparabilidad ni sobre disponibilidad de piezas.** Esa es exactamente la frontera del encargo: la pieza de flujo ya está construida y es gratis; **la pieza de cumplimiento no existe en ninguna plataforma abierta** y es lo que hay que construir encima.

### 🔴 Y la trampa del `.po` se reproduce por QUINTA vez en la flota — pero esta vez **escondía un VERDADERO positivo**

enterprise 36 midió `GloBE repo:odoo/odoo` → 244 aciertos, **todos** la palabra «globe» en `.po` e iconos, y la capacidad **no existía**. Aquí `repair_order` → 197 aciertos, **todos `.po`**… y la capacidad **sí existe**, visible sólo al muestrear **otra** consulta.
**REGLA CORREGIDA PARA LA FLOTA: un acierto contaminado por catálogos de traducción NO prueba ausencia, igual que no prueba presencia. Obliga a UNA SEGUNDA SONDA con otro término antes de concluir en cualquiera de los dos sentidos.** Un censo que hubiera parado en `repair_order` habría declarado a Odoo vacío estando lleno — el error inverso del de enterprise 36, con el mismo instrumento.

### La plataforma que el plano **no** tiene

No existe plataforma abierta que produzca el expediente de la Directiva 2024/1799 ni el de ecodiseño: **ninguna gestiona plazos de piezas (5–10 días hábiles / 7 años tras fin de ventas), ni la ventana de ≥5 años de actualizaciones de sistema operativo, ni el acceso no discriminatorio a firmware.** Lo buscado y vacío queda declarado como búsqueda, no como inexistencia probada: `repairability` 0 y `spare part` 0 sobre `odoo/odoo`; y Snipe-IT, GLPI y ERPNext son inventario y mantenimiento, no conformidad de reparabilidad.

## Pase 23 (2026-12-04) — el tier vertical de la garantía de edad: **la única compuerta de edad que trae una plataforma abierta implementa justo el mecanismo que Brasil PROHIBIÓ**

**Medido sobre los árboles reales, no sobre la documentación:** clones `--filter=blob:none --depth 1`
y recuento de rutas por `git ls-tree -r`.

### ★★★ Moodle: **SÍ trae una compuerta de edad — y es AUTODECLARACIÓN, que es exactamente lo ilegal**

`moodle/moodle`, **68.665 ficheros.** Recuento de rutas: `age-verification` 0, `ageverification` 0,
`age_verification` 0, `age-assurance` 0, `agecheck` 0. **Pero `minor` da 12 y, atribuidas una por una,
3 son REALES** (las otras 9 son bibliotecas de Google vendorizadas: `OutdatedMinorVersionInfo`,
`ListMinorVersionsResponse`, `ParentalStatusTargetingOptionDetails` — demografía de Google Ads, no
protección de menores):

- `public/login/digital_minor.php`
- `public/auth/classes/output/digital_minor_page.php`
- `public/lib/templates/auth_digital_minor_page.mustache`

**Leído el código, el mecanismo es inequívoco:** existe `\core_auth\digital_consent` con
`is_age_digital_consent_verification_enabled()`, una caché `presignup` con una bandera `isminor`, y una
página terminal que al menor le muestra **datos de contacto de soporte**. Es la compuerta de **edad de
consentimiento digital** del RGPD art. 8: **el usuario DECLARA su edad y su país, y Moodle consulta la
edad de consentimiento de ese país.**

**★ Y AHÍ ESTÁ EL HALLAZGO VENDIBLE: la autodeclaración es precisamente el mecanismo que la ECA Digital
brasileña (Ley 15.211/2025, en vigor desde el 2026-03-17) ELIMINÓ, exigiendo verificación contra datos
oficiales del Estado; y es el que el estándar «altamente efectivo» de Ofcom NO acepta.**

⇒ **Toda instalación de Moodle que atienda menores en Brasil o en el Reino Unido es NO CONFORME POR
DISEÑO, y no se arregla con una opción de configuración: hace falta un módulo.** Es el hallazgo de
mayor valor comercial inmediato del pase, porque **el obligado ya tiene la plataforma puesta, ya tiene
el punto de inserción escrito (`digital_consent`) y lo que tiene puesto es justo lo que falla.**

### ★★ Keycloak: **trae el mdoc (43 rutas) y NO trae compuerta de edad (0 rutas)**

`keycloak/keycloak`, **13.692 ficheros.** `age-verification` 0 · `age-assurance` 0 · `agecheck` 0 ·
`minor` **0** · `parental` **0** · `18013` 0 · **`mdoc` 43 y son REALES**: un paquete
`org.keycloak.mdoc` con `CborUtil`, `MdocAlgorithm`, `MdocCose`, `MdocCredential`, `MdocDeviceKey`,
`MdocIssuerSignedDocument`, `MdocNamespacedClaims`, `MdocValidityInfo` **y sus tests**
(`MdocCredentialCreationAndSigningTest`).

> **LA FONTANERÍA DE CREDENCIALES YA ESTÁ DENTRO DEL IAM ABIERTO MÁS USADO. LA COMPUERTA DE EDAD, NO.
> Eso define el entregable con precisión quirúrgica: no es un IAM nuevo, es un módulo de compuerta
> sobre el `org.keycloak.mdoc` que Keycloak ya mantiene.**

**Y es el patrón inverso al de Moodle, lo que hace la pareja especialmente útil:** Moodle tiene la
**compuerta** sin el **mecanismo**; Keycloak tiene el **mecanismo** sin la **compuerta**. **La receta
P79 en `compose/patterns.md` cablea exactamente esas dos mitades.**

### El resto del tier, con los bloqueos de siempre y uno nuevo

| Plataforma | Licencia | ¿Compuerta de edad? | Lectura |
|---|---|---|---|
| [moodle/moodle](https://github.com/moodle/moodle) | **GPL-3.0** | **SÍ, y por autodeclaración** (3 ficheros reales) | El punto de inserción existe y el mecanismo es el equivocado. **GPL-3.0: el módulo es derivado ⇒ presupuéstalo desde la propuesta.** |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | **Apache-2.0** | **NO** (0 rutas), pero **sí mdoc** (43 rutas) | **La mejor base del tier: permisiva, y ya habla el formato de cable.** |
| [eu-digital-identity-wallet/av-verifier-ui](https://github.com/eu-digital-identity-wallet/av-verifier-ui) | **Apache-2.0** | **Es el verificador mismo** | Del lado del obligado. ⚠️ Invisible para la API de búsqueda (422). |
| [procivis/one-core](https://github.com/procivis/one-core) | **Apache-2.0** | Emisión/tenencia/verificación | 164★, empujado el 2026-12-04. Núcleo para el lado verificador. |
| Odoo / ERPNext / Dolibarr | AGPL-3.0 (dual) / GPL-3.0 / GPL | **No buscado módulo a módulo** | **HUECO DECLARADO, NO AUSENCIA PROBADA.** No se midió: un ERP no es el sistema de registro de este plano. |

**El sistema de registro de este plano NO es un ERP ni un CRM: es el IAM.** Es la primera vez en esta
KB que el tier vertical correcto es la gestión de identidad y acceso, y por eso los bloqueos habituales
de Odoo/ERPNext son **irrelevantes** acá en vez de ser el obstáculo.

### ⚠️ Ruido medido en este mismo tier, para que nadie lo repita

Los 2 aciertos de `mdoc` sobre `moodle/moodle` son **BASURA**:
`GoogleCloudDocumentaiV1TrainProcessorVersionRequestCusto`**mDoc**`umentExtractionOptions.php` y
`HTML.Custo`**mDoc**`type.txt`. **`mdoc` es subcadena de `customDocument` y de `CustomDoctype`.**
Lo mismo con los 5 aciertos de `parental` en Moodle: **todos** son `DisplayVideo/` y `SA360/` de la
API de Google Ads. **Las rutas se atribuyen una por una o no se cuentan.**

## Pase 24 (2026-12-05) — el tier vertical de la decisión de empleo: **la plataforma que TOMA la decisión es abierta y abundante; NINGUNA de las cinco sabe nada del deber de auditarla**

**El patrón de este plano es el inverso del habitual.** En los pases 17, 18, 19, 21 y 22 la
plataforma que un estudio desplegaría era justamente la que no se podía revender (GPL/AGPL). **Acá el
problema no es la licencia: es que el producto no tiene el concepto.** El ATS y el HRIS abierto
gestionan el reclutamiento como **PROCESO** y no saben absolutamente nada de él como **OBLIGACIÓN
AUDITABLE** — exactamente la forma que el pase 22 encontró en el ERP abierto con la reparación.

**Cinco plataformas reales, las cinco vivas por `ls-remote` al publicar, las cinco con licencia leída
por bytes. Son cinco y se dice que son cinco.**

| Plataforma | Licencia **leída del archivo** | ★ | Push | Qué opera de verdad | ¿Revendible? |
|---|---|---|---|---|---|
| [frappe/hrms](https://github.com/frappe/hrms) | **GPL-3.0** — y el archivo **NO está en `LICENSE`: está en `license.txt` en minúsculas**, 34.916 B `f333043685c8` | **9.200** | 2026-12-04 | HRIS completo sobre Frappe/ERPNext: empleado, contratación, evaluación de desempeño, nómina. **La zona de aterrizaje más grande del plano** | **No** — copyleft fuerte |
| [odoo/odoo](https://github.com/odoo/odoo) | `NOASSERTION` en la API; **LGPL-3.0 para el núcleo** según su propia documentación, **no re-leída por bytes en este pase** | 56.327 | 2026-12-05 | Módulos *Recruitment* y *Appraisal* dentro del ERP que el cliente a menudo ya opera | **Parcialmente** — hay que leer el fichero módulo por módulo |
| [orangehrm/orangehrm](https://github.com/orangehrm/orangehrm) | **GPL-3.0**, `LICENSE` 35.823 B `230184f60bae` | 1.166 | 2026-11-20 | El HRIS abierto clásico: ciclo de vida del empleado, desempeño, reclutamiento | **No** |
| [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | 🔴 **DOBLE: MPL-2.0 para el código de OpenCATS + «CATS Public License v1.1a (a modified Mozilla Public License)» para el código original del *CATS Project* de ~2007.** `LICENSE.md` 43.229 B `e012562b38ed`. Badge: `NOASSERTION` | 795 | 2026-12-04 | **El ATS abierto**: *pipeline* de candidatos, actividad, *job orders*. El sistema que efectivamente criba personas | **Con dictamen** — ver abajo |
| [horilla-opensource/horilla](https://github.com/horilla-opensource/horilla) | **LGPL-2.1**, `LICENSE` 26.526 B `20c17d8b8c48` | **`repo:` 422** | vivo `6c15617b` | HRMS moderno en Django: reclutamiento, *onboarding*, asistencia, desempeño | **Con cuidado** — LGPL permite enlazar, no derivar cerrado |

### 🔴 EL HALLAZGO DE LICENCIA DEL TIER: **el ATS abierto arrastra una licencia a medida escrita en 2007**

`OpenCATS` no es MPL-2.0 a secas. Su `LICENSE.md` abre con *«This application is available under two
licenses»* y la segunda es la **CATS Public License Version 1.1a**, descrita en el propio fichero
como *«a modified Mozilla Public License»*. **Una MPL MODIFICADA es una licencia no estándar: ningún
clasificador la reconoce (de ahí el `NOASSERTION`) y ninguna matriz de licencias de cliente la tiene
precargada.** ★ **Y el dato que lo hace caro: el código de 2007 es el NÚCLEO heredado del CATS
Project, es decir que la parte vieja —la que nadie va a reescribir— es la que lleva la licencia
rara.** Para Globant: **desplegable y personalizable, pero NO se pone «MPL-2.0» en una matriz de
licencias por inercia, y la primera hora de un *engagement* que lo toque es un dictamen sobre qué
ficheros caen en qué mitad.**

### ⚠️ Y el defecto de instrumento que este tier le encontró a la propia KB

`frappe/hrms` tiene **9.200 estrellas** y mi sonda de licencias **habría escrito «sin licencia»**:
devolvió **404 en los 8 nombres de la lista** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`,
`LICENCE.md`, `COPYING`, `license.md`, `License.txt`). **Está en `license.txt`, todo en minúsculas —
una variante que la lista de sondeo de la flota NO tenía**, aunque sí tenía `license.md` y
`License.txt`. ⇒ **AÑADIR `license.txt` A LA LISTA DE SONDEO DE TODA LA FLOTA.** Es la tercera vez
que la lista crece por un fallo medido (pase 9, retail 26 con las de la ASF, y ahora ésta), y
confirma la regla de travel 40: **resolver el NOMBRE del fichero antes de concluir nada sobre la
concesión.** Un 404 en una lista incompleta se parece muchísimo a un repo sin licencia.

### Cómo se customiza con una capa agéntica — y qué NO prometer

**Lo que sí:** las cinco exponen el estado del *pipeline* de candidatos y de evaluación en una base
de datos relacional. **Eso es el denominador.** Un agente que lea ese estado y produzca las tasas de
selección por grupo es construible hoy (Receta 29). `aiadiguru2025/sf-mcp` (**MIT**, `LICENSE` 1.070 B
`6a9c07b53976`, **18★**, 43 herramientas MCP sobre SAP SuccessFactors) demuestra que **el puente
agente↔HRIS ya se está construyendo, pero contra el HRIS PROPIETARIO, no contra estos cinco** — y es
la fila más estrellada que toca este plano desde el lado del agente.

**Lo que NO:** 🔴 **ninguna de las cinco plataformas tiene el campo donde guardar el resultado de una
auditoría de sesgo, ni el concepto de «categoría protegida» como dato de primera clase, ni un
registro de qué versión del modelo tomó qué decisión sobre qué candidato.** Lo verifiqué por censo de
vocabulario sobre el plano entero, no abriendo los cinco esquemas, **y lo digo como lo que es: una
inferencia fuerte, no una medición de sus tablas.** **Esa trazabilidad —candidato × versión de modelo
× decisión × fecha— es el dato que la Local Law 144 y la Directiva 2024/2831 obligan a poder
reconstruir, y es trabajo de integración, no de configuración.** Quien prometa «lo trae de fábrica»
va a tener que escribirlo gratis.

## Pase 25 (2026-12-05) — el tier vertical de la procedencia: **WordPress es la plataforma del plano, y trae a la vez el plugin que FIRMA (0★, un día de vida) y el plugin que BORRA**

**La pregunta del tier vertical de este plano no es «qué plataforma gestiona el deber» sino «qué
plataforma PUBLICA el contenido», porque el deber se cumple o se rompe en la publicación.** Y la
respuesta es WordPress, que mueve una fracción dominante de la web abierta.

| Plataforma / extensión | Repo | Licencia (leída) | ★ | Qué hace con la procedencia |
|---|---|---|---|---|
| **WordPress — plugin OFICIAL de la CAI** | [contentauth/wp-plugin](https://github.com/contentauth/wp-plugin) | `LICENSE-MIT` **1.101 B**; API `NOASSERTION` | **0** | 🔴 Lee y **firma** Content Credentials (producto e identidad CAWG). **Creado 2026-05-29 y su último push es 2026-05-29: UN SOLO DÍA de actividad, cero estrellas.** El plugin oficial para el CMS mayoritario está abandonado al nacer |
| **WordPress — verificador** | [provemark/tracefern-image-check](https://github.com/provemark/tracefern-image-check) | MIT (1.073 B) | 0 | **Verifica** las Content Credentials de imagen, audio y texto subidos |
| **WordPress — la MEDICIÓN** | [provemark/wp-image-c2pa-measurements](https://github.com/provemark/wp-image-c2pa-measurements) | MIT (1.073 B) | 0 | ★★★ Mide **qué destruye el manifiesto**: WordPress, 8 plugins de imagen y la CDN de Jetpack. **El hallazgo del pase vive aquí** |
| 🔴 **WordPress — el BORRADOR** | [webdesignerfactory/wdf-ai-metadata-remover](https://github.com/webdesignerfactory/wdf-ai-metadata-remover) | GPL-2.0 | 0 | **Elimina EXIF, XMP, IPTC y C2PA de toda la biblioteca de medios.** La misma plataforma ofrece cumplir y ofrece incumplir |
| **WordPress — aviso Art. 50** | [euaicompliance/eu-ai-act-ready](https://github.com/euaicompliance/eu-ai-act-ready) | API `GPL-2.0`, **sin fichero de licencia en la rama por defecto** | 3 | Declara contenido y chatbots generados por IA. **Es el repo con más estrellas de toda la capa del deber del plano. Tres.** |
| **Krita** (edición de imagen) | [KableMorrill/krita-provenance](https://github.com/KableMorrill/krita-provenance) | GPL-3.0 (**35.149 B**) | 0 | Registra las generaciones de *Krita AI Diffusion* y **exporta con la procedencia firmada**. ★ La única pieza del plano que marca **en el punto de creación** dentro de una app libre |
| **Koishi** (framework de bots) | [KITAI19019/koishi-plugin-openai-provenance](https://github.com/KITAI19019/koishi-plugin-openai-provenance) | MIT | 2 | Verifica imagen generada por OpenAI con **C2PA + SynthID** dentro del bot |
| 🀄 **Bilibili** (plataforma APAC) | [MRtpHoZ/bili-ai-filter](https://github.com/MRtpHoZ/bili-ai-filter) | MIT (1.064 B) | 0 | **Lee la etiqueta oficial «含AI生成内容» de Bilibili y oculta el vídeo IA.** ★★ Prueba de que en China **la etiqueta ya existe en el producto** y hay ecosistema que la CONSUME |
| 🀄 **Pila Java AIGC** | [JavaerGe/lmmAI4j-web](https://github.com/JavaerGe/lmmAI4j-web) | Apache-2.0 (11.368 B) | 0 | Plataforma web de **内容标识** (marcado de contenido) para contenido sintético |
| **Android / galería** | [deckerst/aves](https://github.com/deckerst/aves) | BSD-3-Clause (1.524 B) | **5.615** | Explorador de metadatos más estrellado del plano. ⚠️ **Rama por defecto `develop`, no `main`** |

### Lo que este tier vertical NO tiene, dicho sin adornar

🔴 **NINGUNA de las plataformas de publicación abiertas y grandes —Drupal, Ghost, Joomla, Strapi,
Directus, PeerTube, Mastodon, Pixelfed— apareció con una pieza de procedencia en las búsquedas de este
pase.** La consulta `c2pa plugin wordpress OR cms OR dam` devolvió **10 repos en total** y **nueve son
de WordPress o de apps de escritorio**. **Es un hueco de medición además de un hueco real: no se
buscó plataforma por plataforma**, y queda como trabajo nombrado.

**Y la asimetría que hay que llevar a la primera reunión:** la plataforma que publica **no sabe nada
del deber**, pero **sí tiene la capacidad de romperlo** (`wptexturize`), **y además distribuye en su
propio directorio el plugin que lo borra**. **La integración no es «instalar el plugin oficial»: es
auditar el pipeline de publicación completo, que es trabajo de estudio y no de catálogo.**

## Pase 26 (2026-12-06) — el tier vertical del patrón oscuro: **la plataforma que vende es abierta y abundante; el módulo que la hace cancelable NO EXISTE como categoría**

**El patrón que se repite en las cinco plataformas.** Donde hay suministro abierto es en **poner el
banner de cookies**. Donde no hay nada es en **el flujo de cancelación**, que es justamente lo que
regulan India (`subscription trap`), Corea (art. 13(6)), la FTC (ROSCA) y la propuesta de DFA (botón
de cancelación etiquetado y recordatorios de renovación).

| Plataforma | Qué trae de serie para consentimiento | Qué trae para **cancelación / precio completo** | Licencia |
|---|---|---|---|
| **WordPress** (la plataforma del plano, como en el pase 25) | ✅ **Mucho**: [`wp-consent-level-api`](https://github.com/WordPress/wp-consent-level-api) (95★, **GPL-2.0**, push 2026-12-01) como API de interoperación entre plugins, y [`fabiodalez-dev/FAZ-Cookie-Manager`](https://github.com/fabiodalez-dev/FAZ-Cookie-Manager) (143★, **GPL-3.0**, push 2026-12-04) | 🔴 **Nada en el núcleo.** WooCommerce Subscriptions tiene piezas sueltas y **GPL-3.0**: [`…-cancel-subscription-confirmation`](https://github.com/woocommerce/woocommerce-subscriptions-cancel-subscription-confirmation) (36★, 2024-05-29), `…-skip-pending-cancel` (21★), `…-cancel-on-refund` (16★) | GPL-2.0 / GPL-3.0 |
| **Magento / Adobe Commerce** | [`staempfli/magento2-module-cookie-consent`](https://github.com/staempfli/magento2-module-cookie-consent) (15★, **OSL-3.0**, 2020-09-16), `MdnAgency/magento-cookie-consent` (15★, OSL-3.0, 2025-04-28) | 🔴 **Nada** | ⚠️ **OSL-3.0, copyleft fuerte y poco común** |
| **Drupal** | ⚠️ **El módulo contribuido vive en drupal.org, no en GitHub**: lo que GitHub devuelve son espejos de **0★ y sin licencia**. ⭐ La excepción interesante: `DanePete/drupal-global-privacy-control` (0★, push **2026-12-03**) | 🔴 Nada | n/d |
| **Odoo** | 🔴 **Prácticamente nada**: `monemasrl/odoo_klaro` (0★, **MIT**, 2022-08-17) y `PrivadoInc/GDPR-Cookie-Consent-Odoo` (1★, **sin licencia**, 2021-02-06) | 🔴 Nada | MIT / ninguna |
| **Medusa / Shopify** | 🔴 **Cero.** `shopify consent banner app open source` devuelve **0 resultados**; en Medusa no hay plugin de consentimiento | — | — |

⇒ ★★★ **LA FORMA DE LA OPORTUNIDAD, Y ES LA MÁS CONCRETA DEL PASE: las cinco plataformas de comercio
abierto resuelven el consentimiento y NINGUNA resuelve la cancelación.** Y la cancelación es:
(a) una de las 13 categorías indias (`subscription trap`), (b) una de las seis coreanas
(obstrucción de cancelación), (c) el objeto entero de la regla vacada de la FTC —que sigue
persiguiéndose por la Sección 5 y por ROSCA—, y (d) un requisito explícito de la propuesta de DFA
(botón de cancelación etiquetado + recordatorio de renovación).

🔴 **UN MÓDULO DE CANCELACIÓN CONFORME, PARAMETRIZADO POR JURISDICCIÓN, PARA WOOCOMMERCE Y MAGENTO, NO
EXISTE EN NINGUNA LICENCIA.** Es el hueco de suministro mejor definido que ha medido esta KB en los
pases 22-26: la obligación está enumerada en cuatro jurisdicciones, el objeto es un flujo de UI
acotado, y el suministro es cero.

⚠️ **CONTADO ANTES DE LLAMARLO HUECO, como ordenó travel 42 (contar los proveedores):** el lado
**propietario** sí está poblado — OneTrust, Usercentrics/Cookiebot, Didomi, Osano, Sourcepoint,
TrustArc, CookieYes, Termly, Securiti, Ketch (CMP) y, para suscripciones, Chargebee, Recurly,
Churnkey y Paddle (que venden *retention flows*, es decir **el flujo de cancelación como producto de
retención**). ⇒ ★★ **Y ESO ES EL HALLAZGO INCÓMODO DEL TIER VERTICAL: el flujo de cancelación tiene
mercado, pero se vende como HERRAMIENTA DE RETENCIÓN, es decir OPTIMIZADA PARA EL RESULTADO QUE LA
NORMA PROHÍBE. No es un mercado ausente; es un mercado cuyo incentivo apunta al lado contrario del
deber.** Compárese con la quinta forma de retail 28 (mercado absorbido por un lado) y la sexta de
travel 43 (absorbido por los dos lados de una gestión presencial): **esta es la SÉPTIMA forma de la
taxonomía de suministro de la flota — MERCADO CON INCENTIVO INVERTIDO.**

## Pase 27 (2026-12-06) — el tier vertical de la interoperabilidad de mensajería: **la plataforma de chat abierta es abundante y adoptable; lo que NO existe como categoría es el módulo que habla el canal del deber**

**El tier vertical de este plano es el más fuerte que ha medido esta KB en licencia y el más débil en
cobertura del deber.** Hay plataformas de mensajería abiertas, grandes, vivas y —tras resolver
`NOASSERTION`— adoptables. Ninguna trae un módulo de interoperabilidad del art. 7, porque ese módulo
no puede escribirse en abierto (tendencia 105).

| Plataforma | Repo | Licencia (leída) | ★ | Push | Por qué está aquí |
|---|---|---|---|---|---|
| **Rocket.Chat** | [RocketChat/Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) | ***!!!* **MIT (Expat) en el núcleo** (1.654 B, `ba8df3ebff76`, **LEÍDO**), `ee/` bajo licencia empresarial aparte — la API decía `NOASSERTION`** | **46626** | 2026-12-05 | **La plataforma más estrellada del plano y es adoptable con una sola cautela: no tocar `ee/`.** Su propia descripción se vende como *«Interoperable by design. Governed by you.»* ✅ **El candidato por defecto para un encargo de mensajería corporativa customizable con AI** |
| **Zulip** | [zulip/zulip](https://github.com/zulip/zulip) | ✅ **Apache-2.0** (11.358 B, `cfc7749b96f6`) | **26381** | 2026-12-05 | **La más permisiva de las grandes, sin asteriscos.** Modelo de hilos por tema. ⚠️ **Su Apache-2.0 es byte y sha IDÉNTICA a la de `runneglobal/interop`, dos proyectos sin relación: ver tendencia 111** |
| **SimpleX Chat** | [simplex-chat/simplex-chat](https://github.com/simplex-chat/simplex-chat) | ⚠️ **AGPL-3.0** (34.523 B, `8486a10c4393`) | **19849** | 2026-12-06 | **La red de mensajería sin identificadores de usuario.** 🔴 **Y es el contraejemplo conceptual del plano: el art. 7 presupone que existe una IDENTIDAD a la que dirigir el mensaje; SimpleX se diseñó para que no exista. Un deber de interoperar no es implementable contra un diseño sin direcciones** |
| **Element Web** | [element-hq/element-web](https://github.com/element-hq/element-web) | ⚠️ **AGPL-3.0** | **13695** | 2026-12-04 | El cliente Matrix de referencia. Es quien integró en 2024 los chats 1:1 Matrix↔WhatsApp por las APIs DMA de Meta |
| **ejabberd** | [processone/ejabberd](https://github.com/processone/ejabberd) | ***!!!* **GPL-2.0 con excepción de enlazado OpenSSL** (COPYING 18.132 B, `469bb8cfa3ef`, **LEÍDO**) — la API decía `NOASSERTION`** | **6757** | 2026-12-04 | **El servidor XMPP masivo.** 🔴 **Aquí `NOASSERTION` escondía un COPYLEFT, no un permiso: la dirección opuesta a Rocket.Chat, en el mismo pase** |
| **Openfire** | [igniterealtime/Openfire](https://github.com/igniterealtime/Openfire) | ✅ **Apache-2.0** (11.357 B, `b40930bbcf80`) | **3073** | 2026-12-04 | **El servidor XMPP permisivo, y el único de su capa que lo es.** ⚠️ **Sus bytes coinciden EXACTAMENTE con el control `apache/.github` y su sha256 NO: misma longitud, otro texto** |
| **Cinny** | [cinnyapp/cinny](https://github.com/cinnyapp/cinny) | ⚠️ **AGPL-3.0** | 4014 | 2026-12-06 | Cliente Matrix alternativo, vivo hoy. Útil como piel de marca sobre un homeserver propio |
| **Wire** | [wireapp/wire-server](https://github.com/wireapp/wire-server) | ⚠️ **AGPL-3.0** | 2786 | 2026-12-05 | Back-end de Wire, **con MLS en producción**. Se marca como europeo en su propia descripción |
| **MongooseIM** | [esl/MongooseIM](https://github.com/esl/MongooseIM) | ⚠️ `NOASSERTION`; `COPYING` responde **HTTP 200** y **NO se descargó** — declarado, no supuesto | 1760 | 2026-12-04 | XMPP escalable de Erlang Solutions. **Pendiente de resolver la licencia antes de proponerlo** |
| **Delta Chat** | [deltachat/deltachat-core-rust](https://github.com/deltachat/deltachat-core-rust) | **16.914 B, `8886770921c3`** (banda MPL-2.0) | *(`repo:` dio **422**; `ls-remote` da **603 cabezas**)* | — | **Mensajería sobre correo electrónico: interoperabilidad por un protocolo que YA es universal.** 🔴 **Es la respuesta de ingeniería a este plano que no necesita permiso de nadie, y por eso merece el pase siguiente** |

**Once filas, las once con repo real y licencia leída por bytes salvo las dos excepciones declaradas
en la propia tabla.**

### Cómo customizar con AI sobre este tier, y el límite que hay que decirle al cliente

✅ **Lo que SÍ se puede entregar hoy:** Rocket.Chat o Zulip como plataforma, `matrix-rust-sdk`
(Apache-2.0) para el cliente, `openmls` (MIT) para el grupo cifrado, `beeper/bridge-manager`
(Apache-2.0) para orquestar puentes, y un participante agéntico por MCP
(`mjknowles/matrix-mcp-server`, MIT) **dentro de la sala**, no sobre el buzón del jardín.

🔴 **Lo que NO se puede entregar y hay que decirlo en la primera reunión: un conector al canal del
art. 7.** No por falta de habilidad, sino porque la documentación llega **bajo NDA** (BEREC BoR (25)
21) y lo que se escriba con ella no se puede publicar. **El entregable abierto llega hasta el borde
del jardín; el último metro es un contrato bilateral, no un repo.**

## Pase 28 (2026-12-06) — el tier vertical del deber de supresión: **la plataforma de privacidad existe y es Apache-2.0; el catálogo que hace falta ANTES de borrar también — y el conector DROP del lado del corredor NO EXISTE para ninguna de las dos**

**La pregunta vertical de este plano no es «con qué borro», es «cómo sé DÓNDE está el identificador».** Un corredor no puede reportar un estado por ítem si no sabe en qué almacén vive cada identificador. Por eso el tier vertical aquí son **dos capas que ya existen y son permisivas**, más **una categoría ausente**.

| Plataforma | Repo | Licencia | ★ | Push | Papel y cómo se le pone IA encima |
|---|---|---|---|---|---|
| **Fides** | [ethyca/fides](https://github.com/ethyca/fides) | **Apache-2.0** | 485★ | 2026-08-06 | ⭐ **La plataforma del plano.** *Privacy Engineering & Compliance Framework*: Python, 95 forks, descubrimiento de datos y orquestación de solicitudes de privacidad. **Es donde encaja el lado del corredor.** ⚠️ Cuatro meses sin push |
| **DataHub** | [datahub-project/datahub](https://github.com/datahub-project/datahub) | **Apache-2.0** | 13.054★ | **2026-12-06** | ⭐ El catálogo más vivo (empujado **hoy**). **Sin linaje no hay supresión demostrable**: resuelve «¿en qué tabla vive este correo?», que es el 80 % del trabajo real del deber |
| **Apache Atlas** | [apache/atlas](https://github.com/apache/atlas) | **Apache-2.0** | 2.166★ | **2026-12-03** | Gobierno y metadatos para pilas Hadoop/Java. La alternativa cuando el cliente ya es Java y no quiere otro runtime |
| **CookieConsent** | [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | **MIT** | 5.798★ | **2026-12-05** | **FRONTERA, ya en esta KB por el pase 26.** Captura el consentimiento en la superficie; **no toca el deber de supresión del corredor.** Se nombra para que nadie lo confunda con esta capa |
| **gpc-web-crawler** | [privacy-tech-lab/gpc-web-crawler](https://github.com/privacy-tech-lab/gpc-web-crawler) | **MIT** | 14★ | **2026-12-05** | **Ya en la KB (pase 26).** El verificador: **señal enviada contra comportamiento observado.** Reutilizable tal cual para auditar si una supresión se respetó |

### 🔴 La categoría que NO existe, y se dice con el nombre que tendría

**No hay módulo, plugin ni conector —para Fides, para DataHub, para Atlas ni para nada— que haga el lado del corredor de DROP:** descargar la lista, **normalizar y hashear con las reglas del Estado**, casar contra los almacenes, **reportar un estado por ítem** y sostener la cadencia de acceso y el plazo de procesamiento. Lo único que existe es [`mlaass/drop-hash`](https://github.com/mlaass/drop-hash) (**MIT, 0★**), que resuelve **la parte difícil y aislada** —el hashing byte-exacto— **y deja sin hacer toda la integración.** ⇒ **Esa es la forma exacta del entregable: no hay que inventar el algoritmo, hay que conectarlo.**

⚠️ **Y la advertencia de licencia que decide el proyecto:** las **listas** de corredores del ecosistema abierto son **CC BY-NC-SA 4.0** (`yaelwrites` 7.048★, `optery` 68★). **Se puede adoptar el runner MIT y NO se puede entregar la lista.** En un proyecto comercial el inventario de corredores hay que **construirlo desde los registros estatales**, que son fuente pública, en vez de heredarlo del repo más estrellado.

## Pase 29 (2026-12-07) — el tier vertical del plano del ACTOR: **las plataformas que sostienen el expediente YA EXISTEN, son maduras y tienen entre 271★ y 4.584★ — y NINGUNA sabe quién es el obligado**

**La pregunta vertical de este plano no es «con qué escaneo», es «DÓNDE VIVE EL EXPEDIENTE».** El fabricante del CRA tiene que sostener documentación técnica, diligencia debida sobre componentes de terceros (art. 13(5)) y un proceso de vulnerabilidades, **durante todo el período de soporte.** Eso no es un escáner: es un sistema que un equipo opera. **Y aquí, por una vez en este plano, el suministro es maduro, vivo y en su mayoría permisivo.**

| Plataforma | Repo | Licencia (bytes/sha256 **crudos**) | ★ | Push | Papel y cómo se le pone IA encima |
|---|---|---|---|---|---|
| **Dependency-Track** | [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track) | **Apache-2.0** (11.357 B, `b40930bbcf80`) | **4.584★** / 888f | **2026-12-04** | ⭐⭐⭐ **LA PLATAFORMA DEL PLANO.** Monitorización **continua** de componentes a partir de SBOM: es donde el art. 14 deja de ser un susto y se vuelve un panel. **Aquí encaja el agente que tría y redacta la notificación** |
| **ScanCode Toolkit** | [aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit) | **Apache-2.0** (11.357 B, `c71d239df917` = **canónico EXACTO**) | 2.694★ / 899f | **2026-12-04** | ⭐⭐ **El que produce el hecho que el CRA exige**: qué componentes hay y bajo qué licencia. ⚠️ **La API decía `NOASSERTION`: su licencia está en `apache-2.0.LICENSE` y en `develop`/`master`, NO en `main` ni en `LICENSE`** |
| **OSS Review Toolkit (ORT)** | [oss-review-toolkit/ort](https://github.com/oss-review-toolkit/ort) | **Apache-2.0** (**11.358 B**, `f5070e490b88`) | 2.129★ / 397f | **2026-12-05** | ⭐⭐ Orquesta analizar → escanear → evaluar política → **generar el informe**. **Es el motor de política**: la regla «este componente no entra» se escribe aquí, no en el agente |
| **GUAC** | [guacsec/guac](https://github.com/guacsec/guac) | **Apache-2.0** (11.346 B, `ef9b46b601ea`) | 1.586★ / 232f | **2026-12-06** | Convierte SBOM/atestaciones dispersos en un **grafo consultable** de procedencia. **La capa que responde «¿de dónde vino esto?»**, que es la pregunta del art. 13(5) |
| **Eclipse SW360** | [eclipse-sw360/sw360](https://github.com/eclipse-sw360/sw360) | ⚠️ **EPL-2.0** (15.649 B, `8b56f0bc676b`) | 271★ / **396f** | **2026-12-04** | ⭐ **El expediente como sistema de registro**: catálogo de componentes, *clearing* y documentación por release. **Misma casa que el ORC WG (Eclipse): es el vertical natural de esta doctrina.** ⚠️ EPL-2.0, no permisiva pura |
| **FOSSology** | [fossology/fossology](https://github.com/fossology/fossology) | ⛔ **GPL-2.0** (44.620 B, `c19f1a98b321`) | 1.065★ / 717f | **2026-12-02** | Análisis de licencias con flujo de revisión humana y auditoría. ⛔ **Copyleft: se OPERA, no se empotra ni se redistribuye dentro del entregable** |
| **Cyberismo** | [CyberismoCom/cyberismo](https://github.com/CyberismoCom/cyberismo) | ⛔⚠️ **AGPL-3.0 + RIDER DE MARCA** (36.268 B, `5d83f5f8e70a`) | 13★ | **2026-12-05** | Gestión de seguridad «as code»; su `module-eu-cra` trae el contenido CRA. ⛔ **AGPL** y ⚠️ **añade una política de marca DESPUÉS de conceder** (ver abajo) |

✅ **7 filas reales, 7 vivas por `git ls-remote`, 0 filas de ejemplo. Cuatro de las siete son Apache-2.0 y las cuatro están empujadas esta semana.**

### ⚠️ **EL ÍTEM DE LEGALES QUE HEREDÉ DE LA FLOTA Y PAGÓ EN SU PRIMER USO AQUÍ: «¿LA LICENCIA AÑADE ALGO DESPUÉS DE CONCEDER?»**

`travel` 44 obligó a la flota a leer **hasta el final** del fichero de licencia, no sólo a identificar la familia. **Aplicado aquí, saltó al primer intento:** el `LICENSE` de **Cyberismo** mide **36.268 B** contra los **34.523 B** que esta flota midió para AGPL-3.0 — **1.745 B de más** — y lo que hay al final no es texto de la AGPL: es ***«The use of the Cyberismo trademark: https://cyberismo.com/trademark-policy/»*** más un descargo de garantía. ⇒ **ESPECIE NUEVA: RIDER DE MARCA SOBRE UN COPYLEFT DE RED.** No es la cláusula de jurisdicción suiza de openIMIS, pero es la misma forma: **una condición añadida a un texto cuyo §7 limita precisamente las condiciones añadidas.** **Pregunta de abogado, no de ingeniero, y queda abierta.** ⇒ **LA REGLA SE CONFIRMA EN UNA SEGUNDA INDUSTRIA Y SE QUEDA EN EL CHECKLIST.**

### 🔴 La categoría que NO existe, y se dice con el nombre que tendría

**Ninguna de las siete plataformas —ni ninguna otra que haya encontrado— MODELA EL ACTOR.** Todas asumen que ya sabes que eres el fabricante. **No hay en Dependency-Track, ni en ORT, ni en SW360, ni en GUAC:** (a) un campo que diga **si este release se pone en el mercado de la UE y por quién**; (b) la distinción **fabricante / importador / distribuidor / steward**, que cambia qué documentación hay que guardar; (c) **el registro de la decisión de modificación sustancial**, que es lo que convierte a un integrador en fabricante; ni (d) **el expediente de marcado CE**, que ninguna puede heredar porque **la ley prohíbe al upstream ponerlo** (considerando 19: los stewards *«should not be permitted to affix the CE marking»*).

⇒ ★★★ **ESA ES LA FORMA EXACTA DEL ENTREGABLE, Y ES UN MODELO DE DATOS, NO UN MODELO DE LENGUAJE: un «registro de actor y puesta en el mercado» montado SOBRE Dependency-Track o SW360.** No hay que inventar el escaneo —está hecho y es Apache-2.0— **hay que añadir la capa que dice QUIÉN RESPONDE POR ESTE RELEASE Y CON QUÉ PRUEBA.** Es poco código, es IP propia, y **es lo único del plano que no se puede descargar.**

⚠️ **Y LA ADVERTENCIA DE LICENCIA QUE DECIDE EL PROYECTO, INVERTIDA RESPECTO DEL PASE 28:** aquí **los MOTORES son permisivos** (Dependency-Track, ScanCode, ORT, GUAC: Apache-2.0) **y lo que arrastra condiciones es el REGISTRO y la DOCTRINA** (SW360 EPL-2.0, FOSSology GPL-2.0, Cyberismo AGPL+marca, y la doctrina del ORC WG en CC-BY-4.0, que **obliga a atribuir en cualquier material derivado que se entregue al cliente**). ⇒ **Se puede construir el producto; hay que citar la fuente del criterio.**

## Pase 30 (2026-12-08) — el tier vertical del art. 36: **las plataformas que ejecutan acuerdos de datos en Europa son maduras, Apache-2.0 y personalizables — y NINGUNA usa contratos inteligentes, que es justo lo que el deber regula**

**La inversión de este plano respecto de todos los anteriores:** en los pases 26-29 la plataforma existía y **no sabía nada del deber**. Aquí la plataforma existe, es excelente, y **el deber no se le aplica** — porque el art. 36 sólo muerde a quien ejecuta el acuerdo con un contrato inteligente, y estas plataformas lo ejecutan con **negociación de protocolo y políticas ODRL**.

### Plataformas desplegables y personalizables con IA encima

| Plataforma | ★ | Licencia (leída en bytes) | Qué es, y qué se le puede montar |
|---|---|---|---|
| [`eclipse-edc/Connector`](https://github.com/eclipse-edc/Connector) | 433 | Apache-2.0 (10.172 B · `59899c6091b5`) | **El Odoo de los espacios de datos europeos.** Plano de control y de datos, extensible por módulos Java. Es la base de Catena-X, Mobility Data Space y las distribuciones nacionales. |
| [`FIWARE/data-space-connector`](https://github.com/FIWARE/data-space-connector) | 61 | Apache-2.0 (11.357 B · `c71d239df917`) | Distribución integrada FIWARE + Eclipse, con despliegue documentado. **La vía más corta a un espacio de datos funcionando.** |
| [`Fraunhofer-AISEC/trusted-connector`](https://github.com/Fraunhofer-AISEC/trusted-connector) | 59 | Apache-2.0 (11.357 B · `c71d239df917`) | Conector de borde IoT de los IDS sobre Spring Boot, con aislamiento de cargas. Para el caso industrial/edge. |
| [`eclipse-tractusx/tractusx-sdk`](https://github.com/eclipse-tractusx/tractusx-sdk) | 15 | Apache-2.0 (11.560 B · `3ddf9be5c28f`) | SDK de Catena-X: el espacio de datos de automoción, que es el que de verdad tiene volumen de acuerdos. |
| [`fundacionctic/connector-building-blocks`](https://github.com/fundacionctic/connector-building-blocks) | 13 | ⚠️ **EUPL-1.2** (13.826 B · `469bc06528d4`) | Bloques de construcción sobre EDC. ⚠️ **Copyleft europeo: verificar antes de empaquetar cerrado.** |
| [`Mobility-Data-Space/mds-edc`](https://github.com/Mobility-Data-Space/mds-edc) | 8 | Apache-2.0 (11.357 B · `c71d239df917`) | Distribución nacional alemana. Útil como **referencia de personalización real** de EDC. |
| [`INESCTEC/dataspace-audit-logger`](https://github.com/INESCTEC/dataspace-audit-logger) | 1 | Apache-2.0 (13.368 B · `3dc13989abc2`) | Registra acuerdos finalizados, uso de datos y mensajes. **El módulo más cercano al archivo y continuidad del 36(1)(c) que existe en abierto.** |

✅ **7 filas reales, 7 verificadas con `git ls-remote`, 7 licencias leídas en bytes. Cero filas de ejemplo.**

### Cómo customizar con IA sobre este tier, y el límite que hay que decirle al cliente

1. **Agente de negociación de política sobre EDC** — las políticas son **ODRL**, es decir datos estructurados: un agente puede proponer, comparar y explicar ofertas de política, y un humano firma. **No toca el art. 36 y es entregable hoy.**
2. **Agente de clasificación del obligado** — lee el despliegue y responde la única pregunta que decide la exposición: *¿este sistema ejecuta el acuerdo con un contrato inteligente, y somos nosotros el «vendedor» o el «desplegador profesional»?* **Si la respuesta es «no hay contrato inteligente», el art. 36 no aplica y eso es un entregable de dos páginas que vale una auditoría.**
3. **Expediente de conformidad del 36 para quien SÍ tiene contrato inteligente** — Receta 52 de `compose/patterns.md`, con el comprobador ya ejecutado.

### 🔴 La categoría que NO existe, y se dice con el nombre que tendría

**«Módulo de conformidad del art. 36 para un conector de espacio de datos».** No existe para ninguna de las siete plataformas, y **es coherente que no exista**: ninguna de las siete usa contratos inteligentes. ⚠️ **Y por eso el entregable de este plano NO es un módulo: es el DICTAMEN de que no hace falta.** Es el primer plano de 30 en que **el trabajo más valioso es demostrar que el deber no se aplica**.

### ⚠️ El límite de este tier, declarado

**Ninguna de las siete declara conformidad con el art. 36, y no tendrían por qué.** No interpretes su silencio como incumplimiento: **interpretarlo así es exactamente el error que este pase documenta.** El art. 36 tiene un ámbito estrecho (quien *vende* una aplicación que *usa* contratos inteligentes para ejecutar el acuerdo), y el ecosistema abierto europeo cae **fuera** de él.

## Pase 31 (2026-12-08) — el tier vertical del art. 53(1)(d): **las plataformas que guardan el hecho son maduras, Apache-2.0 y personalizables — y el formulario que la ley exige no lo emite ninguna**

**Por qué este plano tiene tier vertical de verdad.** El resumen del contenido de entrenamiento **no es un problema de modelo: es un problema de catalogación**. La plantilla pide, sección a sección, lo que un catálogo de datos ya almacena: nombre exacto del dataset, enlace, fechas de recolección, cuota por modalidad, estado de licenciamiento y descripción del procesado. ⇒ **La plataforma base no es un framework de IA: es un catálogo de metadatos.**

### Plataformas desplegables y personalizables con IA encima

| Plataforma | Licencia (leída en bytes) | ★ | Estado | Por qué sirve para este deber |
|---|---|---|---|---|
| [**OpenMetadata**](https://github.com/open-metadata/OpenMetadata) | **Apache-2.0** (11.356 B · `2b42edef8fa5`) | **15.985** | Vivo (2026-12-08) | 🥇 **La recomendación por defecto del plano.** Catálogo + calidad + **linaje a nivel de columna** + **servidor MCP propio** ⇒ un agente puede consultar el linaje sin integración nueva. Permisiva: empotrable en producto cerrado. Empresa comercial detrás (Collate) con SaaS gestionado, que es exactamente el patrón Odoo. |
| [**DataHub**](https://github.com/datahub-project/datahub) | **Apache-2.0** (11.365 B · `8c2683c14192`) | **13.062** | Vivo (2026-12-08) | **La alternativa si el cliente ya tiene ingesta heterogénea**: 91 conectores, modelo de metadatos abierto, sin *feature gating* declarado. |
| [**Unity Catalog**](https://github.com/unitycatalog/unitycatalog) | **Apache-2.0** (11.357 B · `86d3f3a95c32`) | 3.602 | Vivo (2026-12-08) | **El único del tier que cataloga datos Y MODELOS en el mismo plano de nombres** — útil cuando el entregable debe ligar «este modelo» con «estos datasets», que es el eje del 53(1)(d). |
| [**Croissant** (MLCommons)](https://github.com/mlcommons/croissant) | **Apache-2.0** (`LICENSE.md`, 10.174 B · `2ee41112a44f`) | 929 | Vivo (2026-12-03) | 🥇 **El vehículo de intercambio del manifiesto.** Formato de alto nivel para datasets de ML: recursos, campos, procedencia. No es una plataforma desplegable, es el **esquema** sobre el que se serializa lo que las demás guardan. |
| [**CKAN**](https://github.com/ckan/ckan) | 🔴 **AGPL-3.0-or-later** (`LICENSE.txt`, 2.504 B · `b6aec52386e4`; la API dice `NOASSERTION`) | 5.172 | Vivo (2026-12-08) | Portal de datos clásico y muy personalizable. ⛔ **COPYLEFT DE RED: desplegable para el cliente, NO empotrable en un SaaS propietario.** Si la propuesta incluye producto, no es esta. |
| [**Apache Atlas**](https://github.com/apache/atlas) | Apache-2.0 (según API) | 2.166 | Vivo (2026-12-08) | Gobierno de la ASF. Encaje fuerte sólo en entornos Hadoop; fuera de ahí, OpenMetadata lo supera. |
| [**OpenLineage** + **Marquez**](https://github.com/OpenLineage/OpenLineage) | Apache-2.0 (según API) | 2.814 + 2.321 | Vivos | **El estándar + su implementación de referencia para el LINAJE.** Es la pieza que contesta «¿qué *shards* entraron en esta ejecución de entrenamiento?», que es el 53(1)(d) formulado aguas arriba. |

⛔ **NO USAR, y es la fila más útil de la tabla:** [**Amundsen**](https://github.com/amundsen-io/amundsen) — **`archived=true`, último empuje 2026-09-10, 4.780★.** 🔴 **Un competidor comercial (Atlan) publicó esa misma fecha de archivo; la verifiqué contra el artefacto y es correcta.** 📌 **Lección reutilizable: las estrellas NO decaen, y `pushed_at` por sí solo no distingue «tranquilo» de «retirado formalmente». LEE EL CAMPO `archived` SIEMPRE** — es un booleano gratis que ahorra una recomendación muerta.

### Cómo customizar con IA sobre este tier, y el límite que hay que decirle al cliente

1. **El catálogo es el sistema de registro, no el documento.** OpenMetadata/DataHub guardan los hechos; el entregable es el **resumen publicado en el sitio web del proveedor**. La pieza que falta entre los dos es un **renderizador de plantilla**, y en abierto existe uno solo: `corpuscard` (MIT, 0★).
2. **El manifiesto se serializa en Croissant y el formulario se genera desde el manifiesto.** Nunca al revés: si el documento es la fuente de verdad, el *diff* de seis meses es imposible.
3. **El linaje decide el enrutado de sección, no el humano.** Las tres condiciones de «publicly available» (compilado por tercero ∧ gratuito ∧ descargable) son una consulta al catálogo, y el **umbral del 3 % por modalidad después del preprocesado** es una agregación. Ambas están implementadas y ejecutadas en `compose/pase31_art53_section21_router.py`.
4. ⚠️ **EL LÍMITE, Y HAY QUE DECIRLO ANTES DE LA PROPUESTA:** ninguna de estas plataformas emite el documento del art. 53 ni los 12 items de AB 2013, y **ninguna menciona el artículo** (`"Article 53"` = 0/6; `"AB 2013"` = 0/6). Lo que se vende es **el mapeo y el linaje**, no la plataforma — y el mapeo es nuestro trabajo, no un módulo que se activa.
5. 🔴 **Y el límite comercial: CKAN es AGPL.** Si el cliente quiere el generador como producto, el substrato tiene que ser OpenMetadata, DataHub o Unity Catalog.

### 🔴 La categoría que NO existe, y se dice con el nombre que tendría

**«Catálogo de datos con salida de conformidad de divulgación de entrenamiento»** — un catálogo que, además de almacenar, **emita el formulario de la jurisdicción que toque**. Censo anclado: **`"Article 53" AI Act` → 7 repos en todo GitHub**, ninguno de ellos una plataforma de catálogo; **`"training content summary"` → 1**; **`"training data transparency"` (entre comillas) → 3**. Frente a los **más de 4,3 millones de repos relacionados con IA** que contaba Octoverse 2025. ⇒ **La categoría está vacía y su vecindario está lleno.**

## Pase 32 (2026-12-09) — el tier vertical del límite del dato personal: **las plataformas que anonimizan existen, son maduras y son permisivas — y la mejor de todas NO ESTÁ EN GITHUB**, que es un punto ciego de este método de censo

> **Qué se puede partir de aquí.** A diferencia de casi todos los planos normativos que esta KB ha
> medido, aquí **sí hay plataformas operables**: con interfaz, con modelos de riesgo y con años de
> uso en hospitales y administraciones. No hace falta construir el motor. **Lo que ninguna hace es
> emitir el dictamen por destinatario que el C-413/23 P convirtió en la pregunta decisiva.**
> **6 filas reales.**

| Plataforma | Licencia (leída del archivo salvo nota) | ★ | Último empuje | Qué opera ya | Qué habría que ponerle encima |
|---|---|---|---|---|---|
| [arx-deidentifier/arx](https://github.com/arx-deidentifier/arx) | **Apache-2.0**, apéndice suprimido (raw 10.351 / norm 9.007 / `15c86b4e851a`) | 741 | 2025-10-01 | Herramienta de escritorio con GUI: *k*-anonimato, *l*-diversidad, *t*-cercanía, riesgo de reidentificación, utilidad del dato | El dictamen relacional: ARX mide el riesgo **del dataset**, no el del **par (dato, destinatario)** |
| [dTsitsigkos/Amnesia](https://github.com/dTsitsigkos/Amnesia) | 🔴 **BSD-3-Clause + Apache-2.0 en 4 ficheros del NÚCLEO** (raw 1.871 / norm 1.819 / `b6d295179a31`) | 176 | 2025-12-25 | Anonimizador con interfaz web, de OpenAIRE: *k*-anonimato y *km*-anonimato sobre tablas y conjuntos | **Leer la licencia antes de vendorizar**: los 4 ficheros exceptuados son `algorithms/flash/` — el algoritmo de retícula, o sea **el motor** |
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | **MIT** (raw 1.084 / norm 1.042 / `2e256d4ed7e6`) | 12.251 | 2026-12-07 | Framework extensible de reconocedores de PII: analizador, anonimizador, imágenes, con despliegue en contenedor | Mapear sus reconocedores a **las 18 categorías del *Safe Harbor*** de HIPAA — ver `Receta 61` |
| **PostgreSQL Anonymizer** — canónico en [gitlab.com/dalibo/postgresql_anonymizer](https://gitlab.com/dalibo/postgresql_anonymizer) | **PostgreSQL License** (permisiva, tipo BSD; badge de los espejos) | — (ver nota) | — | Extensión de PostgreSQL: enmascarado dinámico, *anonymous dumps*, reglas declarativas **en el propio esquema** | Es la pieza que falta en casi todo *stack*: anonimiza **donde vive el dato**, no en el pipeline |
| [Clinacuity/CliniDeID](https://github.com/Clinacuity/CliniDeID) | 🔴 **GPL-3.0** (badge) | 11 | 2023-08-13 | De-identifica notas clínicas **según HIPAA** — el único del censo que nombra el estándar que implementa | 🔴 **GPL-3.0 ⇒ no apto para producto cerrado.** Copiar el *mapeo*, no el código |
| [GEMINI-Medicine/pyDeid](https://github.com/GEMINI-Medicine/pyDeid) | **MIT en markdown** (raw 1.074 / norm 1.034 / `c38985996811`) | 13 | 2025-11-26 | Refactor en Python del *De-identification Software* de PhysioNet | Δ+2 sobre el ancla MIT **sólo por el `# ` del encabezado markdown**: misma licencia, otro formato |

### 🔴🔴 EL PUNTO CIEGO DEL MÉTODO, Y CHOCA CON LA REGLA DE CALIDAD DE ESTE ENCARGO

**`PostgreSQL Anonymizer` no tiene repositorio en GitHub.** Su casa canónica es
**`gitlab.com/dalibo/postgresql_anonymizer`**, viva y verificada (`git ls-remote` → `exit=0`,
`sha=4c2eb297e780`; control inexistente → `exit=128`). En GitHub **sólo hay espejos y forks**, y el
más estrellado es **`neondatabase/postgresql_anonymizer`, 25★, descrito literalmente como «Neon fork
of https://gitlab.com/dalibo/postgresql_anonymizer»**.

⇒ ***!!! **SI SE ORDENA EL CENSO POR ESTRELLAS **EN GITHUB**, LA RESPUESTA CORRECTA NO APARECE Y EN SU LUGAR SE PUBLICA UN FORK DE 25★ COMO SI FUERA LA PLATAFORMA. Y LA REGLA DE CALIDAD DE ESTE ENCARGO —«toda fila debe llevar una URL REAL de repo (github.com/...)»— **FUERZA EXACTAMENTE ESE ERROR**. Lo resuelvo nombrando el canónico de GitLab en la celda y declarando el conflicto aquí, en vez de fabricar una fila de GitHub que sería falsa.*** !!!

📌 **REGLA PARA LA FLOTA: un censo restringido a GitHub mide la POPULARIDAD EN GITHUB, no el estado
del arte. Antes de concluir «la mejor opción tiene N★», comprobar si el proyecto vive en GitLab,
Codeberg, Savannah o en el *git* del propio proyecto.** La señal más barata: un repo de GitHub cuya
descripción empieza por «*fork of*» o «*mirror of*» con una URL de otro *host* **es el indicio de
que el canónico está fuera**, y había **cinco** de ellos en este plano.

### La categoría que NO existe, dicha con el nombre que tendría

**«Dictamen de identificabilidad por destinatario»** — un artefacto que, dado un dataset ya
tratado y **un destinatario concreto**, emita un juicio fechado y argumentado sobre si para *ese*
destinatario el dato es personal, con los medios considerados y los descartados.

**Censo anclado:** `"C-413/23"` mide **500 aciertos en 249 repos distintos** en el índice de código
de GitHub, y de esos aciertos **el 84,0 % está en prosa** (420 de 500; 368 son `.md`) y **el 10,4 %
en rutas de código** (52 de 500). ⇒ **La regla que decide está ampliamente CITADA y casi nunca
EJECUTADA.** Ninguna de las 6 plataformas de arriba la menciona.

⚠️ **Límites de este tier, antes de la propuesta:** (1) **no probé ninguna plataforma** —ni
instalación ni ejecución—, sólo licencia y metadatos; (2) `arx` llevaba **14 meses sin empuje** y
`Amnesia` casi **12**, lo que en este dominio no es abandono pero sí hay que decirlo; (3) `CliniDeID`
lleva **más de tres años** sin empuje y es GPL-3.0: cítese como **evidencia de que el mapeo HIPAA se
ha hecho**, no como dependencia; (4) **no verifiqué** que los 4 ficheros exceptuados de `Amnesia`
sigan en el árbol.

## Pase 33 (2026-12-10) — el tier vertical del control de exportación: **las plataformas que guardan el envío, el socio y el destino existen, son enormes y son COPYLEFT — y tienen CERO menciones de ECCN, medido con control positivo en el mismo repo**

> **El plano.** *¿Puede esta persona, en este país, acceder a este código?* El dato que hace falta
> para contestarlo —qué se envía, a quién, a qué país— vive en un ERP. **La determinación no vive
> en ninguno.**

### ★★★ LA MEDIDA, CON CONTROL POSITIVO EN EL MISMO REPOSITORIO

| Consulta acotada por `repo:` | `total_count` | Qué prueba |
|---|---|---|
| `repo:odoo/odoo ECCN` | **0** | El ERP más grande del mundo abierto no nombra la clasificación |
| `repo:frappe/erpnext ECCN` | **0** | Tampoco el segundo |
| `repo:odoo/odoo invoice` | **6.480** | 🟢 **CONTROL POSITIVO: el corpus SÍ está indexado** ⇒ los dos ceros son **ausencias reales**, no un artefacto de indexación |

⇒ ***!!! **CUARTA VEZ QUE ESTA KB MIDE LA MISMA FORMA Y QUINTA DE LA FLOTA: EL VERTICAL TIENE EL
DATO Y NO TIENE EL DEBER.** Pases 29 (actor del CRA), 31 (resumen de entrenamiento), 32 (límite del
dato personal) y ahora 33; más `retail` 33 (sellos) y `travel` 49 (habilitación del conductor).*** !!!
📌 **Ya no es un hallazgo por plano: es una PROPIEDAD del software vertical abierto. Guarda hechos,
no veredictos. Escríbelo como premisa de propuesta, no como descubrimiento.**

### Las plataformas reales, con su licencia y su límite

| Plataforma | Licencia | ★ | Último empuje | Qué guarda que sirve al plano | Qué NO hace |
|---|---|---|---|---|---|
| [odoo/odoo](https://github.com/odoo/odoo) | ⚠️ **badge `NOASSERTION`; el fichero dice LGPLv3** (ver nota) | 56.418 | 2026-12-10 | Socio, dirección de entrega, país de destino, líneas de producto, albarán, factura | **Ninguna clasificación de control de exportación.** `ECCN` = 0 |
| [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** (`license.txt` leído: «GNU GENERAL PUBLIC LICENSE, Version 3, 29 June 2007») | 42.031 | 2026-12-10 | Igual: cliente, envío, destino, artículo | Idem. `ECCN` = 0 |
| [fossology/fossology](https://github.com/fossology/fossology) | **GPL-2.0** | 1.065 | 2026-12-10 | El expediente maduro de **cumplimiento de LICENCIAS**, con flujo de revisión humana | **Es cumplimiento de licencias, no de exportación.** No modela destino ni persona |
| [anchore/syft](https://github.com/anchore/syft) | **Apache-2.0** | 10.041 | 2026-12-04 | **SBOM**: qué componentes criptográficos hay dentro, con precisión forense | No tiene campo de destino, de ciudadanía ni de ECCN |
| [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen) | **Apache-2.0** | 1.154 | 2026-12-10 | SBOM CycloneDX multi-lenguaje | Idem |

🔴🔴 **EL PROBLEMA DE LICENCIA QUE DECIDE LA ARQUITECTURA, Y HAY QUE DECIRLO ANTES DE PROPONER:**
las dos plataformas que tienen el dato del plano son **LGPLv3 y GPL-3.0**; las dos que tienen el
inventario del artefacto son **Apache-2.0**. ⇒ ***EL LADO «QUÉ SE ENVÍA Y A QUIÉN» ES COPYLEFT Y EL
LADO «QUÉ CONTIENE» ES PERMISIVO. UNA SOLUCIÓN QUE LOS FUSIONE EN UN PRODUCTO HEREDA EL COPYLEFT;
UNA QUE LOS DEJE COMO SERVICIOS SEPARADOS NO.*** 🟢 **La arquitectura correcta aquí no la elige el
ingeniero: la elige la licencia. Corre el ERP como sistema, no como biblioteca.**

⚠️ **NOTA DE METROLOGÍA, Y CORRIJO UNA HIPÓTESIS MÍA DE HACE DIEZ MINUTOS.** Al ver que
`odoo/odoo` da badge **`NOASSERTION`** y que su `LICENSE` **empieza** con «*For copyright
information, please see the COPYRIGHT file*», formulé que el fichero era **un puntero sin texto de
licencia** —habría sido un modo de fallo nuevo—. **Leí los 20.480 bytes y mi hipótesis era FALSA:**
el fichero declara en prosa «*Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version
3 (LGPLv3), as included below*» **e incluye el texto**. Lo que confunde al clasificador es que la
**LGPL se expresa como un conjunto de permisos ADICIONALES sobre la GPL**, de modo que el fichero no
resuelve a un único SPDX. 📌 **LA LECCIÓN DE MÉTODO, QUE VALE MÁS QUE EL DATO: LEÍ 3 LÍNEAS Y
CONSTRUÍ UNA TESIS; 20.480 BYTES LA REFUTARON. `head -3` NO ES LEER UN FICHERO DE LICENCIA.** 🔵 Y
confirma a `travel` 49: **`NOASSERTION` no informa en ninguna dirección** — aquí el badge calla y el
fichero es explícito.

### Lo que NO existe, buscado y declarado

🔴 **No hay plataforma vertical abierta de *global trade management*.** `global trade management
open source` a nivel de repositorio = **4**, y **los cuatro son ruido** (volcados de términos de
servicio y un trabajo sobre DeFi); `trade compliance ERP module` = **0**. ⇒ **el equivalente de
Odoo para control de exportación NO EXISTE en abierto.** 🟢 **Y eso es una oportunidad, no una
pared: el dato ya está en Odoo/ERPNext y el inventario ya está en `syft`; lo que falta es la capa de
determinación, que es precisamente lo que `commoditybench` permite MEDIR antes de venderla.**

---

## Pase 34 (2026-12-10) — el tier vertical de la **soberanía digital del puesto de trabajo**: por primera vez en 34 pases, **la plataforma que un estudio PUEDE revender es la que escribió un Estado**

> **El patrón de este tier se invierte respecto de los 33 pases anteriores.** La regla que esta KB
> viene midiendo es «la plataforma que un estudio desplegaría es la que no puede revender» (pases 17,
> 18, 19…). **Aquí no:** la plataforma más grande del plano hecha por una comunidad es **AGPL-3.0**,
> y la hecha por un **Estado** es **MIT**. ⇒ **el camino permisivo existe, y es el estatal.**

### Desplegables y personalizables con IA encima — **verificados hoy y entregables**

| Plataforma | Repo | ★ | Licencia | Qué opera ya un equipo, y qué se le puede montar encima |
|---|---|---|---|---|
| **La Suite numérique** (Francia, DINUM) | [suitenumerique/docs](https://github.com/suitenumerique/docs) + [meet](https://github.com/suitenumerique/meet) + [drive](https://github.com/suitenumerique/drive) + [people](https://github.com/suitenumerique/people) | 17.028 / 2.535 / 499 / 146 | ✅ **MIT** | Documentos, videoconferencia, ficheros y buzones. **Re-licenciable y empaquetable.** 🔵 Objetivo declarado: **500.000 puestos para 2027** (fuente única) |
| **Grist** | [gristlabs/grist-core](https://github.com/gristlabs/grist-core) | 12.179 | ✅ **Apache-2.0** | La hoja de cálculo relacional de La Suite. **Y tiene el mejor MCP del plano (57★, MIT)** |
| **Keycloak** | [keycloak/keycloak](https://github.com/keycloak/keycloak) | 38.323 | ✅ **Apache-2.0** | El IAM que el cliente probablemente ya tiene. **Zona de aterrizaje de identidad** |
| **Jitsi Meet** | [jitsi/jitsi-meet](https://github.com/jitsi/jitsi-meet) | 30.394 | ✅ **Apache-2.0** | Videoconferencia autoalojada |
| **OSISM / Sovereign Cloud Stack** | [osism/testbed](https://github.com/osism/testbed) | 61 | ✅ **Apache-2.0** | **La línea base ejecutable del SCS.** El sustrato de nube soberana sobre OpenStack |
| **Gardener** | [gardener/gardener](https://github.com/gardener/gardener) | 3.494 | ✅ **Apache-2.0** | Kubernetes homogéneo sobre cualquier infraestructura. Origen SAP — **europeo y permisivo** |
| **Eclipse EDC** | [eclipse-edc/Connector](https://github.com/eclipse-edc/Connector) | 435 | ✅ **Apache-2.0** | Conector de espacio de datos (linaje Gaia-X/IDS). **La pieza de intercambio entre organismos** |

### ⚠️ Las que un estudio desplegaría y **NO puede revender cerradas** — y ninguna lo dice en su etiqueta de GitHub

| Plataforma | ★ | Licencia real (leída) | Qué bloquea exactamente |
|---|---|---|---|
| **Nextcloud** | 37.786 | 🔴 **AGPL-3.0** | **La plataforma de referencia del plano en Europa.** Ofrecerla como servicio modificado obliga a liberar las modificaciones |
| **ONLYOFFICE Docs** | 7.212 | 🔴 **AGPL-3.0** | Los editores que la mayoría acopla a Nextcloud |
| **CryptPad** | 8.133 | 🔴 **AGPL-3.0** | Suite cifrada extremo a extremo |
| **Element / Synapse** | 13.702 / 4.869 | 🔴 **AGPL-3.0** | Mensajería Matrix. **Es la base de Tchap, la mensajería del Estado francés** |
| **OpenProject** | 18.167 | 🔴 **GPL-3.0** | Gestión de proyectos. ⚠️ **y el slug `openproject/openproject` no existe: es `opf/openproject`** |
| **Zitadel** | 15.770 | 🔴 **AGPL-3.0** | IAM. **Elegirlo en vez de Keycloak cambia lo que el cliente puede entregar** |
| **Collabora Online** | 3.416 | **MPL-2.0** por referencia (`COPYING` = 193 B; la API dice `NOASSERTION`) | Menos restrictiva que AGPL, **pero el repo de GitHub es sólo incidencias: el desarrollo está en Gerrit** |
| ~~**Open WebUI**~~ | 160.755 | 🔴🔴 **NO ES OPEN SOURCE** (`All rights reserved`) | **No desplegar como pieza «abierta» de una pila soberana.** Es el error por defecto del plano |

### 🔵 Y la plataforma con más usuarios del plano, que **no es auditable desde aquí**

**openDesk** (ZenDiS, Alemania): **≈200.000 usuarios** contratados por administraciones 🔵, acuerdo
marco con **BWI** (fuerzas armadas alemanas) de **7 años** desde el Q2 de 2026 🔵. Empaqueta piezas
de este mismo tier (Nextcloud, Collabora/ONLYOFFICE, Element, OpenProject…), por lo que **hereda su
copyleft**. Su código vive en **OpenCoDE**, que **no resuelve desde este entorno**: no pude leer ni
una licencia suya. ⚠️ **Dos cosas que hay que saber antes de recomendarlo:**

1. **La puerta de entrada es de auditoría, no técnica:** el programa de socios (desde **2026-09-23**)
   exige **atestación BSI C5 y SEAL Level 3 del European Cloud Sovereignty Framework** 🔵. 🥇 **Eso
   es exactamente lo que un estudio puede producir, y no es software.**
2. 🔴 **ZenDiS comunicó el 2026-09-23 la exposición accidental de las claves de firma** de sus
   imágenes de contenedor y *charts* de Helm en un cambio de CI (dice no conocer compromiso) 🔵.
   **Para un cliente regulado, la verificación de cadena de suministro de openDesk es un punto de
   diligencia debida explícito, no una casilla.**

### Cómo customizar con AI sobre esto, sin vender la pieza que no se puede vender

1. 🟢 **Montar la capa agéntica sobre el tier MIT, no sobre el AGPL.** `conversations` (MIT) como
   cliente, **servidor MCP propio** sobre `docs`/`drive` (hoy sólo existen 4 repos de 0★). El
   resultado es entregable y cerrado si el cliente lo quiere así.
2. 🟢 **Si el cliente ya tiene Nextcloud (lo más probable en EMEA pública):** el conector existe y
   es **AGPL-3.0** (434★). ⇒ **cotizar integración y operación, NO un producto.** El permisivo de ese
   tier (`elgorro/aiquila`, MIT, 42★, 316 herramientas) es la alternativa si hace falta cerrar.
3. 🟢 **La identidad decide el resto:** Keycloak (Apache-2.0) + su MCP con licencia
   (`ChristophEnglisch/…`, 48★, MIT) — **no el de 50★ que no tiene licencia.**
4. ⚠️ **Lo que fija esto para un encargo:** en este plano **la elección de plataforma ES la elección
   de modelo de negocio.** Nextcloud/Element/OpenProject ⇒ servicios y operación. La Suite ⇒ producto.
   **Decidirlo en la primera semana, no en la entrega.**

## Pase 35 (2026-12-11) — el tier vertical de la reserva legible por máquina: **la plataforma donde el deber se cumple de verdad es el CMS y el SERVIDOR WEB, no una herramienta de IA — y la pieza de WordPress que lo hace es COPYLEFT**

> **Por qué este tier es distinto del de los 34 pases anteriores.** En este plano **no hay una
> plataforma vertical que personalizar**: la reserva de derechos se emite desde donde se sirve el
> contenido. El sustrato real son **CMS, servidores web y CDN**. Eso cambia la recomendación: el
> estudio no integra un producto, **modifica la capa de publicación del cliente**.

| Plataforma | Repo / pieza | Licencia | ★ | Papel, y la reserva |
|---|---|---|---|---|
| **WordPress** (RSL) | [jeffpaul/rsl-wp](https://github.com/jeffpaul/rsl-wp) | 🔴 **GPL-2.0-or-later** (**sólo en 3 manifiestos**, `T35-3`) | 36 | ⭐⭐⭐ **Emite términos RSL** desde WordPress: licencias por crawl/inferencia, servidor de licencias, JWT. **Copyleft: no se entrega cerrado** |
| **WordPress** (`robots.txt`) | [MADEVAL/WP-robots-generator](https://github.com/MADEVAL/WP-robots-generator) | 🔴 **GPL-3.0** (35.149 B) | 40 | Generador de `robots.txt`. **Copyleft fuerte.** Es el camino más corto al formato que la Medida 1.3 nombra |
| **nginx · haproxy · lighttpd · Caddy** | configs dentro de [ai.robots.txt](https://github.com/ai-robots-txt/ai.robots.txt) | ✅ **MIT** | 4.302 | ⭐⭐⭐ **El repo canónico TRAE la config de los cuatro servidores** (`nginx-block-ai-bots.conf`, `haproxy-block-ai-bots.txt`, `lighttpd-*.conf`, `Caddyfile`). **Permisivo y desplegable hoy** |
| **Pasarela delante de todo** | [TecharoHQ/anubis](https://github.com/TecharoHQ/anubis) | ✅ **MIT** (1.067 B) | **24.759** | ⭐⭐⭐ Portero por prueba de trabajo. **La única pieza del tier que un estudio puede revender cerrada** |
| **Editor de términos RSL** | [onurkanbakirci/rsl-editor](https://github.com/onurkanbakirci/rsl-editor) | ✅ **MIT** (1.071 B) | 22 | Compone el XML/robots de RSL. Permisivo, pequeño, **el punto de partida limpio** |

### 🔴 El hallazgo del tier: **la capa que PUEDE revenderse cerrada es la que BLOQUEA; la que DECLARA es copyleft**

🟢 **Contado por mí, por capa:**

| Capa del tier | Permisivo | Copyleft |
|---|---|---|
| **Bloquear / pasarela** (anubis, Pyison, nepenthes-py) | **3 de 3** (MIT) | 0 |
| **Declarar desde el CMS** (rsl-wp, WP-robots-generator) | **0** | **2 de 2** (GPL-2.0-or-later, GPL-3.0) |
| **Componer el término** (rsl-editor) | 1 (MIT) | 0 |

📌 **Y esto INVIERTE el hallazgo del pase 34.** Allí lo copyleft era «el software que el usuario
toca» y lo permisivo «lo que escribe un Estado». **Aquí el eje no es quién lo escribe: es qué hace
la pieza.** Bloquear es permisivo; **declarar dentro de un CMS es copyleft, y lo es por una razón
estructural que no tiene nada que ver con este plano — WordPress exige GPL a sus extensiones.**
🔵 **Lección de método: la licencia de un vertical puede estar determinada por la plataforma
anfitriona y no por el dominio.** No se puede derivar de la materia; hay que medirla.

⛔ **NO MEDIDO en este tier:** Drupal, Joomla, Ghost, Shopify y los CDN (Cloudflare, Akamai, Fastly)
**no son de código abierto en la parte que importa** o no los medí. Las fuentes secundarias dicen
que Cloudflare y Akamai respaldan RSL; **no lo verifiqué y no lo publico como hecho** (`G35-7`).

## Plataformas del dispositivo conectado: el **mecanismo de actualización** es el requisito común a los cuatro regímenes (2026-12-11, pase 36)

> **Por qué este tier y no otro.** Los cuatro regímenes del plano —RED DA/EN 18031 (UE), PSTI (RU),
> CLS/JC-STAR (APAC), Anatel (BR)— coinciden en **un** requisito técnico duro: **el dispositivo
> tiene que poder actualizarse de forma segura, y el fabricante tiene que declarar durante cuánto
> tiempo lo hará.** Esa es la pieza que un equipo **opera**, no una librería que se importa.
> **13 filas reales, todas con licencia leída por bytes.**

### 🚚 Gestión de actualización de dispositivo (OTA) — la capa que el deber exige

| Plataforma | Repo | ★ | Licencia (bytes · sha256[:12]) | Lectura para el estudio |
|---|---|---|---|---|
| **SWUpdate** | [sbabic/swupdate](https://github.com/sbabic/swupdate) | **1.923** | ⚠️ **GPL-2.0** (18.007 B · `dcc100d4161c`) | El más adoptado en Linux embebido. 🔴 Copyleft fuerte |
| **RAUC** | [rauc/rauc](https://github.com/rauc/rauc) | **1.296** | ⚠️ **LGPL-2.1** (26.419 B · `20e50fe7aae3`) | 🥇 **La pieza clave del tier: LGPL se ENLAZA desde producto cerrado.** Es la que permite entregar sin liberar |
| **Mender** | [mendersoftware/mender](https://github.com/mendersoftware/mender) | **1.267** | 🔴 **Apache-2.0 «unless indicated otherwise»** (10.351 B · `d7e8fd4ad053`) | ⚠️ **Concesión CONDICIONADA**, con las excepciones fuera del fichero. La API decía `NOASSERTION`. **No prometer sin leer** |
| **Eclipse hawkBit** | [eclipse-hawkbit/hawkbit](https://github.com/eclipse-hawkbit/hawkbit) | 620 | ⚠️ **EPL-2.0** (14.198 B · `0becf16567be`) | Servidor de distribución de actualizaciones. Copyleft débil |
| **Golioth firmware SDK** | [golioth/golioth-firmware-sdk](https://github.com/golioth/golioth-firmware-sdk) | 120 | ✅ **Apache-2.0** | Permisivo, pero el SDK de un servicio gestionado |

🔴🔴 **EL HALLAZGO ARQUITECTÓNICO DEL TIER: no existe opción permisiva de PILA COMPLETA.** El único
camino para entregar cerrado es **RAUC (LGPL, enlazable) + servidor propio**; `hawkBit` es EPL,
`SWUpdate` es GPL y `Mender` trae una concesión con reserva. ⇒ **El requisito que los cuatro
regímenes exigen por igual es justamente el que no tiene substrato permisivo completo.**
📌 **Sellado como `P36-4`:** no aparecerá un gestor OTA MIT/Apache/BSD puro de pila completa
(cliente + servidor + firma) con ≥1.000★.

### 🧱 Sistemas operativos y SDK de dispositivo — aquí sí es permisivo, y sin matices

| Plataforma | Repo | ★ | Licencia (bytes · sha256[:12]) | Nota |
|---|---|---|---|---|
| **OpenWrt** | [openwrt/openwrt](https://github.com/openwrt/openwrt) | **29.596** | ⚠️ **GPL-2.0-only** (`COPYING` **284 B** · `d7bcdf97912e`, **línea SPDX**) | 🔴 **La API dice `NOASSERTION` y la licencia es un PUNTERO, no un texto** (**modo #73**). Base de facto del router — que es **exactamente** el producto obligado en Singapur |
| **ESP-IDF** | [espressif/esp-idf](https://github.com/espressif/esp-idf) | **19.732** | ✅ **Apache-2.0** (11.358 B · `cfc7749b96f6`) | El SDK del chip más usado en IoT de consumo |
| **Zephyr RTOS** | [zephyrproject-rtos/zephyr](https://github.com/zephyrproject-rtos/zephyr) | **17.317** | ✅ **Apache-2.0** (11.358 B · `c6596eb7be85`) | RTOS de la Linux Foundation |
| **Eclipse Leshan** | [eclipse-leshan/leshan](https://github.com/eclipse-leshan/leshan) | 695 | ✅ **BSD-3-Clause** | LwM2M: gestión de dispositivo estandarizada |

🟢 **Zephyr y ESP-IDF miden los DOS exactamente 11.358 B**, un byte sobre el control canónico
(11.357 B) ⇒ **misma variante canónica de Apache-2.0 en dos proyectos independientes.** Medido.

### ⛔ La trampa mayor del pase: **la plataforma IoT más estrellada del censo NO es open source**

| Plataforma | Repo | ★ | Lo que parece | Lo que es realmente |
|---|---|---|---|---|
| **ThingsBoard** | [thingsboard/thingsboard](https://github.com/thingsboard/thingsboard) | **22.776** | La plataforma IoT de referencia; la API dice `NOASSERTION` | 🔴🔴 **BUSL (Business Source License).** `LICENSE` = **6.844 B · `9baf8f3e02ba`**, empieza *«License text copyright (c) 2020 MariaDB Corporation Ab»*. **NO ES OPEN SOURCE** |
| **Yocto / poky** | [yoctoproject/poky](https://github.com/yoctoproject/poky) | 484 | Repo vivo, `push: 2026-12-03`, 249.802 KB | 🔴🔴 **Rama principal VACIADA**; el `README` remite a clones separados. **Ese push es el commit de defunción** (**modo #74**) |

📌 **Las dos trampas comparten mecanismo y es el mismo que esta KB persigue desde el pase 10: el
campo `license` de la API y el `pushed_at` son METADATOS, no hechos.** Con 22.776★ y 484★ y
`NOASSERTION`/`false` respectivamente, **ninguna sonda automática las habría separado de una
plataforma sana.** Hubo que leer los bytes y el `README`.

⛔ **NO MEDIDO en este tier:** Memfault, Balena, Particle y Azure/AWS IoT **no son de código
abierto en la parte que importa**, y **no medí** Home Assistant ni EdgeX Foundry (`G36-12`).

## Plataformas de la identidad del componente: el **formato NO lo fija la ley en ninguna de las cuatro regiones — lo fija una agencia nacional o un consorcio privado** (2026-12-12, pase 37)

🎯 **El hecho que define el plano, y es el que vende:** **ningún régimen de las cuatro regiones
obliga a un formato de identificador en el texto normativo.** El CRA deja el SBOM en el Anexo I
Parte II **sin nombrar formato** y la Comisión **no ha dictado el acto de ejecución** que podría
fijarlo (situación a finales de octubre de 2026, fuente secundaria). ⇒ **Quien fija el formato de
hecho es (a) una agencia nacional, (b) un consorcio privado, o (c) el cliente de aguas arriba en su
contrato.** **Eso convierte la elección de formato en una decisión de ARQUITECTURA, no de
cumplimiento** — y es exactamente donde un estudio cobra.

### Las plataformas reales que se pueden customizar con IA encima

| Plataforma | Repo | Licencia | ★ | Papel de sistema personalizable |
|---|---|---|---|---|
| **Dependency-Track** | `github.com/DependencyTrack/dependency-track` | **Apache-2.0** | 4.612 | 🥇 **El «Odoo» de este plano.** Servidor de inventario continuo de componentes, con API, política y notificación. Se customiza: políticas propias + la capa agéntica que NO trae |
| **OSV.dev** | `github.com/google/osv.dev` | **Apache-2.0** | 3.140 | La base de avisos **indexada por purl**. Desplegable propia; es la pieza que hace que el emparejado sea una igualdad de cadenas |
| **ORT** (OSS Review Toolkit) | `github.com/oss-review-toolkit/ort` | **Apache-2.0** | 2.129 | Cumplimiento de licencia + generación de SBOM en pipeline. El que conecta este plano con el de licencias |
| **VulnerableCode** | `github.com/aboutcode-org/vulnerablecode` | **Apache-2.0** | 723 | Agregador de avisos por purl, autoalojable |
| **OpenSCA** | `github.com/XmirrorSecurity/OpenSCA-cli` | **Apache-2.0** | 1.136 | SCA de origen chino; **el único top-1 del término `SWID`** |
| **SBOMHub** | `github.com/youichi-uda/sbomhub` | 🔴 **AGPL-3.0** | 12 | Panel con **NVD + JVN** y guía **METI**: la única plataforma con un régimen nacional dentro |

⚠️ **La trampa de licencia de este tier, dicha antes de que alguien la pise:** `sbomhub` es
**AGPL-3.0**. Un panel AGPL servido por red **obliga a entregar la fuente del servicio completo**.
Para un entregable cerrado de cliente, **es la pieza que NO se puede usar tal cual** — y es la única
que trae el régimen japonés hecho. **Hay que reimplementar la correlación JVN sobre
Dependency-Track (Apache-2.0), no forkear `sbomhub`.**

⚠️ **Y la segunda trampa, que es de DATOS y no de código:** **`aboutcode-org/purldb` es
`Apache-2.0 AND CC-BY-SA-4.0`.** El código es Apache; **lo que la consulta DEVUELVE es
share-alike**. ⇒ **Consumir en runtime: sí. Embeber el volcado en un entregable propietario: no.**
📌 **Tercer plano consecutivo de la flota con esta forma exacta** (`retail` → GS1,
`travel` → WASG, aquí → purldb): **el dato es más restrictivo que el código que lo sirve, y el
filtro «MIT/Apache/BSD» no lo ve porque mira el repo, no el campo de datos.**

🔵 **Lo que hay que escribir, y es poco:** las seis plataformas resuelven **inventariar** y
**escanear**. Ninguna resuelve **reconciliar identidad entre un SBOM y un aviso cuando el
componente no trae purl** — que es el caso mayoritario fuera de los gestores de paquetes.
Motor mínimo ejecutable en `compose/pase37_purl_identity.py`; receta de despliegue en
`Receta 77`.

## Plataformas del mandato de factura electrónica: **la factura la emite el ERP, y el ERP del plano es COPYLEFT — con UNA excepción permisiva de 12.431★ que esta KB no tenía** (2026-12-12, pase 38)

> El deber no se cumple en una herramienta de IA: se cumple **dentro del sistema que ya emite las
> facturas**. Así que el tier vertical de este plano es el **ERP / contabilidad**, y la pregunta
> que decide el encargo es la de siempre en esta KB: **¿puede un estudio revender lo que
> despliega?** Todas las licencias de abajo están **leídas del fichero**, con `default_branch`
> pedido antes (y aquí importó: el de `odoo/odoo` es **`20.0`**, el de `erpnext` y `dolibarr` es
> **`develop`**, el de `invoiceninja` es **`v5-stable`**).

### Las plataformas reales que se pueden customizar con IA encima

| Plataforma | Repo | Licencia **leída del fichero** | ★ | Qué aporta al plano | Puerta |
|---|---|---|---|---|---|
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | ⚠️ **LGPL-3.0** (43.529 B) — 🔴 **la API dice `NOASSERTION`** | **56.453** | El ERP abierto de referencia; trae módulos de localización fiscal por país, que es exactamente la capa del mandato | ⚠️ **CONDICIONAL** |
| **ERPNext** | [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | **42.102** | ERP completo; con `india-compliance` encima cubre el IRP de India | 🔴 DENEGAR (cerrado) |
| **AureusERP** | [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp) | 🥇 **MIT** (1.077 B → grant `fe2a9817987f`) | **12.431** | ERP sobre Laravel/Filament. **La única plataforma grande del tier que un estudio puede revender cerrada** | 🟢 **PERMITIR** |
| **Dolibarr** | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | **GPL-3.0** | 7.960 | ERP/CRM muy implantado en pymes europeas, con módulos de factura electrónica | 🔴 DENEGAR (cerrado) |
| **india-compliance** | [resilient-tech/india-compliance](https://github.com/resilient-tech/india-compliance) | **GPL-3.0** | 294 | GST, e-invoice y e-way bill sobre ERPNext: **la pata APAC del tier, y existe** | 🔴 DENEGAR (cerrado) |

### ⛔ La trampa mayor del tier: **la 3.ª plataforma por estrellas NO es open source, y su fichero no lo dice en el nombre**

[invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja), **10.682★**, sería la
tercera de la tabla. Su `LICENSE` son **3.891 B** y empiezan con **`Elastic License 2.0 (ELv2)`**.
La API de GitHub dice **`NOASSERTION`**.

🔴 **ELv2 es FUENTE DISPONIBLE, no open source: prohíbe ofrecer el software como servicio
gestionado.** Es decir: **prohíbe exactamente el modelo de negocio de un estudio que lo despliegue
para un cliente y lo opere.** ⇒ 📌 **Añadida al clasificador como familia propia
(`fuente-disponible`, junto a BUSL-1.1 y SSPL-1.0) con puerta `DENEGAR`, porque la trampa no es que
sea restrictiva: es que un auditor que busque «¿tiene licencia?» encuentra 3.891 B de licencia y
responde «sí».**

### 🥇 El hallazgo del tier: **por primera vez en este plano, la plataforma permisiva existe y es grande**

La ley de esta KB, repetida desde el pase 17, es «**la plataforma que un estudio desplegaría es la
que no puede revender**». Aquí **se cumple para cuatro de las cinco y se rompe para una, y la que la
rompe tiene 12.431★**: `aureuserp` es **MIT puro** — mismo grant que las cinco bibliotecas MIT del
plano, `1.020 B / fe2a9817987f`, desde un sexto tamaño crudo (1.077 B).

⇒ **Consecuencia de arquitectura, no de opinión:** un encargo multi-región que quiera entregar
producto cerrado tiene **una** zona de aterrizaje permisiva en el tier de plataforma
(`aureuserp`) y **cuatro** que obligan a entregar el derivado bajo copyleft o a operar en modo
servicio con el cliente como titular del despliegue. **Y la capa de formato encima es permisiva en
los dos casos** (`gobl` Apache-2.0, `josemmo/einvoicing` MIT), así que **la decisión de licencia se
toma ENTERA en el tier de plataforma**: es la primera elección del proyecto, no la última.

⚠️ **No resuelto y declarado: `tryton/tryton` (250★) da `NONE` en la API y no encontré fichero de
licencia en diez rutas probadas de su rama `main`. No afirmo que no tenga licencia** — el caso de
`travel` p53 (`osrd`, que la tenía en `REUSE.toml`) y el de este pase (`README.adoc` en vez de
`README.md`) enseñan que la ausencia en las rutas probadas no es ausencia en el repo. **Queda como
hueco `G38-6`, y lo barato que es cerrarlo es la razón de que lo deje escrito.**

## Pase 39 (2026-12-13) — verticales del plano de la **función de seguridad definida por software**

**La forma del vertical, medida:** la plataforma que **ejecuta** la función de seguridad es abierta,
madura y **copyleft**; la que **acredita** que cumple la ley tiene seis semanas de vida y techo de
9★. Un encargo de este plano se compone **poniendo la capa de acreditación encima de una plataforma
de ejecución que ya existe**, no construyendo la ejecución.

### 🏭 Plataformas de EJECUCIÓN (automatización) — reales, maduras, personalizables

| Plataforma | Repo | Licencia | ★ | Qué aporta al plano |
|---|---|---|---|---|
| **OpenPLC v3** | [thiagoralves/OpenPLC_v3](https://github.com/thiagoralves/OpenPLC_v3) | **GPL-3.0** | **1.588** | Runtime PLC **IEC 61131-3** completo. La base sobre la que instrumentar la lógica de seguridad. 🔴 **Copyleft fuerte: condiciona el modelo de entrega desde el día uno** |
| **Beremiz** | [beremiz/beremiz](https://github.com/beremiz/beremiz) | **GPL-3.0** | 475 | IDE IEC 61131-3 con generación de código C. **La vía para AUDITAR el código generado**, que es lo que un organismo notificado va a pedir |
| **Eclipse 4diac** | [eclipse-4diac/4diac-ide](https://github.com/eclipse-4diac/4diac-ide) | **EPL-2.0** | 89 | **IEC 61499** (control distribuido por eventos). La norma que se usa cuando la función de seguridad está repartida entre nodos |
| **open62541** | [open62541/open62541](https://github.com/open62541/open62541) | **MPL-2.0** | 3.305 | Pila **OPC UA** en C99. 🥇 **MPL-2.0 es copyleft DE FICHERO: se puede enlazar en un producto cerrado si no se modifican sus ficheros.** La opción permisiva realista de la capa de transporte |
| **EtherNet/IP + CIP Safety** | [CristianMori/EthernetIpSharp](https://github.com/CristianMori/EthernetIpSharp) | **Apache-2.0** | 20 | **La única familia PERMISIVA de bus seguro del plano**, en .NET, Python, Rust y C++ |
| **GRFICSv3** | [Fortiphyd/GRFICSv3](https://github.com/Fortiphyd/GRFICSv3) | **GPL-3.0** | 321 | Laboratorio OT con proceso 3D. **El entorno donde se DEMUESTRA que la función de seguridad actúa**, sin planta real |

### 🏭 Plataformas de GESTIÓN (ERP / MES) — donde vive el expediente y la trazabilidad

| Plataforma | Repo | Licencia | ★ | Reserva que hay que decir al cliente |
|---|---|---|---|---|
| **Odoo** (Community) | [odoo/odoo](https://github.com/odoo/odoo) | 🔴 API dice **`NOASSERTION`**; es **LGPL-3.0** | **56.460** | **Octavo caso de la flota en que `NOASSERTION` ≠ «sin licencia».** ⚠️ **Y la trampa comercial: el módulo *Shop Floor* es de la edición ENTERPRISE, no de Community** |
| **ERPNext** | [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | **42.119** | MRP y BOM más maduros para manufactura discreta. **Copyleft** |
| **Aureus ERP** | [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp) | **MIT** | **12.434** | 🥇 **La opción PERMISIVA de más tracción del tier ERP.** Si el encargo exige embarcar cerrado, es el punto de partida |
| **Apache OFBiz** | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.182 | ERP/CRM/SCM/MRP permisivo y de fundación. **Viejo y verboso, pero sin sorpresas de licencia** |
| **Dolibarr** | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | **GPL-3.0** | 7.963 | ERP/CRM ligero. Útil para el PYME industrial europeo, que es exactamente quien tiene el problema de 2027 |

### 🧩 La composición que vende el plano

**Capa de ejecución** (`OpenPLC` o `Beremiz`, + `open62541` para transporte) **→ capa de evidencia**
(`worldflux/safety-gate-action` en CI sobre trazas `.mcap`) **→ capa de cálculo**
(`tsadi/iso13849-pl-calc` para `PL`/`MTTFd`, envuelto con `samy-cr/sistema-mcp` si el cliente ya
usa SISTEMA) **→ capa de expediente** (`mariuswin/open-safety` con reglas Clingo + los *checklists*
del Anexo IV) **→ ERP** (`aureuserp` si hay que cerrar el producto, `erpnext` si no).

🔴 **La decisión que hay que tomar el primer día: si el entregable se embarca CERRADO, la capa de
ejecución abierta NO está disponible** — 6 de las 7 cabezas son GPL. Las salidas son **(1)**
`EthernetIp*` (Apache-2.0) y `open62541` (MPL-2.0, copyleft de fichero), **(2)** mantener el GPL en
un proceso separado con frontera de proceso, o **(3)** vender servicio y expediente en vez de
binario. **Las tres son defendibles; elegir tarde no lo es.**

## Pase 40 (2026-12-14) — verticales del plano de la **seguridad del origen de ruta**

**El patrón «Odoo» de este plano tiene nombre y es `NetBox`**: un sistema de registro maduro,
Apache-2.0, con API y plugins, que ya es la fuente de verdad de la red — **y encima del cual la capa
de IA se pone sin pedir permiso a nadie**. **6/6 URL verificadas vivas con `git ls-remote`.**

### 🏭 Plataformas de FUENTE DE VERDAD — reales, maduras, personalizables

| Plataforma | Repo | Licencia | ★ | Nacida | Último empuje | Por qué es la base |
|---|---|---|---|---|---|---|
| **NetBox** | [`netbox-community/netbox`](https://github.com/netbox-community/netbox) | **Apache-2.0** | **22.096** | 2016-02-29 | **2026-12-14** | 🥇 El Odoo de la red: IPAM + DCIM + API + plugins. **Dos órdenes de magnitud por encima de todo el plano RPKI junto** |
| **Nautobot** | [`nautobot/nautobot`](https://github.com/nautobot/nautobot) | **Apache-2.0** | 1.660 | 2021-02-19 | **2026-12-14** | Bifurcación de NetBox orientada a automatización: *Jobs*, GraphQL, Golden Config |
| **Peering Manager** | [`peering-manager/peering-manager`](https://github.com/peering-manager/peering-manager) | **Apache-2.0** | 581 | 2017-08-15 | 2026-12-13 | Fuente de verdad **de las sesiones BGP**: es el sitio exacto donde se decide a quién se filtra |
| **IXP Manager** | [`inex/IXP-Manager`](https://github.com/inex/IXP-Manager) | 🟠 **GPL-2.0** | 437 | 2011-05-24 | **2026-12-14** | Gobierna el *peering* de **más de 250 puntos neutros**. Genera la configuración del servidor de rutas, que es donde muerde NIS2 |
| **ARouteServer** | [`pierky/arouteserver`](https://github.com/pierky/arouteserver) | 🟠 **GPL-3.0** | 319 | 2017-01-30 | **2026-12-14** | Construye **y prueba** configuraciones de servidor de rutas con filtros RPKI/IRR |
| **MANRS IXP validation tool** | [`manrs-tools/manrs-ixp-validation-tool`](https://github.com/manrs-tools/manrs-ixp-validation-tool) | 🔴 **SIN LICENCIA** | 6 | 2020-09-24 | 2026-08-10 | Valida que el filtrado de un IXP cumple MANRS. **La herramienta que acredita el marco que el regulador europeo no nombra — y no se puede embarcar** |

### 🧩 La composición que vende el plano

**El hueco no está en validar: está en EXPLICAR.** Un validador dice `INVALID` y un router filtra.
**Nadie en esta lista dice *por qué* ni *qué pasa si lo arreglas*.** La pila completa, toda con
licencia leída:

1. **Fuente de verdad** → `NetBox` (Apache-2.0) o `Peering Manager` (Apache-2.0) — el inventario de
   prefijos, AS y sesiones que ya existe en el cliente.
2. **Validación** → `routinator` (BSD-3) o `FORT-validator` (MIT) — **ambas embarcables en producto
   cerrado**, y FORT es la única de un registro.
3. **Vigilancia** → `BGPalerter` (BSD-3) — detecta el secuestro en tiempo real.
4. **Capa agéntica** → `bird-mcp` (MIT) contra el demonio, `peerglass` (MIT) contra los 5 RIR.
5. **Lo que hay que escribir, porque no existe** → el agente que, ante un `INVALID`, **cruce el
   inventario de NetBox con el ROA que falta y redacte el cambio** — con revisión humana, porque un
   filtro mal puesto es un corte de servicio.

⚠️ **Dos avisos de embarque, medidos:** (1) **la capa que APLICA el filtro es GPL** (`frr`, `bird`,
`IXP Manager`, `ARouteServer`) mientras **la que DECIDE es permisiva** — la frontera de licencia cae
justo en medio de la arquitectura, y conviene dibujarla en la propuesta; (2) **`FORT` valida ASPA
desde la 1.7.0 (julio de 2026) pero su versión de RTR por defecto es 0**, así que **el router no
recibe los datos ASPA si nadie cambia esa opción** — es el tipo de ajuste que un cliente da por hecho
y no está hecho.


## Pase 41 (2026-12-14) — **las plataformas reales sobre las que se monta observabilidad agéntica, y dónde está la frontera de licencia**

Plataformas que un cliente **ya tiene desplegadas o puede desplegar**, y sobre las que Globant
pone la capa agéntica encima. Las tres primeras son del plano medido este pase; la cuarta es el
control de licencia que decide si entra en un producto cerrado.

| Plataforma | Repo | Licencia (leída por bytes) | ¿Personalizable con IA encima? |
|---|---|---|---|
| **Langfuse** | `github.com/langfuse/langfuse` | 🔴 **MIXTA, 1.645 B / `22c28d0d0bb1`** — MIT **fuera** de `ee/`, `web/src/ee/`, `worker/src/ee/`, `packages/shared/src/server/ee/`; esos directorios bajo `ee/LICENSE` | Sí, es la plataforma de observabilidad de LLM más adoptada del censo (**38.603★**) — **pero ver la advertencia de abajo** |
| **OpenLLMetry** | `github.com/traceloop/openllmetry` | Apache-2.0, 11.356 B / `43070e2d4e53` | Sí, sin reservas. Instrumentación pura, embarcable |
| **OpenInference** | `github.com/Arize-ai/openinference` | Apache-2.0, 11.356 B / `43070e2d4e53` | Sí, sin reservas. **Y es el único de los tres grandes que ya sigue la dirección nueva** |
| **agentgateway** | `github.com/agentgateway/agentgateway` | Apache-2.0, 11.309 B / `e404eaa16805` | Sí. Pasarela: observa **sin** instrumentar el agente |
| **loongsuite (Alibaba)** | `github.com/alibaba/loongsuite-go` · `.../loongsuite-python` | Apache-2.0 | Sí. **La pila de observabilidad agéntica de APAC**, Go y Python |

**Son 5 filas y las 5 son reales.**

### 🔴🔴 La advertencia que vale una due diligence: **«¿Langfuse es MIT?» NO TIENE RESPUESTA ÚNICA**

Esto es lo más vendible de este pase para un comité de arquitectura, y está medido por bytes:

1. La API de GitHub clasifica `langfuse/langfuse` como **`NOASSERTION`**: **no sabe decir qué
   licencia es.**
2. El fichero, abierto, empieza por **`Copyright (c) 2023-2026 ClickHouse, Inc.`** — no por el
   nombre del proyecto.
3. El texto dice **«Portions of this software are licensed as follows»** y reparte la concesión
   **POR DIRECTORIO**: MIT fuera de `ee/`, y `ee/LICENSE` dentro.

🥇 **Mecanismo general, que es lo que de verdad se lleva el cliente: la licencia no se decide por
proyecto ni por repositorio, sino POR DIRECTORIO — y ninguna API lo dice.** El pase 40 de esta KB
ya había publicado «la licencia **por repo**, no por proyecto»; este pase lo baja un nivel más:
**por ruta dentro del repo.**

🔴 **Y el defecto que esto encontró en nuestro propio instrumento heredado.** La clasificación por
**precedencia de cláusula** que `travel` nos legó en su pasada 73 (clasificar por la concesión,
«Permission is hereby granted», y nunca por el título) responde **«MIT»** sobre este fichero —
y **para quien importe `ee/` esa respuesta es FALSA**.
🔧 **Arreglado como CÓDIGO, no como nota:** `alcance_licencia()` en
`compose/pase41_alcance_licencia_gate.py` devuelve **(familia, ALCANCE)** y marca
`importable_sin_leer=False` en cuanto el texto reparte la concesión por rutas.
**Veredicto de la puerta sobre las 11 licencias del corpus: 8 `TOTAL`, 1 `PARCIAL` (Langfuse),
2 sin familia de software reconocible (Dify y AutoGen).**

### Lo que esto cambia en una propuesta

- **Para embarcar en producto cerrado:** `openllmetry`, `openinference`, `agentgateway`,
  `weaver`, `loongsuite` — Apache-2.0 de alcance total, con hash publicado.
- **Para desplegar como servicio del cliente:** Langfuse, **leyendo `ee/LICENSE` antes**, y
  dejando por escrito en la propuesta **qué directorios se tocan**.
- 🔴 **Para no embarcar sin abogado:** `microsoft/autogen` (**CC-BY-4.0**, licencia de contenido
  sobre código, **sin concesión de patentes**) y `langgenius/dify` (**Apache-2.0 modificada con
  condiciones añadidas**). Ambos con decenas de miles de estrellas, ambos citados a diario como
  «open source» sin matiz.

## Pase 42 (2026-12-15) — **las plataformas reales del correo autenticado: el sustrato pesa 54.000★ y es COPYLEFT casi entero, con UNA excepción MIT de 17.037★**

**Verticales reales, al estilo Odoo/OpenMRS/Moodle: sistemas que un cliente ya opera y sobre los
que un estudio monta la capa de IA. Todas verificadas por `ls-remote`.**

| Plataforma | Repo | ★ | Licencia | Alcance | ¿Se puede cerrar encima? |
|---|---|---|---|---|---|
| **mailcow** | [`mailcow/mailcow-dockerized`](https://github.com/mailcow/mailcow-dockerized) | 13.934 | GPL-3.0 | Suite completa (SOGo: webmail, calendario, contactos) | 🔴 **No sin abrir** |
| **Stalwart** | [`stalwartlabs/stalwart`](https://github.com/stalwartlabs/stalwart) | 16.926 | **AGPL-3.0 + Apache-2.0 + `LicenseRef-SEL`** | Servidor todo-en-uno; **parte de la función es de pago** | 🔴 **No: alcance recortado** |
| **Postal** | [`postalserver/postal`](https://github.com/postalserver/postal) | 17.037 | **MIT** | **Sólo envío** (alternativa a Mailgun/SendGrid): sin buzones ni webmail | ✅ **Sí** |
| **Mailu** | [`Mailu/Mailu`](https://github.com/Mailu/Mailu) | 7.661 | **MIT** (1.273 B / `ffa133ab3d38`, canal `git`) | Servidor como imágenes Docker, con Roundcube/SnappyMail | ✅ **Sí** |
| **maddy** | [`foxcpp/maddy`](https://github.com/foxcpp/maddy) | 6.149 | GPL-3.0 | Servidor componible en un solo binario | 🔴 **No sin abrir** |
| **Internet.nl** | [`internetstandards/Internet.nl`](https://github.com/internetstandards/Internet.nl) | 249 | Apache-2.0 + CC-BY-4.0 | Banco de pruebas de conformidad **operado por el Estado (NL)** | ✅ **Sí (código)** |

🥇 **LA FRONTERA DE LICENCIA DEL PLANO, dibujada por bytes y no por opinión: los dos sustratos
MÁS grandes se reparten los dos lados.** `postalserver/postal` (17.037★) es **MIT** y
`stalwartlabs/stalwart` (16.926★) es **AGPL + una referencia propietaria SPDX** — **111 estrellas
de diferencia y dos mundos jurídicos distintos.** 🔧 **La consecuencia comercial es directa: para
un producto cerrado de cliente, el sustrato por defecto de este plano es `postal`, no el más
estrellado por relevancia.**

🔴 **`stalwart` merece la advertencia completa, porque es el caso que la obligación 19 del pase 41
predijo:** su directorio `LICENSES/` contiene **tres** ficheros —`AGPL-3.0-only.txt`,
`Apache-2.0.txt` y **`LicenseRef-SEL.txt`** (Stalwart Enterprise License)—. **Una concesión libre
que convive con una propietaria referenciada por SPDX no es una licencia: es un MAPA de
licencias, y hay que leer QUÉ DIRECTORIO cubre cada una antes de embarcar.** La API de GitHub
devuelve `NONE` para este repositorio.

🔧 **La receta de vertical que de verdad se vende**, y es la única que no exige tocar el servidor:
el cliente **no cambia de MTA**. Se le deja mailcow/Stalwart/Exchange donde está y se monta al
lado el lazo **RUA → `parsedmarc` → almacén → agente que redacta el cambio de política**. ✅
**Nada de eso toca código GPL, así que la frontera de licencia deja de importar.** Desarrollada
como receta 95 en `compose/patterns.md`.

## Pase 43 (2026-12-15) — **las plataformas reales del autenticador registrado: 12 sistemas, 148.000★ de sustrato, y la pregunta «¿puedo cerrarlo?» se parte en tres respuestas distintas**

**Esto es el «Odoo» de este plano: sistemas completos que se despliegan y se personalizan, no
bibliotecas.** Todas las URLs verificadas por `git ls-remote`; licencia y fechas por la **API**,
canal declarado como tal.

| Plataforma | Repo | Licencia | ★ | Último push | ¿Entregable cerrado? |
|---|---|---|---|---|---|
| Keycloak | `github.com/keycloak/keycloak` | **Apache-2.0** | 38.368 | **2026-12-15** | ✅ **Sí** — el defecto de facto para SSO de plantilla; proyecto CNCF |
| Authelia | `github.com/authelia/authelia` | **Apache-2.0** | 29.933 | 2026-12-13 | ✅ **Sí** — portal de autenticación para *reverse proxy* |
| ZITADEL | `github.com/zitadel/zitadel` | AGPL-3.0 | 15.819 | 2026-12-14 | 🔴 **No sin licencia comercial** |
| Logto | `github.com/logto-io/logto` | MPL-2.0 | 15.061 | **2026-12-15** | 🟡 **Por fichero** — publique lo que modifique, no el producto |
| Casdoor | `github.com/casdoor/casdoor` | **Apache-2.0** | 15.094 | 2026-12-14 | ✅ **Sí** |
| Pocket ID | `github.com/pocket-id/pocket-id` | **BSD-2-Clause** | 10.946 | 2026-12-14 | ✅ **Sí** — IdP centrado en *passkeys*, el más permisivo del grupo |
| Hanko | `github.com/teamhanko/hanko` | AGPL-3.0 | 9.096 | 2026-12-14 | 🔴 **No sin licencia comercial** |
| OpenBao | `github.com/openbao/openbao` | MPL-2.0 | 9.622 | 2026-12-11 | 🟡 **Por fichero** — gestión de secretos del lado servidor |
| Kanidm | `github.com/kanidm/kanidm` | MPL-2.0 | 5.670 | 2026-12-12 | 🟡 **Por fichero** — IDM en Rust, con su propia `webauthn-rs` |
| Ory Kratos | `github.com/ory/kratos` | **Apache-2.0** | 14.046 | 2026-07-29 | ✅ **Sí** — ⚠️ 139 días sin push |
| privacyIDEA | `github.com/privacyidea/privacyidea` | AGPL-3.0 | 1.809 | 2026-12-14 | 🔴 **No sin licencia comercial** |
| Rauthy | `github.com/sebadob/rauthy` | **Apache-2.0** | 1.532 | 2026-12-11 | ✅ **Sí** |

### Lo que esto cambia en una propuesta

🥇 **El sustrato pesa ~148.000★ y está PARTIDO casi por la mitad en términos de licencia**, y la
partición no se correlaciona con la calidad: **Apache-2.0** (Keycloak, Authelia, Casdoor, Kratos,
Rauthy) ≈ **99.000★** contra **copyleft** (AGPL en ZITADEL, Hanko, privacyIDEA; MPL en Logto,
OpenBao, Kanidm) ≈ **49.000★**. ⇒ **La decisión «qué base elijo» es, en este plano, una decisión
JURÍDICA antes que técnica, y se puede justificar por escrito con esta tabla.**

🥇 **Y hay una respuesta nueva que dar al cliente que quiere *passkeys* y producto cerrado:**
`pocket-id/pocket-id` (**BSD-2-Clause, 10.946★**) es un IdP construido **alrededor** de *passkeys* y
es la licencia más permisiva del grupo. **Antes de este pase la recomendación obvia era Keycloak por
inercia; medido, hay una opción más pequeña, más permisiva y más centrada en el plano.**

### 🔴🔴 La advertencia que vale una *due diligence*: **en este plano la etiqueta de licencia de un directorio de terceros NO es dato**

Un directorio consultado este pase **lista Keycloak como ISC**, lo que **contradice su Apache-2.0**;
y otro lista como MIT un IAM que no lo es. ⇒ **Combinado con lo medido en `intel/trends.md` §284 y
§288 — la API de GitHub afirmando `BSD-3-Clause` sobre un árbol SIN fichero de licencia, y
`NOASSERTION` sobre un fichero cuya primera línea es un SPDX — la conclusión operativa es dura y
simple: en este plano, la única fuente de licencia admisible es el FICHERO, leído por bytes.**
**Ningún directorio, ninguna API, ninguna insignia.**

## Pase 44 (2026-12-15) — **las plataformas reales del plano OSCAL: 10.000★ de sustrato, y la pregunta «¿puedo cerrarlo para un cliente?» tiene UNA sola respuesta limpia**

El sustrato del plano no es OSCAL: es la **plataforma GRC** que consume OSCAL. Aquí están las reales,
las que un estudio puede desplegar y personalizar, con la frontera de licencia dibujada por bytes.

| Plataforma | Repo | Licencia (por bytes) | ★ | Commits | Vivo (rama por defecto) | ¿Se puede entregar cerrado a un cliente? |
|---|---|---|---|---|---|---|
| **CISO Assistant** | [intuitem/ciso-assistant-community](https://github.com/intuitem/ciso-assistant-community) | **AGPL-3.0** (34.523 B) | 4.763★ | 8.383 | 2026-12-14 | 🔴 **No sin liberar el servicio.** La AGPL alcanza al uso en red. |
| **Comp AI** | [trycompai/comp](https://github.com/trycompai/comp) | **AGPL-3.0** (34.564 B) | 2.220★ | 8.306 | 2026-12-14 | 🔴 **No.** Mismo motivo. |
| **Probo** | [getprobo/probo](https://github.com/getprobo/probo) | 🥇 **MIT** (1.085 B) | 1.590★ | 8.467 | 2026-12-14 | ✅ **SÍ. Es la única plataforma GRC grande y permisiva del plano.** |
| **Openlane** | [theopenlane/core](https://github.com/theopenlane/core) | **Apache-2.0** (11.346 B) | 346★ | 2.699 | 2026-12-14 | ✅ **Sí**, con aviso de patentes y `NOTICE`. |
| **Compliance Trestle** | [oscal-compass/compliance-trestle](https://github.com/oscal-compass/compliance-trestle) | **Apache-2.0** (11.358 B) | 298★ | 1.683 | 2026-12-14 | ✅ **Sí.** Es el motor de autoría, no una interfaz. |
| **OSCAL Hub** | [RegScale/oscal-hub](https://github.com/RegScale/oscal-hub) | **MIT** (1.067 B) | 16★ | 956 | 2026-12-13 | ✅ **Sí.** Interfaz visual lista para marca blanca. |
| **Editor OSCAL (React)** | [EasyDynamics/oscal-react-library](https://github.com/EasyDynamics/oscal-react-library) | **MIT** (1.065 B) | 65★ | 1.821 | 2026-03-05 | ✅ **Sí**, pero ⚠️ **sin commits en rama por defecto desde marzo de 2026**. |
| **OSCAL-GUI** | [brian-ruf/OSCAL-GUI](https://github.com/brian-ruf/OSCAL-GUI) | 🔴 **GPL-3.0** (35.149 B) | 52★ | 52 | 2026-03-27 | 🔴 **No cerrado.** Herramienta conjunta NIST/FedRAMP. 🥇 **50 de sus 52 commits vienen de `gsa.gov`: vive en un espacio PERSONAL y lo escribe el Estado.** |
| **Compliance Framework** | [compliance-framework/api](https://github.com/compliance-framework/api) | **AGPL-3.0** (34.515 B) | 12★ | 955 | 2026-12-13 | 🔴 **No.** |
| **gigachad-grc** | [grcengineering/gigachad-grc](https://github.com/grcengineering/gigachad-grc) | 🔴 **Elastic-2.0** (4.913 B) | 175★ | 700 | 2026-12-11 | 🔴🔴 **Prohibido como servicio gestionado. NO IMPORTAR.** |

### 🥇🥇 La frase de venta, con el byte detrás

**«De las diez plataformas reales de este mercado, nueve se pueden desplegar y SÓLO CUATRO se pueden
entregar cerradas. La más estrellada con diferencia —4.763★— es AGPL, y su licencia no la ve ninguna
API porque el fichero se llama `LICENSE-AGPL.txt`. La única grande y permisiva es Probo, MIT de
1.085 bytes.»** **Denominador: 10 plataformas medidas por `git`, unidad = repositorios.**

### Sobre qué sistema se monta el catálogo de controles, por región

- **Norteamérica** — `usnistgov/oscal-content` **ya trae NIST SP 800-53 serializado** (444 commits).
  No se teclea un catálogo: se importa. 🔴 **Pero el organismo que lo EXIGE, FedRAMP, publica
  `FedRAMP/rules` y `FedRAMP/schemas` (88 commits cada uno, vivos) SIN NINGÚN FICHERO DE LICENCIA.**
- **EMEA** — 🥇 **`BSI-Bund/Stand-der-Technik-Bibliothek` (419★, CC-BY-SA-4.0, 20.137 B) contiene
  `documentation/OSCAL.md` y un esquema OSCAL propio** (`oscal_satzschablone_schema.json`). **Es el
  artefacto OSCAL de una autoridad nacional más estrellado del plano después de NIST — y el censo de
  nombre lo declara inexistente.** Encima, `bsi-community/Stand-der-Technik-Viewer` (80 commits, vivo
  2026-12-11) es el visor de esa biblioteca, y **no lo firma el BSI**.
- **APAC** — `AustralianCyberSecurityCentre/ism-oscal` (74★, 30 commits) publica el ISM australiano
  en OSCAL. 🔴 **SIN FICHERO DE LICENCIA en el repositorio.**
- **LATAM** — **0 de 9 consultas del plano** (unidad: repositorios, canal `search/repositories`).
  **No hay sustrato regional que personalizar; se monta sobre el catálogo de otra región.** El
  control intrarregional descarta que sea falta de capacidad: `lgpd compliance` = **280 repositorios**.

➡️ Las recetas concretas para montar esto están en `compose/patterns.md` como **recetas 100, 101 y 102**.

## Pase 45 (2026-12-15) — **las plataformas reales del plano OCSF: el sustrato es permisivo y abundante, pero la trampa de entrega NO está en una licencia rara: está en un ESPACIO DE NOMBRES que parece abierto y no lo es**

**Qué se puede montar de verdad sobre OCSF, con la licencia leída por bytes:**

| Plataforma | Repo | Licencia (bytes) | ¿Se puede cerrar para un cliente? | Papel en la vertical |
|---|---|---|---|---|
| Lago de tabla | `github.com/apache/iceberg` | Apache-2.0, 16.738 B | **Sí** | Almacén particionado de eventos OCSF |
| Motor de consulta | `github.com/trinodb/trino` | Apache-2.0, 11.358 B | **Sí** | SQL federado sobre el lago |
| Transporte | `github.com/fluent/fluent-bit` | Apache-2.0, 10.174 B | **Sí** | Recolección en el borde |
| Normalización | `github.com/vectordotdev/vector` | **MPL-2.0**, 15.922 B | **Sí, con deber** | Transformar a OCSF; devolver ficheros modificados |
| Búsqueda/analítica | `github.com/elastic/elasticsearch` | ⚠️ **`LICENSE.txt` = 669 B de PUNTERO**; el texto real está en 3 ficheros (AGPL-3.0+SSPL-1.0+ELv2 = 66.836 B / `d8d2c319e595`) | **Sólo bajo la rama Apache; ELv2 y SSPL NO** | Índice de eventos normalizados |
| Conectores de fuente | `github.com/opencybersecurityalliance/stix-shifter` | OASIS Open Project, 12.786 B | **Sí** | 1.450 commits; traduce consultas a ~30 productos |
| Colector agéntico | `github.com/olegzhr/altprobe` | Apache-2.0, 11.357 B | **Sí** | Colector para entornos con agentes |
| NMS + analítica | `github.com/carverauto/serviceradar` | Apache-2.0, 11.359 B | **Sí** | 24.158 commits, **2 raíces**; el más estrellado del plano |
| Evidencia TI/OT/agentes | `github.com/supermhel/fengarde` | Apache-2.0, 11.357 B | **Sí** | Trata al agente como sujeto auditado |

**Son NUEVE filas reales y están contadas.**

### 🔴🔴 `R45-3`: el espacio de nombres que dice «solutions», está en la cabeza de un estándar abierto, y es PROPIETARIO

**`databricks-industry-solutions/ocsf`** aparece en el puesto **25 de la cabeza de 30** del censo de
nombre de un estándar abierto, es público, y ofrece exactamente lo que un estudio quiere: mapeos
SQL/PySpark para normalizar a OCSF. La API de GitHub dice **`NOASSERTION` / «Other»**.

🔴 **Por bytes, su `LICENSE` (3.432 B / `add559c71eba`) dice:** *«This library (the "Software") may
not be used except in connection with the Licensee's use of the Databricks Platform Services»* y
*«the Software constitutes Databricks Confidential Information»*. **No es software libre: es un
anexo contractual de una plataforma de pago, con obligación de confidencialidad.**

⚠️ **Y su plantilla ni siquiera está rellena: el fichero empieza por el marcador `[Project Name]`
sin sustituir.**

**Lo medí en el espacio entero, con denominador declarado — `search/repositories user:` devuelve
239 repositorios; abrí los 5 primeros por estrellas:**

| Repo | `LICENSE` (bytes / `sha256₁₂`) | Qué es realmente |
|---|---|---|
| `databricks-industry-solutions/ocsf` | 3.432 B / `add559c71eba` | DB license + `[Project Name]` sin rellenar |
| `databricks-industry-solutions/pixels` | 3.411 B / `ae9f3bef3ce2` | «# DB license», atada a la MCSA |
| `databricks-industry-solutions/lakehouse-industry-data-models` | 3.399 B / `dde5a48bcf8c` | DB license |
| `databricks-industry-solutions/security-analysis-tool` | 3.369 B / `4c68688449f5` | DB license |
| `databricks-industry-solutions/many-model-forecasting` | 3.368 B / `8fd77997ca7d` | DB license |
| `databricks-industry-solutions/esg-scoring` | 3.417 B / `0e3dec686799` | DB license, generación antigua |

⇒ 🥇🥇 **6 de 6 abiertos son propietarios de Databricks, con SEIS hashes distintos en un rango de
49 bytes.** Denominador: 6 de 239, **unidad = repositorios**; **no afirmo nada sobre los otros 233**.

🔧 **Y mi propio fallo, cazado antes de publicar (`D45-3`):** conté «atado a plataforma» con un
`grep` de UNA frase (*«may not be used except in connection»*) y me salió **1 de 5**. Al abrir los
ficheros, **5 de 5** son DB license: **la frase cambió entre generaciones de la plantilla**. **Una
licencia no se clasifica con una frase, igual que no se clasifica con un título.**

**Regla de entrega para el estudio, en una línea:** en este plano **el sustrato abierto sobra** —
Iceberg, Trino, Fluent Bit y stix-shifter cubren el lago entero y los cuatro son permisivos. **Lo
que hay que auditar no es si existe alternativa abierta, sino si la pieza más cómoda de copiar
—los mapeos ya escritos— vive en un espacio de nombres cuyo nombre promete apertura.**

### 🔴🔴 `D45-4`, mi cuarto instrumento roto, cazado por este mismo cuadro: **un `LICENSE` puede ser un PUNTERO, y mi barrido leía sólo el primero**

Mi escáner de licencias hacía `ls-tree -r | grep -iE '^(LICEN[CS]E|COPYING)' | head -1`. En
`elastic/elasticsearch` eso devuelve **`LICENSE.txt`, 669 B / `09979a6b0701`**, cuyo texto es
*«Source code in this repository is covered by (i) a triple licence…»*: **no concede nada, apunta.**
Los textos reales son **otros cuatro ficheros** bajo `licenses/`:

| Fichero | Bytes / `sha256₁₂` | Qué es |
|---|---|---|
| `LICENSE.txt` | 669 B / `09979a6b0701` | 🔴 **Puntero, no licencia** |
| `licenses/AGPL-3.0+SSPL-1.0+ELASTIC-LICENSE-2.0.txt` | 66.836 B / `d8d2c319e595` | Triple licencia; **dos de las tres NO son libres** |
| `licenses/APACHE-LICENSE-2.0.txt` | 11.355 B / `4c0d170ba033` | **Octava longitud distinta de Apache-2.0 del pase** |
| `licenses/ELASTIC-LICENSE-2.0.txt` | 3.860 B / `48255018b41f` | ELv2: concede y **no es libre** |

🔧 **Obligación nueva (31): `ls-tree` se lee ENTERO, nunca `head -1`, y si el primer fichero APUNTA
en vez de conceder, se sigue el puntero.** **Efecto medido de mi fallo: cero datos malos
publicados**, porque la celda ya estaba marcada «revisar» y el cuadro obligó a abrirla. **Pero la
causa de que no publicara mal fue la marca de duda, no el instrumento.**

## 🏭 Plataformas reales sobre las que montar atestación — **pase 46 (2026-12-15)**

**Criterio:** sistemas que una cuenta puede desplegar y personalizar, con IA encima, **no
librerías**. Cada uno con su licencia leída por bytes o por API declarada como tal.

| Plataforma | Repo | Licencia | Qué sustituye / dónde encaja | Riesgo declarado |
|---|---|---|---|---|
| Kata Containers | `github.com/kata-containers/kata-containers` | Apache-2.0 | El runtime: contenedores en microVM con aislamiento de hardware | Ninguno de licencia; **operativo alto**, toca el *kernel* del nodo |
| Confidential Containers (operador + CRDs) | `github.com/confidential-containers/operator` | Apache-2.0 | Instala y gobierna todo el plano sobre Kubernetes | Proyecto **sandbox de CNCF**; API aún en movimiento |
| Trustee + Trustee Operator | `github.com/confidential-containers/trustee-operator` | Apache-2.0 | El KBS: entrega secretos **sólo** a cargas cuya evidencia aprueba | Depende de `trustee`; 17★, superficie pequeña |
| Veraison services | `github.com/veraison/services` | Apache-2.0 11.371 B | El verificador multi-formato; **Oracle Cloud lo embarca en su *shape* de VM confidencial** | 54★: **madurez de proyecto, no de producto** |
| Keylime | `github.com/keylime/keylime` | Apache-2.0 | Atestación continua por TPM de una flota entera de nodos | `master`, Python + Rust; **el más veterano (2016) y el más desplegado** |
| Constellation | `github.com/edgelesssys/constellation` | 🔴 `NOASSERTION` | Kubernetes confidencial llave en mano (Alemania) | **Licencia NO resuelta por la API: pedir por escrito antes de proponerla** |
| Gramine | `github.com/gramineproject/gramine` | **LGPL-3.0** | Correr un binario sin modificar dentro de SGX | ⚠️ **Copyleft débil: enlazado dinámico sí; embeber en binario cerrado exige análisis legal** |
| Enarx | `github.com/enarx/enarx` | Apache-2.0 | WebAssembly en TEE **sin atarse a un fabricante** | 1.430★ y vivo, pero el ecosistema de *runtimes* Wasm en TEE es fino |
| Cloud API Adaptor (peer pods) | `github.com/confidential-containers/cloud-api-adaptor` | Apache-2.0 | Levanta la VM confidencial en el *cloud* sin anidar virtualización | La pieza con más dependencia de proveedor del plano |
| ISLET | `github.com/islet-project/islet` | Apache-2.0 | Arm CCA / Realms en Rust, para el borde y el móvil | Arm CCA en silicio es **aún escaso**: evaluar disponibilidad antes de prometer |

🔴 **LO QUE ESTE PLANO NO TIENE, Y HAY QUE DECIRLO EN LA PROPUESTA: NO HAY UN «ODOO DE LA
ATESTACIÓN».** No existe una plataforma vertical lista para configurar: lo que hay es **un
runtime (Kata), un verificador (Veraison), un entregador de secretos (Trustee) y un operador que
los pega**. **La integración es el entregable**, y por eso este plano se vende como servicio de
ingeniería y no como personalización de un producto. ⚠️ **Dicho con su denominador:** de los 20
repositorios que medí con historia completa, **cero** son una plataforma configurable de extremo
a extremo; los 3 que más se le acercan (`constellation`, `contrast`, `marblerun`) **son los tres
`NOASSERTION` del mismo dueño.**

🥇 **La consecuencia comercial, en una línea: en este plano Globant no personaliza un producto
abierto — lo ENSAMBLA, y el ensamblaje es defendible porque cada pieza es Apache-2.0 salvo las
que marco arriba.**

## 🏭 Plataformas reales sobre las que montar RAN abierta y nube de telco — **pase 47 (2026-12-15): aquí la trampa de entrega no es la licencia, es el ESPEJO**

Todas verificadas con `git ls-remote` y con la licencia abierta **por bytes**, no por etiqueta.

| Plataforma | Licencia POR BYTES | Qué es realmente | Cómo se le pone IA encima |
|---|---|---|---|
| [`o-ran-sc/nonrtric`](https://github.com/o-ran-sc/nonrtric) | Apache-2.0 (11.358 B) | El **Non-RT RIC** de referencia: plataforma de rApps con A1, catálogo y exposición de servicios | Es el *hosting* de agentes del plano: un rApp es un contenedor con una política A1. **El `rappmanager` (284 commits) ya hace el ciclo de vida** |
| [`o-ran-sc/it-dep`](https://github.com/o-ran-sc/it-dep) | Apache-2.0 (1.364 B) | El **SMO/plataforma completa en Helm**: la vía realista de levantar todo esto en un clúster | Punto de integración para telemetría y lazo cerrado; incluye `smo-install` |
| [`nephio-project/nephio`](https://github.com/nephio-project/nephio) | Apache-2.0 (11.357 B) | **Automatización GitOps** de funciones de red multi-clúster, con CRD propios (R4 integra O-RAN) | La capa donde un agente propone un *pull request* de configuración en vez de tocar la red: **intención declarativa auditable** |
| [`tmforum-apis` (96 repos)](https://github.com/tmforum-apis/TMF620_ProductCatalog) | Apache-2.0 (11.660–11.667 B) | Las **Open APIs de TM Forum** como OpenAPI + esquemas JSON: catálogo, pedido, inventario, incidencia | El lado BSS/OSS: es donde un agente de atención o de aprovisionamiento se conecta sin inventar contratos |
| [`srsran/srsRAN_Project`](https://github.com/srsran/srsRAN_Project) | ⚠️ **AGPL-3.0** (no permisiva) | La pila 5G de software libre más usada para laboratorio y pruebas de interoperabilidad | Útil para **banco de pruebas**, 🔴 **no para producto cerrado: AGPL alcanza al servicio en red** |

### 🔴 La trampa de entrega de este plano, y es nueva en esta KB: **el ESPEJO**

**Los 151 repositorios de `o-ran-sc` en GitHub dicen, en su propia descripción, «Mirror of the
… repo».** El desarrollo vive en el **Gerrit del proyecto**; GitHub es un espejo de sólo lectura.
Medido, y es lo que lo vuelve un riesgo de entrega y no una curiosidad:

- **85 repositorios comparten exactamente `pushed_at = 2026-10-21`** y **81 comparten
  `2026-08-07`**: **166 de 263 (63,1 %, unidad repositorios) tienen una de dos fechas**, porque
  lo que se mide no es trabajo, **es un empujón masivo del espejo**.
- 🔴 **`o-ran-sc/it-otf` declara `pushed_at 2026-10-21` y su último commit real es del
  2019-11-12: 2.534 días, SEIS AÑOS Y MEDIO de diferencia.**
- ⚠️ **Siete repositorios tienen como rama por defecto un NOMBRE DE RELEASE de O-RAN**
  (`Amber`, `cherry`, `dawn`, `e-release`, `f-release`), no `main` ni `master`. Un
  `git clone` ingenuo de `o-ran-sc/ric-app-hw-go` deja al equipo **trabajando sobre `dawn`, una
  release congelada en 2021**, sin un solo aviso.

> **Lo que va en el contrato, no en el apéndice: en este plano, «¿está vivo?» y «¿qué rama es la
> buena?» NO se responden en GitHub. Se responden con `git ls-remote --symref` y
> `git log -1 --format=%cI`, y el *upstream* al que hay que enviar parches es el Gerrit del
> proyecto, no un *pull request* al espejo — un PR al espejo no lo lee nadie.**

### Qué se puede cerrar y qué no, en una tabla

| Pieza | ¿Cerrable en producto de cliente? | Por qué |
|---|---|---|
| `nonrtric`, `it-dep`, `nephio`, `tmforum-apis/TMF*` | **Sí** | Apache-2.0 verificado por bytes (formulario corto o canónico: ambos conceden) |
| xApps `ric-app-ad` / `-ad-cell` / `-ts` / `-qp` | **Sí**, con nota | Apache-2.0 por bytes **aunque la API diga `NOASSERTION`**: hay que documentar la lectura por bytes en el expediente |
| `ric-app-kpimon-go` | **No** | **Sin fichero de licencia.** Se reimplementa o se pide concesión expresa |
| `nephio-project/docs` | **No como software** | CC-BY-4.0: licencia de contenido |
| `srsran/srsRAN_Project` | **No** | AGPL-3.0 |
| `o-ran-sc/sim-ns3-o-ran-e2` | **No** | **GPL-2.0**, y 🔴 un `grep` de familia de licencia lo clasifica como **MIT** (§329). El simulador E2 más usado del plano es copyleft fuerte |

## Añadido pase 48 (2026-12-15) — **plataformas verticales de silicio abierto: lo que ya opera un equipo y se puede envolver con una capa agéntica**

> Mismo criterio que el resto del fichero: **plataformas reales y funcionales**, no *frameworks*
> vacíos. Aquí el equivalente de «Odoo para ERP» es **un flujo RTL-a-GDS que ya hace *tape-out*
> de verdad**. Todas verificadas el **2026-12-15** por `git ls-remote` + `ls-tree` + `cat-file`.

| Plataforma | Repo | Licencia **por bytes** | ★ | Actividad | Qué opera ya · dónde encaja un agente encima |
|---|---|---|---|---|---|
| **OpenROAD** — flujo físico completo RTL→GDSII, sin intervención humana | `github.com/The-OpenROAD-Project/OpenROAD` | **BSD-3-Clause** (1.542 B) | 3.393 | **48.448 commits · 303 *committers* · commit de hoy** | El Odoo de este vertical: **ya hace el trabajo entero**. El agente va en **la exploración del espacio de parámetros** (*floorplan*, *utilization*, *clock period*), no en sustituir el motor |
| **OpenROAD-flow-scripts (ORFS)** — el flujo de referencia y sus *recipes* | `github.com/The-OpenROAD-Project/OpenROAD-flow-scripts` | **BSD-3-Clause**, 🔴 en `LICENSE_BUILD_RUN_SCRIPTS` (2.030 B) y **ACOTADA POR ÁMBITO** | — | **12.653 commits · 144 *committers* · commit de hoy** | Donde viven los diseños y plataformas de prueba. 🔴 **Lista de materiales de licencias obligatoria antes de prometer nada: trae designs vendorizados con licencia propia, incluido un `XiangShan-MulanPSL-2.0.txt`** |
| **Chipyard** — integración de SoC: núcleo + periféricos + simulación + FPGA | `github.com/ucb-bar/chipyard` | **BSD-3-Clause** (1.566 B) | 2.496 | 5.688 commits · 104 *committers* | La plataforma de integración real de Berkeley. El agente encaja en **generar y barrer configuraciones**, que es su punto de dolor declarado |
| **OpenTitan** — raíz de confianza en silicio, con su *toolchain* de verificación | `github.com/lowRISC/opentitan` | **Apache-2.0** (11.358 B) | 3.852 | **33.648 commits**, commit de hoy | Plataforma de seguridad que ya gobiernan equipos reales. Encaje agéntico: **triage de regresiones de verificación**, no diseño |
| **NEORV32** — SoC embebido completo, de cero a FPGA | `github.com/stnolting/neorv32` | **BSD-3-Clause** (1.565 B) | 2.335 | 11.257 commits · 75 *committers* | El camino más corto a un *target* funcionando. Ideal como **plataforma de demostración en un *discovery*** |
| **Caravel** — *harness* de SoC para lanzar a fundición (shuttle) | `github.com/efabless/caravel` | **Apache-2.0** (11.357 B / `261eeb9e9f8b`) | 426 | 🔴 **último commit 2024-11-04** | ⚠️ **Se lista con aviso**: fue la vía estándar al *tape-out* abierto, y **lleva más de un año sin commits**. No apoyar un compromiso de entrega sobre él sin verificar el estado de su patrocinador |

🔴 **Y la plataforma que NO se lista como verticalizable, con su razón:** `RoaLogic/RV12` (462★)
aparece en cualquier censo «RISC-V» y **su licencia es un «Non-Commercial License Agreement»**.
**No es una plataforma de partida: es un riesgo contractual con 462 estrellas.**

🥇 **El criterio de este vertical, dicho sin adornos:** *en silicio abierto la plataforma de
partida es el FLUJO, no el núcleo. Hay doce núcleos permisivos listos y un solo flujo que
realmente cierra de RTL a GDS — y su licencia está acotada por ámbito, así que lo primero de
cualquier engagement es la lista de materiales de licencias, no la elección de núcleo.*

## Pase 49 (2026-12-16) — plataformas de CA y ciclo de vida del certificado: **el tier del EMISOR es copyleft o NO ES ABIERTO, y eso decide la arquitectura entera**

**Denominador: 6 plataformas, las 6 con licencia leída POR BYTES.** Esta es la tabla que cambia una
propuesta, porque **la pieza más estrellada del tier no es software libre**.

| Plataforma | Repo | Licencia (bytes) | ★ | Push | Consecuencia para una agencia |
|---|---|---|---|---|---|
| **HashiCorp Vault** | [hashicorp/vault](https://github.com/hashicorp/vault) | 🔴🔴 **BUSL-1.1 — NO ES CÓDIGO ABIERTO** (4.942 B, cabecera de MariaDB) · *la API dice `NOASSERTION`* | **36.644** | 2026-12-08 | **El mayor ★ del tier y el que NO se puede empotrar ni ofrecer como servicio gestionado.** Se integra como sistema del cliente, nunca se absorbe |
| **EJBCA Community** | [Keyfactor/ejbca-ce](https://github.com/Keyfactor/ejbca-ce) | 🔴 **LGPL-2.1** (26.436 B) | 979 | 2026-12-14 | **La CA empresarial abierta más desplegada.** ⚠️ Un listicle secundario la publica como «Apache-2.0»: **es FALSO y los bytes lo dicen** |
| **Dogtag PKI** | [dogtagpki/pki](https://github.com/dogtagpki/pki) | **GPL-2.0** (18.092 B) | 518 | 2026-12-15 | Aguas arriba de Red Hat Certificate System y base de FreeIPA; grado administración pública |
| **FreeIPA** | [freeipa/freeipa](https://github.com/freeipa/freeipa) | **GPL-3.0** (`COPYING`, 35.147 B) | 1.310 | 2026-12-16 | Identidad + CA integradas para flota Linux |
| **OpenXPKI** | [openxpki/openxpki](https://github.com/openxpki/openxpki) | ✅ **Apache-2.0** (10.762 B — **596 B por debajo del canónico**: apéndice ausente, términos intactos) | 707 | 2026-11-16 | **El ÚNICO permisivo con flujo de aprobación** (cuatro ojos, roles, pasos previos a la emisión). Donde el cliente exige aprobación humana, **es la única puerta permisiva** |
| **cfssl** | [cloudflare/cfssl](https://github.com/cloudflare/cfssl) | ✅ **BSD-2-Clause** (1.266 B) | 9.542 | 2026-11-19 | Caja de herramientas, no plataforma: se empotra |

🔴 **`OpenVPN/easy-rsa` (4.495★) NO TIENE FICHERO DE LICENCIA** en los 6 nombres probados sobre
`master`, y la API dice `NOASSERTION`. **No se publica como permisivo ni como propietario: se
publica como no resuelto**, y para un encargo hay que leer su README antes de tocarlo (lección
`healthcare` c44: la ausencia de fichero **no es** ausencia de condiciones).

### 📌 La frase que se vende, y sale de la tabla, no de una opinión

**De las 6 plataformas del lado emisor, 2 son permisivas (OpenXPKI Apache-2.0 y cfssl BSD-2), 3 son
copyleft (LGPL-2.1, GPL-2.0, GPL-3.0) y 1 no es abierta (BUSL-1.1).** Masa de ★ del tier: **49.700**,
de los cuales **36.644 (73,7 %) son BUSL-1.1**, es decir **no incorporables**. Permisivos:
**10.249 ★ = 20,6 %**. ⇒ **La arquitectura no se elige, la impone la licencia: el entregable se
construye sobre la capa del OBLIGADO (Apache-2.0/MIT, 239.000★ largos) y la capa del EMISOR se
INTEGRA por su interfaz, nunca se absorbe.** Quien proponga lo contrario está proponiendo o una
reescritura de CA o una violación de licencia.

## Pase 50 (2026-12-17) — plataformas reales del pasaporte digital de producto: **lo que ya opera un equipo y se puede envolver con una capa agéntica**

El encargo pide «sistemas reales que se personalizan con IA encima, como Odoo». En este plano
los hay, y **no son los que salen al buscar «digital product passport»**.

| Plataforma | Repo | ★ | Licencia por bytes | Qué es, en una línea de operación |
|---|---|---|---|---|
| **Eclipse Tractus-X** (umbrella) | [eclipse-tractusx/tractus-x-umbrella](https://github.com/eclipse-tractusx/tractus-x-umbrella) | 28 | Apache-2.0 (etiqueta) | Despliegue Helm del espacio de datos completo. **Es el «Odoo» de este plano: se instala y ya trae las piezas.** |
| **Industry Core Hub** | [eclipse-tractusx/industry-core-hub](https://github.com/eclipse-tractusx/industry-core-hub) | 26 | **Apache-2.0** 11.560 → `10.221 B / 0ffddef9e48f` | La vía rápida: gemelo digital + compartición de datos sin montar el EDC a mano. |
| **Digital Product Pass** | [eclipse-tractusx/digital-product-pass](https://github.com/eclipse-tractusx/digital-product-pass) | 50 | **Apache-2.0** `10.359 B / 6eb517768019` (apéndice relleno) | La aplicación que **visualiza** el pasaporte. Lo que ve el cliente final. ⚠️ *Push* 2025-09-18: **15 meses parada.** |
| **BaSyx (servidor AAS)** | [eclipse-basyx/basyx-java-server-sdk](https://github.com/eclipse-basyx/basyx-java-server-sdk) | 86 | **MIT** `1.020 B / fe2a9817987f` | Servidor de gemelos digitales listo para producción. *Push* 2026-12-17. |
| **BaSyx Web UI** | [eclipse-basyx/basyx-aas-web-ui](https://github.com/eclipse-basyx/basyx-aas-web-ui) | 36 | **MIT** 1.082 → `1.077 B / 29a2f5c82bad` | Consola web para explorar y editar AAS. El panel que no hay que escribir. |
| **GS1 Digital Link Resolver CE** | [gs1/GS1_DigitalLink_Resolver_CE](https://github.com/gs1/GS1_DigitalLink_Resolver_CE) | 67 | **Apache-2.0** `10.221 B / 0ffddef9e48f` | **El resolutor del QR.** Sin esto el código del producto no lleva a ningún sitio. *Push* 2026-12-10. |
| **OpenEPCIS** | [openepcis/epcis-repository-ce](https://github.com/openepcis/epcis-repository-ce) | 18 | **Apache-2.0** `10.221 B / 0ffddef9e48f` | Repositorio de eventos de ciclo de vida EPCIS 2.0. La trazabilidad que el pasaporte cita. |
| **Semantic models (SAMM)** | [eclipse-tractusx/sldt-semantic-models](https://github.com/eclipse-tractusx/sldt-semantic-models) | 60 | 🔴 **CC-BY-4.0** 16.655 → `16.630 B / 964ec1be81ef` | Los modelos semánticos del pasaporte. **Licencia de CONTENIDO, no de software** — ver la nota de abajo. |

### 🔴 La trampa de entrega de este plano: **el MODELO y el CÓDIGO no van bajo la misma licencia**

`sldt-semantic-models` es **CC-BY-4.0**; todo lo demás de Tractus-X es Apache-2.0. **El esquema
que define qué campos lleva un pasaporte es contenido; el servidor que lo sirve es software.**
Para Globant eso significa que **la generación de código a partir de esos modelos arrastra
obligación de ATRIBUCIÓN** aunque el runtime sea Apache-2.0. **No es un bloqueo; es una línea
que hay que poner en la propuesta y que una lectura por etiqueta no ve.**

### 🔴 Lo que PARECE cimiento y hay que mirar dos veces

- **`digital-product-pass` lleva 15 meses sin *push*** mientras `industry-core-hub` y
  `tractusx-sdk` reciben commits el mismo día de este pase. **El repo que lleva el nombre del
  plano es el más quieto de su propia organización.**
- **`uncefact/spec-untp` dice «Moved to GitLab»** en su descripción. Vivo para `ls-remote`,
  muerto para la especificación. **La trampa del ESPEJO del pase 47, otra vez.**

### 📌 Qué se puede cerrar y qué no, en una tabla

| Pieza del encargo | ¿Hay plataforma abierta y permisiva? | Dónde |
|---|---|---|
| Gemelo digital / portador del dato | **SÍ, MIT** | BaSyx server + web UI |
| Resolución del QR a datos | **SÍ, Apache-2.0** | GS1 Resolver CE |
| Intercambio entre empresas | **SÍ, Apache-2.0** | tractusx-edc |
| Eventos de ciclo de vida | **SÍ, Apache-2.0** | OpenEPCIS |
| Capa agéntica sobre el gemelo | **SÍ, Apache-2.0, y de 2026-12-17** | SAP/aas-mcp-server |
| Modelos semánticos del pasaporte | ⚠️ **SÍ pero CC-BY-4.0** | sldt-semantic-models |
| **Agente que CONSUME un pasaporte** | 🔴 **NO — 0 de 6** | — |

## Pase 51 (2026-12-17) — plataformas reales de la **radio doméstica**: **lo que ya opera un equipo, y en qué escalón de custodia se mete cada una**

Cuatro de estas cinco se pueden desplegar hoy y envolver con una capa agéntica; la quinta es la
que **cifra** y aparece aquí porque un encargo de medios la encontrará del otro lado.

| Plataforma | Repo | Licencia (POR BYTES) | Escalón | Qué resuelve ya, sin escribir nada |
|---|---|---|---|---|
| **Zigbee2MQTT** | [Koenkk/zigbee2mqtt](https://github.com/Koenkk/zigbee2mqtt) | GPL-3.0 | T2 | Miles de dispositivos Zigbee de **cualquier** fabricante a MQTT, sin la pasarela propietaria |
| **ESPHome** | [esphome/esphome](https://github.com/esphome/esphome) | **GPL-3.0 (C/C++) + MIT (python)** | T2 | Firmware declarativo por YAML para ESP32/ESP8266/BK72xx; OTA y sensores incluidos |
| **Z-Wave JS UI** | [zwave-js/zwave-js-ui](https://github.com/zwave-js/zwave-js-ui) | MIT | T2 | Panel completo de Z-Wave + pasarela MQTT sobre el driver MIT `zwave-js` |
| **Matter SDK (CSA)** | [project-chip/connectedhomeip](https://github.com/project-chip/connectedhomeip) | Apache-2.0 | T2 | Implementar **dispositivo o controlador Matter** certificable, con pila de comisionado |
| **openHAB add-ons** | [openhab/openhab-addons](https://github.com/openhab/openhab-addons) | EPL-2.0 | T2 | Integraciones para el bus de openHAB cuando el cliente ya lo tiene desplegado |
| **Shaka Packager** | [shaka-project/shaka-packager](https://github.com/shaka-project/shaka-packager) | **BSD-3-Clause** | T3 | **El lado que cifra:** empaquetado DASH/HLS con DRM, para un encargo de distribución de vídeo |

### 🔴 La trampa de entrega de este plano: **la licencia cambia con la FRONTERA DEL PROCESO**

Tres de las cuatro plataformas de T2 son copyleft o mixtas, y **la diferencia práctica no está en
la licencia sino en por dónde cortas**:

- **Zigbee2MQTT (GPL-3.0)** habla **MQTT**. Se integra **por proceso y por mensaje**, nunca
  enlazando: tu código no deriva del suyo y la obligación copyleft no cruza el broker.
- **ESPHome** es el caso incómodo: **lo que va EN EL APARATO es la parte GPL-3.0**. Si el entregable
  es firmware cerrado, ESPHome no es la base; si el entregable es *una casa que funciona*, es la
  mejor que hay.
- **Matter SDK (Apache-2.0)** es el único permisivo de punta a punta, y por eso es el que se elige
  cuando hay que **certificar** y revender.

### 🔴 Lo que PARECE cimiento y hay que mirar dos veces

- **El fork de vendor.** Para silicio de Silicon Labs hace falta
  [`SiliconLabsSoftware/matter_sdk`](https://github.com/SiliconLabsSoftware/matter_sdk), que es un
  fork del SDK **Apache-2.0** de la CSA **re-licenciado bajo la MSLA propietaria** de Silicon Labs.
  📌 **El upstream permisivo no te sirve si el chip exige el fork que no lo es.**
- **[OpenZWave/open-zwave](https://github.com/OpenZWave/open-zwave)** (1.056★, LGPL-3.0): sigue
  apareciendo en listados como «la» biblioteca Z-Wave y **no tiene commits desde marzo de 2024**.
  El sustituto vivo es `zwave-js` (MIT).
- **[ninjablocks/433Utils](https://github.com/ninjablocks/433Utils)** (930★, MIT): **archivado en
  2022**. Se cita como referencia de protocolo, no como dependencia.

### 📌 Qué se puede cerrar y qué no, en una tabla

| Si el entregable es… | Base recomendada | Licencia | ¿Puede ser cerrado? |
|---|---|---|---|
| Un hub que integra dispositivos de terceros | Zigbee2MQTT + Z-Wave JS UI por MQTT | GPL-3.0 / MIT | **Sí**, si cortas por proceso |
| Un dispositivo Matter certificable | Matter SDK de la CSA | Apache-2.0 | **Sí** |
| Firmware propio sobre ESP32 | Matter SDK o el SDK de Espressif | Apache-2.0 | **Sí** |
| Firmware propio reusando ESPHome | ESPHome | **GPL-3.0 en el runtime** | **No** |
| Un receptor de sensores ISM | `rtl_433` como proceso aparte | GPL-2.0 | **Sí**, si cortas por proceso |
| Distribución de vídeo con DRM | Shaka Packager | BSD-3-Clause | **Sí** |

## Pase 52 (2026-12-17) — plataformas reales del plano de **la patente publicada**: lo que ya opera un equipo, y **qué canal le da la oficina** a cada una

**Criterio de este bloque:** sistema real, personalizable, con IA encima — y **la licencia leída
en bytes**, no la etiqueta de la API.

| Plataforma | Repo / sistema | Licencia (bytes) | Canal que consume | Qué se puede montar encima |
|---|---|---|---|---|
| **PatentsView** | [PatentsView/PatentsView-DB](https://github.com/PatentsView/PatentsView-DB) | GPL-3.0 (rama `master`) | **Volcado masivo del USPTO** | Esquema relacional completo + [desambiguación de inventores](https://github.com/PatentsView/PatentsView-Disambiguation) ya resuelta. **Copyleft: se integra al lado, por API, no dentro del producto** |
| **Google Patents Public Datasets** | [google/patents-public-data](https://github.com/google/patents-public-data) | **Apache-2.0** (11.359 B, §3 presente) | BigQuery | Analítica mundial sin ETL propio, y **con concesión de patente** — la ruta permisiva de referencia |
| **EPO Open Patent Services** | [ip-tools/python-epo-ops-client](https://github.com/ip-tools/python-epo-ops-client) · [patent-dev/epo-ops](https://github.com/patent-dev/epo-ops) (Go) | Apache-2.0 (10.173 B, §3) · MIT (1.102 B) | **API oficial del EPO** | El **canal lícito europeo**: búsqueda, familias, estado legal. Hay además [BDDS](https://github.com/patent-dev/epo-bdds) para datos masivos |
| **patent_client** | [parkerhancock/patent_client](https://github.com/parkerhancock/patent_client) | **NOASSERTION** ⚠️ | Multi-oficina | ORM sobre varias oficinas a la vez. 🔴 **Sin concesión legible: se usa, no se redistribuye, hasta aclararlo** |
| **PatSnap (capa abierta)** | [patent-literature-search-mcp](https://github.com/patsnap/patent-literature-search-mcp) · [PatentAgentBench](https://github.com/patsnap/PatentAgentBench) | Apache-2.0 (11.357 B, §3) · MIT (1.064 B) | WIPO, EPO, USPTO, CNIPA, JPO, KIPO | MCP de búsqueda **más banco de pruebas de 8 tareas**: se puede medir si el agente mejora |
| **fwupd / LVFS** | [fwupd/fwupd](https://github.com/fwupd/fwupd) | LGPL-2.1 | Firmware de fabricante | **Pata 2:** entrega de artefactos *redistribuibles pero no modificables* |

### 🔴 La trampa de entrega de este plano: **la frontera NO es «permisiva vs copyleft», es «con patente vs sin patente»**

Medido sobre 15 ficheros: **Apache-2.0 concede patente en 7 de 7; MIT en 0 de 8.** Para un
entregable que **practique** una invención, elegir MIT «porque es permisiva» deja al cliente
**sin defensa de patente**. Y
[`r14dd/patent`](https://github.com/r14dd/patent) es `MIT OR Apache-2.0`: **elige el receptor**,
así que la concesión **no se puede prometer** salvo que el contrato fije la rama Apache.

### 🔴 Lo que PARECE cimiento y hay que mirar dos veces

- [`twitter/innovators-patent-agreement`](https://github.com/twitter/innovators-patent-agreement)
  (931★): **no tiene licencia en ninguno de los cuatro locus.** Es un **documento**, no una
  dependencia.
- [`AI-Growth-Lab/PatentSBERTa`](https://github.com/AI-Growth-Lab/PatentSBERTa) (124★): la API
  dice MIT y **no hay bytes** que lo respalden en 7 nombres.
- [`ninehills/PatentWriterAgent`](https://github.com/ninehills/PatentWriterAgent) (584★):
  **AGPL-3.0** — como servicio, **arrastra el servicio entero**.
- Los cuatro artefactos **LATAM** (`crawler-inpi`, `inpi-web-scraper`, `marca-inpi-adv-os`,
  `gerenciador-patentes`): **ninguno concede nada**.

### 📌 Qué se puede cerrar y qué no, en una tabla

| Quiero… | Pieza | ¿Se puede entregar cerrado? |
|---|---|---|
| Analítica mundial de patentes | `google/patents-public-data` | **Sí** — Apache-2.0, y **con** §3 de patente |
| Canal al EPO | `patent-dev/epo-ops` (MIT) o `python-epo-ops-client` (Apache-2.0) | **Sí** — para defensa de patente, **la vía Apache** |
| Base relacional del USPTO | `PatentsView-DB` | **No dentro del producto** — GPL-3.0; se consume por servicio |
| Agente redactor chino | `patent-disclosure-skill` (MIT) | **Sí** · ⚠️ **No** si se elige `PatentWriterAgent` (AGPL-3.0) |
| Medir si el agente mejora | `PatentAgentBench` (MIT) | **Sí** |
| Datos del INPI brasileño | — | 🔴 **No hay pieza con licencia. Es el hueco de LATAM.** |

## Pase 53 (2026-12-19) — plataformas reales del plano de **la delegación**: lo que ya opera un equipo, y **cuál de ellas le puede arrastrar el servicio entero**

Aquí no hay «el Odoo de la delegación» porque el plano es joven. Lo que sí hay son **motores de
identidad en producción** que un cliente **ya tiene instalados** y sobre los que se monta la capa
agéntica. **Las tres columnas de riesgo son lo que un estudio necesita antes de prometer nada.**

| Plataforma | Repo | ★ | Licencia | ¿Se puede envolver con capa agéntica y vender cerrado? |
|---|---|---|---|---|
| **Keycloak** | [keycloak/keycloak](https://github.com/keycloak/keycloak) | 38.453 | Apache-2.0 | ✅ **Sí, y es la ruta por defecto.** Ya implementa *token exchange* RFC 8693, que es el mecanismo exacto con el que se transporta la delegación del usuario |
| **authentik** | [goauthentik/authentik](https://github.com/goauthentik/authentik) | 26.704 | **NOASSERTION** | ⚠️ **Hay que leer los bytes primero.** La etiqueta no resuelve; no se promete sin abrir el fichero |
| **Zitadel** | [zitadel/zitadel](https://github.com/zitadel/zitadel) | 15.859 | **AGPL-3.0** | 🔴 **NO sin licencia comercial.** Copyleft de red: ofrecerlo como servicio **arrastra el servicio entero** |
| **Casdoor** | [casdoor/casdoor](https://github.com/casdoor/casdoor) | 15.127 | Apache-2.0 | ✅ Sí |
| **Ory Hydra** | [ory/hydra](https://github.com/ory/hydra) | 17.732 | Apache-2.0 | ✅ Sí; ⚠️ último empuje **2026-07-29** |
| **OpenBao** | [openbao/openbao](https://github.com/openbao/openbao) | 9.728 | **MPL-2.0** | ✅ Sí con cuidado: copyleft **por fichero**, no por servicio |
| **OpenFGA** | [openfga/openfga](https://github.com/openfga/openfga) | 6.295 | Apache-2.0 | ✅ Sí. Autorización de grano fino estilo Zanzibar — **el sitio natural donde vive el «alcance» de una delegación** |
| **Cerbos** | [cerbos/cerbos](https://github.com/cerbos/cerbos) | 4.696 | Apache-2.0 | ✅ Sí |
| **Rossoctl** (ex-Kagenti) | [rossoctl/rossoctl](https://github.com/rossoctl/rossoctl) | 307 | Apache-2.0 | ✅ Sí. **La única de la lista cuyo objeto declarado ya incluye «Workload Identity & Security»** |

🥇 **`53-L2` — LA TRAMPA ESTÁ EN EL MOTOR, NO EN EL AGENTE.** La capa agéntica del plano es
**100 % permisiva** (10/10, ver `agents/top.md`). El riesgo de licencia vive **entero** en esta
tabla: **1 AGPL-3.0, 1 MPL-2.0 y 1 `NOASSERTION` sobre 9 plataformas.** Un cliente que audite «el
agente» y no «el IdP» audita **el lado limpio**.

### ⚠️ Dos plataformas de negocio que esta KB arrastra mal citadas, y se corrigen aquí

| Plataforma | Lo que dice el listado de blog | **Lo que devuelve la API** |
|---|---|---|
| [hcengineering/platform](https://github.com/hcengineering/platform) (Huly) | «Apache-2.0» | **EPL-2.0** (28.357★) |
| [odoo/odoo](https://github.com/odoo/odoo) | «LGPL-3.0» | **`NOASSERTION`** (56.576★) |
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 | **Apache-2.0** (1.186★) ✅ coincide |
| [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | MIT | **MIT** (24.378★) ✅ coincide |
| [frappe/erpnext](https://github.com/frappe/erpnext) | — | **GPL-3.0** (42.272★) 🔴 copyleft fuerte |
| [twentyhq/twenty](https://github.com/twentyhq/twenty) | — | **`NOASSERTION`** (62.431★) |

📌 **Dos de seis etiquetas de blog estaban mal (33 %).** Ninguna licencia de esta KB se toma de un
listado; **todas salen de `search/repositories` o de los bytes del fichero.**

## Pase 54 (2026-12-19) — plataformas reales del **pago agéntico**: lo que ya opera un equipo, y **cuál de ellas le puede recortar la concesión por debajo**

**Criterio de esta sección, como en los pases anteriores:** no listo protocolos, listo **sistemas que
un equipo ya opera en producción** y a los que se les puede poner una capa agéntica encima.
Todas verificadas `VIGENTE` con la puerta de dos instrumentos.

| Plataforma | Repo | Licencia | ★ | Qué es, y qué escalón ocupa |
|---|---|---|---|---|
| **Hyperswitch** | [juspay/hyperswitch](https://github.com/juspay/hyperswitch) | **Apache-2.0** | 47.056 | 🥇 **La recomendación por defecto.** Pasarela componible en Rust, **PCI**, SaaS **o auto-hospedada**: es la que te deja quedarte del lado de dentro del riel cerrado |
| **Kill Bill** | [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** | 5.900 | Facturación por suscripción y pagos en Java. **El cobro recurrente, que ningún protocolo agéntico cubre** |
| **Saleor** | [saleor/saleor](https://github.com/saleor/saleor) | **BSD-3-Clause** | 23.672 | Comercio *headless* en Python. Permisiva limpia, API primero |
| **Spree** | [spree/spree](https://github.com/spree/spree) | **BSD-3-Clause** | 15.896 | DTC / B2B / *marketplace* en Ruby, con SDK TypeScript |
| **Medusa** | [medusajs/medusa](https://github.com/medusajs/medusa) | 🔴 **NOASSERTION** | 37.768 | Se anuncia literalmente **«for agents»** y es la más tentadora. ⚠️ **Léase la exclusión antes de proponerla** |

**Cinco plataformas reales y se dicen cinco.**

### ⚠️ Lo que no conviene tomar sin leer — **medido este pase**

🔴 **Medusa es la trampa comercial del plano, precisamente porque es la que mejor se vende.** Su
descripción dice *«the world's most flexible commerce platform **for agents** and developers»*, y su
fichero de licencia dice que **los materiales de Enterprise Edition NO están bajo MIT** y se rigen
por `ENTERPRISE-LICENSE.md` «and, where applicable, a separate commercial agreement with MedusaJS,
Inc.». **El verbo es excluyente y operativo** (`are not licensed` / `are governed by`), no una
petición cortés ⇒ **hay un subconjunto del repositorio fuera de la concesión abierta.**
📌 **Para un encargo:** se puede usar, **pero hay que enumerar qué ficheros son «Enterprise» antes de
comprometer una entrega**, y no se puede prometer marca blanca sobre esa parte.

🔴 **`vendure-ecommerce/vendure` NO está en la tabla**, aunque es una plataforma real y conocida del
sector: la puerta la marca **`NOMBRE_CADUCADO`** (viva por `git ls-remote`, **ausente del índice**).
⇒ **No se publica un nombre que la puerta no aprueba.** Si un cliente la pide, **primero se localiza
su nombre vigente**, que este pase no resolvió y se declara como pendiente.

### Cómo se le pone la capa agéntica encima — **la combinación concreta**

**Hyperswitch (Apache-2.0, PCI, auto-hospedada) + AP2 (mandatos verificables) + x402 (liquidación
sobre HTTP 402) + TACP de Forter (confianza agente↔comercio).** Las cuatro son permisivas y ninguna
obliga a abrir el código del cliente. **Es la única ruta medida de este pase que no toca un
`NOASSERTION` en ningún escalón.** Receta detallada en `compose/patterns.md` (Receta 126).

## Pase 55 (2026-12-19) — plataformas reales del **modelo firmado**: lo que ya opera un equipo, y **cuál de ellas te obliga a abrir tu propio entregable**

⚠️ **Aquí «plataforma» no es un ERP: es el registro donde el modelo vive y desde el que se carga.**
Lo que decide un encargo no es la librería de firma —es Apache-2.0 y se adopta en una tarde— sino
**dónde guarda el cliente los pesos y si ese sitio sabe verificar**.

| Plataforma | Licencia | Qué es y qué firma de verdad | Lo que hay que saber antes de presupuestar |
|---|---|---|---|
| **Hugging Face Hub** (cliente `huggingface_hub`) | **Apache-2.0** (cliente) | El registro de facto. Soporta `safetensors` y expone el árbol de ficheros | 🔴 **El servicio no es abierto; sólo el cliente.** La verificación de firma **no** es un control de admisión del Hub: la pones **tú** en el *pipeline* |
| **OCI / registro de contenedores** (Harbor, Zot, Distribution) | **Apache-2.0** | Guardar el modelo como **artefacto OCI** y firmarlo con `cosign` | 🥇 **La ruta más madura hoy**: hereda 6 años de herramienta de firma. **`oci artifact in:name` = 0 menciones previas en esta KB** ⇒ ruta no explorada por la flota |
| **Open Component Model** (`open-component-model/signing-server`) | **Apache-2.0** | **EMEA.** Describe y firma *componentes* de entrega, no sólo imágenes | **0★ y push 2026-12-18.** Vivo pero diminuto: **se evalúa, no se promete** |
| **Red Hat Trusted Artifact Signer** (`securesign/*`) | **Apache-2.0** | Sigstore empaquetado para empresa, con su propio Rekor/Fulcio | ⚠️ **`securesign/model-transparency` es un FORK a 0★**, no la pieza *upstream*. Para soporte comercial, no para novedad |
| **MLflow Model Registry** | **Apache-2.0** | Registro de modelos con etapas y versiones | 🔴 **No tiene concepto de firma criptográfica de artefacto.** «Model signature» en MLflow es **el esquema de entrada/salida** — **mismo homógrafo que arruinó el censo de este pase** |
| **OWASP AISVS** como norma de aceptación | 🔴 **CC-BY-SA-4.0** | El checklist C03-01 que define qué es «verificado» | ⚠️ **Share-alike:** cítalo y síguelo; **no lo empotres** en el anexo cerrado de una propuesta |

🔵 **La recomendación, y va contra la moda.** Si el cliente ya tiene registro OCI y cadena `cosign`,
**el modelo entra ahí como artefacto OCI y el problema queda resuelto con herramienta probada.**
Montar `model-transparency` sobre un Hub público sólo tiene sentido cuando **los pesos se publican
hacia fuera** y hace falta el **log público de transparencia** — que es exactamente lo que impide
que un interno publique en nombre de la empresa. **Son dos problemas distintos y se cobran distinto.**

🔴 **Y el aviso que no está en ningún listado de proveedor:** cualquiera de estas plataformas firma
**lo que subes**, y en producción se **cuantiza después**. **El fichero que carga el servidor de
inferencia no es el que lleva la firma** (arXiv **2610.19498**). **Si el encargo promete «cadena de
custodia del peso hasta la inferencia», ese salto hay que cerrarlo a mano y hay que presupuestarlo.**

## Pase 56 (2026-12-19) — plataformas reales de la **revocación**: lo que ya opera un equipo, y **cuál de ellas te deja la ventana abierta 60 segundos**

| Plataforma | Repo | ★ | Licencia | Qué opera hoy un equipo, y qué hay que customizar con AI encima |
|---|---|---|---|---|
| **Keycloak** | [keycloak/keycloak](https://github.com/keycloak/keycloak) | 38.454 | ✅ `Apache-2.0` | IdP de empresa ya desplegado en media banca. **Customización AI:** emitir identidad de agente como cliente propio y colgar la revocación del *backchannel logout* existente, en vez de inventar un registro nuevo |
| **OpenBao** | [openbao/openbao](https://github.com/openbao/openbao) | 9.728 | ⚠️ `MPL-2.0` | Bóveda de secretos con arriendos. **Customización AI:** cada herramienta que toca el agente recibe un arriendo con TTL; "apagar al agente" = `revoke` del arriendo padre, y cae toda la cascada |
| **step-ca** | [smallstep/certificates](https://github.com/smallstep/certificates) | 9.163 | ✅ `Apache-2.0` | CA propia operable en una tarde. **Customización AI:** certificado por agente con vida de minutos ⇒ la revocación es no renovar |
| **OpenFGA** | [openfga/openfga](https://github.com/openfga/openfga) | 6.295 | ✅ `Apache-2.0` | Autorización relacional en producción. **Customización AI:** la autoridad del agente es una tupla; revocar es borrarla. ⚠️ **Y ahí aparece la caché** |
| **OpenZiti** | [openziti/ziti](https://github.com/openziti/ziti) | 4.555 | ✅ `Apache-2.0` | Red de confianza cero. **Customización AI:** la única capa de esta tabla donde revocar **corta el transporte** y no sólo invalida un papel |
| **SPIRE** | [spiffe/spire](https://github.com/spiffe/spire) | 2.675 | ✅ `Apache-2.0` | Identidad de carga de trabajo (CNCF graduado). **Customización AI:** SVID de vida corta por agente; la revocación es estructural, no un evento |

### 🔴 La cifra que hay que llevar a la reunión: **la ventana real de una plataforma en producción es de 60 segundos**

La literatura mide la propagación de la revocación en **milisegundos a segundos** (ver
`intel/trends.md` §402). La **configuración real de una pasarela de agentes** dice otra cosa:
[AgentWorkforce/relay-control](https://github.com/AgentWorkforce/relay-control) documenta en su
**PR #9** que la **caché positiva de *introspection* puede seguir aceptando un token revocado o
degradado hasta 60 segundos**. ⚠️ **Es una propiedad de configuración, no un banco de pruebas — y se
publica como tal.** Y el extremo opuesto está en los conectores de datos: una guía de autorización
para RAG describe sincronizaciones de **minutos a 24 horas** (ilustrativo, **no medido**).

⇒ 📌 **El rango operativo honesto de "revocado" va de 0,3 s a 24 h, y las dos puntas son de fuentes
de clase distinta** (banco de pruebas vs. configuración vs. ilustración). **Nunca se promedia.**
**Lo que se escribe en el contrato es la ventana de la pieza MÁS LENTA de la cadena**, que
casi nunca es el IdP: es el conector.

### ⚠️ Corrección medida a un listado secundario (plataformas de gestión, búsqueda obligatoria del encargo)

Las búsquedas de plataforma vertical de este pase devolvieron **Huly** descrito como
*"fully open-source under the Apache License 2.0"*. 🔴 **Medido en el repositorio:
[hcengineering/platform](https://github.com/hcengineering/platform) es `EPL-2.0` (28.357★)**, no
Apache-2.0. **EPL-2.0 es copyleft débil con cláusula de patentes**, y para un entregable de cliente
no es lo mismo. Verificadas en la misma tanda y **correctas**:
[apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) `Apache-2.0` (1.186★) y
[krayin/laravel-crm](https://github.com/krayin/laravel-crm) `MIT` (24.378★).
⇒ 📌 **Tercer pase consecutivo en que un listado de terceros equivoca una licencia en dirección
PERMISIVA** (dice más abierto de lo que es). **El signo del error es estable y conviene asumirlo.**

## 2026-12-19 — pase 57: **verticales de registro probatorio — lo que ya opera un equipo y puede sostener el art. 19**

| Plataforma | Repo | Licencia (FICHERO) | ★ | Por que parte de aqui un encargo |
|---|---|---|---|---|
| **ComplianceAsCode** | [ComplianceAsCode/content](https://github.com/ComplianceAsCode/content) | `NOASSERTION` segun API — **BSD-3-Clause** leida del fichero (`LICENSE`, 1.553 B, *"SPDX license identifier: BSD-3-Clause"*, Red Hat) | 2.880 | El catalogo de contenido de cumplimiento mas vivo (push 2026-12-19). **No cubre el AI Act**, pero es el unico sitio con maquinaria de perfil/regla ya operativa donde encajarlo |
| **OSCAL** | [usnistgov/oscal](https://github.com/usnistgov/oscal) | `NOASSERTION` segun API — **dominio publico mundial** leido del fichero (`LICENSE.md`, 5.255 B, *"This project is in the worldwide public domain"*, NIST) | 992 | El modelo de catalogo/perfil que ya usa el sector publico de NA. **Usado aqui SOLO como regla de medida de clase**, no reabierto como plano (frontera pre-declarada en el sobre) |
| **aiact-audit-log** | [systima-ai/aiact-audit-log](https://github.com/systima-ai/aiact-audit-log) | **MIT** | 9 | La pieza de registro propiamente dicha. **Se customiza arriba, no se sustituye** |

⚠️ **Lo que los listados de "AI governance platform" recomiendan y conviene mirar dos veces:**
[`adhit-r/fairmind`](https://github.com/adhit-r/fairmind) (**AGPL-3.0** leida del fichero, 20★,
push 2026-12-19) y [`kakunin-ai/kakunin-core`](https://github.com/kakunin-ai/kakunin-core)
(**AGPL-3.0**, 19★) se presentan como plataformas de gobernanza de IA y **las dos son copyleft de
red**. ⇒ **Cuarto pase consecutivo en que la capa de gobernanza llega con reciprocidad fuerte**, y
**el signo del sesgo de los listados de terceros se mantiene: dicen "open source" y no dicen "AGPL".**

🔴 **Y la fila que NO se recomienda, por tercera vez en esta KB:**
[`mattermost/mattermost-plugin-legal-hold`](https://github.com/mattermost/mattermost-plugin-legal-hold)
es **Source Available**, no abierta (verbo: *"it is forbidden to copy, merge, publish, distribute,
sublicense, and/or sell"*). **Es el unico vertical operativo con retencion legal implementada, y por
eso mismo es la trampa mas cara del plano.**

## Pase 58 (2026-12-19) — **dónde ATERRIZA la portabilidad: la plataforma que ya opera el cliente, y la asimetría 9,7× que decide el proyecto**

> Modelo de siempre en este fichero: partir de algo que un equipo **ya opera**, no de un framework
> vacío. En este plano la plataforma operativa es **el planificador de cómputo**, porque es quien
> decide a qué silicio va cada trabajo. **6 filas reales**, estrellas y licencias medidas hoy.

| Plataforma | Repo | ★ | Licencia | Qué aporta en este plano |
|---|---|---|---|---|
| **Ray** | [ray-project/ray](https://github.com/ray-project/ray) | **44.562** | **Apache-2.0** | Planificación distribuida con **abstracción de recurso por acelerador**. Empujado **2026-12-19**. Es la pieza con más vida del escalón |
| **Kubeflow** | [kubeflow/kubeflow](https://github.com/kubeflow/kubeflow) | **16.009** | **Apache-2.0** | Pipelines sobre Kubernetes. ⚠️ `pushed_at` **2026-09-30**: **2,6 meses sin empujar**, el más quieto de la tabla |
| **Slurm** | [SchedMD/slurm](https://github.com/SchedMD/slurm) | **4.588** | 🔴 **`NOASSERTION`** — **léelo antes de firmar** | El planificador del HPC académico, que es **justo la especie que LATAM aporta a este plano** (§428) |
| **Plugin de dispositivo — NVIDIA** | [NVIDIA/k8s-device-plugin](https://github.com/NVIDIA/k8s-device-plugin) | **3.948** | **Apache-2.0** | Expone GPU NVIDIA a Kubernetes. Empujado 2026-12-18 |
| **Plugin de dispositivo — AMD** | [ROCm/k8s-device-plugin](https://github.com/ROCm/k8s-device-plugin) | **405** | **Apache-2.0** | Lo mismo para AMD. Empujado 2026-12-18 |
| **Determined** | [determined-ai/determined](https://github.com/determined-ai/determined) | **3.245** | **Apache-2.0** | Entrenamiento con búsqueda de hiperparámetros. 🔴 **`pushed_at` 2025-03-20: 21 MESES parado.** Se lista **como aviso, no como recomendación** |

🥇 **La asimetría que de verdad decide el proyecto, y es medición propia de hoy:** los dos plugins
hacen **exactamente la misma función** en la misma plataforma, y tienen **3.948★ contra 405★ —
9,7×**. **El silicio alternativo no se queda sin software: se queda sin ECOSISTEMA.**
⇒ **Para una propuesta eso se traduce en una frase concreta:** migrar el *runtime* es un trabajo
acotado (existe `ROCm/hip`, MIT, y `AMD-Ecosystem/moat`, MIT, que lo automatiza con agentes); migrar
**todo lo que la comunidad construyó encima del plugin dominante** no lo es, y **esa segunda parte es
la que nunca aparece en la estimación**.

⚠️ **Y el aviso de licencia que esta KB repite por quinta industria:** `SchedMD/slurm` dice
`NOASSERTION`, y en esta KB ese valor ha significado ya **cuatro cosas distintas** — concesión
intacta (`certbot`), prohibición en vigor (`mattermost-plugin-legal-hold`), excepción no
representable (`llvm/llvm-project`) y, desde hoy, **concesión DOBLE nombrada a medias** (`ZLUDA`).
**`NOASSERTION` no es una licencia: es un fallo del emparejador. Pide el fichero.**

## Pase 59 (2026-12-19) — **dónde ATERRIZA la reescritura: la plataforma que el cliente ya opera es su BUILD, y ahí la trampa no es la licencia del motor sino la del PLUGIN**

**Un encargo de modernización no se entrega en un repositorio: se entrega dentro del `pom.xml` o del
`build.gradle` que el cliente ya tiene.** Por eso el «vertical» de este plano **no es un ERP ni un
CRM**: es la **herramienta de construcción** y el **servidor de CI** que ya están en producción.

| Plataforma real que ya opera el cliente | Repo / artefacto | Licencia | Cómo se le monta la capa de reescritura encima | Trampa medida |
|---|---|---|---|---|
| **Build Maven** | [openrewrite/rewrite-maven-plugin](https://github.com/openrewrite/rewrite-maven-plugin) | ⚠️ **SIN FICHERO DE LICENCIA** (188★) | `mvn rewrite:run` con la receta en el `pom.xml` | 🔴 **La puerta de entrada al plano no declara licencia.** Cinco nombres de fichero probados, ninguno existe |
| **Build Gradle** | [openrewrite/rewrite-gradle-plugin](https://github.com/openrewrite/rewrite-gradle-plugin) | ⚠️ **SIN FICHERO DE LICENCIA** (89★) | Tarea `rewriteRun` | Misma patología que el de Maven |
| **Cualquier CI, sin build Java** | [ast-grep/ast-grep](https://github.com/ast-grep/ast-grep) | **MIT** (17.141★) | Reglas YAML en el repo + `sg scan` como paso de CI | ✅ **Sin trampa.** La opción limpia cuando el cliente no es Java |
| **Monorepo JS/TS** | [meta/jscodeshift](https://github.com/meta/jscodeshift) + [dsherret/ts-morph](https://github.com/dsherret/ts-morph) | **MIT** / **MIT** | *Codemod* como script versionado junto al código | ⚠️ Citar `facebook/jscodeshift` es citar un **redireccionamiento** |
| **Parque PHP (Laravel / Symfony / Drupal)** | [rectorphp/rector](https://github.com/rectorphp/rector) | **MIT** (10.534★) | `rector process` con *set lists* por versión | ✅ Permisivo de punta a punta, **el plano más sano de todos los lenguajes medidos** |
| **Kernel / C embebido** | [coccinelle/coccinelle](https://github.com/coccinelle/coccinelle) | **GPL-2.0** (832★) | Parche semántico `.cocci` aplicado en el árbol | ⚠️ **GPL-2.0: es una HERRAMIENTA, no se enlaza** ⇒ no contagia el código del cliente, **pero sí el pipeline si se redistribuye** |
| **Estado Java empresarial (Spring)** | [openrewrite/rewrite-spring](https://github.com/openrewrite/rewrite-spring) | 🔴 **Moderne Source Available — ASF Category X** (407★) | Recetas de actualización de Spring Boot | 🔴🔴 **NO FACTURABLE como servicio.** Y **Spring Tools 5.0 lo retiró** (`spring-projects/spring-tools#1443`, cerrado 2026-01-26) |

**Siete filas, todas con repositorio real y `git ls-remote` VIVO.** No se inventan ERPs: **este plano
no aterriza en un ERP y decirlo es más útil que rellenar la tabla con Odoo.**

🥇🥇 **LA ASIMETRÍA QUE DECIDE EL PROYECTO, Y VA AL REVÉS DE LO QUE UN COMPRADOR SUPONE.**
El comprador supone que **el motor** es la pieza cara y el **plugin** un detalle. Medido es al revés:
- **El motor** (`openrewrite/rewrite`, 4.045★) es **Apache-2.0** ⇒ **adoptable sin fricción.**
- **El plugin de build**, que es lo único que el cliente realmente ejecuta, **no declara licencia.**
- **El catálogo de recetas**, que es lo que el cliente cree estar comprando, es **Category X.**

⇒ 📌 **Receta de entrega:** usar el motor Apache-2.0, **escribir recetas propias** (que son del
cliente y se pueden facturar), y **sustituir el plugin de Moderne por invocación directa del motor**
donde el inventario de licencias del cliente sea estricto. **Donde el cliente no sea Java, `ast-grep`
(MIT) hace el mismo trabajo sin ninguna de las tres trampas.**

⚠️ **`NOASSERTION` no es una licencia: es un fallo del emparejador. Pide el fichero.** Se confirma por
tercer pase seguido, y hoy con las **dos** direcciones en la misma tanda: en `INRIA/spoon` y en
`Instagram/LibCST` esconde una concesión **permisiva** (CeCILL-C+MIT; MIT+PSF), y en los tres
`rewrite-*` esconde una concesión **recortada**. **El campo es idéntico; la consecuencia jurídica es
opuesta.**

## Pase 60 (2026-12-19) — **dónde ATERRIZA la petición de supresión: no en los pesos, en el índice vectorial — y ahí el `DELETE` de la API no es un borrado**

El cliente pide *«bórralo del modelo»*. **Lo que un equipo puede tocar de verdad hoy es la plataforma
que ya opera**, y en 2026 eso es casi siempre un índice vectorial de RAG, no un modelo afinado.
La sustitución es barata, razonable… **y tiene un defecto publicado.**

| Plataforma | Repo | Licencia | ★ | Qué le puedes pedir hoy | Lo que NO te da |
|---|---|---|---|---|---|
| Milvus | [milvus-io/milvus](https://github.com/milvus-io/milvus) | Apache-2.0 | 46.910 | Borrado por expresión de filtro y *compaction* explícita | Prueba de que el vector no es reconstruible antes de compactar |
| Qdrant | [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 | 36.096 | Borrado por filtro de *payload*: localizar al titular por ID estable | Ídem |
| Chroma | [chroma-core/chroma](https://github.com/chroma-core/chroma) | Apache-2.0 | 29.911 | Borrado por ID; el más fácil de instrumentar en un piloto | Garantías de capa de almacenamiento |
| pgvector | [pgvector/pgvector](https://github.com/pgvector/pgvector) | **NOASSERTION** (licencia de PostgreSQL, permisiva) | 24.065 | 🥇 **`DELETE` TRANSACCIONAL con `VACUUM`: la única pila donde el borrado hereda garantías de un motor maduro** | Nada específico de vectores |
| Weaviate | [weaviate/weaviate](https://github.com/weaviate/weaviate) | 🔴 **NOASSERTION** (BSD-3 **o** licencia Weaviate, **según el directorio**) | 17.002 | Borrado por esquema y clase | 🔴 **Claridad de licencia: hay que auditar por ruta antes de prometer** |
| MLflow | [mlflow/mlflow](https://github.com/mlflow/mlflow) | Apache-2.0 | 29.298 | Linaje y versiones: **saber qué modelo y qué índice vieron el dato** | **No propaga borrados**: su propio material de gobernanza de RAG recomienda un **SLA de propagación**, que es admitir que la propagación la pones tú |
| OpenSearch | [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) | Apache-2.0 | 14.167 | Borrado por consulta sobre la copia híbrida | La copia híbrida ES otra copia que hay que borrar |
| Kubeflow | [kubeflow/kubeflow](https://github.com/kubeflow/kubeflow) | Apache-2.0 | 16.009 | Reentrenar de cero cuando el borrado exacto lo exige | El coste: es la opción que sí cumple y nadie paga |
| Opacus | [meta-pytorch/opacus](https://github.com/meta-pytorch/opacus) | Apache-2.0 | 1.977 | 🥇 **Entrenar con privacidad diferencial para no tener que borrar después** | No borra nada ya entrenado |

**Nueve filas reales, todas vivas** (ocho con *push* en diciembre de 2026; Kubeflow 2026-09-30).

### 🔴 La trampa que convierte este aterrizaje en un riesgo de entrega

Dos preprints de 2026 dicen, con medición, que **el `DELETE` del almacén vectorial no es una supresión**:

- ***Ghost Vectors: Soft-Deleted Embeddings Remain Reconstructible in HNSW Vector Databases***
  ([arXiv 2606.18497](https://arxiv.org/pdf/2606.18497)): en índices HNSW el vector *soft-deleted*
  **persiste en la capa de almacenamiento**, y una API que no devuelve registros puede significar
  *borrado* **o** *suprimido de la respuesta*. **El borrado blando no prueba nada.**
- ***Ghost Echoes: Semantic Erasure Failure in Retrieval-Backed Applications***
  ([arXiv 2608.20352](https://arxiv.org/pdf/2608.20352)): el registro borrado **deja influencia medible
  en la estructura del índice superviviente** — un *«ghost neighborhood»*.

⇒ 🔑 **Para un encargo: prometer «derecho al olvido» sobre un índice vectorial exige (a) ID de documento
y de fragmento estables guardados JUNTO a cada vector, (b) un camino de borrado que llegue del registro
origen al índice, (c) `compaction`/`VACUUM` forzado y verificado, y (d) decir por escrito que las
copias de respaldo entran en el alcance.** **Sin (c) y (d) el entregable es una captura de pantalla, no
un borrado.**

### ⚠️ Lo que los listados de «plataformas abiertas» recomiendan en este plano y **no conviene tomar**

La búsqueda mandada de plataformas verticales (`open source platform technology ERP CRM MIT Apache`)
devuelve, un pase más, **directorios y listados de terceros** cuyo campo de licencia **no coincide con
el repositorio**: Odoo aparece como LGPL-3.0, Flectra GPL-3.0, varias «todo-en-uno» AGPL-3.0 y
**Apache OFBiz** como Apache-2.0. **Para este plano ninguna es relevante** —un ERP no borra pesos— y se
anota sólo para cerrar la búsqueda mandada: **el listado no es fuente de licencia; el fichero del repo
sí.** Es la misma patología que esta KB lleva anotando desde el pase 9.

## Pase 61 (2026-12-19) — **dónde ATERRIZA la clase de apertura: en la plataforma que el cliente YA opera — y ahí DOS fuentes secundarias se contradijeron sobre la misma licencia y las DOS estaban equivocadas**

La clase de apertura no es un problema sólo de pesos: **es el mismo problema en el CRM o el ERP que
el cliente ya tiene montado**, porque es ahí donde Globant va a empotrar la capa de IA.

| Plataforma | Repo | Campo `license.spdx_id` | Lo que dice el FICHERO, leído por bytes | ★ | `pushed_at` | Qué significa para un entregable |
|---|---|---|---|---|---|---|
| **Twenty (CRM)** | [twentyhq/twenty](https://github.com/twentyhq/twenty) | `NOASSERTION` | 🥇 **`LICENSE` de 39.965 B / 6.372 palabras y es un fichero de TRES REGÍMENES**: «mostly AGPLv3», (1) ciertos ficheros bajo **licencia comercial** marcados con un comentario, (2) ciertos paquetes bajo **MIT**, más un **permiso adicional** sobre el AGPLv3 | **62.445** | **2026-12-19** | 🔴 **No se puede entregar marca blanca sin un mapa fichero a fichero.** El AGPLv3 alcanza al SaaS |
| **NocoBase (low-code)** | [nocobase/nocobase](https://github.com/nocobase/nocobase) | `NOASSERTION` | **`LICENSE.txt`** (no `LICENSE`) de **8.592 B / 1.297 palabras**, titulado **`NocoBase License Agreement`**, **fechado 2026-02-24**, de **NOCOBASE PTE. LTD. (Singapur)**, con división **Community Edition / Commercial Edition** y una mención de **Apache License 2.0 en la línea 47** | **25.311** | **2026-12-19** | ⚠️ **APAC.** Acuerdo propietario con una isla Apache dentro, **no** un repo Apache-2.0 |
| **Odoo (ERP)** | [odoo/odoo](https://github.com/odoo/odoo) | `NOASSERTION` | Núcleo LGPL/AGPL + componentes *enterprise* bajo licencia comercial separada | **56.582** | **2026-12-19** | ⚠️ El ERP que todas las listas recomiendan **también** es `NOASSERTION` |
| **ERPNext (ERP)** | [frappe/erpnext](https://github.com/frappe/erpnext) | ✅ **GPL-3.0** | Campo limpio, una sola familia | **42.278** | **2026-12-19** | ✅ **Sin capa propietaria**, pero copyleft fuerte |
| **Dolibarr (ERP/CRM)** | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | ✅ **GPL-3.0** | Campo limpio | 7.991 | **2026-12-19** | ✅ Igual que ERPNext: predecible y copyleft |
| **Krayin (CRM)** | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | ✅ **MIT** | Campo limpio | **24.380** | 2026-12-16 | 🥇 **La opción MÁS GRANDE que Globant puede personalizar y cerrar.** Laravel/PHP |
| **Atomic CRM** | [marmelab/atomic-crm](https://github.com/marmelab/atomic-crm) | ✅ **MIT** | Campo limpio | 1.514 | 2026-12-18 | 🥇 La opción MIT pequeña, React + Supabase. **EMEA (marmelab, Francia)** |

**7 filas reales, todas vivas en los últimos cuatro días.**

🥇🥇🥇 **EL HALLAZGO DE MÉTODO: DOS FUENTES SECUNDARIAS SE CONTRADIJERON SOBRE TWENTY Y LAS DOS
ESTABAN EQUIVOCADAS.** Una lo daba por **AGPL-3.0** y otra por **Business Source License 1.1**.
🔴 **`Business Source` aparece CERO veces en el fichero de 39.965 B**, y tampoco es AGPL-3.0 a secas:
es AGPLv3 **+ carve-out comercial + paquetes MIT + permiso adicional**. ⇒ 📌 **Cuando dos fuentes
secundarias discrepan, la respuesta no está en una tercera fuente: está en el fichero.** Y el motivo
de que GitHub diga `NOASSERTION` es exactamente ése — `licensee` no puede resumir tres regímenes en
un campo de una línea.

🔑 **Y el aviso de método que vale para TODA esta KB (obligación 67, y aquí PAGÓ):** en NocoBase
probé **nueve grafías** antes de concluir nada — `LICENSE` (404), `LICENSE-AGPL` (404),
`LICENSE-APACHE` (404), `LICENSE.md` (404), **`LICENSE.txt` (200)**, `COPYING` (404),
`licenses/LICENSE` (404), `LICENSE_APACHE2` (404), `NOTICE` (404). **Si me hubiera parado en la
primera, habría publicado «SIN FICHERO DE LICENCIA» sobre un repositorio de 25.311★ que SÍ tiene
licencia.** La obligación 67 existe por esto y este pase es su caso más caro hasta ahora.

### Cómo se monta la capa de IA encima, sin romper la licencia

- **Si el cliente está en Twenty o NocoBase:** la capa agéntica va **FUERA del proceso**, hablando por
  API, y el entregable de Globant es un servicio propio. Empotrar código en el repo arrastra AGPLv3
  (Twenty) o cae en el Community/Commercial de NocoBase.
- **Si está en ERPNext o Dolibarr (GPL-3.0):** el agente va como **servicio externo**; un plugin
  enlazado dentro del proceso es obra derivada.
- **Si se empieza de cero y el cliente quiere cerrar el resultado:** **Krayin (MIT, 24.380★)** o
  **Atomic CRM (MIT, 1.514★)**. Son las dos únicas de la tabla donde la marca blanca no necesita
  abogado.

## Pase 62 (2026-12-19) — **dónde ATERRIZA la instrucción de agente: no en una plataforma vertical, sino en el MONOREPO y el CI que el cliente ya opera — y ahí la unidad de cobro no es el fichero, es el CONVERSOR**

**Este plano no tiene plataforma vertical, y conviene decirlo antes que nada.** No hay un «Odoo de
las instrucciones de agente». Lo que hay es el sitio donde el fichero tiene que vivir para servir de
algo: **el repositorio del cliente y su cadena de CI.** Eso cambia la forma del encargo.

### Dónde aterriza, por plataforma que el cliente YA opera

| Plataforma que ya opera el cliente | Dónde aterriza `AGENTS.md` | Pieza abierta que lo sostiene | Licencia |
|---|---|---|---|
| **GitHub + GitHub Actions** | `AGENTS.md` en raíz + un *job* que lo valida en cada PR | [iedayan/agentmd](https://github.com/iedayan/agentmd) (1★) — parsea, valida y **ejecuta** `AGENTS.md` dentro de Actions | MIT |
| **Monorepo (Nx / Turborepo / pnpm workspaces)** | **un `AGENTS.md` por paquete, no uno en la raíz** | [dyoshikawa/rulesync](https://github.com/dyoshikawa/rulesync) (1.744★) — genera el fichero de cada fabricante por directorio | MIT |
| **Editor como superficie de trabajo (VS Code / JetBrains)** | el fichero se valida **mientras se escribe**, no en CI | [agent-sh/agnix](https://github.com/agent-sh/agnix) (524★) — es *linter* **y servidor LSP** | Apache-2.0 |
| **Pila con MCP ya desplegado** | las definiciones de herramienta MCP se validan con el mismo *linter* que las instrucciones | [hermes-labs-ai/lintlang](https://github.com/hermes-labs-ai/lintlang) (157★) | Apache-2.0 |
| **Plataforma de ingeniería con *quality gates*** | las barandillas de prosa se convierten en asertos deterministas | [itsthecsguy/ratchet](https://github.com/itsthecsguy/ratchet) (588★) | MIT |
| **NixOS / nix-darwin (flotas reproducibles)** | el *starter* ya viene *agent-ready* | [dustinlyons/nixos-config](https://github.com/dustinlyons/nixos-config) (3.661★) | BSD-3-Clause |

### 🥇 La asimetría que decide el encargo, y es contraria a la intuición del vendedor

**La intuición es vender «adoptamos el estándar».** La medición dice que eso no es un proyecto:
escribir un `AGENTS.md` cuesta una tarde y el método entero son **323 palabras sin una sola palabra
normativa** (§459). **No hay nada que implantar.**

**Lo que sí es un proyecto, con su unidad de cobro:**

1. **El CONVERSOR, porque el cliente no tiene un fichero: tiene cuatro.** `rulesync` soporta **15
   formatos de fabricante** medidos en su propio README. Un banco con Copilot en unos equipos,
   Cursor en otros y Claude Code en otros **no necesita que los fabricantes converjan; necesita una
   fuente única y un generador.** Eso es migración y gobierno de configuración, y se cobra por
   repositorio.
2. **La VALIDACIÓN EN CI, porque el fichero se pudre.** Ninguna de las piezas comprueba conformidad
   con una especificación —**no existe**— pero todas comprueban coherencia interna: comandos que ya
   no existen, rutas que se movieron, reglas que se contradicen. **En 400 repositorios eso es
   exactamente el trabajo que nadie hace y que explica por qué los agentes fallan.**
3. **La DESAMBIGUACIÓN POR PAQUETE en monorepo**, que es donde el fichero único de raíz deja de
   servir y casi nadie lo ha hecho.

### 🔴 Dos cosas que NO se le pueden prometer a un cliente, y hay que decirlas en la primera reunión

- **«Certifíquenos que nuestro `AGENTS.md` es conforme»: NO SE PUEDE.** No hay especificación, no
  hay esquema, no hay documento de conformidad — medido abriendo el repositorio canónico, donde
  `find -iname '*spec*' -o -iname '*schema*' -o -iname '*conform*'` devuelve **vacío** y el censo
  RFC 2119 del README da **0 sobre las siete palabras clave**. Lo único que se puede certificar es
  coherencia interna.
- **«Reutilicemos esta colección de reglas que está en GitHub»: NO, EN GENERAL.** El censo por clon
  da **6 de 8 colecciones SIN fichero de licencia** (`gakeez/agents_md_collection` 177★,
  `Austin1serb/agents-md` 174★, `SteinsHead/agents-md` 133★, `Da1sypetals/AGENTS.md` 120★,
  `lordon1a/agents.md` 94★, `golbin/AGENTS.md` 82★). **Las HERRAMIENTAS son 9 de 9 permisivas; el
  CONTENIDO es 75 % inutilizable.** Y el contenido es justo lo que un consultor copiaría en una
  plantilla de cliente.

⚠️ **Y la trampa inversa, que es la que de verdad muerde:** `Ischca/awesome-agents-md` aparece como
`NOASSERTION` —la señal que esta KB lleva dos pases leyendo como «licencia recortada»— **y su
fichero es CC0 1.0, es decir la concesión MÁS PERMISIVA QUE EXISTE.** Ver §461. **Descartar por
`NOASSERTION` habría tirado la única colección del censo que se puede copiar sin pedir permiso.**

## Pase 63 (2026-12-23) — **dónde ATERRIZA la densidad normativa: en el CI del cliente, y el tier de plataforma vertical está VACÍO por tercer plano consecutivo**

**No hay plataforma vertical para este plano, y es el tercer plano seguido con esa forma.** Ninguna
plataforma del catálogo de esta KB (Backstage, GitLab, Gitea, Forgejo, SonarQube, Renovate) **trae una
tabla de conformidad por especificación**: ninguna sabe, de fábrica, si el `CITATION.cff` del repo
valida, si el `security.txt` cumple el RFC 9116, o si el `robots.txt` es conforme al RFC 9309.
🔴 **`retail` 62 y 63 midieron exactamente esta forma en pagos y horarios comerciales (ningún
vertical trae la tabla de reglas por jurisdicción). Aquí el eje no es la jurisdicción sino la
ESPECIFICACIÓN, y el hueco es idéntico ⇒ es una propiedad del catálogo de plataformas, no del plano.**

### Dónde se monta de verdad, con las piezas medidas de este pase

| Capa | Pieza real | Licencia | Qué resuelve |
|---|---|---|---|
| Plataforma de desarrollo que el cliente YA opera | Backstage / GitLab / Forgejo | Apache-2.0 / MIT / MIT | El inventario de repos. **No trae conformidad.** |
| Verificación por especificación | `editorconfig-checker` + `cffconvert` + `samclarke/robots-parser` + `spaze/security-txt` | MIT / Apache-2.0 / MIT / MIT | **La capa que falta.** Cuatro binarios, cuatro planos. |
| Aserciones RFC 2119 sobre JSON | `wmfs/j2119` (vivo, 1★) o `awslabs/j2119` (parado) | MIT / Apache-2.0 | Lo único que convierte un `MUST` en prosa en una aserción ejecutable. |
| Inventario de licencias del resultado | `composer/spdx-licenses` (1.384★) + `sbom-tool/sbom-tools` (279★) | MIT / MIT | Resuelve el `NOASSERTION` **como pregunta**, no como respuesta. |

🔴 **La unidad de cobro de este plano NO es el repositorio ni el fichero: es el VERIFICADOR.** Cada
especificación necesita el suyo, no se comparten, y **cuatro de los ocho planos medidos no tienen
ninguno vivo** (`codemeta`, `llms.txt`, `AGENTS.md` y el propio MCP no tienen verificador de
conformidad con estrellas de dos cifras). Para una propuesta: lo que se vende aquí es **escribir el
verificador que no existe**, no integrar uno que sí.

⚠️ **Y la advertencia que hay que decirle al cliente antes de firmar:** de los 8 documentos canónicos,
**4 tienen CERO palabras normativas**. Prometer «conformidad con AGENTS.md», «con llms.txt», «con
CodeMeta» o «con la guía CFF» es prometer conformidad con un documento **que no obliga a nada**:
no hay criterio contra el que fallar. Se puede prometer *adopción del formato*; **no se puede
prometer conformidad**, y la diferencia es contractual.

---

## Pase 64 (2026-12-23) — **`archived` es un tercer estado que NINGUNO de los dos canales ve, y esta KB publica una plataforma congelada en 2020 como si fuera de partida**

🥇🥇🥇 **EL HALLAZGO DE VERTICALES DE ESTE PASE ES UNA ERRATA PROPIA, Y ES LA MÁS CARA DE TODAS
PORQUE AFECTA A LO QUE SE LE PROPONE A UN CLIENTE COMO PUNTO DE PARTIDA.**

Este fichero publica **`apache/ofbiz` cuatro veces** como vertical de partida (ERP/CRM). Medido hoy:

| Ruta | Canal A (`ls-remote`) | Canal B | ★ | `pushed_at` | `archived` |
|---|---|---|---|---|---|
| **`apache/ofbiz`** (la publicada 4×) | ✅ **viva** | ✅ **total=1** | 805 | **2020-04-27** | 🔴 **`True`** |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) (también publicada, 3×) | ✅ viva | ✅ total=1 | **1.189** | **2026-12-22** | `False` |

🔴 **Las dos rutas dan VERDE en los dos canales del gate de doble canal.** Una lleva **seis años y
ocho meses** sin un push y está **archivada**; la otra se actualizó **ayer**. ⇒ **El gate de doble
canal que este pase construyó NO detecta esto**, y por eso nace el tercer eje:

⇒ **`64-L6`: existencia (canal A) y presencia en el índice (canal B) son ortogonales a VIGENCIA.
Un repositorio archivado responde ✅✅ y es un callejón sin salida.** El discriminante es gratis:
`archived` viene **en la misma respuesta de `search/repositories`** que ya se está pidiendo.
**No cuesta una llamada más; cuesta leer un campo más.**

### Cuánto pesa, medido sobre muestra aleatoria declarada

| Defecto de fila publicada | Medido | Escalado a los 1.696 slugs vivos |
|---|---|---|
| Ruta transferida o muerta (A✅/B 422) | **5 / 200 = 2,5 %** | **≈ 42 rutas** |
| **Repositorio ARCHIVADO** (A✅/B✅ y aun así congelado) | **6 / 195 = 3,1 %** | **≈ 52 rutas** |
| **Total de filas con algún grado de rancidez** | **≈ 5,5 %** | **≈ 94 rutas** |

**Los seis archivados de la muestra** (ninguno marcado como tal en esta KB):
`dagger/container-use` (**4.123★**, Apache-2.0) · `Fraudmarc/fraudmarc-ce` (161★, Apache-2.0) ·
`EasyDynamics/oscal-react-library` (65★, MIT) · `GovTechSG/singpass-myinfo-oidc-helper` (32★, MIT) ·
`eclipse-basyx/basyx-pdf-to-aas` (16★, MIT) · `TheRestartProject/Fixometer` (10★, GPL-3.0).

📌 **El más caro es `dagger/container-use`: 4.123★ y archivado.** Las estrellas son un activo
HISTÓRICO; no dicen nada sobre si el proyecto sigue vivo. **Ordenar candidatos por estrellas sin
leer `archived` es exactamente cómo se recomienda un callejón sin salida a un cliente.**

### Plataformas verificadas este pase — y una corrección de licencia sobre lo que dicen los listicles

| Plataforma | Repo | Licencia (**medida**) | ★ | `pushed_at` | Capa AI que admite encima |
|---|---|---|---|---|---|
| **Huly** | [hcengineering/platform](https://github.com/hcengineering/platform) | 🔴 **EPL-2.0** — fichero de **14.197 B**, 1.ª línea `Eclipse Public License - v 2.0` | 28.380 | 2026-11-09 | Gestión de proyecto/CRM/HR todo-en-uno. Copiloto sobre issues y documentos |
| **Krayin CRM** | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | **MIT** | 24.414 | 2026-12-21 | CRM Laravel. Enriquecimiento y scoring de leads por agente |
| **Apache OFBiz** | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1.189 | **2026-12-22** | ERP/CRM/cadena de suministro. **Usar ESTA ruta, no `apache/ofbiz`** |
| **NocoBase** | [nocobase/nocobase](https://github.com/nocobase/nocobase) | ⚠️ **`NOASSERTION`** en la API — **no se promete** | 25.358 | 2026-12-23 | Constructor no-code. Vivo y muy activo, **pero la concesión no se leyó** |

🔴 **CORRECCIÓN DE LICENCIA, CONTRA LA FUENTE SECUNDARIA DE ESTE MISMO PASE.** La búsqueda global
devolvió literalmente que *«Huly Platform is listed as fully open-source under the Apache License
2.0»*. **Es FALSO, y se refuta con los bytes:** el fichero es **EPL-2.0**, 14.197 B, y la primera
línea lo dice. **La diferencia es contractual, no cosmética:** EPL-2.0 es copyleft débil con
obligación de publicar el fuente modificado y cláusula de patentes; **Apache-2.0 no obliga a eso.**
Prometerle a un cliente «Huly es Apache-2.0, lo forkeamos y lo cerramos» es prometer algo que
**la licencia no concede.**

⚠️ **AGPL-3.0 descartada deliberadamente, no omitida:** `espocrm/espocrm` (3.749★, muy vivo) es un CRM
excelente y **queda fuera de las filas usables** porque AGPL-3.0 obliga a liberar el fuente también
en uso como servicio de red. **Se nombra para que nadie lo «descubra» dentro de tres pases como si
fuera un hueco.** Lo mismo con `Dolibarr/dolibarr` (GPL-3.0, 8.001★).


## Pase 65 (2026-12-24) — **dónde ATERRIZA la ceguera de índice: en el INVENTARIO de rutas que el cliente ya publicó — y el tier de plataforma vertical se LLENA, por primera vez en cuatro planos, con un organismo público de APAC**

### El tier vertical deja de estar vacío: **AI Verify Foundation (Singapur)**

Los pases 62, 63 y 64 declararon el tier de plataforma vertical **VACÍO**. Este plano lo llena, y con
una pieza que esta KB **nunca había registrado**:

| Plataforma | Repo | ★ | Concesión | `pushed_at` |
|---|---|---|---|---|
| **AI Verify** (marco de testeo de gobernanza) | [`aiverify-foundation/aiverify`](https://github.com/aiverify-foundation/aiverify) | 118 | **Apache-2.0** | 2026-11-03 |
| **Moonshot** (testeo de LLM: red-teaming + benchmarks) | [`aiverify-foundation/moonshot`](https://github.com/aiverify-foundation/moonshot) | 374 | **Apache-2.0** | 2026-06-10 |
| **Moonshot Data** (conjuntos y recetas de evaluación) | [`aiverify-foundation/moonshot-data`](https://github.com/aiverify-foundation/moonshot-data) | 48 | **Apache-2.0** | 2026-02-05 |
| **Evals Toolkit** | [`aiverify-foundation/aiverify-evals-toolkit`](https://github.com/aiverify-foundation/aiverify-evals-toolkit) | 18 | **Apache-2.0** | **2026-12-23** |

**Censo del dueño: `user:aiverify-foundation` = 11 repos, y los medidos son Apache-2.0.**
**Apariciones previas de `aiverify` en esta KB: CERO.**

🔴 **Y eso es una ERRATA GRAVE sobre el pase 64, no un hallazgo neutro.** El pase 64 publicó
`singapore ai governance testing` = **0** como *«la única medición propia del párrafo APAC»*. Este pase
**reproduce ese mismo cero** (sigue siendo 0, medido hoy) **y demuestra que el cero era del TÉRMINO,
no del mundo**: el organismo de gobernanza de IA de Singapur mantiene 11 repos, uno empujado **ayer**.
⇒ **`65-L5`: un cero de búsqueda libre no se publica como cobertura regional hasta haber probado el
CENSO DE DUEÑO.** `user:<organismo>` cuesta **una** petición y habría evitado cuatro pases de cero.

### Dónde aterriza de verdad: el inventario de rutas del cliente

Una plataforma vertical no es el aterrizaje de este plano. El aterrizaje es **el inventario de
dependencias y enlaces que el cliente ya publica** en su documentación, sus `README`, sus
`AGENTS.md` y sus catálogos internos. Lo que este pase mide sobre **su propia KB** se traslada
directamente:

| hallazgo medido aquí | qué significa en el repositorio de un cliente |
|---|---|
| **4,50 %** de rutas publicadas están **archivadas** | 1 de cada 22 dependencias documentadas ya no se mantiene |
| **23,0 %** sin concesión legible por API | casi un cuarto del inventario no se puede despachar con un badge |
| **81,82 %** de los «muertos» están **vivos** | **un barrido con un solo canal produce un informe de bajas FALSO** |

⚠ **Lo que NO conviene tomar de este plano:** `microsoft/autogen` (62.042★) **está archivado y es
`CC-BY-4.0`**; `mistralai/mistral-inference` y `tensorzero/tensorzero` están **archivados** pese a
pushes de 2026; `meta-llama/llama3` está archivado **y** en `NOASSERTION`. **Se nombran para que nadie
los «descubra» dentro de tres pases como si fueran de partida.** Lo mismo con `matrix-org/synapse`
(Apache-2.0, 12.085★): archivado desde **2024-04-26**, su continuación vive en otra organización.

## Pase 66 (2026-12-24) — **dónde ATERRIZA el alias: en el `package.json` del cliente — y el tier de plataforma vertical se llena con DOS piezas MIT reales, no con las que los listados recomiendan**

**El plano del alias no es una curiosidad de catálogo: aterriza en el fichero de dependencias.** Una ruta
rancia sigue funcionando —GitHub redirige los `git clone` indefinidamente— **hasta que el dueño retira el
redirect o reutiliza el nombre viejo**. Mientras tanto: los avisos de seguridad llegan al nombre NUEVO, el
`repo:` de cualquier auditoría devuelve 422, y **el inventario del cliente dice «no encontrado» sobre algo que
está vivo**. Es la forma más barata de que un informe de dependencias mienta.

### Plataformas verticales verificadas en este pase (licencia leída en BYTES, no del campo del índice)

| Plataforma | Repo canónico | ★ | Licencia real | Veredicto para el estudio |
|---|---|---|---|---|
| **Krayin CRM** | [krayin/laravel-crm](https://github.com/krayin/laravel-crm) | 24.417 | **MIT** (campo y repo concuerdan) | ✅ **La más limpia del tier.** CRM Laravel, MIT sin cláusulas: se puede customizar y entregar sin conversación jurídica |
| **Apache OFBiz** | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | 1.190 | **Apache-2.0** | ✅ ERP+CRM+SCM en un solo marco, con patente expresa. Pocas estrellas para su alcance: es viejo y es de fundación, no de moda |
| **ERPNext** | [frappe/erpnext](https://github.com/frappe/erpnext) | 42.430 | **GPL-3.0** | ⚠️ Real y vivo, pero **copyleft fuerte**: sirve de base desplegada, no de código a vendorizar |
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | 56.652 | campo **NOASSERTION**; `LICENSE` **43.529 B** remite a un fichero `COPYRIGHT` aparte | ⚠️ **La concesión NO está en el `LICENSE`**: hay que leer dos ficheros antes de prometer nada |
| **Huly** | [hcengineering/platform](https://github.com/hcengineering/platform) | 28.384 | **EPL-2.0** (14.197 B) | ⚠️ **Los listados la publican como Apache-2.0 y es FALSO** |
| **Twenty** | [twentyhq/twenty](https://github.com/twentyhq/twenty) | 62.662 | **AGPL-3.0 «mostly»** (39.965 B) | 🔴 **Ficheros marcados `/* @license Enterprise */` están bajo licencia COMERCIAL.** Grep obligatorio |
| **NocoBase** | [nocobase/nocobase](https://github.com/nocobase/nocobase) | 25.369 | campo **NOASSERTION**; existe **`LICENSE-APACHE.txt`** (11.358 B) | ⚠️ El campo calla porque hay **varios** ficheros de licencia, no porque falte |
| **EspoCRM** | [espocrm/espocrm](https://github.com/espocrm/espocrm) | 3.750 | **AGPL-3.0** | ⚠️ AGPL: cuidado con el despliegue en red como servicio |
| **Dolibarr** | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | 8.009 | **GPL-3.0** | ⚠️ ERP/CRM maduro, copyleft fuerte |

🥇 **`66-R3` — el patrón que ordena esta tabla: en el tier vertical, `NOASSERTION` casi nunca significa «sin
licencia»; significa «la concesión no cabe en un campo».** Tres de los nueve lo son, y en los tres el motivo es
distinto: **Odoo la parte en dos ficheros, NocoBase tiene varios ficheros de licencia, y Twenty mete una
licencia comercial DENTRO del fichero de la libre.** **Un gate que lea sólo el campo del índice marca los tres
igual, y los tres necesitan decisiones distintas.**

### Cómo customizar con AI encima, sin romper la licencia

- **Krayin (MIT) y OFBiz (Apache-2.0)** son las dos únicas de la tabla donde el código del estudio **puede
  mantenerse cerrado** si el cliente lo exige. **Empezar siempre por aquí.**
- **ERPNext / Dolibarr / EspoCRM (GPL/AGPL):** poner la IA **al lado**, no dentro — un servicio aparte que
  hable por API. Así el copyleft no alcanza al código del estudio.
- **Twenty:** antes de cualquier presupuesto, `grep -rn '@license Enterprise'` y contar. **Lo que salga está
  fuera del AGPL.**
- **En los tres `NOASSERTION`:** fijar un commit y leer el fichero de concesión **por el canal `git`**, que es
  el único que esta sesión tiene abierto (`gh api repos/{owner}/{repo}` lleva 32 pases dando 403).
