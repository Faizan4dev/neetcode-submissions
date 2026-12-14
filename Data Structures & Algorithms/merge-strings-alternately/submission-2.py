class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = len(word1)
        m = len(word2)
        merged = []  #using list cuz strings are mutable and when need to append in strings then it costs much cuz everytime string is copied and new string is made
        i = 0
        j = 0
        while i<n or j<m:
            if i < n :
                merged.append(word1[i]) #it costs less than string append 
                i +=1
            if j < m :
                merged.append(word2[j])
                j+=1
            
        return "".join(merged) #changing array to required format string
