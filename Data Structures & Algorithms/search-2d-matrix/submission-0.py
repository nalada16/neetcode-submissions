class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # nums = [j for j in i for i in matrix]
        nums = [i for rows in matrix for i in rows]
        front = 0
        back = len(nums) - 1

        while front <= back:
            mid = (front + back) // 2
            if nums[mid] == target:
                return True
            elif nums[mid] < target:
                front = mid + 1
            else:
                back = mid - 1
        return False