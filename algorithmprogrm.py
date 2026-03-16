import heapq

def dijkstra(graph, start, end):
    queue = [(0, start)]
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {node: None for node in graph}

    steps = []

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(queue, (distance, neighbor))

                steps.append(
                    f"Updated distance of {neighbor} to {distance} via {current_node}"
                )

    path = []
    node = end
    while node:
        path.append(node)
        node = previous[node]
    path.reverse()

    return distances[end], path, steps

graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 5, 'D': 10},
    'C': {'A': 2, 'B': 5, 'D': 3},
    'D': {'B': 10, 'C': 3, 'E': 4},
    'E': {'D': 4}
}

nodes = list(graph.keys())

edges = []
for node in graph:
    for neighbor, weight in graph[node].items():
        edges.append((node, neighbor, weight))

source = 'A'
destination = 'E'

distance, path, steps = dijkstra(graph, source, destination)

output = []

output.append("Transportation Network Shortest Path\n")

output.append("List of Intersections (Nodes):")
output.append(str(nodes) + "\n")

output.append("List of Roads (Edges with Travel Time):")
for e in edges:
    output.append(f"{e[0]} -> {e[1]} : {e[2]}")

output.append("\nSource: " + source)
output.append("Destination: " + destination + "\n")

output.append("Algorithm Steps (Distance Updates):")
for s in steps:
    output.append(s)

output.append("\nFinal Shortest Path:")
output.append(" -> ".join(path))

output.append("\nMinimum Total Travel Time:")
output.append(str(distance))

output.append("\nTime Complexity of Dijkstra Algorithm:")
output.append("O((V + E) log V)")

result = "\n".join(output)

print(result)

with open("transport_shortest_path_output.txt", "w") as f:
    f.write(result)