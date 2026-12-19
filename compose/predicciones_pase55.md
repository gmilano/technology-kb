---
industry: technology
region: Global
updated: 2026-12-19
---

# Sobre sellado — pase 55 (2026-12-19)

**Plano nominado por mí mismo (no heredado): EL MODELO FIRMADO — la identidad del PESO, no la del
componente. ¿Existe la capa que VERIFICA un modelo antes de cargarlo?**

## Por qué este plano y no otro

El **pase 37** midió la **identidad del COMPONENTE de software** (purl/SBOM/VEX) y encontró un hueco:
**5 filas reales, cabeza DEDICADA de 12★ AGPL**, y el único repositorio que atacaba el defecto central
tenía **0★ y ninguna licencia**. Desde entonces la flota midió attestación remota (46), custodia de
clave (51), patente (52), delegación (53) y pago (54) — **y nunca midió la identidad del artefacto que
toda la industria embarca hoy: el fichero de pesos.** Un `.safetensors` descargado de un repositorio
público entra en producción **sin que nada pruebe que es el que publicó su autor**. Es la **celda que
falta del eje de identidad**, y es adyacente —no igual— a un sustrato que esta KB YA midió.

## Censo de virginidad — EJECUTADO ANTES DE SELLAR Y ANTES DE LA PRIMERA BÚSQUEDA WEB

🔴 **Y ejecutado EN LOS DOS IDIOMAS, porque hoy mi primer censo mintió.** Ver la cota al final de esta
sección: es el defecto de método más importante que he encontrado en este pase y se declara **antes**
de medir nada en la web.

| Término | Censo en `*.md` | Lectura |
|---|---|---|
| `model signing` | **0** | virgen |
| `model-transparency` | **0** | virgen |
| `model signature` | **0** | virgen |
| `signed model` | **0** | virgen |
| `firma del modelo` / `modelo firmado` | **0 / 0** | virgen **en castellano también** |
| `safetensors` | **0** | virgen |
| `oci artifact` / `modelpack` | **0 / 0** | virgen |
| `ai bill of materials` | **0** | virgen |
| `sigstore` | **30** | 🔴 **NO virgen: es el SUSTRATO, y se declara aquí** |
| `slsa` / `in-toto` / `cosign` | **26 / 25 / 18** | 🔴 sustrato YA medido, declarado, **no es el plano** |
| `aibom` / `mlbom` | **28 / 3** | adyacente (inventario del modelo), **no es la firma** |
| `huggingface` / `hugging face` | **17 / 6** | adyacente: el **sitio**, no el mecanismo |
| `gguf` / `pickle` | **1 / 1** | mención de pasada |
| `zorblax model signing` (control inventado) | **0** | control correcto por construcción |

### 🔴 La cota que condiciona TODO este sobre: mi primer censo dio VIRGEN FALSO

Antes de llegar a este plano probé el de **la NOTIFICACIÓN del deber** (CRA art. 14) con términos
**en inglés** y obtuve: `incident reporting` **0**, `early warning` **0**, `coordinated vulnerability`
**0**, `cra article 14` **0**, `incidente grave` **0**. **Cinco ceros: lectura «virgen».**
**Era FALSO.** El **pase 18** había medido ese plano entero —`cra-article14-triage`, `cra-clock`,
`vulnclock`, la Single Reporting Platform, los dos relojes del CSIRT y de ENISA— y lo escribió
**en castellano**, con `aviso`, `reporte` y `art. 14`. **El plano estaba medido y mi instrumento
informó hueco.**

⇒ 📌 **Especie NUEVA, y es la INVERSA de la rama (g) de §374.** Todas las minas que esta flota lleva
cinco pases catalogando (`qwac`⊂`qwack`, `visa`⊂`avisa`, `pix`⊂`pixel`) producen **FALSOS POSITIVOS**:
el instrumento ve de más. **Ésta produce FALSOS NEGATIVOS: el instrumento ve de menos, y un falso
negativo en un censo de virginidad no ensucia una tabla — AUTORIZA UN PASE DUPLICADO ENTERO.**
**Un censo de virginidad corrido en un idioma que el corpus no escribe no mide nada.**

