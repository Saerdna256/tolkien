from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self,
                 tag: str,                 
                 children: list[object],
                 props: dict[str, str] | None = None) -> None:
        super().__init__(tag, None, children, props)
    
    def to_html(self) -> str:
        if (self.tag is None) or (self.tag == ''):
            raise ValueError("ParentNodes need to have a tag associated with them")
        if (self.children is None) or (len(self.children) < 1):
            raise ValueError("ParentNodes need to have at least one child node")
        
        return_string = f"<{self.tag}{self.props_to_html()}>"
        for child  in self.children:
            assert(isinstance(child, HTMLNode))
            return_string += child.to_html()
        return_string += f"</{self.tag}>"

        return return_string
        
        