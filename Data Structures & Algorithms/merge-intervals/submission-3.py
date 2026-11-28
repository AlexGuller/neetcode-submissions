class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        lt = 0
        nxt = 1
        intervals.sort()
        
        while lt < len(intervals):
            leftVal = intervals[lt][0]
            rightVal = intervals[lt][1]
            nxt = lt + 1
            
            while nxt < len(intervals) and (
                leftVal == intervals[nxt][0] or  # [1,2] [1,3]
                intervals[nxt][1] <= rightVal or  # [1,4] [2,3]
                (rightVal <= intervals[nxt][1] and rightVal >= intervals[nxt][0])  # [1,4] [2,5]
            ):
                rightVal = max(rightVal, intervals[nxt][1])
                nxt += 1
                
            # [1,4][5,6]
            res.append([leftVal, rightVal])
            lt = nxt
            
        return res