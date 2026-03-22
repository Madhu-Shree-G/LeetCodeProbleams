from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i, value in enumerate(nums):
            complement = target - value
            if complement in d:
                return [d[complement], i]
            d[value] = i
