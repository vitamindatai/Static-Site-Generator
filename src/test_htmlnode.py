import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_html_eq(self):
        node = HTMLNode("a", "this is text", None, {"href": "https://www.google.com"})
        node2 = HTMLNode("a", "this is text", None, {"href": "https://www.google.com"})
        self.assertEqual(node, node2)
    def test_html_not_eq(self):
        node = HTMLNode("a", "this is text", None, {"href": "https://www.google.com"})
        node2 = HTMLNode("a", "this is also text", None, {"href": "https://www.boot.dev/"})
        self.assertNotEqual(node, node2)
    def test_html_not_eq_2(self):
        node = HTMLNode("a", "this is text", None, {"href": "https://www.google.com"})
        node2 = HTMLNode("a", "this is also text", None, {
            "href": "https://www.google.com",
            "target": "_blank",
        })
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()
