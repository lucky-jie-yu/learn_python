#拓扑排序
from collections import deque, defaultdict
class Graph:
    def __init__(self, vertices):
        self.graph = defaultdict(list)
        self.vertices = vertices

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def topological_sort(self):
        in_degree = [0] * self.vertices
        for u in self.graph:
            for v in self.graph[u]:
                in_degree[v] += 1
        q = deque([i for i in range(self.vertices) if in_degree[i] == 0])
        order = []
        while q:
            u = q.popleft()
            order.append(u)
            for v in self.graph[u]:
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    q.append(v)
        if len(order) != self.vertices:
            print("原图存在环，不存在拓扑排序！")
            return []
        print(order)
        return order

if __name__ == "__main__":
    g = Graph(6)
    g.add_edge(5, 2)
    g.add_edge(5, 0)
    g.add_edge(4, 0)
    g.add_edge(4, 1)
    g.add_edge(2, 3)
    g.add_edge(3, 1)
    print("拓扑排序结果：")
    g.topological_sort()
