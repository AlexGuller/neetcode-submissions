import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        lt = 0
        rt = len(nums) - 1
        while lt <= rt:
            r = random.randint(lt, rt)
            nums[r], nums[rt] = nums[rt], nums[r]
            currP = lt
            for i in range(lt, rt):
                if nums[i] <= nums[rt]:
                    nums[currP], nums[i] = nums[i], nums[currP]
                    currP += 1
            nums[currP], nums[rt] = nums[rt], nums[currP]
            if currP == len(nums) - k:
                return nums[currP]
            elif currP < len(nums) - k:
                lt = currP + 1
            else:
                rt = currP - 1
        return -1