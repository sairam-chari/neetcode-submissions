class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strsa = []
        for i in range(len(strs)):
            strsa.append([sorted(strs[i]),i])
        strsa.sort()
        ans=[]
        for i in strsa:
            if not ans:
                ans.append([strs[i[1]]])
            elif sorted(ans[-1][0]) == i[0]:
                ans[-1].append(strs[i[1]])
            else:
                ans.append([strs[i[1]]])
        return ans
        
            


        
        