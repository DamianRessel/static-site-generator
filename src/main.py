from textnode import TextNode, TextType
from htmlnode import HTMLNode


def main():
    node = TextNode("test", TextType.LINK, "somehing.com")
    # print(node)

    htmlList = [
        HTMLNode("h1", "Title here"),
        HTMLNode("p", "This is inside the paragraph"),
        HTMLNode(
            "a", "GitHub", None, {"href": "https://github.com", "target": "_blank"}
        ),
    ]

    htmlNode = HTMLNode("div", None, htmlList)
    print(htmlNode)
    if htmlNode.children:
        for child in htmlNode.children:
            print(child.props_to_html())


main()
