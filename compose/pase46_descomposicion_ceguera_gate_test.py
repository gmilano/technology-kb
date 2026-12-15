#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la puerta del pase 46 (`technology`).

Cubren LAS CINCO OBLIGACIONES NUEVAS (36–40), la herencia de 44 y 45, el ρ de
Spearman y la coherencia de la instantánea. NO ejecuta código de terceros.
"""
import json
import os
import sys
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

from pase46_descomposicion_ceguera_gate import (  # noqa: E402
    MECANISMOS, cero_regional, controles, descompone_ceguera,
    muerte_o_absorcion, noassertion_por_que, spearman, valida_patron_ceguera,
)


class TestObligacion36Descomposicion(unittest.TestCase):
    def test_no_se_publica_la_ceguera_como_escalar(self):
        with self.assertRaises(ValueError) as c:
            descompone_ceguera(100, 10, None, 5)
        self.assertIn("escalar", str(c.exception))

    def test_los_tres_mecanismos_deben_ser_disjuntos(self):
        with self.assertRaises(ValueError) as c:
            descompone_ceguera(10, 6, 6, 0)
        self.assertIn("DISJUNTOS", str(c.exception))

    def test_el_denominador_es_obligatorio(self):
        with self.assertRaises(ValueError):
            descompone_ceguera(0, 0, 0, 0)

    def test_el_caso_que_parte_la_nominacion_en_dos(self):
        """`attestation-agent`: 0,9 % estricta y 98,7 % organizacional."""
        d = descompone_ceguera(226, 0, 2, 221)
        self.assertEqual(d["estricta_sellada_pct"], 0.0)
        self.assertEqual(d["estricta_pct"], 0.9)
        self.assertEqual(d["organizacional_pct"], 98.7)

    def test_el_caso_inverso(self):
        """`Fraunhofer-AISEC/cmc`: ciego al 96,3 % por UN solo mecanismo."""
        d = descompone_ceguera(1147, 1105, 0, 0)
        self.assertEqual(d["estricta_pct"], 96.3)
        self.assertEqual(d["organizacional_pct"], 96.3)
        self.assertEqual(d["partes"]["plataforma_proyecto"], 0)

    def test_los_mecanismos_estan_nombrados_y_en_orden(self):
        self.assertEqual(len(MECANISMOS), 3)
        d = descompone_ceguera(10, 1, 1, 1)
        self.assertEqual(tuple(d["partes"].keys()), MECANISMOS)


class TestObligacion37PatronRoto(unittest.TestCase):
    def test_el_patron_que_selle_estaba_roto(self):
        v = valida_patron_ceguera("users.noreply.github.com",
                                  ["arm.com", "github.com", "gmail.com"])
        self.assertTrue(v["patron_roto"])
        self.assertEqual(v["escapados_del_patron"], ["github.com"])

    def test_un_patron_sano_no_se_marca(self):
        v = valida_patron_ceguera("users.noreply.github.com", ["amd.com", "arm.com"])
        self.assertFalse(v["patron_roto"])

    def test_el_correo_de_privacidad_no_escapa(self):
        v = valida_patron_ceguera("users.noreply.github.com",
                                  ["49558+bob@users.noreply.github.com"])
        self.assertFalse(v["patron_roto"])


class TestObligacion38Absorcion(unittest.TestCase):
    def test_absorbido_no_es_muerto(self):
        a = muerte_o_absorcion("attestation-agent", 1271, "d5c88dbb0043",
                               ["confidential-containers/guest-components"])
        self.assertEqual(a["veredicto"], "ABSORBIDO")
        self.assertFalse(a["publicable_como_muerto"])

    def test_muerto_de_verdad_si_la_raiz_no_vive_en_nadie(self):
        m = muerte_o_absorcion("ANSSI-FR/ultrablue", 1420, "aaaa", [])
        self.assertEqual(m["veredicto"], "MUERTO")
        self.assertTrue(m["publicable_como_muerto"])

    def test_no_se_publica_muerte_sin_comprobar_absorcion(self):
        with self.assertRaises(ValueError) as c:
            muerte_o_absorcion("x", 999, "aaaa", None)
        self.assertIn("cat-file -e", str(c.exception))

    def test_pushed_at_no_sirve_como_desenlace(self):
        with self.assertRaises(ValueError) as c:
            muerte_o_absorcion("x", None, "aaaa", [])
        self.assertIn("git log", str(c.exception))


class TestObligacion39NoAssertion(unittest.TestCase):
    MIT = "MIT License\n\nPermission is hereby granted, free of charge"

    def test_concatenacion(self):
        texto = self.MIT + "\n=====\nhttplib.h\n=====\n" + self.MIT
        self.assertEqual(noassertion_por_que(texto, 3779), "CONCATENACION")

    def test_las_otras_tres_causas(self):
        self.assertEqual(noassertion_por_que(None, 0), "AUSENCIA")
        self.assertEqual(noassertion_por_que("covered by (i) a triple licence", 669),
                         "PUNTERO")
        self.assertEqual(
            noassertion_por_que("Copyright 2014\nAll rights reserved.\nRedistribution", 1500),
            "RESERVA")

    def test_una_licencia_sana_concede(self):
        self.assertEqual(noassertion_por_que(self.MIT, 1058), "CONCEDE")


class TestObligacion40CeroRegional(unittest.TestCase):
    def test_tres_repos_todos_de_2026_son_una_emergencia_datada(self):
        r = cero_regional("LATAM", 3, [2026, 2026, 2026], 33)
        self.assertEqual(r["clase"], "EMERGENCIA_DATADA_2026")

    def test_cero_con_control_positivo_es_ausencia(self):
        self.assertEqual(cero_regional("LATAM", 0, [], 33)["clase"], "AUSENCIA")

    def test_cero_con_control_cero_es_del_instrumento(self):
        self.assertEqual(cero_regional("LATAM", 0, [], 0)["clase"],
                         "CERO_DEL_INSTRUMENTO")

    def test_sin_control_no_se_publica(self):
        with self.assertRaises(ValueError) as c:
            cero_regional("LATAM", 0, [], None)
        self.assertIn("instrumento", str(c.exception))


class TestSpearman(unittest.TestCase):
    def test_extremos_conocidos(self):
        self.assertEqual(spearman([1, 2, 3, 4], [1, 2, 3, 4]), 1.0)
        self.assertEqual(spearman([1, 2, 3, 4], [4, 3, 2, 1]), -1.0)

    def test_serie_constante_no_explota(self):
        self.assertEqual(abs(spearman([1, 2, 3, 4], [1, 1, 1, 1])), 0.0)

    def test_empates_por_rango_medio(self):
        self.assertEqual(spearman([1, 1, 2, 2], [1, 1, 2, 2]), 1.0)

    def test_exige_n_suficiente(self):
        with self.assertRaises(ValueError):
            spearman([1, 2], [1, 2])


class TestHerenciaYInstantanea(unittest.TestCase):
    def test_los_controles_heredados_siguen_pasando(self):
        self.assertTrue(controles())

    def test_la_instantanea_existe_y_es_coherente(self):
        ruta = os.path.join(AQUI, "pase46_snapshot_ceguera.json")
        self.assertTrue(os.path.exists(ruta))
        d = json.load(open(ruta, encoding="utf-8"))
        self.assertEqual(d["pase"], 46)
        self.assertEqual(d["sello"]["sha256_12"], "3eb55ea8bcf6")
        self.assertEqual(d["clon"]["profundidad"], "completa")
        # Rama (a) de §317: hacen falta ≥10 artefactos con ceguera Y desenlace.
        self.assertGreaterEqual(len(d["cohorte"]), 10)
        for r in d["cohorte"]:
            self.assertIn("dias_sin_commit", r)
            self.assertIn("estricta_pct", r)
        # El defecto propio queda registrado con su signo y su denominador.
        self.assertEqual(d["defecto_propio_D46_1"]["repos_infravalorados"], 17)
        self.assertEqual(d["defecto_propio_D46_1"]["denominador"], 20)
        self.assertEqual(d["defecto_propio_D46_1"]["error_maximo_puntos"], 59.1)
        self.assertEqual(d["defecto_propio_D46_1"]["datos_malos_publicados"], 0)
        # La absorción NO se publica como muerte.
        self.assertFalse(d["absorcion_R46"]["publicable_como_muerto"])
        # Apache-2.0 no es una constante.
        self.assertGreaterEqual(len(set(d["licencias"]["apache2_longitudes_distintas"])), 3)

    def test_la_instantanea_recomputa_desde_los_crudos(self):
        ruta = os.path.join(AQUI, "pase46_snapshot_ceguera.json")
        d = json.load(open(ruta, encoding="utf-8"))
        for r in d["cohorte"]:
            c = descompone_ceguera(r["commits"], r["privacidad"], r["plataforma"],
                                   r["gratuito"])
            self.assertEqual(c["estricta_pct"], r["estricta_pct"], r["repo"])
            self.assertEqual(c["organizacional_pct"], r["organizacional_pct"], r["repo"])

    def test_el_veredicto_es_el_cuarto_termino(self):
        ruta = os.path.join(AQUI, "pase46_snapshot_ceguera.json")
        d = json.load(open(ruta, encoding="utf-8"))
        self.assertTrue(d["veredicto"].startswith("CUARTO TERMINO"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
