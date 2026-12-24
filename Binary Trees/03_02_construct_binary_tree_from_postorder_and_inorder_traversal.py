# Construct Binary Tree from Inorder and Postorder Traversal

"""
Given two integer arrays inorder and postorder where inorder is the inorder traversal of a binary tree and postorder is the postorder traversal of the same tree, construct and return the binary tree.
"""

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def construct_tree_from_inorder_and_postorder(inorder: list, postorder: list, inS, inE, postS, postE):
    if (inS>inE or postS>postE):
        return None
    root_data = postorder[postE]
    root = TreeNode(root_data)

    inrI = -1
    for i in range(inS,inE+1):
        if (inorder[i]==root_data):
            inrI = i
            break

    LinS = inS
    LinE = inrI-1
    LpostS = postS
    LpostE = LinE - LinS + LpostS
    RinS = inrI + 1
    RinE = inE
    RpostS = LpostE+1
    RpostE = postE-1 

    root.left = construct_tree_from_inorder_and_postorder(inorder, postorder,LinS,LinE,LpostS,LpostE)
    root.right = construct_tree_from_inorder_and_postorder(inorder, postorder,RinS,RinE,RpostS,RpostE)

    return root

class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        n = len(postorder)
        return construct_tree_from_inorder_and_postorder(inorder,postorder,0,n-1,0,n-1)