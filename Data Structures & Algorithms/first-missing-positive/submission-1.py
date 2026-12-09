class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        mapp = set(nums)
        n = len(nums)
        checker = list(range(1,n+2))
        print(checker)

        for i in range(n+1):
            if checker[i] not in mapp:
                return checker[i]
