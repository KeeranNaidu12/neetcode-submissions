class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        output = [0] * len(temperatures)
        stack = []

        for currentDay in range(len(temperatures)):
            while stack and temperatures[currentDay] > temperatures[stack[-1]]:
                prev = stack.pop()
                output[prev] = (currentDay - prev)
            stack.append(currentDay)
        
        return output

