from parentnode import ParentNode
from blocktype import BlockType, block_to_block_type
from mdblockhelpers import markdown_to_blocks, text_to_paragraph, text_to_heading

def markdown_to_html_node(markdown:str) -> ParentNode:
    if (markdown is None) or (markdown == ""):
        raise ValueError("No markdown to parse at markdown_to_html_node!")
    
    childNodes = []
    # split the markdown into blocks and iterate over these    
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        block_type = block_to_block_type(block)        
        match block_type:
            case BlockType.PARAGRAPH:
                childNodes.append(text_to_paragraph(block))
                break
            case BlockType.HEADING:                
                childNodes.append(text_to_heading(block))
                break
            case BlockType.CODE:
                break
            case BlockType.QUOTE:
                break
            case BlockType.UNORDERED_LIST:
                break
            case BlockType.ORDERED_LIST:
                break
            case _:
                # This should never! execute
                raise ValueError("Could not find a suitable html block tpye for:\n"+block)            

    # collect all children
    return ParentNode("div", childNodes)