from collections import deque

# Create the graph
def create_graph():
    n = int(input("Enter number of nodes: "))
    nodes = [input(f"Node {i+1}: ") for i in range(n)]

    # Empty structures
    adj_matrix = [[0]*n for _ in range(n)]
    adj_list = {node: [] for node in nodes}

    e = int(input("Enter number of edges: "))
    print("Enter edges (u v):")

    for _ in range(e):
        u, v = input().split()
        i, j = nodes.index(u), nodes.index(v)

        adj_matrix[i][j] = adj_matrix[j][i] = 1
        adj_list[u].append(v)
        adj_list[v].append(u)

    return nodes, adj_matrix, adj_list

# DFS using matrix
def dfs(start_i, visited, matrix, nodes):
    visited[start_i] = True
    print(nodes[start_i], end=" ")
    for j in range(len(matrix)):
        if matrix[start_i][j] == 1 and not visited[j]:
            dfs(j, visited, matrix, nodes)

# BFS using list
def bfs(start, adj_list):
    q = deque([start])
    visited = {start}
    while q:
        node = q.popleft()
        print(node, end=" ")
        for nei in adj_list[node]:
            if nei not in visited:
                visited.add(nei)
                q.append(nei)

# Main
def main():
    nodes, matrix, adj_list = create_graph()
    start = input("Enter start node: ")

    print("\nBFS:")
    bfs(start, adj_list)

    print("\nDFS:")
    visited = [False]*len(nodes)
    dfs(nodes.index(start), visited, matrix, nodes)

main()
