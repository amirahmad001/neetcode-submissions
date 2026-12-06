class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        temp = [0] * 3

        for num in nums:
            temp[num] += 1
        
        for i in range(len(nums)):
            while temp[0] != 0:
                nums[i] = 0
                temp[0] -= 1
                i += 1
            while temp[1] != 0:
                nums[i] = 1
                temp[1] -= 1
                i += 1
            while temp[2] != 0:
                nums[i] = 2
                temp[2] -= 1
                i += 1
        