import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        lt = 0
        rt = len(nums) - 1
        target = len(nums) - k
        while lt <= rt:
            p = random.randint(lt, rt)
            nums[rt], nums[p] = nums[p], nums[rt]
            p = lt
            for i in range(lt, rt):
                if nums[i] <= nums[rt]:
                    nums[p], nums[i] = nums[i], nums[p]
                    p += 1
            nums[p], nums[rt] = nums[rt], nums[p]
            if p == target:
                return nums[p]
            elif p < target:
                lt = p + 1
            else:
                rt = p - 1
        return -1