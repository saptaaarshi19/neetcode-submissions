class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        data = {}
        for i, num in enumerate(nums):
            req = target - num
            if req in data:
                return [data[req], i]
            data[num] = i
        return []