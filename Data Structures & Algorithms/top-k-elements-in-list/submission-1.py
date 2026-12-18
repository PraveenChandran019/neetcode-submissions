class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        a = {}
        for i in nums:
            a[i] = 1 + a.get(i,0)

        buckets = [[] for i in range(len(nums)+1)]

        for i in a:
            buckets[a[i]].append(i)

        result = []

        for i in buckets:
            for j in i:
                result.append(j)

        return(result[-k:])

        