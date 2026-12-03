class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet  = set(nums)
        longest = 0
        curr_len = 0

        for num in numSet:
            if num-1 not in numSet:
                start = num
                curr_len = 1
                while start+1 in numSet:
                    start +=1
                    curr_len +=1
                longest = max(curr_len , longest)
        return longest
                
                
                
        
