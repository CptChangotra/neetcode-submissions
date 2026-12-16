# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# bfs exercise
# append each round into a list, and then put that list into res
# keep on repeating till you get the bottom most round

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []
            
        res = []
        queue = [root]

        while queue:
            roundIters = len(queue)
            roundRes = []
            for _ in range(roundIters):
                u = queue.pop(0)
                roundRes.append(u.val)
                if u.left: queue.append(u.left)
                if u.right: queue.append(u.right)
            res.append(roundRes)

        return res
        