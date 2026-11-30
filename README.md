# Campus Routes (COT 3400)

Finds routes and tours on the FGCU campus map.

Run it (from any folder; Python 3):
    python src/main.py

Menu: 1 = route (shortest, fastest, or both), 2 = tour (start + 1 to 7 stops),
3 = list building names, 4 = exit. Names are case-sensitive; type `list` at any
building prompt to see them.

## Files
- `src/main.py`: runs the program, asks questions, prints answers (R5, R6, R7)
- `src/loader.py`: reads the CSV, sorts and dedupes names, looks up names (R1, R2, R3)
- `src/graph.py`: builds the adjacency list (R4)
- `src/min_heap.py`: priority queue for Dijkstra (R8)
- `src/dijkstra.py`: shortest/fastest route and path (R5, R6)
- `src/tour.py`: brute force and nearest-neighbor tours (R7)

## Team
- Allison Brown
- Jackson Bryant
- Livia Ruiz Dantas Alves Correia
- Marco Kalbermatten