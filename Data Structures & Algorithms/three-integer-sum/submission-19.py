class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []

        for k in range(len(nums)):
            if k > 0 and nums[k] == nums[k - 1]:
                continue

            if nums[k] > 0:
                break

            target = -nums[k]
            i, j = k + 1, len(nums) - 1

            while i < j:
                curr_sum = nums[i] + nums[j]

                if curr_sum == target:
                    ans.append([nums[k], nums[i], nums[j]])
                    i += 1
                    j -= 1

                    while i < j and nums[i] == nums[i - 1]:
                        i += 1

                    while i < j and nums[j] == nums[j + 1]:
                        j -= 1

                elif curr_sum > target:
                    j -= 1
                else:
                    i += 1

        return ans
        