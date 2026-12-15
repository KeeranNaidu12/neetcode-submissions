class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        value = 1
        for i in range(1,len(nums)):
            if nums[i] != nums[i-1]:
                nums[value] = nums[i]
                value += 1
        return value