# Problem link - https://www.geeksforgeeks.org/dsa/maximum-sum-nodes-binary-tree-no-two-adjacent/


class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None


def recursive():
    class Solution:
        @staticmethod
        def get_max_non_adj_sum(root: Node) -> int:
            """
                Time complexity is exponential and space complexity is O(h).
            """
            incl_root = Solution._solve(root, True)
            excl_root = Solution._solve(root, False)
            return max(incl_root, excl_root)

        @staticmethod
        def _solve(root: Node, include: bool) -> int:
            if root is None:
                return 0
            if not include:
                left_sum = max(Solution._solve(root.left, True), Solution._solve(root.left, False))
                right_sum = max(Solution._solve(root.right, True), Solution._solve(root.right, False))
                return left_sum + right_sum
            else:
                return root.data + Solution._solve(root.left, False) + Solution._solve(root.right, False)


    def example1():
        one, two, three, one1, four, five = Node(1), Node(2), Node(3), Node(1), Node(4), Node(5)
        one.left = two
        two.left = one1
        three.left = four

        one.right = three
        three.right = five

        print(Solution.get_max_non_adj_sum(one))


    def example2():
        one, two, three, one1, one2, four, five = Node(1), Node(2), Node(3), Node(1), Node(1), Node(4), Node(5)
        one.left = two
        two.left = one1
        three.left = four

        one.right = three
        three.right = five
        two.right = one2

        print(Solution.get_max_non_adj_sum(one))


    def example3():
        two, six, eight, zero, nine1, nine2, seven = Node(2), Node(6), Node(8), Node(0), Node(9), Node(9), Node(7)

        two.left = zero
        eight.left = seven

        two.right = six
        six.right = eight
        eight.right = nine1
        nine1.right = nine2

        print(Solution.get_max_non_adj_sum(two))


    def example4():
        eight, hundered, mfive, thone, eione, sixsix, eifive, mten = Node(8), Node(100), Node(-5), Node(31), Node(81), Node(66), Node(85), Node(-10)

        eight.left = hundered
        hundered.left = thone
        sixsix.left = eifive

        eight.right = mfive
        mfive.right = sixsix
        sixsix.right = mten
        hundered.right = eione

        print(Solution.get_max_non_adj_sum(eight))

    def example5():
        fourtyone = Node(41)
        m100 = Node(-100)
        twtytwo = Node(22)
        sixteen = Node(16)
        fiftyfive = Node(55)
        m15 = Node(-15)
        ninetytwo = Node(92)
        fourty = Node(40)
        fifty = Node(50)

        fourtyone.left = m100
        m100.left = sixteen
        twtytwo.left = m15
        m15.left = fifty

        fourtyone.right = twtytwo
        twtytwo.right = ninetytwo
        m100.right = fiftyfive
        sixteen.right = fourty

        print(Solution.get_max_non_adj_sum(fourtyone))


    print("Example 1")
    example1()

    print()
    print("Example 2")
    example2()

    print()
    print("Example 3")
    example3()

    print()
    print("Example 4")
    example4()

    print()
    print("Example 5")
    example5()


def memoized():
    class Solution:
        @staticmethod
        def get_max_non_adj_sum(root: Node) -> int:
            """
                Time complexity is O(n) and space complexity is O(n).
            """
            dp = {root: {True: None, False: None}}
            incl_root = Solution._solve(root, True, dp)
            excl_root = Solution._solve(root, False, dp)
            return max(incl_root, excl_root)

        @staticmethod
        def _solve(root: Node, include: bool, dp) -> int:
            if root is None:
                return 0
            if root not in dp:
                dp.update({root: {True: None, False: None}})
            elif dp[root][include] is not None:
                print("Found overlapping sub-problem")
                return dp[root][include]
            if not include:
                left_sum = max(Solution._solve(root.left, True, dp), Solution._solve(root.left, False, dp))
                right_sum = max(Solution._solve(root.right, True, dp), Solution._solve(root.right, False, dp))
                dp[root][include] = left_sum + right_sum
            else:
                dp[root][include] = root.data + Solution._solve(root.left, False, dp) + Solution._solve(root.right, False, dp)
            return dp[root][include]


    def example1():
        one, two, three, one1, four, five = Node(1), Node(2), Node(3), Node(1), Node(4), Node(5)
        one.left = two
        two.left = one1
        three.left = four

        one.right = three
        three.right = five

        print(Solution.get_max_non_adj_sum(one))


    def example2():
        one, two, three, one1, one2, four, five = Node(1), Node(2), Node(3), Node(1), Node(1), Node(4), Node(5)
        one.left = two
        two.left = one1
        three.left = four

        one.right = three
        three.right = five
        two.right = one2

        print(Solution.get_max_non_adj_sum(one))


    def example3():
        two, six, eight, zero, nine1, nine2, seven = Node(2), Node(6), Node(8), Node(0), Node(9), Node(9), Node(7)

        two.left = zero
        eight.left = seven

        two.right = six
        six.right = eight
        eight.right = nine1
        nine1.right = nine2

        print(Solution.get_max_non_adj_sum(two))


    def example4():
        eight, hundered, mfive, thone, eione, sixsix, eifive, mten = Node(8), Node(100), Node(-5), Node(31), Node(81), Node(66), Node(85), Node(-10)

        eight.left = hundered
        hundered.left = thone
        sixsix.left = eifive

        eight.right = mfive
        mfive.right = sixsix
        sixsix.right = mten
        hundered.right = eione

        print(Solution.get_max_non_adj_sum(eight))

    def example5():
        fourtyone = Node(41)
        m100 = Node(-100)
        twtytwo = Node(22)
        sixteen = Node(16)
        fiftyfive = Node(55)
        m15 = Node(-15)
        ninetytwo = Node(92)
        fourty = Node(40)
        fifty = Node(50)

        fourtyone.left = m100
        m100.left = sixteen
        twtytwo.left = m15
        m15.left = fifty

        fourtyone.right = twtytwo
        twtytwo.right = ninetytwo
        m100.right = fiftyfive
        sixteen.right = fourty

        print(Solution.get_max_non_adj_sum(fourtyone))


    print("Example 1")
    example1()

    print()
    print("Example 2")
    example2()

    print()
    print("Example 3")
    example3()

    print()
    print("Example 4")
    example4()

    print()
    print("Example 5")
    example5()


recursive()
print()
memoized()