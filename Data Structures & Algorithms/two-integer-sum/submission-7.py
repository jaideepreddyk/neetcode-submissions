class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # two pointer Solution
        left, right = 0,1
        while left<len(nums):
            right = left + 1
            while right<len(nums):
                if nums[left] + nums [right] == target:
                    return [left,right]
                if nums[left] == nums[right]:
                    left = right                    
                right += 1

        return [left,right]
