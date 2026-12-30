class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # two pointer Solution
        left = 0
        while left<len(nums):
            i = left
            for j in range(i+1, len(nums)):
                if nums[i] + nums [j] == target:
                    return [i,j]
                if nums[i] == nums[j]:
                    left = j
            left += 1

        return [i,j]
