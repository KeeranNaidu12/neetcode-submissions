class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        values = set()
        maximum = 0
        l = 0
        for r in range(len(s)):
            while s[r] in values:
                values.remove(s[l])
                l += 1
            values.add(s[r])
            maximum = max(maximum, r - l + 1)
        return maximum
