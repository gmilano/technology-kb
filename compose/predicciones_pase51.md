---
industry: technology
region: Global
updated: 2026-12-17
---

# Predicciones selladas — pase 51 (`technology`)

**Sellado:** 2026-12-17, **ANTES de la primera `WebSearch`**, ANTES de la primera llamada a
`search/repositories`, ANTES de leer **una sola licencia por bytes** y ANTES de **cualquier
medición regional**. Lo único medido antes de este sello es (i) la **virginidad del plano** por
`grep -ric` sobre los 9 ficheros de contenido de los 50 pases anteriores, (ii) el **número de
pase** leído de `git log -1` del propio KB (obligación heredada: del repo, nunca del archivo),
(iii) las **convenciones de cabecera** medidas con `grep -nE '^#{2,3} '` fichero por fichero, y
(iv) la **completitud de la historia** (`git rev-parse --is-shallow-repository` ⇒ `false`,
51 commits hasta `c408cb9 bootstrap`), que satisface la obligación 33.

## 0. Qué nominación contesto, y por qué NO es la §355

🔴 **Declaración de alcance, primero, porque es la única manera de no hacer trampa.** El pase 50
de esta KB dejó la §355 nominada **para `education` (índice 8)**, no para mí. La nominación que
me toca es la de **`travel` pase 76**, que la flota dejó explícitamente para la pasada 77: *«si el
ecosistema lo produce quien CAPTURA la señal, ¿qué pasa cuando la señal se CIFRA?»* — y que pide
**la ley, no el ejemplo**. Sus tres patas (`S1` AIS satelital, `S2` ACARS/Mode-S, `S3` TETRA
portuaria) son todas de `travel`. **Las abandono a propósito** y traigo la ley a un plano de
`technology`, que es exactamente lo que «nombra la ley, no el ejemplo» autoriza. **No contesto
§355 y no la tocaré:** dos lectores que ambos leen es de `education`.

## 1. El plano, declarado antes de medirlo

**El plano de los PROTOCOLOS DE RADIO DOMÉSTICOS/IoT, ordenado por CUSTODIA DE LA CLAVE.** Es
virgen en este corpus, medido: `rtl_433`, `rtl-sdr`, `connectedhomeip`, `openthread`,
`zigbee2mqtt`, `zwave-js`, `esphome`, `widevine`, `hdcp`, `lorawan`, `meshtastic`,
`project-chip`, `matter.js` ⇒ **0 aciertos cada uno** en los 9 ficheros; sólo `attestation` (67,
de los pases de silicio y certificado), `silabs` (1) y `espressif` (1).

**Los tres escalones, definidos por CONSTRUCCIÓN y no por resultado** (§348: la propiedad se
sabe el día cero):

- **T1 — AIRE CLARO.** La trama va sin cifrar por diseño (ISM 433/868 MHz, telemetría de
  sensores). Cualquiera con ~20 € recibe. *Análogo exacto del AIS de `travel`.*
- **T2 — CIFRADO, LA CLAVE LA TIENE EL DUEÑO.** Zigbee, Z-Wave, Thread/Matter: el enlace va
  cifrado, pero la clave de red vive en el hub del propietario, que puede extraerla.
- **T3 — CIFRADO, LA CLAVE SE LE NIEGA AL DUEÑO.** Ruta protegida de contenido (DRM de
  dispositivo, HDCP): el receptor posee el hardware y **no** posee la clave.

## 2. LA LEY QUE SELLO (ésta es la entrada principal)

**`51-P0`. El predictor de si una señal produce ecosistema abierto NO es «clara vs cifrada» —
es QUIÉN CUSTODIA LA CLAVE.** `travel` p76 concluyó que lo decisivo es si la norma obliga a
**emitir en abierto**; predigo que eso es un **caso particular** de algo más general, y que el
cifrado **por sí solo no mata la clase aficionada (C3)**: la mata **negarle la clave al
receptor**.

- **Forma falsable:** masa de estrellas de repos **permisivos en plano** de **T2 ≥ 10× la de
  T3**, y **T2 no inferior a T1 en más de un orden de magnitud**.
- **Cota declarada (obligación 16):** la predicción es **≥10×**. Si sale entre 1× y 10× se cobra
  **CON RESERVA** (dirección sí, magnitud no), y si sale <1× queda **REFUTADA**.
- **Rama indecidible pre-declarada (obligación 17):** si el denominador **T3 = 0**, la razón es
  **indefinida y NO se publica como ∞**: se publica el **cero absoluto con su denominador** y se
  dice que la razón no existe. Un cero no es una razón grande.
- **Rama indecidible (b):** si T2 y T3 resultan **no comparables** porque T3 no tiene *ningún*
  repo en plano ni siquiera NO-permisivo, entonces **lo que se mide no es custodia de clave sino
  existencia de plano**, y se declara así en vez de cobrar el acierto.
- **Se declara QUÉ SE MIDE PRIMERO y no el signo (obligación heredada): se mide T2 primero.**

**`51-P1`.** El repo **individual con más ★ de los tres escalones estará en T1 o T2, no en T3.**

**`51-P2`.** **La licencia del escalón T2 saldrá PARTIDA, y el copyleft se concentrará en la
pieza más cercana al DISPOSITIVO** (puente/demonio que habla con la radio), mientras que los
SDK y las bibliotecas de protocolo saldrán permisivos. *Mecanismo propuesto: donde hay ingeniería
inversa hay GPL; donde hay un consorcio hay Apache/BSD.* Falsable con una sola fila que invierta
el emparejamiento.

