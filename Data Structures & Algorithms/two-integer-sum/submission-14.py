class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        comp = {}
        for i in range(len(nums)):
            comp[target - nums[i]] = i
        for i in range(len(nums)):
            if nums[i] in comp and i != comp[nums[i]]:
                return sorted([i, comp[nums[i]]])