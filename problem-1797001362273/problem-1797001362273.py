# Last updated: 11/12/2026, 12:02:42
1class Solution:
2    def reverseString(self, s: list[str]) -> None:
3        s[:] = s[::-1]