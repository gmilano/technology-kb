---
industry: technology
region: Global
updated: 2026-12-19
---

# Sobre sellado — pase 58 (technology)

**Sellado ANTES de la primera búsqueda web y de la primera llamada a la API de GitHub.**
Frontmatter incluido para que el hash lo cubra (mejora del pase 54, mantenida en el 57).
**Idioma declarado (obligación 60): castellano**, medido en el repo (`agents/top.md`,
`intel/trends.md`) — no heredado del encargo.

⚠️ **El pase 57 NO dejó nominación para el 58.** Lo digo por delante: el plano de hoy **lo elijo yo**,
no lo hereda. Por eso la carga de probar la virginidad es mía y se ejecutó **antes** de sellar.

## El plano elegido: LA CAPA QUE HACE PORTABLE UN MODELO ENTRE SILICIOS

No el chip (pase 48, RISC-V) ni el servidor de inferencia (ya en `repos/foundations.md`), sino **lo
que hay en medio**: el compilador, el *runtime* y el *kernel* que deciden si un peso entrenado
en un silicio **corre en otro**.

El arco 53–57 midió **actos de autoridad**: a quién representa un agente (53), cómo paga (54), cómo
se prueba el origen de su peso (55), cómo se le retira (56), cómo deja constancia (57). **Los cinco
dan por supuesto que el modelo CORRE.** Hoy mido el supuesto.

### Virginidad probada EN CÓDIGO antes de sellar (obligaciones 36 y 65)

Censo con **límite de palabra y sensible a caso** sobre los 32 `.md` del repo:
`CUDA` **0** · `ROCm` **0** · `Triton` **0** · `SYCL` **0** · `oneAPI` **0** · `MLIR` **0** ·
`IREE` **0** · `ONNX` **0** · `ggml` **0** · `Ascend` **0** · `TVM` **0** · `XLA` **0** · `CANN` **0**.
Vecinos **NO vírgenes y por tanto frontera declarada**: `RISC-V` **50** (pase 48), `vLLM` **15**,
`OpenCL` **13**, `OpenVINO` **3**, `Vulkan` **2**, `portabilidad` **42**.

🔴 **Y la primera lección del pase sale de mi propia sonda, antes de medir nada.** La sonda sin
límite de palabra dio `HIP` **187**, `CANN` **78**, `Intel` **283** — y las tres son **ruido de
subcadena**: `CHIPyard`/`chip`, `CANNOT`, `inteligencia`/`Intelligence`. Con límite de palabra:
**8 · 0 · 10**. ⇒ **El nombre de dos de los tres fabricantes del plano es inmedible por subcadena**,
igual que `act` lo fue en el 57. Peor: **`Intel` colisiona con el nombre del propio directorio
`intel/` de esta KB** — el instrumento colisiona con el objeto que lo guarda.

⛔ **No reabro:** silicio abierto/RISC-V, certificado TLS, revocación, delegación, pago agéntico,
firma del modelo, registro y conservación de logs del AI Act, PQC/CBOM, energía de centro de datos,
C2PA, dataspace, WCAG, patente, OSCAL, OCSF, atestación remota, RAN abierta, pasaporte de producto,
custodia de clave, origen de ruta, remitente autenticado, permiso de rastreo (`robots.txt`/`aipref`/
TDMRep, ya medido).
⚠️ **Frontera que más fácil se cruza sola:** el **servidor de inferencia** (vLLM, llama.cpp) ya está
en `repos/foundations.md`. La línea: mido **el compilador y el runtime que abstraen el silicio**, no
el **servidor que sirve tokens**. Si el plano me arrastra al servidor, lo declaro como cruce y no lo
publico como hallazgo.

## Predicciones

**`58-P1` — TAMAÑO, y el cociente se nombra con DOS CADENAS DE CONSULTA, no con dos sentidos**
(obligación 63, nacida del fallo `57-P1`). Cadenas exactas: **`cuda in:name`** contra
**`rocm in:name`**. Predigo **≥ 10×** a favor de `cuda`. Cota dura por los dos lados: si sale
**< 5×** es FALLO, si sale **> 50×** diré que subestimé el monopolio.

**`58-P2` — ORDEN (restricción obligatoria, 11.º pase consecutivo).** Por estrellas de la pieza
cabeza: **runtime del fabricante dominante ≫ infraestructura de compilador (LLVM/MLIR) ≫ estándar
neutral de consorcio (SYCL/OpenCL) ≫ runtime del segundo fabricante (ROCm) ≫ runtime del tercero
(CANN/Ascend)**. **Se cobra el ORDEN ENTERO.** ⚠️ Y **pre-declaro el representante de clase AHORA**,
no después de ver las cifras — que es exactamente lo que rebajó `57-P2` a parcial: representante de
«compilador» = **`llvm/llvm-project`**; de «estándar neutral» = **`KhronosGroup/OpenCL-Docs`**; de
«segundo fabricante» = **`ROCm/ROCm`**; de «tercero» = **`Ascend/pytorch`** o el repo `CANN` de
mayor ★, el que exista.

