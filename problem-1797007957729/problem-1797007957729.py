# Last updated: 11/12/2026, 13:52:37
1class Solution:
2    def countPartitions(self, nums: List[int]) -> int:
3        total = sum(nums)
4
5        return len(nums) - 1 if total % 2 == 0 else 0