# Problem link - https://www.geeksforgeeks.org/problems/aggressive-cows/0
# Solution - https://www.youtube.com/watch?v=R_Mfw4ew-Vo&list=PLgUwDviBIf0pMFMWuuvDNMAkoQFi-h0ZF&index=18


class QuickSort:
    @staticmethod
    def sort(arr):
        n = len(arr)
        QuickSort._sort(arr, 0, n - 1)

    @staticmethod
    def _sort(arr, low, high):
        if low >= high:
            return
        partition_index = QuickSort._get_part_idx(arr, low, high)
        QuickSort._sort(arr, low, partition_index - 1)
        QuickSort._sort(arr, partition_index + 1, high)

    @staticmethod
    def _get_part_idx(arr, low, high):
        pivot = arr[low]
        i, j = low, high
        while i < j:
            while arr[i] <= pivot and i <= high - 1:
                i += 1
            while arr[j] > pivot and j >= low + 1:
                j -= 1
            if i < j:
                arr[i], arr[j] = arr[j], arr[i]
        arr[j], arr[low] = arr[low], arr[j]
        return j


class Solution:
    @staticmethod
    def aggressive_cows(arr, cows):
        if cows <= 0:
            return
        QuickSort.sort(arr)
        low, high = 0, max(arr)
        while low <= high:
            mid = int(low + (high - low)/2)
            cows_placed = Solution._is_possible(arr, mid)
            if cows_placed < cows:
                high = mid - 1
            else:
                low = mid + 1
        return high

    @staticmethod
    def _is_possible(arr, mid):
        placed = 1
        last_idx_placed_at = 0
        for i in range(1, len(arr)):
            if arr[i] - arr[last_idx_placed_at] >= mid:
                placed += 1
                last_idx_placed_at = i
        return placed


print(Solution.aggressive_cows([0, 3, 4, 7, 9, 10], 4))
print(Solution.aggressive_cows([1, 2, 3], 2))
print(Solution.aggressive_cows([4, 2, 1, 3, 6], 2))
print(Solution.aggressive_cows([1, 2, 4, 8, 9], 3))
print(Solution.aggressive_cows([10, 1, 2, 7, 5], 3))
print(Solution.aggressive_cows([2, 12, 11, 3, 26, 7], 5))
print(Solution.aggressive_cows([6, 7,  9, 11, 13, 15], 4))
