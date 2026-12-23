import unittest
from block_to_blocktype import block_to_blocktype
from blocknode import BlockType

class TestBlockType(unittest.TestCase):
    def test_blocktype__heading_1(self):
        block = "# Wow, a Heading"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.HEADING)
    def test_blocktype__heading_6(self):
        block = "###### Wow, a Heading"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.HEADING)
    def test_blocktype__code(self):
        block = "```Wow, it's code```"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.CODE)
    def test_blocktype__code_noclose(self):
        block = "```Wow, it's not code"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def test_blocktype__quote_nospace(self):
        block = ">Quote with no space"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.QUOTE)
    def test_blocktype__quote_space(self):
        block = "> Quote with space"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.QUOTE)
    def test_blocktype__quote_multiline(self):
        block = "> Quote with space\n>Quote with no space"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.QUOTE)
    def test_blocktype__quote_broken(self):
        block = "> Quote with space\nBut no arrow here"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def test_blocktype__unordered_list(self):
        block = "- An\n- Unordered\n- List"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)
    def test_blocktype__unordered_list_nospaces(self):
        block = "-An\n-Improperly\n-Formatted\n-Unordered\n-List"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def test_blocktype__unordered_list_mixedspaces(self):
        block = "- A\n- Partially\n-Formatted\n-Unordered\n-List"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)
    def test_blocktype__ordered_list(self):
        block = "1. Dogs\n2. Are\n3. Cooler\n4. Than\n5. You"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.ORDERED_LIST)
    def test_blocktype__ordered_list_broken(self):
        block = "1. Dogs\n2.Are\n3. Cooler\n4. Than\n5. You"
        block_type = block_to_blocktype(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

if __name__ == "__main__":
    unittest.main()
