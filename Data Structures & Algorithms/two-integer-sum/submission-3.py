class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        start = 0
        end = len(nums)-1
        a = sorted(nums)

        while start < end:
            if a[start] + a[end] == target:
                c = [a[start], a[end]]
                break
            elif a[start] + a[end] > target:
                end -= 1
            else:
                start += 1
        else:
            return []

        d = []

        for i in range(len(nums)):
            if nums[i] == c[0] or nums[i] == c[1]:
                d.append(i)

            if len(d) == 2:
                break

        return d