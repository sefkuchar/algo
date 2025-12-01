class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.head = 0
        self.tail = 0
        self.item_count = 0
        self.total = 0

    def enqueue(self, n):
        if self.item_count == self.size:
            self.resize(2 * self.size)
        self.queue[self.tail] = n
        self.tail = (self.tail + 1) % self.size
        self.item_count += 1
        self.total += n

    def dequeue(self):
        if self.item_count == 0:
            return None
        result = self.queue[self.head]
        self.queue[self.head] = None
        self.head = (self.head + 1) % self.size
        self.item_count -= 1
        self.total -= result
        return result

    def count(self):
        return self.item_count

    def avg(self):
        return self.total / self.item_count

    def resize(self, new_size):
        old_queue = self.queue
        self.queue = [None] * new_size
        self.total = 0 
        for i in range(self.item_count):
            self.queue[i] = old_queue[(self.head + i) % self.size]
            self.total += self.queue[i] 
        self.size = new_size
        self.head = 0
        self.tail = self.item_count
        print(f'Resized to {self.size} elements')
