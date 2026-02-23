def hash_string(string):
    hash_value = 0
    for char in string:
        hash_value = (hash_value * 31) + ord(char)
    return hash_value

def decrypt(encrypted_texto, key):
    decrypted_texto = ""
    for char in encrypted_texto:
        decrypted_char = chr((ord(char) - key) % 256)
        decrypted_texto += decrypted_char
    return decrypted_texto

senha = "1234"
tentativa = input("Digite a senha para descriptografar o arquivo: ")
if hash_string(senha) == hash_string(tentativa):
    print("Acesso permitido")
    nome=input("Informe o nome do arquivo que deseja descriptografar: ")
    with open(nome, "r") as arquivo:
     texto = arquivo.read()

    key = 5 # Define key before it's used
    decrypted_text = decrypt(texto, key)
    print("Texto descriptografado:", decrypted_text)

else:
    print("Acesso negado")