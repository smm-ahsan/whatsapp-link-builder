import unittest

from whatsapp_link_builder import build_link, html_button, normalize_phone


class NormalizePhoneTests(unittest.TestCase):
    def test_local_malta_number_gets_country_code(self):
        self.assertEqual(normalize_phone("7912 3456"), "35679123456")

    def test_international_formats(self):
        self.assertEqual(normalize_phone("+356 7912-3456"), "35679123456")
        self.assertEqual(normalize_phone("00356 79123456"), "35679123456")
        self.assertEqual(normalize_phone("(+44) 7355 000214"), "447355000214")

    def test_custom_default_country(self):
        self.assertEqual(normalize_phone("0300 1234567", "92"), "923001234567")

    def test_invalid_numbers_raise(self):
        for bad in ["", "123", "call me", "+0 1234567"]:
            with self.assertRaises(ValueError):
                normalize_phone(bad)


class BuildLinkTests(unittest.TestCase):
    def test_link_without_message(self):
        self.assertEqual(build_link("7912 3456"), "https://wa.me/35679123456")

    def test_message_is_url_encoded(self):
        link = build_link("7912 3456", "Hi, table for 2 please?")
        self.assertEqual(
            link,
            "https://wa.me/35679123456?text=Hi%2C%20table%20for%202%20please%3F",
        )

    def test_html_button_escapes_label(self):
        snippet = html_button("https://wa.me/35679123456", "Order <now>")
        self.assertIn('href="https://wa.me/35679123456"', snippet)
        self.assertIn("Order &lt;now&gt;", snippet)


if __name__ == "__main__":
    unittest.main()
