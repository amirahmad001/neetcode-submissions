class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        store = {}
        for num in nums:
            if num in store:
                store[num] += 1
                if store[num] > len(nums)/2 :
                    return num
            else:
                store[num] = 1
        return nums[0]
        