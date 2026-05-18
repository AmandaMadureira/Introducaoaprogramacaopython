lista = [12, 10, 4, 6]
lista_animal = ["Gato", "Cachorro", "Elefante", "Lobo"]

lista_animal[0] = "Macaco" 
print(lista_animal)

tupla = (1, 10, 12, 14)
print(tupla)

print(len(tupla))
print(len(lista_animal))

print(type(tupla))

lista_animal = tuple(lista_animal)
print(type(lista_animal))