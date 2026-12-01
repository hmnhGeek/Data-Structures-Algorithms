# Problem link - https://leetcode.com/problems/longest-common-prefix/description/
# Solution - https://www.youtube.com/watch?v=0sWShKIJoo4


class Solution:
    @staticmethod
    def get_lcp(strings):
        """
            Time complexity is O(n * m) and space complexity is O(1) where n is the min length of all the strings and
            there are m strings.
        """
        min_length = 1e6
        for i in range(len(strings)):
            if len(strings[i]) < min_length:
                min_length = len(strings[i])
        lcp = ""
        for i in range(min_length):
            character = None
            for j in range(len(strings)):
                if j == 0:
                    character = strings[j][i]
                    continue
                if strings[j][i] != character:
                    return lcp
            lcp += character
        return lcp


print(Solution.get_lcp(["flower", "flow", "flight"]))
print(Solution.get_lcp(["dog", "racecar", "car"]))
