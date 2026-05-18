a = int(input("Digite o primeiro valor: "))
b = int(input("Digite o segundo valor: "))

resto_a = a % 2
resto_b = b % 2

if resto_a == 0 or not resto_b > 0:
    print("Foi digitado um número par")
else:
    print("Não foi digitado um número par")