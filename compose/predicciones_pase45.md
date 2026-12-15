# Predicciones selladas — pase 45 (`technology`)

**Sellado:** 2026-12-15, ANTES de la primera `WebSearch`, ANTES de medir **un solo commit**,
ANTES de abrir **una sola licencia por bytes**, ANTES de **cualquier medición regional** y
ANTES de tocar la **variable dependiente** de la nominación (la vitalidad de los espacios
hermanos). La variable **independiente** — el SUFIJO — sí está medida y congelada aquí
abajo, por obligación 1.

## Qué SÍ sabía al sellar (obligación 1 — medir la variable independiente antes de sellar)

**Censo de nombre**, canal declarado `search/repositories q=ocsf sort=stars order=desc`,
**unidad = REPOSITORIOS**: `total_count = 589`, cabeza leída de **300**. De ahí salen los
dueños institucionales del plano con ≥20★ y **un solo espacio sufijado: `aws-samples`**.

**Censo de código**, canal declarado `search/code`, **unidad = FICHEROS** (⚠️ NO
conmensurable con la anterior): `ocsf.io/schema` = **639 ficheros**, `ocsf_schema` = **564**,
`"ocsf"` entrecomillado = **56**.

**La cohorte de espacios hermanos, congelada (variable independiente):** existencia y tipo
leídos por `search/users` con igualdad exacta de `login`, antes de este sello:

- **`-samples` (4 dueños):** `aws-samples` (Org), `SAP-samples` (Org), `Azure-Samples` (Org),
  `oracle-samples` (Org).
- **`-labs` (5 dueños):** `awslabs` (Org), `azure-labs` (Org), `oracle-labs` (Org),
  `mongodb-labs` (Org), `google-labs` (**User**).
- **`-archive` (5 dueños):** `SAP-archive` (Org), `docker-archive` (Org), `googlearchive`
  (Org), `microsoftarchive` (Org), `elastic-archive` (**User**).
- **Por debajo del umbral, declarados y EXCLUIDOS del contraste:** `-solutions`
  (`aws-solutions`, 1), `-docs` (`SAP-docs`, 1), `-library` (`docker-library`, 1).
- **Ausentes y comprobados como ausentes:** `aws-archive`, `Azure-Archive`,
  `microsoft-labs`, `mongodb-archive`, `splunk-archive`, `ibm-archive`.

⇒ 🟢 **La rama (a) de la nominación QUEDA SATISFECHA ANTES DEL SELLO: 3 sufijos con ≥2
dueños cada uno (4 · 5 · 5).** La pregunta **es respondible**, y eso no es una predicción:
está medido.

⚠️ **Hallazgo de la variable independiente, declarado aquí para que NO se lea como
predicción acertada:** **2 de los 14 espacios sufijados (`google-labs`, `elastic-archive`)
devuelven `type = User`, no `Organization`.** El sufijo NO está bajo control del dueño de
la marca. Lo que NO sé al sellar es si esas dos cuentas pertenecen de hecho a Google y a
Elastic, ni si tienen contenido.

⚠️ **Confusión declarada antes de medir (obligación 7 / rama (g)):** sé por conocimiento
previo que AWS, Microsoft, Google, SAP, Oracle y Docker operan varios espacios, y que
`-archive` *suena* a muerto. **Eso contamina mi predicción a favor de (H1) y lo digo aquí.**

## Plano (declarado antes de medir)

**OCSF — Open Cybersecurity Schema Framework** (esquema abierto de telemetría de
seguridad; origen AWS + Splunk, hoy bajo la Linux Foundation; consumido por *security data
lakes*). **Censo de virginidad hecho ANTES de elegirlo**, sobre TODO el repo excepto
`.git`: `OCSF` = **0**, `Open Cybersecurity` = **0**, `ocsf-schema` = **0**, `Zscaler` = 0,
`Splunk` = 2, `CrowdStrike` = 1. **Planos descartados POR MEDICIÓN, no por gusto:** `MCP`
= 626, `OSCAL` = 205, `RPKI` = 170, `SBOM` = 168, `C2PA` = 133, `SPDX` = 128, `WebAuthn`
= 120, `Keycloak` = 88, `CSAF` = 63, `robots` = 60, `PQC` = 58, `purl`/`CycloneDX` = 56,
`DMARC` = 55, `VEX` = 54, `WCAG` = 40, `FIDO` = 37.

## Caja, unidad, numerador y orden — DECLARADOS ANTES DE CONTAR (obligaciones 26 y 2)

- **Caja:** por cada espacio de la cohorte, `search/repositories q="user:<login>"
  sort=stars order=desc`, y de ahí **los N = 5 primeros por estrellas**. N y orden
  declarados aquí, no después.
