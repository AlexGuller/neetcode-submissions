class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        mid = len(nums) // 2
        lt = self.sortArray(nums[mid:])
        rt = self.sortArray(nums[:mid])
        ltI = 0
        rtI = 0
        res = []
        while ltI < len(lt) and rtI < len(rt):
            if lt[ltI] <= rt[rtI]:
                res.append(lt[ltI])
                ltI += 1
            else:
                res.append(rt[rtI])
                rtI += 1
        res += lt[ltI:]
        res += rt[rtI:]
        return res