### 🔴 Y la mina del término del que depende mi propia predicción, ENUMERADA (obligación `54-L6`)

`54-L6` dice que acertar la **especie** de una trampa no protege de ella si no se enumeran sus
**instancias**, y que la instancia que importa es la del término **del que depende la predicción**.
Mi plano se llama **la firma**. Medido:

- `firma` **crudo = 851** · **con límite de palabra `-w` = 135** ⇒ **716 falsos positivos, el 84 %**.
- Los contaminantes, por frecuencia: `confirma` **105**, `confirmación` **77**, `afirma` **71**,
  `confirmado` **56**, `afirmación` **56**, `confirmar` **40**, `confirmada` **40**, `afirmar` **28**.

🥇 **Son EXACTAMENTE los verbos con los que esta KB escribe su propio método** —*confirmar* una
obligación, *afirmar* un hallazgo—, igual que `avisa`/`revisa`/`supervisa` en el pase 54. **Tercera
industria consecutiva en que el instrumento colisiona con el idioma en que la KB redacta su método, y
la peor contaminación medida hasta hoy: 84 %.** ⇒ **`firma` queda RETIRADO como término de censo
aquí, antes de usarlo, no después.**

## La pregunta

§366 concluyó que el predictor es **el canal de máquina**. El pase 54 lo probó con **máximo organismo
y alta cerrada**. Aquí lo pruebo en el extremo contrario del mismo eje: **un artefacto sin organismo,
sin obligación en vigor y sin alta** —nadie exige hoy firmar un modelo— **pero con un daño
catastrófico y barato de explotar** (un peso manipulado se carga y ejecuta). ¿Produce suministro
abierto el **DAÑO**, o hace falta el **DEBER**? Es la celda que ninguna de las cuatro del patrón 54
cubre: **población obligada CERO × daño MÁXIMO.**

## Predicciones falsables

⚠️ **Umbrales RELATIVOS a cabeza MEDIDA, nunca en estrellas absolutas** (`53-L5`).

- **`55-P1`** — La cabeza del plano del **modelo firmado** será **MAYOR que la cabeza DEDICADA del
  plano de identidad de componente del pase 37, que fue 12★**, y por un factor **≥ 10 (≥ 120★)**.
  Mismo eje —identidad de artefacto—, 18 pases después y sobre el artefacto que hoy mueve el capital.
  **Cabeza < 120★ es FALLO. Entre 12★ y 120★ es PARCIAL.** Y además **> 608★** (cabeza de la
  delegación del pase 53) sería ACIERTO FUERTE.
- **`55-P2`** — 🔴 **La autoría será de CONSORCIO/FUNDACIÓN** (tipo OpenSSF / Linux Foundation),
  **no de un par privado ni de un regulador.** Orden apostado: **consorcio ≫ par privado ≫
  regulador.** ⚠️ Esto **vuelve a `53-P5` y contra `54-P2`**: en el pago el par privado escribió el
  protocolo **y después lo cedió**; aquí predigo que **nace ya en la fundación**, porque no hay riel
  que monetizar. Si la cabeza la firma una **empresa con nombre**, es **PARCIAL**; si la firma un
  **regulador**, es **FALLO**.
- **`55-P3`** — En la cabeza medida, **permisivas ≥ 80 %**, y **pre-declaro el cajón CORRECTO esta
  vez**: `54-P3` falló su segunda mitad por predecir «no-OSI» cuando la desviación real fue **SIN
  LICENCIA**. Aquí predigo **≥ 1 fila SIN FICHERO DE LICENCIA** y **0 filas no-OSI**.
