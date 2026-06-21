#Jogo da Forca utilizando Python

import random

#Criar uma lista de palavras que serão sorteadas
palavras = ["python", "programação", "computador", "desenvolvedor", "internet"]

#Escolhemos uma das palavras sorteadas
palavra_sorteada = random.choice(palavras)

#Criamos uma string com traços que representa as letras
palavras_escondida = "*" * len(palavra_sorteada)

#Criamos uma lista vazia para armazenar as letras que ja foram faladas
letras_adivinhadas = []

max_tentativas = 6

while True:
    #Mostra na tela a palavra escondida
    print(palavras_escondida)

    #Pedimos a jogador digitar uma letra
    letra = input("Digite uma letra:")

    #Verificamos se a letra ja foi digitada
    if letra in letras_adivinhadas:
        print("Você ja digitou esta letra. Tente outra por favor.")
        continue
    
    #Adicionar a letra a lista de letras digitadas
    letras_adivinhadas.append(letra)

    #Verificar se a letra digitada esta na palavra sorteada
    if letra in palavra_sorteada:
        lista = []

        for indice in range(len(palavra_sorteada)):
            if letra == palavra_sorteada[indice]:
                lista.append(letra)
            else:
                lista.append(palavras_escondida[indice])

        palavras_escondida = "".join(lista) #substitui * pela letra do jogador

    else: # letra não esta na palavra sorteada
            max_tentativas -= 1
            print(f"Letra não encontrada. Você tem mais {max_tentativas} tentativas.")

            #Verificamos se o jogador ganhou ou perdeu
    if palavras_escondida == palavra_sorteada:
                print("Parabéns, você ganhou!")
                break
    
    if max_tentativas == 0:
                print(f"Você perdeu. A palavra era {palavra_sorteada}")
                break
 
