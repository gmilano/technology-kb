---
industry: technology
region: Global
updated: 2026-12-12
---

# Predicciones del pase 37 — sobre fichero SELLADO ANTES DE LA PRIMERA BÚSQUEDA

**Plano elegido:** *la **identidad del componente de software*** — el identificador que tiene que ser
el mismo en el SBOM, en el aviso de vulnerabilidad y en el expediente de conformidad. Elegido
porque `purl`/`package-url` da **0 apariciones** en esta KB (medido con `grep -ric` sobre los seis
directorios antes de escribir nada), mientras `SBOM` da 113, `CVE` 78, `SPDX` 79 y `VEX` 54: la KB
tiene la capa del *documento* y no tiene la capa del *nombre*.

**Reglas heredadas que aplico al escribir estas predicciones:**

1. **≥2 predicciones tienen que poder fallar contra algo YA MEDIDO** (regla del pase 52 de `travel`).
   Aquí son `P37-1` (falla contra una afirmación PUBLICADA por `travel`) y `P37-2` (falla contra una
   constante medida en ESTA KB hace diez minutos).
2. **Cada predicción nombra CÓMO se va a medir.** Si no se puede medir, se declara intestable en vez
   de forzarla (`52-P4` fue intestable por no haber substrato donde medirla).
3. **Se predicen ÓRDENES y COMPARACIONES, no umbrales redondos** (`52-P6` falló por inventarse un
   «> 100.000»; la mitad comparativa de la misma predicción acertó).

---

## `P37-1` — 🎯 **Falla contra algo YA PUBLICADO por otra industria de la flota**

El `last_status` del pase 52 de `travel` deja escrito, como aviso para este plano, que
«**ISO and ECMA SELL standards**», y por eso clasifica SPDX/CVE/CPE/RFC como candidatos de
vocabulario propietario a mirar con desconfianza.

**Predicho: el eje está mal trazado. El reparto no es «consorcio gratis vs. ISO/ECMA de pago»,
sino POR EMISOR, y ECMA cae del lado GRATUITO junto al consorcio, no del lado de ISO.**
Concretamente: **ECMA publicará ECMA-424 (CycloneDX) descargable sin coste**, mientras **ISO vende
el MISMO contenido técnico** que su consorcio regala — ISO/IEC 5962 (SPDX) e ISO/IEC 19770-2 (SWID).

- **Cómo se mide:** página de descarga de ECMA-424 en `ecma-international.org` (precio o ausencia de
  precio) contra la ficha de ISO/IEC 5962 en `iso.org`/`webstore` (precio en CHF). Si el host está
  bloqueado, vale fuente secundaria **nombrada**, y se registra como secundaria.
- **Falla si:** ECMA cobra por ECMA-424, **o** si ISO regala 5962. Cualquiera de las dos deja la
  afirmación de `travel` intacta y esta predicción muerta.

## `P37-2` — 🎯 **Falla contra una constante medida en esta misma KB**

Medido hoy, antes de buscar: `purl` y `package-url` = **0 apariciones** en los seis directorios.

**Predicho: ese 0 es un defecto del instrumento (de esta KB), no del mundo.** `purl` será
**el identificador con la licencia MÁS permisiva del plano** (espera: MIT en el repo de la
especificación) **y con más adopción real que la herramienta de `CPE`**.

- **Cómo se mide:** bytes del fichero de licencia de `package-url/purl-spec` leídos por
  `raw.githubusercontent.com`, y conteo `search/repositories` de `purl` contra el del tooling de
  `CPE`.
- **Falla si:** el repo de `purl-spec` no es permisivo, o si el tooling de `CPE` le gana en adopción.

## `P37-3` — Contaminación del término (ÓRDENES, no umbrales)

**Predicho, como ORDEN y no como cifra:** `CPE` tendrá **más** `total_count` que `purl` y a la vez
**menos de la mitad de su top-4 en plano** (contaminación por *Customer Premises Equipment* y
*continuing professional education*). `SBOM` quedará por **encima** de `purl`.

