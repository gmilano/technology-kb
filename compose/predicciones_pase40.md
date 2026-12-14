# Predicciones selladas — pase 40 (`technology`)

**Plano:** la **seguridad del origen de ruta en el enrutamiento interdominio** (RPKI · ROV · ROA · ASPA · BGP).
**Nominación heredada de `travel` (pasada 73):** *¿existe una señal **ex ante**, legible el día en que un
repositorio se publica y antes de que acumule actividad, que distinga un repositorio que su propietario
**OPERA** de uno que su propietario **meramente PUBLICÓ**?*

**Sellado antes de:** la primera `WebSearch` · la primera `search/code` · el primer `git clone` ·
la primera lectura de un árbol de primer *commit* · la primera medición regional.

---

## 0. Lo que SÍ está medido ANTES de sellar, y por qué (obligación 1 de `travel`)

La obligación 1 dice: **mide la variable independiente antes de sellar**, para no sellar una pregunta
indefinida. Aquí eso significa **fijar la cohorte y comprobar que existe y que coexistió** (rama (a) y
rama (b) de la nominación). Medido con `search/repositories` únicamente — **identidad, estrellas,
licencia SPDX declarada por la API, `created_at`, `pushed_at`, `archived`**:

| Propietario | Vivo | Muerto / archivado | ¿Coexistieron? |
|---|---|---|---|
| **RIPE NCC** (EMEA, RIR) | `rpki-commons` (2012-11-22 → 2026-12-14) · `rpki-publication-server` (2015-05-12) · `rpki-core` (2022-01-11) · `ipresource` (2012-11-19) | `rpki-validator` (2012-11-22 → 2021-07-15) · `rpki-validator-3` (2017-09-20 → 2021-07-15) | 🥇 **SÍ, y con el control más fuerte posible: `rpki-commons` y `rpki-validator` nacieron EL MISMO DÍA** |
| **NLnet Labs** (EMEA, fundación) | `routinator` (2018-07-26) · `rpki-rs` (2018-07-27) · `bcder` (2018-07-27) · `krill` (2018-12-11) · `rtrtr` (2019-06-21) | `routecore` (2021-10-14, ARCH) · `rpki-rewind` (2025-08-22, ARCH) · `rotonda` (2021-07-08, «Moved to Codeberg») | SÍ (2018 ⟷ 2021, solapan) |
| **NIC México** (LATAM, NIR) | `FORT-validator` (2018-09-04 → 2026-12-10, MIT) · `libasn1fort` (2018-09-21, MIT) | familia `rdap-*` (10 repos Apache-2.0, 2016-10 → 2017-10; último empuje 2019-2023) | SÍ (2016-2018 ⟷ 2018, solapan) |
| **Cloudflare** (Norteamérica, operador) | `isbgpsafeyet.com` (2020-04-04) | `gortr` (2018-08-03, **ARCH**) · `cfrpki` (2019-02-14, **ARCH**) | SÍ |

⇒ **Rama (a) SATISFECHA**: hay 4 propietarios con pares mismo-propietario / misma-región / mismo-deber y
destinos opuestos. **Rama (b) SATISFECHA Y FECHADA**: los arcos coexisten; el par RIPE de 2012-11-22
elimina **a la vez** propietario, región, deber y **época**.
⚠️ **Rama (g) DECLARADA ANTES DE MEDIR:** `rpki-commons` y `rpki-validator` comparten propietario **y casi
seguro cometedores**. Eso **confunde** cualquier conclusión sobre personas; por eso la pregunta se responde
sobre **la FORMA del repositorio**, nunca sobre quién lo firma.
**Rama (c) DECLARADA: N = los TRES PRIMEROS COMMITS** de cada repo, leídos por el canal `git`
(`git log --reverse`, `git ls-tree -r` del árbol del tercer *commit*). **Ni README, ni release, ni insignia.**

