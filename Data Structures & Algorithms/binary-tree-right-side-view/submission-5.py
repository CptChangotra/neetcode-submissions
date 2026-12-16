# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []

        queue = [root]
        res = []
        
        while queue:
            currRound = []
            roundIters = len(queue)
            for i in range(roundIters):
                curr = queue.pop(0)
                if i == roundIters - 1:
                    res.append(curr.val)
                if curr.left: queue.append(curr.left)
                if curr.right: queue.append(curr.right)
        return res
