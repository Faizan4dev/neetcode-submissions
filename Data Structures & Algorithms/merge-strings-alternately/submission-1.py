class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = len(word1)
        m = len(word2)
        merged = []
        i = 0
        j = 0
        while i<n or j<m:
            if i < n :
                merged.append(word1[i])
                i +=1
            if j < m :
                merged.append(word2[j])
                j+=1
            
        return "".join(merged)
