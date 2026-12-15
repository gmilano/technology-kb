# Predicciones selladas — pase 48 (`technology`)

**Sellado:** 2026-12-15, **ANTES de la primera `WebSearch`**, ANTES del primer
`search/repositories`, ANTES del primer `search/code`, ANTES de clonar **un solo
repositorio**, de leer **una sola licencia por bytes**, de mirar **un solo commit** y
ANTES de **cualquier medición regional**. Lo único medido antes de este sello es
(i) la **virginidad del plano** por conteo de tokens sobre los 47 pases previos,
(ii) las **convenciones estructurales** de esta KB (numeración, anclas, frontmatter,
forma exacta de los *hunks* del pase 47) y (iii) el hecho de rotación de que
`rotation.json` lleva **ocho ejecuciones horarias clavado en el índice 7**.
Las tres quedan congeladas aquí abajo y **NO se pueden leer como aciertos**
(obligación 1).

**Nominación que se responde:** §337 — *¿existe alguna magnitud de esta flota que se pueda
medir con DOS instrumentos cuyas reglas sean MUTUAMENTE COMPLEMENTARIAS, de modo que el
error quede ACOTADO POR LOS DOS LADOS?* **Nombra la ley, no el ejemplo**, así que el plano
se elige libre y por medición.

**Plano elegido:** **RISC-V y silicio abierto** — ISA RISC-V, implementaciones RTL
(rocket-chip, XiangShan, CVA6, OpenTitan), cadena de herramientas abierta
(yosys, OpenROAD, Verilator) y las **licencias de hardware** (Solderpad SHL, CERN-OHL),
que es exactamente donde se sospecha que la etiqueta de licencia de la API se rompe.

**Virginidad del plano, MEDIDA antes de elegirlo** (`grep -oiF` sobre los `git ls-files '*.md'`
de los 47 pases): `RISC-V` = **0** · `RISCV` = **0** · `Solderpad` = **0** · `SHL-2` = **0** ·
`CERN-OHL` = **0** · `OpenTitan` = **0** · `rocket-chip` = **0** · `XiangShan` = **0** ·
`OpenROAD` = **0** · `Sky130` = **0** · `yosys` = **0** · `SiFive` = **0** · `Codasip` = **0** ·
`Alibaba T-Head` = **0** · `IP core` = **0** · `hardware abierto` = **0** · `silicio abierto` = **0**.
**Descartados por contaminación medida, no por desinterés:** `RPKI` = 236 · `C2PA` = 162 ·
`SPDX` = 158 · `PQC` = 86 · `BGP` = 70 · `MLS` = 70 · `OpenTelemetry` = 36 · `Sigstore` = 29 ·
`SLSA` = 25 · `in-toto` = 24 · `OQS` = 22 · `NIS2` = 20 · `eIDAS` = 14 · `ML-KEM` = 13 ·
`RFC 9420` = 11 · `post-quantum` = 9.
**Otros planos vírgenes que NO elijo, y se dice:** `AsyncAPI` = 0 · `CloudEvents` = 0 ·
`WebRTC` = 0 · `X.509` = 0 · `SRv6` = 0.

⚠️ **TRES ARTEFACTOS DE SUBCADENA DECLARADOS DE ANTEMANO** (obligaciones 35 y 43):
`RTL` = **29**, `ASIC` = **20** y 🔴 **`Ventana` = 53** **no miden nada de este plano**.
`Ventana` es a la vez **un proveedor RISC-V (Ventana Micro Systems)** y **la palabra
castellana «ventana»** en una KB escrita en castellano. **No se usan como censo y se dice
por qué** (ver P10). El censo del plano se hará con `risc-v` y `riscv` **con límite de
palabra declarado ANTES** (obligación 43), nunca con `rtl` ni con `asic` ni con `ventana`.

## Relación de conjuntos, canal, unidad, numerador, denominador y SIGNO ESPERADO — DECLARADOS ANTES DE CONTAR (ramas (b) y (f) de §337)

- **Canal de verdad-terreno:** `git` sobre **historia COMPLETA** (`--depth` prohibido como
  fuente, obligación 33). Toda cota se valida contra historia completa, rama (c).
