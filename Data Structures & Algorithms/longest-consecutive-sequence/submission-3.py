class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        start = 0
        end = start + 1
        s = sorted(list(set(nums)))
        count = 1
        d = []

        if len(nums) == 1:
            return 1
        for i in range(len(s)-1):
            if s[start]+1 == s[end]:
                count +=1
                if end == len(s)-1:
                    d.append(count)
                    break
            else:
                d.append(count)
                count = 1
            start +=1
            end += 1
        
        if d:
            return max(d)
        else:
            return 0
        





        