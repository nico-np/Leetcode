class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        res: set[int] = set()
        ordenados: list[int] = []
        for n in nums:
            if n not in res:
                res.add(n)
                ordenados.append(n)
        nums[:] = ordenados
        return len(nums)