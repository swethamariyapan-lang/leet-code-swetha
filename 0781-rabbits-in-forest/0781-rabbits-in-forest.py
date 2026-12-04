class Solution:
    def numRabbits(self, answers: List[int]) -> int:
        count = {}
        total = 0

        for x in answers:
            count[x] = count.get(x, 0) + 1

        for x, c in count.items():
            group = x + 1
            total += ((c + group - 1) // group) * group

        return total