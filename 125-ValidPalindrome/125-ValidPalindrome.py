# Last updated: 11/12/2026, 11:30:02
1class Solution:
2    def isPalindrome(self, s: str) -> bool:
3
4        s = s.lower()
5        s = ''.join(char for char in s if char.isalnum())
6        t = s[::-1]
7
8        for i in range(len(s)):
9            if s[i] != t[i]:
10                return False
11        return True
12