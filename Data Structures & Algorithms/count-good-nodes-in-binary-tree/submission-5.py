# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# dfs with dynamic updates going all the way down
# bfs with stack = pop and compare

# dfs
# carry the value with each recursion
# the the kids outperform the parent, +1 to global variable else 0
# once you hit base case, return global variable

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root == None: return 0
        self.goodKids = 0

        def traverse(node: TreeNode, pathMax):
            if node == None: return 0

            if node.val >= pathMax:
                self.goodKids += 1
                pathMax = node.val

            return traverse(node.left, pathMax) + traverse(node.right, pathMax)
        
        traverse(root, root.val)
        return self.goodKids