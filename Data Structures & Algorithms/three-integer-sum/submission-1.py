class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # fix num + 2 sum
        nums.sort()
        n = len(nums)
        
        result = []
        fixed = 0
        while fixed < n - 2:
            target = 0 - nums[fixed]
            p1 = fixed + 1
            p2 = n - 1

            while p1 < p2:
                num = nums[p1] + nums[p2] 
                if num == target:
                    result.append([nums[fixed], nums[p1], nums[p2]])
                    # handel repeat num
                    old_p1 = nums[p1]
                    p1 += 1
                    while nums[p1] == old_p1 and p1 < p2:
                        p1 += 1
                elif num > target:
                    p2 -= 1
                else:
                    p1 += 1
            
            old_fixed = nums[fixed]
            fixed += 1
            while nums[fixed] == old_fixed and fixed < n - 2:
                fixed += 1
            

        return result