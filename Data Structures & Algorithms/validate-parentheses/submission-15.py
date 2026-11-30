class Solution:
    def isValid(self, s: str) -> bool:
        match = {'}':'{', ')':'(', ']':'['}
        st = []
        for c in s:
            if c not in match:
                st.append(c)
            elif c in match:
                if not st or match[c] != st[-1]:
                    return False
                else:
                    st.pop()
        return len(st) == 0