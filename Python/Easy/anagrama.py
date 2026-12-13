class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        d: dict[str, int] = {}
        for letra in s:
            d[letra] = d.get(letra, 0) + 1
        for letra in t:
            if d.get(letra, 0) == 0:
                return False
            else:
                d[letra] -= 1
        return True