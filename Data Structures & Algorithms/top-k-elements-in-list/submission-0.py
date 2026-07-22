class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq, l = {}, []
        bucket = [[] for i in range(len(nums) + 1)]
        for n in nums:
            freq[n] = 1 + freq.get(n, 0)
        for n, c in freq.items():
            bucket[c].append(n)
        result = []
        for sub in reversed(bucket):
            for x in reversed(sub):
                result.append(x)
                if len(result) == k:
                    break
            if len(result) == k:
                break
        return result