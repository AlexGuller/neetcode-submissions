class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        nums.sort()
        def backtrack(currArr, startIdx):
            if len(currArr) == len(nums):
                return
            for i in range(startIdx, len(nums)): # 2, 2, 2
                if i > startIdx and nums[i] == nums[i - 1]:
                    continue
                currArr.append(nums[i])
                res.append(currArr.copy())
                backtrack(currArr, i + 1)
                currArr.pop()
            return
        backtrack([], 0)
        return res