"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

# did not undestand this question at all.
import collections
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return None

        # a hashmap intialization. maps an original node "node" to its clone "Node"
        clones = {node: Node(node.val)}
        q = collections.deque([node])

        while q:
            curr = q.popleft()

            for neighbor in curr.neighbors:
                if neighbor not in clones:
                    # make a new clone
                    clones[neighbor] = Node(neighbor.val)
                    # and explore it later
                    q.append(neighbor)
                
                # add the translated neighbor to our current node
                clones[curr].neighbors.append(clones[neighbor])

        return clones[node]