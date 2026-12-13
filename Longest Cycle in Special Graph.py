class Solution:
    def longestCycle(self, adj):
        n = len(adj)
        visited = [False] * n
        ans = -1

        for i in range(n):
            if not visited[i]:
                current = {}
                node = i
                steps = 0

                while node != -1 and not visited[node]:
                    visited[node] = True
                    current[node] = steps
                    steps += 1

                    if adj[node]:
                        node = adj[node][0]
                    else:
                        node = -1

                if node in current:
                    ans = max(ans, steps - current[node])

        return ans
