# Given a binary tree, determine if it is height-balanced.

# Example 1:
# Input: root = [3,9,20,null,null,15,7]
# Output: true

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def balance_tree(root):
    if root is None:
        return 0, True
    leftheight, leftbalance = balance_tree(root.left)
    rightheight, rightbalance = balance_tree(root.right)

    current_balance = leftbalance and rightbalance and abs(leftheight - rightheight) <=1
    current_height = 1 + max(leftheight, rightheight)

    return current_height, current_balance

class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        height, ans = balance_tree(root)
        return ans