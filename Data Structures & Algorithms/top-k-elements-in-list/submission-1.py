class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # counter: O(n), sort counter(nlogn)
        counts = Counter(nums)

        li = [i for i, _ in counts.most_common(k)]

        return li