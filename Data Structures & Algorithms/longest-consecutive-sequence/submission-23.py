class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return 1
        s = {}
        nums_set = set(nums)
        for i in nums_set:
            if i-1 not in nums_set:
                s[i] = {i}
            
        for i in list(s.keys()):
            sl = i
            while sl+1 in nums_set:
                s[i].add(sl+1)
                sl+=1

        maxi = -1
        for i in s:
            maxi = max(len(s[i]),maxi)
        
        return maxi
