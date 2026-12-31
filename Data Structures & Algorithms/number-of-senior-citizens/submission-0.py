class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count_passengers = 0
        for value in details:
            if value[11:13] > "60":
                count_passengers += 1
        return count_passengers