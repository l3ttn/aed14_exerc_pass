import hashlib
import os

contas = {}


def gerar_hash(senha_texto):
    salt = os.urandom(16)
    hash_gerado = hashlib.pbkdf2_hmac("sha256", senha_texto.encode(), salt, 100_000)
    return hash_gerado, salt


def conferir_senha(senha_texto, salt, hash_guardado):
    tentativa = hashlib.pbkdf2_hmac("sha256", senha_texto.encode(), salt, 100_000)
    return tentativa == hash_guardado


def criar_conta():
    print("Criar conta")
    usuario = input("Usuario: ")

    if usuario in contas:
        print("Esse usuario ja existe.")
        return

    senha = input("Senha: ")
    hash_gerado, salt = gerar_hash(senha)
    contas[usuario] = {"hash": hash_gerado, "salt": salt}
    print("Conta criada!")


def fazer_login():
    print("Login")
    usuario = input("Usuario: ")
    senha = input("Senha: ")

    registro = contas.get(usuario)
    if registro and conferir_senha(senha, registro["salt"], registro["hash"]):
        print("Login realizado com sucesso!")
    else:
        print("Usuario ou senha incorretos :(")


while True:
    print("\n1. Criar conta")
    print("2. Login")
    print("9. Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        criar_conta()
    elif opcao == "2":
        fazer_login()
    elif opcao == "9":
        break
