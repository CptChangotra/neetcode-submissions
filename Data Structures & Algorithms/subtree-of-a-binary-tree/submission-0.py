# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# store subroot safe for comparison purposes = target
# iterate through the tree
# for each subtree in the tree, check if subtree == target

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        target = subRoot
        subTreeFound = False

        if root == None: return False

        def isSameTree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            # Ended the same way, or both were empty        
            if p == None and q == None: return True

            # One ended before another, or values of root node do not match
            if p == None or q == None or p.val != q.val:
                return False
            
            # If root nodes' values matches, check for the children's structure and values
            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)

        if isSameTree(root, target):
            return True
        else:
            return self.isSubtree(root.left, target) or self.isSubtree(root.right, target)