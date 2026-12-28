"""Small, browser-independent helpers for FAQ page extraction."""

CONTENT_SELECTOR = "div.tab-content-layer.current"


def find_content_element(driver):
    """Return the current FAQ content layer using a compound CSS selector."""
    return driver.find_element("css selector", CONTENT_SELECTOR)
