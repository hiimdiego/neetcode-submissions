class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        #Create adjacency list for each character
        adj = {c: set() for w in words for c in w}

        #Look at each pair of words
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]
            #get minimum length
            minLen = min(len(w1), len(w2))
            #same prefix but first word is bigger
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            #go through minLen characters and update w1 if not a match
            for j in range(minLen):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break
        #false = visited, #true = current path
        visited = {}
        output = []

        #dfs
        def dfs(c):
            if c in visited:
                return visited[c]
            
            visited[c] = True

            for nbr in adj[c]:
                if dfs(nbr):
                    return True
            visited[c] = False
            output.append(c)

        #go through adjacency list, if cycle detected, break
        for c in adj:
            if dfs(c):
                return ""

        #reverse output and return
        output.reverse()
        return "".join(output)