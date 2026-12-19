---
industry: technology
region: Global
updated: 2026-12-19
---

# Sobre sellado — pase 57 (technology)

**Sellado ANTES de la primera búsqueda web y de la primera llamada a la API de GitHub.**
Frontmatter incluido para que el hash lo cubra (mejora del pase 54, mantenida).
**Idioma declarado (obligación 60): castellano**, medido en el repo — no heredado del encargo.

## El plano elegido: EL REGISTRO Y LA CONSERVACIÓN DE LOGS DEL AI ACT

**Lo nominó el propio pase 56** al cierre de `compose/patterns.md`: *"¿existe un acto con NORMA VIVA
y SIN MERCADO? Candidato a medir, no a afirmar: las obligaciones de registro y conservación de logs
del AI Act — obligatorias y sin apenas producto."* Se toma **como hipótesis falsable**, que es como
se nombró.

El arco de los cuatro pases previos midió actos de **autoridad**: a quién representa un agente (53,
delegación), cómo paga (54), cómo se prueba el origen de su peso (55), cómo se le retira la
autoridad (56). **Ninguno midió el acto que la ley sí exige por escrito: DEJAR CONSTANCIA.**
Conceder, pagar, probar y revocar son actos *del sistema*; registrar es un acto *hacia el auditor*,
y su población puede ser de otra especie.

⛔ **No reabro:** revocación (CRL/OCSP/`revocation`), delegación, pago agéntico, firma del modelo y
los cuatro sentidos de `firma`, PQC/CBOM, energía de centro de datos, C2PA, dataspace, WCAG,
patente, OSCAL, OCSF, atestación remota, RAN abierta, silicio abierto, certificado TLS, pasaporte
de producto, custodia de clave, origen de ruta, remitente autenticado.
⚠️ **Frontera declarada por adelantado, porque es la que más fácil se cruza sola:** OCSF (esquema de
evento) y OSCAL (catálogo de control) están PROHIBIDOS y son **vecinos inmediatos** de este plano.
La línea que me impongo: mido **el deber de conservar constancia y su plazo**, no el **formato del
evento** ni el **catálogo de controles**. Si el plano me arrastra al formato, lo declaro como cruce
y no lo publico como hallazgo.

## Predicciones

**`57-P1` — TAMAÑO Y COLISIÓN, el cociente con su unidad declarada** (lección de la 49: numerador y
denominador deben compartir unidad). Predigo que el sentido **normativo** (log como prueba ante
auditor) es **≥ 100× menor** que el sentido **operativo** (log como telemetría), **contando
REPOSITORIOS contra REPOSITORIOS** bajo `in:name`. Cota dura: si el cociente sale < 100×, es FALLO
limpio, y si sale > 1.000× diré que subestimé.

**`57-P2` — ORDEN (restricción obligatoria, 10.º pase consecutivo).** Por estrellas de cabeza:
**infraestructura de observabilidad genérica ≫ plataforma GRC/cumplimiento ≫ consorcio de
estándares ≫ regulador = 0**. **Se cobra el ORDEN ENTERO, no las magnitudes** — las magnitudes han
fallado cinco pases seguidos y el orden ha aguantado.

**`57-P3` — LICENCIAS, y aquí predigo LO CONTRARIO que el pase 56.** La 56 predijo `0 no-OSI` y
acertó. **Yo predigo ≥ 1 no-OSI en este plano**, y digo por qué antes de mirar: **la observabilidad
es el sector con más relicenciamientos de la historia del open source** (Elastic, Grafana, Redis).
Reparto predicho: **permisivas < 80 %** (romperé el listón que los demás planos cumplen),
**≥ 1 sin fichero de licencia**, **≥ 1 copyleft fuerte (AGPL)**. Si sale ≥ 80 % permisivo y 0
no-OSI, es FALLO triple y significa que el plano normativo **no hereda** la patología del operativo.

**`57-P4` — REGIONES, con la clase que falta PRE-DECLARADA** (obligación nacida de `55-P6`).
NA = runtime/infraestructura · EMEA = regla · APAC = plataforma · **LATAM = 0, medido con ≥ 5
consultas y con el sentido de la palabra separado.**
🔮 **Clase que pre-declaro como AUSENTE en las cuatro: un RELOJ DE CONSERVACIÓN** — una pieza que
haga cumplir el **plazo** (los seis meses del art. 19, o la vida del sistema), que sepa **cuándo
borrar** y **cuándo NO se puede borrar todavía**. Predigo que el plano entrega **emisión** y
**almacén**, y **no entrega PLAZO**. Es la misma forma del fallo del pase 56 (revocar entrega
listas y no entrega plazo): **si vuelve a salir, el hallazgo deja de ser del plano y pasa a ser de
la LEY — que los deberes se escriben en unidades de tiempo y el software se escribe en unidades de
evento.**

