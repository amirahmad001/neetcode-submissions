class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums.sort()
        max_count = 1
        prev = nums[0]
        count = 1
        #print(nums)
        for i in range(1,len(nums)):
            if nums[i] == prev:
                continue
            elif nums[i] == prev + 1:
                count += 1
                prev = nums[i]
            else:
                count = 1
                prev = nums[i]
            max_count = max(max_count,count)
        return max_count
        