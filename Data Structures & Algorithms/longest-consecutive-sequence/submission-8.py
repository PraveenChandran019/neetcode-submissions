class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums2 = list(set(tuple(nums)))  

        count = 1
        count_result = []
        for i in range(len(nums2)-1):
            if nums2:
                if nums2[i] == nums2[i+1] -1:
                    count +=1
                else:
                    count_result.append(count)
                    count = 1
            else:
                count = 0
                
        count_result.append(count)
        return(max(count_result,default = 0))
        #return(nums2)







        