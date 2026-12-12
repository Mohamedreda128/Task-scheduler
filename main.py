class TaskScheduler:
def init(self):
self.heap = []

def insert(self, priority, task):
    self.heap.append((priority, task))
    self._heapify_up(len(self.heap) - 1)

def extract_max(self):
    if not self.heap:
        return None

    if len(self.heap) == 1:
        return self.heap.pop()

    maximum = self.heap[0]
    self.heap[0] = self.heap.pop()
    self._heapify_down(0)

    return maximum

def _heapify_up(self, index):
    while index > 0:
        parent = (index - 1) // 2

        if self.heap[index][0] <= self.heap[parent][0]:
            break

        self.heap[index], self.heap[parent] = (
            self.heap[parent],
            self.heap[index]
        )

        index = parent

def _heapify_down(self, index):
    size = len(self.heap)

    while True:
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if (
            left < size and
            self.heap[left][0] > self.heap[largest][0]
        ):
            largest = left

        if (
            right < size and
            self.heap[right][0] > self.heap[largest][0]
        ):
            largest = right

        if largest == index:
            break

        self.heap[index], self.heap[largest] = (
            self.heap[largest],
            self.heap[index]
        )

        index = largest

def display(self):
    print(self.heap)
scheduler = TaskScheduler()

scheduler.insert(3, "Open Browser")
scheduler.insert(8, "Run Backup")
scheduler.insert(5, "Send Email")
scheduler.insert(10, "System Update")
scheduler.insert(2, "Clean Files")

print("Tasks in Max-Heap:")
scheduler.display()

print("\nExtracting tasks by priority:")

while scheduler.heap:
priority, task = scheduler.extract_max()
print(f"Priority: {priority}, Task: {task}")
