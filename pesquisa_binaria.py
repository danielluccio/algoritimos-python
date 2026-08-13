# Como eu faria para encontrar um valor dentro de uma lista em O(n) Linear
def busca_elemento(lista: list, elemento: int) -> int:
    for indice, e in enumerate(lista):
        if e == elemento:
            return indice
    return None

resultado_busca_linear = busca_elemento([1, 2, 3, 4, 5, 6], 4)
print(resultado_busca_linear)

