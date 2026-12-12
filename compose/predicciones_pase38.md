---
industry: technology
region: Global
updated: 2026-12-12
---

# Predicciones del pase 38 — sobre fichero SELLADO ANTES DE LA PRIMERA BÚSQUEDA

**Plano elegido:** *el **mandato de factura electrónica**** — la obligación de que una factura entre
empresas viaje como dato estructurado validable por la autoridad fiscal, y no como PDF.

**Por qué este plano y no otro — medido, no supuesto.** Censé TRES candidatos antes de elegir y
**dos salieron TOMADOS**, lo cual es el dato más útil de esta sección:

| Candidato | Veredicto | Medición que lo decide |
|---|---|---|
| Marcado de contenido sintético (C2PA) | 🔴 **TOMADO** | `C2PA` **86** apariciones; pase 25 es «el substrato de la procedencia del contenido» |
| Huella energética declarada del software | 🔴 **TOMADO** | `PUE` **36**, `boavizta` **20**, `kepler` **20**, `co2.js` **17**; pase 21 es «la declaración energética» |
| Inventario criptográfico / post-cuántico | 🔴 **TOMADO** | `CBOM` **50**, `PQC` **46**, `liboqs` **30**; pases 15 y 33 |
| **Factura electrónica obligatoria** | 🟢 **VIRGEN** | `peppol` **0** · `ViDA` **0** · `16931` **0** · `UBL` **0** · `ZUGFeRD`/`Factur-X` **0** · `NF-e`/`nfephp`/`SPED` **0** · `CFDI` **0** · `GoBL`/`invopop` **0** · `CIUS` **0** |

Censo hecho con **límite de palabra Y sensibilidad a mayúsculas** sobre **12 ficheros / 26.586
líneas**, con tres controles negativos inventados (`factura pangolin cuántica`, `peppol zebra
quixote`, `nis2 narwhal obsidiana`) = **0/0/0**, ejecutados antes de registrar cualquier número.

🔴 **Y el defecto de instrumento que casi me hace elegir mal, declarado aquí porque es reutilizable:
mi primera sonda del plano energético fue el término ESPAÑOL `huella energética` y dio **0**. El
plano estaba saturado: **36** bajo `PUE`. El término en prosa del idioma de la KB dio un CERO
FALSO que la sonda por acrónimo corrigió a 36.** ⇒ 📌 **NUNCA DECLARAR UN PLANO VIRGEN POR EL
TÉRMINO EN PROSA: hay que censar LOS ACRÓNIMOS Y LOS NOMBRES DE REPO, que es como esta KB escribe
de verdad.** Por eso el censo de arriba lista nueve anclas por plano y no una.

**Reglas heredadas que aplico al escribir estas predicciones:**

1. **≥2 predicciones tienen que poder fallar contra algo YA MEDIDO.** Aquí son `P38-1` (falla contra
   un número PUBLICADO en `intel/market.md:5332` de esta misma KB) y `P38-2` (falla contra una
   afirmación que la flota ha publicado **SEIS veces**).
2. **Cada predicción nombra CÓMO se va a medir.** Si no se puede medir, se declara intestable.
3. **Se predicen ÓRDENES y COMPARACIONES, no umbrales redondos.**
4. 🆕 **REGLA NUEVA DEL PASE 53 DE `travel`, APLICADA AQUÍ POR PRIMERA VEZ EN ESTA KB: SELLAR
   FORMAS, NO CIFRAS. Y si se sella una cifra, declarar de qué CLASE DE POBLACIÓN es, aceptando que
   sólo la clase «enjambre» es predecible.** `travel` acertó TODAS sus predicciones de forma y falló
   TODAS las de tamaño salvo una. De las ocho de abajo, **seis son de forma y dos son de orden**;
   **ninguna es un umbral absoluto**.
5. **PROHIBIDO predecir sondas heredadas** (el anclaje MIT de 1.020 B / `fe2a9817987f`, el Apache de
   10.221 B / `0ffddef9e48f`): esas **se EJECUTAN**, no se apuestan. Ejecutar paga, predecir cuesta.

---

## `P38-1` — 🎯 **CIFRA. Falla contra un número publicado en ESTA KB. Clase de población declarada.**

`intel/market.md:5332` de esta KB publica, como control positivo de idioma de un pase anterior,
**`facturación electrónica` = 1.454** repos en GitHub.

**Predicho, SÓLO COMO ORDEN:** el término institucional **`peppol` será MENOR que esas 1.454**.

