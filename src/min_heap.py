
# min_heap.py
# Min Heap implementation for Dijkstra's algorithm
#2c46b6b (Improve Dijkstra with decrease-key priority updates)

class MinHeap:

    def __init__(self, n):

        self.heap = []
        self.positions = [-1] * n

    def is_empty(self):

        return len(self.heap) == 0

    def contains(self, vertex):

        return self.positions[vertex] != -1

    def swap(self, i, j):

        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

        self.positions[self.heap[i][1]] = i
        self.positions[self.heap[j][1]] = j

    def heapify_up(self, i):

        while i > 0:

            parent = (i - 1) // 2

            if self.heap[i][0] < self.heap[parent][0]:

                self.swap(i, parent)
                i = parent

            else:
                break

    def heapify_down(self, i):

        n = len(self.heap)

        while True:

            left = 2 * i + 1
            right = 2 * i + 2
            smallest = i

            if left < n and self.heap[left][0] < self.heap[smallest][0]:
                smallest = left

            if right < n and self.heap[right][0] < self.heap[smallest][0]:
                smallest = right

            if smallest == i:
                break

            self.swap(i, smallest)
            i = smallest

    def insert(self, priority, vertex):

        self.heap.append((priority, vertex))

        i = len(self.heap) - 1

        self.positions[vertex] = i

        self.heapify_up(i)

    def extract_min(self):

        if self.is_empty():
            return None

        minimum = self.heap[0]

        self.swap(0, len(self.heap) - 1)

        self.heap.pop()

        self.positions[minimum[1]] = -1

        if not self.is_empty():
            self.heapify_down(0)

        return minimum

    def decrease_key(self, vertex, new_priority):

        i = self.positions[vertex]

        if i == -1:
            return

        if new_priority < self.heap[i][0]:

            self.heap[i] = (new_priority, vertex)

            self.heapify_up(i)
