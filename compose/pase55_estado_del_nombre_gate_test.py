#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la puerta del estado del nombre — pase 55."""

import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pase55_estado_del_nombre_gate import (  # noqa: E402
    ANOMALIA, E422, FORK_NO_INDEXADO, MUERTO, NA, NO_EXISTE, NOMBRE_CADUCADO,
    NOMBRE_VIGENTE, OK1, VIVO, ZERO, clasificar, confirma_renombrado, publicable,
)

SNAP = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "pase55_snapshot_nombres.json")


class TestCuatroEstados(unittest.TestCase):
    def test_vigente(self):
        self.assertEqual(clasificar(VIVO, OK1), NOMBRE_VIGENTE)

    def test_caducado_no_lo_rescata_fork_true(self):
        # huggingface/safetensors: 422 con y sin fork:true
        self.assertEqual(clasificar(VIVO, E422, E422), NOMBRE_CADUCADO)

    def test_fork_lo_rescata_fork_true(self):
        # securesign/model-transparency: ZERO sin fork:true, OK1 con el
        self.assertEqual(clasificar(VIVO, ZERO, OK1), FORK_NO_INDEXADO)

    def test_no_existe(self):
        self.assertEqual(clasificar(MUERTO, E422), NO_EXISTE)


class TestElDefectoQueCorrige(unittest.TestCase):
    """ZERO y E422 NO son la misma respuesta: ese fue el fallo del pase 54."""

    def test_zero_y_e422_no_colapsan(self):
        self.assertNotEqual(clasificar(VIVO, ZERO, OK1), clasificar(VIVO, E422, E422))

    def test_zero_sin_tercer_instrumento_no_decide(self):
        # Honestidad obligatoria: sin fork:true no se puede clasificar un ZERO.
        self.assertEqual(clasificar(VIVO, ZERO, NA), ANOMALIA)


class TestAnomalias(unittest.TestCase):
    def test_muerto_pero_buscable_es_anomalia(self):
        self.assertEqual(clasificar(MUERTO, OK1), ANOMALIA)

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            clasificar("QUIZA", OK1)
        with self.assertRaises(ValueError):
            clasificar(VIVO, "200")


class TestHead(unittest.TestCase):
    def test_head_identico_prueba_renombrado(self):
        self.assertTrue(confirma_renombrado("8e8e522e", "8e8e522e"))

    def test_head_distinto_no_prueba_renombrado(self):
        # securesign (dedbda93) vs sigstore (a8f6a4f1): NO es un renombrado
        self.assertFalse(confirma_renombrado("dedbda93", "a8f6a4f1"))

    def test_head_ausente_no_prueba_nada(self):
        self.assertFalse(confirma_renombrado(None, "8e8e522e"))


class TestPublicable(unittest.TestCase):
    def test_solo_el_vigente_es_publicable(self):
        self.assertTrue(publicable(NOMBRE_VIGENTE))
        for estado in (FORK_NO_INDEXADO, NOMBRE_CADUCADO, NO_EXISTE, ANOMALIA):
            self.assertFalse(publicable(estado), estado)


class TestSnapshotReal(unittest.TestCase):
    def setUp(self):
        with open(SNAP, encoding="utf-8") as fh:
            self.filas = json.load(fh)["filas"]

    def test_las_17_filas_clasifican_como_se_midio(self):
        for f in self.filas:
            self.assertEqual(
                clasificar(f["ls_remote"], f["repo_q"], f.get("fork_q", NA)),
                f["esperado"], f["slug"])

    def test_los_controles_inventados_estan_muertos(self):
        inventados = [f for f in self.filas if "control-inventado" in f["slug"]]
        self.assertEqual(len(inventados), 2)
        for f in inventados:
            self.assertEqual(f["esperado"], NO_EXISTE)

    def test_hay_exactamente_un_caducado_y_un_fork(self):
        est = [f["esperado"] for f in self.filas]
        self.assertEqual(est.count(NOMBRE_CADUCADO), 1)
        self.assertEqual(est.count(FORK_NO_INDEXADO), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
