class Solution:
    def isHappy(self, n: int) -> bool:
        temp = n
        seen = set()
        while temp not in seen and temp != 1:
            seen.add(temp)
            squareTemp = 0
            while temp > 0:
                squareTemp += (temp % 10) ** 2
                temp //= 10
            temp = squareTemp
        return True if temp == 1 else False