# Binary Tree Preorder Traversal

"""
Given the root of a binary tree, return the preorder traversal of its nodes' values.
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def preorder(root, result):
    if root:
        result.append(root.val)
        preorder(root.left, result)
        preorder(root.right, result)
    return result

class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        ans = []
        return preorder(root, ans)