- **Unidad de la variable dependiente:** **DÍAS DESDE EL ÚLTIMO COMMIT**, al 2026-12-15.
- **Estadístico de agregación:** **MEDIANA**, nunca media (obligación: no promediar).
- **Canal de la vitalidad:** `git clone --filter=blob:none --no-checkout --depth 1` +
  `git log -1 --format=%cI`, y **la rama se nombra con `git ls-remote --symref`**
  (obligación 29: toda afirmación de vitalidad declara su `ref`). **NUNCA `pushed_at`**,
  que el pase 44 midió divergente hasta 1.046 días.
- **Prohibido por la rama (c):** leer el dialecto de un README, de una insignia o de la
  descripción del repositorio. Sólo canal `git` y tipo de cuenta.
- **Numerador de «qué fracción del plano emite la señal»:** **DUEÑOS INSTITUCIONALES del
  plano OCSF**, no repositorios. Declarado aquí porque el pase 44 demostró que olvidarlo
  cambia la respuesta de mayoría a minoría.

## Predicciones

**`P45-1` — (H2).** Los dialectos son **pocos y NO separables**: los mismos sufijos
aparecerán con comportamientos opuestos, y la política correcta será **«el sufijo no se lee
nunca solo»**. Apuesto contra (H1) y contra (H3).

**`P45-2` — el sufijo `-archive` será el ÚNICO con señal fuerte.** Mediana de días desde el
último commit **> 1.500 días** en `-archive`, y **< 400 días** en `-samples`. Si `-labs`
cae en medio sin separarse de ninguno, (H1) muere por el eslabón `-labs`.

**`P45-3` — LA CELDA VACÍA SE LLENA.** Predigo que **aparece al menos un repositorio en un
espacio `-archive` con commits posteriores a su archivado**, ⇒ el sufijo queda refutado
como predictor suficiente. (Si NO aparece, eso **no** prueba (H1); así está pre-declarado.)

**`P45-4` — `-labs` es el sufijo más heterogéneo**: dentro de un mismo sufijo habrá una
distancia de **≥ 10×** entre el espacio más vivo y el más muerto, medida en días.

**`P45-5` — la fracción del plano que emite la señal es MINORÍA aplastante.** De los dueños
institucionales de OCSF (≥20★), **≤ 15 %** lleva alguno de los 3 sufijos. Con numerador
declarado: dueños, no repos.

**`P45-6` — al menos una de las 2 cuentas `User` sufijadas NO pertenece a la marca que su
nombre invoca**, o está vacía. Si pertenece y está llena, me equivoco y lo diré.

**`P45-7` — región.** LATAM = **0 dueños institucionales** en el plano OCSF (denominador: los
dueños con ≥20★ del censo de nombre). Norteamérica domina por ser el plano de origen AWS +
Splunk. APAC aparecerá sólo como consumidor, no como emisor de esquema.

**`P45-8` — ruido.** El token `OCSF` tendrá **≥ 40 %** de ruido en su cabeza, por repos de
estudiante y por homografía; y predigo **al menos un significado no-seguridad** del token.

**`P45-9` — licencias.** Los `NOASSERTION` del plano (`opencybersecurityalliance/stix-shifter`,
`ocsf/examples`) **NO significarán «sin licencia»** al abrirlos por bytes; al menos uno será
una licencia permisiva real. Y los Apache-2.0 del plano **no serán todos byte-idénticos**.

**`P45-10` — ningún host primario, vigésimo cuarto pase.** No se descargará ni un esquema
OCSF normativo desde un host de la Linux Foundation; la mitad normativa será SECUNDARIA.

## Ramas indecidibles, pre-declaradas (heredadas de §305 y no reescritas)

**(a)** Satisfecha ANTES del sello (3 sufijos, 4·5·5 dueños). Si al medir un sufijo se
quedara sin contenido medible, **se dice y no se cae a (H3) por defecto**.
**(b)** Obligaciones 3 y 18: **medir si coexistieron** y **si la raíz es compartida**
(`rev-list --max-parents=0`, que por obligación 30 es un CONJUNTO). Un repo mudado entre
espacios hermanos falsearía toda agrupación por sufijo.
**(d)** Celda vacía nombrada: ver `P45-3`.
**(e)** Por región, nunca promediado, **y tampoco dentro de una región**.
**(f)** Canal, unidad, numerador y orden: declarados arriba.
**(g)** Si una sola persona explica un dialecto entero, **es un individuo y se dice**.
**(h)** Sin host primario ⇒ canal `git`, primario y suficiente para ESTA pregunta.
**(i)** Toda ausencia con denominador y unidad. La puerta lo comprueba como código.
**(j)** 🔴 **La trampa que §305 me nombra: NO CONFUNDIR MI PROPIA ANOTACIÓN CON UNA
MEDICIÓN.** Que `-labs` «signifique experimental» es lectura mía. Aquí el sufijo es
**variable independiente observable** (una subcadena del `login`) y el dialecto es
**vitalidad medida por `git`**. Si la separación no se sostiene, son anécdotas y se dice.
**(k)** `OCSF` son 4 letras y `TUF` 3: **el límite de palabra va declarado ANTES** —
`grep -riowE` con `-w`, nunca subcadena laxa.
