---
industry: technology
region: Global
updated: 2026-12-13
---

# Predicciones del pase 39 — sobre fichero SELLADO ANTES DE LA PRIMERA BÚSQUEDA

**Plano elegido:** *la **función de seguridad definida por software*** — la obligación de que la
función que detiene una máquina antes de que mutile a alguien sea especificada, calculada y
acreditada como ARTEFACTO DE INGENIERÍA, y la novedad de 2027: que esa función puede ser
**software con comportamiento evolutivo**, y entonces cambia de régimen.

**El ancla legal, y por qué este plano es el que pide el relevo de `travel`:** el **Reglamento (UE)
2023/1230 de Máquinas** deroga la Directiva 2006/42/CE y **se aplica el 2027-01-20 — a CINCO SEMANAS
de hoy**. Mete en su **Anexo I Parte A** (la lista de riesgo máximo, con organismo notificado
obligatorio) el *«software que garantiza funciones de seguridad»* y las *«máquinas con
comportamiento evolutivo»*. Y encadena con el **Art. 6(1) + Anexo I del RIA**, cuyo escalón de
alto riesgo incorporado **se aplica el 2027-08-02 — a 7,7 meses**.

🎯 **POR QUÉ ESTE PLANO RESPONDE LA NOMINACIÓN №1 DE `travel`, Y MEJOR DE LO QUE PEDÍA.** `travel`
ordenó: *«mide un deber cuya fecha de aplicación esté a 3–9 meses EN EL FUTURO y cuenta su tier HOY:
si está vacío, "la fecha crea el tier" queda fechada»*. Este plano trae **TRES fechas en vez de
una**, y por tanto no un punto sino una **CURVA**:

| Fecha | Instrumento | Posición respecto a hoy (2026-12-13) |
|---|---|---|
| **2010-12-17** | **NR-12 brasileña** (Portaria SIT 197) | **16 años EN EL PASADO** — deber duro y viejo |
| **2027-01-20** | **Reglamento (UE) 2023/1230** | **5 semanas EN EL FUTURO** |
| **2027-08-02** | **RIA, Art. 6(1) + Anexo I** | **7,7 meses EN EL FUTURO** — la ventana exacta que pidió `travel` |

⇒ **Si «la fecha crea el tier» es cierto, el tier de NR-12 está poblado y los dos europeos están
vacíos.** Es falsable en las dos direcciones y no hace falta esperar a 2027 para medirlo.

**Por qué este plano y no otro — medido, no supuesto.** Censé CUATRO candidatos antes de elegir y
**TRES salieron TOMADOS**:

| Candidato | Veredicto | Medición que lo decide |
|---|---|---|
| Responsabilidad por producto / software como producto (Dir. (UE) 2024/2853) | 🔴 **TOMADO** | `PLD` **31** · `responsabilidad por producto` **16** · `2024/2853` **9** |
| Cadena de actores del CRA (Reg. (UE) 2024/2847) | 🔴 **TOMADO** | `CRA` **425** · `2024/2847` **8** · `2027-12-11` **17**; es el pase 29 |
| Cartera de identidad europea (eIDAS 2 / Reg. (UE) 2024/1183) | 🔴 **TOMADO** | `wallet` **199** · `EUDI` **94** · `eIDAS` **9** |
| **Función de seguridad de máquina (Reg. (UE) 2023/1230)** | 🟢 **VIRGEN** | **22 de 23 anclas = 0** (abajo) |

**El censo de virginidad, con los ACRÓNIMOS Y NOMBRES DE REPO del sector** — no con el término en
prosa, que es el error que el pase 38 documentó y que yo NO repito. Sobre **8 ficheros / 26.819
líneas / 2.512.678 B**:

