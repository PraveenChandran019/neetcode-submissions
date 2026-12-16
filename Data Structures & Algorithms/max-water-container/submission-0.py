class Solution:
    def maxArea(self, heights: List[int]) -> int:
        right = len(heights) - 1
        left = 0
        result = 0

        while left < right:
            capacity = min(heights[right],heights[left]) * (right - left)
            result = max(capacity,result)
            if heights[left] > heights[right]:
                right-=1
            else:
                left +=1
        
        return result





        