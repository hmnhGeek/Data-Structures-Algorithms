class KQueues:
    def __init__(self, n, k):
        self.num_queues = n // k
        self.front = {i: k * i for i in range(self.num_queues)}
        self.k = k
        self.n = n
        self.arr = [None] * n

    def is_full(self, qn):
        return self.k * (qn + 1) == self.front[qn]

    def is_empty(self, qn):
        return self.front[qn] == self.k * qn

    def enqueue(self, qn, x):
        if self.is_full(qn):
            print(f"{qn + 1} queue is full. Cannot insert {x}.")
            return
        self.arr[self.front[qn]] = x
        self.front[qn] += 1
        print(f"Inserted {x} in {qn + 1} queue. Array: {self.arr}")

    def dequeue(self, qn):
        if self.is_empty(qn):
            print(f"Nothing to remove, {qn + 1} queue is empty.")
            return
        item = self.arr[self.front[qn] - 1]
        self.front[qn] -= 1
        self.arr[self.front[qn]] = None
        return item

