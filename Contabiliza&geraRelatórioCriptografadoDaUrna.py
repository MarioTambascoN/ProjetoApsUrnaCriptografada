votos = 0
nome = input("Nome do Arquivo: ")
arq = open(nome, "w")
print("Arquivo criado")
arq.close()

def encrypt(text, key):
    encrypted_text = ""
    for char in text:
        encrypted_char = chr((ord(char) + key) % 256)
        encrypted_text += encrypted_char
    return encrypted_text

key=5 # Moved key definition here

num = int(input("Informe o número da Urna:\n "))
arq = open(nome, "a")
texto = encrypt(("RELATÓRIO DE VOTAÇÃO \n Urna: " + str(num) + "\n VOTOS"),key)
arq.write(texto.lower() + "\n\n")
arq.close()

joao = 0
maria = 0
gustavo = 0
raphael = 0
nulo = 0
branco = 0

while True:
    num = int(input("Pressione 1 para votar ou qualquer número para sair: "))
    if num == 1:
        votos += 1
        num = int(input("Selecione o candidato desejado digitando o número do candidato:\n 1 João\n 2 Maria\n 3 Gustavo\n 4 Raphael\n Qualquer número para Branco\n 0 para Nulo\n"))
        if num == 1:
            joao += 1
            arq = open(nome, "a")
            texto = encrypt((f"{votos} - João "), key)
            arq.write(texto.lower() + "\n")
            arq.close()
            print("Voto computado!")
        elif num == 2:
            maria += 1
            arq = open(nome, "a")
            texto = encrypt((f"{votos} - Maria "),key)
            arq.write(texto.lower() + "\n")
            arq.close()
            print("Voto computado!")
        elif num == 3:
            gustavo += 1
            arq = open(nome, "a")
            texto = encrypt((f"{votos} - Gustavo "),key)
            arq.write(texto.lower() + "\n")
            arq.close()
            print("Voto computado!")
        elif num == 4:
            raphael += 1
            arq = open(nome, "a")
            texto = encrypt((f"{votos} - Raphael "),key)
            arq.write(texto.lower() + "\n")
            arq.close()
            print("Voto computado!")
        elif num == 0:
            nulo += 1
            arq = open(nome, "a")
            texto = encrypt((f"{votos} - Nulo "),key)
            arq.write(texto.lower() + "\n")
            arq.close()
            print("Voto computado!")
        else:
            branco += 1
            arq = open(nome, "a")
            texto = encrypt((f"{votos} - Branco "),key)
            arq.write(texto.lower() + "\n")
            arq.close()
            print("Voto computado!")
    else:
        break

def calcular_porcentagem(votos_candidato, total_votos):
    if total_votos > 0:
        return (votos_candidato / total_votos) * 100
    else:
        return 0

arq = open(nome, "a")
texto = encrypt((
    f"\n\nTotal de Votos: {votos}\n"
    f"João: {joao} votos - {calcular_porcentagem(joao, votos):.2f}%\n"
    f"Maria: {maria} votos - {calcular_porcentagem(maria, votos):.2f}%\n"
    f"Gustavo: {gustavo} votos - {calcular_porcentagem(gustavo, votos):.2f}%\n"
    f"Raphael: {raphael} votos - {calcular_porcentagem(raphael, votos):.2f}%\n"
    f"Nulo: {nulo} votos - {calcular_porcentagem(nulo, votos):.2f}%\n"
    f"Branco: {branco} votos - {calcular_porcentagem(branco, votos):.2f}%\n"
    ),key)
arq.write(texto.lower() + "\n")
arq.close()

print("Relatório gerado com sucesso!")