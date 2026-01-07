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
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

# Extracts hyperlinks from raw markdown as tuples (anchor,url)
def extract_markdown_links(text:str) -> list[tuple]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

# Takes a list of nodes and splits them into image-nodes and new text nodes for eveything other
def split_nodes_image(old_nodes:list[TextNode]) -> list[TextNode]:    
    if (old_nodes is None) or (old_nodes == []):
        return []
    new_nodes:list[TextNode] = []
    for node in old_nodes:        
        images = extract_markdown_images(node.text)                
        if images == []:
            # There are no images to extract, so just copy this node to the new list untouched
            new_nodes.append(node)
            continue
        working = node.text
        for image in images:
            # construct splitter            
            splitter = f"![{image[0]}]({image[1]})"            
            split_strings = working.split(splitter, maxsplit=1) # contains maximum of 2 strings: One before, one after the current image            
            if split_strings[0] != "":
                new_nodes.append(TextNode(split_strings[0], TextType.TEXT)) # potential Text before the image
                                                                            # if there was none, the list starts with an empty string
            # construct the image node
            new_nodes.append(TextNode(image[0], TextType.IMAGE, image[1]))
            # continue working with the rest of the string
            working = split_strings[1]
        # after all images are processed and if there is still a string left, include the rest as a new TextNode
        if working != "":
            new_nodes.append(TextNode(working, TextType.TEXT))                           

    return new_nodes

# Takes a list of nodes and splits them into link-nodes and new text nodes for eveything other
def split_nodes_link(old_nodes:list[TextNode]) -> list[TextNode]:    
    if (old_nodes is None) or (old_nodes == []):
        return []
    new_nodes:list[TextNode] = []
    for node in old_nodes:        
        links = extract_markdown_links(node.text)                
        if links == []:
            # There are no images to extract, so just copy this node to the new list untouched
            new_nodes.append(node)
            continue
        working = node.text
        for link in links:
            # construct splitter            
            splitter = f"[{link[0]}]({link[1]})"            
            split_strings = working.split(splitter, maxsplit=1) # contains maximum of 2 strings: One before, one after the current link            
            if split_strings[0] != "":
                new_nodes.append(TextNode(split_strings[0], TextType.TEXT)) # potential Text before the link
                                                                            # if there was none, the list starts with an empty string
            # construct the link node
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            # continue working with the rest of the string
            working = split_strings[1]
        # after all links are processed and if there is still a string left, include the rest as a new TextNode
        if working != "":
            new_nodes.append(TextNode(working, TextType.TEXT))                           

    return new_nodes