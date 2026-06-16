opcoes = ["Calabresa", "Mussarela", "Frango com Catupiry", "Portuguesa"]

votos = [0, 0, 0, 0]

votos_validos = 0
votos_invalidos = 0

print("URNA DE VOTAÇÃO")

while True:
    print("Opções da enquete:")

    for i in range(len(opcoes)):
        print(f"{i + 1} - {opcoes[i]}")

    print("0 - Encerrar votação")

    voto = int(input("Digite o número da sua opção: "))

    if voto == 0:
        break

    elif 1 <= voto <= len(opcoes):
        votos[voto - 1] += 1
        votos_validos += 1
        print("Voto registrado com sucesso!")

    else:
        votos_invalidos += 1
        print("Voto inválido!")

print("APURAÇÃO")

for i in range(len(opcoes)):
    print(f"{opcoes[i]}: {votos[i]} voto(s)")

print(f"Total de votos válidos: {votos_validos}")
print(f"Total de votos inválidos: {votos_invalidos}")

maior_votos = votos[0]
indice_vencedor = 0

for i in range(1, len(votos)):
    if votos[i] > maior_votos:
        maior_votos = votos[i]
        indice_vencedor = i

print(f"Opção vencedora: {opcoes[indice_vencedor]}")
print(f"Quantidade de votos: {maior_votos}")