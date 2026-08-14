# Módulo usado para metrificar o tempo de execução de um algoritmo
# Uso -> python3 -m timeit
import timeit

# Algoritmo de complexidade O(n) -> Linear
def soma(n):
    soma = 0 
    for i in range(n + 1):
        soma += i
    return soma

resultado = soma(10)
print(resultado)
# --------------------------------------------------------------------------------
# Implementação do algoritmo de complexidade O(1) -> Constante

def somar_constante(n):
    return (n * (n + 1)) // 2

resultado_constante = somar_constante(10)
print(resultado_constante)