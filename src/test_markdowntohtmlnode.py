import unittest

from markdowntohtmlnode import markdown_to_html_node
from leafnode import LeafNode
from parentnode import ParentNode

class TestMarkdownToHtmlNode(unittest.TestCase):

    def test_blank(self) -> None:
        self.assertRaises(ValueError, lambda: markdown_to_html_node(""))
    
    def test_None(self) -> None:
        self.assertRaises(ValueError, lambda: markdown_to_html_node(None)) # pyright: ignore[reportArgumentType]
    
    def test_paragrapgh(self) -> None:
        input = "This is **BOLD** and _italics_ text, together\nthis ```**code**``` and  a [link](https://google.com/) as well as an ![image](/img/test.png)!"
        #expected = "<p>This is <b>BOLD</b> and <i>italics</i> test, together this <code>**code</code> and a <a href=\"https://google.com/\">link</a> as well as an <img src=\"/immg/test.png\" alt=\"image\"!</p>"
        
        expected_children = [
            LeafNode(None, "This is "),
            LeafNode("b", "BOLD"),
            LeafNode(None, " and "),
            LeafNode("i", "italics"),
            LeafNode(None, " text, together this "),
            LeafNode("code", "**code**"), 
            LeafNode(None, " and  a "),
            LeafNode("a", "link", {"href":"https://google.com/"}),
            LeafNode(None, " as well as an "),
            LeafNode("img", "", {"src": "/img/test.png", "alt": "image"}),
            LeafNode(None, "!")
        ]
        expectedParent = ParentNode("p", expected_children) # pyright: ignore[reportArgumentType]
        expected = ParentNode("div", [expectedParent])
        result = markdown_to_html_node(input)
        
        self.assertEqual(expected, result) # pyright: ignore[reportArgumentType]