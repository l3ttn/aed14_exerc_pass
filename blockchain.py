import hashlib


def criar_bloco(conteudo, hash_anterior):
    juntos = conteudo + hash_anterior
    return hashlib.sha256(juntos.encode()).hexdigest()


def montar_cadeia(conteudos, hash_inicial="genesis"):
    cadeia = []
    anterior = hash_inicial
    for conteudo in conteudos:
        anterior = criar_bloco(conteudo, anterior)
        cadeia.append(anterior)
    return cadeia


cadeia = montar_cadeia(["primeiro conteudo", "segundo conteudo", "terceiro conteudo"])
print("Hash final (cadeia integra):")
print(cadeia[-1])

adulterada = montar_cadeia(["conteudo adulterado", "segundo conteudo", "terceiro conteudo"])
print("\nHash final (primeiro bloco adulterado):")
print(adulterada[-1])

print("\nOs hashes finais sao iguais?", cadeia[-1] == adulterada[-1])
