class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref,suf = 1,1
        pref_ar = [1] * len(nums)
        suf_ar = [1] * len(nums)

        #fill pref
        for i in range(len(nums)):
            pref = pref * nums[i]
            pref_ar[i] = pref

        #print(pref_ar)

        #fill suf
        for i in range(len(nums)-1,-1,-1):
            suf = suf * nums[i]
            suf_ar[i] = suf
        #print(suf_ar)
        ans = [0] * len(nums)
        for i in range(len(nums)):
            if i > 0 and i < len(nums) -1:
                #print(pref_ar[i-1] * suf_ar[i+1])
                ans[i] = pref_ar[i-1] * suf_ar[i+1]
            elif i > 0:
                ans[i] = pref_ar[i-1]
            else:
                ans[i] = suf_ar[i+1]
        return ans

        