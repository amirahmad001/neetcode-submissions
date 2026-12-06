class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        r = m+n -1
        while m > 0 and n > 0:
            if nums1[m-1] > nums2[n-1]:
                #print("hello")
                nums1[r] = nums1[m-1]
                m -= 1
            else:
                #print('hi',r)
                nums1[r] = nums2[n-1]
                n -= 1
            r -= 1
        while  n > 0 :
            nums1[r] = nums2[n-1]
            n -= 1
            r -= 1