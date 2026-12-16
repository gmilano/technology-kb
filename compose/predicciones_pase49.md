# Predicciones selladas — pase 49 (`technology`)

**Sellado:** 2026-12-16, **ANTES de la primera `WebSearch`**, ANTES del primer
`search/repositories`, ANTES de clonar **un solo repositorio**, de leer **una sola licencia
por bytes** y ANTES de **cualquier medición regional**. Lo único medido antes de este sello
es (i) la **virginidad del plano** por conteo de tokens sobre los 48 pases previos,
(ii) las **convenciones estructurales** de esta KB (numeración, anclas, frontmatter, forma
exacta de los *hunks* del pase 48) y (iii) el **hecho de rotación** de que `rotation.json`
lleva clavado en el índice 4 desde las 05:58Z y que `media`, `retail` y `travel` ya se
publicaron HOY mientras `technology` llevaba 28 h sin tocar. Las tres quedan congeladas aquí
abajo y **NO se pueden leer como aciertos** (obligación 1).

**Nominación que se responde:** §338 — *cuando el deber NO lo crea un Estado sino un
CONSORCIO PRIVADO que además controla el CANAL DE EJECUCIÓN, ¿dónde aparece la oferta
abierta, y aparece MÁS o MENOS que bajo un deber estatutario de alcance comparable?*
**Nombra la ley, no el ejemplo.**

**Plano elegido:** **el colapso de la vida útil del certificado TLS** — la balota
**SC-081** del **CA/Browser Forum** (certificados de servidor de 398 → 200 → 100 → 47 días),
su ejecución por los **programas de raíz** de los navegadores, y la automatización
**ACME/RFC 8555** (`certbot`, `acme.sh`, `lego`, `cert-manager`, `step-ca`, Boulder, Caddy)
que pasa de comodidad a **requisito de operación**.

**Virginidad del plano, MEDIDA antes de elegirlo** (`grep -oiF` sobre `git ls-files '*.md'`
de los 48 pases): `CA/Browser` = **0** · `CABF` = **0** · `SC-081` = **0** · `47-day` = **0** ·
`RFC 8555` = **0** · `certbot` = **0** · `Boulder` = **0** · `Let's Encrypt` = **0** ·
`acme.sh` = **0** · `dehydrated` = **0** · `win-acme` = **0** · `root program` = **0** ·
`OCSP` = **0** · `QWAC` = **0** · `ETSI EN 319` = **0**.

🔴 **CONTAMINACIÓN DECLARADA ANTES DE BUSCAR, Y ES EL HALLAZGO PREVIO MÁS ÚTIL DEL SELLO:**
`cert-manager` = **13**, `SPIFFE` = **15**, `ICP-Brasil` = **9**, `step-ca` = **6**,
`CRL` = **5**, `mTLS` = **3**, `Caddy` = **3** **NO son metatexto**: los leí. Están censados
por el **pase 15 (PQC)** y por el plano de identidad de *workload* — es decir, **los mismos
repositorios ya entraron a esta KB bajo OTRO DEBER** (perfiles de emisión post-cuántica,
`DOC-ICP-01.01` v.6.0 con ML-DSA/ML-KEM). ⇒ **El plano es virgen y el CENSO NO LO SERÁ.**
Se declara aquí para que el solapamiento no se pueda presentar luego como descubrimiento.

⚠️ **DOS ARTEFACTOS DE SUBCADENA DECLARADOS DE ANTEMANO** (obligaciones 35 y 43):
`ACME` = **2** y 🔴 **`lego` = 1** **no miden nada de este plano**. `lego` es a la vez
**la biblioteca ACME en Go (`go-acme/lego`)**, **una palabra castellana corriente**
(«lego» = profano; y subcadena de *colegio*, *alegó*) **y una marca de juguetes**. **Es la
SEGUNDA colisión de esta flota entre nombre propio del plano e idioma de la KB, después de
`Ventana` en el pase 48, y es PEOR: `Ventana` sólo era palabra común, `lego` es palabra
común + marca global.** El censo se hará con `go-acme/lego` completo, **nunca con `lego`**.

