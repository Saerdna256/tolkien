import unittest

from mdblockhelpers import text_to_child, text_to_paragraph, text_to_heading, text_to_code,\
                            text_to_blockquote, text_to_unordered_list, text_to_ordered_list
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

class TestTextToHeading(unittest.TestCase):
    def test_none(self) -> None:
        self.assertRaises(ValueError, lambda:text_to_paragraph(None)) # pyright: ignore[reportArgumentType]
    
    def test_blank(self) -> None:
        self.assertRaises(ValueError, lambda:text_to_heading("blorb!")) # pyright: ignore[reportArgumentType]

    def test_h1(self) -> None:
        input = "# This is a heading 1"
        expected_children = [LeafNode(None, "This is a heading 1")]
        expected_node = ParentNode("h1", expected_children) # pyright: ignore[reportArgumentType]
        result = text_to_heading(input)
        self.assertEqual(expected_node, result)

    def test_h5(self) -> None:
        input = "##### This is a heading 5"
        expected_children = [LeafNode(None, "This is a heading 5")]
        expected_node = ParentNode("h5", expected_children) # pyright: ignore[reportArgumentType]
        result = text_to_heading(input)
        self.assertEqual(expected_node, result)

    def test_overflow(self) -> None:
        input = "######## Overflow"
        expected_children = [LeafNode(None, "Overflow")]
        expected_node = ParentNode("h6", expected_children) # pyright: ignore[reportArgumentType]
        result = text_to_heading(input)
        self.assertEqual(result, expected_node)

class TestTextToCode(unittest.TestCase):
    def test_none(self) -> None:
        self.assertRaises(ValueError, lambda:text_to_code(None)) # pyright: ignore[reportArgumentType]

    def test_empty(self) -> None:
        input = "```\n\n```"
        expected_child = LeafNode(None, "")
        expected = ParentNode("code", [expected_child])
        result = text_to_code(input)
        self.assertEqual(result, expected)
    
    def test_basic_case(self) -> None:
        input = """```
This is preformatted code
in two lines!
```"""
        expected_inner = LeafNode(None, "This is preformatted code\nin two lines!\n")
        expected = ParentNode("code", [expected_inner])
        result = text_to_code(input)        
        self.assertEqual(result, expected)

class TestTextToBlockquote(unittest.TestCase):
    def test_none(self) -> None:
        self.assertRaises(ValueError, lambda:text_to_blockquote(None)) # pyright: ignore[reportArgumentType]
        
    def test_empty(self) -> None:        
        input = "> "        
        expected = ParentNode("blockquote", [])
        result = text_to_blockquote(input)        
        self.assertEqual(result, expected)

    def test_basic_case(self) -> None:
        input = """> Line One
> Line Two
> Line Three"""
        expected_child = LeafNode(None, "Line One\nLine Two\nLine Three")
        expected = ParentNode("blockquote", [expected_child])
        result = text_to_blockquote(input)        
        self.assertEqual(result, expected)

class TestTextToUnorderedList(unittest.TestCase):
    def test_none(self) -> None:
        self.assertRaises(ValueError, lambda:text_to_unordered_list(None)) # pyright: ignore[reportArgumentType]

    def test_empty(self) -> None:
        input = "- "        
        expected_item = ParentNode("li", [])
        expected = ParentNode("ul", [expected_item])
        result = text_to_unordered_list(input)        
        self.assertEqual(result, expected)

    def test_basic_case(self) -> None:
        input = """- Item One
- Item **Two**
- Item Three"""
        inner_one = LeafNode(None, "Item One")
        inner_two_1 = LeafNode(None, "Item ")
        inner_two_2 = LeafNode("b", "Two")
        inner_two = [inner_two_1, inner_two_2]        
        inner_three = LeafNode(None, "Item Three")
        one = ParentNode("li", [inner_one])
        two = ParentNode("li", inner_two) # pyright: ignore[reportArgumentType]
        three = ParentNode("li", [inner_three])
        children = [one, two, three]
        expected = ParentNode("ul", children) # pyright: ignore[reportArgumentType]
        result = text_to_unordered_list(input)
        self.assertEqual(result, expected)


class TestTextToOrderedList(unittest.TestCase):
    def test_none(self) -> None:
        self.assertRaises(ValueError, lambda:text_to_ordered_list(None))  # pyright: ignore[reportArgumentType]
    
    def test_empty(self) -> None:
        input = "1. "
        expected_item = ParentNode("li", [])
        expected = ParentNode("ol", [expected_item])
        result = text_to_ordered_list(input)
        self.assertEqual(result, expected)

    def test_basic_case(self) -> None:
        input = """1. Item
2. 2. Item
3. Item 3."""
        one = LeafNode(None, "Item")
        two = LeafNode(None, "2. Item")
        three = LeafNode(None, "Item 3.")
        children = [
            ParentNode("li", [one]),
            ParentNode("li", [two]),
            ParentNode("li", [three]),
        ]
        expected = ParentNode("ol", children) # pyright: ignore[reportArgumentType]
        result = text_to_ordered_list(input)
        self.assertEqual(result, expected)