- **Cohorte, DECLARADA ANTES de verla** (rama (b) de §337, obligación 3): repositorios del
  plano RISC-V/silicio abierto censados por `search/repositories`, cabeza ampliable hasta
  que la clase buscada aparezca (obligación 4), de los que se clona **historia completa**
  un subconjunto nombrado. **El mismo conjunto de repositorios sirve para las TRES
  magnitudes** — es el requisito de la rama (a): *misma población*.
- **Tres magnitudes, cada una con su PAR de reglas y la relación de conjuntos de cada una
  escrita ANTES de medir** (obligación 41):

| # | Magnitud | Regla A (cota INFERIOR) | Relación A | Regla B (cota SUPERIOR) | Relación B | Holgura estructural esperada |
|---|---|---|---|---|---|---|
| M1 | repos con licencia PERMISIVA (concesión sin reciprocidad) | `license.spdx_id` de la API ∈ {MIT, Apache-2.0, BSD-2/3-Clause, ISC, BSL-1.0, Unlicense, CC0-1.0, Zlib} | **SUBCONJUNTO** ⇒ signo **NEGATIVO** | N − \|{repos cuyo fichero de licencia contiene POR BYTES una cláusula de reciprocidad}\| | **SUPERCONJUNTO** ⇒ signo **POSITIVO** | repos sin fichero de licencia + licencias de hardware (SHL, CERN-OHL) |
| M2 | repos con ≥1 *committer* atribuible a la región R | dominio de correo del *committer* resuelve a país/organización de región conocida | **SUBCONJUNTO** ⇒ **NEGATIVO** | N − \|{repos cuyos *committers* son TODOS demostrablemente de otra región}\| | **SUPERCONJUNTO** ⇒ **POSITIVO** | correos `users.noreply.github.com`, `gmail`, genéricos |
| M3 | repos MANTENIDOS (vivos y no de un solo autor) | ≥1 commit en 365 d **y** ≥2 *committers* distintos | **SUBCONJUNTO** ⇒ **NEGATIVO** | N − \|{repos con último commit > 365 d **y** exactamente 1 *committer*}\| | **SUPERCONJUNTO** ⇒ **POSITIVO** | vivos de un solo autor + muertos multi-autor |

## La ley que predigo — P0

🔒 **P0. (H1) ES CIERTA, PERO SÓLO POR UNA VÍA, Y LA VÍA ES LA LEY: UN SUPERCONJUNTO LIMPIO
NO SE ESCRIBE, SE OBTIENE POR COMPLEMENTACIÓN.** Toda regla laxa escrita *directamente*
(«casa cualquier cosa que suene a permisiva») degenera en **solapamiento PARCIAL** — es
exactamente lo que le pasó a I7 en el pase 47 y por eso aquel par no cerró. En cambio
`N − (subconjunto limpio de la clase COMPLEMENTARIA)` **no puede degenerar**: sobre una
población cerrada, el complemento de un subconjunto es necesariamente un superconjunto.
**Corolario vendible:** para acotar una magnitud no hacen falta dos instrumentos, hace falta
**un instrumento estricto para la clase y otro instrumento estricto para su complemento**.
⚠️ **Condición de refutación PRE-DECLARADA:** si en esta cohorte consigo escribir una regla
laxa *directa* que resulte ser superconjunto verdadero (ningún miembro de la verdad fuera de
ella), **P0 queda refutada** y la respuesta es (H1) sin más.

## Predicciones verificables — P1..P10

- 🔒 **P1.** Las cotas **NO se cruzan** en ninguna de las tres magnitudes (inferior ≤ superior).
  🔴 **Celda vacía nombrada, rama (d):** si se cruzan, **una de las dos reglas estaba mal
  clasificada y eso vale más que el intervalo**. Si no se cruzan, **NO prueba (H1)**.
- 🔒 **P2.** El intervalo de **M1 es ANCHO**: la cota superior supera a la inferior en
  **≥ 25 % de N**, y el motor principal son licencias de hardware que la API etiqueta
  `null`/`NOASSERTION`.
- 🔒 **P3.** **Al menos un repositorio de la cohorte lleva Solderpad (SHL-2.0/2.1) o
  CERN-OHL**, y la etiqueta de la API para ese repositorio es `null` o `other`.
