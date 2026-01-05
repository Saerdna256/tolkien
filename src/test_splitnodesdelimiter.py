import unittest

from node_helpers import split_nodes_delimiter
from textnode import TextType, TextNode

class TestSplitNodesDelimiter(unittest.TestCase):
    compoundNodes = [
        TextNode("This is a pure text node!", TextType.TEXT),
        TextNode("This already is code!", TextType.CODE),
        TextNode("And this is already BOLD!", TextType.BOLD),
        TextNode("Let's try **BOLD TEXT** and _italic Text_", TextType.TEXT),
        TextNode("Let's try **BOLD TEXT** and **ANOTHER BOLD TEXT**", TextType.TEXT),
        TextNode("How do we fare with `a code block with **bold text inside**`?", TextType.TEXT),
        TextNode("This is **invalid markup!", TextType.TEXT)
    ]

    def test_invalid_nodes(self) -> None:
        self.assertRaises(ValueError, lambda:split_nodes_delimiter(None, "bla", TextType.IMAGE)) # pyright: ignore[reportArgumentType]

    def test_invalid_delimiter(self) -> None:
        self.assertRaises(ValueError, lambda:split_nodes_delimiter(self.compoundNodes, None, TextType.TEXT)) # pyright: ignore[reportArgumentType]

    def test_invalid_markup(self) -> None:
        self.assertRaises(ValueError, lambda:split_nodes_delimiter([self.compoundNodes[6]], "**", TextType.BOLD))

    def test_onlyNoneTextNode(self) -> None:
        expected = [TextNode("This already is code!", TextType.CODE)]
        result = split_nodes_delimiter([self.compoundNodes[1]], "**", TextType.BOLD)
        self.assertEqual(expected, result)

    def test_onlyTextNode(self) -> None:
        expected = [TextNode("This is a pure text node!", TextType.TEXT)]
        result = split_nodes_delimiter([self.compoundNodes[0]], "_", TextType.ITALIC)
        self.assertEqual(expected, result)

    def test_boldText(self) -> None:
        expected = [
            TextNode("Let's try ", TextType.TEXT),
            TextNode("BOLD TEXT", TextType.BOLD),
            TextNode(" and _italic Text_", TextType.TEXT)
        ]
        result = split_nodes_delimiter([self.compoundNodes[3]], "**", TextType.BOLD)
        self.assertEqual(expected, result)

    def test_severalBoldTexts(self) -> None:
        expected = [
            TextNode("Let's try ", TextType.TEXT),
            TextNode("BOLD TEXT", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("ANOTHER BOLD TEXT", TextType.BOLD)
        ]
        result = split_nodes_delimiter([self.compoundNodes[4]], "**", TextType.BOLD)
        self.assertEqual(expected, result)

    def test_italics(self) -> None:
        expected = [
            TextNode("Let's try **BOLD TEXT** and ", TextType.TEXT),
            TextNode("italic Text", TextType.ITALIC)
        ]
        result = split_nodes_delimiter([self.compoundNodes[3]], "_", TextType.ITALIC)
        self.assertEqual(result, expected)

    def test_code_block(self) -> None:
        expected = [
            TextNode("How do we fare with ", TextType.TEXT),
            TextNode("a code block with **bold text inside**", TextType.CODE),
            TextNode("?", TextType.TEXT)
        ]
        result = split_nodes_delimiter([self.compoundNodes[5]], "`", TextType.CODE)
        self.assertEqual(result, expected)

    def test_several_nodes(self) -> None:
        expected = [
            TextNode("And this is already BOLD!", TextType.BOLD), 
            TextNode("Let's try " , TextType.TEXT),
            TextNode("BOLD TEXT", TextType.BOLD),
            TextNode(" and _italic Text_", TextType.TEXT),
            TextNode("Let's try " , TextType.TEXT),
            TextNode("BOLD TEXT", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("ANOTHER BOLD TEXT", TextType.BOLD)
        ]
        result = split_nodes_delimiter(self.compoundNodes[2:5], "**", TextType.BOLD)
        self.assertEqual(result, expected)
        