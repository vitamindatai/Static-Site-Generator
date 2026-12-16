import unittest
from htmlnode import ParentNode, LeafNode, HTMLNode
from textnode import TextNode, TextType, text_node_to_html_node

class TestTexttoHTML(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
    def test_bold(self):
        node = TextNode("This is a bold node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold node")
    def test_italic(self):
        node = TextNode("This is an italic node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is an italic node")
    def test_link(self):
        node = TextNode("This is a link", TextType.LINK)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a", html_node.props)
        self.assertEqual(html_node.value, "This is a link", {"href": html_node.props})
    def test_image(self):
        node = TextNode("This is an image", TextType.IMAGE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img", html_node.props)
        self.assertEqual(html_node.value, "", {"src": html_node.props, "alt": html_node.props})

if __name__ == "__main__":
    unittest.main()
