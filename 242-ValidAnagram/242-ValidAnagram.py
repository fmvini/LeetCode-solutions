# Last updated: 11/12/2026, 11:15:33
1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3
4        if len(t) != len(s):
5            return False
6
7        frequencia = {}
8
9        for char in s:
10            frequencia[char] = frequencia.get(char, 0) + 1
11
12        for char in t:
13            if char not in frequencia or frequencia[char] == 0:
14                return False
15            
16            frequencia[char] -= 1
17        
18        return True
19
20
21