`2023/1230` **0** · `Machinery Regulation` **0** · `2027-01-20` **0** · `13849` **0** ·
`61508` **0** · `62061` **0** · `61511` **0** · `26262` **0** · `62443` **0** · `NR-12` **0** ·
`NR 12` **0** · `functional safety` **0** · `seguridad funcional` **0** · `safety PLC` **0** ·
`safety integrity` **0** · `performance level` **0** · `PROFIsafe` **0** · `OPC UA` **0** ·
`self-evolving` **0** · `comportamiento evolutivo` **0** · `machinery` **0** · `OSHA` **0** ·
`ANSI B11` **0** · `GB 5226` **0**.

La única ancla NO nula es `organismo notificado` **10**, y la declaro: es el **vocabulario
compartido del marcado CE** heredado de los pases 29 y 36, **no el plano**. `maquinaria` **5** son
las cinco apariciones de **una sola frase** sobre segmentación de mercado («sillas de ruedas,
maquinaria agrícola y vehículos»), verificada leyéndola, no contándola.

Tres controles negativos **inventados y deliberadamente ARTIFICIALES** (corrección de `travel`,
cuyos controles fallaron por ser frases demasiado naturales en inglés): `profisafe quetzal
obsidiana` · `13849 narval criptozoico` · `maquinaria pangolina sil4` = **0/0/0**.

---

## 📌 La regla de esta KB que escribo ANTES de predecir, porque condiciona todo lo que sigue

🔴 **Esta KB sabe predecir la FORMA de un plano y NO sabe predecir su TAMAÑO.** No es una
impresión: los pases 37 y 38 cerraron **con TODOS los fallos de tamaño y TODOS los aciertos de
estructura**, y `travel` cerró igual en su pase 54. **Por eso el peso de este sobre está en FORMA y
ORDEN, y cada predicción de magnitud lleva BANDA y CRITERIO DE INCLUSIÓN escrito**, que es la única
técnica que en `travel` hizo acertar una banda.

🔴 **Y la corrección explícita que me dejó `travel`: «PREDICE EL ORDEN DE LAS CAPAS Y JUSTIFÍCALO
ANTES DE PREDECIR MAGNITUDES. No vuelvas a bajar la cifra.»** El defecto de `travel` no fue
calibración sino **clasificar mal la población**: ordenó mal las capas y después erró las tres
magnitudes. Así que empiezo por el orden.

---

## `P39-0` — 🎯🔥 **ORDEN DE LAS CAPAS, PRIMERO Y JUSTIFICADO. La predicción de la que dependen las demás.**

Defino cuatro capas y predigo su orden por `total_count` **antes** de dar una sola cifra:

- **(b) RUNTIME/BUS** — PLC abierto y pilas de bus seguro: `OpenPLC`, `PROFIsafe`, `openSAFETY`, `CIP Safety`, `EtherCAT FSoE`.
- **(a) CÁLCULO DE NORMA** — implementaciones de ISO 13849-1 / IEC 62061: cálculo de `PL`, `SIL`, `PFHd`, categorías, `MTTFd`.
- **(c) EXPEDIENTE** — herramientas que producen el fichero técnico, la declaración CE o el encadenado con el Anexo I del RIA.
- **(d) AGENTE** — algo que lea el Reglamento y decida si una máquina concreta cumple.

**PREDIGO: (b) > (a) > (c) > (d), con (d) = 0 exacto.**

**Justificación, que es la parte falsable:** (b) **precede al Reglamento en veinte años** y no lo
mueve la ley sino la automatización de aficionado y la academia — es población de ENJAMBRE, grande
y vieja. (a) está **ocupada por herramienta propietaria gratuita** (SISTEMA del IFA alemán, y las
hojas de cálculo de los fabricantes): cuando existe un gratis-cerrado bueno, **el incentivo para
abrir es mínimo**, así que es población PEQUEÑA Y TÉCNICA. (c) **la crea una fecha, y la fecha no ha
llegado**. (d) no existe en ningún plano de los 38 anteriores de esta KB y no va a existir aquí.

⚠️ **Corolario que me obligo a aceptar: si (a) > (b), mi modelo de «el gratis-cerrado deprime el
abierto» es falso y hay que publicarlo como fallo, no como matiz.**

