from textnode import TextNode, TextType
from node_helpers import split_nodes_delimiter, split_nodes_image, split_nodes_link

# Read a string and turn it into TextNodes
def text_to_textnodes(text) -> list[TextNode]:
    nodes = []
    if (text is None) or (text == ""):
        return nodes
    
    # Beginning with everything as one one
    nodes.append(TextNode(text, TextType.TEXT))
    # Code sections first as they could contain other
    # markup which in turn should NOT be processed but rather
    # displayed
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    # inside image and link section there MAY be other characters 
    # with could potentially screw up markup detection, so slit these out next
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    # Italics and bold last
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)

    return nodes
