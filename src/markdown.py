from htmlnode import HTMLNode, ParentNode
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
        parents = []

        match block_type:
            case BlockType.HEADING:
                parents = text_to_parents(block)

            case BlockType.CODE:
                block = block.strip("```").lstrip("\n")
                text_node = TextNode(block, TextType.CODE)
                html_node = text_node_to_html_node(text_node)
                node = ParentNode("pre", [html_node])

            case BlockType.QUOTE:
                parents = text_to_parents(block)

            case BlockType.UNORDERED_LIST:
                children = text_to_parents(block)
                node = ParentNode("ul", children)

            case BlockType.ORDERED_LIST:
                children = text_to_parents(block)
                node = ParentNode("ol", children)

            case BlockType.PARAGRAPH:
                block = block.replace("\n", " ")
                children = text_to_children(block)
                node = ParentNode("p", children)

        if parents:
            html_nodes.extend(parents)
        else:
            html_nodes.append(node)

    return ParentNode("div", html_nodes)


def text_to_parents(text):
    items = text.split("\n")
    parents = []

    for item in items:
        split_index = text.find(" ") + 1
        prefix = item[:split_index]
        value = item[split_index:]
        tag = "li"

        if "#" in prefix:
            tag = f"h{prefix.count('#')}"
        if ">" in prefix:
            tag = "blockquote"

        children = text_to_children(value)
        parents.append(ParentNode(tag, children))

    return parents


def text_to_children(text):
    children = []
    text_nodes = text_to_textnodes(text)

    for node in text_nodes:
        children.append(text_node_to_html_node(node))

    return children
