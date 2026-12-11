# Last updated: 11/12/2026, 13:21:36
1class Solution:
2    def lengthOfLastWord(self, s: str) -> int:
3        return len(s.strip().split()[-1])