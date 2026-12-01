class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        notFound = set(nums)
        maxCounter = 0
        for n in nums:
            counter = 1
            if n in notFound:
                notFound.remove(n)
                left = n - 1
                while left in notFound:
                    left -= 1
                    counter += 1
                right = n + 1
                while right in notFound:
                    right += 1
                    counter += 1
            maxCounter = max(counter, maxCounter)
        return maxCounter