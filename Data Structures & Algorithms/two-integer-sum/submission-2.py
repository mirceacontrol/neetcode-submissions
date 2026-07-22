class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        output = [0, 0]
        dic = {}
        n, i, j = len(nums), 0, len(nums) - 1
        while i < n:
            dif = target - nums[i]
            if nums[i] in dic:
                return [dic[nums[i]], i]
            else:
                dic[dif] = i
                i += 1
        return output