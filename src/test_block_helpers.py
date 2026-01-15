import unittest

from mdblockhelpers import text_to_child, text_to_paragraph
from leafnode import LeafNode
from parentnode import ParentNode

class TestTextToChild(unittest.TestCase):

    def test_blank(self) -> None:
        self.assertEqual([], text_to_child(""))

    def test_None(self) -> None:
        self.assertEqual([], text_to_child(None)) # pyright: ignore[reportArgumentType]

    def test_standard_case(self) -> None:
        input = "This is **BOLD** and _italics_ text, together this ```**code**``` and  a [link](https://google.com/) as well as an ![image](/img/test.png)!"
        expected = [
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
        #self.maxDiff = None
        result = text_to_child(input)
        #print("Expected:", repr(expected))
        #print("Actual:  ", repr(result))
        #print("Length match:", len(expected) == len(result))
        #for i, (e, a) in enumerate(zip(expected, result)):
        #    if e != a:
        #        print(f"Difference at index {i}:")
        #        print("Expected:", repr(e))
        #        print("Actual:  ", repr(a))
        #        break
        self.assertEqual(expected, result)

class TestTextToParagraph(unittest.TestCase):
    def test_none(self) -> None:
        self.assertRaises(ValueError, lambda:text_to_paragraph(None)) # pyright: ignore[reportArgumentType]

    def test_blank(self) -> None:
        self.assertEqual(text_to_paragraph(""), ParentNode("p", []))

    def test_standard_case(self) -> None:
        input = "This is **BOLD** and _italics_ text, together\nthis ```**code**``` and  a [link](https://google.com/) as well as an ![image](/img/test.png)!"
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
        expected_node = ParentNode("p", expected_children) # pyright: ignore[reportArgumentType]
        self.assertEqual(text_to_paragraph(input), expected_node)