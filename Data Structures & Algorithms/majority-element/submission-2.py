class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        el = nums[0]
        count = 0
        for num in nums:
            if count == 0:
                el = num
                count = 1
            elif num == el:
                count += 1
            else:
                count -= 1
        count1 = 0
        for num in nums:
            if num == el:
                count1 += 1
        
        return el if count1 > len(nums)/2 else -1
            

        