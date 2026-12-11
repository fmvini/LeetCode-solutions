# Last updated: 11/12/2026, 11:55:54
1class Solution:
2    def isPalindrome(self, x: int) -> bool:
3        if x < 0:
4            return False
5
6        x = str(x)
7        y = x[::-1]
8        
9        return x == y