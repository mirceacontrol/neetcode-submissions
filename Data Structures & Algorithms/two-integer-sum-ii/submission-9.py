class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers) - 1
        while i < j:
            i1 = abs(target - (numbers[i+1] + numbers[j]))
            j1 = abs(target - (numbers[i] + numbers[j-1]))
            if numbers[i] + numbers[j] == target:
                return [i+1, j+1]
            else:   
                if numbers[i] + numbers[j] > target:
                    j -= 1
                    continue
                else:
                    i += 1
                    continue 
                i += 1
                j -= 1     
        return [i+1, j+1]