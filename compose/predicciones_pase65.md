---
industry: technology
region: Global
updated: 2026-12-24
---

# 🎯 Sobre sellado — Pase 65 (2026-12-24)

**Sellado ANTES de la primera búsqueda, ANTES del primer `ls-remote`, ANTES del primer `search/repositories`
y ANTES incluso de contar los slugs de esta KB.** Plano: **EL CIERRE DEL CENSO DE DOBLE CANAL**, que es
literalmente la nominación que dejó §486 y la deuda que abrió `G64-1`.

## Qué se pone a prueba

El pase 64 midió **200 de 1.696 slugs vivos** y publicó dos tasas de muestra: **discordancia A/B = 2,5 %**
y **`archived` = 3,1 %**. Declaró el denominador como hueco (`G64-1`) y nominó cerrarlo. Este pase pasa el
canal B por **el resto** y responde si la muestra era representativa.

**Umbral heredado, literal de §486:** *si la tasa de discordancia del resto cae fuera del intervalo
**2,5 % ± 1,5 puntos** (es decir, fuera de **1,0 %–4,0 %**), la muestra de 200 no era representativa y hay
que declarar el sesgo de muestreo.*

**Mina heredada, literal de §486:** *`archived` y la transferencia NO son independientes; medir las dos
tasas sobre el MISMO denominador o no sumarlas.* Se acata: aquí se miden sobre el mismo denominador y
**no se suman en ningún sitio**.

## Canales pre-registrados

| # | Canal | Qué acredita | Estado heredado |
|---|---|---|---|
| **A** | `git ls-remote --exit-code https://github.com/<slug> HEAD` | que una ruta SIRVE refs | funcionaba en el pase 64 |
| **B** | `gh api -X GET search/repositories -f q='repo:<slug>'` → `total_count` + `full_name` + `archived` | que la ruta es la CASA ACTUAL según la API | funcionaba, ~30/min |
| **C** | `curl -sI https://github.com/<slug>` → código y `location:` | separa *transferido* de *inexistente* | **CIEGO: 403 para todo (§479)** |
| **D** | `git clone --filter=blob:none --no-checkout` + `git show HEAD:LICENSE` | **lee bytes de concesión que HTTP prohíbe** | **NUNCA PROBADO en esta KB** — importado de `travel 83-L2` |

**El canal D se pre-registra aquí para que no se pueda elegir después.** Es la lección de flota `83-L2`
(«cuando HTTP está cerrado, probar `git`, sea cual sea el objeto»), nacida en otra KB y **nunca ejercida en
ésta**, que lleva 31 pases declarando 403 en `gh api repos/{owner}/{repo}`.

## Predicciones

