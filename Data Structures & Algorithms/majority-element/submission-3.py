class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cur_el = nums[0]
        count = 1
        for i in range(1,len(nums)):
            if count == 0:
                cur_el = nums[i]
                count += 1
            elif nums[i] == cur_el:
                count += 1
            else:
                count -= 1
            # if count == 0:
            #     cur_el = nums[i]
        return cur_el
        
        