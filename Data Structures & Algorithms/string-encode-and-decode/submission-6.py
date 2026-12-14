class Solution:

    def encode(self, strs: List[str]) -> str:
        pre=""
        for st in strs:
            pre += str(len(st)) + ","
        pre += "x,"
        for st in strs:
            pre += st
        return pre


    def decode(self, s: str) -> List[str]:
        lens = []
        s = s.split(",")
        for i in range(len(s)):
            if s[i] == "x":
                s = ",".join(s[i+1:])
                break
            else:
                lens.append(int(s[i]))
            
        ans = []
        b = 0
        for l in lens:
            ans.append(s[b:b+l])
            b+=l
        return ans

            

