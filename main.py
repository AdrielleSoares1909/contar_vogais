"""
    Contar vogais

    Peça uma palavra e conte quantas vogais ela possui."""



palavra = str(input("Digite uma palavra para saber quantas vogais ela tem: "))

contador = 0

vogais = ["a", "e", "i", "o", "u"]


for letra in palavra:  # para cada letra da palavra:
    if letra in vogais: # se a letra estiver nas vogais:
        contador += 1 #  contador += 1

print(contador)