class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        freq1 = Counter(s1)
        freq2 = collections.defaultdict(int)
        # setup original same length
        for i in range(len(s1)):
            freq2[s2[i]] += 1

        for i in range(len(s1), len(s2)):
            # compare orig
            if freq1 == freq2:
                return True
            # remove first val
            freq2[s2[i - len(s1)]] -= 1
            # remove that letter in general if we hit no freq
            if freq2[s2[i - len(s1)]] == 0:
                del freq2[s2[i - len(s1)]]
            # add future letter
            freq2[s2[i]] += 1
        return freq1 == freq2