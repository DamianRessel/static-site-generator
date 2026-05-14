import re
from typing import Text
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


def split_nodes_image(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if not node.text:
            continue

        images = extract_markdown_images(node.text)
        original_text = node.text
        cut_text = ""

        if not images:
            new_nodes.append(node)
            continue

        for i in range(len(images)):
            image_alt = images[i][0]
            image_url = images[i][1]

            if not cut_text:
                split_text = original_text.split(f"![{image_alt}]({image_url})", 1)
            else:
                split_text = cut_text.split(f"![{image_alt}]({image_url})", 1)

            cut_text = split_text[1]

            new_nodes.append(TextNode(split_text[0], TextType.TEXT))
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_url))

        if cut_text:
            new_nodes.append(TextNode(cut_text, TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if not node.text:
            continue

        links = extract_markdown_links(node.text)
        original_text = node.text
        cut_text = ""

        if not links:
            new_nodes.append(node)
            continue
        for i in range(len(links)):
            link_alt = links[i][0]
            link_url = links[i][1]

            if not cut_text:
                split_text = original_text.split(f"[{link_alt}]({link_url})", 1)
            else:
                split_text = cut_text.split(f"[{link_alt}]({link_url})", 1)

            cut_text = split_text[1]

            new_nodes.append(TextNode(split_text[0], TextType.TEXT))
            new_nodes.append(TextNode(link_alt, TextType.LINK, link_url))

        if cut_text:
            new_nodes.append(TextNode(cut_text, TextType.TEXT))

    return new_nodes


def text_to_textnodes(text):
    node = TextNode(text, TextType.TEXT)
    new_nodes = split_nodes_image([node])
    new_nodes = split_nodes_link(new_nodes)
    new_nodes = split_nodes_delimiter(new_nodes, "`", TextType.CODE)
    new_nodes = split_nodes_delimiter(new_nodes, "_", TextType.ITALIC)
    new_nodes = split_nodes_delimiter(new_nodes, "**", TextType.BOLD)

    return new_nodes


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


def extract_markdown_images(text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def extract_markdown_links(text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
