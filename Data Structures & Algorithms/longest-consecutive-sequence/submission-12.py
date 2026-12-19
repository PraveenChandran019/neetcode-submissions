class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return(0)

        nums2 = set(tuple(nums))          

        count = 1
        count_result = []

        for i in nums2:
            if i+1 in nums2:
                count +=1
            else:
                count_result.append(count)
                count = 1

        count_result.append(count)

        return(max(count_result,default = 0))
