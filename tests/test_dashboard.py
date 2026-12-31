import unittest
from pathlib import Path
try:
    from streamlit.testing.v1 import AppTest
except ImportError:
    AppTest = None

@unittest.skipIf(AppTest is None, "Instale requirements.txt para verificar a interface")
class DashboardTest(unittest.TestCase):
    def test_default_and_missing(self):
        app=AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'app.py'),default_timeout=30).run()
        self.assertFalse(list(app.exception))
        self.assertEqual(app.metric[0].value,'R$ 463.00 mi')
        app.radio[0].set_value('P&D').run()
        self.assertFalse(list(app.exception))
        self.assertEqual(app.metric[0].value,'R$ 163.00 mi')
        app.slider[0].set_value(2000).run()
        self.assertFalse(list(app.exception))
        self.assertEqual(app.metric[0].value,'Não disponível')
