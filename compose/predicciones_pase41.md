# Predicciones selladas — pase 41 (2026-12-14)

**Plano:** la MUDANZA DE DIRECCIÓN de un vocabulario de observabilidad agéntica
(`gen_ai.*`, OpenTelemetry Semantic Conventions → repositorio dedicado).

**Ley nominada que respondo (no el ejemplo):** *cuando un estándar REUBICA su vocabulario a
una dirección nueva y deja una envoltura deprecada en la antigua, ¿la migración la decide el
PRODUCTOR que emite los nombres o el CONSUMIDOR que los lee — y queda señal legible de que la
mudanza ocurrió, sin preguntarle al dueño?*

**Sellado:** 2026-12-14T23:38Z — **antes** de la primera `WebSearch`, del primer `search/code`
y de toda medición del brazo dependiente (productores/consumidores).

## Variable independiente, MEDIDA ANTES DE SELLAR (obligación 1)

Sólo por canal `git`, sin API y sin buscador:

- `gen_ai.*` nace en `open-telemetry/semantic-conventions` el **2024-04-16** (`1c93c94ce6f1`,
  autor `nirga@users.noreply.github.com`).
- **Mudanza: 2026-05-05** (`c9e48b1d1af5`, «Move GenAI semantic conventions to its own dedicated
  repository (#3696)», `trask.stalnaker@gmail.com`), publicada en **v1.42.0 el 2026-06-12**.
- Dirección nueva: `open-telemetry/semantic-conventions-genai`. **Apache-2.0, 11.357 B,
  `sha256₁₂ c71d239df917`**, 802 commits, HEAD del **2026-12-14**.
- En la dirección vieja sobreviven 17 rutas `gen-ai`, pero el modelo sólo como
  `model/gen-ai/deprecated/*`: **una ENVOLTURA DEPRECADA en la dirección original**.
- 🔴 **Trampa ya medida, por eso NO la predigo:** el repositorio «nuevo» tiene raíz
  **2019-05-01 `8d5beeab` `ys@uber.com`**, la MISMA raíz que el repositorio de origen.
  La edad del repositorio no es la edad de la dirección.
- **Ventana desde la mudanza al cierre de este pase: 7 meses y 9 días** (obligación 3: el brazo
  productor estaba VIVO cuando llegó la mudanza — queda por medir cuánto).

## Canal de censo y unidad, DECLARADOS ANTES DE CONTAR (obligaciones 5 y 6)

- Censo por **símbolo** (obligación 15), no por nombre de repositorio.
- Unidad del censo de código: **FICHEROS** (`search/code` devuelve `total_count` de ficheros).
- Unidad del censo de nombres: **REPOSITORIOS** (`search/repositories`).
- 🔴 **Las dos unidades NO son conmensurables; todo ratio entre ellas se publica con unidad
  explícita o no se publica.**

## Predicciones

| id | Predicción | Falsable por |
|---|---|---|
| `P41-1` | **(H3 acotada)** el vocabulario NO migró de dirección: el censo de código de la cadena `semantic-conventions-genai` devuelve **< 150 ficheros**, mientras el censo del atributo `gen_ai.system` devuelve **> 2.000 ficheros**. Es decir: **el nombre viaja, la dirección no** | `search/code`, en FICHEROS |
| `P41-2` | 🎯 **PAR MUTUAMENTE EXCLUYENTE (octava industria, garantiza un fallo declarado):** de los tres instrumentadores mayores (`traceloop/openllmetry`, `Arize-ai/openinference`, `open-telemetry/opentelemetry-python-contrib`), **EXACTAMENTE UNO** referencia la dirección nueva en su código. Ni cero, ni dos, ni tres | `search/code` con `repo:` |
| `P41-3a` | La familia dominante del cohorte productor es **Apache-2.0 (≥ 4 de 6)** y aparece **≥ 2 veces a 11.357 B exactos** | `git cat-file` del LICENSE |
| `P41-3b` | Hay **≥ 1 MIT** en el cohorte productor, y su longitud **NO** coincide con ninguna otra MIT del cohorte (la MIT mide el nombre del titular) | bytes del LICENSE |
| `P41-4` | **LATAM = 0** repositorios del plano firmados por organización latinoamericana, sobre el cohorte que yo censa; **y el control intrarregional dispara** (LATAM sí produce contenido/charlas de observabilidad de IA, no vocabulario) | censo + control inventado |
| `P41-5` | Orden regional de PRODUCTORES: **Norteamérica ≥ 70 % del cohorte > EMEA > APAC > LATAM**, y **aparece ≥ 1 espejo o fork chino** de las convenciones | atribución por correo de committer |
| `P41-6` | El repositorio del vocabulario tiene **MÁS commits que al menos 2 de los 3 instrumentadores** — el estándar se escribe más que lo que lo implementa | `rev-list --count` |
| `P41-7` | **Techo de estrellas:** la dirección nueva **< 200★**; `langfuse/langfuse` **> 10.000★** ⇒ **> 50×** entre el producto que consume el vocabulario y el vocabulario | `search/repositories`, en ESTRELLAS |
| `P41-8` | **Celda vacía nombrada por adelantado:** «un repositorio que emite `gen_ai.*` **Y** declara el `schema_url` NUEVO». Predigo que **aparece ≥ 1** ⇒ (H3) queda ACOTADA, no absoluta. Si no aparece ni una vez, eso **no** prueba (H3) | `search/code` |
| `P41-9` | El discriminante de la mudanza **no es ningún nombre de atributo** (`gen_ai.*` es idéntico a ambos lados) **sino el `schema_url`** ⇒ **todo censo por nombre de atributo es CIEGO a la mudanza**, y lo será por construcción | lectura del modelo |
| `P41-10` | **No hay cifra de mercado autónoma y citable** para «observabilidad de LLM/agentes» con metodología fechada; sólo «observability» con cifra y «AI observability» como subsegmento sin cifra propia | `WebSearch` |
| `P41-11` | Serie de ruido **#140–#147**: `gen_ai` y `semconv` **limpios (≥ 5/6 en plano)**; `span`, `weaver` y `trace` **sucios (≤ 2/6)**; **3 negativos inventados = 3 ceros** | censo de nombres |
| `P41-12` | Entorno sin cambio: **`gh api repos/*/*` y `users/*` siguen 403**, **decimoquinto pase sin host primario de regulador**, `search/code` y `search/repositories` funcionan | el propio pase |

## Ramas indecidibles, pre-declaradas (no se resuelven por defecto)

- **(a)** Si no hay productores **pre-mudanza y post-mudanza del MISMO dueño**, se mide época y no
  migración ⇒ **declarar la cohorte primero y, si no existe, decirlo y NO caer a (H3)**.
- **(b)** Obligación 3 aplicada a sí misma: **medir si el brazo productor seguía vivo el
  2026-05-05**. Si estaba muerto, la pregunta causal **no tiene respuesta**.
- **(c)** `N` declarado por adelantado: **6 repositorios productores** y **1 dirección destino**.
- **(d)** Confusión por dueño común: `open-telemetry` es dueña del vocabulario **y** de
  `opentelemetry-python-contrib` ⇒ **declarado aquí, antes de medir**.
- **(e)** Por región, **nunca promediado**.
- **(f)** Si no hay host primario (decimoquinto pase), respondo por canal `git`, que para esta
  pregunta **es primario y suficiente**: el vocabulario vive en un repositorio.
- **(g)** Toda afirmación de ausencia con **denominador y unidad**.
- **(h)** 🔴 **Trampa propia de este pase, declarada:** no confundir que una ruta EXISTA en la
  dirección vieja con que esté VIVA — en HEAD está bajo `deprecated/`. **Abrir el árbol, no el
  nombre.**
