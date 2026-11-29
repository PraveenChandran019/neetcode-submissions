class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_d = {}
        for i in range(len(nums)):
            required =  target - nums[i]
            if required in nums_d:
                return([nums_d[required],i])

            nums_d[nums[i]] = i