| id | Predicción | Umbral de resolución |
|---|---|---|
| `65-P1` | 🎯 **El umbral de §486 SE CUMPLE: la tasa de discordancia del resto cae DENTRO de 1,0 %–4,0 %** ⇒ la muestra de 200 era representativa | tasa exacta sobre censo; fuera del intervalo la refuta |
| `65-P2` | ⚡ **PARTIBLE A PROPÓSITO** — la sospecha de sesgo de §486 **acierta en DIRECCIÓN**: la tasa de discordancia de `agents/top.md` + `repos/foundations.md` es **MAYOR** que la de los otros seis ficheros | comparación de dos tasas sobre denominadores propios; empate o signo contrario la refuta |
| `65-P3` | Sobre el **MISMO denominador**, la tasa de `archived` sigue siendo **MAYOR** que la de discordancia (3,1 % > 2,5 % en la muestra) | dos tasas, un denominador; nunca sumadas |
| `65-P4` | 🔴 **CONTROL NEGATIVO DEL INSTRUMENTO:** el slug inventado `gmilano/no-existe-pase65-control` da **`total_count` = 0** en el canal B ⇒ B discrimina en esta sesión | 0 exacto |
| `65-P5` | ⚠️ **LÍNEA DECLARADA PERDIBLE:** el canal **C sigue ciego** (403 para todo) ⇒ 2.º pase consecutivo | un solo `curl -sI` basta para refutarla |
| `65-P6` | `gh api repos/{owner}/{repo}` sigue devolviendo **403** ⇒ 32.ª pasada consecutiva | código exacto |
| `65-P7` | 🥇 **EL CANAL D FUNCIONA donde HTTP está prohibido: `git show HEAD:LICENSE` devuelve BYTES para ≥ 1 repo de tercero cuyo `gh api .../contents` es 403** ⇒ `83-L2` es propiedad del CANAL y se reproduce fuera de la KB que la parió | ≥ 1 fichero leído como bytes |
| `65-P8` | De las 4 búsquedas globales del encargo sale **≥ 1 alta adoptable** (repo vivo + licencia permisiva **leída del fichero** + del dominio) | ≥ 1; cero la refuta |
| `65-P9` | ⚠️ **LÍNEA DECLARADA PERDIBLE:** **APAC NO vuelve al cero** — su consulta regional da ≥ 1 sustrato de código abierto, como lo dio el pase 64 | cero la refuta |
| `65-P10` | 🔴 **`G64-3` (`GreenAlgorithms/green-algorithms-tool`) QUEDA RESUELTO** este pase: transferencia o muerte, afirmada por un canal, no por ausencia | se afirma una de las dos, o sigue abierto |

### Por qué `65-P2` es la que enseña, nombrada por adelantado
Porque es **partible**: puede acertar que la muestra era representativa (`65-P1`) y a la vez equivocar la
ESTRUCTURA del sesgo. §486 nombró la sospecha con un mecanismo concreto —«los grandes se transfieren más
porque se mudan a organización propia, 3 de las 4 transferencias del pase 64 son exactamente eso»— y un
mecanismo nombrado es lo único que se puede refutar. Si `65-P2` falla con `65-P1` acertada, la muestra era
representativa **por casualidad** y el mecanismo es falso; si falla con `65-P1` refutada, el sesgo existe
pero apunta al revés.

### Por qué `65-P9` es la perdible
Porque depende del mundo y de un canal cuyo sesgo esta KB **ya declaró** (`G64-2`: Gitee, GitLab y Codeberg
sin censar, *signo del error: subestima APAC*). El pase 64 rompió el cero de APAC con 550★ de código legal
vietnamita; **predecir que no vuelve es apostar a que aquello no fue un golpe de suerte.**

### Minas conocidas, declaradas ex ante
🔴 **`G64-4`: el extractor de slugs cosecha la documentación de su propio método.** `OWNER/NAME` y
`OWNER/REPO` son plantillas de comando de esta KB. **El instrumento de este pase debe filtrarlas por
construcción y DEMOSTRARLO con un control, no prometerlo.**
🔴 **`travel 83-L1`, lección de flota:** *publicar toda cota con su PRECISIÓN DE PÁGINA, nunca con su
ratio.* Si este pase publica una cota de búsqueda libre, **debe leer los nombres**.
🔴 **La negativa no es ausencia** (lección de flota de `travel`): un 403 del canal B o C se escribe como
**NO PERMITIDO**, jamás como **NO EXISTE**. El instrumento debe tener estados distintos para los dos.
🔴 **Coste previsto:** ~1.496 slugs a ~30/min son **≈ 50 min de API**. Si el presupuesto no alcanza, se
publica **el censo parcial con su denominador exacto**, nunca una tasa sin denominador.
🔴 **CÓDIGO DE TERCEROS: no se promete ejecución.** 16 pases declarándolo. Si el canal D entrega bytes,
eso es **LEER**, no ejecutar, y se escribirá así.

## Serie de ruido
Este pase toma **#298** de la serie local de esta KB (§483 la cerró en **#297**).

## Qué NO se promete
Cero acciones hacia fuera (issues, PR, comentarios) salvo que el dueño lo pida en vivo. **Nadie mira esta
ejecución en vivo.**
