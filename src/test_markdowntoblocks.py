import unittest
from split_blocks import markdown_to_blocks

class TestSplitBlocks(unittest.TestCase):
    def test_markdown_to_blocks__sample(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    def test_markdown_to_blocks__example(self):
        md = """
# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.

- This is the first list item in a list block
- This is a list item
- This is another list item
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# This is a heading",
                "This is a paragraph of text. It has some **bold** and _italic_ words inside of it.",
                "- This is the first list item in a list block\n- This is a list item\n- This is another list item",
            ],
        )
    def test_markdown_to_blocks__loremipsum(self):
        md = """
- Lorem ipsum dolor sit amet,
- consectetur adipiscing elit.

Quisque elit nunc, **ullamcorper non quam in,** viverra molestie massa.

Vestibulum fringilla pharetra _mauris_,
eu posuere diam gravida id.

- Praesent iaculis bibendum velit non pretium.
- Quisque eu hendrerit dui.
- Mauris consectetur ipsum ut lacus tempor mattis.
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "- Lorem ipsum dolor sit amet,\n- consectetur adipiscing elit.",
                "Quisque elit nunc, **ullamcorper non quam in,** viverra molestie massa.",
                "Vestibulum fringilla pharetra _mauris_,\neu posuere diam gravida id.",
                "- Praesent iaculis bibendum velit non pretium.\n- Quisque eu hendrerit dui.\n- Mauris consectetur ipsum ut lacus tempor mattis.",
            ],
        )

if __name__ == "__main__":
    unittest.main()
