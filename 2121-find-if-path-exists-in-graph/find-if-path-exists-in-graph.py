class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        visited=[False]*n
        graph=[[] for _ in range(n)]
        for i,j in edges:
            graph[i].append(j)
            graph[j].append(i)
        def bfs(source):
            q=deque()
            q.append(source)
            visited[source]=True
            while q:
                node=q.popleft()
                for x in graph[node]:
                    if not visited[x]:
                        q.append(x)
                        visited[x]=True
        bfs(source)
        return visited[destination]
