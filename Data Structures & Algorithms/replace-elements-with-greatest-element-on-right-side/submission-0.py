class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        ans = [0]*len(arr)
        rightMax = -1
        for val in range(len(arr)-1,-1,-1):
            ans[val] = rightMax
            rightMax = max(arr[val], rightMax)

        return ans


