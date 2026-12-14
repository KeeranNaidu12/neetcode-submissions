class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res = []
        set1 = set(nums1)
        i = 0

        while i < len(nums2):
            if nums2[i] in set1:
                res.append(nums2[i])
                set1.remove(nums2[i])
            i += 1
        return res
            
