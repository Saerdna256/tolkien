from htmlnode import HTMLNode
from textnode import TextNode
from texttotextnode import text_to_textnodes
from node_helpers import text_node_to_html_node

# Takes a string of markup and splits it into several blocks at double newlines, discarding any superfluous newlines
def markdown_to_blocks(markdown:str) -> list[str]:
    if (markdown is None) or (markdown == ""):
        return []
    
    lines = markdown.split("\n\n")
    blocks = []
    for line in lines:
        line = line.strip()
        if(line != ""):
            blocks.append(line)
    return blocks

# should get the markup from inside block and give the html nodes for all the markup elements within
def text_to_child(text:str) -> list[HTMLNode]:
    if(text is None) or (text == ""):
        return []
    text_nodes = text_to_textnodes(text)
    child_nodes = []
    for node  in text_nodes:
        child_nodes.append(text_node_to_html_node(node))
    return child_nodes
    

# TODO: blockquote, unordered list, ordered list, code, headings1-6, paragrapgh



    
