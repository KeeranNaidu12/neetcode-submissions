class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = {0: 1}     # running sum → how many times it has appeared
        total = 0          # running sum
        res = 0

        for n in nums:
            total += n
            res += count.get(total - k, 0)          # earlier sums that leave exactly k in between
            count[total] = count.get(total, 0) + 1  # record this running sum

        return res