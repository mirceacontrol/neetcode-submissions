class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            i = 0
            freqs = {}
            while i < len(s):
                if s[i] in freqs:
                    freqs[s[i]] += 1
                else:
                    freqs[s[i]] = 1
                i += 1
            i = 0
            while i < len(s):
                if t[i] in freqs:
                    freqs[t[i]] -= 1
                    if freqs[t[i]] == 0:
                        del freqs[t[i]]
                i += 1
            if freqs:
                return False      
            else:
                return True   

        