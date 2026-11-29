import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # initialize left and right pointers to iterate
        lt = 0
        rt = len(nums) - 1
        # loop until we can't partition anymore
        while lt <= rt:
            # get our random pivot
            p = random.randint(lt, rt)
            # put random pivot at the end of the array
            nums[rt], nums[p] = nums[p], nums[rt]
            # restart p to find index of current pivot value
            p = lt
            for i in range(lt, rt):
                # if we found a bigger value we need to switch with the curr pivot
                if nums[i] <= nums[rt]:
                    nums[p], nums[i] = nums[i], nums[p]
                    p += 1
            # flip original pivot with the index we found for it
            nums[rt], nums[p] = nums[p], nums[rt]
            # comparisons
            if p == len(nums) - k:
                return nums[p]
            elif p > len(nums) - k:
                rt = p - 1
            else:
                lt = p + 1
        return -1