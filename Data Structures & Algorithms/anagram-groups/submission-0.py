class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # use counter as key
        s_dict = {}
        for s in strs:
            tmp = [0 for i in range(26)]
            for c in s:
                tmp[ord(c) - ord('a')] += 1
            s_tuple = tuple(tmp)
            if s_dict.get(s_tuple):
                s_dict[s_tuple].append(s)
            else:
                s_dict[s_tuple] = [s]
        result = [i for i in s_dict.values()]

        return result