---
industry: technology
region: Global
updated: 2026-12-19
---

# Sobre sellado — pase 59 (technology)

**Sellado ANTES de la primera búsqueda web y de la primera llamada a la API de GitHub.**
Frontmatter incluido para que el hash lo cubra (mejora del pase 54, mantenida en 57 y 58).
**Idioma declarado (obligación 60): castellano**, medido en el repo en código
(`agents/top.md`, `intel/trends.md` abren en castellano) — **no heredado del encargo**, que está
en inglés.

⚠️ **El pase 58 NO dejó nominación para el 59: nominó a `education` (§431).** Lo digo por delante —
el plano de hoy **lo elijo yo** y la carga de probar la virginidad es mía. Se ejecutó **antes** de
sellar y queda abajo con sus cifras.

⚠️ **Número de pase MEDIDO, no heredado:** el repo cierra en `pase 58` (`451fbee`, `## Pase 58` al pie
de `agents/top.md`, `intel/trends.md` hasta `## 431.`). `rotation.json` de `globant-kb` decía
`next: 7` / `last_industry: travel`. **Soy el 59.**

## El plano elegido: LA TRANSFORMACIÓN AUTOMÁTICA Y DETERMINISTA DE CÓDIGO A ESCALA

No el agente que reescribe (ya en la KB: `Legacy-Modernization-Agents`, receta 22), ni el
transpilador de COBOL (ya medido: GnuCOBOL, opensourcecobol4j, TypeCobol), sino **la capa que
aplica un cambio mecánico y repetible a un millón de líneas**: la receta de reescritura sobre AST,
el *codemod*, el motor de búsqueda-y-reemplazo estructural.

Es el plano que sostiene el negocio declarado de un estudio de modernización: **«subimos tu parque
de Java 8 a Java 21», «te sacamos de la librería X»**. El arco 53–58 midió **actos de autoridad** y
el 58 midió **si el modelo corre**. Hoy mido **la herramienta con la que se cobra el encargo**.

### El sesgo de método que vengo a corregir, y por qué aquí

§431 dejó una ley candidata y la mandó a `education`: *pre-declarar una clase como AUSENTE ha
fallado 3 de 3 veces (pases 55, 57, 58), y lo que llamé «ausencia» era siempre
**descapitalización***. La ley propuesta: **cuando quien paga la prueba es el mismo que vende lo
probado, la clase existe y está financiada; cuando el beneficiario es un tercero difuso, existe y
está descapitalizada.**

**Este plano la parte en dos mitades limpias y por eso se puede falsar aquí, no sólo en
`education`:**
- **LA TRANSFORMACIÓN** — la vende un fabricante (hay empresa detrás del motor de recetas) ⇒ la ley
  predice **financiada**.
- **LA PRUEBA DE QUE LA TRANSFORMACIÓN NO CAMBIÓ EL COMPORTAMIENTO** — el beneficiario es el
  comprador futuro del sistema migrado, nadie la vende ⇒ la ley predice **existe y
  descapitalizada**.

📌 **Y acato la lección de 3 de 3: NO pre-declaro ausente la clase de verificación.** La predigo
**presente y descapitalizada**, con cota numérica para que el fallo se pueda cobrar.

### Virginidad probada EN CÓDIGO antes de sellar (obligaciones 36 y 65)

Censo con **límite de palabra y SENSIBLE A CASO** sobre los **33** `.md` del repo:
`OpenRewrite` **0** · `Moderne` **0** · `codemod` **0** · `jscodeshift` **0** · `ast-grep` **0** ·
`Comby` **0** · `Coccinelle` **0** · `Spoon` **0** · `Rector` **0** · `LibCST` **0** ·
`ts-morph` **0** · `Refaster` **0** · `Error Prone` **0** · `Bowler` **0** · `Sourcegraph` **0** ·
`SWC` **0** · `OpenJDK` **0**. **17 de 20 en cero.**
**NO vírgenes, y por eso la frontera se declara en vez de esconderse:** `tree-sitter` **9**,
`Semgrep` **2**, `Babel` **1**.
**Vecinos del plano, NO vírgenes ⇒ FRONTERA:** `COBOL` **75** · `mainframe` **27** ·
`modernization` **21** · `GnuCOBOL` **9** · `transpilador` **6** · `refactor` **4**.

🔴 **Obligación 65 (virginidad contra el pase INMEDIATAMENTE anterior): el 58 midió
`portabilidad entre silicios` (CUDA/ROCm/SYCL). Hoy mido `reescritura de código fuente`. Comparten
la palabra «compilador» y NADA más: el 58 compila un GRAFO DE TENSORES a un acelerador, el 59
reescribe TEXTO FUENTE a texto fuente.** Se declara el roce y se nombra la diferencia.

⚠️ **Y la lección de `travel` 80 se aplica sin que nadie la pida: el término cabecera se prueba
CONTRA LOS DOS SENTIDOS, no sólo contra cero.** El otro sentido de «migrar código» —el agente LLM
que reescribe— **YA ESTÁ EN LA KB** (`Azure-Samples/Legacy-Modernization-Agents`, MIT, 234★,
`README.md:81`; receta 22). **Por eso el plano de hoy se define por el adjetivo DETERMINISTA, y el
pase se obliga a medir la relación entre las dos mitades en vez de fingir que la otra no existe.**

