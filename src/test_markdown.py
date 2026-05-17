import unittest
from markdown import (
    markdown_to_blocks,
    markdown_to_html_node,
)


class TestMarkdownBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

        md = """
This is **bolded** paragraph



This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_header(self):
        md = """
# Header 1

## Header 2
### Header 3
This is some _text_ that is under **header 3**

#### Header 4
"""

        node = markdown_to_html_node(md)
        html = node.to_html()

        # self.assertEqual(
        #     html,
        #     "<div><h1>Header 1</h1><h2>Header 2</h2><h3>Header 3</h3><p>This is some <i>text</i> that is under <b>header 3</b></p><h4>Header 4</h4></div>",
        # )

    def test_quotes(self):
        md = """
> This is a quote.
> With some _italic_ and **bold** text.
> Let's not forget some `code`.
"""

        node = markdown_to_html_node(md)
        html = node.to_html()

        # self.assertEqual(
        #     html,
        #     "<div><blockquote>This is a quote.</blockquote><blockquote>With some <i>italic</i> and <b>bold</b> text.</blockquote><blockquote>Let's not forget some <code>code</code></blockquote><p>Some new lines for good mesure!</p>.blockquote></div>",
        # )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_unorderedList(self):
        md = """
- Item 1 **bold text**
- Item 2 `my code` <- _here_
- Item 3
"""

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><ul><li>Item 1 <b>bold text</b></li><li>Item 2 <code>my code</code> <- <i>here</i></li><li>Item 3</li></ul></div>",
        )

    def test_orderedList(self):
        md = """
1. **Item 1** some important stuff
2. _Item 2_ procrastination
3. Item 3 `some python code`
"""

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><ol><li><b>Item 1</b> some important stuff</li><li><i>Item 2</i> procrastination</li><li>Item 3 <code>some python code</code></li></ol></div>",
        )


#     def test_paragraphs(self):
#         md = """
# This is **bolded** paragraph
# text in a p
# tag here
#
# This is another paragraph with _italic_ text and `code` here
#
# """
#
#         node = markdown_to_html_node(md)
#         html = node.to_html()
#         self.assertEqual(
#             html,
#             "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
#         )


if __name__ == "__main__":
    unittest.main()
