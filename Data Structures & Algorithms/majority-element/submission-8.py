class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        major = nums[0]
        freq = {}

        major, maxCount = 0,0
        for n in nums:
            freq[n] = freq.get(n,0) + 1
            if freq[n] > maxCount:
                major = n
                maxCount = freq[n]
        return major