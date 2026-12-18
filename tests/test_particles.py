import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from particles_lab.core import analyze, demo, region_for, chart_svg, REGIONS
from particles_lab.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class CoreTests(unittest.TestCase):
    def test_regions(self):
        self.assertIn("LEO", region_for(550))
        self.assertIn("Inner", region_for(3000))
        self.assertIn("Slot", region_for(9000))
        self.assertIn("Outer", region_for(20200))
        self.assertIn("Beyond", region_for(80000))
    def test_demo_deterministic(self):
        self.assertEqual(demo(), demo())
        d = demo(); self.assertEqual(d["region"], "Outer belt (electrons)")
        self.assertGreater(d["dose_mrad_day"], 0); self.assertGreater(d["tid_krad"], 0)
    def test_shielding_reduces_dose(self):
        thin = analyze(shielding_mm=0)["dose_mrad_day"]
        thick = analyze(shielding_mm=10)["dose_mrad_day"]
        self.assertLess(thick, thin)
    def test_storm_worse_than_quiet(self):
        self.assertGreater(analyze(solar="storm")["dose_mrad_day"], analyze(solar="quiet")["dose_mrad_day"])
    def test_inner_belt_flux_high(self):
        self.assertGreater(analyze(altitude_km=3000)["flux_index"], analyze(altitude_km=9000)["flux_index"])
    def test_invalid_solar(self):
        with self.assertRaises(ValueError): analyze(solar="wild")
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("<svg", chart_svg()); self.assertIn("inner", chart_svg())
    def test_regions_trilingual_notes(self):
        for r in REGIONS:
            self.assertEqual(set(r["note"]), {"en", "pt", "es"})

class I18nTests(unittest.TestCase):
    def test_page_dictionaries_same_keys(self):
        m = re.search(r"const I18N=(\{.*?\});", PAGE, re.S)
        self.assertIsNotNone(m)
        d = json.loads(m.group(1))
        self.assertEqual(set(d), {"en", "pt", "es"})
        self.assertEqual(set(d["en"]), set(d["pt"]))
        self.assertEqual(set(d["en"]), set(d["es"]))
        self.assertGreaterEqual(len(d["en"]), 15)
    def test_selector_and_storage(self):
        for token in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara-lang"):
            self.assertIn(token, PAGE)
    def test_readmes_exist_and_link(self):
        en = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
        pt = open(os.path.join(ROOT, "README.pt-BR.md"), encoding="utf-8").read()
        es = open(os.path.join(ROOT, "README.es.md"), encoding="utf-8").read()
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
        self.assertIn("README.md", pt); self.assertIn("README.md", es)
        for doc in (en, pt, es):
            self.assertIn("assets/demo.gif", doc); self.assertIn("127.0.0.1:14820", doc)

if __name__ == "__main__":
    unittest.main()
