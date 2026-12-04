"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
            # Maps each original node to its corresponding cloned node.
            old_to_new = {}

            def dfs(current_node):

                # Base case: empty graph.
                if current_node is None:
                    return None

                # If already cloned, return the existing clone.
                if current_node in old_to_new:
                    return old_to_new[current_node]

                # Create a new node with the same value.
                cloned_node = Node(current_node.val)

                # Store the mapping BEFORE exploring neighbours.
                # This prevents infinite recursion when cycles exist.
                old_to_new[current_node] = cloned_node

                # Explore all neighbours of the original node.
                for neighbour in current_node.neighbors:

                    # Recursively clone each neighbour and connect
                    # its clone to the current cloned node.
                    cloned_node.neighbors.append(dfs(neighbour))

                # Return the completely connected cloned node.
                return cloned_node

            # Start cloning from the given node.
            return dfs(node)




            