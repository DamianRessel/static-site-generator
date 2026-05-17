from re import split
from htmlnode import HTMLNode, LeafNode, ParentNode
from splitnodes import text_to_textnodes
from blocks import BlockType, block_to_block_type
from textnode import TextNode, TextType, text_node_to_html_node


def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    delete_blocks = []

    for i in range(len(blocks)):
        if not blocks[i]:
            delete_blocks.append(i)

        blocks[i] = blocks[i].strip()
        blocks[i] = blocks[i].strip("\n")

    for index in delete_blocks:
        del blocks[index]

    return blocks


def markdown_to_html_node(markdown):
    html_nodes = []
    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        block_type = block_to_block_type(block)
        node = HTMLNode()
        tag = ""
        split_block = []

        match block_type:
            case BlockType.HEADING:
                # needs rework
                split_block = block.split("\n", maxsplit=1)
                header = split_block[0]

                tag = f"h{header.count('#')}"
                value = header.replace("#", "").lstrip()

                node = LeafNode(tag, value)

            case BlockType.CODE:
                block = block.strip("```").lstrip("\n")
                text_node = TextNode(block, TextType.CODE)
                html_node = text_node_to_html_node(text_node)
                node = ParentNode("pre", [html_node])

            case BlockType.QUOTE:
                # needs rework
                tag = "blockquote"
                block = block.lstrip(">")
                children = text_to_children(block)
                node = ParentNode(tag, children)

            case BlockType.UNORDERED_LIST:
                children = list_to_children(block)
                node = ParentNode("ul", children)

            case BlockType.ORDERED_LIST:
                children = list_to_children(block)
                node = ParentNode("ol", children)

            case BlockType.PARAGRAPH:
                block = block.replace("\n", " ")
                children = text_to_children(block)
                node = ParentNode("p", children)

        html_nodes.append(node)

        if len(split_block) > 1:
            html_nodes.append(markdown_to_html_node(split_block[1]))

    return ParentNode("div", html_nodes)


# To do: adjust maybe
def list_to_children(text):
    items = text.split("\n")
    list_children = []

    for item in items:
        split_index = text.find(" ") + 1
        value = item[split_index:]

        children = text_to_children(value)
        list_children.append(ParentNode("li", children))

    return list_children


def text_to_children(text):
    children = []
    text_nodes = text_to_textnodes(text)

    for node in text_nodes:
        children.append(text_node_to_html_node(node))

    return children
