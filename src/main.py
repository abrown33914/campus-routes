# main.py: runs the program... asks for buildings and prints routes and tours (R5, R6, R7)

# main.py
# Route query (R5) and route output (R6)

from loader import load_edges, build_vertex_list, binary_search
from graph import build_adjacency_list
from dijkstra import dijkstra, reconstruct_path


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

    distances, previous = dijkstra(adj, start, mode, trace=True)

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


# Main program
def main():

    edges = load_edges("fgcu_campus.csv")
    vertices = build_vertex_list(edges)
    adj = build_adjacency_list(edges, vertices)

    while True:

        print("\n--- FGCU Campus Routes ---")
        print("1. Route query")
        print("2. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            route_query(vertices, adj)

        elif choice == "2":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
