class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if len(edges) != n -1:
            return False

        graph = [[] for _ in range(n)]

        for node1 , node2 in edges:
            graph[node1].append(node2)
            graph[node2].append(node1)

        visited = set()
        stack = [0]

        while stack:
            current = stack.pop()

            if current in visited:
                continue

            visited.add(current)

            for neighbour in graph[current]:
                if neighbour not in visited:
                    stack.append(neighbour)

        return len(visited) == n





