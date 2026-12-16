# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# ALL the values left from the root should be smaller than the root.
# ALL the values right from the root should be bigger than the root.

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def traverse(root, min_val, max_val):
            if root == None: return True

            if not (min_val < root.val < max_val): return False

            return traverse(root.left, min_val, root.val) \
                and traverse(root.right, root.val, max_val)

        return traverse(root, float('-inf'), float('inf'))