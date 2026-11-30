class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        mid = len(nums) // 2
        lt = self.sortArray(nums[:mid])
        rt = self.sortArray(nums[mid:])
        lI = 0
        rI = 0
        res = []
        while lI < len(lt) and rI < len(rt):
            if lt[lI] <= rt[rI]:
                res.append(lt[lI])
                lI += 1
            else:
                res.append(rt[rI])
                rI += 1
        res += lt[lI:]
        res += rt[rI:]
        return res