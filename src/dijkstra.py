# HEAD
# dijkstra.py: finds the shortest or fastest route and rebuilds the path (R5, R6)
# Marco

# dijkstra.py
# Shortest and fastest path algorithm (R5)
# 2c46b6b (Improve Dijkstra with decrease-key priority updates)

from min_heap import MinHeap


def dijkstra(adj, start, mode="shortest"):

    n = len(adj)

    distances = [float("inf")] * n
    previous = [None] * n

    distances[start] = 0

    queue = MinHeap(n)
    queue.insert(0, start)

    while not queue.is_empty():

        current_distance, u = queue.extract_min()

        # Explore adjacent vertices
        for v, heading, distance, speed in adj[u]:

            # Select the edge weight
            if mode == "fastest":
                weight = distance / speed
            else:
                weight = distance

            new_distance = distances[u] + weight

            # Relaxation
            if new_distance < distances[v]:

                distances[v] = new_distance

                previous[v] = (u, heading, distance, speed)

                # Insert or update the priority queue
                if queue.contains(v):

                    queue.decrease_key(v, new_distance)

                else:

                    queue.insert(new_distance, v)

    return distances, previous


# Path reconstruction (R6)

def reconstruct_path(previous, start, end):

    path = []
    current = end

    while current != start:

        # Check if the destination is reachable
        if previous[current] is None:
            return None

        u, heading, distance, speed = previous[current]

        path.append((u, current, heading, distance, speed))

        current = u

    # Reverse the path manually
    left = 0
    right = len(path) - 1

    while left < right:

        path[left], path[right] = path[right], path[left]

        left += 1
        right -= 1

    return path
