# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# Diameter = height of left subtree + height of right subtree


class Solution:

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.maxDia = 0

        def maxHeight(root: Optional[TreeNode]) -> int:
            if root == None:
                return 0

            left = maxHeight(root.left)
            right = maxHeight(root.right)

            # not the part of height calculation, solely --
            # -- for dynamic diameter update
            self.maxDia = max(self.maxDia, left + right)

            return 1 + max(left,right)

        maxHeight(root)

        return self.maxDia
