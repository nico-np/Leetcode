# 9. Palindrome
Dado un integer x , devolver true si x es palindromo

 

#### Ejemplo 1:

Input: x = 121   
Output: true  
Explanation: 121 se lee igual de principio a fin y viceversa

#### Ejemplo 2:

Input: x = -121  
Output: false  


#### Ejemplo 3:

Input: x = 10  
Output: false  

# 217. Contiene duplicados
Dado un arreglo de integer , devuelve true y al menos hay 1 elemento que se repita , y false si son todos distintos.

 

### Example 1:

Input: nums = [1,2,3,1]

Output: true

Explanation: El elemento 1 se repite en los indices 0 y 3

### Example 2:

Input: nums = [1,2,3,4]

Output: false

Explanation: Son todos distintos

### Example 3:

Input: nums = [1,1,1,3,3,4,3,2,4,2]

Output: true

# 13. Numeros romanos
Los numeros romanos son representados mediante 7 simbolos distintos: I, V, X, L, C, D y M.

I = 1  
V = 5  
X = 10  
L = 50  
C = 100  
D = 500  
M = 100  



    I puede ir antes de V (5) y X (10) para formar 4 y 9. 
    X puede ir antes de L (50) y C (100) para formar 40 y 90. 
    C puede ir antes de D (500) y M (1000) para formar 400 y 900.

Dado un simbolo romano , transformarlo en un integer

 

Example 1:

Input: s = "III"  
Output: 3   
Explanation: III = 3.

Example 2:

Input: s = "LVIII"  
Output: 58  
Explanation: L = 50, V= 5, III = 3.

Example 3:

Input: s = "MCMXCIV"  
Output: 1994   
Explanation: M = 1000, CM = 900, XC = 90 y IV = 4.

# 20. Parèntesis Vàlidos
Dado un string con solo los caracteres: '(', ')', '{', '}', '[' and ']', determina si el string es valido

El string es valido si:

    Parentesis abiertis deben ser cerrados por el mismo tipo de parentesis.
    Parentesis abiertos deben cerrarse en el orden correcto.
    Todo parentesis de "cierre" tiene su contraparte "abierto"

 

Example 1:

Input: s = "()"

Output: true

Example 2:

Input: s = "()[]{}"

Output: true

Example 3:

Input: s = "(]"

Output: false

# 121. Mejor tiempo para comprar y vender 'Stock'
Dado un arreglo 'precios' donde cada precio[i] representa el precio ese 'stock' en el dia i

Queres maximizar tu profit eligiendo un dia para comprar y un dia diferente para vender ese stock

Devolve el profit maximo que podes lograr mediante alguna transaccion.Sino podes lograr ningun profit devolve 0.

 

Example 1:

Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.

Example 2:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max profit = 0.

# 26. Remover duplicados de un array ordenado.

You are given an integer array nums sorted in non-decreasing order. Let k be the number of distinct elements in nums.

Your task is to:

    Modify nums in-place so that its first k elements contain each distinct value exactly once, in sorted order.
    Return k.

Only the first k elements of nums are checked. The remaining elements can have any value, and you do not need to change the length of the array.

Example 1:

Input: nums = [1,1,2]  
Output: 2, nums = [1,2,_]  
Explanation: Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).

Example 2:

Input: nums = [0,0,1,1,1,2,2,3,3,4]  
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]  
Explanation: Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).


# 704. Búsqueda binaria.
Given an array of integers nums which is sorted in ascending order, and an integer target, write a function to search target in nums. If target exists, then return its index. Otherwise, return -1.

You must write an algorithm with O(log n) runtime complexity.

 

Example 1:

Input: nums = [-1,0,3,5,9,12], target = 9  
Output: 4  
Explanation: 9 exists in nums and its index is 4

Example 2:

Input: nums = [-1,0,3,5,9,12], target = 2  
Output: -1  
Explanation: 2 does not exist in nums so return -1



# 242. Anagrama Válido
Given two strings s and t, return true if t is an anagram of s, and false otherwise.

 

Example 1:   
Input: s = "anagram", t = "nagaram"  

Output: true  

Example 2:  

Input: s = "rat", t = "car"  
 
Output: false

# 1. Two sum
You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.

 

Example 1:  
 
Input: nums = [2,7,11,15], target = 9  

Output: [0,1]

Explanation:

The sum of nums[0] and nums[1] is 2 + 7 = 9, which equals the target. Therefore, the indices [0, 1] are returned.

Example 2:

Input: nums = [3,2,4], target = 6

Output: [1,2]

Explanation:

The sum of nums[1] and nums[2] is 2 + 4 = 6, which equals the target. Therefore, the indices [1, 2] are returned.

Example 3:

Input: nums = [3,3], target = 6

Output: [0,1]

Explanation:

The sum of nums[0] and nums[1] is 3 + 3 = 6, which equals the target. Therefore, the indices [0, 1] are returned.

