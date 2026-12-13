class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        apariciones: dict[int, int] = {}

        for num in nums:
            apariciones[num] = apariciones.get(num, 0) + 1

        elementos: list[list[int]] = []

        for numero, aparicion in apariciones.items():
            elementos.append([aparicion, numero])

        elementos.sort(reverse=True)

        res: list[int] = []

        for i in range(k):
            res.append(elementos[i][1])

        return res
    