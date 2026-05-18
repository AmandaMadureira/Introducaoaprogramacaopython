import shutil

def escrever_arquivo (texto):
    arquivo = open ("Notas.txt", "w")
    diretorio = (r"C:\Users\Amanda\Documents\ESTUDOS 2026\PYTHON\CURSO INTRODUÇÃO À PROGRAMAÇÃO COM PYTHON")
    arquivo.write(texto)
    arquivo.close()

def atualizar_arquivo(nome_arquivo, texto):
    arquivo = open (nome_arquivo, "a")
    arquivo.write(texto)
    arquivo.close()

def ler_arquivo(nome_arquivo):
    arquivo = open(nome_arquivo, "r")
    texto = arquivo.read()
    print(texto)

def media_notas(nome_arquivo):
    arquivo = open(nome_arquivo, "r")
    aluno_nota = arquivo.read()
    aluno_nota = aluno_nota.split("\n")
    # print(aluno_nota)
    lista_media = []
    for x in aluno_nota:
        lista_notas = x.split(",")
        aluno = lista_notas[0]
        lista_notas.pop(0)
        print(aluno)
        print(lista_notas)
        media = lambda notas: sum([int(i) for i in notas]) / 4
        print(media(lista_notas))
        lista_media.append({aluno: media (lista_notas)})
    return lista_media

def copia_arquivo(nome_arquivo):
    import shutil
    shutil.copy(nome_arquivo, r"C:\Users\Amanda\Documents\ESTUDOS 2026\PYTHON")

def move_arquivo(nome_arquivo):
    shutil.move(nome_arquivo, r"C:\Users\Amanda\Documents\ESTUDOS 2026")

if __name__ == '__main__':
    # aluno = "Cesar 7, 9, 3, 8 \n"
    # atualizar_arquivo("Notas.txt", aluno)
    # lista_media = media_notas("Notas.txt")
    # print(lista_media)
    # copia_arquivo("Notas.txt")
    move_arquivo("Notas.txt")