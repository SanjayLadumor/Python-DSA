# Sum of Left Leaves

"""
Given the root of a binary tree, return the sum of all left leaves.
A leaf is a node with no children. A left leaf is a leaf that is the left child of another node.
"""

# Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        ans = 0
  
        if root.left and root.left.left is None and root.left.right is None:
            ans += root.left.val
        else:
            ans += self.sumOfLeftLeaves(root.left)
        ans += self.sumOfLeftLeaves(root.right)

        return ans