**NO medido al sellar:** ningún árbol de *commit*, ninguna dependencia entrante, ningún byte de licencia,
ninguna cifra regional, ninguna fecha regulatoria, ningún total de ruido, ningún recuento de *commits*.

---

## 1. Predicciones

| id | Predicción | Falsador |
|---|---|---|
| **`P40-1`** 🎯 **CENTRAL** | **Gana `H2` (dependencia entrante desde los propios repos del dueño) y `H1` (aparato operativo al nacer) FRACASA COMO LEY GENERAL.** En el par RIPE del mismo día: `rpki-commons` es importado por **≥2** repos del propio RIPE NCC; `rpki-validator` por **≤1**. Y `H1` **no separa el par**: ambos primeros *commits* se parecerán (Java/Maven de 2012, `pom.xml`, **sin CI**), porque la CI-al-nacer es un artefacto de **ÉPOCA** — en 2012 no existía GitHub Actions. ⇒ **la señal ex ante es RELACIONAL (quién te importa), no ORNAMENTAL (qué ficheros traes)** | Que `rpki-validator` tenga ≥2 importadores internos, o que `rpki-commons` tenga ≤1; o que alguno de los dos primeros *commits* de 2012 traiga CI |
| **`P40-2`** ⚖️ **PAR MUTUAMENTE EXCLUYENTE** (garantiza un fallo declarado) | Los dos validadores de producción del plano, `rpki-client` (OpenBSD, ISC) y `routinator` (NLnet Labs, BSD-3), se excluyen como recomendación. **Predigo que `rpki-client-portable` tiene MÁS *commits* que `routinator` pese a tener MENOS estrellas** (72 ⟷ 592), en banda **0,8× – 2,5×**, y ambos **>1.000** *commits* | Ratio fuera de banda, o cualquiera de los dos por debajo de 1.000 *commits* |
| **`P40-3`** | **Constante de licencia, doble apuesta.** (a) Los ficheros **BSD-3-Clause de NLnet Labs** (`routinator`, `rpki-rs`, `rtrtr`, `bcder`) normalizan a **UNA sola constante** (misma longitud y hash tras quitar la línea `Copyright`), en banda **1.250–1.600 B**. (b) Los **dos ficheros MIT de NIC México** dan **exactamente** la constante de flota **1.020 B / `fe2a9817987f`** ⇒ **novena confirmación** | Dos hashes BSD-3 distintos entre repos del mismo dueño; longitud fuera de banda; o MIT de NICMx ≠ constante |
| **`P40-4`** 🌎 | **LATAM se invierte por TERCERA vez consecutiva, y en una forma NUEVA: por ADOPCIÓN, no por antigüedad del deber.** La región LACNIC aparecerá con la **cobertura ROA/ROV más alta de los cinco RIR**, ≥ **50 %** y ≥ **15 puntos** por encima de la región más baja. Y **LATAM es la única región cuyo registro publica un validador de producción propio con licencia permisiva** (`FORT-validator`, MIT) | Que LACNIC no sea la primera; que la brecha sea <15 puntos; o que otro RIR publique validador propio permisivo |
| **`P40-5`** 🇺🇸 | **Norteamérica: sin regla federal vinculante en vigor** (la FCC propuso en 2024 pero lo que existe son planes/informes, no una obligación técnica para todo operador) ⇒ **el tier lo sostiene un LABORATORIO, no un regulador**: `usnistgov/NIST-BGP-SRx` y `NIST-BRIO`. Y predigo que **su fichero de licencia NO es una licencia OSI sino un aviso de dominio público del Gobierno de EE. UU.** ⇒ **no embarcable por contrato, aunque sea «libre»** | Una regla FCC vinculante y aplicable hoy; o un `LICENSE` OSI estándar en los repos del NIST |
| **`P40-6`** 🌏 | **APAC participa con MEDICIÓN, no con implementación: CERO validadores de producción propiedad de un RIR/NIR de APAC** (APNIC, JPNIC, KRNIC, CNNIC, TWNIC). Lo que hay son rastreadores y talleres, techo **≤10★** | Un validador de producción firmado por un registro de APAC |
| **`P40-7`** 🤖 | **El tier de AGENTE está vacío en el sentido de esta KB**: ningún agente autónomo decide una política de enrutamiento. Lo que existe son **servidores MCP**, en banda **2–8 filas**, **todos ≤5★**, **todos nacidos en 2026**, y **ninguno** propiedad de un operador o registro | Un agente que aplique política de ruta; o un MCP firmado por un operador/RIR; o >8 filas; o alguno >5★ |
| **`P40-8`** 📜 | **La tasa de licencia se separa POR TIPO DE PROPIETARIO dentro del mismo plano**: entre repos propiedad de **registros (RIR/NIR)** la proporción con identificador **SPDX OSI** será **≤45 %**; entre los **comunitarios**, **≥60 %**. El registro licencia PEOR que la comunidad a la que sirve | Registros ≥45 % y comunidad ≤60 % a la vez, o el orden invertido |
| **`P40-9`** 🕳️ **CELDA VACÍA, nombrada por adelantado** | *«Un repositorio que trae despliegue y/o CI en su primer commit y muere igualmente»*. **Predigo que ESTÁ OCUPADA, por `cloudflare/gortr`**: su descripción se declara a sí misma portante (*«The RPKI-to-Router server used at Cloudflare»*) y está **ARCHIVADO**. Si su primer *commit* trae CI y/o Docker ⇒ **`H1` queda ACOTADA**. Si no lo trae, la celda sigue vacía y `H1` sobrevive **ese** control | Primer *commit* de `gortr` sin CI ni despliegue |
| **`P40-10`** 💰 | **Existe categoría de mercado pero NO cifra citable**: «route/BGP security» aparecerá sólo **dentro** de informes de seguridad de red, **sin una cifra autónoma con metodología publicada** ⇒ **no publico ningún tamaño de mercado y digo por qué**. (Corrige el fallo de `P39-9`, que predijo ausencia de categoría) | Una cifra autónoma con metodología alcanzable sin comprar el informe |
| **`P40-11`** 🔵 | **Serie de ruido #132–#138.** `BGP` ≥50.000 · `ROA` ≥100.000 (basura léxica: *broad*, *road*) · `RPKI` **precisión 6/6** (nombre distintivo) · `ASPA` **≤2/6 reales** (apellido y *aspa* en castellano/italiano) · `"MANRS"` **≤60 total con ≥4/6 reales** | Cualquiera de los cinco fuera de su banda |
| **`P40-12`** 🔴 | **Decimocuarto pase sin host primario**: ni el Diario Oficial de la UE, ni la FCC, ni el portal de un RIR serán alcanzables ⇒ **la mitad legal de este plano es SECUNDARIA y se declara**. Y `gh api repos/*/*` y `users/*` siguen **403** | Un host primario alcanzado, o `gh api repos/*` respondiendo 200 |

---

## 2. Cláusula de inmedibilidad (declarada, no es predicción)

Si al medir resulta que **`rpki-commons` y `rpki-validator` no comparten fecha de primer *commit* real**
(la fecha de la API es de creación del repo, no del *commit*), el control del mismo día **se degrada a
control de mismo mes** y **lo digo**, sin re-ajustar la predicción.
Si **ningún** repo de la cohorte permite leer sus tres primeros *commits* por el canal `git`
(repos archivados que ya no sirven *pack*), la pregunta de la nominación queda **NO RESPONDIDA** para esa
arista, **y no se sustituye por una inferencia de la API**: rama (a) de la nominación obliga a decirlo.
Si `H1` y `H2` resultan **ambas** inseparables de la actividad posterior, **el veredicto es `H3`** y la
política para cliente es la que `travel` ya dejó escrita: **no depender de un repositorio de un registro
que no sea el servicio mismo.**

---

**Autor:** pase 40 · **Fecha de sellado:** 2026-12-14T22:48Z
