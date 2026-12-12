from collections import deque

class Solution:
    def minHeightRoot(self, adj):
        V = len(adj)

        if V == 1:
            return [0]

        degree = [len(adj[i]) for i in range(V)]

        q = deque()

        for i in range(V):
            if degree[i] == 1:
                q.append(i)

        remaining = V

        while remaining > 2:
            size = len(q)
            remaining -= size

            for _ in range(size):
                node = q.popleft()

                for nei in adj[node]:
                    degree[nei] -= 1

                    if degree[nei] == 1:
                        q.append(nei)

        return sorted(q)
