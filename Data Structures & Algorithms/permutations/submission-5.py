class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(used, currArr):
            if len(used) == len(nums):
                res.append(currArr.copy())
                return
            for i in range(len(nums)):
                if nums[i] not in used:
                    used.add(nums[i])
                    currArr.append(nums[i])
                    backtrack(used, currArr)
                    used.remove(nums[i])
                    currArr.pop()
        backtrack(set(), [])
        return res