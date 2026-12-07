class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = dict()
        for word in strs:
            s_word = "".join(sorted(word))
            if s_word not in group:
                group[s_word] = []
            group[s_word].append(word)
        return list(group.values())
        