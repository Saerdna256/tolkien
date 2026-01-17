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
    
    def test_heading2(self) -> None:
        input = "## This is a heading2"
        expected_children = [LeafNode(None, "This is a heading2")]
        expected_parent = ParentNode("h2", expected_children) # pyright: ignore[reportArgumentType]
        expected = ParentNode("div", [expected_parent])
        result = markdown_to_html_node(input)
        self.assertEqual(result, expected)

    def test_code(self) -> None:
        input = """```
These are two lines
of **preformatted** code
```"""
        
        expected_inner_child = LeafNode(None, "These are two lines\nof **preformatted** code\n")
        expected_outer_child = ParentNode("code", [expected_inner_child])        
        expected_parent = ParentNode("pre", [expected_outer_child])
        expected = ParentNode("div", [expected_parent])
        result = markdown_to_html_node(input)
        self.assertEqual(expected, result)

    def test_blockquote(self) -> None:
        input = """> Line One
> Line Two
> Line Three"""
        expected_quote = LeafNode(None, "Line One\nLine Two\nLine Three")
        expected_node = ParentNode("blockquote", [expected_quote])
        expected = ParentNode("div", [expected_node])
        result = markdown_to_html_node(input)
        self.assertEqual(result, expected)

    def test_blockquote_single_line(self) -> None:
        input = "> Quote"
        expected_quote = LeafNode(None, "Quote")
        expected_node = ParentNode("blockquote", [expected_quote])
        expected = ParentNode("div", [expected_node])
        result = markdown_to_html_node(input)        
        self.assertEqual(result, expected)

    def test_unordered_list(self) -> None:
        input = """- One
- Two"""
        one = LeafNode(None, "One")
        two = LeafNode(None, "Two")
        children = [
            ParentNode("li", [one]),
            ParentNode("li", [two]),
        ]
        list_node = ParentNode("ul", children) # pyright: ignore[reportArgumentType]
        expected = ParentNode("div", [list_node])
        result = markdown_to_html_node(input)
        self.assertEqual(result, expected)
    
    def test_ordered_list(self) -> None:
        input = """1. One
2.  Two"""
        one = LeafNode(None, "One")
        two = LeafNode(None, " Two")
        children = [
            ParentNode("li", [one]),
            ParentNode("li", [two]),
        ]
        list_node = ParentNode("ol", children) # pyright: ignore[reportArgumentType]
        expected = ParentNode("div", [list_node])
        result = markdown_to_html_node(input)
        self.assertEqual(expected, result)

# Tests given by the tutor:
    def test_paragraphs(self) -> None:
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self) -> None:
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()        
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

if(__name__) == "__main__":

    test = TestMarkdownToHtmlNode()
    test.test_blockquote_single_line()