# Predicciones selladas — pase 47 (`technology`)

**Sellado:** 2026-12-15, **ANTES de la primera `WebSearch`**, ANTES del primer
`search/repositories`, ANTES del primer `search/code`, ANTES de medir **un solo commit**,
**una sola fecha**, **una sola licencia por bytes** y ANTES de **cualquier medición
regional**. Lo único medido antes de este sello es (i) la **virginidad del plano** por
conteo de tokens sobre los 46 pases previos y (ii) las **convenciones estructurales** de
esta KB (numeración, anclas, frontmatter). Ambas quedan congeladas aquí abajo y **NO se
pueden leer como aciertos** (obligación 1).

**Nominación que se responde:** §328 — *cuando un instrumento falla SIEMPRE EN EL MISMO
SENTIDO, ¿es eso una propiedad del INSTRUMENTO o de LO MEDIDO?* **Nombra la ley, no el
ejemplo**, así que el plano se elige libre y por medición.

**Plano elegido:** **RAN abierta y nube de telco** — O-RAN Alliance / O-RAN Software
Community, Nephio, Sylva, Anuket, TM Forum Open APIs, SMO/RIC y xApps/rApps.

**Virginidad del plano, MEDIDA antes de elegirlo** (`grep -roiF` sobre los 46 pases):
`O-RAN` = **0** · `Open RAN` = **0** · `Nephio` = **0** · `TM Forum` = **0** · `Sylva` = **0** ·
`Anuket` = **0** · `TMF6` = **0** · `Thread Group` = **0** · `802.1AR` = **0** ·
`Asset Administration Shell` = **0** · `eCl@ss` = **0** · `OpenUSD` = **0** · `glTF` = **0**.
**Descartados por contaminación medida:** `Data Act` = 33 · `Sigstore` = 28 ·
`OpenTelemetry` = 27 · `SLSA` = 24 · `in-toto` = 23 · `liboqs` = 16 · `ML-KEM` = 12 ·
`post-quantum` = 8 · `2023/2854` = 7.
🔴 **Accesibilidad descartada POR MEDICIÓN, no por desinterés:** `WCAG` = 47 ·
`accesibilidad` = 34 · `a11y` = 26 · `accessibility` = 24 · `EAA` = 17 · `axe-core` = 16 ·
`pa11y` = 16 · `301 549` = 9 — el plano que mejor encajaba con la pregunta **ya estaba
tocado**, y se dice.

⚠️ **DOS ARTEFACTOS DE SUBCADENA DECLARADOS DE ANTEMANO** (obligación 35): `DICE` = **823**
y `AAS` = **64** **no miden nada en esta KB**: casan dentro de `ínDICE`/`inDICE` y dentro de
`clAASe`-tipo y siglas sueltas. **No se usan como censo y se dice por qué.**
⚠️ **Y UNA TERCERA, PREDICHA ANTES DE CENSAR** (ver P9): `oran` como subcadena debe casar
dentro de formas verbales españolas en `-oran` (`colaboran`, `mejoran`, `valoran`) y dentro
de `Orán`. **Por eso el censo del plano NO se hará con `oran` sino con `o-ran` y con
`openran`/`open ran` con límite de palabra declarado.**

## Canal, unidad, numerador, denominador Y SIGNO ESPERADO — DECLARADOS ANTES DE CONTAR (rama (f) de §328)

- **Canal de verdad-terreno (ground truth):** `git` sobre **historia COMPLETA**.
  🔴 **`--depth` PROHIBIDO para la verdad-terreno y así se declara** (rama (c) + obligación
  33). Los clones son `--filter=blob:none --no-checkout`, **ninguno superficial**.
- **`--depth=1` SÍ se ejecuta, pero como OBJETO DE ESTUDIO, nunca como fuente.** Es el
  instrumento I1, y su error se mide CONTRA la historia completa del mismo repositorio.
- **Unidad de cada instrumento, declarada una por una** (obligación: ninguna razón entre dos
  censos sin la unidad de cada uno):
  - **I1 `--depth=1`** → unidad **COMMITS** (`rev-list --count HEAD`).
  - **I2 cabeza de búsqueda (`head` de 20/30)** → unidad **REPOSITORIOS**.
  - **I3 censo de NOMBRE vs. censo de CÓDIGO** → ⚠️ **unidades NO conmensurables**:
    `search/repositories` cuenta **REPOSITORIOS**, `search/code` cuenta **FICHEROS**. La
    razón entre ambos se publica **con las dos unidades escritas** o no se publica.
  - **I4 `pushed_at` de la API** → unidad **DÍAS** contra `git log -1 --format=%cI`.
  - **I5 etiqueta de licencia (nombre/API)** → unidad **REPOSITORIOS mal clasificados**
    contra lectura por BYTES (`ls-tree` + `cat-file`).
  - **I6 estrellas como proxy de actividad** → unidad **COMMITS** (correlación ρ).
  - **I7 `grep` de familia de licencia por alternación** → unidad **REPOSITORIOS**
    mal clasificados contra precedencia de CLÁUSULA.
