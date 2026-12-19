class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res =[]
        n = len(nums)

        for i in range(n):
            a = nums[i]
            if i > 0  and a == nums[i-1]:
                continue

            left , right = i+1 , n-1

            while left < right:
                threeSum = a + nums[left] + nums[right]
                if threeSum < 0 :
                    left +=1
                elif threeSum > 0:
                    right -=1
                else:
                    res.append([a , nums[left] , nums[right]])
                    right -=1
                    while nums[right] == nums[right+1] and left < right:
                        right -=1
        return res




