class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reachable = [0]*len(nums)
        l = len(nums)
        reachable[0]=1
        for i in range(l):
            reach=nums[i]
            if not reachable[i]:
                continue
            for j in range(i,i+reach+1):
                j = min(j,l-1)
                reachable[j]=1

        if reachable[-1]==1:
            return True
        return False



        