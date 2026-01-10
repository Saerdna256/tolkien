import unittest

from blocktype import BlockType, block_to_block_type

class TestBlockToBlockType(unittest.TestCase):

    def test_None(self) -> None:
        self.assertRaises(ValueError, lambda: block_to_block_type(None)) # pyright: ignore[reportArgumentType]

    def test_Empty(self) -> None:
        self.assertEqual(BlockType.PARAGRAPH, block_to_block_type(""))

    def test_simple_heading(self) -> None:
        text = "# This should be a heading!"
        self.assertEqual(BlockType.HEADING, block_to_block_type(text))

    def test_seven_headings(self) -> None:
        text = "####### This should not be a heading!"
        self.assertEqual(BlockType.PARAGRAPH, block_to_block_type(text))

    def test_code(self) -> None:
        text = """```
This is a premormatted
codece segment!```"""
        self.assertEqual(BlockType.CODE, block_to_block_type(text))

    def test_quote_block(self) -> None:
        text = """> Line one
> Line Two
> Line Three"""
        self.assertEqual(BlockType.QUOTE, block_to_block_type(text))

    def test_malformed_quote(self) -> None:
        text = """> Correct
Not correct
> Correct"""
        self.assertEqual(BlockType.PARAGRAPH, block_to_block_type(text))

    def test_unordered_list(self) -> None:
        text = """- Item One
- Item Two"""
        self.assertEqual(BlockType.UNORDERED_LIST, block_to_block_type(text))

    def test_malformed_unordered_list(self) -> None:
        text = """. Correct
Not Corect -
- Correct"""
        self.assertEqual(BlockType.PARAGRAPH, block_to_block_type(text))

    def test_ordered_list(self) -> None:
        text = """1. One
2. Tow
3. Three"""
        self.assertEqual(BlockType.ORDERED_LIST, block_to_block_type(text))

    def test_malformed_orderfed_list(self) -> None:
        text = """ 1. Incorrect"""
        self.assertEqual(BlockType.PARAGRAPH, block_to_block_type(text))

    def test_trailing_nonsense(self) -> None:
        text = """1. One
An some stupid stuff!"""
        self.assertEqual(BlockType.PARAGRAPH, block_to_block_type(text))