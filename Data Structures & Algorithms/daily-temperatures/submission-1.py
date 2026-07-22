class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res, stak = [0]*len(temperatures), []
        days = 0
        for i, t in enumerate(temperatures):
            while stak and t > temperatures[stak[-1]]:
                stakT = stak.pop()
                res[stakT] = (i - stakT)
            stak.append(i)
        return res
