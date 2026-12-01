class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        mid = len(nums) // 2
        l = self.sortArray(nums[mid:])
        r = self.sortArray(nums[:mid])
        res = []
        lI = 0
        rI = 0
        while lI < len(l) and rI < len(r):
            if l[lI] < r[rI]:
                res.append(l[lI])
                lI += 1
            else:
                res.append(r[rI])
                rI += 1
        res += l[lI:]
        res += r[rI:]
        return res