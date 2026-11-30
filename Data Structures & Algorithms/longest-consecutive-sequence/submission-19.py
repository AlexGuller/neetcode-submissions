class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        notFound = set(nums)
        maxCounter = 0
        for n in nums:
            if n in notFound:
                counter = 1
                notFound.remove(n)
                #left
                left = n - 1
                while left in notFound:
                    notFound.remove(left)
                    left -= 1
                    counter += 1
                #right
                right = n + 1
                while right in notFound:
                    notFound.remove(right)
                    right += 1
                    counter += 1
                maxCounter = max(maxCounter, counter)
        return maxCounter