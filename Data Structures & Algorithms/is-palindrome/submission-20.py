class Solution:
    def isPalindrome(self, s: str) -> bool:
        alnumString = ""
        for c in s:
            if c.isalnum():
                alnumString += c.lower()
        return alnumString == alnumString[::-1]