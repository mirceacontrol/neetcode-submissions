class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxim = 0
        l = 0
        x = {}
        seq = {}
        for n in nums:
            x[n] = 1
        for i in x:
            if i - 1 not in x:
                k = 1
                while i + k in x:
                    k += 1
                maxim = max(k, maxim)
        return maxim