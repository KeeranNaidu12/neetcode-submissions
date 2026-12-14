class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        window = 0
        l = 0
        minV = float('inf')

        for r in range(len(nums)):
            window += nums[r]

            while window >= target:
                minV = min(minV, r - l + 1)
                window -= nums[l]
                l += 1

        return 0 if minV == float('inf') else minV