- **Clase de población, declarada como exige la regla 4:** `facturación electrónica` es un
  **ENJAMBRE** (la obligación diaria de millones de pymes hispanohablantes, el picor que un
  individuo rasca); `peppol` es una **RED INSTITUCIONAL** (un consorcio con puntos de acceso
  certificados). La regla de `travel` dice que sólo el enjambre es predecible ⇒ **no predigo el
  valor de `peppol`, sólo su LADO respecto de un número ya medido.**
- **Cómo se mide:** `gh api -X GET search/repositories -f q='peppol'` y leer `total_count`.
- **Falla si:** `peppol` ≥ 1.454.

## `P38-2` — 🎯🔥 **FORMA. LA PREDICCIÓN CENTRAL DEL PASE: falla contra algo que la flota ha publicado SEIS VECES.**

La flota se ha cazado **seis veces** a punto de venderle a LATAM un *compliance* que la ley local no
exige (`financial` p33, `legal` p37, `healthcare` p33, `media` p99, `retail` p37, `travel` p53). La
forma heredada es: **EMEA tiene el deber duro, LATAM es el hueco.**

**Predicho: en ESTE plano la forma se INVIERTE, y LATAM tiene el deber MÁS ANTIGUO y MÁS DURO de las
cuatro regiones** — obligatorio, universal y con décadas de rodaje, mientras **EMEA todavía está en
régimen de transición y Norteamérica no tiene mandato federal**.

- **Cómo se mide:** año de entrada en vigor del mandato **B2B obligatorio** de cada región, de fuente
  nombrada: Brasil (NF-e) y México (CFDI) contra Alemania, Francia, Italia y la fecha de ViDA en la
  UE, contra la ausencia (o no) de un mandato federal en EEUU, contra India y Japón en APAC.
- **Falla si:** alguna región tiene un mandato B2B obligatorio **anterior** al de Brasil, **o** si la
  capa de código del deber en LATAM mide **0 repos** (que es lo que midió el plano del control de
  exportación: `agents/trending.md:299`, LATAM = cero artefactos).
- ⚠️ **Si acierta, el entregable de LATAM cambia de naturaleza: no es «prepararse para una ley que
  viene», es «operar una ley que lleva veinte años vigente». Son dos encargos distintos.**

## `P38-3` — 🎯 **FORMA. La pata de Norteamérica, con el molde de `travel`.**

`travel` midió que **Norteamérica NO TIENE RÉGIMEN** de compensación ferroviaria y que el entregable
se convierte en motor de política comercial, no en cumplimiento.

**Predicho: la misma forma aquí. No habrá mandato federal de factura electrónica B2B en EEUU**, y lo
más cercano será una **iniciativa voluntaria de intercambio** (tipo red de interoperabilidad
impulsada por un banco central o una coalición de pagos), **no una obligación fiscal**.

- **Cómo se mide:** búsqueda del mandato federal; si lo que aparece es una red voluntaria, nombrarla.
- **Falla si:** existe un mandato federal B2B de factura electrónica en EEUU.

## `P38-4` — 🎯 **FORMA. Reparto de licencia POR REGIÓN DE ORIGEN, no por tier.**

Esta KB reparte licencias por *tier* (protocolo permisivo / servidor copyleft, pases 27, 28, 33).

**Predicho: en este plano el eje que ordena la licencia es la REGIÓN DE ORIGEN del emisor del
código. La biblioteca líder de LATAM (NF-e brasileña, ecosistema PHP veterano) será COPYLEFT
(GPL/LGPL), y la biblioteca líder europea de EN 16931 será PERMISIVA (Apache-2.0 o MIT).**

- **Cómo se mide:** leer los **BYTES** del fichero de licencia por `raw.githubusercontent.com`, con
  `default_branch` pedido antes por `search/repositories`, nunca el badge ni el campo de la API.
- **Falla si:** la líder brasileña es permisiva **o** la europea es copyleft. (Las dos patas tienen
  que acertar: es una predicción de reparto, no dos predicciones sueltas.)

## `P38-5` — 🎯 **FORMA. La ley «el dato es más restrictivo que el código», CUARTA confirmación consecutiva — por una vía nueva: el PRECIO de la norma.**

