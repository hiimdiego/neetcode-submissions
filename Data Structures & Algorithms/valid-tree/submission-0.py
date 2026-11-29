class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        nbrs = {i:[] for i in range(n)}
        for e1, e2 in edges:
            nbrs[e1].append(e2)
            nbrs[e2].append(e1)

        visited = set()

        def dfs(node, parent):
            if node in visited:
                return False

            visited.add(node)

            for nbr in nbrs[node]:
                if nbr == parent:
                    continue
                if not dfs(nbr, node):
                    return False
            return True
        
        return dfs(0, -1) and len(visited) == n