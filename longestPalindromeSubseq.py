class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        memo = {}
        x = s[::-1]
        n = len(s)
        m = len(x)
        def solve(i,j):
            if i==0 or j==0:
                return 0
            if (i,j) in memo:
                return memo[(i,j)]
            if s[i-1] == x[j-1]:
                memo[(i,j)] = 1 + solve(i-1,j-1)
            else:
                memo[(i,j)] = max((solve(i,j-1)),solve(i-1,j))
            return memo[(i,j)]
        return solve(n,m)
