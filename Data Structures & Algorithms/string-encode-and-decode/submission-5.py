class Solution:

    def encode(self, strs: List[str]) -> str:
        arr = []
        for word in strs:
            leng = len(word)
            arr.append(str(leng))
            arr.append('#')
            arr.append(word)
        return "".join(arr)

    def decode(self, s: str) -> List[str]:
        ans = []
        j = 0
        while j <= len(s) - 1:
            i = j
            while s[i] != '#':
                i += 1
            leng = int(s[j:i])
            strs = s[ i +1 : i +1 + leng]
            ans.append(strs)
            j = (leng + i + 1)
        return ans