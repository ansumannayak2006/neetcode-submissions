class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        numSet = set(nums)

        resdict = collections.defaultdict(list)

        for i in numSet:
            if i-1 not in numSet:
                resdict[i]=set()
        for i in resdict:
            si = i+1
            while si in numSet:
                resdict[i].add(si)
                si+=1
        
        maxi = float('-inf')
        for i in resdict:
            if len(resdict[i]) > maxi:
                maxi = len(resdict[i])
        
        return maxi+1