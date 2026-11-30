class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def backtrack(startIdx, currArr, tot):
            if tot == target:
                res.append(currArr.copy())
            for i in range(startIdx, len(candidates)):
                if candidates[i] + tot > target:
                    break
                if i > startIdx and candidates[i] == candidates[i - 1]:
                    continue
                currArr.append(candidates[i])
                backtrack(i + 1, currArr, tot + candidates[i])
                currArr.pop()
        backtrack(0, [], 0)
        return res