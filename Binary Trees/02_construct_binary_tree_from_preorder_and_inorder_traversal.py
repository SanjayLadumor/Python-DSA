# Construct Binary Tree from Preorder and Inorder Traversal

"""
Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree.
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def construct_tree_from_inorder_and_postorder(inorder: list, preorder: list, inS, inE, preS, preE):
    if (inS>inE or preS>preE):
        return None
    root_data = preorder[preS]
    root = TreeNode(root_data)

    inrI = -1
    for i in range(inS,inE+1):
        if (inorder[i]==root_data):
            inrI = i
            break

    if (inrI == -1):
        return 0

    LinS = inS
    LinE = inrI-1
    LpreS = preS+1
    LpreE = LinE - LinS + LpreS
    RinS = inrI + 1
    RinE = inE
    RpreS = LpreE + 1
    RpreE = preE

    root.left = construct_tree_from_inorder_and_postorder(inorder, preorder,LinS,LinE,LpreS,LpreE)
    root.right = construct_tree_from_inorder_and_postorder(inorder, preorder,RinS,RinE,RpreS,RpreE)

    return root

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        n = len(preorder)
        return construct_tree_from_inorder_and_postorder(inorder, preorder, 0, n-1, 0, n-1)