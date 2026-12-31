import tempfile
import shutil
import unittest
from pathlib import Path
from pipeline import ROOT, number, run

class IndicatorsTest(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(number('2.854'), 2854)
        self.assertEqual(number('0,003'), .003)
        self.assertEqual(number('0,0'), 0)
        self.assertIsNone(number('-'))
        with self.assertRaises(ValueError): number('-1')
    def test_official_checkpoints(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            shutil.copytree(ROOT/'data/raw',root/'data/raw')
            report=run(root)
            self.assertEqual(report['observacoes'],1344)
            self.assertEqual(report['ufs'],27)
            self.assertEqual(report['goias_2023']['ct_milhoes'],463)
            self.assertEqual(report['goias_2023']['pd_milhoes'],163)
            self.assertEqual(report['goias_2023']['ct_sobre_receitas_pct'],.79)
            self.assertEqual(len(report['auditoria_somas']),48)
            self.assertTrue((root/'data/processed/series.csv').exists())
