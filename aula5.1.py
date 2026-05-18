lista_animal = ["Cachorro", "Gato", "Elefante"]

if "Lobo" in lista_animal:
    print("Já existe o lobo na lista")
else:
    print("Não existe o lobo na lista. Será incluído.")
    lista_animal.append("Lobo")

print(lista_animal)

# Para remover algum da lista, podemos usar o pop ou o remove.

lista_animal.pop(0)
lista_animal.remove("Cachorro")

print(lista_animal)