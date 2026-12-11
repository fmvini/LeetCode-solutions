# Last updated: 11/12/2026, 01:49:25
1class Solution:
2    def isValid(self, s: str) -> bool:
3        pilha = []
4
5        pares = {
6            "]":"[",
7            ")":"(",
8            "}":"{"
9        }
10
11        for i in s:
12            if i in pares:
13                if not pilha or pilha.pop() != pares[i]:
14                    return False
15            else:
16                pilha.append(i)
17
18        return not pilha