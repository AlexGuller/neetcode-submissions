class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        nums.sort()
        def backtrack(startIdx, currArr):
            if len(currArr) == len(nums):
                return
            for i in range(startIdx, len(nums)):
                if i > startIdx and nums[i] == nums[i - 1]:
                    continue
                currArr.append(nums[i])
                res.append(currArr.copy())
                backtrack(i + 1, currArr)
                currArr.pop()
        backtrack(0, [])
        return res
