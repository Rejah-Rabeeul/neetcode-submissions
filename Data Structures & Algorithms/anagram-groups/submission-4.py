class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        names = {}
        for char in strs:
            word = "".join(sorted(char))
            if word not in names:
                names[word] = []
            names[word].append(char)
        return list(names.values())