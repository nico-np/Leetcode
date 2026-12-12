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



