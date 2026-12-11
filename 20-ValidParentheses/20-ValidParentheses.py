# Last updated: 11/12/2026, 13:00:23
1class Solution:
2    def isValid(self, s: str) -> bool:
3        pilha = []
4
5        pares = {
6            ")":"(",
7            "]":"[",
8            "}":"{"
9        }
10
11        for c in s:
12            if c in pares:
13                if not pilha or pilha.pop() != pares[c]:
14                    return False
15            else:
16                pilha.append(c)
17
18        return not pilha