# Problem link - https://leetcode.com/problems/binary-subarrays-with-sum/
# Solution - https://www.youtube.com/watch?v=XnMdNUkX6VM&list=PLgUwDviBIf0q7vrFA_HEWcqRqMpCXzYAL&index=9


class Solution:
    @staticmethod
    def _get_count_less_than_equal_to(arr, goal):
        if goal < 0:
            return 0
        left = right = _sum = count = 0
        n = len(arr)
        while right < n:
            _sum += arr[right]
            while _sum > goal:
                _sum -= arr[left]
                left += 1
            if _sum <= goal:
                count += (right - left + 1)
            right += 1
        return count

    @staticmethod
    def bin_subarray_count(arr, goal):
        # Time complexity is O(n) and space complexity is O(1).
        return Solution._get_count_less_than_equal_to(arr, goal) - Solution._get_count_less_than_equal_to(arr, goal - 1)


print(Solution.bin_subarray_count([1, 0, 1, 0, 1], 2))
print(Solution.bin_subarray_count([0, 0, 0, 0, 0], 0))
print(Solution.bin_subarray_count([1, 0, 1, 1, 0, 1], 2))
print(Solution.bin_subarray_count([1, 1, 0, 1, 1], 5))
print(Solution.bin_subarray_count([1, 0, 1, 1, 1, 0, 1], 3))