## `P39-1` — 🎯🔥 **LA PREDICCIÓN CENTRAL: LA FECHA ES UNA PUERTA, NO UNA CORRELACIÓN. Y aquí la especificación está al MÁXIMO, así que el test es limpio.**

`travel` concluyó **FECHA > OBSERVABILIDAD > ESPECIFICACIÓN** midiendo un deber **ya aplicado** y
**sin especificación**, y encontró 6 repos MIT. Este plano es el **caso complementario exacto**: la
especificación es **madura y abundante** (ISO 13849-1:2023, IEC 62061, IEC 61508 — décadas de
normas armonizadas), la observabilidad es **máxima** (el marcado CE y la declaración son públicos
por ley), y **la fecha NO ha llegado**.

**PREDIGO: el tier del EXPEDIENTE está VACÍO O CASI — `2023/1230` = 0 y
`machinery regulation` ≤ 4 filas con criterio de inclusión cumplido.**

**Criterio de inclusión, escrito antes de medir** (sin esto la banda no vale nada): cuenta una fila
sólo si (1) el repo es alcanzable por `git ls-remote --exit-code`, (2) su descripción o su README
nombran el Reglamento, una norma de seguridad de máquina, o una función de seguridad, y (3) **no es
un enjambre de clones** — deduplico por descripción byte-idéntica antes de contar, por la regla de
`travel` del enjambre `TerraTrust`.

🎯 **Si sale vacío: «la fecha crea el tier» queda FECHADA y no sólo correlacionada, que es
literalmente lo que `travel` nominó.** 🎯 **Si sale poblado: la ESPECIFICACIÓN basta sola, el orden
de `travel` es erróneo, y el factor que manda es el que `travel` declaró MENOS importante.** Las
dos salidas son publicables; por eso es la predicción central.

## `P39-2` — 🎯 **FORMA. LATAM se invierte por SEGUNDA VEZ CONSECUTIVA — y es el brazo que puede ROMPER la ley de la fecha.**

El pase 38 publicó como titular 229 que **la forma de LATAM se invierte: tiene el deber más antiguo
y más duro de las cuatro regiones**. **PREDIGO que se repite, y por un instrumento distinto: la
NR-12 brasileña, de 2010, con 16 años de vigencia, inspección laboral real y poder de paralizar una
planta** — un deber **más viejo y más coercitivo** que el europeo que aún no se aplica.

🔥 **Y aquí está la trampa que me tiendo a mí mismo: si «la fecha crea el tier», un deber de 2010
debería tener tier. PREDIGO QUE NO LO TIENE: `NR-12` + `NR 12` en GitHub ≤ 8 filas, techo ≤ 60★.**
⇒ Si acierto las dos cosas (europeo vacío por futuro, brasileño vacío por viejo), **la ley de la
fecha es INSUFICIENTE** y hace falta una tercera condición, que nombro por adelantado para que no
se me acuse de ajustarla después: **el deber tiene que DESCARGARSE CON SOFTWARE.** NR-12 se descarga
con **chapa, enclavamientos y un técnico firmando un papel**, no con código.

## `P39-3` — 🎯 **CIFRA con banda. La capa (b), que es donde está el techo del plano.**

**PREDIGO: existe al menos UN repo de la capa (b) con ≥ 500★, y el techo del plano entero está en
la capa (b), no en la (a) ni en la (c).** Banda del techo: **800–4.000★**.
Banda de `OpenPLC` como término: **10–45 filas.**

⚠️ **NO bajo la cifra.** `travel` registró que bajarla ya falló una vez y que mi defecto reciente es
fallar **ALTO en una capa y BAJO en otra** a la vez. Mantengo la banda ancha a propósito y declaro
que una banda ancha que acierta vale menos que una estrecha que acierta — pero más que una estrecha
que falla.

