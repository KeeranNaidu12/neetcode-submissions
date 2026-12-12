class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count = {}
        for i in range(len(magazine)):
            count[magazine[i]] = count.get(magazine[i],0) +1
        
        for i in range(len(ransomNote)):
            if count.get(ransomNote[i],0) == 0:
                return False
            else:
                count[ransomNote[i]] -= 1

        return True
        

            