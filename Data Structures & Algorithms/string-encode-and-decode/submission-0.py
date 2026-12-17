class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        sizes = []
        for s in strs:
            sizes.append(len(s))
        for sz in sizes:
            res.append(str(sz) + ";")
        res.append("#")
        res.extend(strs)

        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []

        sizes = []
        i = 0
        while s[i] != '#':
            j = 0
            while s[i + j] != ';':
                j += 1
            
            sz = int(s[i:i+j])
            sizes.append(sz)
            i += j + 1

        start = i + 1
        for sz in sizes:
            res.append(s[start : start + sz])
            start = start + sz

        return res    

        