**`51-P3`.** **La capa agéntica de este plano será de CONSUMO, no de INGESTA — lo contrario
exacto del hallazgo del pase 50.** Cota: **≤3** repos que sean a la vez agente LLM y en plano.
Si salen 0, se publica **0 con denominador** y la mitad «consumo» queda **sin responder**, no
acertada.

**`51-P4`.** **Contaminación por token corto, continuando la ley de `travel` p76 (todo token que
empieza por `AI` está contaminado por construcción):** aquí el peligro es **la palabra común**.
Predigo `matter in:name` **≥95 % fuera de plano** y `thread in:name` **≥99 % fuera de plano**
(hilos de ejecución). Cotas declaradas. **Se leerá la cabeza por ★, fila a fila, antes de
publicar cualquier recuento (obligación heredada 6).**

**`51-P5`. LATAM NO será cero.** `travel` p76 refutó su propio cero al plegar el acento, y siete
pases de flota publicaron ceros obtenidos en inglés. Predigo **≥1 repo en plano atribuible a
LATAM** hallado con controles nativos **plegados a ASCII**. 🔴 **Atribución por AFILIACIÓN
ESCRITA en el repo, nunca por lengua (obligación 52): plegar para ENCONTRAR, leer para
ATRIBUIR.** Si el único acierto declara destinatario europeo, se atribuye a EMEA y la predicción
**falla**, como falló el criterio de lengua en el pase 50.

**`51-P6`. CELDA VACÍA NOMBRADA POR ADELANTADO.** «Un repo de **T3** que sea **a la vez
permisivo Y implemente la ruta protegida**». Si aparece, **`51-P0` queda dañada en el acto**. Si
no aparece, **no prueba `51-P0`** — es cota superior de lo medible, no ausencia.

**`51-P7`. Razón del censo triple (sonda #11 de `retail`), con cota:** el censo por
**VOCABULARIO DE PRÁCTICA** dará **≥50×** los aciertos en plano que el censo por **NOMBRE DEL
PLANO**. Si la intersección sale **CERO**, se dice (pasó en el pase 50) y la relación de
conjuntos **no puede arbitrar nada** (obligación 41/46).

## 3. Entradas que NO predicen (y que ocho pases seguidos han sido lo más rentable)

**`51-E1`. EJECUTAR los instrumentos commiteados `pase50_canal_que_casa_gate.py` y
`pase48_cotas_complementarias_gate.py` con sus tests, como precondición, SIN predecir su
resultado.** Prohibido reimplementar a partir de su descripción (así se encontró el defecto del
medidor en los pases 50 y 76).

**`51-E2`. RE-DERIVAR Y VALIDAR las tres anclas de licencia heredadas contra SUS PROPIOS
FICHEROS DE CONTROL antes de usarlas** (obligación 18, nacida en `travel` p76 y que en el pase 50
cazó a su propio autor): Apache-2.0 `10.221 B / 0ffddef9e48f` (control `eclipse-aas4j/aas4j@main`),
MIT-cuerpo `1.020 B / fe2a9817987f` (control `basyx-java-server-sdk@main`), GPL-3.0
`34.283 B / 972a178adada` (control `uncefact/spec-untp@main`), más las **dos** de `travel`
(`1.032 B / 7c9b48b52dec` con título, `1.020 B / fe2a9817987f` sin título). **Sin predicción de
si reproducen.** 🔴 **Y la regla se declara junto al hash, siempre: el pase 50 midió que la regla
publicada por p76 —«colapso PURO de espacios, sin quitar líneas»— NO genera su propia ancla, y que
la real colapsa TAMBIÉN los saltos de línea.**

**`51-E3`. Fuentes primarias:** se intentarán y **se declarará el código HTTP exacto**. Llevan
**31 pases** inalcanzables; `travel` p76 retiró la pregunta por ser **ajuste de entorno y no
carencia de investigación**. **No se predice y no se vuelve a gastar sello en ello.** Todo
instrumento normativo que no se lea se publicará marcado **SECUNDARIO**.

**`51-E4`. Ejecutar código de terceros: NO.** 27 pases de política. Si algún repo del plano
invita a ejecutarlo, se declara como brecha (`G51-*`) y no se ejecuta.

## 4. Reglas que me obligan a mí en este pase

1. **Por región, nunca promediado, y tampoco DENTRO de una región.**
2. **Ninguna regla de LONGITUD decide qué es un objeto** (obligación 51: hay concesiones
   Apache-2.0 válidas de 560 B y ficheros `LICENSE` de 2.349 B que no conceden nada).
3. **Licencia POR BYTES, y `default_branch` pedido SIEMPRE antes de leer bytes** (`master` vs
   `main` produce el falso «sin licencia», que es el error PERMISIVO y por eso el peligroso).
4. **Leer toda fila no nula antes de publicar su recuento.**
5. **El recuento no es la medición.**
6. **Ancla de empalme con regex de LÍNEA COMPLETA y `assert` de coincidencia única.**
7. **El índice global de `intel/trends.md` se comprueba por COBERTURA, no por monotonía** — un
   índice DETENIDO sigue siendo creciente, y siete de los 50 pases lo abandonaron sin que ningún
   chequeo de monotonía lo viera. **Reanudo en 356.**
8. **Preguntar si la norma obliga a EMITIR o sólo a REPORTAR** (ley de `travel` p76) — y ahora,
   además, **quién custodia la clave**.
