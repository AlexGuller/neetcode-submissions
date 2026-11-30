class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += str(len(word)) + "#" + word
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded = []
        counter = 0
        while counter < len(s):
            lenWord = ""
            while s[counter] != '#':
                lenWord += s[counter]
                counter += 1
            counter += 1
            decoded.append(s[counter:counter + int(lenWord)])
            counter += int(lenWord)
        return decoded