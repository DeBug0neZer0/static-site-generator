import unittest
from block_markdown import BlockType, markdown_to_blocks, block_to_block_type


class TestBlockMarkdown(unittest.TestCase):
    def test_markdown_to_blocks(self):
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

    def test_markdown_to_blocks_excessive_newlines(self):
        md = """
# Heading 1



Paragraph after multiple blank lines


- Item 1
- Item 2


"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# Heading 1",
                "Paragraph after multiple blank lines",
                "- Item 1\n- Item 2",
            ],
        )

    def test_markdown_to_blocks_empty_and_whitespace(self):
        self.assertEqual(markdown_to_blocks(""), [])
        self.assertEqual(markdown_to_blocks("   \n\n   \n"), [])

    def test_block_to_block_types(self):
        self.assertEqual(block_to_block_type("# heading 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### heading 6"), BlockType.HEADING)
        self.assertEqual(
            block_to_block_type("```\ncode\nmore code\n```"),
            BlockType.CODE,
        )
        self.assertEqual(
            block_to_block_type("> quote line 1\n>quote line 2"),
            BlockType.QUOTE,
        )
        self.assertEqual(
            block_to_block_type("- item 1\n- item 2\n- item 3"),
            BlockType.UNORDERED_LIST,
        )
        self.assertEqual(
            block_to_block_type("1. first\n2. second\n3. third"),
            BlockType.ORDERED_LIST,
        )
        self.assertEqual(
            block_to_block_type("Just a normal paragraph\nwith two lines."),
            BlockType.PARAGRAPH,
        )

    def test_block_to_block_type_invalid_fallbacks(self):
        # 7 hashes or missing space after hash -> paragraph
        self.assertEqual(block_to_block_type("####### too many hashes"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("#NoSpace"), BlockType.PARAGRAPH)
        # Single-line backticks without newline -> paragraph
        self.assertEqual(block_to_block_type("```inline code```"), BlockType.PARAGRAPH)
        # Broken quote line -> paragraph
        self.assertEqual(
            block_to_block_type("> valid quote\nnot a quote"),
            BlockType.PARAGRAPH,
        )
        # Broken unordered list -> paragraph
        self.assertEqual(
            block_to_block_type("- valid item\n* mixed marker"),
            BlockType.PARAGRAPH,
        )
        # Out-of-sequence or non-1-indexed ordered list -> paragraph
        self.assertEqual(
            block_to_block_type("1. first\n3. skipped second"),
            BlockType.PARAGRAPH,
        )
        self.assertEqual(
            block_to_block_type("2. starts at two\n3. three"),
            BlockType.PARAGRAPH,
        )


if __name__ == "__main__":
    unittest.main()
