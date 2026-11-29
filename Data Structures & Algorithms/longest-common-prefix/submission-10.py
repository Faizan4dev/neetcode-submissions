class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        m = min(len(word) for word in strs)
        n = len(strs)
        result = ""

        if n ==1 :
            return strs[0]
        for i in range(m):
            match = False
            for j in range(1,n):
                if strs[0][i] == strs[j][i]:
                    match = True
                else:
                    match = False
                    break
            
            if match:
                result += strs[0][i]
            else:
                break
        return result




