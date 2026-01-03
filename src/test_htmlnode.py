import unittest

from htmlnode import HTMLNode

class testHtmlNode(unittest.TestCase):

    def test_to_html(self) -> None:
        props = {
            "href": "https://www.google.com",
            "target": "_blank",
            }
        node = HTMLNode(None, None, None, props)
        expected = ' href="https://www.google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), expected)

    def test_to_html_none(self) -> None:
        node = HTMLNode(None, None, None, None)
        expected = ''
        self.assertEqual(node.props_to_html(), expected)

    def test_to_html_empty(self) -> None:
        node = HTMLNode(None, None, None, {})
        expected = ''
        self.assertEqual(node.props_to_html(), expected)