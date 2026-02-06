import random
import unicodedata
from forca_palavras import lista_palavras
from desenhos_forca import logo, estagios

def remover_acentos(texto):
    return ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )

# logo do jogo
print(logo)

# sorteia uma palavra da lista
palavra_escolhida = random.choice(lista_palavras)
palavra_escolhida_sem_acento = remover_acentos(palavra_escolhida.lower())
print(palavra_escolhida)

# Cria espaços vazios "____"
espaco_vazio = ""
tamanho_palavra = len(palavra_escolhida)
for posicao in range(tamanho_palavra):
    espaco_vazio += "_"
print("Palavra a adivinhar: " + espaco_vazio)

fim_de_jogo = False
letra_correta = []
vidas =  6
coracao = "\u2764"
letras_escolhidas = []
letras_erradas = []
print("Vidas: " + coracao * vidas)
print(estagios[6])

while not fim_de_jogo:
    exibir = ""
    escolha = input("Escolha uma letra: ").lower()
    escolha_sem_acento = remover_acentos(escolha)

    if escolha in letras_escolhidas:
        print(f"Você ja digitou a letra {escolha.upper()}\nTente outra letra" )  ### Letras ja escolhidas
    letras_escolhidas.append(escolha)
    print("Letras escolhidas: {}" .format('-' .join(letras_escolhidas).upper()))

    for i, letra in enumerate(palavra_escolhida_sem_acento):
        if letra == escolha_sem_acento:
            exibir += palavra_escolhida[i]
            letra_correta.append(escolha)
        elif letra in letra_correta:
            exibir += palavra_escolhida[i]
        else:
            exibir += "_"
    print("Palavra a adivinhar: " + exibir)

    if not "_" in exibir:
        fim_de_jogo = True
        print("Parabens! Você acertou a palavra e ganhou o jogo!")
        print(palavra_escolhida)

    if escolha not in letra_correta:
        vidas -= 1
        letras_erradas.append(escolha)
        print("A letra {} está errada".format(escolha.upper()))
        print("Vidas: " + coracao * vidas)
        if vidas == 0:
            print("Você Perdeu!")
            print(f"A palavras era: {palavra_escolhida}")
            fim_de_jogo = True
    else:
        print("Vidas: " + coracao * vidas)

    print(estagios[vidas])
