class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # triplets where [n[i], n[j], n[k]] == 0
        # i, j ,k distinct
        # no dupes
        curr = 0
        nums.sort()
        res = []
        while curr < len(nums) - 2: # at least 3 number
            if nums[curr] > 0:
                break
            lt = curr + 1
            rt = len(nums) - 1
            while lt < rt:
                if nums[lt] + nums[rt] + nums[curr] == 0:
                    res.append([nums[lt], nums[rt], nums[curr]])
                    # skip dupes
                    while lt < rt and nums[lt] == nums[lt + 1]:
                        lt += 1
                    lt += 1
                    while lt < rt and nums[rt] == nums[rt - 1]:
                        rt -= 1
                    rt -= 1
                elif nums[lt] + nums[rt] + nums[curr] < 0:
                    lt += 1
                else:
                    rt -= 1
            while curr < len(nums) - 2 and nums[curr] == nums[curr + 1]:
                curr += 1
            curr += 1
        return res