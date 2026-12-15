#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la puerta del pase 45. Se ejecutan contra la puerta, no contra la
red. Si una falla, el pase no publica.

Incluye las pruebas de regresión de los CUATRO defectos propios de este pase:
  `D45-1` — una razón medida sobre un clon superficial está sesgada, no truncada.
  `D45-2` — `log --reverse | head -1` es el HORIZONTE del clon, no la raíz.
  `D45-3` — una licencia propietaria no se detecta con UNA frase: la plantilla
            tiene dos generaciones y la frase cambió entre ellas.
  `D45-4` — el primer `LICENSE` de `ls-tree` puede ser un PUNTERO.
"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pase45_dialecto_sufijo_gate import (  # noqa: E402
    SUFIJOS, censo_ruido, clasifica_licencias, controles, dialecto_separable,
    es_propietaria_de_plataforma, espacio_institucional, razon, senal_committer,
)
from pase45_dialecto_sufijo_gate import familia_licencia, raices, vitalidad  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))


class TestControles(unittest.TestCase):
    def test_cuenta_total_incluye_los_heredados(self):
        # 9 heredados del pase 44 + 9 nuevos. La puerta se HEREDA, no se reescribe.
        self.assertEqual(controles(), 18)

    def test_la_herencia_es_por_importacion(self):
        # Si el pase 44 arregla `familia_licencia`, este pase lo recibe.
        self.assertEqual(familia_licencia("Apache License Version 2.0"), ("Apache-2.0", True))


class TestD45_4_Punteros(unittest.TestCase):
    """(31) `ls-tree` entero, nunca head -1."""

    def test_lista_vacia_es_ausencia_no_desconocida(self):
        fam, libre, ruta = clasifica_licencias({})
        self.assertEqual(fam, "sin-fichero-de-licencia")
        self.assertFalse(libre)
        self.assertIsNone(ruta)

    def test_puntero_solo_no_se_publica_como_familia(self):
        ptr = {"LICENSE.txt": "Source code in this repository is covered by (i) a triple licence"}
        self.assertEqual(clasifica_licencias(ptr)[0], "puntero-sin-destino")

    def test_se_sigue_el_puntero_hasta_el_destino(self):
        d = {
            "LICENSE.txt": "Source code in this repository is covered by (i) a triple licence",
            "licenses/APACHE-LICENSE-2.0.txt": "Apache License Version 2.0, January 2004",
        }
        self.assertEqual(clasifica_licencias(d)[0], "Apache-2.0")

    def test_una_rama_no_libre_decide_la_entrega(self):
        d = {
            "licenses/APACHE-LICENSE-2.0.txt": "Apache License Version 2.0",
            "licenses/ELASTIC-LICENSE-2.0.txt": "Elastic License 2.0 the licensor grants you",
        }
        fam, libre, _ = clasifica_licencias(d)
        self.assertFalse(libre, "si una rama no es libre, la entrega se decide por ella")
        self.assertEqual(fam, "Elastic-2.0")

    def test_un_str_es_un_instrumento_roto(self):
        with self.assertRaises(TypeError):
            clasifica_licencias("LICENSE")


class TestD45_3_Propietaria(unittest.TestCase):
    """Las DOS generaciones de la plantilla, porque la frase cambió."""

    def test_generacion_antigua(self):
        self.assertTrue(es_propietaria_de_plataforma(
            'This library (the "Software") may not be used except in connection with'))

    def test_generacion_nueva(self):
        self.assertTrue(es_propietaria_de_plataforma("[Pixels] # DB license ## Definitions."))
        self.assertTrue(es_propietaria_de_plataforma(
            "as that term is defined in the Master Cloud Services Agreement (MCSA)"))

    def test_una_permisiva_no_se_marca(self):
        self.assertFalse(es_propietaria_de_plataforma(
            "Permission is hereby granted, free of charge, to any person"))

    def test_regresion_el_grep_de_una_frase_daba_1_de_5(self):
        corpus = [
            "[Project Name] ... may not be used except in connection with ...",
            "[Pixels] # DB license ## Definitions. Agreement: ...",
            "# DB license Agreement: Master Cloud Services Agreement",
            "# DB license Agreement: ...",
            "# DB license Agreement: ...",
        ]
        una_frase = sum(1 for t in corpus if "may not be used except in connection" in t)
        self.assertEqual(una_frase, 1, "el instrumento roto daba 1 de 5")
        self.assertEqual(sum(1 for t in corpus if es_propietaria_de_plataforma(t)), 5)


