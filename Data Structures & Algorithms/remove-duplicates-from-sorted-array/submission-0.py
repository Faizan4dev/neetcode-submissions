class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        looked = {}
        n = len(nums)
        k = 0

        for i in range(n):
            if nums[i] not in looked:
                looked[nums[i]] = 1
                nums[k] = nums[i]
                k +=1
            else:
                continue
        return k
            
