#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la puerta del pase 44. Se ejecutan contra la puerta, no contra
la red. Si una falla, el pase no publica.

Incluye la prueba de regresión de `D44-1`: el defecto propio de este pase fue
un detector de «cabecera como dato» que marcaba las cabeceras LEGÍTIMAS. La
prueba fija el comportamiento correcto en las dos direcciones.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pase44_fraccion_emisora_gate import (  # noqa: E402
    ausencia, comparten_historia, controles, familia_licencia,
    fraccion_emisora, raices, ratio, vitalidad,
)


class TestLicencias(unittest.TestCase):
    def test_controles_previos(self):
        self.assertEqual(controles(), 9)

    def test_elv2_concede_y_no_es_libre(self):
        """El control que faltaba: ELv2 concede, luego un clasificador por
        concesión la daría por libre. `grcengineering/gigachad-grc` la trae y
        la API de GitHub dice `NOASSERTION`."""
        fam, libre = familia_licencia(
            "Elastic License 2.0 (ELv2)\nThe licensor grants you a non-exclusive, royalty-free, "
            "worldwide license...\nYou may not provide the software to third parties as a hosted "
            "or managed service"
        )
        self.assertEqual(fam, "Elastic-2.0")
        self.assertFalse(libre)

    def test_bsd_con_all_rights_reserved_no_es_propietaria(self):
        fam, libre = familia_licencia(
            "Redistribution and use in source and binary forms... "
            "Neither the name of the holder... All rights reserved."
        )
        self.assertEqual(fam, "BSD-3-Clause")
        self.assertTrue(libre)

    def test_obra_del_gobierno_no_es_ausencia(self):
        """Los 13 `NOASSERTION` de `usnistgov`: 4 abiertos por bytes, 4 con
        licencia real. `NOASSERTION` NUNCA significa «sin licencia»."""
        fam, libre = familia_licencia(
            "This project is in the worldwide public domain. As a work of the United States "
            "government... CC0 1.0 Universal public domain dedication"
        )
        self.assertEqual(fam, "CC0-1.0/dominio-publico")
        self.assertTrue(libre)

    def test_agpl_bajo_nombre_de_fichero_no_canonico(self):
        """`intuitem/ciso-assistant-community` la guarda en `LICENSE-AGPL.txt`
        (34.523 B) y por eso la API la da como `NOASSERTION`. El texto manda."""
        self.assertEqual(
            familia_licencia("GNU AFFERO GENERAL PUBLIC LICENSE Version 3")[0], "AGPL-3.0")


class TestObligaciones(unittest.TestCase):
    def test_29_vitalidad_exige_ref(self):
        with self.assertRaises(ValueError):
            vitalidad("2026-12-14", None)
        self.assertEqual(
            vitalidad("2024-02-02", "rama-por-defecto")["ref"], "rama-por-defecto")

    def test_29_el_caso_que_la_motiva(self):
        """`usnistgov/oscal-cli`: `main` 2024-02-02, `develop` 2026-12-14.
        Las dos son ciertas y distan 1.046 días."""
        a = vitalidad("2024-02-02", "rama-por-defecto")
        b = vitalidad("2026-12-14", "cualquier-rama")
        self.assertNotEqual(a["fecha"], b["fecha"])

    def test_30_la_raiz_es_un_conjunto(self):
        with self.assertRaises(TypeError):
            raices("20f1dc0f9e4ac3bcd4d9a758a364713981ac3124")
        self.assertEqual(len(raices(["a", "b"])), 2)

    def test_30_familia_oscal_cli_comparte_las_dos_raices(self):
        fam = ["bd109cf0eefe2209398f9f203edd4867513453c3",
               "20f1dc0f9e4ac3bcd4d9a758a364713981ac3124"]
        self.assertTrue(comparten_historia(fam, fam))

    def test_30_el_nombre_no_prueba_linaje(self):
        """`GSA-TTS/compliance-trestle-gsa` NO desciende de
        `oscal-compass/compliance-trestle`: raíces distintas."""
        self.assertFalse(comparten_historia(
            ["59e4db084e169ad5c9b139d68a59037a8d32aba8"],
            ["53c5871cfffd17cc424dea8e9cbf0057538a6586"]))

    def test_ausencia_exige_denominador_y_unidad(self):
        with self.assertRaises(ValueError):
            ausencia(0, 0, "repositorios")
        self.assertIn("de 9", ausencia(0, 9, "consultas del plano"))

    def test_ratio_declara_unidades(self):
        self.assertIn("NO CONMENSURABLES", ratio(3704, "ficheros", 1052, "repositorios"))


class TestFraccion(unittest.TestCase):
    COH = [
        {"E1_hermano_con_repos": True, "E2_hermano_con_artefacto_del_plano": True},
        {"E1_hermano_con_repos": True, "E2_hermano_con_artefacto_del_plano": False},
        {"E1_hermano_con_repos": False, "E2_hermano_con_artefacto_del_plano": False},
    ]

    def test_el_numerador_debe_declararse(self):
        with self.assertRaises(ValueError):
            fraccion_emisora(self.COH, "mayoria")

    def test_las_dos_lecturas_difieren(self):
        self.assertEqual(fraccion_emisora(self.COH, "E1")[0], 2)
        self.assertEqual(fraccion_emisora(self.COH, "E2")[0], 1)


class TestD44_1(unittest.TestCase):
    """Regresión del defecto propio: el detector de cabeceras."""

    def _fallos(self, cuerpo):
        import re
        import tempfile
        import pase44_fraccion_emisora_gate as g
        with tempfile.TemporaryDirectory() as d:
            for sub in ("agents", "repos", "verticals", "intel", "compose"):
                os.makedirs(os.path.join(d, sub))
            for rel in g.FICHEROS_KB:
                extra = ""
                if rel == "intel/market.md":
                    extra = ("## Opportunities by region\n### North America\n### EMEA\n"
                             "### APAC\n### LATAM\n")
                open(os.path.join(d, rel), "w", encoding="utf-8").write(
                    "---\nindustry: technology\nregion: Global\nupdated: 2026-12-15\n---\n"
                    + extra + (cuerpo if rel == "agents/top.md" else ""))
            viejo, g.KB = g.KB, d
            try:
                fallos, _ = g.comprueba_kb()
            finally:
                g.KB = viejo
            return [f for f in fallos if "CABECERA" in f]

    def test_cabecera_legitima_no_es_defecto(self):
        bien = ("| Nombre | Repo | Licencia |\n|---|---|---|\n"
                "| x | [a/b](https://github.com/a/b) | MIT |\n")
        self.assertEqual(self._fallos(bien), [])

    def test_cabecera_sin_separador_si_es_defecto(self):
        mal = "| Nombre | Repo | Licencia |\n| x | y | MIT |\n"
        self.assertEqual(len(self._fallos(mal)), 1)

    def test_cabecera_repetida_en_el_cuerpo_es_defecto(self):
        mal = ("| Nombre | Repo | Licencia |\n|---|---|---|\n"
               "| x | y | MIT |\n| Nombre | Repo | Licencia |\n")
        self.assertEqual(len(self._fallos(mal)), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
