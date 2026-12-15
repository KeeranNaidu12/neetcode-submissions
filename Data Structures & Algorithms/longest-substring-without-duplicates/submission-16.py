class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        l = 0
        lSet = set()
        for r in range(len(s)):
            while s[r] in lSet:
                lSet.remove(s[l])
                l += 1
            lSet.add(s[r])
            length = max(length,r-l+1)
        return length
  
            

