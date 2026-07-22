class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        macs = 0
        for p in piles:
            if p > macs:
                macs = p
        minsteps = macs
        if len(piles) == h:
            return macs
        l, r = 1, macs
        while l <= r:
            hours = 0
            m = (l + r) // 2
            print("m", m, minsteps)
            for p in piles:
                hours = hours + math.ceil(p/m)
            if hours <= h and minsteps > m:
                minsteps = m
            print(hours)
            if hours > h:
                l = m + 1
            else:
                r = m - 1
        return minsteps