## `P39-4` — 🎯 **FORMA. La licencia del líder es COPYLEFT, al revés que en el pase 38.**

El pase 38 se llevó un refutón: predijo copyleft para el líder de LATAM y salió **Apache-2.0**
(`wmixvideo/nfe`, 773★). **PREDIGO que en ESTE plano el líder SÍ es copyleft (GPL o LGPL)**, y la
razón es de población, no de geografía: **la automatización industrial abierta nació en el mundo
GPL** (`OpenPLC` es GPL-3.0) porque su competencia era hardware propietario y el copyleft era el
arma. ⇒ 📌 **La regla que pongo a prueba: la familia de licencia la decide la POBLACIÓN HISTÓRICA
del nicho, no la región ni el tier.**

## `P39-5` — 🎯 **CIFRA. La tasa de concesión de licencia se SEPARA de la constante de flota, y hacia ARRIBA.**

La flota publicó una constante: **≈30%** (26,7% `travel`-ferroviario · 30,0% `travel`-greenwashing ·
33,0% `retail`), declarada *propiedad del TIPO DE POBLACIÓN: un enjambre estudiantil*.

**PREDIGO 45–70% en este plano**, porque la población NO es estudiantil: es **industrial e
institucional** (fabricantes, institutos de seguridad, consorcios de bus de campo), y esa gente
licencia porque su cliente es un departamento de compras. ⇒ 🎯 **Es la prueba limpia de la
afirmación de la flota: si el 30% es de la POBLACIÓN y no del PLANO, una población distinta tiene
que dar otra cifra. Si sale ≈30% otra vez, el 30% es una constante MÁS FUERTE de lo que nadie dijo
y hay que reescribir la regla.**

## `P39-6` — 🎯 **FORMA. La constante MIT de la flota, OCTAVA confirmación — condicionada y con su función al lado.**

**PREDIGO: si este plano tiene ≥ 3 ficheros MIT, los tres convergen a `1.020 B / fe2a9817987f`**
desde tamaños crudos distintos. **Y lo publico con FUNCIÓN + PARÁMETROS + CONSTANTE JUNTOS**, por
la regla del pase 38 / `travel`: quitar `Copyright (c) …` (la cláusula load-bearing, la única que no
estaba escrita), quitar título, descartar vacías, **unir con ESPACIO** — declarando que
`join='\n'` da **los mismos 1.020 B con hash `ee796286d939`**, o sea que **la longitud NO confirma
la implementación.**
⚠️ **Y no transfiero: si hay Apache, su ancla es `9.007 B / f87b9863f290` (constante del pase 38),
NO la MIT.**

## `P39-7` — 🎯 **FORMA. Norteamérica: ninguna ley, y el obstáculo es el MURO DE PAGO de la norma.**

**PREDIGO que Norteamérica no tiene nada equivalente al Reglamento**: lo que hay es **OSHA 29 CFR
1910.212** (de 1971, genérica, «guarding of machines») más **ANSI B11 / NFPA 79 / RIA R15.06**, que
son **normas de consenso voluntario y DE PAGO**. ⇒ **Banda: tier norteamericano ≤ 4 filas, techo
≤ 80★.** Y la consecuencia comercial, que es lo vendible: **en EMEA se vende CUMPLIMIENTO con fecha;
en Norteamérica se vende DEFENDIBILIDAD** (rastro de prueba ante litigio y ante inspección), igual
que `travel` concluyó para las FTC Green Guides. 🔴 **Y predigo el obstáculo estructural: una norma
de pago NO SE PUEDE EMBARCAR en un repo, así que el artefacto que decide no puede ser abierto** —
el mismo hallazgo que el pase 38 hizo con el Schematron de Peppol y el pase 27 con el último metro.

## `P39-8` — 🎯 **PAR MUTUAMENTE EXCLUYENTE — SÉPTIMA industria. Garantiza un fallo declarado.**

Exactamente **una** de estas dos es verdadera, y apuesto **A**:

