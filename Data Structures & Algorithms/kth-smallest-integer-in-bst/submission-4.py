# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# dfs
# if left != None: recurse down left and hope for k = 0
# if k != 0, recurse down right including the root
# where k = 0, return curr.val

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.k = k
        self.res = None

        def inOrder(node):
            if not node or self.res != None: return

            inOrder(node.left)

            self.k -= 1
            if self.k == 0:
                self.res = node.val
                return
            
            inOrder(node.right)

        inOrder(root)
        return self.res
