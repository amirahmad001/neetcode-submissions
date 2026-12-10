class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            #find left
            l_sum = 0
            for l in range(i):
                l_sum += nums[l]
            
            #find right sum
            r_sum = 0
            for r in range(i+1,len(nums)):
                r_sum += nums[r]
            
            if l_sum == r_sum:
                return i
        return -1
        