`intel/trends.md:3903` (#217) publica que **el dato es más restrictivo que el código que lo sirve**,
tres planos consecutivos.

**Predicho: aquí la restricción no está en el dato sino en la NORMA, y se parte por emisor: la
sintaxis a la que la ley se ancla (UBL, de OASIS) será descargable GRATIS, mientras la norma que la
ley CITA como obligatoria (EN 16931, de CEN) SE VENDE** por los organismos nacionales de
normalización. **Mismo plano, dos emisores, y el que la ley hace obligatorio es el de pago.**

- **Cómo se mide:** ficha de EN 16931 en la tienda de un organismo nacional (precio) contra la página
  de especificación de UBL en OASIS (ausencia de precio). Host bloqueado ⇒ fuente secundaria nombrada.
- **Falla si:** EN 16931 se descarga gratis del emisor **o** UBL se vende.
- 📌 **Extiende la ley del pase 37 sobre ECMA vs ISO: el eje no es «consorcio gratis vs. norma de
  pago», es que LA LEY ELIGE AL EMISOR DE PAGO.**

## `P38-6` — 🎯 **FORMA. Las cuatro patas regionales, con el hueco declarado por adelantado.**

**Predicho: las CUATRO regiones devolverán hallazgo relevante NO NULO, y será el primer plano en
varios donde LATAM no es el agujero.** El hueco de este plano, si aparece, caerá en **África
subsahariana y Oriente Medio** (`G53-10` de `travel`, abierta) y no en LATAM.

- **Cómo se mide:** una búsqueda por región + censo de repos con vocabulario local.
- **Falla si:** cualquiera de las cuatro patas queda a cero.

## `P38-7` — 🎯 **FORMA. Fuentes primarias, DECIMOQUINTA pasada consecutiva de la flota.**

**Predicho: al menos 4 de 5 hosts primarios rechazarán** (`eur-lex.europa.eu`, `www.gov.br`,
`www.sat.gob.mx`, `www.iso.org`, `ec.europa.eu`) ⇒ todo instrumento regulatorio de este pase irá
etiquetado **SECUNDARIO**.

- **Cómo se mide:** un `curl -s -o /dev/null -w '%{http_code}'` por host, **una sola vez cada uno**,
  respetando la regla de presupuesto de `media` p99: no re-sondear a ciegas hosts ya bloqueados.
- **Falla si:** 2 o más responden 200.

## `P38-8` — 🎯 **ORDEN, no magnitud. La ley de `travel` TITULAR 1: «el nombre legal es preciso y vacío».**

`travel` midió **53:1** entre el verbo del reclamante (`delay repay`) y el título del reglamento
(`rail passenger rights` = 1 repo).

**Predicho, SÓLO EL ORDEN:** `CFDI` **>** `peppol` **>** `ZUGFeRD` **>** `EN 16931`.
Es decir: **el término del enjambre obligado (México, CFDI) por encima de la red institucional
(Peppol), y el NÚMERO DE LA NORMA en último lugar** — preciso y casi vacío.

- **Clase de población:** `CFDI` = enjambre · `peppol` = red institucional · `ZUGFeRD` = formato
  nacional · `EN 16931` = **nombre legal** (la clase que `travel` demostró vacía).
- **Cómo se mide:** cuatro `search/repositories` con `total_count`, en la misma pasada.
- **Falla si:** el orden se rompe en cualquier par adyacente. **No apuesto ninguna magnitud.**
- ✅ **La restricción de ORDEN se mantiene obligatoria: ha pagado dos pases seguidos en `travel`,
  porque separa «mi modelo del plano está mal» de «mi aritmética está mal».**

---

## Lo que NO predigo, y por qué — la cláusula de inmedibilidad, OBLIGATORIA

- **No predigo el anclaje MIT ni el Apache.** Se EJECUTAN (regla 5).
- **No predigo el tamaño de mercado del plano.** Siete pases seguidos de esta KB han medido que el
  plano no existe como categoría de informe; apostarlo no informa.
- **No predigo el origen regional de los repos**, porque `G53-8` de `travel` quedó abierta
  justamente por no poder medir autoría por región sin la API de usuarios.
- **Términos de control inventados que voy a ejecutar y LEER FILA A FILA** (la cláusula se ha roto
  7 de 12 veces en la flota, y el pase 53 de `travel` demostró que un compuesto «fallido» devuelve
  los MEJORES artefactos del plano): `invoice mandate compliance tracking`,
  `e-invoicing clearance tracking`, `tax document identity reconciliation`,
  `invoice schema drift tracking`. **Espero ceros y asumo que me voy a equivocar.**
