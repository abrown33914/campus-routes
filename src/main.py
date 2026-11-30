# main.py: runs the program... asks for buildings and prints routes and tours (R5, R6, R7)

# main.py
# Route query (R5) and route output (R6)

from loader import load_edges, build_vertex_list, binary_search
from graph import build_adjacency_list
from dijkstra import dijkstra, reconstruct_path
from tour import (
    build_stop_table,
    brute_force_tour,
    nearest_neighbor_tour,
    order_to_names,
)


# Validate building name
def get_building(vertices, prompt):

    while True:

        name = input(prompt).strip()
        index = binary_search(vertices, name)

        if index is not None and index >= 0:
            return index

        print("Unknown building. Please try again.")


# Route query (R5)
def route_query(vertices, adj):

    start = get_building(vertices, "From: ")
    end = get_building(vertices, "To: ")

    while True:

        print("\n1. Shortest route")
        print("2. Fastest route")

        choice = input("Select an option: ").strip()

        if choice == "1":
            mode = "shortest"
            break

        elif choice == "2":
            mode = "fastest"
            break

        else:
            print("Invalid option. Please try again.")

    distances, previous = dijkstra(adj, start, mode)

    path = reconstruct_path(previous, start, end)

    print_route(vertices, path, start, end, mode)


# Route output (R6)
def print_route(vertices, path, start, end, mode):

    if path is None:
        print("No route found.")
        return

    print(
        f"\n{mode.capitalize()} route, "
        f"{vertices[start]} to {vertices[end]}:"
    )

    total_distance = 0
    total_time = 0

    for u, v, heading, distance, speed in path:

        print(
            f"  {vertices[u]} {heading} "
            f"{distance:.2f} m -> {vertices[v]}"
        )

        total_distance += distance
        total_time += distance / speed

    seconds = int(total_time + 0.5)
    minutes = seconds // 60
    remaining_seconds = seconds % 60

    print(f"\nTotal distance: {total_distance:.2f} m")

    print(
        f"Total time: {total_time:.1f} s "
        f"({minutes} min {remaining_seconds} s)"
    )


# Tour query (R7)
def tour_query(vertices, adj):

    start = get_building(vertices, "Start: ")

    # Number of stops must be an integer from 1 to 7
    while True:

        text = input("Number of stops (1-7): ").strip()

        if text.isdigit() and 1 <= int(text) <= 7:
            k = int(text)
            break

        print("Please enter a whole number from 1 to 7.")

    # points[0] is the start, points[1..k] are the stops
    points = [start]

    for i in range(1, k + 1):

        while True:

            stop = get_building(vertices, f"Stop {i}: ")

            # Reject the start or a repeated stop
            repeated = False
            for p in points:
                if p == stop:
                    repeated = True

            if not repeated:
                break

            print("That building is already in the tour. Please try again.")

        points.append(stop)

    D = build_stop_table(adj, points)

    best_order, best_total, count = brute_force_tour(D)
    nn_order, nn_total = nearest_neighbor_tour(D)

    if nn_order is None or best_total == float("inf"):
        print("No tour found.")
        return

    print_tour(vertices, points, best_order, best_total, count,
               nn_order, nn_total)


# Tour output (R7)
def print_tour(vertices, points, best_order, best_total, count,
               nn_order, nn_total):

    stop_names = []
    for i in range(1, len(points)):
        stop_names.append(vertices[points[i]])

    print(f"\nTour from {vertices[points[0]]}: {', '.join(stop_names)}")

    best_names = order_to_names(vertices, points, best_order)
    print(f"Optimal: {', '.join(best_names)}")
    print(f"  total {best_total:.2f} m (brute force: {count} orders)")

    nn_names = order_to_names(vertices, points, nn_order)
    print(f"Nearest neighbor: {', '.join(nn_names)}")
    print(f"  total {nn_total:.2f} m")

    # Ratio of nearest neighbor to optimal (always >= 1)
    if best_total > 0:
        print(f"Ratio: {nn_total / best_total:.3f}")


# Main program
def main():

    edges = load_edges("fgcu_campus.csv")
    vertices = build_vertex_list(edges)
    adj = build_adjacency_list(edges, vertices)

    while True:

        print("\n--- FGCU Campus Routes ---")
        print("1. Route query")
        print("3. Tour query")
        print("4. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            route_query(vertices, adj)

        elif choice == "3":
            tour_query(vertices, adj)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
