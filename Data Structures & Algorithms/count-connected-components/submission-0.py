class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj_list = {i:[] for i in range(n)}
        for e1, e2 in edges:
            adj_list[e1].append(e2)
            adj_list[e2].append(e1)
        num_components = 0
        visited = set()

        def dfs(node):
            visited.add(node)
            for nbr in adj_list[node]:
                if nbr in visited:
                    continue
                else:
                    dfs(nbr)
        
        for i in range(n):
            if i not in visited:
                num_components += 1
                dfs(i)

        return num_components