import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        lt = 0
        rt = len(nums) - 1
        targetIdx = len(nums) - k
        while lt <= rt:
            # find pivot and put it at the end for comparison
            p = random.randint(lt, rt)
            nums[rt], nums[p] = nums[p], nums[rt]
            p = lt
            # loop through array and compare with pivot
            for i in range(lt, rt):
                if nums[i] <= nums[rt]:
                    nums[p], nums[i] = nums[i], nums[p]
                    p += 1
            # flip pivot with its index
            nums[p], nums[rt] = nums[rt], nums[p]
            if p == targetIdx:
                return nums[p]
            elif p < targetIdx:
                lt = p + 1
            else:
                rt = p - 1
        return -1