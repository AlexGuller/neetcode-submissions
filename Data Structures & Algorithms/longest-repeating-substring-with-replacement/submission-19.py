class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freqs = collections.defaultdict(int)
        maxFreq = 0
        longest = 0
        lt = 0
        rt = 0
        while rt < len(s):
            freqs[s[rt]] += 1
            maxFreq = max(maxFreq, freqs[s[rt]])
            while rt - lt + 1 - maxFreq > k:
                freqs[s[lt]] -= 1
                lt += 1
            longest = max(longest, rt - lt + 1)
            rt += 1
        return longest