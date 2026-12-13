class Solution:
    def maxArea(self, height: list[int]) -> int:
        area: int = 0
        izq: int = 0
        der: int = len(height) - 1
        while izq < der:
            altura: int = min(height[der], height[izq])
            base: int = der - izq
            total: int = altura * base
            area = max(area, total)
            if height[izq] < height[der]:
                izq += 1
            else:
                der -= 1
        return area