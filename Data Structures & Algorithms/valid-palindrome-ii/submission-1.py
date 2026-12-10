class Solution:
    def validPalindrome(self, s: str) -> bool:
        n = len(s)
        i = 0
        j = n -1
        miss = False
        while i<j:
            if s[i] == s[j]:
                i +=1
                j -=1
            else:
                return self.isPalindrome(s, i,j-1) or self.isPalindrome(s,i+1,j)
        return True

    def isPalindrome(self , s ,left,right):
        while left < right:
            if s[left] == s[right]:
                left +=1
                right -=1
            else:
                return False
        return True