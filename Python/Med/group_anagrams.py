class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res: list[list[str]] = []
        anagramas: dict[str, list[str]] = {}

        for palabra in strs:
            clave: str = "".join(sorted(palabra)) # Todos los anagramas tienen una clave unica si los ordenamos.

            if anagramas.get(clave):
                anagramas[clave].append(palabra)
            else:
                anagramas[clave] = [palabra]

        for valor in anagramas.values():
            res.append(valor)