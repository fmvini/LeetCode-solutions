# Last updated: 11/12/2026, 12:55:53
1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3        vistos = {}
4
5        for i, num in enumerate(nums):
6
7            correspondente = target - num
8
9            if correspondente in vistos:
10                return [vistos[correspondente], i]
11            
12            vistos[num] = i