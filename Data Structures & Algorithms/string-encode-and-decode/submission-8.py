class Solution:

    def encode(self, strs: List[str]) -> str:
        enc = []
        for val in strs:
            leng = len(val)
            enc.append(f'{leng}#{val}')
        return "".join(enc)

    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0
        while i < len(s):
            j = i
            while s[i] != '#':
                i += 1
            leng = int(s[j:i])
            word = s[i+1 : i+1+leng]
            ans.append(word)
            i += leng + 1
        return ans
