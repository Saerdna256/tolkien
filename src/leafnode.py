from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    # LeafNodes cannot habe children, thus the ommision of the children paramter
    def __init__(self, 
                 tag: str | None, 
                 value: str,                 
                 props: dict[str, str] | None = None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("LeafNodes need a valid value")
        if (self.tag is None) or (self.tag == ''):
            return self.value
        
        if self.tag == "img":
            leaf_string = f"<img {self.props_to_html()} />"
        else:
            leaf_string = f"<{self.tag}{self.props_to_html()}>"        
            leaf_string += self.value
            leaf_string += f"</{self.tag}>"

        return leaf_string
    
    def __eq__(self, value: object) -> bool:
        if not isinstance(value, LeafNode):
            return False
        return (self.tag == value.tag) and (self.value == value.value) and (self.props == value.props)
        
    