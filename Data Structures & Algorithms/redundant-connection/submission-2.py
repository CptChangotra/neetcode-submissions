# kruskal's algorithm
# make an auxilliary graph G'
# run kruskal on G'
# return G - G'

# kruskal pseudocode
# take each edge and mark its nodes as visited
# iterate through all the other edges and check for any nodes being in visited
# if found, the node is not needed in the MST

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        N = len(edges)
        # no of edges = no of nodes - 1
        ranks = [1] * (N + 1)
        par = [i for i in range(N + 1)]

        def find(n):
            # agr n sbka daddy nhi h,
            if n != par[n]:
                # toh iska bhi daddy dhundo
                par[n] = find(par[n])
            return par[n]

        # family tree generator
        def union(n1, n2):
            p1, p2 = find(n1), find(n2)

            # INCEST!!! STOP!!! REPORT BACK!!!
            if p1 == p2:
                return True

            # if not the same, the marriage does occur
            # and the larger family becomes the "daddy" family
            if ranks[p1] > ranks[p2]:
                par[p2] = p1
                ranks[p1] += ranks[p2]
            else:
                par[p1] = p2
                ranks[p2] += ranks[p1]
            return False
        
        # if they both have the same ultimate daddy, we don't need this edge
        # no incest!!
        for n1, n2 in edges:
            if union(n1, n2):
                return [n1, n2]
