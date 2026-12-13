class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        largo: int = len(nums)
        d: dict[int, int] = {}
        for i in range(0, largo):
            complemento: int = target - nums[i]
            if complemento in d:
                return [i, d[complemento]]
            else:
                d[nums[i]] = i
        return []