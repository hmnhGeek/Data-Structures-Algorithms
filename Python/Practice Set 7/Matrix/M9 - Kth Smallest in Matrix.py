# Problem link - https://www.geeksforgeeks.org/problems/kth-element-in-matrix/1


class MinHeap:
    def __init__(self):
        self.heap = []

    def is_empty(self):
        return len(self.heap) == 0

    def get_lci(self, pi):
        lci = 2*pi + 1
        return lci if lci in range(len(self.heap)) else None

    def get_rci(self, pi):
        rci = 2 * pi + 2
        return rci if rci in range(len(self.heap)) else None

    def get_pi(self, ci):
        if ci == 0:
            return
        pi = int((ci - 1)/2)
        return pi if pi in range(len(self.heap)) else None

    def get_min_child_index(self, lci, rci):
        if lci is None and rci is None:
            return
        if lci is None:
            return rci
        if rci is None:
            return lci
        mci = lci
        if self.heap[rci] < self.heap[mci]:
            mci = rci
        return mci

    def min_heapify_up(self, start_index):
        if start_index == 0:
            return
        pi = self.get_pi(start_index)
        lci, rci = self.get_lci(pi), self.get_rci(pi)
        min_child_index = self.get_min_child_index(lci, rci)
        if min_child_index is not None:
            if self.heap[pi] > self.heap[min_child_index]:
                self.heap[pi], self.heap[min_child_index] = self.heap[min_child_index], self.heap[pi]
            self.min_heapify_up(pi)

    def min_heapify_down(self, pi):
        lci, rci = self.get_lci(pi), self.get_rci(pi)
        min_child_index = self.get_min_child_index(lci, rci)
        if min_child_index is not None:
            if self.heap[pi] > self.heap[min_child_index]:
                self.heap[pi], self.heap[min_child_index] = self.heap[min_child_index], self.heap[pi]
            self.min_heapify_down(min_child_index)

    def insert(self, x):
        self.heap.append(x)
        self.min_heapify_up(len(self.heap) - 1)

    def pop(self):
        if self.is_empty():
            return
        item = self.heap[0]
        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
        del self.heap[-1]
        self.min_heapify_down(0)
        return item


class HeapElement:
    def __init__(self, data, i, j):
        self.data = data
        self.i = i
        self.j = j

    def __lt__(self, other):
        return self.data < other.data

    def __gt__(self, other):
        return self.data > other.data


class Solution:
    @staticmethod
    def get_kth_smallest(mtx, k):
        """
            Overall time complexity is O({n + k} * log(n)) time and overall space complexity is O(n).
        """
        if k <= 0:
            return
        pq = MinHeap()
        Solution._init_min_heap(mtx, pq)
        counter = k
        while not pq.is_empty():
            element = pq.pop()
            data, i, j = element.data, element.i, element.j
            counter -= 1
            if counter == 0:
                return data
            if 0 <= j + 1 < len(mtx[0]):
                pq.insert(HeapElement(mtx[i][j + 1], i, j + 1))
        return -1

    @staticmethod
    def _init_min_heap(mtx, pq):
        n, m = len(mtx), len(mtx[0])
        for i in range(n):
            pq.insert(HeapElement(mtx[i][0], i, 0))


print(
    Solution.get_kth_smallest(
        [[16, 28, 60, 64],
         [22, 41, 63, 91],
         [27, 50, 87, 93],
         [36, 78, 87, 94]],
        3
    )
)

print(
    Solution.get_kth_smallest(
        [[10, 20, 30, 40],
         [15, 25, 35, 45],
         [24, 29, 37, 48],
         [32, 33, 39, 50]], 7
    )
)