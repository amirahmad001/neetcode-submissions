class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = [0] * len(nums)
        suff = [0] * len(nums)
        pr = 1
        suf = 1
        for i in range(len(nums)):
            pref[i] = pr*nums[i]
            pr = pref[i]
        
        for i in range(len(nums)-1,-1,-1):
            suff[i] = suf*nums[i]
            suf = suff[i]

        ans = [0] * len(nums)
        for i in range(len(nums)):
            if i != 0 and i != len(nums)-1:
                ans[i] = pref[i-1] * suff[i+1]
            elif i == 0:
                ans[i] = suff[i+1]
            else:
                ans[i] = pref[i-1]
        return ans

        