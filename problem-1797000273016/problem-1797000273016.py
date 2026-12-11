# Last updated: 11/12/2026, 11:44:33
1class Solution:
2    def containsDuplicate(self, nums: list[int]) -> bool:
3        vistos = set()
4
5        for num in nums:
6            if num in vistos:
7                return True
8            else:
9                vistos.add(num)
10        return False