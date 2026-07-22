class Solution:
    def trap(self, heights):
        n = len(heights)
        result, l, r ,maxL, maxR = 0, 1, n - 2, heights[0], heights[n - 1]
        while l <= r:
            print("start", l, r ,maxL, maxR)
            if maxL < maxR:
                if maxL - heights[l] > 0:
                    result += maxL - heights[l]
                else:
                    maxL = heights[l]
                l += 1
            else:
                if maxR - heights[r] > 0:
                    result += maxR - heights[r]
                else:
                    maxR = heights[r]
                r -= 1
            print("end", l, r ,maxL, maxR)
                       
        return result
