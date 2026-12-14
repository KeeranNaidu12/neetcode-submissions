class Solution:
    def firstUniqChar(self, s: str) -> int:
        counter = {}
        
        for i in range(len(s)):
            counter[s[i]] = counter.get(s[i],0) + 1
        
        for i in range(len(s)):
            if counter.get(s[i],0) == 1:
                return i
                
        return -1