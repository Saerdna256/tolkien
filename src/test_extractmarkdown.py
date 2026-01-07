import unittest

from node_helpers import extract_markdown_images, extract_markdown_links

class TestExtractMarkdownImages(unittest.TestCase):

    # IMAGES ###########################################
    def test_single_image(self) -> None:
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_empty_string_image(self) -> None:
        matches = extract_markdown_images("")
        self.assertListEqual([], matches)

    def test_multiple_images(self) -> None:
        matches = extract_markdown_images(
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        self.assertListEqual([("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")], matches)
    
    def test_combined_images(self) -> None:
        matches = extract_markdown_images(
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"+
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")], matches)

class TestExtractMarkdownLinks(unittest.TestCase):
    # LINKS ###########################################
    def test_single_link(self) -> None:
        matches = extract_markdown_links(
            "This is text with an link to [google.com](https://www.google.com)"
        )
        self.assertListEqual([("google.com", "https://www.google.com")], matches)

    def test_onlylink(self) -> None:
        matches = extract_markdown_links("[shithole](https://google.com/shithole)")
        self.assertEqual([("shithole", "https://google.com/shithole")], matches)

    def test_empty_string_links(self) -> None:
        matches = extract_markdown_links("")
        self.assertListEqual([], matches)
    
    def test_multiple_links(self) -> None:
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

    def test_combined_links(self) -> None:
        matches = extract_markdown_links(
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"+
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

