class Solution:
    def isValid(self, s: str) -> bool:
        d: dict[str, str] = {"(" : ")" , "{" : "}" , "[" : "]" }
        abiertos: list[str] = []
        for letra in s:
            if letra in d:
                abiertos.append(letra)
            else:
                if len(abiertos) == 0 or d[abiertos[-1]] != letra:
                    return False
                else:
                    abiertos.pop()
        return len(abiertos) == 0