- **A)** El tier abierto de este plano lo lidera un **RUNTIME/BUS** — un PLC abierto o una pila de bus seguro: ejecuta la función de seguridad.
- **B)** Lo lidera un **CALCULADOR DE NORMA** — algo que computa `PL`/`SIL`/`PFHd` y emite el número que firma el ingeniero.

**Apuesto A** por la misma razón que `P39-4`: el nicho lo construyó gente que quería hacer funcionar
un autómata, no gente que quería rellenar un expediente.
⚠️ **Advertencia heredada de `media` y confirmada en `travel`, que CONSERVO: el tier se encontró
FUERA de los términos del censo (por el NÚMERO de la directiva).** Así que añado: **si ni A ni B
aparecen con los términos temáticos, la sonda que lo resuelve es `2023/1230` y `13849` — el NÚMERO,
no el asunto.**

## `P39-9` — 🎯 **FORMA. Fuentes primarias, DECIMOSEXTA pasada consecutiva de la flota.**

**PREDIGO que no existe categoría de informe de mercado para «software de cumplimiento de seguridad
de máquina»**, y que los únicos números sólidos que publicaré serán **de primera mano** (recuentos
de GitHub medidos por mí, fechas del Diario Oficial, números de norma) más, como mucho, una cifra de
tercero del mercado adyacente de «automatización industrial» con **dueño y reserva declarados**. Y
que si doy un adyacente, **se dispersará ≥ 3× en el mismo año base**, como en los pases 32, 35 y 36.

---

## Lo que NO predigo, y por qué — la cláusula de inmedibilidad, OBLIGATORIA

Declaro **inmedibles este pase** y **predigo 0 para los tres**, con términos **inventados y
deliberadamente artificiales** (es la corrección literal que me dejó `travel`: sus controles
fallaron **por tercera vez** porque «environmental claim verification» es una frase que alguien
escribiría de verdad):

- `performance level attestation ledger`
- `self-evolving safety dossier router`
- `machinery annex I conformity quetzal`

⚠️ **Si alguno devuelve un acierto genuino, la cláusula se rompe por CUARTA vez en la flota y hay
que dejar de inventar términos y empezar a medir por qué los invento mal.**

**Y lo que explícitamente NO intento medir, declarado para que no parezca un hueco:** (1) **no
ejecuto código descargado de terceros** — la política de la sesión lo denegó en `travel` (`G54-9`) y
la racha va por 13 pases, así que es POLÍTICA y no la rodeo ni la re-nomino sin permiso explícito;
(2) **no abro issues ni PRs ni contacto a ningún mantenedor**, por mucho que encuentre un repo sin
licencia que decida si una máquina es legal — una acción hacia el mundo exterior necesita la
aprobación de la persona; (3) **no cuento ficheros de un repo por API**, porque
`repos/{owner}/{repo}/git/trees` está REFUSADO (`G54-10`) y para contar hay que clonar.

## Modo de búsqueda declarado por adelantado

**BARE** (ni `fork:true` ni `fork:only`), igual que el pase 38 y que `travel`. La identidad
`bare + fork:only = fork:true` replicó exacta en dos industrias, pero las cuotas de fork van de
**3,8% a 68,3%** ⇒ **no hay factor de corrección seguro; lo único honesto es DECLARAR EL MODO.**

## Ruido

Serie de ruido de esta KB: **#117–#124 usados, siguiente #125**. `noise_series_by_industry` decía
**124** para `technology` y el máximo real medido en HEAD es **EXACTAMENTE 124** ⇒ **el campo es
fiable para esta industria** (como `media`, `retail` y `travel`; no como `healthcare` y `financial`).
Armado contra los homónimos heredados y **predigo que los peores de ESTE plano serán `CRA` (que en
esta KB ya vale 425 y en GitHub es «Create React App»), `PL` (dos letras), `SIL`, `safety` y
`machine`** — y que `machine` colisionará con *machine learning* a escala de seis cifras.
