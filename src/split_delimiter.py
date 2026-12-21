import unittest
from enum import Enum
from textnode import TextNode, TextType
from extractimageslinks import extract_markdown_images, extract_markdown_links

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.extend([node])
        else:
            split_nodes = node.text.split(delimiter)
            for i in range(len(split_nodes)):
                if split_nodes[i] == "":
                    continue
                if len(split_nodes) % 2 == 0:
                    raise Exception("invalid markdown syntax")
                if i % 2 == 0:
                    new_nodes.extend([TextNode(split_nodes[i], TextType.TEXT)])
                else:
                    new_nodes.extend([TextNode(split_nodes[i], text_type)])
    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    temp_nodes = []
    for old_node in old_nodes:
        image_matches = extract_markdown_images(old_node.text)
        remaining_text = old_node.text
        if image_matches == []:
            new_nodes.append(old_node)
        else:
            for match in image_matches:
                split_nodes = remaining_text.split(f"![{match[0]}]({match[1]})", 1)
                if len(split_nodes) != 2:
                    raise ValueError("invalid markdown, image section not closed")
                temp_nodes.append(split_nodes[0])
                temp_nodes.append(match)
                remaining_text = split_nodes[1]
            if remaining_text != "":
                temp_nodes.append(remaining_text)
            for i in range(len(temp_nodes)):
                if i % 2 == 0:
                    new_nodes.extend([TextNode(temp_nodes[i], TextType.TEXT)])
                else:
                    new_nodes.extend([TextNode(temp_nodes[i][0], TextType.IMAGE, temp_nodes[i][1])])
    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    temp_nodes = []
    for old_node in old_nodes:
        link_matches = extract_markdown_links(old_node.text)
        remaining_text = old_node.text
        if link_matches == []:
            new_nodes.append(old_node)
        else:
            for match in link_matches:
                split_nodes = remaining_text.split(f"[{match[0]}]({match[1]})", 1)
                if len(split_nodes) != 2:
                    raise ValueError("invalid markdown, link section not closed")
                temp_nodes.append(split_nodes[0])
                temp_nodes.append(match)
                remaining_text = split_nodes[1]
            if remaining_text != "":
                temp_nodes.append(remaining_text)
            for i in range(len(temp_nodes)):
                if i % 2 == 0:
                    new_nodes.extend([TextNode(temp_nodes[i], TextType.TEXT)])
                else:
                    new_nodes.extend([TextNode(temp_nodes[i][0], TextType.LINK, temp_nodes[i][1])])
    return new_nodes
