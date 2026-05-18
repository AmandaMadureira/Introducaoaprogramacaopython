contador_letras = lambda lista: [len(x) for x in lista]

lista_animais = ["Cachorro", "Gato", "elefante"]
print(contador_letras(lista_animais))

soma = lambda a, b: a + b
subtracao = lambda a, b: a - b

print(soma(10, 5))
print(subtracao(10, 5))