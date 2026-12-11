# Last updated: 11/12/2026, 12:11:05
1class Solution:
2    def fizzBuzz(self, n: int) -> list[str]:
3        res = []
4
5        for i in range(1, n + 1):
6            if i % 15 == 0:
7                res.append("FizzBuzz")
8            elif i % 3 == 0:
9                res.append("Fizz")
10            elif i % 5 == 0:
11                res.append("Buzz")
12            else:
13                res.append(str(i))
14
15        return res