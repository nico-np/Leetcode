class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        res: list[list[int]] = []
        intervals.sort()
        auxiliar: list[int] = intervals[0]
        for i in range(1, len(intervals)):
            if auxiliar[1] >= intervals[i][0]:
                auxiliar = [auxiliar[0], max(auxiliar[1], intervals[i][1])]
            else:
                res.append(auxiliar)
                auxiliar = intervals[i]
        res.append(auxiliar)
        return res