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
                curr = queue.pop(0)
                roundRes.append(curr.val)
                if curr.left: queue.append(curr.left)
                if curr.right: queue.append(curr.right)
            res.append(roundRes)

        return res