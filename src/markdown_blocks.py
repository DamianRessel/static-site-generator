from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block):
    if "# " in block and 0 < block.count("#") <= 6:
        return BlockType.HEADING
    if "```\n" in block and block.count("```") == 2:
        return BlockType.CODE
    if ">" in block:
        return BlockType.QUOTE
    if "- " in block:
        return BlockType.UNORDERED_LIST
    if "1. " in block:
        line_count = block.count("\n") + 1
        check = True

        for i in range(1, line_count + 1):
            if f"{i}. " not in block:
                check = False
                break
        if check:
            return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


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
