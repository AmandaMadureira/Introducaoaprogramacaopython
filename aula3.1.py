a = int(input("Digite o primmeiro valor: "))
b = int(input("Digite o segundo valor: "))
c = int(input("Digite o terceiro valor: "))

if a > b and a > c:
    print(f"O maior número é {a}")

elif b > a and b > c:
    print(f"O maior número é {b}")

else:
    print(f"O maior número é {c}")

print("Fim do programa")