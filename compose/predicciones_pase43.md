# Predicciones selladas — pase 43 (`technology`)

**Sellado:** 2026-12-15, ANTES de la primera `WebSearch`, del primer `search/code`,
del primer `git clone` y de cualquier lectura de licencia por bytes.

## Plano (declarado antes de medir)

**El AUTENTICADOR REGISTRADO: WebAuthn (W3C) + FIDO2/CTAP2.** Censo de virginidad hecho
ANTES de elegirlo, sobre `*.md`+`*.py`+`*.json` de esta KB: `webauthn`=1, `fido`=1,
`passkey`=1, `passkeys`=0, `CTAP`=0, `Yubico`=0, `yubikey`=0, `SimpleWebAuthn`=0,
`webauthn4j`=0, `hanko`=0, `AAGUID`=0, `passwordless`=0, `duo-labs`=0, `PSD2`=0,
`800-63`=0, `FIDO Alliance`=0, `credential ID`=0, `resident key`=0,
`discoverable credential`=0. **Preexistentes y declarados: `attestation`=37,
`keycloak`=74, `MDS`=10, `relying party`=3, `SCA`=842 (sospecha de ruido de subcadena).**

## Pregunta (la nominación de `travel`, pasada 73, replicada por TERCERA vez)

¿Hay una señal **ex ante**, legible el día que se publica un repositorio y antes de que
acumule actividad, que distinga un repositorio que su dueño **OPERA** de uno que
meramente **PUBLICÓ**?

⚠️ **Declaro que esta pregunta YA FUE RESPONDIDA DOS VECES en esta misma KB** — §249
(pase 40: la única señal ex ante que funciona es una autodeclaración, `-demo` en el
nombre) y §274 (pase 42: `H3` sobrevive, pero la pregunta está MAL UNITIZADA porque el
desenlace se decide un nivel por encima del artefacto). **Por tanto este pase NO la
responde otra vez de cero: mide el RESIDUO ABIERTO**, que es la `(H2)` de `travel` —
*dependencia entrante desde los propios repositorios del dueño* — **la única de sus tres
hipótesis enunciada en la UNIDAD DEL DUEÑO, es decir en la unidad que el pase 42
demostró correcta, y la única que nadie ha medido jamás.**

## Contaminación declarada (obligación 1: la variable independiente, medida ANTES del sello)

🔴 **Antes de sellar YA CONOZCO**, porque `search/repositories` los devuelve en la misma
respuesta que los nombres: el `full_name`, el `stargazers_count`, el `license.spdx_id`
**de la API**, el `pushed_at` y el `archived` de las cabezas declaradas abajo. **Las
predicciones de este sello versan SOLO sobre lo que NO he medido:** el canal `git`
(nacimiento y último commit reales), el aparato en el primer commit, la licencia POR
BYTES, la dependencia entrante por `search/code`, el reparto regional y el ruido de token.

**Cohorte y ORDEN declarados (obligación 22):** `search/repositories`, `sort=stars`,
`order=desc`; cabeza de 30 para `webauthn`; cabeza de 20 para `fido2`, `passkey`,
`ctap2`, `webauthn relying party`; e inventario `user:<dueño>` para los diez dueños
`Yubico`, `YubicoLabs`, `duo-labs`, `go-webauthn`, `kanidm`, `cedarcode`,
`fido-alliance`, `google`, `solokeys`, `Zig-Sec`.

## Predicciones

**`P43-1` — LA SEÑAL ES EL ESPACIO DE NOMBRES DEL DUEÑO, Y ES GRATIS.** Una misma
empresa segrega en el NOMBRE DE LA ORGANIZACIÓN lo que opera de lo que publica
(`Yubico/*` ⟷ `YubicoLabs/*`). Predigo, **por canal `git`**, que la mediana de días
desde el último commit de `YubicoLabs/*` será **≥10×** la de `Yubico/*`.

**`P43-2` — LA `H2` DE `travel` NO SEPARA: MIDE POPULARIDAD, NO SUPERVIVENCIA.** Predigo
que `search/code` confirmará ≥1 dependencia entrante intra-dueño (candidato declarado:
`kanidm/kanidm` importa `kanidm/webauthn-rs`), **y que aun así la dependencia entrante
NO distinguirá vivos de muertos**, porque el repositorio MUERTO del plano
(`duo-labs/webauthn`) tendrá **más** dependientes que varios vivos. Si sale al revés,
`P43-2` cae limpia.

