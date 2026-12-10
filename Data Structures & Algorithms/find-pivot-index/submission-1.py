class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        t_sum = 0
        for num in nums:
            t_sum += num
        l_sum = 0
        for i in range(len(nums)):
            if t_sum - l_sum - nums[i] == l_sum :
                return i
            else:
                l_sum += nums[i]
        return -1
        