import unittest
from textnode import TextNode, TextType
from text_to_textnodes import text_to_textnodes

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    def test_not_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)
    def test_not_eq_url(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://www.boot.dev/")
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

class TestTexttoTextNode(unittest.TestCase):
    def test_eq_given(self):
        node = text_to_textnodes("This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)")
        self.assertEqual(node, [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ])
    def test_eq_rick(self):
        node = text_to_textnodes("We're no strangers to [love](https://en.wikipedia.org/wiki/Love); you know the `rules`, and **so do I.**")
        self.assertEqual(node, [
            TextNode("We're no strangers to ", TextType.TEXT),
            TextNode("love", TextType.LINK, "https://en.wikipedia.org/wiki/Love"),
            TextNode("; you know the ", TextType.TEXT),
            TextNode("rules", TextType.CODE),
            TextNode(", and ", TextType.TEXT),
            TextNode("so do I.", TextType.BOLD)
        ])
    def test_eq_pokemon(self):
        node = text_to_textnodes("**I** wanna be **the very best** like ![no one](https://archives.bulbagarden.net/media/upload/c/cd/Ash_JN.png) _ever_ was.")
        self.assertEqual(node, [
            TextNode("I", TextType.BOLD),
            TextNode(" wanna be ", TextType.TEXT),
            TextNode("the very best", TextType.BOLD),
            TextNode(" like ", TextType.TEXT),
            TextNode("no one", TextType.IMAGE, "https://archives.bulbagarden.net/media/upload/c/cd/Ash_JN.png"),
            TextNode(" ", TextType.TEXT),
            TextNode("ever", TextType.ITALIC),
            TextNode(" was.", TextType.TEXT)
        ])

if __name__ == "__main__":
    unittest.main()
