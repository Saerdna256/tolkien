import unittest

from node_helpers import split_nodes_image, split_nodes_link
from textnode import TextNode, TextType

## IMAGES ##
class TestSplitNodeImages(unittest.TestCase):

    def test_empty_input(self) -> None:
        value = split_nodes_image([])
        self.assertEqual([], value)
    
    def test_singlenode_twoimages(self) -> None:
        value = split_nodes_image([TextNode("This is text with an image ![of an elk](/img/elk.png) and ![of a goose](https://img.shutterstock.com/gggg)",TextType.TEXT),])
        expected = [
            TextNode("This is text with an image ", TextType.TEXT),
            TextNode("of an elk", TextType.IMAGE, "/img/elk.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("of a goose", TextType.IMAGE, "https://img.shutterstock.com/gggg"),
        ]
        self.assertListEqual(expected, value)

    def test_singlenode_twoimagesandtext(self) -> None:
        value = split_nodes_image([TextNode("This is text with an image ![of an elk](/img/elk.png) and ![of a goose](https://img.shutterstock.com/gggg) with trailing text",TextType.TEXT),])
        expected = [
            TextNode("This is text with an image ", TextType.TEXT),
            TextNode("of an elk", TextType.IMAGE, "/img/elk.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("of a goose", TextType.IMAGE, "https://img.shutterstock.com/gggg"),
            TextNode(" with trailing text", TextType.TEXT)
        ]
        self.assertListEqual(expected, value)

    def test_onlyimage(self) -> None:
        value = split_nodes_image([TextNode("![of a goose](https://img.shutterstock.com/gggg)",TextType.TEXT),])
        expected = [TextNode("of a goose", TextType.IMAGE, "https://img.shutterstock.com/gggg"),]
        self.assertListEqual(expected, value)

    def test_multinodes_with_mixed_input(self) -> None:
        value = split_nodes_image([
            TextNode("This is text with an link [of an elk](/img/elk.png) and an image ![of a goose](https://img.shutterstock.com/gggg) with trailing text",TextType.TEXT),
            TextNode("This is text with an image ![of an elk](/img/elk.png) and an link to a [of a goose](https://img.shutterstock.com/gggg) with trailing text",TextType.TEXT),
            ])
        expected = [
            TextNode("This is text with an link [of an elk](/img/elk.png) and an image ", TextType.TEXT),
            TextNode("of a goose", TextType.IMAGE, "https://img.shutterstock.com/gggg"),
            TextNode(" with trailing text", TextType.TEXT),
            TextNode("This is text with an image ", TextType.TEXT),
            TextNode("of an elk", TextType.IMAGE, "/img/elk.png"),
            TextNode(" and an link to a [of a goose](https://img.shutterstock.com/gggg) with trailing text", TextType.TEXT),
        ]

    def test_onlyimage(self) -> None:
        value = split_nodes_image([TextNode("![of a goose](https://img.shutterstock.com/gggg)",TextType.TEXT),])
        expected = [TextNode("of a goose", TextType.IMAGE, "https://img.shutterstock.com/gggg"),]
        self.assertListEqual(expected, value)
      
      
## LINKS ##
class TestSplitNodeLinks(unittest.TestCase):
    def test_empty_input(self) -> None:
        value = split_nodes_link([])
        self.assertEqual([], value)
    
    def test_singlenode_twolinks(self) -> None:
        value = split_nodes_link([TextNode("This is text with an link [of an elk](/img/elk.png) and [of a goose](https://img.shutterstock.com/gggg)",TextType.TEXT),])
        expected = [
            TextNode("This is text with an link ", TextType.TEXT),
            TextNode("of an elk", TextType.LINK, "/img/elk.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("of a goose", TextType.LINK, "https://img.shutterstock.com/gggg"),
        ]
        self.assertListEqual(expected, value)

    def test_singlenode_twolinksandtext(self) -> None:
        value = split_nodes_link([TextNode("This is text with an link [of an elk](/img/elk.png) and [of a goose](https://img.shutterstock.com/gggg) with trailing text",TextType.TEXT),])
        expected = [
            TextNode("This is text with an link ", TextType.TEXT),
            TextNode("of an elk", TextType.LINK, "/img/elk.png"),
            TextNode(" and ", TextType.TEXT),
            TextNode("of a goose", TextType.LINK, "https://img.shutterstock.com/gggg"),
            TextNode(" with trailing text", TextType.TEXT)
        ]
        self.assertListEqual(expected, value)

    def test_onlylink(self) -> None:
        value = split_nodes_link([TextNode("[of a goose](https://img.shutterstock.com/gggg)",TextType.TEXT),])
        expected = [TextNode("of a goose", TextType.LINK, "https://img.shutterstock.com/gggg"),]
        self.assertListEqual(expected, value)

    def test_multinodes_with_mixed_input(self) -> None:
        value = split_nodes_link([
            TextNode("This is text with an link ![of an elk](/img/elk.png) and an image [of a goose](https://img.shutterstock.com/gggg) with trailing text",TextType.TEXT),
            TextNode("This is text with an image [of an elk](/img/elk.png) and an link to a ![of a goose](https://img.shutterstock.com/gggg) with trailing text",TextType.TEXT),
            ])
        expected = [
            TextNode("This is text with an link ![of an elk](/img/elk.png) and an image ", TextType.TEXT),
            TextNode("of a goose", TextType.LINK, "https://img.shutterstock.com/gggg"),
            TextNode(" with trailing text", TextType.TEXT),
            TextNode("This is text with an image ", TextType.TEXT),
            TextNode("of an elk", TextType.LINK, "/img/elk.png"),
            TextNode(" and an link to a ![of a goose](https://img.shutterstock.com/gggg) with trailing text", TextType.TEXT),
        ]

