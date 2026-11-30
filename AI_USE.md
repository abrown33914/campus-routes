# AI Use

**Tools:** Claude

**What it helped with:** suggesting the file structure, drafting code

**What we checked/changed:**
- Tested Holmes Hall → Library and the sample tour, and our answers matched the directions
- Switched the heap from insert-again to DECREASE-KEY to match what we learned in class

**Something it got wrong:**
- `graph.py` imported `lookup`, but our loader calls it `binary_search`, so it would have crashed. Allison fixed the import.