class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = [[] for i in range(len(nums)+1)]
        store = {}
        for num in nums:
            if num in store:
                store[num] += 1
            else:
                store[num] = 1
            
        for key in store:
            count[store[key]].append(key)
        ans = []
        for i in range(len(nums),-1,-1):
            if len(count[i]) <= k:
                ans.extend(count[i])
                k -= len(count[i])
            else:
                ans.extend(count[i][:k])
                k = 0
            if k == 0:
                return ans
        return []