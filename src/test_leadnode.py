import unittest

from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):

    def test_no_tag(self) -> None:
        node = LeafNode(None, "Teststring")
        self.assertEqual("Teststring", node.to_html())
    
    def test_tag_p(self) -> None:
        node = LeafNode("p", "Hello World!")
        self.assertEqual("<p>Hello World!</p>", node.to_html())

    def test_tag_html(self) -> None:
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual('<a href="https://www.google.com">Click me!</a>', node.to_html())