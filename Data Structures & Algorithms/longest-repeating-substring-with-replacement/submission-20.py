class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = collections.defaultdict(int)
        lt = 0
        rt = 0
        maxCounter = 0
        maxFreq = 0
        while rt < len(s):
            freq[s[rt]] += 1
            maxFreq = max(freq[s[rt]], maxFreq)
            # while we have too many characters to flip we need to make length smaller
            while rt - lt + 1 - maxFreq > k:
                freq[s[lt]] -= 1
                lt += 1
            maxCounter = max(maxCounter, rt - lt + 1)
            rt += 1
        return maxCounter