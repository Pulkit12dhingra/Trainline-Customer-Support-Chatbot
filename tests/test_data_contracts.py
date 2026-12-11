import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class IntentDatasetContractTests(unittest.TestCase):
    def load_dataset(self, filename):
        path = ROOT / "data" / filename
        with path.open(encoding="utf-8") as handle:
            dataset = json.load(handle)
        self.assertIsInstance(dataset, dict)
        self.assertIn("intents", dataset)
        self.assertIsInstance(dataset["intents"], list)
        self.assertTrue(dataset["intents"], f"{filename} must contain intents")
        return dataset["intents"]

    def assert_records_complete(self, filename, fields):
        for index, intent in enumerate(self.load_dataset(filename)):
            with self.subTest(filename=filename, intent=index):
                self.assertIsInstance(intent, dict)
                for field in fields:
                    self.assertIn(field, intent)
                    values = intent[field]
                    self.assertIsInstance(values, list)
                    self.assertTrue(values, f"{field} must not be empty")
                    self.assertTrue(all(isinstance(v, str) and v.strip() for v in values))

    def test_general_intents_have_patterns_and_responses(self):
        self.assert_records_complete("intents.json", ("patterns", "responses"))

    def test_train_intents_have_patterns_and_responses(self):
        self.assert_records_complete("train_Data.json", ("patterns", "responses"))

    def test_general_intents_have_non_empty_tags(self):
        for index, intent in enumerate(self.load_dataset("intents.json")):
            with self.subTest(intent=index):
                self.assertIsInstance(intent.get("tag"), str)
                self.assertTrue(intent["tag"].strip())

    def test_train_intents_have_non_empty_names(self):
        for index, intent in enumerate(self.load_dataset("train_Data.json")):
            with self.subTest(intent=index):
                self.assertIsInstance(intent.get("intent"), str)
                self.assertTrue(intent["intent"].strip())

if __name__ == "__main__":
    unittest.main()
