class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        result = 0
        for left in range( len(nums)):
            hash = set()
            for right in range(left, len(nums)):
                hash.add(nums[right])
                result += len(hash) * len(hash)
        return result
