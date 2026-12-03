class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        notFound = set(nums)
        maxCounter = 0
        for n in nums:
            counter = 1
            if n in notFound:
                notFound.remove(n)
                l = n - 1
                while l in notFound:
                    counter += 1
                    notFound.remove(l)
                    l -= 1
                r = n + 1
                while r in notFound:
                    counter += 1
                    notFound.remove(r)
                    r += 1
            maxCounter = max(maxCounter, counter)
        return maxCounter