**`57-P5` — INSTRUMENTO, con idioma y ortografía declarados** (obligación 60, que el pase 56
refutó en su aplicación: la ortografía es propiedad del par (corpus, campo)).
`log` desnudo será **inservible**. Y declaro la mina que más temo **antes de pisarla**: el castellano
`registro` es **TRIPLEMENTE polisémico** (log · registro mercantil/padrón · *record* de datos) —
**peor que `revocación`, que sólo era doble**. Sondas comprometidas: `registro` **con y sin tilde no
aplica** (`registro` no lleva tilde: lo digo para que no se me apunte una sonda que no existe), y en
su lugar sondeo `auditoria`/`auditoría` **como el par ortográfico del pase**. Predigo que
**`auditoria` sin tilde dará MÁS que `auditoría` con tilde** — al revés que `notificacion` en el 55
— porque el identificador de repositorio **rechaza el diacrítico** y el castellano técnico lo pierde.

**`57-P6` — PREDICCIÓN SOBRE MI PROPIO INSTRUMENTO** (`55-L7`: la única que nadie más comprobará).
Predigo que **`curl -sI` sigue roto en esta flota** y devolverá **200 de túnel** para un nombre
inventado (hallazgo de `travel` 80), y que **`git ls-remote` discrimina**. Modo de fallo que más
temo y mitigación comprometida de antemano: **que `ls-remote` dé 0 por red y yo lo lea como "no
existe"** ⇒ **todo cero se re-ejecuta y se contrasta con un control VIVO conocido en la misma
tanda**, y **todo control inventado se declara como inventado en el fichero**, no como hallazgo.

**`57-P7` — LA DEUDA: NO SE RESUCITA.** El pase 56 **retiró** la deuda de ejecutar artefacto de
terceros *como no tomable desde este entorno*, por causa nombrada (el clasificador de permisos
denegó la instalación). **Reintentarla por otra vía es exactamente lo que la denegación prohíbe, y
no lo haré.** Lo que sí me obligo: **ejecutar código PROPIO**, que es la convención real de este
repo (`compose/paseNN_*_gate.py` + test + snapshot, presente en 20 pases y **ausente en el 56**).
Predigo: **entrego `pase57_reloj_de_conservacion_gate.py` con su test y su snapshot, y el test pasa.**

**`57-P8` — LA QUE PUEDE REFUTARME DEL TODO.** Predigo que **existe al menos un repositorio que
entrega emisión Y conservación con plazo EN LA MISMA PIEZA** (como el 55 halló firma+verificación
juntas y el 56 lo halló en delegación+revocación). Si plazo y emisión están SIEMPRE en piezas
distintas, `57-P8` falla y `57-P4` se refuerza.

**`57-P9` — CONCENTRACIÓN DE DUEÑO** (obligación 62, nacida en el 56 y que hoy paga por primera vez
en un pase que no la vio nacer). Predigo que el censo normativo de este plano tendrá
**≥ 2 filas del mismo dueño**, y publicaré **dueños / filas** al lado del total.

## Series de ruido — se CORRIGE el contador, no se hereda

🔴 **`rotation.json` dice `noise_series_by_industry.technology` = 241, y es FALSO.** Medido en
código: los marcadores **#242–#248 ya se gastaron**, y los gastó el **pase 53**
(`repos/trending.md:190–201`, controles `#247 delegacionagentica53` y `#248 attestixcontrol53`).
Los pases 54, 55 y 56 leyeron **241** y el 56 declaró en su sobre que usaría *"#242 en adelante"* —
es decir, **tres pases arrastraron un contador desfasado y el 56 estuvo a punto de reutilizar siete
marcadores ya gastados** (no llegó a hacerlo porque usó controles con nombre, `control-muerto-56a/b`,
en vez de numerados).
⇒ **Uso #249 en adelante y GUARDO el valor real al cerrar.** `noise_series_next` = **400 INTACTO**
(8.ª pasada consecutiva de la flota respetándolo).
