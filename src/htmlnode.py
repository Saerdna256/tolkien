class HTMLNode:
    def __init__(self,
                 tag : str | None = None, 
                 value : str | None = None,
                 children : list[object] | None = None,
                 props : dict[str, str] | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        # This only gets implemented in the child classes
        raise NotImplementedError("HTMLNode's to_html() should not be directly called")

    def props_to_html(self) -> str:
        result = ""
        if (self.props == None) or (len(self.props) == 0):
            return result

        for k, v in self.props.items():
            result += f" {k}=\"{v}\""            
        return result
    
    def __repr__(self) -> str:
        return f"HTMLNode(Tag: {self.tag}, Value: {self.value}, Children: {self.children}, Props: {self.props})"