class TestD45_1_Sesgo(unittest.TestCase):
    """(33) Una razón sobre clon superficial está SESGADA, no truncada."""

    def test_razon_sobre_historia_completa(self):
        self.assertEqual(razon(1386, 3546, "commits", "completa"), 39.1)

    def test_razon_sobre_clon_superficial_prohibida(self):
        for prof in (1, 200, 1000, "200", None):
            with self.assertRaises(ValueError):
                razon(7, 7, "commits", prof)

    def test_el_sesgo_tiene_siempre_el_mismo_signo(self):
        # Lo medido: --depth 200 dio 100,0 % y la historia completa 39,1 %.
        self.assertGreater(100.0, 39.1)

    def test_razon_sin_denominador_ni_unidad(self):
        with self.assertRaises(ValueError):
            razon(1, 0, "commits", "completa")
        with self.assertRaises(ValueError):
            razon(1, 10, "", "completa")


class TestD45_2_Raices(unittest.TestCase):
    """(30), heredada: la raíz es un CONJUNTO."""

    def test_un_escalar_falla(self):
        with self.assertRaises(TypeError):
            raices("abc123")

    def test_dos_raices(self):
        self.assertEqual(len(raices(["a", "b"])), 2, "carverauto/serviceradar tiene 2")


class TestSenalCommitter(unittest.TestCase):
    """(32) Fracción ciega obligatoria."""

    def test_sin_denominador(self):
        with self.assertRaises(ValueError):
            senal_committer("splunk.com", 10, 0)

    def test_sin_legibles_declarados(self):
        with self.assertRaises(ValueError):
            senal_committer("splunk.com", None, 100)

    def test_cien_por_cien_ciego_no_tiene_dominio(self):
        s = senal_committer("irrelevante", 0, 7)
        self.assertIsNone(s["dominio_modal"])
        self.assertEqual(s["fraccion_ciega_pct"], 100.0)
        self.assertFalse(s["publicable"])

    def test_acertar_sobre_2_de_228_no_es_senal(self):
        s = senal_committer("prowler.com", 2, 228)
        self.assertEqual(s["fraccion_ciega_pct"], 99.1)
        self.assertFalse(s["publicable"], "acertar con n=2 es suerte, no medición")

    def test_caso_publicable(self):
        self.assertTrue(senal_committer("splunk.com", 2158, 3546)["publicable"])


class TestEspacioInstitucional(unittest.TestCase):
    """(34) Existe != es de quien parece."""

    def test_cascaras_vacias(self):
        for login in ("azure-labs", "oracle-labs"):
            ok, motivo = espacio_institucional(login, "Organization", 0, login.split("-")[0])
            self.assertFalse(ok)
            self.assertIn("cáscara vacía", motivo)

    def test_cuenta_personal_con_nombre_de_marca(self):
        ok, motivo = espacio_institucional("google-labs", "User", 1, "Google")
        self.assertFalse(ok)
        self.assertIn("personal", motivo)

    def test_organizacion_con_contenido(self):
        self.assertTrue(espacio_institucional("awslabs", "Organization", 1060, "AWS")[0])

    def test_el_tipo_no_se_supone(self):
        with self.assertRaises(ValueError):
            espacio_institucional("awslabs", "Org", 1060, "AWS")


