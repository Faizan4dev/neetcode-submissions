class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        # Step 1:cleanup pahse-- Replace invalid numbers (greater than n , or -ive)
        for i in range(n):
            if nums[i] < 1 or nums[i] > n:
                nums[i] = n + 1  #replacing with n+1 that with n+1 so it would be automatically ignored in marking phase cuz we only mark 0 < nums > n

        # Step 2: Mark existing numbers using negative signs 
        for i in range(n):
            num = abs(nums[i]) #took absolute value cuz marking turns values -ive but we need to check them later

            if num > n:
                continue

            idx = num - 1

            if nums[idx] > 0:
                nums[idx] = -nums[idx]

        # Step 3: Find the first unmarked index
        for i in range(n):
            if nums[i] > 0:
                ans = i + 1
                return ans

        return n + 1  #in case no marked value found then return next positive