- 🔒 **P4.** El signo de la Regla A de M1 (etiqueta de la API) es **NEGATIVO en TODAS las
  regiones, nunca positivo**. Obligación 42: **un cero no refuta; un signo contrario sí**.
- 🔒 **P5.** La **fracción ciega** de M2 (commits con correo anonimizado o genérico) es
  **≥ 20 %** de los commits de la cohorte.
- 🔒 **P6.** **APAC** da la mayor cota inferior absoluta de atribución regional en este plano
  (China: XiangShan, T-Head) y **North America** la mayor masa de estrellas.
- 🔒 **P7.** **LATAM da cota inferior = 0 repos de la cohorte**, y el **control
  intrarregional** (un repo RISC-V de universidad latinoamericana, en castellano o
  portugués) **devuelve ≥ 1** ⇒ la ausencia es **FRONTERA DE PLANO, no brecha de
  capacidad**, demostrada desde dentro de la región.
- 🔒 **P8.** **VIGÉSIMO NOVENO PASE SIN HOST REGULADOR/NORMATIVO PRIMARIO**: no se descargará
  ni una especificación ratificada de RISC-V International. La mitad normativa del pase será
  **SECUNDARIA** y así se marcará.
- 🔒 **P9.** El **censo de nombre** (`risc-v` con límite de palabra) y el **censo de código**
  (una cadena distintiva del plano) difieren en **≥ 10×**, con unidades
  **NO CONMENSURABLES** (repositorios vs ficheros), y así se declarará.
- 🔒 **P10.** `Ventana` es **inutilizable como token en esta KB**: de sus 53 apariciones
  previas, **0 son el proveedor RISC-V**. Es la primera colisión de esta flota entre un
  **nombre propio del plano** y una **palabra común del idioma en que la KB está escrita**.

## Ramas indecidibles, TODAS pre-declaradas (de §337)

- **(a)** Hacen falta **≥3 magnitudes con par completo y ambas cotas medidas sobre la MISMA
  población**. Si no se consiguen las tres, **se dice que no se responde y NO se cae a (H3)
  por defecto.**
- **(b)** La relación de cada regla está declarada arriba. **Si al medir una resulta
  PARCIAL, el par no existe y ESO YA ES EL RESULTADO.**
- **(c)** Cotas validadas contra **historia completa**. `--depth` prohibido como fuente.
- **(d)** Celda vacía: **un par cuyas cotas se CRUCEN**. Nombrada arriba en P1.
- **(e)** **Por región, nunca promediado — y tampoco DENTRO de una región.**
- **(f)** Canal, unidad, numerador, denominador, signo esperado y **relación de conjuntos**:
  declarados en la tabla de arriba.
- **(g)** **Confusión por herramienta común:** la Regla A de M1 y la cota de estrellas salen
  **ambas de la API de GitHub**; se declara aquí y **no se usará como explicación única**
  (el pase 47 ya la refutó como explicación única).
- **(h)** Sin host primario ⇒ se responde por **canal `git`, primario y suficiente**.
- **(i)** **Toda ausencia con denominador, unidad, fracción ciega, signo del error y
  relación de conjuntos de la regla que la midió.** La puerta lo comprueba como código.
- **(j)** ⚠️ **La trampa heredada: NO CONFUNDIR UNA PARTICIÓN PLAUSIBLE CON LA CORRECTA.**
  Si P0 acierta el fenómeno («el par existe») y yerra el mecanismo («por complementación»),
  **eso cuenta como MEDIA, no como acierto.**
- **(k)** **Límite de palabra declarado ANTES**, y comprobar si la colisión está invertida
  (P10 es exactamente eso: la colisión está en el IDIOMA de la KB, no en el token).

## Obligación de rotación — declarada aquí porque es un hecho medido antes del sello

🔴 **`rotation.json` de `globant-kb` lleva OCHO ejecuciones horarias en el índice 7**
(pases 40, 41, 42, 43, 44, 45, 46 y 47, de 2026-12-14T23:01Z a 2026-12-15T05:56Z): las ocho
publicaron `technology-kb` y **ninguna avanzó el contador**. Este pase **debe cerrar
avanzando `rotation.json` a 8 (`education`)**. Se declara aquí para que, si vuelve a
fallar, el fallo esté fechado y no se pueda contar como descuido.
