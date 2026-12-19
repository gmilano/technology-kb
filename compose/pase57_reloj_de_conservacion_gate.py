"""
pase57_reloj_de_conservacion_gate.py — technology KB, pase 57.

Puerta del RELOJ DE CONSERVACION.

Hallazgo del pase 57 que esta puerta codifica: en el plano del registro del AI Act
el software entrega un PLAZO DECLARADO y casi nunca un PLAZO EXIGIBLE. El unico
repositorio abierto medido que implementa el plazo del art. 19
(`systima-ai/aiact-audit-log`, MIT) lo declara con `retention.minimumDays = 180`
("Article 19 floor") pero DELEGA la exigibilidad en una primitiva cerrada de
almacenamiento (S3 Object Lock) que viene APAGADA por defecto, y que es imposible
en almacenamiento de fichero.

La puerta separa tres estados que un lector apresurado colapsa en "cumple":

  DECLARADO   — hay un numero de dias, y nada lo hace cumplir.
  EXIGIBLE    — hay un numero de dias Y un mecanismo que impide el borrado antes.
  INSUFICIENTE— el numero de dias esta por debajo del suelo legal.

Regla de oro: un plazo sin mecanismo NO es un plazo, es una nota.
Y un mecanismo en modo GOVERNANCE (un principal privilegiado puede borrar) NO
es exigible frente al propio operador, que es justamente contra quien el auditor
quiere la prueba.

Sin dependencias. Ejecutar:  python3 -I pase57_reloj_de_conservacion_gate.py
"""

SUELO_ART19_DIAS = 180  # art. 19 AI Act: "al menos seis meses" (fuente SECUNDARIA)

DECLARADO = "DECLARADO"
EXIGIBLE = "EXIGIBLE"
INSUFICIENTE = "INSUFICIENTE"

# Mecanismos que impiden el borrado ANTES del vencimiento, y contra quien.
# "operador" = resiste al propio dueno de la cuenta; "tercero" = solo resiste a extranos.
MECANISMOS = {
    "s3_object_lock_compliance": "operador",
    "worm": "operador",
    "anclaje_externo": "operador",
    "s3_object_lock_governance": "tercero",
    "hmac_externo": "tercero",
    "hash_chain": "ninguno",
    "lifecycle_rule": "ninguno",   # expira objetos: NO impide borrar antes
    None: "ninguno",
}


def clasifica_reloj(dias_declarados, mecanismo, almacenamiento="s3", suelo=SUELO_ART19_DIAS):
    """Clasifica un reloj de conservacion. Devuelve (estado, resiste_a, motivo)."""
    if dias_declarados is None:
        return (DECLARADO, "ninguno", "no hay plazo: no es un reloj")
    if dias_declarados < suelo:
        return (INSUFICIENTE, MECANISMOS.get(mecanismo, "ninguno"),
                f"{dias_declarados} d < suelo {suelo} d")
    if mecanismo not in MECANISMOS:
        raise ValueError(f"mecanismo desconocido: {mecanismo!r}")
    resiste = MECANISMOS[mecanismo]
    # El almacenamiento de fichero no puede sostener escritura-unica.
    if almacenamiento == "fichero" and resiste == "operador":
        return (DECLARADO, "ninguno",
                "el almacenamiento de fichero no sostiene escritura-unica: "
                "el mecanismo esta configurado pero no se aplica")
    if resiste == "operador":
        return (EXIGIBLE, resiste, f"{dias_declarados} d exigibles frente al operador")
    if resiste == "tercero":
        return (DECLARADO, resiste,
                "resiste a extranos pero NO al operador: el auditor pide prueba "
                "contra el operador")
    return (DECLARADO, "ninguno", "plazo sin mecanismo que lo haga cumplir")


def apto_para_art19(dias_declarados, mecanismo, almacenamiento="s3"):
    estado, _, _ = clasifica_reloj(dias_declarados, mecanismo, almacenamiento)
    return estado == EXIGIBLE


if __name__ == "__main__":
    casos = [
        ("aiact-audit-log por defecto (ObjectLock OFF)", 180, "lifecycle_rule", "s3"),
        ("aiact-audit-log con ObjectLock COMPLIANCE", 180, "s3_object_lock_compliance", "s3"),
        ("aiact-audit-log en fichero + ObjectLock", 180, "s3_object_lock_compliance", "fichero"),
        ("ObjectLock GOVERNANCE (root puede borrar)", 180, "s3_object_lock_governance", "s3"),
        ("solo cadena SHA-256", 180, "hash_chain", "s3"),
        ("90 dias con WORM", 90, "worm", "s3"),
        ("sin plazo", None, None, "s3"),
    ]
    print(f"{'caso':<46} {'estado':<13} {'resiste':<9} motivo")
    print("-" * 110)
    for nombre, dias, mec, alm in casos:
        estado, resiste, motivo = clasifica_reloj(dias, mec, alm)
        print(f"{nombre:<46} {estado:<13} {resiste:<9} {motivo}")
