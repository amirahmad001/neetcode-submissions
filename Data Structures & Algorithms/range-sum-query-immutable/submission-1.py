class NumArray:

    def __init__(self, nums: list[int]):
        self.nums = nums
        self.pf_sum = self.pref_sum(nums)

    def sumRange(self, left: int, right: int) -> int:
        left = self.pf_sum[left] - self.nums[left]
        return self.pf_sum[right] - left
    
    def pref_sum(self,nums: list[int]):
        pr_sum = [0]*len(self.nums)
        #r_sum = 0
        pr_sum[0] = self.nums[0]
        for i in range(1,len(nums)):
            pr_sum[i] = self.nums[i] + pr_sum[i-1]
        return pr_sum

        


        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)