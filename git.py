import hashlib


def hash_arquivo(conteudo):
    return hashlib.sha1(conteudo.encode()).hexdigest()


def comparar(rotulo, hash_a, hash_b):
    print(rotulo)
    if hash_a == hash_b:
        print("  -> Mesmo conteudo")
    else:
        print("  -> Conteudos diferentes")


arquivo1 = "hello world"
arquivo2 = "hello world"

comparar("Primeira comparacao:", hash_arquivo(arquivo1), hash_arquivo(arquivo2))

arquivo2 += "!"
comparar("Segunda comparacao:", hash_arquivo(arquivo1), hash_arquivo(arquivo2))
