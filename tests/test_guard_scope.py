import re
import unittest
from pathlib import Path


SKILLS = Path(__file__).resolve().parents[1] / "skills"
GUARD = (
    "guard-activate-onboarding",
    "guard-defend-renewal",
    "guard-gauge-diagnostic",
    "guard-review-qbr",
    "guard-uplift-expansion",
)

# Coverage countries for Western Europe in the industry reference.
WESTERN_EUROPE = {
    "Austria", "Belgium", "Finland", "France", "Germany", "Greece", "Italy",
    "Luxembourg", "Netherlands", "Norway", "Portugal", "Spain", "Sweden", "Switzerland",
}


class GuardScope(unittest.TestCase):
    def test_regional_and_sector_limits(self):
        for skill in GUARD:
            with self.subTest(skill=skill):
                references = SKILLS / skill / "references"
                rules = (references / "operating-principles.md").read_text(encoding="utf-8")
                gates = (references / "operating-principles-cont.md").read_text(encoding="utf-8")
                scope = rules.split("3. **Market scope.**", 1)[1].split("\n4.", 1)[0]
                for region in ("India", "Southeast Asia", "Middle East and Africa",
                               "United Kingdom", "Western Europe", "United States"):
                    self.assertIn(region, scope)
                self.assertIn("North Africa, Nigeria and Kenya", scope)
                self.assertIn("United States only", scope)
                self.assertIn("no regional guidance", scope)
                self.assertRegex(scope, r"all EU.*ask which countries")
                countries = re.search(r"Western Europe covers only ([^.]+)\.", scope)
                self.assertIsNotNone(countries)
                names = re.split(r", | and ", countries.group(1).replace("the Netherlands", "Netherlands"))
                self.assertCountEqual(names, WESTERN_EUROPE)
                self.assertIn("Western European markets", rules)
                self.assertIn("CNIL guidance in France", rules)
                self.assertIn("Name the country", rules)
                self.assertIn("Healthcare and health technology are outside scope", rules)
                self.assertRegex(gates, r"\| 1 \| Market scope .*Which countries.*Rule 2\.3")
                self.assertRegex(gates, r"\| 5 \| Regulated vertical .*country.*regulatory regime.*Rule 2\.5")
                self.assertNotRegex(rules + gates, r"(?i)HIPAA|BfArM|health-tech|Multi-country EU markets")


if __name__ == "__main__":
    unittest.main()
