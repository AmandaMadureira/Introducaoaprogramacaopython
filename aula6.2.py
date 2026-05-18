conjunto = {1, 2, 3, 4, 5}
conjunto2 = {5, 6, 7, 8}

conjunto_uniao = conjunto.union(conjunto2)
print(f"A união dos conjuntos é: {conjunto_uniao}")

conjunto_interseccao = conjunto.intersection(conjunto2)
print(f"A intersecção dos conjuntos é: {conjunto_interseccao}")

conjunto_diferenca1 = conjunto.difference(conjunto2)
print(f"A diferença entre o conjunto 1 e 2 é: {conjunto_diferenca1}")

conjunto_diferenca2 = conjunto2.difference(conjunto)
print(f"A diferença entre o conjunto 2 e 1 é: {conjunto_diferenca2}")

conjunto_diferenca_simetrica = conjunto.symmetric_difference(conjunto2)
print(f"A diferença simétrica entre o conjunto 1 e 2 é: {conjunto_diferenca_simetrica}")