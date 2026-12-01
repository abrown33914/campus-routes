# main.py: runs the program... asks for buildings and prints routes and tours (R5, R6, R7)
# Marco (route query), Livia (tour query), Jackson (menu, input handling, fixups)

import os
import sys

from loader import load_edges, build_vertex_list, binary_search
from graph import build_adjacency_list
from dijkstra import dijkstra, reconstruct_path
from tour import (
    build_stop_table,
    brute_force_tour,
    nearest_neighbor_tour,
    order_to_names,
)


# The CSV sits in the project folder, one level up from src/, so the program
# finds it no matter which folder it is run from
CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fgcu_campus.csv")


# input() that exits cleanly on Ctrl+C / Ctrl+D instead of crashing
def ask(prompt):

    try:
        return input(prompt).strip()

    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
        sys.exit(0)


# Print every building name (names must be typed exactly as listed)
def print_buildings(vertices):

    print("Buildings:")
    for name in vertices:
        print("  " + name)


# Validate building name (R5: unknown name -> message and a new prompt)
def get_building(vertices, prompt):

    while True:

        name = ask(prompt)

        if name.lower() == "list":
            print_buildings(vertices)
            continue

        index = binary_search(vertices, name)

        if index is not None and index >= 0:
            return index

        print(f'Unknown building "{name}". Please try again '
              f'(names are case-sensitive; type "list" to see them all).')


# Route query (R5)
def route_query(vertices, adj):

    start = get_building(vertices, "From: ")
    end = get_building(vertices, "To: ")

    while True:

        print("\n1. Shortest route")
        print("2. Fastest route")
        print("3. Both")

        choice = ask("Select an option: ")

        if choice == "1":
            modes = ["shortest"]
            break

        elif choice == "2":
            modes = ["fastest"]
            break

        elif choice == "3":
            modes = ["shortest", "fastest"]
            break

        else:
            print("Invalid option. Please try again.")

    for mode in modes:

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

    # Column widths (longest "from" name, longest distance) so the legs line up
    # the same way as the sample run in the assignment
    width = 0
    dist_width = 0
    head_width = 0
    for u, v, heading, distance, speed in path:
        if len(vertices[u]) > width:
            width = len(vertices[u])
        if len(f"{distance:.2f}") > dist_width:
            dist_width = len(f"{distance:.2f}")
        if len(heading) > head_width:
            head_width = len(heading)

    total_distance = 0
    total_time = 0

    for u, v, heading, distance, speed in path:

        print(
            f"  {vertices[u]:<{width}}  {heading:<{head_width}}  "
            f"{distance:>{dist_width}.2f} m  -> {vertices[v]}"
        )

        total_distance += distance
        total_time += distance / speed

    seconds = int(total_time + 0.5)
    minutes = seconds // 60
    remaining_seconds = seconds % 60

    print(f"Total distance: {total_distance:.2f} m")

    print(
        f"Total time: {total_time:.1f} s "
        f"({minutes} min {remaining_seconds} s)"
    )


# Tour query (R7)
def tour_query(vertices, adj):

    start = get_building(vertices, "Start: ")

    # Number of stops must be an integer from 1 to 7
    while True:

        text = ask("Number of stops (1-7): ")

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
    word = "order" if count == 1 else "orders"
    print(f"  total {best_total:.2f} m (brute force: {count} {word})")

    nn_names = order_to_names(vertices, points, nn_order)
    print(f"Nearest neighbor: {', '.join(nn_names)}")
    print(f"  total {nn_total:.2f} m")

    # Ratio of nearest neighbor to optimal (always >= 1)
    if best_total > 0:
        print(f"Ratio: {nn_total / best_total:.3f}")


# Main program
def main():

    edges = load_edges(CSV_FILE)                     # R1
    vertices = build_vertex_list(edges)              # R2
    adj = build_adjacency_list(edges, vertices)      # R3 (lookup) + R4

    while True:

        print("\n--- FGCU Campus Routes ---")
        print("1. Route query")
        print("2. Tour query")
        print("3. List buildings")
        print("4. Exit")

        choice = ask("Select an option: ")

        if choice == "1":
            route_query(vertices, adj)

        elif choice == "2":
            tour_query(vertices, adj)

        elif choice == "3":
            print_buildings(vertices)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
