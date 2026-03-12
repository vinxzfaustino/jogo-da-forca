palavra = "casa"
descoberta = "____"
tentativas = 5

print("JOGO DA FORCA")

while tentativas > 0 and descoberta != palavra:

    print("Palavra:", descoberta)
    letra = input("Digite uma letra: ")

    i = 0
    nova = ""

    while i < len(palavra):
        if palavra[i] == letra:
            nova = nova + letra
        else:
            nova = nova + descoberta[i]
        i = i + 1

    if nova == descoberta:
        tentativas = tentativas - 1
        print("Errou! Tentativas:", tentativas)
    else:
        descoberta = nova
        print("Acertou!")

if descoberta == palavra:
    print("Você ganhou!")
else:
    print("Você perdeu! A palavra era:", palavra)
