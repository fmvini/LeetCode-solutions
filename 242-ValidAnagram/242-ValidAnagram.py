# Last updated: 11/12/2026, 11:19:33
1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3
4        if len(s) != len(t):
5            return False
6
7        frequencia = {}
8
9        for c in s:
10            frequencia[c] = frequencia.get(c, 0) + 1
11
12        for c in t:
13            if c not in frequencia or frequencia[c] == 0:
14                return False
15
16            frequencia[c] -= 1 
17
18        return True
19
20
21