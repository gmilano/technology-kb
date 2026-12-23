---
industry: technology
region: Global
updated: 2026-12-23
---

# 🎯 Sobre sellado — Pase 63 (2026-12-23)

**Sellado ANTES de la primera búsqueda.** Plano: **LA DENSIDAD NORMATIVA DE UN MÉTODO FRENTE A LA
ADOPCIÓN DE SU ARTEFACTO** — la predicción que §465 dejó falsable y que `62-L1` genera.

## Qué afirma `62-L1` y qué se pone a prueba

`62-L1` (pase 62, §458): *lo que ordena la adopción no es el obligado que paga, es el CONTENIDO
NORMATIVO del método, y la relación es INVERSA.* Se nació de DOS puntos (AGENTS.md ralo y muy
adoptado; OSAID denso y sin adoptar). **Dos puntos no son una correlación.** §465 fijó el umbral:
**correlación negativa sobre ≥ 5 planos ⇒ se sostiene; cualquier otro resultado la refuta.**

**Unidad de densidad:** recuento de `MUST` como PALABRA COMPLETA Y EN MAYÚSCULAS en el documento
canónico (`grep -ocw 'MUST'`, sin `-i`, para no contar `must` en prosa ni `MUSTER`).
**Unidad de adopción:** `total_count` de `filename:<artefacto>` en `search/code`, o en su defecto
`search/repositories`, declarando cuál se usó.

## Predicciones

| id | Predicción | Umbral de resolución |
|---|---|---|
| `63-P1` | El documento canónico de `robots.txt` (**RFC 9309**) tiene **≥ 20** `MUST` mayúsculos | recuento exacto por `grep -ocw` sobre el texto de `rfc-editor.org` |
| `63-P2` | **CONTROL DE REPLICACIÓN:** el documento canónico de `AGENTS.md` tiene **0** `MUST` mayúsculos, medido por mí y no heredado del pase 62 | 0 exacto |
| `63-P3` | 🎯 **`62-L1` SALE REFUTADA:** el documento con MÁS `MUST` del conjunto tendrá adopción **POR ENCIMA de la mediana** del conjunto | si el de más `MUST` queda bajo la mediana, `62-L1` sobrevive y esta predicción falla |
| `63-P4` | **≥ 1** de los ≥ 5 documentos llamados «especificación» del conjunto **no tiene NI UN** `MUST` mayúsculo | ≥ 1 |
| `63-P5` | **≥ 1** repositorio de los que alojan estos documentos canónicos declara su licencia **FUERA** de todo fichero `LICENSE*` (en `package.json`, `pyproject.toml`, `build.gradle`, `LICENCE.txt` u otro) | ≥ 1, con la ruta exacta |
| `63-P6` | ⚠️ **LÍNEA DECLARADA PERDIBLE:** `filename:llms.txt` devuelve **< 10.000** ficheros | < 10.000 |

### Por qué `63-P6` es la perdible, nombrada por adelantado
Porque es la única de las seis que depende de una magnitud **externa y en movimiento rápido**
(un artefacto de 2024 en crecimiento) y no de un texto fijo que puedo leer. El resto se resuelven
contra bytes que no cambian. **Si algo va a fallar aquí, lo más probable es que sea ésta** — y se
nombra ahora para que no se pueda reinterpretar después.

### Mina conocida, declarada ex ante
🔴 **`filename:` y `path:` NO son la misma pregunta** — el pase 62 midió un factor **9.475×** entre
ambas sobre `AGENTS.md` y su propio sobre eligió la mala. **Este sobre pre-registra `filename:`**
para las seis y, si un canal falla, lo dirá en vez de cambiar de métrica en silencio.
🔴 **La adopción de un artefacto confunde densidad con EDAD y con PLANTILLA DE IDE.** Se declara
ahora: si `62-L1` cae, cae porque la variable no está controlada, y eso se escribirá así.

## §4 — Nominación para el pase 64
**DELIBERADAMENTE SIN MEDIR** (por `62-L3`/`travel 62-L3`: medir la virginidad de un plano DESPUÉS
de escribir sobre él mide la propia siembra). Se mide al cierre contra el commit de APERTURA.
