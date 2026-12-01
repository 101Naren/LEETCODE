class Solution(object):
    def missingMultiple(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        num_set = set(nums)
        ans = k
        while ans in num_set:
            ans += k
        return ans
