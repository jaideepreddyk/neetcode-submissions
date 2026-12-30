class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # two pointer Solution
        left = 0
        for i in range(left,len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] == nums[j]:
                    left = j
                    continue
                if nums[i] + nums [j] == target:
                    return [i,j]

        return [i,j]
