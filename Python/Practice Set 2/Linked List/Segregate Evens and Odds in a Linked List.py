# Problem link - https://www.geeksforgeeks.org/problems/segregate-even-and-odd-nodes-in-a-linked-list5035/1


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = self.tail = None
        self.length = 0

    def push(self, x):
        node = Node(x)
        if self.length == 0:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.length += 1

    def build(self, *args):
        for i in args:
            self.push(i)

    def __str__(self):
        if self.length == 0:
            return "[]"
        curr = self.head
        result = "["
        while curr != self.tail:
            result += f"{curr.data}, "
            curr = curr.next
        result += f"{self.tail.data}]"
        return result


class Solution:
    @staticmethod
    def segregate(linked_list: LinkedList):
        dummy_even = temp_even = Node(None)
        dummy_odd = temp_odd = Node(None)
        curr = linked_list.head
        while curr is not None:
            next_curr = curr.next
            if curr.data % 2 == 0:
                temp_even.next = curr
                temp_even = temp_even.next
                temp_even.next = None
            else:
                temp_odd.next = curr
                temp_odd = temp_odd.next
                temp_odd.next = None
            curr = next_curr

        if dummy_even == temp_even and dummy_odd == temp_odd:
            return
        elif dummy_even == temp_even:
            linked_list.head = dummy_odd.next
            linked_list.tail = temp_odd
        elif dummy_odd == temp_odd:
            linked_list.head = dummy_even.next
            linked_list.tail = temp_even
        else:
            temp_even.next = dummy_odd.next
            linked_list.head = dummy_even.next
            linked_list.tail = temp_odd


if __name__ == "__main__":
    l = LinkedList()
    for i in [17, 15, 8, 9, 2, 4, 6]:
        l.push(i)

    print(l)
    Solution.segregate(l)
    print(l)

    print()

    l = LinkedList()
    for i in [1, 3, 5, 7]:
        l.push(i)

    print(l)
    Solution.segregate(l)
    print(l)

    print()

    l = LinkedList()
    for i in [2, 1, 4, 8, 6, 8, 93, 94, 0]:
        l.push(i)

    print(l)
    Solution.segregate(l)
    print(l)
