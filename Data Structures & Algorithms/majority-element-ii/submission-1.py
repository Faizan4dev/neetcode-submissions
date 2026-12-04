class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        point = n//3
        result = {}
        ans = []

        for num in nums:
            if num not in result:
                result[num] = 1
            else:
                result[num] +=1
        
        for res in result:
            if result[res] > point:
                # print(res)
                ans.append(res)
        return ans
