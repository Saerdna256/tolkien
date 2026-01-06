import re
from textnode import TextType, TextNode
from leafnode import LeafNode


# Turns a text node into a html (leaf) node
def text_node_to_html_node(text_node : TextNode) -> LeafNode:
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(None, text_node.text)
        
        case TextType.BOLD:
            return LeafNode('b', text_node.text)
        
        case TextType.ITALIC:
            return LeafNode('i', text_node.text)
        
        case TextType.CODE:
            return LeafNode('code', text_node.text)
        
        case TextType.IMAGE:
            return LeafNode('img', '', {"src":text_node.url, "alt":text_node.text}) # pyright: ignore[reportArgumentType]
        
        case TextType.LINK:
            return LeafNode('a', text_node.text, {"href":text_node.url}) # pyright: ignore[reportArgumentType]
        
        case _:
            raise ValueError("TextNode of unknown type encountered")
        
# Splits a list of TextNodes, caving out text between the given limiter as TextNodes with the new type
# Note that this is only supposed to handel bold, italic and code as images and links will be handled seperatly
def split_nodes_delimiter(old_nodes:list[TextNode], delimiter:str, text_type:TextType) -> list[TextNode]:
    if (old_nodes is None) or (len(old_nodes) < 1):
        raise ValueError("slit_nodes_delimiter called with empty node list")
    if (delimiter is None) or (delimiter == ''):
        raise ValueError("split_nodes_delimiter called without a specified delimiter")
    
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            # already processed!
            new_nodes.append(node)
            continue
        # we have a text node, let's split it by the separator
        separated = node.text.split(delimiter)  # should be a list of strings
        # They should be formatted as [not-between], [between], [not-between], [between]...
        # Thus only a odd number of entries constitutes legal markup for our purpuses
        if (len(separated) % 2 == 0):
            raise ValueError("Invalid Markup")
        
        odd : bool = True #odd entries are not between markup
        inner_nodes = []
        for phrase in separated:
            if odd and (phrase != ""): #remember, no markup! Also, empty strings are a sign of delimiters at the beginning / end
                inner_nodes.append(TextNode(phrase, TextType.TEXT))
            if (not odd ) and (phrase != ""):
                inner_nodes.append(TextNode(phrase, text_type))
            # switch case
            odd = not odd
        new_nodes.extend(inner_nodes)

    # all nodes processed
    return new_nodes

# Extracts image links from raw markdown as tuples (alt_text,url)
def extract_markdown_images(text:str) -> list[tuple]:
    return re.findall(r"!\[(.+?)\]\((.+?)\)", text)

# Extracts hyperlinks from raw markdown as tuples (anchor,url)
def extract_markdown_links(text:str) -> list[tuple]:
    return re.findall(r"[^!]\[(.+?)\]\((.+?)\)", text)

