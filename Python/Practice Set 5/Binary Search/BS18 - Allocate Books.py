# Problem link - https://www.geeksforgeeks.org/problems/allocate-minimum-number-of-pages0937/1
# Solution - https://www.youtube.com/watch?v=Z0hwjftStI4&list=PLgUwDviBIf0pMFMWuuvDNMAkoQFi-h0ZF&index=19


class Solution:
    @staticmethod
    def allocate(pages, students):
        if students <= 0 or students > len(pages):
            return
        low = max(pages)
        high = sum(pages)
        while low <= high:
            mid = int(low + (high - low)/2)
            num_students = Solution._find_allocated_students(pages, mid)
            if num_students <= students:
                high = mid - 1
            else:
                low = mid + 1
        return low

    @staticmethod
    def _find_allocated_students(pages, mid):
        students = 0
        pages_used = pages[0]
        for i in range(1, len(pages)):
            pages_used += pages[i]
            if pages_used > mid:
                students += 1
                pages_used = pages[i]
        if pages_used > 0:
            students += 1
            pages_used = 0
        return students


print(Solution.allocate([25, 46, 28, 49, 24], 4))
print(Solution.allocate([12, 34, 67, 90], 2))
print(Solution.allocate([15, 17, 20], 5))
print(Solution.allocate([22, 23, 67], 1))
print(Solution.allocate([15, 17, 20], 2))