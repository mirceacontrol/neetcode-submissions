class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        mini = nums[l]
        if nums[l] < nums[r]:
            return nums[l]
        while l <= r:
            m = (l + r) // 2
            print(m)
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m - 1
            mini = min(mini, nums[m])
        return mini
            
