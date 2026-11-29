class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #b = set(nums)
        if len(set(nums)) == len(nums):
            return False
        else:
            return True
        