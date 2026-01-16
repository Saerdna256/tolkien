from parentnode import ParentNode
from blocktype import BlockType, block_to_block_type
from mdblockhelpers import markdown_to_blocks, text_to_paragraph, text_to_heading, text_to_code,\
                            text_to_blockquote, text_to_unordered_list, text_to_ordered_list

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
                code_tag = text_to_code(block)
                childNodes.append(ParentNode("pre", [code_tag]))
                break
            case BlockType.QUOTE:
                childNodes.append(text_to_blockquote(block))
                break
            case BlockType.UNORDERED_LIST:
                childNodes.append(text_to_unordered_list(block))
                break
            case BlockType.ORDERED_LIST:
                childNodes.append(text_to_ordered_list(block))
                break                        

    # collect all children
    return ParentNode("div", childNodes)