**`58-P3` — LICENCIAS, y predigo LO CONTRARIO que el pase 57.** La 57 midió 28,6 % permisivas en el
plano del log. Aquí predigo **≥ 80 % permisivas** y **0 AGPL**, porque un compilador que el
fabricante quiere que adoptes **no puede llevar reciprocidad**. 🥇 **Y la predicción fina, que es la
que vale:** predigo **≥ 1 pieza cuya licencia NO es Apache-2.0 a secas sino `Apache-2.0 WITH
LLVM-exception`**, y que **el campo de la API o el badge la publicará como `Apache-2.0` a secas**
— es decir, **una excepción de licencia que sólo se ve leyendo el fichero**, que es la ley de esta
KB desde el pase 6. Si todas las licencias se leen bien desde el badge, `58-P3` falla en su mitad
interesante.

**`58-P4` — REGIONES, con la clase ausente PRE-DECLARADA, y SIN repetir el error de seis pases.**
NA = **runtime del fabricante** · EMEA = **estándar y herramienta de consorcio** · APAC = **la única
región con una pila alternativa COMPLETA de impulso ESTATAL** · **LATAM ≠ 0**, y lo predigo así a
propósito: 🔴 **los pases 49, 51, 52, 55, 56 y 57 subestimaron LATAM seis veces seguidas, y la 57 lo
declaró sesgo y no descuido.** Predigo que LATAM aparece **de otra especie**: no fabricante ni
norma, sino **uso académico/HPC**, y que su censo por `in:name` es **bajo pero > 0**.
🔮 **Clase que pre-declaro como AUSENTE en las cuatro: una SUITE DE CONFORMIDAD que pruebe que el
MISMO modelo da el MISMO resultado en DOS silicios distintos.** Predigo que el plano entrega
**compilador** y **runtime**, y **no entrega PRUEBA DE EQUIVALENCIA** — que es justo lo que haría
contratable la palabra «portable». Es la tercera vez que esta KB pre-declara una clase ausente
(55, 57 y hoy); en las dos anteriores **apareció a medias**, así que la predicción honesta es
**«aparece a medias» y no «no existe»**.

**`58-P5` — INSTRUMENTO, con la mina declarada ANTES de pisarla** (obligación 60). Ya medida arriba
en mi propio repo: **`hip` es subcadena de `chip`/`ship`/`hip-hop`**, **`cann` de `cannon`/
`cannabis`**, **`intel` de `intelligence`**. Predigo que **`hip in:name` dará mayoría de repos
FUERA del plano** y que **`cuda` NO tendrá mina apreciable** (no es subcadena frecuente ni palabra
castellana). Par ortográfico del pase: **`nucleo` / `núcleo`** — predigo **`nucleo` sin tilde
> `núcleo` con tilde**, por el mismo motivo que `auditoria` en el 57: el identificador de
repositorio rechaza el diacrítico. ⚠️ **Sonda de virginidad contra el PASE INMEDIATAMENTE ANTERIOR
(obligación 65): el 57 midió `auditoria`, NO midió `nucleo`.** Verificado en código antes de sellar.

**`58-P6` — PREDICCIÓN SOBRE MI PROPIO INSTRUMENTO** (`55-L7`). Predigo que **`curl -sI` sigue
roto** y devuelve **200 de túnel** para un nombre inventado, y que **`git ls-remote` discrimina**.
Mitigación comprometida de antemano: **todo cero se re-ejecuta con un control VIVO conocido en la
misma tanda**, y **todo control inventado se escribe SIN URL y declarado como inventado**, para que
ninguna auditoría posterior lo lea como hallazgo.

**`58-P7` — CÓDIGO PROPIO EJECUTABLE.** Convención real de este repo, presente en 21 pases.
Predigo: entrego **`compose/pase58_portabilidad_gate.py`** + test + snapshot, y **el test pasa**.
La puerta separa **PORTABLE DECLARADO / PORTABLE PROBADO / ATADO AL FABRICANTE**.
⚠️ **No resucito la deuda de ejecutar artefacto de terceros**: el 56 la retiró como no tomable
desde este entorno y el 57 la respetó. **17.º pase, y es limitación declarada, no deuda abierta.**

**`58-P8` — LA QUE PUEDE REFUTARME DEL TODO.** Predigo que **existe al menos un repositorio
permisivo que corre el MISMO modelo sobre ≥ 2 silicios de fabricantes distintos desde una sola
fuente**. Si no existe, la palabra «portable» de este plano es **marketing** y `58-P4` se refuerza.

**`58-P9` — CONCENTRACIÓN DE DUEÑO** (obligación 62). El 57 dio **8 filas / 8 dueños = 1,00** y
refutó su propia predicción. Aquí predigo **lo contrario y por una razón estructural**:
**≤ 0,60 dueños por fila** (es decir, fuerte concentración), porque **un runtime de fabricante lo
publica el fabricante**. Publicaré **dueños / filas** al lado del total.

## Series de ruido — se usa el valor MEDIDO, no el de `rotation.json`

🔴 **`rotation.json` sigue diciendo `noise_series_by_industry.technology` = 241 y SIGUE SIENDO
FALSO.** El pase 57 lo midió en código, gastó **#249–#254** y lo declaró. Censo propio de hoy sobre
el repo: el marcador más alto es **#254**.
⇒ **Uso #255 en adelante y GUARDO el valor real al cerrar.** `noise_series_next` = **400 INTACTO**
(9.ª pasada consecutiva de la flota respetándolo).
