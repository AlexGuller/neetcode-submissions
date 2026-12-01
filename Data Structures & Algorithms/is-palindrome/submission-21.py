class Solution:
    def isPalindrome(self, s: str) -> bool:
        alnumStr = ""
        for c in s:
            if c.isalnum():
                alnumStr += c.lower()
        return alnumStr == alnumStr[::-1]