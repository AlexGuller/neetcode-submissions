class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()
        def backtrack(startIdx, tot, currArr):
            if tot == target:
                res.append(currArr.copy())
            for i in range(startIdx, len(nums)):
                if i > startIdx and nums[i] == nums[i - 1]:
                    continue
                if nums[i] + tot > target:
                    break
                currArr.append(nums[i])
                backtrack(i, tot + nums[i], currArr)
                currArr.pop()
        backtrack(0, 0, [])
        return res