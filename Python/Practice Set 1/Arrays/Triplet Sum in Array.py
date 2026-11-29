# Problem link - https://www.geeksforgeeks.org/problems/triplet-sum-in-array-1587115621/1
# Solution - https://www.youtube.com/watch?v=DhFh8Kw7ymk


class MergeSort:
    @staticmethod
    def sort(arr):
        n = len(arr)
        MergeSort._sort(arr, 0, n - 1)

    @staticmethod
    def _sort(arr, low, high):
        if low >= high:
            return
        mid = int(low + (high - low)/2)
        MergeSort._sort(arr, low, mid)
        MergeSort._sort(arr, mid + 1, high)
        arr[low:high+1] = MergeSort._merge(arr, low, high)

    @staticmethod
    def _merge(arr, low, high):
        mid = int(low + (high - low)/2)
        left, right = arr[low:mid+1], arr[mid+1:high+1]
        i, j = 0, 0
        merged = []

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        while i < len(left):
            merged.append(left[i])
            i += 1

        while j < len(right):
            merged.append(right[j])
            j += 1

        return merged


class Solution:
    @staticmethod
    def get_triplet_sum(arr, target):
        """
            Time complexity is O(n*log(n) + n^2) and space complexity is O(1).
        """
        MergeSort.sort(arr)
        n = len(arr)
        result = []
        for i in range(n - 2):
            if i > 0 and arr[i - 1] == arr[i]:
                continue
            j, k = i + 1, n - 1
            while j < k:
                _sum = arr[i] + arr[j] + arr[k]
                if _sum == target:
                    result.append((arr[i], arr[j], arr[k]))
                    j += 1
                    k -= 1
                    while j < k and arr[j - 1] == arr[j]:
                        j += 1
                    while j < k and arr[k + 1] == arr[k]:
                        k -= 1
                elif _sum > target:
                    k -= 1
                else:
                    j += 1
        return result


print(Solution.get_triplet_sum([1, 4, 45, 6, 10, 8], 13))
print(Solution.get_triplet_sum([1, 2, 4, 3, 6, 7], 10))
print(Solution.get_triplet_sum([40, 20, 10, 3, 6, 7], 24))
print(Solution.get_triplet_sum([-1, 0, 1, 2, -1, -4], 0))
print(Solution.get_triplet_sum([0, 1, 1], 0))
print(Solution.get_triplet_sum([0, 0, 0], 0))
print(Solution.get_triplet_sum([-2, -2, -2, -1, -1, -1, 0, 0, 0, 2, 2, 2, 2], 0))
