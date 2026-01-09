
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



    
