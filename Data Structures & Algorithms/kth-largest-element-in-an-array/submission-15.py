import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        lt = 0
        rt = len(nums) - 1
        while lt <= rt:
            r = random.randint(lt, rt)
            nums[r], nums[rt] = nums[rt], nums[r]
            p = lt
            for i in range(lt, rt):
                if nums[i] <= nums[rt]:
                    nums[p], nums[i] = nums[i], nums[p]
                    p += 1
            nums[p], nums[rt] = nums[rt], nums[p]
            if p == len(nums) - k:
                return nums[p]
            elif p > len(nums) - k:
                rt = p - 1
            else:
                lt = p + 1
        return -1