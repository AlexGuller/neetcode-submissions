class Solution:
    def findMin(self, nums: List[int]) -> int:
        lt = 0
        rt = len(nums) - 1
        while lt <= rt:
            mid = (lt + rt) // 2
            if lt == rt:
                return nums[lt]
            elif nums[mid] > nums[rt]:
                lt = mid + 1
            else:
                rt = mid
        return -1