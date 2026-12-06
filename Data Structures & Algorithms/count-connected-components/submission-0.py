class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
    
        # Build graph
        graph = [[] for _ in range(n)]
        for node1, node2 in edges:
            graph[node1].append(node2)
            graph[node2].append(node1)

        # Initialize visited
        visited = set()
        # Initialize components
        components = 0

        # Define DFS
        def dfs(node):
            stack = [node]
            while stack:
                current = stack.pop()
                if current in visited:
                    continue
                visited.add(current)
                for neighbour in graph[current]:
                    if neighbour not in visited:
                        stack.append(neighbour)
                            
        # outer loop identify new component
        for node in range(n):
            if node not in visited:
                components += 1
                dfs(node)
                                    
        # visited prevent the double counting. 

        return components










