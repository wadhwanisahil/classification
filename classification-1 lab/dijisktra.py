import heapq  # Importing the heapq module to implement a priority queue (min-heap)

def dijkstra(graph, start):
    """
    Function to perform Dijkstra's Algorithm and return shortest distances from the start node.
    :param graph: Dictionary representing the graph as an adjacency list.
    :param start: The source node.
    :return: Dictionary of shortest distances from start to every other node.
    """

    # Step 1: Initialize distances
    distance = {node: float('inf') for node in graph}  # Set all distances to infinity
    distance[start] = 0  # Distance to start node is 0

    # Step 2: Create a priority queue and insert the start node with distance 0
    priority_queue = [(0, start)]  # (distance, node)

    while priority_queue:
        # Step 3: Get the node with the smallest distance
        current_distance, current_node = heapq.heappop(priority_queue)

        # Step 4: If this distance is already larger than the recorded shortest, skip
        if current_distance > distance[current_node]:
            continue

        # Step 5: Explore neighbors of the current node
        for neighbor, weight in graph[current_node]:
            new_distance = current_distance + weight

            # Step 6: If a shorter path to neighbor is found, update it
            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                heapq.heappush(priority_queue, (new_distance, neighbor))

    return distance  # Final shortest distances from the start node

# Sample graph represented as an adjacency list
def main():
    """
    Sample usage of Dijkstra's Algorithm on a small graph.
    """
    # Define the graph with edge weights
    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('A', 1), ('C', 2), ('D', 5)],
        'C': [('A', 4), ('B', 2), ('D', 1)],
        'D': [('B', 5), ('C', 1)]
    }

    start_node = 'A'
    result = dijkstra(graph, start_node)

    # Display the shortest distances from the start node
    print(f"Shortest distances from node '{start_node}':")
    for node in result:
        print(f" - to {node}: {result[node]}")

# Run the main function when this file is executed
if __name__ == "__main__":
    main()
