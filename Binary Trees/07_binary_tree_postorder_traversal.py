# Binary Tree Postorder Traversal

"""
Given the root of a binary tree, return the postorder traversal of its nodes' values.
"""

# Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def postorder(root, result):
    if root:
        postorder(root.left, result)
        postorder(root.right, result)
        result.append(root.val)
    return result

class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        ans=[]
        return postorder(root, ans)