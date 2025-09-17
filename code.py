from collections import deque

def iterative_deepening_search(graph, start, goal):
    max_depth = 0
    while True:
        result = depth_limited_search(graph, start, goal, max_depth)
        if result is not None:
            return result
        max_depth += 1

def depth_limited_search(graph, start, goal, max_depth):
    stack = [(start, [start])]
    while stack:
        (node, path) = stack.pop()
        if node == goal:
            return path
        if len(path) <= max_depth:
            for neighbor in graph.get(node, []):
                if neighbor not in path:
                    stack.append((neighbor, path + [neighbor]))
    return None

#Use Case
if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }

    start_node = 'A'
    goal_node = 'F'

    path = iterative_deepening_search(graph, start_node, goal_node)
    if path is not None:
        print("Path found:", path)
    else:
        print("No path found")
