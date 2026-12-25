# Binary Tree Inorder Traversal

"""
Given the root of a binary tree, return the inorder traversal of its nodes' values.
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorder(node, result):
    if node:
        inorder(node.left, result)
        result.append(node.val)
        inorder(node.right, result)
    return result

class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        result = []
        ans = inorder(root, result)
        return ans