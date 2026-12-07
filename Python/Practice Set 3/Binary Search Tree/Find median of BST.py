# Problem link - https://www.geeksforgeeks.org/dsa/find-median-bst-time-o1-space/


class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = self.parent = None
        self.height = self.size = self.diameter = 1


class BinarySearchTree:
    def __init__(self, *args):
        self.root = None
        self.diameter = 0
        for i in args:
            self.insert(i)

    def recalc_augmentation(self, parent):
        self.diameter = 0
        while parent is not None:
            left_size, left_height = parent.left.size if parent.left is not None else 0, parent.left.height if parent.left is not None else 0
            right_size, right_height = parent.right.size if parent.right is not None else 0, parent.right.height if parent.right is not None else 0
            parent.size = 1 + left_size + right_size
            parent.height = 1 + max(left_height, right_height)
            parent.diameter = 1 + left_height + right_height
            self.diameter = max(self.diameter, parent.diameter)
            parent = parent.parent

    def insert(self, x):
        node = Node(x)
        if self.root is None:
            self.root = node
            self.diameter = 1
            return
        self._insert(self.root, node)

    def _insert(self, start, node):
        if start is None or node is None:
            return
        if node.data >= start.data:
            if start.right is not None:
                self._insert(start.right, node)
                return
            start.right = node
            node.parent = start
            self.recalc_augmentation(start)
            return
        if start.left is not None:
            self._insert(start.left, node)
            return
        start.left = node
        node.parent = start
        self.recalc_augmentation(start)
        return

    def get_leftmost_leaf(self, node):
        if node is None:
            return
        while node.left is not None:
            node = node.left
        return node

    def get_rightmost_leaf(self, node):
        if node is None:
            return
        while node.right is not None:
            node = node.right
        return node

    def get_successor(self, node):
        if node is None:
            return
        if node.right is not None:
            return self.get_leftmost_leaf(node.right)
        parent = node.parent
        if parent is None:
            return
        while parent.left != node:
            node = node.parent
            parent = parent.parent
            if parent is None:
                return
        return parent

    def get_predecessor(self, node):
        if node is None:
            return
        if node.left is not None:
            return self.get_rightmost_leaf(node.left)
        parent = node.parent
        if parent is None:
            return
        while parent.right != node:
            node = node.parent
            parent = parent.parent
            if parent is None:
                return
        return parent

    def _delete(self, node):
        if node is None:
            return
        if node.left is None and node.right is None:
            parent = node.parent
            if parent is not None:
                if parent.left == node:
                    parent.left = None
                else:
                    parent.right = None
            else:
                self.root = None
                self.diameter = 0
            self.recalc_augmentation(parent)
            return
        if node.right is not None:
            successor = self.get_successor(node)
            successor.data, node.data = node.data, successor.data
            self._delete(successor)
            return
        predecessor = self.get_predecessor(node)
        predecessor.data, node.data = node.data, predecessor.data
        self._delete(predecessor)
        return

    def _get_node(self, start, x):
        if start is None or x is None:
            return
        if start.data == x:
            return start
        if x > start.data:
            return self._get_node(start.right, x)
        return self._get_node(start.left, x)

    def delete(self, x):
        self._delete(self._get_node(self.root, x))

    def _show(self, start):
        if start:
            self._show(start.left)
            print(f"Data = {start.data}{' (root)' if start == self.root else ''}, size = {start.size}, height = {start.height}, diameter = {start.diameter}")
            self._show(start.right)

    def show(self):
        self._show(self.root)
        print()


class Solution:
    @staticmethod
    def _get_num_nodes_in_bst(root, n):
        if root is not None:
            Solution._get_num_nodes_in_bst(root.left, n)
            n[0] += 1
            Solution._get_num_nodes_in_bst(root.right, n)

    @staticmethod
    def get_median(bst: BinarySearchTree):
        """
            Time complexity is O(n) and space complexity is O(log(n)).
        """

        n = [0]
        # This will take O(n) time and O(log(n)) space.
        Solution._get_num_nodes_in_bst(bst.root, n)
        n = n[0]
        counter = [0]
        median_terms = []

        # This will take O(n/2) time and O(log(n)) space.
        if n % 2 == 1:
            Solution._get_nodes_at_idx(bst.root, [n // 2], counter, median_terms)
            return median_terms[0]
        else:
            Solution._get_nodes_at_idx(bst.root, [(n // 2) - 1, n // 2], counter, median_terms)
            return (median_terms[0] + median_terms[1])/2

    @staticmethod
    def _get_nodes_at_idx(root, req, counter, median_terms):
        if root:
            Solution._get_nodes_at_idx(root.left, req, counter, median_terms)
            if counter[0] in req:
                median_terms.append(root.data)
            counter[0] += 1
            Solution._get_nodes_at_idx(root.right, req, counter, median_terms)


t = BinarySearchTree()
for i in [6, 3, 8, 1, 4, 7, 9]:
    t.insert(i)
print(Solution.get_median(t))

t = BinarySearchTree()
for i in [20, 8, 22, 4, 12, 10, 14]:
    t.insert(i)
print(Solution.get_median(t))

t = BinarySearchTree()
for i in [1, 2, 3, 4, 5]:
    t.insert(i)
print(Solution.get_median(t))

t = BinarySearchTree()
for i in [1, 2, 3, 4, 5, 6]:
    t.insert(i)
print(Solution.get_median(t))