- **Cohorte (rama (b) + (d)): REGLA declarada ahora, MIEMBROS medidos después** — por tanto
  **la pertenencia NO es una predicción**. Regla: repositorios alcanzables por el canal
  `git` cuyo dueño sea una organización del plano (`o-ran-sc`, `nephio-project`,
  `tmforum-apis` y las que el censo revele), **con ≥1 commit**, rama por defecto resuelta
  por `git ls-remote --symref`. **Cohorte temporal declarada: se exige que los repos
  comparados COEXISTAN** (obligación 3 aplicada a sí misma, rama (b)).
- 🔴 **SIGNO ESPERADO DE CADA INSTRUMENTO, DECLARADO ANTES DE MEDIR** — esto es el objeto
  mismo de la nominación y es lo que esta vez se puede refutar:

| Instr. | Qué sustituye | Signo esperado | Por qué (mecanismo declarado) |
|---|---|---|---|
| I1 `--depth=1` | historia completa | **NEGATIVO** (infravalora) | truncar es unilateral por construcción |
| I2 cabeza 20/30 | población exhausta | **NEGATIVO** (infravalora) | ídem |
| I3 nombre vs. código | contenido real | **NEGATIVO** del censo de NOMBRE | el nombre no ve el fichero |
| I4 `pushed_at` | último commit | **POSITIVO** (sobrevalora vida) | `pushed_at` se mueve con refs que no son commits |
| I5 etiqueta de licencia | licencia por bytes | **POSITIVO** en «hay licencia» | la etiqueta rellena donde no hay fichero |
| I6 estrellas | actividad | **indeterminado, se declara así** | popularidad y trabajo no comparten causa |
| I7 `grep` alternación | familia real | **POSITIVO en falsos PROPIETARIOS** | BSD-3 contiene «All rights reserved» |

## Las predicciones (numeradas, refutables, con falsador explícito)

**P1 — LA CENTRAL, Y LA QUE MÁS QUIERO VER CAER.** Ninguna de (H1), (H2) ni (H3) describirá
lo medido. **Predigo un CUARTO término: el signo no es del instrumento NI de lo medido, es de
la RELACIÓN instrumento↔magnitud, y se parte en DOS FAMILIAS con signos OPUESTOS:**
**instrumentos de TRUNCAMIENTO** (I1, I2, I3) **infravaloran SIEMPRE**, e **instrumentos de
SUSTITUCIÓN POR PROXY** (I4, I5) **sobrevaloran SIEMPRE**. Si es cierto, (H1) acierta el
«siempre» y falla el «uno solo»: hay **dos** signos, cada uno constante dentro de su familia.
**Falsador:** un instrumento de truncamiento que sobrevalore, o uno de proxy que infravalore,
**en un solo repositorio de la cohorte**. ⚠️ **Y la trampa (j) aplicada a mí mismo: si mi test
de P1 se supera, eso NO prueba P1 — hay que comprobar que la variable que mide el test está
bien medida.**

**P2 — I1.** `--depth=1` dará **1 commit** donde la historia completa dé el total, en el
**100 %** de los repos con >1 commit, **sin una sola excepción de signo**. Error relativo
mediano **> 95 %**. **Predigo además ≥1 repo con error EXACTAMENTE 0** (los de 1 commit) ⇒
**«siempre el mismo sentido» hay que enunciarlo como «NUNCA EL SENTIDO CONTRARIO, a veces
cero»**, que no es lo mismo y es lo que un cliente necesita.

**P3 — I4.** `pushed_at` ≥ último commit real en el **100 %** de la cohorte, **estrictamente
mayor en ≥ 30 %**, y **≥1 repo con diferencia > 180 días**. **Falsador:** un solo
`pushed_at` ANTERIOR al último commit de la rama por defecto.

**P4 — I2.** La cabeza de 20 omitirá **≥1 repositorio que decide un hallazgo** (reproducción
de la obligación 4 de `travel`). Predigo que **ampliar a 50 cambia al menos una conclusión**.

**P5 — I3.** El censo de **CÓDIGO** devolverá **más ficheros** que repositorios el de
**NOMBRE**, razón **> 20×**, ⚠️ **unidades no conmensurables y así escrito**. Y predigo que
**≥3 repos relevantes son INVISIBLES al censo de nombre**.

