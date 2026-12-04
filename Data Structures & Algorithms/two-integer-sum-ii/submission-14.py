class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}
        for i in range(len(nums)):
            if target - nums[i] in store:
                return [store[target - nums[i]]+1,i+1] 
            else:
                store[nums[i]] = i
        return []
        