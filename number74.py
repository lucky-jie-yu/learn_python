#拓扑排序
from collections import defaultdict, deque


class Graph:
    def __init__(self, vertices):
        self.graph = defaultdict(list)
        self.vertices = vertices
    def add_edge(self, u, v):
        self.graph[u].append(v)

    def topological_sort(self):
        indegree = [0] * self.vertices
        for u in self.graph:
            for v in self.graph[u]:
                indegree[v] += 1
        q = deque()
        for v in range(self.vertices):
            if indegree[v] == 0:
                q.append(v)
        ans = []
        while q:
            u = q.popleft()
            ans.append(u)
            for v in self.graph[u]:
                indegree[v] -= 1
                if indegree[v] == 0:
                    q.append(v)
        if len(ans) != self.vertices:
            print("存在环，不存在拓扑排序！")
            return []
        print(ans)
        return ans

if __name__ == "__main__":
    g = Graph(6)
    g.add_edge(5, 2)
    g.add_edge(5, 0)
    g.add_edge(4,0)
    g.add_edge(4, 1)
    g.add_edge(2, 3)
    g.add_edge(3, 1)

    print("拓扑排序结果：")
    g.topological_sort()


