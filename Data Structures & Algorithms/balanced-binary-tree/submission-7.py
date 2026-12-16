# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # go all the way down to check for height difference
        # if the | height(left) - height(right) | > 1, return false
        # else go down even more
        self.isItBalanced = True

        def maxHeight(root):
            if root == None or not self.isItBalanced: return -1

            left = maxHeight(root.left)
            if not self.isItBalanced: return -1
            right = maxHeight(root.right)

            if abs(left - right) > 1:
                self.isItBalanced = False

            return 1 + max(left, right)

        maxHeight(root)
        return self.isItBalanced
