# min_heap.py: our own min-priority queue that Dijkstra uses (R8)

# min_heap.py
# Custom min-priority queue

class MinHeap:

    def __init__(self):
        self.heap = []

    def is_empty(self):
        return len(self.heap) == 0

    def insert(self, priority, vertex):
        self.heap.append((priority, vertex))
        self._bubble_up(len(self.heap) - 1)

    def extract_min(self):
        if self.is_empty():
            return None

        minimum = self.heap[0]
        last = self.heap.pop()

        if not self.is_empty():
            self.heap[0] = last
            self._bubble_down(0)

        return minimum

    def _bubble_up(self, i):
        while i > 0:
            parent = (i - 1) // 2

            if self.heap[i][0] >= self.heap[parent][0]:
                break

            self.heap[i], self.heap[parent] = (
                self.heap[parent], self.heap[i]
            )

            i = parent

    def _bubble_down(self, i):
        size = len(self.heap)

        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            smallest = i

            if left < size:
                if self.heap[left][0] < self.heap[smallest][0]:
                    smallest = left

            if right < size:
                if self.heap[right][0] < self.heap[smallest][0]:
                    smallest = right

            if smallest == i:
                break

            self.heap[i], self.heap[smallest] = (
                self.heap[smallest], self.heap[i]
            )

            i = smallest
