class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            numbers[i] = (numbers[i], i + 1)
        i = 0
        j = len(numbers) - 1
        res = []
        
        while i < j:
            sum = numbers[i][0] + numbers[j][0]

            if sum < target:
                i += 1
            elif sum > target:
                j -= 1
            else:
                res.append(numbers[i][1])
                res.append(numbers[j][1])
                break
        return res
