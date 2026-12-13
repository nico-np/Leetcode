class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        res: list[int] = nums
        left: list[int] = []
        right: list[int] = []
        sum = 1
        for i in range(len(nums)):
            left.append(sum)
            sum *= nums[i]
        sumr = 1
        rev : list[int] = nums[::-1]
        for j in range(len(rev)):
              right.append(sumr)
              sumr *= rev[j]
        right = right[::-1]
        for i in range(len(nums)):
              res[i] = right[i]*left[i]
        print(res)
        return res   