**`P43-3` — LA LEY DEL NOMBRE DEL PASE 40 QUEDA ACOTADA, NO CONFIRMADA.** Predigo ≥1
repositorio con `demo`/`workshop`/`test-tool`/`sample` en el nombre que esté **VIVO**
bajo un espacio de nombres operado ⇒ la autodeclaración por nombre funciona **DENTRO**
de un dueño y **NO** entre dueños.

**`P43-4` — `pushed_at` NO ES EL ÚLTIMO COMMIT.** Predigo ≥1 repositorio de la cohorte
donde `pushed_at` de la API y el último commit del canal `git` difieran **≥30 días**.

**`P43-5` — `NOASSERTION` SE ABRE Y ES UNA FAMILIA RECONOCIBLE.** De los cuatro
`NOASSERTION` declarados (`Yubico/libfido2`, `Yubico/java-webauthn-server`,
`solokeys/solo1`, `w3c/webauthn`), predigo que **≥2** resultarán, leídos por bytes, una
familia estándar clasificable por su CLÁUSULA DE CONCESIÓN.

**`P43-6` — LATAM = 0 CON CONTROL INTRARREGIONAL.** Predigo **0** dueños latinoamericanos
en toda la cohorte declarada, **y** que el control intrarregional dará actividad >0 en
tokens adyacentes ⇒ frontera de estándar, no brecha de capacidad.

**`P43-7` — TERCERA CATEGORÍA: LA MUDANZA QUE CRUZA DE DUEÑO.** Predigo que el último
commit o el `README` de `duo-labs/webauthn` **nombra a `go-webauthn/webauthn`**, y que
por tanto no es ni muerte (obligación 24) ni mudanza intra-dueño (pase 42): es una
**cesión entre dueños distintos**, una categoría que ninguna de las dos expresa.

**`P43-8` — EL APARATO AL NACER NO SEPARA (réplica de `H3` del pase 40).** Predigo que
CI/despliegue en el primer commit **no** separará operados de publicados en esta cohorte.

**`P43-9` — `SCA` ES EL TOKEN MÁS SUCIO DEL PLANO.** Predigo que **≥95 %** de las 842
ocurrencias de `SCA` en esta KB son ruido de subcadena y no «Strong Customer
Authentication» ⇒ el token central del lado regulatorio del plano es **inconsultable**.

**`P43-10` — UN REPOSITORIO SIN FICHERO DE LICENCIA PESE A TENER DUEÑO INSTITUCIONAL.**
Predigo ≥1 repositorio de dueño institucional cuyo árbol raíz **no contiene ningún
fichero de licencia** leído por `git ls-tree`.

## Ramas indecidibles, pre-declaradas

**(a)** si no hay ≥2 dueños con ≥2 repos coexistentes y suertes opuestas, **se dice que
no se responde y NO se cae a `H3` por defecto**.
**(b)** obligación 3: **medir si coexistieron** antes de atribuir causa; obligación 18:
comprobar si la raíz es COMPARTIDA (fork/importación) antes de usarla como edad.
**(c)** obligación 23: **ausente ≠ indefinido**; un árbol raíz importado no tiene
nacimiento legible y no puede contarse como «sin aparato».
**(d)** celda vacía nombrada ya: **«un repositorio que muere mientras sus hermanos del
mismo dueño siguen vivos y NO migra hacia ninguno de ellos»**. Candidato declarado:
`duo-labs/webauthn`. Si migra fuera del dueño, cuenta para `P43-7`, no para la celda.
**(e)** **por región, nunca promediado.**
**(f)** canal, unidad, denominador y orden de TODO ratio, decididos antes de contar.
**(g)** confusión por persona común: si una sola persona explica la sincronía, **es un
individuo, no el dueño**, y hay que decirlo.
**(h)** si no hay host primario (decimonoveno pase), responder por canal `git`.
**(i)** toda ausencia con denominador y unidad. La puerta lo comprueba como código.
**(j)** no confundir homogeneidad con causalidad: `Yubico`/`YubicoLabs` comparten
empresa, presupuesto y país, así que la segregación **prueba que la unidad es el
espacio de nombres; NO prueba por qué**.
