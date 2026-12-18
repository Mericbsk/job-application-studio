import unittest
from core import analyze, extract_skills

class ApplicationTests(unittest.TestCase):
    def test_overlap(self):
        r = analyze("Python and SQL", "Python, SQL, Docker")
        self.assertEqual(r["score"], 67)
        self.assertEqual(r["missing"], ["Docker"])
        self.assertNotIn("Docker", r["letter"])
    def test_boundaries(self):
        self.assertEqual(extract_skills("JavaScript"), ["JavaScript"])
    def test_empty(self):
        with self.assertRaises(ValueError):
            analyze("", "Python")
    def test_unknown(self):
        self.assertIsNone(analyze("Student", "Curiosity")["score"])
    def test_german(self):
        self.assertIn("Mit freundlichen Grüßen", analyze("Python", "Python", "Deutsch")["letter"])

if __name__ == "__main__":
    unittest.main()
