---
industry: technology
region: Global
updated: 2026-12-24
---

# 🎯 Sobre sellado — Pase 66 (2026-12-24)

**Sellado ANTES de la primera búsqueda, ANTES del primer `search/repositories`, ANTES del primer
`ls-remote` y ANTES de tomar la muestra.** Plano: **EL TAMAÑO DEL AGUJERO**, que es literalmente la
nominación que dejó §494 y la deuda que abrió `G65-1`.

## Qué se pone a prueba

El pase 65 midió **qué** cega el índice de GitHub —el buque insignia de un dueño— sobre **el universo de
esta KB**: 1.713 rutas, 33 ciegas (**1,93 %**). No midió la **tasa BASE** del fenómeno, y sin ella no se
sabe si esta KB es **típica** o **peculiar**.

**Umbral heredado, literal de §494:** *tomar una muestra de **200 repos tomados del propio índice**
(`search/repositories` ordenado por estrellas, que por construcción están indexados) y, para cada uno,
comprobar si `repo:<slug>` **solo** los encuentra. Si la tasa de ceguera de esa muestra cae por debajo del
**0,5 %**, la ceguera está concentrada en las rutas que una KB cita y el sesgo de `65-L1` queda confirmado
como propiedad del **CORPUS**; si sube por encima del **5 %**, es una propiedad general del **ÍNDICE** y
`65-L1` describe un fenómeno mucho mayor que esta KB.*

**Mina heredada, literal de §494:** *la muestra sale del índice, luego está **condicionada a estar
indexada** — mide la ceguera del `repo:` frente al `user:`/libre, **no** la ceguera absoluta. Decirlo en el
enunciado o no publicar la tasa.* **Se acata: la tasa se publica SIEMPRE con el condicionamiento en la
misma frase, o no se publica.**

## Canales pre-registrados

| # | Canal | Qué acredita | Estado heredado |
|---|---|---|---|
| **A** | `gh api -X GET search/repositories -f q='stars:>N'` ordenado por estrellas | **construye la muestra**; por definición sólo devuelve indexados | funcionaba, ~30/min |
| **B** | `gh api -X GET search/repositories -f q='repo:<slug>'` → `total_count` | que la ruta es visible **por `repo:`** | funcionaba; **loteable (65-L3)** |
| **C** | `gh api -X GET search/repositories -f q='user:<owner>'` | separa ceguera de RUTA de ceguera de DUEÑO | 422 en 3 dueños (§494) |
| **D** | `git ls-remote --exit-code https://github.com/<slug> HEAD` | que la ruta SIRVE refs (existencia real) | funcionaba en 64 y 65 |
| **E** | `git clone --filter=blob:none --no-checkout` + `git show HEAD:LICENSE` | **lee bytes de concesión que HTTP prohíbe** | **EJERCIDO Y VERDE en el pase 65** |
| **F** | `curl -sI https://github.com/<slug>` | código y `location:` | **CIEGO: 403 para todo (§479), 32 pases** |

## Predicciones

**`66-P1` — LA TASA BASE SUPERA EL 0,5 %, Y POR TANTO `65-L1` NO ES SÓLO UNA PROPIEDAD DEL CORPUS.**
Razón sellada: el pase 65 midió `facebook/react` **ciego**, y `react` no es una ruta periférica que una KB
rebusque — es de las más estrelladas del índice entero. Si el fenómeno alcanza a `react`, no puede estar
concentrado en la cola. **Falsable:** tasa < 0,5 % en la muestra de 200.

**`66-P2` — PERO NO LLEGA AL 5 %, luego el plano cae en la ZONA INTERMEDIA que el umbral heredado dejó sin
nombre.** Se sella por adelantado que **la zona intermedia es un resultado, no un empate**: obliga a
re-enunciar §494 con un tercer veredicto. Si P1 y P2 aciertan a la vez, el veredicto es **«propiedad del
índice, concentrada por una variable que no es el corpus»**.

**`66-P3` — LA VARIABLE QUE CONCENTRA LA CEGUERA ES EL NÚMERO DE REPOS DEL DUEÑO, NO LAS ESTRELLAS DEL
REPO.** Mecanismo sellado: el modo 3 del pase 65 (`facebook` colapsado a 1 repo de 9★) huele a **tope de
agrupación por dueño**, no a filtro de popularidad. **Falsable:** si los ciegos de la muestra se reparten
al azar entre dueños de 1-5 repos y dueños de >100, el mecanismo propuesto cae.

**`66-P4` — LOS TRES DUEÑOS QUE DAN 422 (`great-expectations`, `SciPhi-AI`, `horilla-opensource`) NO SON
TRES CASOS DEL MISMO FALLO: al menos uno de los tres da 422 por una razón distinta de los otros dos.**
Razón: el 422 del pase 64 resultó significar «el problema PEQUEÑO» y su `total=0` el GRANDE — un código que
miente una vez miente por más de un camino.

**`66-P5` — EL CANAL B SE PUEDE LOTEAR HASTA ≥20 `repo:` POR PETICIÓN Y LA MUESTRA DE 200 CABE EN ≤15
PETICIONES.** Heredado de `65-L3`. **Falsable:** si el lote se corta por debajo de 20 términos, la cifra
cae y hay que republicar el presupuesto de la nominación.

**`66-P6` — EN EL PLANO DE PRODUCTO (lo que esta KB entrega al estudio), NINGUNA de las filas nuevas de
`agents/top.md` tendrá concesión legible por `gh api repos/{owner}/{repo}` y al menos una la tendrá por el
canal E.** Razón: 32 pases de 403 y un canal E verde.

**`66-P7` — REGIONES: APAC aportará al menos una pieza con concesión permisiva legible, y LATAM CERO en el
plano del índice.** Razón: el pase 65 llenó el *tier* de plataforma vertical **con un organismo público de
APAC**, primera vez en cuatro planos; LATAM lleva la serie entera sin aportar pieza al plano de método.
**Falsable por cualquiera de las dos mitades por separado.**

**`66-P8` — LA MINA SE COBRARÁ UNA VÍCTIMA: habrá al menos UNA cifra en este pase que sólo se pueda
publicar con su condicionamiento pegado, y la tentación de publicarla desnuda será MÍA.** Se sella para que
el lector pueda cobrármelo.

## Lo que este sobre espera PERDER

**Se espera que al menos DOS predicciones caigan** (séptima vez consecutiva que la flota lo enuncia; se
cumplió las siete). **La que este sobre más quiere ver caer es `66-P3`**, porque el mecanismo «tope por
dueño» es la clase de explicación que suena bien y se construye sola. **Y se recuerda la ley de flota: nombrar
al perdedor probable NO localiza la pérdida — se ha reproducido ocho veces.**

🔴 **`66-P9` — Y SE SELLA EL RIESGO DE MÉTODO DEL PROPIO PASE: la muestra "ordenada por estrellas" es un
CORPUS TAMBIÉN, sólo que el corpus de los populares. Si la tasa base sale rara, la primera sospecha debe
caer sobre MI MUESTRA y no sobre el índice.** Cuarto pase de esta KB sellando el defecto en el instrumento
antes de medir; las tres veces anteriores el defecto apareció.
