import unittest

def markdown_to_blocks(markdown: str) -> list[str]:
    split_blocks = markdown.split('\n\n')
    final_blocks = []
    for block in split_blocks:
        temp_block = block.strip()
        if temp_block == "":
            continue
        final_blocks.append(temp_block)
    return final_blocks