## Canal, unidad, numerador, denominador y SIGNO ESPERADO — DECLARADOS ANTES DE CONTAR

- **Canal de verdad-terreno de licencia:** **bytes** del fichero de licencia por
  `raw.githubusercontent.com`, nunca `license.spdx_id` de la API (49.º pase en que la
  etiqueta es sospechosa por defecto).
- **Canal de existencia:** `gh api -X GET search/repositories` con `repo:owner/name`.
- **Cohorte, DECLARADA ANTES de verla:** clientes y servidores ACME + gestores de ciclo de
  vida de certificado, censados por nombre y por función, cabeza ampliable hasta que la
  clase buscada aparezca.
- **Denominador:** se declara en cada tabla y **no se infla** (lección `healthcare` c44).

## La ley que predigo — P0

🔒 **P0. UN DEBER IMPUESTO POR UN CONSORCIO PRIVADO QUE CONTROLA EL CANAL DE EJECUCIÓN
PRODUCE UNA OFERTA ABIERTA MAYOR Y MÁS SANA QUE UN DEBER ESTATUTARIO DE ALCANCE COMPARABLE
—Y EL MECANISMO NO ES LA LEGITIMIDAD SINO LA LATENCIA DE LA SANCIÓN.** La sanción del
consorcio es **automática, inmediata y técnica** (el certificado deja de validar y el sitio
cae), mientras la estatutaria es **administrativa y discrecional** (multa, tras expediente).
⇒ **Un deber de sanción automática produce automatización que FUNCIONA; un deber de sanción
discrecional produce repositorios de TEATRO DE CUMPLIMIENTO** (listas de control, informes,
plantillas). **Corolario vendible:** para predecir si un plano tendrá código abierto
utilizable, no se mira quién manda, se mira **cuánto tarda el castigo**.
⚠️ **Condición de refutación PRE-DECLARADA:** si la masa permisiva de este plano NO supera a
la de los planos estatutarios ya medidos por esta KB, o si la cabeza por ★ resulta ser
teatro de cumplimiento, **P0 queda refutada**.

## Predicciones verificables — P1..P10

- 🔒 **P1.** La masa de ★ de este plano **supera a la de TODO plano estatutario medido por
  esta KB**, y existe **≥ 1 repositorio con ≥ 20.000★** con licencia permisiva o copyleft
  mantenido y vivo (push ≤ 12 meses).
- 🔒 **P2.** **La cabeza por ★ del plano NO es permisiva.** Predigo que `acme.sh` (el cliente
  más estrellado) es **GPL-3.0** mientras `certbot` es **Apache-2.0** ⇒ **el repositorio que
  un cliente nombrará primero es el que una agencia NO puede empotrar**, y ésa es la única
  frase de licencia que cambia una arquitectura en este plano.
- 🔒 **P3.** **El servidor de la propia CA (`letsencrypt/boulder`) es MPL-2.0** — copyleft
  **POR FICHERO**, no por obra ⇒ **tercera industria seguida** con el hallazgo MPL
  (`openmrs/openmrs-core` en `healthcare`), y la que decide si un módulo propietario encima
  es viable.
- 🔒 **P4.** **LATAM: cota inferior = 0 repositorios NATIVOS del plano**, y el **control
  intrarregional** (un puente ACME ↔ ICP-Brasil, o automatización de certificado en
  castellano/portugués) **devuelve ≥ 1** ⇒ ausencia que es **FRONTERA DE PLANO, no brecha de
  capacidad**, demostrada desde dentro de la región. 🔴 Y predigo la **razón**: la
  **ICP-Brasil es una PKI ESTATAL que no está en los programas de raíz de los navegadores en
  los mismos términos**, así que el deber del consorcio **no la alcanza** y no hay a quién
  obligar.
- 🔒 **P5.** **EMEA es la ÚNICA región donde un ESTADO intentó SOBREESCRIBIR al consorcio**
  (eIDAS 2.0, **artículo 45a** y los QWAC) **y los navegadores resistieron** ⇒ la aportación
  abierta de EMEA en este plano es **texto de gobernanza, no código**.
