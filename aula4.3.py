a = float(input("Digite a primeira nota: "))
while a > 10:
    a = float(input("Você digitou errado. Digite novamente a primeira nota: "))
b = float(input("Digite a segunda nota: "))
while b > 10:
    b = float(input("Você digitou errado. Digite novamente a segunda nota: "))
c = float(input("Digite a terceira nota: "))
while c > 10:
    c = float(input("Você digitou errado. Digite novamente a terceira nota: "))
d = float(input("Digite a quarta nota: "))
while d > 10:
    d = float(input("Você digitou errado. Digite novamente a quarta nota: "))

media = (a + b + c + d) / 4

print(f"A sua média foi: {media}")