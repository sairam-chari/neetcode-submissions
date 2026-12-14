class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n0 = 0
        p = 1
        ans=[]
        for n in nums:
            if n == 0:
                n0+=1
                if n0>1:
                    return [0]*len(nums)
            else:
                p = p*n
        for n in nums:
            if n0:
                if n==0:
                    ans.append(p)
                else:
                    ans.append(0)
            else:
                ans.append(p//n)
        return ans
            
        