class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        l,r = 0,len(intervals)
        while (l<r):
            m = (l+r)//2
            if intervals[m][0]< newInterval[0]:
                l = m+1
            else:
                r=m
        intervals.insert(l,newInterval)
        # print(intervals)
        ans=[]
        for i in range(len(intervals)):
            if not ans:
                ans.append(intervals[i])
            if ans[-1][1] >= intervals[i][0]:
                ans[-1]=[ans[-1][0],max(intervals[i][1],ans[-1][1])]
            else:
                ans.append(intervals[i])

        
        return ans

        