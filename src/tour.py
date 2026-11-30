# tour.py: finds the best tour with brute force and nearest neighbor and compares them (R7)
# Livia

from dijkstra import dijkstra


# Build the stop table: D[i][j] = shortest distance from points[i] to points[j]
# points = [start, stop1, ..., stopk] as vertex indices
# Running time: (k+1) Dijkstra runs, each O((V+E) log V)
def build_stop_table(adj, points):

    size = len(points)
    D = []

    for i in range(size):

        # One Dijkstra run from this point gives distances to every vertex
        distances, previous = dijkstra(adj, points[i], "shortest")

        # Keep only the distances to the other points
        row = []
        for j in range(size):
            row.append(distances[points[j]])

        D.append(row)

    return D


# Total length of a tour: start -> order[0] -> ... -> order[-1] -> start
# Running time: O(k)
def tour_cost(D, order):

    total = D[0][order[0]]

    for i in range(len(order) - 1):
        total += D[order[i]][order[i + 1]]

    total += D[order[-1]][0]

    return total


# Brute force: try every order of positions 1..k and keep the shortest
# Running time: k! orders, each scored in O(k), so O(k! * k)
def brute_force_tour(D):

    k = len(D) - 1

    # Results shared with the recursive helper
    best = {"order": None, "total": float("inf"), "count": 0}

    current = []
    used = [False] * (k + 1)

    # Recursive permutation: add one unused stop at a time
    def permute():

        # A full order is built, so score it
        if len(current) == k:

            best["count"] += 1
            total = tour_cost(D, current)

            if total < best["total"]:
                best["total"] = total
                best["order"] = list(current)

            return

        for stop in range(1, k + 1):

            if not used[stop]:

                # Choose this stop
                used[stop] = True
                current.append(stop)

                permute()

                # Undo the choice (backtrack)
                current.pop()
                used[stop] = False

    permute()

    return best["order"], best["total"], best["count"]


# Nearest neighbor: from the current spot, always go to the closest unvisited stop
# Running time: O(k^2) on the table
def nearest_neighbor_tour(D):

    k = len(D) - 1

    visited = [False] * (k + 1)
    visited[0] = True

    order = []
    total = 0
    current = 0

    for step in range(k):

        # Find the closest unvisited stop with a plain loop
        nearest = -1
        nearest_distance = float("inf")

        for stop in range(1, k + 1):

            if not visited[stop] and D[current][stop] < nearest_distance:
                nearest = stop
                nearest_distance = D[current][stop]

        # Unreachable stop: no tour possible
        if nearest == -1:
            return None, float("inf")

        visited[nearest] = True
        order.append(nearest)
        total += nearest_distance
        current = nearest

    # Return to the start
    total += D[current][0]

    return order, total


# Turn a position order into building names, including start at both ends
def order_to_names(vertices, points, order):

    names = [vertices[points[0]]]

    for position in order:
        names.append(vertices[points[position]])

    names.append(vertices[points[0]])

    return names
