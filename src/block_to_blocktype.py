from blocknode import BlockType
import re

def block_to_blocktype(block: text) -> BlockType:
    if match := re.search(r"^#+", block):
        return BlockType.HEADING
    if block.startswith("```") and block.endswith("```"):
        return BlockType.CODE
    split_lines = block.split("\n")
    quote_list = []
    unordered_list = []
    ordered_list = []
    for i in range(len(split_lines)):
        quote_list.append(split_lines[i].startswith(">"))
        unordered_list.append(split_lines[i].startswith("- "))
        ordered_list.append(split_lines[i].startswith(f"{i+1}. "))
    if all(quote_list):
        return BlockType.QUOTE
    if all(unordered_list):
        return BlockType.UNORDERED_LIST
    if all(ordered_list):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH
