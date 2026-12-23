---
industry: technology
region: Global
updated: 2026-12-23
---

# 🎯 Sobre sellado — Pase 64 (2026-12-23)

**Sellado ANTES de la primera búsqueda y ANTES del primer `ls-remote` de este pase.**
Plano: **EL GATE DE DOBLE CANAL APLICADO RETROACTIVAMENTE A LOS SLUGS YA PUBLICADOS**, que es
exactamente la nominación que dejó §472 y la deuda que abrió la obligación de método **75** (§471).

## Qué se pone a prueba

La obligación 75 dice: *un `ls-remote` que responde NO acredita que la ruta sea la casa actual del
proyecto.* El pase 63 la nació sobre **un solo caso** (`openai/agents.md`: `ls-remote` ✅,
`search/repositories` **422**) y **declaró explícitamente que no re-verificó los ~30 pases
anteriores**. Este pase paga esa deuda o demuestra que no existía.

**Umbral heredado, literal de §472:** *si ≥ 1 de los slugs publicados resulta ser una ruta
transferida, el oráculo simple queda invalidado retroactivamente y hay que anotarlo en la fila.*

## Canales pre-registrados (y son TRES, no dos)

| # | Canal | Qué acredita |
|---|---|---|
| **A** | `git ls-remote --exit-code https://github.com/<slug> HEAD` | que una ruta SIRVE refs |
| **B** | `gh api -X GET search/repositories -f q='repo:<slug>'` → `total_count` + `full_name` | que la ruta es la CASA ACTUAL según la API |
| **C** | `curl -sI https://github.com/<slug>` → código y `location:` | **si hay REDIRECCIÓN, que es la firma de una TRANSFERENCIA** |

**El canal C no lo usó el pase 63** (midió `info/refs`, que es otra cosa) y es el único que puede
separar *transferido* de *inexistente*. Se pre-registra aquí para que no se pueda elegir después.

## Predicciones

| id | Predicción | Umbral de resolución |
|---|---|---|
| `64-P1` | El censo de slugs publicados en los 8 ficheros canónicos da **≥ 250 slugs distintos** | recuento exacto por `grep -oE` + `sort -u` |
| `64-P2` | 🎯 **EL UMBRAL DE §472 SE CUMPLE: ≥ 1 slug publicado es DISCORDANTE** entre A y B | ≥ 1 discordante |
| `64-P3` | ⚡ **PARTIBLE A PROPÓSITO** — de los discordantes que aparezcan, **la mayoría serán MUERTES (C da 404), no TRANSFERENCIAS (C da 301)** ⇒ la obligación 75 estaría nombrando el fenómeno RARO y callando el frecuente | mayoría simple sobre el conjunto discordante; si sale 50/50 o mayoría de 301, falla |
| `64-P4` | 🔴 **CONTROL NEGATIVO DEL INSTRUMENTO, que el pase 63 NO corrió:** un slug inventado (`gmilano/no-existe-pase64-control`) da **fallo** en A ⇒ `ls-remote` SÍ discrimina en esta sesión y el caso `openai/agents.md` NO es un artefacto del proxy | éxito/fallo exacto de A sobre el control |
| `64-P5` | **RE-MEDICIÓN DEL CASO FUNDACIONAL:** `openai/agents.md` reproduce hoy el patrón del pase 63 (A ✅ / B 0-ó-422) | reproduce o no |
| `64-P6` | De las 4 búsquedas globales del encargo salen **0 altas adoptables** (repo vivo + licencia permisiva leída del fichero + del dominio) | 0 exacto; ≥ 1 la refuta |
| `64-P7` | ⚠️ **LÍNEA DECLARADA PERDIBLE:** **APAC** vuelve a dar cero sustrato de código abierto en su consulta regional | cero o no |

### Por qué `64-P3` es la que enseña, nombrada por adelantado
Porque es la única **partible**: puede acertar la existencia de discordancia (`64-P2`) y a la vez
equivocar su NATURALEZA. `travel 82-R1` promovió a OBLIGACIÓN el sellar predicciones partibles
—«las partidas enseñan más que los aciertos», dos pases consecutivos de la flota— y ésta se sella
para cumplirla. Si `64-P3` falla, la obligación 75 está bien nombrada y yo mal; si acierta, la
obligación 75 describe un caso raro y hay que reescribirla en términos de MUERTE, no de transferencia.

### Por qué `64-P7` es la perdible
Porque depende del mundo y de un canal (GitHub, inglés) cuyo sesgo esta KB **ya declaró** en
`G63-6`: *«el cero de APAC se mide sólo sobre GitHub; Gitee no se censó; signo del error:
subestima APAC»*. Se nombra ahora para no poder reinterpretarla luego.

### Minas conocidas, declaradas ex ante
🔴 **`gh api repos/{owner}/{repo}` devuelve 403 en esta sesión y la negativa nombra `add_repo`**
(30 pases consecutivos). Por eso el canal B es `search/repositories` con `repo:`, **no** la ruta
directa, y por eso el canal C es `curl`, que no pasa por la API.
🔴 **`search/repositories` tiene límite de ~30 consultas/minuto.** El censo se corre con pausa y
**se declara cuántos slugs quedaron sin canal B por límite**, en vez de silenciarlos.
🔴 **Un `301` de `curl` puede venir del propio proxy de la sesión y no de GitHub.** Control:
el mismo `curl` sobre el slug inventado de `64-P4` **no debe** dar 301.
