class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        p, r = 1, 1
        for i in range(len(nums)):
            if i > 0:
                p *= nums[i - 1]
                res[i] *= p
        
        for i in range(len(nums) - 1, -1, -1):
            if i < len(nums) - 1:
                r *= nums[i + 1]
                res[i] *= r 
        return res