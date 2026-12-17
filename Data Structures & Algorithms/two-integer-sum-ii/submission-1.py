class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        i = 0
        j = n - 1
        curr_sum = 0

        while i < j:
            curr_sum = nums[i] + nums[j]
            if curr_sum == target :  #here we also needed that index[1] <  index[2] and that is already suppported by while loop i < j
                return [i+1 ,j+1]
            elif curr_sum > target :
                j -=1
            else:
                i+=1