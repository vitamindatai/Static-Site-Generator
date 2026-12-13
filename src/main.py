from textnode import TextNode, TextType
from enum import Enum

def main():
    test = TextNode("dummy", TextType.PLAIN)
    print(test.__repr__())

main()
