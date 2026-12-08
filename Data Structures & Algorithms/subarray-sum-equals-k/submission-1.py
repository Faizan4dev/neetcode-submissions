class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix_sum = 0
        ans = 0
        needed = 0
        mapp = {0:1}

        for i in range(n):
            prefix_sum += nums[i]
            needed = prefix_sum - k
            if needed in mapp:
                ans += mapp[needed]
            if prefix_sum in mapp:
                mapp[prefix_sum] +=1
            else:
                mapp[prefix_sum] = 1

        return ans

            
