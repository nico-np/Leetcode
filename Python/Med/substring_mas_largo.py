class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        inicio: int = 0
        fin: int = 0
        maximo_encontrado: int = 0
        while fin < len(s):
            if s[fin] not in s[inicio:fin]:
                fin += 1
                longitud_actual: int = fin - inicio
                maximo_encontrado = max(maximo_encontrado, longitud_actual)
            else:
                while s[fin] in s[inicio:fin]:
                    inicio += 1
        return maximo_encontrado