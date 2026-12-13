# Problem link - https://www.naukri.com/code360/problems/cost-to-cut-a-chocolate_3208460?source=youtube&campaign=striver_dp_videos
# Solution - https://www.youtube.com/watch?v=xwomavsC86c&list=PLgUwDviBIf0qUlt5H_kiKYaNSqJ81PMMY&index=51


def recursive():
    """
        Time complexity is exponential and space complexity is O(n).
    """
    def min_cost_to_cut_stick(cuts, full_length):
        rod = [0,] + cuts + [full_length,]
        rod.sort()
        return solve(rod, 1, len(rod) - 2)

    def solve(rod, i, j):
        if i > j:
            return 0
        min_cost = 1e6
        for k in range(i, j + 1):
            cost = (rod[j + 1] - rod[i - 1]) + solve(rod, i, k - 1) + solve(rod, k + 1, j)
            min_cost = min(min_cost, cost)
        return min_cost

    print(min_cost_to_cut_stick([1, 3, 4, 5], 7))
    print(min_cost_to_cut_stick([1, 3], 4))
    print(min_cost_to_cut_stick([1, 3, 4], 5))
    print(min_cost_to_cut_stick([1, 3, 4, 7], 10))
    print(min_cost_to_cut_stick([1, 3], 10))
    print(min_cost_to_cut_stick([5, 6, 1, 4, 2], 9))


def memoized():
    """
        Time complexity is O(n^3) and space complexity is O(n + n^2).
    """
    def min_cost_to_cut_stick(cuts, full_length):
        rod = [0,] + cuts + [full_length,]
        rod.sort()
        dp = {i: {j: None for j in range(1, len(rod) - 1)} for i in range(1, len(rod) - 1)}
        return solve(rod, 1, len(rod) - 2, dp)

    def solve(rod, i, j, dp):
        if i > j:
            return 0
        if dp[i][j] is not None:
            return dp[i][j]
        min_cost = 1e6
        for k in range(i, j + 1):
            cost = (rod[j + 1] - rod[i - 1]) + solve(rod, i, k - 1, dp) + solve(rod, k + 1, j, dp)
            min_cost = min(min_cost, cost)
        dp[i][j] = min_cost
        return dp[i][j]

    print(min_cost_to_cut_stick([1, 3, 4, 5], 7))
    print(min_cost_to_cut_stick([1, 3], 4))
    print(min_cost_to_cut_stick([1, 3, 4], 5))
    print(min_cost_to_cut_stick([1, 3, 4, 7], 10))
    print(min_cost_to_cut_stick([1, 3], 10))
    print(min_cost_to_cut_stick([5, 6, 1, 4, 2], 9))


def tabulation():
    """
        Time complexity is O(n^3) and space complexity is O(n^2).
    """
    def min_cost_to_cut_stick(cuts, full_length):
        rod = [0,] + cuts + [full_length,]
        rod.sort()
        n = len(rod)
        dp = {i: {j: 0 if i > j else 1e6 for j in range(n)} for i in range(n)}
        for i in range(n - 2, 0, -1):
            for j in range(1, n - 1):
                if i > j:
                    dp[i][j] = 0
                    continue
                min_cost = 1e6
                for k in range(i, j + 1):
                    cost = (rod[j + 1] - rod[i - 1]) + dp[i][k - 1] + dp[k + 1][j]
                    min_cost = min(min_cost, cost)
                dp[i][j] = min_cost
        return dp[1][n - 2]

    print(min_cost_to_cut_stick([1, 3, 4, 5], 7))
    print(min_cost_to_cut_stick([1, 3], 4))
    print(min_cost_to_cut_stick([1, 3, 4], 5))
    print(min_cost_to_cut_stick([1, 3, 4, 7], 10))
    print(min_cost_to_cut_stick([1, 3], 10))
    print(min_cost_to_cut_stick([5, 6, 1, 4, 2], 9))


recursive()
print()
memoized()
print()
tabulation()
print()
