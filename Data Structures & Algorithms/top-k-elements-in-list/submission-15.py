class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {}
        for num in nums:
            if num in hmap:
                hmap[num] += 1
            else:
                hmap[num] = 1
        s_hmap = dict(sorted(hmap.items(),key = lambda x : x[1],reverse = True))
        #print(type(s_hmap),s_hmap.keys())
        return list(s_hmap.keys())[:k]
        