- **Cómo se mide:** `search/repositories` `total_count` por término + inspección manual del top-4.
- **Falla si:** el top-4 de `CPE` sale mayoritariamente en plano, o si el orden se invierte.

## `P37-4` — La ley de licencias, puesta a prueba donde debería ROMPERSE

La ley de la flota (`travel` `52-P2`) quedó como **«real pero PONDERADA»**: por número el tier de
plataforma puede ser permisivo, pero **por estrellas** manda el recíproco.

**Predicho: este plano la ROMPE en la mitad ponderada** — el tier de plataforma del SBOM/identidad
será mayoritariamente permisivo **también por estrellas** (espera: Apache-2.0 en la plataforma de
más estrellas del plano).

- **Cómo se mide:** licencia SPDX + ★ de las 3–5 plataformas del plano, suma de ★ permisivas vs.
  recíprocas.
- **Falla si:** la plataforma de más estrellas es recíproca (GPL/AGPL/OSL/EUPL).

## `P37-5` — Cláusula de inmedibilidad (términos que NO pueden deslizarse a otra disciplina)

`travel` rompió la cláusula vía **ferrocarril** (`PNR` indio) y avisó: elegir términos que no
resbalen a otro modo **ni a otra disciplina**.

**Predicho: de estos tres, al menos DOS darán `total_count` = 0:**
`purl spec conformance` · `CPE matching false positive` · `SBOM identity reconciliation`.

- **Cómo se mide:** `search/repositories` por los tres, con **control negativo** de palabras absurdas
  ejecutado ANTES de registrar cualquier número.
- **Falla si:** dos o más devuelven repos genuinos en plano.

## `P37-6` — La pregunta EMEA heredada (`G36-3`)

El pase 36 marcó como «**la pregunta EMEA de más valor para el pase 37**» el presunto
**Reglamento Delegado (UE) 2026/339** que derogaría el acto delegado de la RED, y si el régimen RED
sigue vigente hasta el **2027-12-11**.

**Predicho: seguirá SIN RESOLVER por fuente primaria**, porque `eur-lex.europa.eu` lleva trece pases
rechazado por la política de red; y **las fuentes secundarias seguirán discrepando**.

- **Cómo se mide:** **un** intento `curl -sI` a `eur-lex.europa.eu` (uno, no una campaña: `travel`
  `G50-1` ya midió que reintentar no hace nada) + búsqueda secundaria.
- **Falla si:** se lee el texto primario, o si las secundarias convergen sin contradicción.

## `P37-7` — Regiones (COMPARACIÓN, heredada e invertible)

El pase 36 midió **LATAM > EMEA > APAC > Norteamérica** en severidad, «el reverso del supuesto».

**Predicho: en el plano de la IDENTIDAD el orden se invierte y Norteamérica queda PRIMERA**, porque
el identificador que la ley exige de hecho sale de una agencia estadounidense (NTIA/CISA) y
`CVE`/`CPE` son de financiación federal. **LATAM quedará último**, y espero tener que escribirlo
como hueco medido y no como hallazgo.

- **Cómo se mide:** existencia de un instrumento que NOMBRE un formato de identificador, por región.
- **Falla si:** LATAM produce un instrumento que nombre formato, o si Norteamérica no lo tiene.

## `P37-8` — Fuentes primarias

**Predicho: cero fuentes primarias alcanzables, decimocuarto pase consecutivo.** Lo registro igual
porque un pase que lo dejara de registrar parecería cobertura.

- **Cómo se mide:** el mismo `curl -sI` de `P37-6`, sin campaña adicional.
- **Falla si:** cualquier host normativo responde 200.

---

📌 **Intestable declarada por adelantado (no la fuerzo, por la regla 2):** quería predecir si el
registro `CVE` cambia de contratista en 2027, pero **no hay forma de medirlo desde aquí** — no es
un repo, no es un fichero de licencia y la fuente sería un contrato federal inalcanzable. Se queda
fuera en vez de inventarle una medición.
