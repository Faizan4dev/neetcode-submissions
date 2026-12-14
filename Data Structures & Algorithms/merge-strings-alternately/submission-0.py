class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = len(word1)
        m = len(word2)
        merged = ""
        i = 0
        j = 0
        while True:
            if i < n :
                merged += word1[i]
                i +=1
            if j < m :
                merged += word2[j]
                j+=1
            if i == n and j==m:
                return merged