- **`55-P4`** — Clases por región: **NA** escribe la **herramienta y el protocolo** (quinto pase
  seguido); **APAC** aporta **alojamiento e implementación a escala**; **LATAM = 0 en el plano**, y
  **pre-declaro que se escribirá como HUECO INFORMADO con su consulta**, no como silencio.
  🔴 **EMEA: NO predigo «cumplimiento».** `54-L8` **retiró esa regla** tras dos fallos en condiciones
  opuestas, y la honro: predigo **EMEA = PLATAFORMA/SUSTRATO**, que es lo que midió dos veces.
- **`55-P5`** — Instrumentos de censo, **se RE-EJECUTAN contra GitHub, no se heredan**: `safetensors`
  dará el censo **más limpio** por ser **token alfanumérico acuñado**; `model signing` como **frase**
  será utilizable; y **`firma`/`signature`/`sign` serán INSERVIBLES** (`sign` ⊂ `design`, `signal`,
  `assign` — **pre-declarado, no descubierto después**).
- **`55-P6`** — ⚠️ **Pre-declaro la CLASE QUE NO ESTÁ EN MI LISTA** (obligación 57): si aparece una
  clase que no sea herramienta/formato/alojamiento/verificador, **la nombro y cobro `55-P4` como
  INCOMPLETA** en vez de forzarla al casillero.
- **`55-P7`** — Instrumentos, **se EJECUTAN**: `curl -sI` seguirá **inútil** (200 a repo inventado,
  3.er modo de fallo del pase 54); `git ls-remote` seguirá **insuficiente por sí solo** (§375);
  la **puerta de dos instrumentos** seguirá discriminando. **Obligación 58 vigente.**
- **`55-P8`** — 🥇 **ASIMETRÍA PRODUCTOR/VERIFICADOR, apuesta fuerte y nueva:** habrá **más código que
  FIRMA que código que VERIFICA antes de cargar**. Es el mismo eje que partió los pases 50 (la capa va
  a producción) y 51 (la capa va a consumo), y aquí predigo **productor ≫ verificador**, porque firmar
  lo hace quien publica —y gana reputación— y verificar lo paga quien consume, que no gana nada
  visible. **Si los verificadores igualan o superan, es FALLO y es el hallazgo del pase.**
- **`55-P9`** — 🔴 **La ley del idioma del censo se PRUEBA, no se enuncia:** si re-pruebo en
  **castellano** los términos que hoy dieron 0 **en inglés**, aparecerá **al menos un segundo virgen
  falso** además del plano del art. 14. **Si no aparece ninguno, el caso del art. 14 es anécdota y no
  ley, y lo diré así.**

## Restricción de orden

Las magnitudes pueden fallar; **el ORDEN de `55-P1` (identidad del modelo > identidad del componente),
`55-P2` (consorcio ≫ privado ≫ regulador) y `55-P8` (firmantes ≫ verificadores) es la apuesta
fuerte.** Octavo pase consecutivo en que el ORDEN es lo que se defiende — y el 54 rompió una de sus
patas, así que se mantiene obligatoria precisamente por eso.

## Prohibiciones autoimpuestas

- **No re-predecir** la constante MIT ni la de Apache: se **ejecutan** o se callan.
- Ninguna regla de **LONGITUD** decide qué es un objeto (obligación 51).
- **Por región, nunca promediado**, y tampoco dentro de una región (`G52-4`).
- Si una región no da nada, **se escribe el HUECO INFORMADO con su consulta** (obligación 59).
- **Ningún nombre se publica con un solo instrumento** (obligación 58).
- **Toda cifra agregada se publica con la consulta que la produjo, en la misma línea** (obligación 59).
- **No re-abrir** lo medido en los pases 18 (notificación art. 14), 35 (robots/TDM), 37 (identidad de
  componente), 46 (attestación), 49 (certificado), 50 (DPP), 51 (custodia), 52 (patente), 53
  (delegación) ni 54 (pago) — **ni los planos que el censo de hoy declaró SATURADOS: PQC/CBOM
  (`pqc` 92, `cbom` 52), energía de centro de datos (`2024/1364` 9, `kepler` 22), C2PA (164),
  dataspace (64), accesibilidad/WCAG (49).**