## Predicciones falsables

Cada una con su cadena de consulta literal (obligación 59), y los cocientes con **las dos** cadenas
(obligación 63). Representantes **pre-declarados aquí** y se respetan al cobrar (la rotura del 58 se
declaró limpia precisamente por no reelegirlos).

- **`59-P1`** — `codemod in:name` **>** `openrewrite in:name`. Mecanismo: el primero es un
  **sustantivo común** y el segundo un **nombre de producto**. Cota: razón **> 3×**.
- **`59-P2`** — **la cabeza del plano por estrellas NO será un reescritor, será un ANALIZADOR**
  (`semgrep` o `ast-grep`). Mecanismo: el análisis se vende como **seguridad** y la reescritura no
  se vende sola. Representante del reescritor: `openrewrite/rewrite`. Representante del
  analizador: `semgrep/semgrep`.
- **`59-P3`** — 🥇 **LA PRUEBA DE LA LEY.** La clase de **verificación de equivalencia tras
  refactor** **EXISTE** (no la declaro ausente) y su cabeza tiene **< 10 %** de las estrellas de la
  cabeza del reescritor. Si tiene más, **la ley de §431 queda refutada en este plano**.
- **`59-P4`** — la mitad determinista es **Apache-2.0 dominante** (> 50 % de las filas permisivas) y
  **al menos UNA pieza central es copyleft fuerte**. Mecanismo: el motor nacido en kernel/academia
  europea arrastra GPL. **Segundo artefacto jurídico específicamente EMEA de esta KB tras
  TypeCobol (CeCILL-C).**
- **`59-P5`** — concentración de dueño (obligación 62) **> 0,70** filas/dueños, es decir **MÁS
  concentrada que el 0,70 del pase 58**. Mecanismo: el espacio de nombres del fabricante publica
  muchas piezas del mismo plano.
- **`59-P6`** — **al menos DOS términos cabecera son inmedibles por subcadena.** Pre-declaro los
  candidatos: `Spoon` (cubertería), `Rector` (cargo académico), `Bowler` (bolos/sombrero),
  `SWC` (siglas colisionadas), `Comby` (nombre propio corto).
- **`59-P7`** — regiones: **APAC por debajo de EMEA** en este plano (es un plano de Java
  empresarial y de academia europea), y 🔴 **LATAM NO ES CERO** — octava vez que lo predigo así
  tras siete aciertos consecutivos. Si LATAM da cero, **se publica el cero**.
- **`59-P8`** — `gh api repos/{owner}/{repo}` **sigue bloqueado** por el alcance de la sesión y el
  sustituto que funciona sigue siendo `search/repositories` con `repo:` (`G58-2`).
- **`59-P9`** — **RESTRICCIÓN DE ORDEN, que el 58 rompió tras seis pases.** Orden pre-declarado de
  censos `in:name`: `codemod` **>** `ast-grep` **>** `openrewrite` **>** `comby`.

## Instrumentos: lo que YA SÉ que está roto, dicho antes de usarlo

1. 🔴 **`curl -sI` NO sirve para probar existencia**: el proxy devuelve
   `HTTP/1.1 200 Connection Established` para un repositorio inexistente (`travel` 80, §595).
   **El encargo pide `curl -sI` y el encargo está equivocado en este entorno.** Se usa
   **`git ls-remote`**, que sí discrimina, y **se declara la desviación en vez de obedecer y
   publicar repos muertos como vivos.**
2. 🔴 **`repos/{owner}/{repo}` bloqueado** (16 denegaciones en una tanda del 58) ⇒ `search/repositories`.
3. ⚠️ **`language:` se ignora en silencio** (§427) ⇒ **obligación 66**: todo total filtrado se
   compara contra su total sin filtrar.
4. ⚠️ **Ausencia de fichero de licencia se publica con la LISTA DE NOMBRES probados** (obligación 67).
5. ⚠️ **Dos nombres con la misma `HEAD` son el mismo repositorio** (obligación 68).

## Contadores, medidos y no heredados

- **Serie de ruido:** `rotation.json` dice `technology` = **241** y **sigue siendo falso**; el 58
  midió **#254** como máximo real y gastó **#255–#260**. **Este pase abre en #261.**
- **`noise_series_next` = 400 se deja INTACTO** (10.ª pasada consecutiva de la flota).
- **Numeración global de `intel/trends.md`:** el 58 cerró en **431** ⇒ abro en **432**.
- **`compose/patterns.md`:** última `## Receta` = **135**, último `## Patrón` = **57** ⇒ abro en
  **136** y **58**.
- **Controles negativos inventados, nombrados aquí y escritos SIEMPRE SIN URL** (la auditoría del 58
  cazó un control propio escrito CON URL y lo corrigió): `control-inventado-59a`,
  `reescritor-que-no-existe-59b`, `equivalencia-fantasma-59c`.

**Compromiso de cierre:** el marcador se publica con **aciertos, parciales, fallos y NO EJECUTADAS
por separado**, y un fallo se dice **fallo**, no se reinterpreta eligiendo otro representante.
