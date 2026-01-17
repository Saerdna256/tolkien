from htmlnode import HTMLNode
from leafnode import LeafNode
from node_helpers import text_node_to_html_node
from parentnode import ParentNode
from texttotextnode import text_to_textnodes


# Takes a string of markup and splits it into several blocks at double newlines, discarding any superfluous newlines
def markdown_to_blocks(markdown: str) -> list[str]:
    if (markdown is None) or (markdown == ""):
        return []

    lines = markdown.split("\n\n")
    blocks = []
    for line in lines:
        line = line.strip()
        if line != "":            
            blocks.append(line)    
    return blocks


# should get the markup from inside block and give the html nodes for all the markup elements within
def text_to_child(text: str) -> list[HTMLNode]:
    if (text is None) or (text == ""):
        return []
    text_nodes = text_to_textnodes(text)
    child_nodes = []
    for node in text_nodes:
        child_nodes.append(text_node_to_html_node(node))
    return child_nodes


# takes a paragraph of markup and turns it into a html paragraph while also parsing the inner markup
def text_to_paragraph(text: str) -> ParentNode:
    if text is None:
        raise ValueError("No text object for text_to_paragraph!")
    # replace newlines with " "
    text = " ".join(text.splitlines())
    children = text_to_child(text)
    return ParentNode("p", children)  # pyright: ignore[reportArgumentType]


# takes a block of markup and turns it into a html heading depending on the number of # signs at the beginning
def text_to_heading(text: str) -> ParentNode:
    if text is None:
        raise ValueError("No text object for text_to_heading!")
    # determine heading level and remove the '#'-chaarcters
    level = 0
    while text[level] == "#":
        level += 1
    text = text[level + 1 :]
    if level > 6:
        level = 6
    children = text_to_child(text)
    if level < 1:
        raise ValueError("Not a valid heading!")

    return ParentNode(f"h{level}", children)  # pyright: ignore[reportArgumentType]


# takes a block of markup and turns it into a preformatted code segment, not parsing any inner markup!
def text_to_code(text: str) -> ParentNode:
    if text is None:
        raise ValueError("No text object for text_to_code")
    if len(text) > 8:
        text = text[4:-3]  # remove '```' and newlines at beginning and end
    else:
        text = ""  # empty code segment for some reason
    child = LeafNode(None, text)
    return ParentNode("code", [child])


# takes a block of markup and turns it into a html blockquote
def text_to_blockquote(text: str) -> ParentNode:
    if text is None:
        raise ValueError("No text object for text_to_blockqute")
    # remove "> " from the start of each line
    lines = text.split("\n")    
    clean_text = ""
    for line in lines:
        single_line = line[1:]+"\n"
        if(single_line[0] == ' '):
            single_line = single_line[1:]
        clean_text += single_line
    clean_text = clean_text.strip()    
    children = text_to_child(clean_text)    
    return ParentNode("blockquote", children)  # pyright: ignore[reportArgumentType]


# takes a block of markdown and turns it into a html unordered list
def text_to_unordered_list(text: str) -> ParentNode:
    if text is None:
        raise ValueError("No text object for text_to_unordered_list")
    # create list of li-tagged items
    list_items = []
    lines = text.split("\n")
    for line in lines:
        clean = line[2:] # remove "- "
        item = text_to_child(clean)
        list_items.append(ParentNode("li", item)) # pyright: ignore[reportArgumentType]
    # wrap the items
    return ParentNode("ul", list_items)


# takes a block of markdown and turns it into an ordered html list
def text_to_ordered_list(text:str) -> ParentNode:
    if text is None:
        raise ValueError("No text object for text_to_ordered_list")
    # create a list of li-tagged items
    list_items = []
    lines = text.split("\n")
    for line in lines:
        # Here we don't know how many characters are leading, could be 1. oder 5634.
        # Solution: Split at the first instance of ". " and throw away the first entry
        clean = line.split(". ", maxsplit=1)[1]
        # from here on we can continue as with the unordered list
        item = text_to_child(clean)
        list_items.append(ParentNode("li", item)) # pyright: ignore[reportArgumentType]
    return ParentNode("ol", list_items)


