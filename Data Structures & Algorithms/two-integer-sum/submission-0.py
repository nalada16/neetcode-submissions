class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # save as hash map
        # hashmap = {j : i for i, j in enumerate(nums)}
        hashmap = {}
        for i, num in enumerate(nums):
            key = target - num
            if key in hashmap:
                return [hashmap[key], i]
            hashmap[num] = i

        return []