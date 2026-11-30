class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lastIdx = {}
        lt = 0
        rt = 0
        maxStr = 0
        while rt < len(s):
            if s[rt] in lastIdx:
                lt = max(lt, lastIdx[s[rt]] + 1)
            maxStr = max(maxStr, rt - lt + 1)
            lastIdx[s[rt]] = rt
            rt += 1
        return maxStr