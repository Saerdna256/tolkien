from enum import Enum
import re

class BlockType(Enum):
    PARAGRAPH = 'paragraph'
    HEADING = 'heading'
    CODE = 'code'
    QUOTE = 'quote'
    UNORDERED_LIST = 'unordered_list'
    ORDERED_LIST = 'ordered_list'

def block_to_block_type(block_text:str) -> BlockType:
    if (block_text is None):
        raise ValueError("Got Empty while trying to turn a block into a block type!")

    if (block_text == ""):
        return BlockType.PARAGRAPH
    
    # Headings
    if re.findall("^#{1,6} ", block_text) != []:
        return BlockType.HEADING
    
    # multiline code block
    if (re.findall("^`{3}[\n]", block_text)) and (re.findall("`{3}$", block_text)):
        return BlockType.CODE
    
    # all of the following conditions check every line, so might as well split here
    lines = block_text.split("\n")

    # quote block
    quote_block = True
    for line in lines:
        if not line.startswith("> "):
            quote_block = False
            break
    if quote_block:
        return BlockType.QUOTE
    
    # unordered list
    unordered_list = True
    for line in lines:
        if not line.startswith("- "):
            unordered_list = False
            break
    if unordered_list:
        return BlockType.UNORDERED_LIST
    
    # ordered list, the most complex case
    expected_line_number = 1
    ordered_list = True
    for line in lines:        
        if not line.startswith(f"{expected_line_number}. "):
            ordered_list = False
            break
        else:
            expected_line_number += 1
    if ordered_list:
        return BlockType.ORDERED_LIST

    # if it's nothing else tread it as a paragraph
    return BlockType.PARAGRAPH
