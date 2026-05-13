import re
from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []

    for node in old_nodes:
        match node.text_type:
            case TextType.TEXT:
                if node.text.count(delimiter) % 2 != 0:
                    raise SyntaxError("Invalid Markdown syntax!")

                split_node = node.text.split(delimiter)

                for i in range(len(split_node)):
                    if split_node[i] != "":
                        if i % 2 != 0:
                            new_nodes.append(TextNode(split_node[i], text_type))
                            continue

                        new_nodes.append(TextNode(split_node[i], node.text_type))
            case _:
                new_nodes.append(node)

    return new_nodes


def extract_markdown_images(text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def extract_markdown_links(text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
