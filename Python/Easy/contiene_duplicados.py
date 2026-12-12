class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        largo: int = len(nums)
        conjunto: set[int] = set(nums)
        return len(conjunto) < largo