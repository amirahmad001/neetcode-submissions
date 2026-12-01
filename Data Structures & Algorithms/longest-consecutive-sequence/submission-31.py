class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        max_l = 0
        for num in nums:
            #check if start
            if num -1 not in numset:
                length = 1
                while(num + length) in numset:
                    length += 1
                max_l = max(max_l,length)
        return max_l
        