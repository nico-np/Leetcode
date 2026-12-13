class Solution:
    def search(self, nums: list[int], target: int) -> int:
        inicio :int = 0
        fin :int = len(nums) - 1
        medio: int = fin // 2
        while inicio <= fin:
            medio = (inicio + fin) // 2
            if nums[medio] == target:
                return medio
            elif nums[medio] < target:
                inicio = medio + 1
            else:
                fin = medio - 1
        return - 1