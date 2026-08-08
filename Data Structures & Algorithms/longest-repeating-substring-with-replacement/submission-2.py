class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq={}
        res, l,maxim = 0, 0, 0
        for r in range(len(s)):
            windowLen = r-l + 1
            freq[s[r]] = freq.get(s[r], 0) + 1
            maxim = max(freq[s[r]], maxim)
            while windowLen-maxim > k:
                freq[s[l]] -= 1
                l += 1
                windowLen = r-l + 1
            res = max(windowLen, res) 
        return res
            