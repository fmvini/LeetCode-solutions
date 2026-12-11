# Last updated: 11/12/2026, 11:11:32
1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3
4        if len(t) != len(s):
5            return False
6
7        for i in range(len(s)):
8            if s.count(t[i]) != t.count(t[i]):
9                return False
10
11        return True            
12