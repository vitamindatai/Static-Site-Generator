import unittest
from split_delimiter import split_nodes_delimiter, split_nodes_image, split_nodes_link
from textnode import TextType, TextNode

def text_to_textnodes(text: str):
    link_pass = split_nodes_link([TextNode(text, TextType.TEXT)])
    image_pass = split_nodes_image(link_pass)
    bold_pass = split_nodes_delimiter(image_pass, "**", TextType.BOLD)
    italic_pass = split_nodes_delimiter(bold_pass, "_", TextType.ITALIC)
    code_pass = split_nodes_delimiter(italic_pass, "`", TextType.CODE)
    return code_pass
