import unittest

from textnode import TextNode, TextType
from node_helpers import text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self) -> None:
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    
    def test_nonequal(self) -> None:
        node = TextNode("Text1", TextType.TEXT)
        node2 = TextNode("Text2", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_diff_types(self) -> None:
        node = TextNode("Text", TextType.ITALIC)
        node2 = TextNode("Text", TextType.CODE)
        self.assertNotEqual(node, node2)
    
    def test_url_eq(self) -> None:
        node = TextNode("Text", TextType.LINK, "www.test.de")
        node2 = TextNode("Text", TextType.LINK, "www.test.de")
        self.assertEqual(node, node2)

    # Text Node to HTML Node from here on
    def test_invalid(self) -> None:
        node = TextNode("This should be invalid", "Blorb") # pyright: ignore[reportArgumentType]
        self.assertRaises(ValueError, lambda:text_node_to_html_node(node))

    def test_text(self) -> None:
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self) -> None:
        node = TextNode("This text is bold", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This text is bold")
    
    def test_italics(self) -> None:
        node = TextNode("This text is in italics", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This text is in italics")

    def test_code(self) -> None:
        node = TextNode("This is a code block", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code block")

    def test_image(self) -> None:
        node = TextNode("Alternate text", TextType.IMAGE, "img/test.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertNotEqual(html_node.props, None)
        self.assertEqual(html_node.props["alt"], "Alternate text") # pyright: ignore[reportOptionalSubscript]
        self.assertEqual(html_node.props["src"], "img/test.png") # pyright: ignore[reportOptionalSubscript]

    def test_link(self) -> None:
        node = TextNode("Google", TextType.LINK, "https://www.google.de")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Google")
        self.assertNotEqual(html_node.props, None)
        self.assertEqual(html_node.props["href"], "https://www.google.de") # pyright: ignore[reportOptionalSubscript]

if __name__ == "__main__":
    unittest.main()