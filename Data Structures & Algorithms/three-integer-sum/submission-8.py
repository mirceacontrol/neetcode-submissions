class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(nums)):
            for j in range (i, len(nums)):
                if nums[i] > nums[j]:
                    nums[i], nums[j] = nums[j], nums[i]

        for i in range(len(nums)):
            l,r = i + 1, len(nums)-1
            if i == 0 or nums[i] != nums[i - 1]:
                while l < r:
                    
                    if nums[l] + nums[r] == -nums[i]:
                        res.append([nums[i], nums[l], nums[r]]) if [nums[i], nums[l], nums[r]] not in res else None
                        r -= 1
                        l += 1
                        continue
                    if nums[l] + nums[r] > -nums[i]:
                        r -= 1
                    else:
                        l += 1

        return res