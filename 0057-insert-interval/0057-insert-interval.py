class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        intervals.append(newInterval)
        intervals.sort()
        r1=[intervals[0]]
        for i in range(1,len(intervals)):
            if r1[-1][1]>=intervals[i][0]:
                r1[-1][1]=max(r1[-1][1],intervals[i][1])
            else:
                r1.append(intervals[i])
        return r1            