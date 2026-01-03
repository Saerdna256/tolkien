import unittest

from textnode import TextNode, TextType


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


if __name__ == "__main__":
    unittest.main()