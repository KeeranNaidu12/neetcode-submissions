class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numSet = {}
        for i,num in enumerate(nums):
            complement = target - num
            if complement in numSet:
                return [numSet[complement],i]
            numSet[num] = i
