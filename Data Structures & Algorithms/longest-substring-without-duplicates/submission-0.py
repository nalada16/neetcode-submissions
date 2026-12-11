class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        longest = 0
        head = 0

        for i, w in enumerate(s):
            while w in seen:
                seen.remove(s[head])
                head += 1
            # w not in seen
            seen.add(w)
            longest = max(longest, i - head + 1)
            
        return longest
