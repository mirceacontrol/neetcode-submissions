class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        freq = set()
        res = 0
        for i, c in enumerate(s):
            while c in freq:
                freq.discard(s[l])
                l += 1
            freq.add(c)
            res = max(res, i-l+1)
        return res
