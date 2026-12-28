import unittest

from src.faq_extraction import CONTENT_SELECTOR, find_content_element


class FakeDriver:
    def __init__(self, element):
        self.element = element
        self.calls = []

    def find_element(self, strategy, selector):
        self.calls.append((strategy, selector))
        return self.element


class FaqExtractionLocatorTests(unittest.TestCase):
    def test_uses_css_selector_for_both_classes(self):
        element = object()
        driver = FakeDriver(element)

        result = find_content_element(driver)

        self.assertIs(result, element)
        self.assertEqual(driver.calls, [("css selector", CONTENT_SELECTOR)])
        self.assertEqual(CONTENT_SELECTOR, "div.tab-content-layer.current")

    def test_propagates_missing_element_for_existing_fallback(self):
        class MissingElementDriver:
            def find_element(self, strategy, selector):
                raise LookupError("not found")

        with self.assertRaises(LookupError):
            find_content_element(MissingElementDriver())


if __name__ == "__main__":
    unittest.main()
