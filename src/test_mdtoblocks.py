import unittest

from mdblockhelpers import markdown_to_blocks

class TestMarkdownToBlocks(unittest.TestCase):
    
    def test_general_case(self) -> None:
        md = """
        
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line


- This is a list
- with items

"""
        expected = [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ]
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, expected)

    def test_empty(self) -> None:
        md = ""
        expected = []
        result = markdown_to_blocks(md)
        self.assertEqual(expected, result)