class Solution:
    def scoreOfString(self, s: str) -> int:
        sum = 0
        n = len(s)
        for left in range(n-1):
            right = left + 1
            sum += abs(ord(s[left]) - ord(s[right]))
        return sum


