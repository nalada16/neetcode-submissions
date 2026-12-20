class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # counter: O(n), sort counter(nlogn)
        counts = Counter()
        for i in nums:
            counts[i] += 1
        
        li = [k for k, v in counts.most_common(k)]

        return li