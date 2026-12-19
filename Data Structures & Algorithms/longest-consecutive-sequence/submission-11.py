class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return(0)

        nums2 = list(set(tuple(nums)))  
        buckets = [[] for i in range(max(nums2)+1)]

        for i in nums2:
            buckets[i].append(i)

        result = []
        for i in buckets:
            for j in i:
                result.append(j)
        

        count = 1
        count_result = []

        for i in range(len(result)-1):
            #count = 1
            if result[i] == result[i+1] -1 :
                count +=1
            else:
                count_result.append(count)
                count = 1
        count_result.append(count)
        
        return(max(count_result,default = 0))
        #return(nums2)