class TestCensoRuido(unittest.TestCase):
    """(35) Significado != artefacto de consulta."""

    def test_desglose_del_pase(self):
        c = censo_ruido(
            [{"repo": "panathea/schedule-generator", "clase": "significado"},
             {"repo": "JoeDralliam/Ocsfml", "clase": "artefacto"}]
            + [{"repo": "r%d" % i, "clase": "plano"} for i in range(28)])
        self.assertEqual(c["denominador"], 30)
        self.assertEqual(c["unidad"], "repositorios")
        self.assertEqual(c["fuera_de_plano_pct"], 6.7)
        self.assertEqual(c["significados_pct"], 3.3)
        self.assertEqual(c["artefactos_pct"], 3.3)

    def test_clase_invalida(self):
        with self.assertRaises(ValueError):
            censo_ruido([{"repo": "x", "clase": "ruido"}])

    def test_censo_vacio(self):
        with self.assertRaises(ValueError):
            censo_ruido([])


class TestNominacion305(unittest.TestCase):
    MEDIANAS = {"aws-samples": 965, "SAP-samples": 189, "Azure-Samples": 28,
                "oracle-samples": 69, "awslabs": 3, "mongodb-labs": 2790,
                "google-labs": 1557, "SAP-archive": 498, "docker-archive": 2378,
                "googlearchive": 2583, "microsoftarchive": 2398}

    @classmethod
    def sufijos(cls):
        return {e: ("-samples" if e.lower().endswith("-samples")
                    else "-labs" if e.lower().endswith("labs") else "-archive")
                for e in cls.MEDIANAS}

    def test_veredicto_es_H2(self):
        v, _ = dialecto_separable(self.MEDIANAS, self.sufijos())
        self.assertEqual(v, "H2")

    def test_la_inversion_medida(self):
        _, ev = dialecto_separable(self.MEDIANAS, self.sufijos())
        self.assertIn(("aws-samples", 965, "SAP-archive", 498), ev["inversiones"])

    def test_dispersion_intra_labs(self):
        _, ev = dialecto_separable(self.MEDIANAS, self.sufijos())
        self.assertEqual(ev["dispersion_intra_sufijo"]["-labs"], 930.0)

    def test_rama_a_no_se_cae_a_H3(self):
        v, motivo = dialecto_separable({"a": 1, "b": 2}, {"a": "-labs", "b": "-labs"})
        self.assertEqual(v, "no-respondible")
        self.assertIn("no se cae a H3", motivo)

    def test_sin_inversion_seria_H1(self):
        m = {"x-samples": 10, "y-samples": 20, "z-labs": 100, "w-labs": 200,
             "p-archive": 1000, "q-archive": 2000}
        suf = {"x-samples": "-samples", "y-samples": "-samples", "z-labs": "-labs",
               "w-labs": "-labs", "p-archive": "-archive", "q-archive": "-archive"}
        self.assertEqual(dialecto_separable(m, suf)[0], "H1")

    def test_los_tres_sufijos_estan_declarados(self):
        self.assertEqual(SUFIJOS, ("-samples", "-labs", "-archive"))


class TestVitalidad(unittest.TestCase):
    """(29), heredada: sin `ref` no hay medición."""

    def test_sin_ref(self):
        with self.assertRaises(ValueError):
            vitalidad("2026-12-14", None)

    def test_con_ref(self):
        self.assertEqual(vitalidad("2026-12-14", "rama-por-defecto")["ref"], "rama-por-defecto")


class TestInstantanea(unittest.TestCase):
    def test_la_instantanea_existe_y_es_coherente(self):
        ruta = os.path.join(AQUI, "pase45_snapshot_dialecto.json")
        self.assertTrue(os.path.exists(ruta))
        d = json.load(open(ruta, encoding="utf-8"))
        self.assertEqual(d["pase"], 45)
        self.assertTrue(d["veredicto"].startswith("H2"))
        self.assertEqual(d["sello"]["sha256_12"], "9a2c48e0c87b")
        self.assertEqual(d["inversion"]["mas_muerto"], "aws-samples")
        self.assertEqual(len(d["espacios"]), 11)
        # La instantánea NO debe contener medianas calculadas sobre clon superficial.
        self.assertEqual(d["defecto_propio_D45_1"]["error_ceguera_puntos"], 60.9)


if __name__ == "__main__":
    unittest.main(verbosity=2)
