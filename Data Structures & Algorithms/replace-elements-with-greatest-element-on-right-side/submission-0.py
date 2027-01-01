class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)-1,-1,-1):
            if i == len(arr) - 1:
                mtn,arr[i] = arr[i],-1
            else:
                temp = arr[i]
                arr[i] = mtn
                mtn = max(arr[i],temp)

        return arr

        