class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return(0)

        numset = set(tuple(nums))        

        result = 0

        for i in numset:
            
            if i-1 not in numset:
                count = 1
                while (i+count) in numset:
                    count += 1

        result = max(result,count) 

        return result