**P6 — I5/I7, licencias por bytes.** Predigo: **≥3 longitudes distintas de Apache-2.0** en el
plano; **≥1 repositorio EPÓNIMO u OFICIAL sin fichero de licencia**; y **≥1 `NOASSERTION`
o etiqueta vacía que por bytes sea una licencia permisiva perfectamente válida**.
**Falsador de la regla de plantilla:** dos Apache-2.0 de dueños distintos con **hash
idéntico** refutarían que Apache lleve campo por proyecto; dos con **la misma longitud y
distinto hash** se declararán como lo que son, no como iguales.

**P7 — LA CELDA VACÍA, NOMBRADA ANTES (rama (d)).** «Un instrumento de truncamiento cuyo
error cambie de SIGNO entre dos repositorios de la MISMA cohorte». **Predigo que NO
aparecerá.** 🔴 **Y pre-declaro: que no aparezca NO prueba (H1) ni P1.** Sólo las acota.

**P8 — Regiones, sin promediar y sin promediar DENTRO (rama (e)).** **APAC NO será un cero**:
es el plano donde Japón e India pusieron dinero público y operador propio ⇒ predigo
**presencia APAC medible y de las más fuertes del plano, posiblemente la primera vez que esta
KB mide a APAC por delante de EMEA en código**. **EMEA** tendrá el artefacto **institucional**
(Sylva / proyecto europeo) y predigo que **su licencia será permisiva pero su host NO será
GitHub**, lo que lo hace parcialmente invisible al canal medido ⇒ **hueco declarado, no
inexistencia**. **LATAM**: predigo **cero o casi cero en código del plano**, y por obligación
40 **se publicará con la EDAD de sus miembros**, más un control intra-región.

**P9 — Patología de token, PREDICHA ANTES DE CENSAR.** `oran` casará dentro de formas
verbales españolas (`colaboran`, `valoran`, `mejoran`) y dentro de `Orán`; y predigo que
**`RIC`, `SMO` y `RAN` son inutilizables como censo** (`RIC` dentro de `eléctRICo`/`métRICa`,
`SMO` dentro de `coSMOs`, `RAN` dentro de `gRANde`/`fRANcia`). **Predigo ≥1 colisión
SEMÁNTICAMENTE INVERTIDA** (rama (k)): un token del plano cuyo significado dominante en el
mundo sea el contrario del técnico.

**P10 — Entorno.** **Vigésimo octavo pase consecutivo sin host regulador primario**: predigo
que no se descargará ni un texto normativo primario (`eur-lex`, `ntia.gov`, `o-ran.org`,
`gitlab.com` de Sylva quedan como candidatos a bloqueo) ⇒ **la mitad legal del pase será
SECUNDARIA y se marcará como tal**, y la técnica será PRIMARIA por canal `git`.

**P11 — Higiene.** 0 código de terceros EJECUTADO (27.º pase); 0 acciones hacia fuera
(0 issues, 0 PR, 0 comentarios); **ninguna URL escrita sin `git ls-remote` previo**, y
**re-verificación de las URLs EXTRAÍDAS DEL PROPIO DIFF** al cierre.

## Lo que NO se puede responder y se dirá así (ramas indecidibles de §328, todas pre-declaradas)

- **(a)** Si no se logran **≥5 instrumentos con error MEDIDO y SIGNO medido**, **se dice que
  no se responde y NO se cae a (H3) por defecto.**
- **(b)** «El error» no es un número: se **descompone por mecanismo** antes de preguntar por
  su signo (obligación 36 aplicada a sí misma).
- **(c)** El signo se mide sobre **historia completa**. Medir un sesgo con un instrumento
  sesgado es el error de §320 y está **prohibido**.
- **(g)** **Confusión por herramienta común:** si una sola plataforma (GitHub) o un solo
  generador explica el signo de varios instrumentos, **se dice explícitamente** — y aquí
  sospecho que I2, I3, I4 y I5 comparten dueño (la API de GitHub), lo que es **exactamente
  el confundidor de la rama (g)**. **Queda declarado ANTES de medir.**
- **(h)** Sin host primario, se responde por canal `git`, **primario y suficiente**.
- **(i)** Toda ausencia con **denominador, unidad, fracción ciega y SIGNO DEL ERROR**. La
  puerta lo comprueba como código.
- **(j)** **Un test superado sobre una variable mal medida es un test que no se ha hecho.**

**Cohorte, miembros y todas las magnitudes dependientes: NO medidos al sellar.**
