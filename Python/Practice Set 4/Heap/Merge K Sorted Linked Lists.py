# Problem link - https://www.geeksforgeeks.org/problems/merge-k-sorted-linked-lists/1


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def __lt__(self, other):
        return self.data < other.data

    def __gt__(self, other):
        return self.data > other.data


class LinkedList:
    def __init__(self, *args):
        self.head = self.tail = None
        self.length = 0
        for i in args:
            self._push(i)

    def is_empty(self):
        return self.length == 0

    def _push(self, x):
        node = Node(x)
        if self.is_empty():
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.length += 1

    def __str__(self):
        if self.is_empty():
            return "[]"
        curr = self.head
        result = "["
        while curr != self.tail:
            result += f"{curr.data}, "
            curr = curr.next
        result += f"{self.tail.data}]"
        return result


class MinHeap:
    def __init__(self):
        self.heap = []

    def is_empty(self):
        return len(self.heap) == 0

    def get_lci(self, pi):
        ci = 2*pi + 1
        return ci if ci in range(len(self.heap)) else None

    def get_rci(self, pi):
        ci = 2*pi + 2
        return ci if ci in range(len(self.heap)) else None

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
        min_child_index = lci
        if self.heap[rci] < self.heap[min_child_index]:
            min_child_index = rci
        return min_child_index

    def min_heapify_up(self, start_index):
        if start_index == 0:
            return
        pi = self.get_pi(start_index)
        lci, rci = self.get_lci(pi), self.get_rci(pi)
        mci = self.get_min_child_index(lci, rci)
        if mci is not None:
            if self.heap[pi] > self.heap[mci]:
                self.heap[pi], self.heap[mci] = self.heap[mci], self.heap[pi]
            self.min_heapify_up(pi)

    def min_heapify_down(self, pi):
        lci, rci = self.get_lci(pi), self.get_rci(pi)
        mci = self.get_min_child_index(lci, rci)
        if mci is not None:
            if self.heap[pi] > self.heap[mci]:
                self.heap[pi], self.heap[mci] = self.heap[mci], self.heap[pi]
            self.min_heapify_down(mci)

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


class Solution:
    @staticmethod
    def merge_k_sorted_linked_lists(linked_lists: LinkedList) -> LinkedList:
        """
            Time complexity is O({n + k} * log(k)) and space complexity is O(k).
        """
        dummy = Node(None)
        temp = dummy
        pq = MinHeap()
        Solution._init_heap(linked_lists, pq)
        length = 0
        while not pq.is_empty():
            node = pq.pop()
            length += 1
            next_node = node.next
            temp.next = node
            temp = node
            node.next = None
            if next_node is not None:
                pq.insert(next_node)
        result = LinkedList()
        result.head = dummy.next
        result.tail = temp
        result.length = length
        return result

    @staticmethod
    def _init_heap(linked_lists, pq):
        curr = linked_lists.head
        while curr is not None:
            pq.insert(curr.data.head)
            curr = curr.next


# Example 1
l1 = LinkedList(1, 2, 3)
l2 = LinkedList(4, 5)
l3 = LinkedList(5, 6)
l4 = LinkedList(7, 8)

linked_lists = LinkedList(l1, l2, l3, l4)
merged = Solution.merge_k_sorted_linked_lists(linked_lists)
print(merged)


# Example 2
l1 = LinkedList(1, 3)
l2 = LinkedList(4, 5, 6)
l3 = LinkedList(8)

linked_lists = LinkedList(l1, l2, l3)
merged = Solution.merge_k_sorted_linked_lists(linked_lists)
print(merged)


# Example 3
l1 = LinkedList(1, 3, 7)
l2 = LinkedList(2, 4, 8)
l3 = LinkedList(9)

linked_lists = LinkedList(l1, l2, l3)
merged = Solution.merge_k_sorted_linked_lists(linked_lists)
print(merged)
