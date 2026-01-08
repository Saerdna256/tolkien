import unittest

from textnode import TextNode, TextType
from texttotextnode import text_to_textnodes

class TestTextToTextNode(unittest.TestCase):

    def test_empty_string(self) -> None:
        expected = []
        self.assertListEqual(expected, text_to_textnodes(""))
    
    def test_no_string(self) -> None:
        self.assertListEqual([], text_to_textnodes(""))

    def test_pure_text(self) -> None:
        expected = [ TextNode("This is pure text!", TextType.TEXT),]
        text = "This is pure text!"
        self.assertListEqual(expected, text_to_textnodes(text))

    def test_italics(self) -> None:
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("in italics!", TextType.ITALIC)
        ]
        text = "This is _in italics!_"
        self.assertListEqual(expected, text_to_textnodes(text))

    def test_bold(self) -> None:
        expected = [
            TextNode("BOLD FACE", TextType.BOLD),
            TextNode(" here!", TextType.TEXT)
        ]
        text = "**BOLD FACE** here!"
        self.assertListEqual(expected, text_to_textnodes(text))

    def test_code_with_markup_inside(self) -> None:
        expected = [
            TextNode("Following is a code segment ", TextType.TEXT),
            TextNode("with **bold** and _italics_ markup", TextType.CODE),
            TextNode(" inside", TextType.TEXT),
        ]
        text = "Following is a code segment `with **bold** and _italics_ markup` inside"
        self.assertListEqual(expected, text_to_textnodes(text))

    def test_all_together(self) -> None:
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        self.assertListEqual(expected, text_to_textnodes(text))

    
