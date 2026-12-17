class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 0 
        for i in range(1, len(nums)):  #starts 1 cuz k=0 and we have to start comparsion
            if nums[i] != nums[k]:
                k +=1
                nums[k] = nums[i]
        return k+1

                