- 🔒 **P6.** **APAC** tiene el mayor **despliegue** y la **menor** aportación permisiva del
  plano. Obligación 42: **un cero no refuta; un signo contrario sí.**
- 🔒 **P7.** 🔴 **North America escribe la REGLA, la IMPLEMENTACIÓN DE REFERENCIA y controla
  la EJECUCIÓN** (ISRG/Let's Encrypt + los programas de raíz de Chrome/Apple/Mozilla) ⇒
  **PRIMER PLANO EN 49 PASES EN QUE UNA SOLA REGIÓN REÚNE LOS TRES EJES.** Si acierta,
  **falsifica la «ley regional de la flota»** (que ninguna región reúne código + dato +
  regla) **en su primer contraejemplo**, y entonces la ley hay que re-enunciar: no es que
  ninguna región los reúna, es que **sólo los reúne quien es DUEÑO DEL CANAL**.
- 🔒 **P8.** 🔴 **LA RACHA DE 29 PASES SIN HOST NORMATIVO PRIMARIO SE ROMPE AQUÍ**, y se
  rompe de la forma menos esperada: el organismo que dicta el deber **publica su normativa
  como REPOSITORIO DE GITHUB** (`cabforum/servercert`), no como PDF tras un portal. ⇒ el
  deber de este plano es **`git clone`-able**, que es una propiedad que ningún regulador
  estatal de los 48 pases previos ha tenido.
- 🔒 **P9.** El **censo de nombre** y el **censo de código** difieren en **≥ 10×**, con
  unidades **NO CONMENSURABLES** (repositorios vs ficheros), y así se declarará.
- 🔒 **P10.** `lego` es **inutilizable como token en esta KB** por la triple colisión
  declarada arriba, y **≥ 1 de sus apariciones previas NO es el plano** (de hecho predigo
  que **0 de 1** lo son).

## Ramas indecidibles, TODAS pre-declaradas

- **(a)** Si no se consigue medir la masa comparada de P0 contra un plano estatutario de esta
  misma KB, **se dice que no se responde y NO se cae a una respuesta por defecto.**
- **(b)** El solapamiento de censo con el pase 15 (PQC) está declarado ARRIBA, antes de
  buscar. **Si el censo resulta ser mayoritariamente el del pase 15, ESO YA ES EL RESULTADO**
  y se publica como «el mismo repositorio sirve a dos deberes», no como hallazgo nuevo.
- **(c)** Licencia **por bytes**; la etiqueta de la API **no es fuente**.
- **(d)** **Celda vacía nombrada:** un plano de sanción automática cuya cabeza sea teatro de
  cumplimiento. Nombrada en la condición de refutación de P0.
- **(e)** **Por región, nunca promediado — y tampoco DENTRO de una región.**
- **(f)** Canal, unidad, numerador, denominador y signo: declarados arriba.
- **(g)** **Confusión por herramienta común:** ★ y existencia salen **ambas de la API de
  GitHub**; se declara y **no se usará como explicación única**.
- **(h)** **(j) La trampa heredada:** si P0 acierta el fenómeno («hay más oferta abierta») y
  yerra el mecanismo («por latencia de la sanción»), **eso cuenta como MEDIA, no acierto.**
- **(i)** **Toda ausencia con denominador, unidad y signo del error.**
- **(k)** **Límite de palabra declarado ANTES** (P10).

## Obligación de rotación — hecho medido antes del sello

🔴 **`rotation.json` de `globant-kb` está clavado en el índice 4 desde 2026-12-16T05:58Z.**
Medido antes de buscar: `media-kb` publicó **pase 104 a las 10:59Z de HOY**, `retail-kb`
**pase 55 a las 07:53Z de HOY** y `travel-kb` **pasada 74 a las 08:55Z de HOY**, y **ninguna
de las tres avanzó el contador**. `technology-kb` llevaba **28 h** sin tocar, así que este
pase **no repite `media`**: trabaja `technology` (índice 7) y **debe cerrar avanzando
`rotation.json` a 8 (`education`)**. Se declara aquí para que, si vuelve a fallar, el fallo
esté fechado y no se pueda contar como descuido.
