# Problem link - https://www.geeksforgeeks.org/dsa/efficiently-implement-k-queues-single-array/


class KQueues:
    def __init__(self, k, n):
        self.num_queues = k
        self.queue_size = n // k
        self.front = {i: self.queue_size * i for i in range(k)}
        self.k = k
        self.n = n
        self.arr = [None] * n

    def is_full(self, qn):
        return self.queue_size * (qn + 1) == self.front[qn]

    def is_empty(self, qn):
        return self.front[qn] == self.queue_size * qn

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
        print(f"Removed {item} in {qn + 1} queue. Array: {self.arr}")
        return item


# Example 1
n = 10
k = 3
queues = KQueues(k, n)

queues.enqueue(0, 10)
queues.enqueue(1, 20)
queues.enqueue(0, 30)
queues.enqueue(2, 40)

print(queues.dequeue(0))
print(queues.dequeue(1))
print(queues.dequeue(2))
print(queues.dequeue(0))
print(queues.dequeue(0))

print()
print()

# Example 2
n = 9
k = 4
queues = KQueues(k, n)

queues.enqueue(0, 10)
queues.enqueue(0, 20)
queues.enqueue(0, 30)
queues.enqueue(3, 100)
queues.enqueue(1, -10)
queues.enqueue(2, -20)
queues.enqueue(2, -30)
queues.enqueue(2, -40)

print(queues.dequeue(0))
print(queues.dequeue(0))
print(queues.dequeue(0))
print(queues.dequeue(3))
print(queues.dequeue(2))
