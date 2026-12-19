"""Test de pase57_reloj_de_conservacion_gate. Ejecutar: python3 -I pase57_..._test.py

`-I` aisla el interprete y quita el directorio del script de sys.path, asi que lo
reinsertamos explicitamente: es codigo PROPIO del repo, no dato descargado.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pase57_reloj_de_conservacion_gate import (
    clasifica_reloj, apto_para_art19, DECLARADO, EXIGIBLE, INSUFICIENTE,
)

fallos = []


def chk(nombre, obtenido, esperado):
    if obtenido != esperado:
        fallos.append(f"{nombre}: esperaba {esperado!r}, obtuve {obtenido!r}")


# 1. El defecto medido del unico repo del plano que implementa el plazo NO es exigible.
chk("defecto aiact-audit-log", clasifica_reloj(180, "lifecycle_rule", "s3")[0], DECLARADO)

# 2. Con Object Lock COMPLIANCE si lo es.
chk("objectlock compliance", clasifica_reloj(180, "s3_object_lock_compliance", "s3")[0], EXIGIBLE)

# 3. El mismo mecanismo sobre fichero NO se aplica (lo que el repo documenta).
chk("fichero no sostiene WORM", clasifica_reloj(180, "s3_object_lock_compliance", "fichero")[0], DECLARADO)

# 4. GOVERNANCE resiste a extranos, no al operador.
estado, resiste, _ = clasifica_reloj(180, "s3_object_lock_governance", "s3")
chk("governance estado", estado, DECLARADO)
chk("governance resiste", resiste, "tercero")

# 5. Una cadena de hash sola no es un reloj.
chk("hash chain", clasifica_reloj(180, "hash_chain", "s3")[0], DECLARADO)

# 6. Por debajo del suelo manda el suelo, aunque el mecanismo sea el mejor.
chk("90d con WORM", clasifica_reloj(90, "worm", "s3")[0], INSUFICIENTE)

# 7. Sin plazo no hay reloj.
chk("sin plazo", clasifica_reloj(None, None, "s3")[0], DECLARADO)

# 8. El atajo booleano concuerda con el estado.
chk("apto defecto", apto_para_art19(180, "lifecycle_rule", "s3"), False)
chk("apto compliance", apto_para_art19(180, "s3_object_lock_compliance", "s3"), True)

# 9. Un mecanismo desconocido falla ruidosamente (M2: fallar fuerte, no adivinar).
try:
    clasifica_reloj(180, "mecanismo_inventado", "s3")
    fallos.append("mecanismo desconocido: deberia haber lanzado ValueError")
except ValueError:
    pass

if fallos:
    print("FALLOS:")
    for f in fallos:
        print(" -", f)
    raise SystemExit(1)
print("pase57 reloj_de_conservacion_gate: 11/11 OK")
