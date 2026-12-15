class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:

        charC = {}
        for i in range(len(chars)):
            charC[chars[i]] = charC.get(chars[i],0) + 1
        
        total = 0
        for word in words:
            wordCount = {}
            for c in word:
                wordCount[c] = wordCount.get(c,0) +1
        
            good = True
            for letter in wordCount:
                if wordCount[letter] > charC.get(letter,0):
                    good = False
                    break
            if good:
                total += len(word)
        
        return total