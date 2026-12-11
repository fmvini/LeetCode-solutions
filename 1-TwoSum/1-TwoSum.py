# Last updated: 11/12/2026, 01:52:45
1class Solution:
2    def twoSum(self, nums: List[int], target: int) -> List[int]:
3        vistos = {}
4
5        for i, num in enumerate(nums):
6
7            complemento = target - num
8
9            if complemento in vistos:
10                return [vistos[complemento], i]
11
12            vistos[num] = i