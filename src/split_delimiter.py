import unittest
from enum import Enum
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.extend([node])
        else:
            split_nodes = node.text.split(delimiter)
            for i in range(len(split_nodes)):
                if len(split_nodes) % 2 == 0:
                    raise Exception("invalid markdown syntax")
                if i % 2 == 0:
                    new_nodes.extend([TextNode(split_nodes[i], TextType.TEXT)])
                else:
                    new_nodes.extend([TextNode(split_nodes[i], text_type)])
    return new_nodes
