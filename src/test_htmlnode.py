import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, TextType


class TestHTMLNode(unittest.TestCase):
    def test_repr_tag(self):
        node = HTMLNode("div")
        self.assertEqual(node.tag, "div")

    def test_repr_value(self):
        node = HTMLNode("p", "This is a paragraph")
        self.assertEqual(
            repr(node), "tag:p, value:This is a paragraph, children:None, props:None"
        )

    def test_props_to_html(self):
        node = HTMLNode(
            "a", None, None, {"href": "https://github.com", "target": "_blank"}
        )
        self.assertEqual(
            node.props_to_html(), ' href="https://github.com" target="_blank"'
        )

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "GitHub", {"href": "https://github.com"})
        self.assertEqual(node.to_html(), '<a href="https://github.com">GitHub</a>')

    def test_leaf_to_html_div(self):
        node = LeafNode("div", None)
        self.assertEqual(repr(node), "tag:div, value:None, props:None")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_a(self):
        grandchild_node = LeafNode("strong", "Inside Strong")
        child_node = ParentNode("a", [grandchild_node], {"href": "https://github.com"})
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            '<div><a href="https://github.com"><strong>Inside Strong</strong></a></div>',
        )

    def test_to_html_with_multiple_children(self):
        grandchild_node = LeafNode("b", "Inside b")
        child_node_1 = LeafNode("p", "This is a P tag")
        child_node_2 = ParentNode(
            "a", [grandchild_node], {"href": "https://github.com"}
        )
        child_node_3 = LeafNode("h1", "Title")
        parent_node = ParentNode("div", [child_node_1, child_node_2, child_node_3])
        self.assertEqual(
            parent_node.to_html(),
            '<div><p>This is a P tag</p><a href="https://github.com"><b>Inside b</b></a><h1>Title</h1></div>',
        )


if __name__ == "main":
    unittest.main()
