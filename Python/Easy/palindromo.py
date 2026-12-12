class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        resto: int = x
        res: int = 0
        while resto != 0:
            res *= 10
            res += (resto % 10)
            resto //= 10
        return res == x