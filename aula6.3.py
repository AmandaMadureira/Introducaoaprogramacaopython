conjunto_a = {1, 2, 3}
conjunto_b = {1, 2, 3, 4, 5}

conjunto_subset = conjunto_a.issubset(conjunto_b)
print(f"A é um subconjunto de B: {conjunto_subset}")

conjunto_superset = conjunto_b.issuperset(conjunto_a)
print(f"B é um superconjunto de A: {conjunto_superset}")