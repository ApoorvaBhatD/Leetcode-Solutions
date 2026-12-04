class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len (s)
        
        for i in range (0,n):
            for j in range (i, n):
                if s[i]==s[n-1-i]:
                    return i
        return -1