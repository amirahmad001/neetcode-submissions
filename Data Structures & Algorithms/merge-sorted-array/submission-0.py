class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        l,r = 0,0
        ans = [0] * len(nums1)
        for i in range(len(nums1)):
            if r < n and l < m:
                if nums1[l] < nums2[r]:
                    ans[i] = nums1[l]
                    l += 1
                else:
                    ans[i] = nums2[r]
                    r += 1
            elif l < m:
                ans[i] = nums1[l]
                l += 1
            else:
                ans[i] = nums2[r]
                r += 1
        #print(ans)
        for i in range(len(nums1)):
            nums1[i] = ans[i]
        