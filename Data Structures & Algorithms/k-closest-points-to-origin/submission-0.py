import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = {}
        ct = 0
        for i in points:
            ed = i[0]*i[0] + i[1]*i[1]
            dist[ct] = ed
            ct+=1
        
        minm = float('inf')
        mini = None
        res = []
        for _ in range(k):
            for i,j in dist.items():
                if minm > j:
                    minm = j
                    mini = i
            res.append(points[mini])
            dist.pop(mini)
            minm = float('inf')
            mini = 0
        return res

