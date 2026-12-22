class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        ptr1 = 0
        ptr2 = len(numbers) - 1

        while ptr1 < ptr2:
            num = numbers[ptr1] + numbers[ptr2]
            if num == target:
                return [ptr1+1, ptr2+1]
            elif num < target:
                ptr1 += 1
            else:
                ptr2 -= 1 

        return [1, 2]