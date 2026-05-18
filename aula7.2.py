class Calculadora:

    def soma (self, a, b):
        return a + b

    def subtracao (self, a, b):
        return a - b

    def multiplicacao (self, a, b):
        return a * b

    def divisao (self, a, b):
        return a / b

    
calculadora = Calculadora()
print(calculadora.soma(10, 2))
print(calculadora.subtracao(5, 2))
print(calculadora.multiplicacao(100, 2))
print(calculadora.divisao(200, 10))