class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def __repr__(self):
        return f"tag:{self.tag}, value:{self.value}, children:{self.children}, props:{self.props}"

    def to_html(self):
        raise NotImplementedError("Implement this!")

    def props_to_html(self):
        if not self.props:
            return ""

        string = ""

        for key, value in self.props.items():
            string += f' {key}="{value}"'

        return string


class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def __repr__(self):
        return f"tag:{self.tag}, value:{self.value}, props:{self.props}"

    def to_html(self):
        if not self.value:
            raise ValueError("Empty value!")

        if not self.tag:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if not self.tag:
            raise ValueError("No Tag provided!")

        if not self.children:
            raise ValueError("No children!")

        full_html = f"<{self.tag}{self.props_to_html()}>"

        for child in self.children:
            full_html += child.to_html()

        return full_html + f"</{self.tag}>"
