class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        charC = {}
        for char in chars:
            charC[char] = charC.get(char,0) + 1
        
        total = 0
        for word in words:
            wordCount = {}
            for c in word:
                wordCount[c] = wordCount.get(c,0) + 1
            complete = True
            for letter in wordCount:
                if wordCount[letter] > charC.get(letter,0):
                    complete = False
                    break
            if complete:
                total += len(word)
        return total


                

