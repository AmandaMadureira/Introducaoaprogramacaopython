lista = [1, 10]
arquivo = open ("teste.txt" , "r")
try:
    texto = arquivo.read()
    divisao = 10 / 1
    numero = lista[1]

except BaseException as ex:
    print("Erro desconhecido. Erro: {}" .format(ex))
except ZeroDivisionError:
    print("Erro: Divisão por zero não é permitida.")
except IndexError:
    print("Erro desconhecido")
else:
    print("Executa quando não ocorre exceção")
finally:
    print("Sempre executa")
    print("Fechando arquivo")
    arquivo.close()
