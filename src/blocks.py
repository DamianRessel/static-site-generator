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
