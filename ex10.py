import random

senhas = {
    "gmail": "MinhaS3nha!",
    "github": "Dev@2024Seguro",
    "banco_dados": "db123",
}

caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%&*"


def avaliar_forca(senha):
    tem_maiuscula = False
    tem_minuscula = False
    tem_numero = False
    tem_especial = False
    especiais = "!@#$%&*"

    for letra in senha:
        if letra.isupper():
            tem_maiuscula = True
        if letra.islower():
            tem_minuscula = True
        if letra.isdigit():
            tem_numero = True
        if letra in especiais:
            tem_especial = True

    if len(senha) < 8:
        return "Fraca"

    if tem_maiuscula and tem_minuscula and tem_numero and tem_especial:
        return "Forte"

    return "Media"


def gerar_senha(tamanho):
    senha_gerada = ""
    for i in range(tamanho):
        senha_gerada = senha_gerada + random.choice(caracteres)
    return senha_gerada


while True:
    print("\n1 - Cadastrar senha")
    print("2 - Listar servicos")
    print("3 - Buscar senha")
    print("4 - Gerar senha aleatoria")
    print("5 - Avaliar forca de todas")
    print("6 - Exportar relatorio")
    print("7 - Sair")

    try:
        opcao = int(input("opcao: "))
    except ValueError:
        print("Digite um numero!")
        continue

    if opcao == 1:
        servico = input("servico: ").strip().lower()
        senha = input("senha: ").strip()

        if servico in senhas:
            print("Erro: Servico ja cadastrado!")
        else:
            senhas[servico] = senha
            forca = avaliar_forca(senha)
            print("Cadastrado! Forca:", forca)

    elif opcao == 2:
        if len(senhas) == 0:
            print("Nenhum servico cadastrado.")
        else:
            for servico in senhas:
                print(servico)

    elif opcao == 3:
        servico = input("servico: ").strip().lower()

        if servico in senhas:
            print("Senha:", senhas[servico])
        else:
            print("Servico nao encontrado!")

    elif opcao == 4:
        try:
            tamanho = int(input("tamanho: "))
            if tamanho <= 0:
                print("Tamanho invalido!")
            else:
                nova_senha = gerar_senha(tamanho)
                print("Senha gerada:", nova_senha)
        except ValueError:
            print("Digite um numero!")

    elif opcao == 5:
        for servico in senhas:
            forca = avaliar_forca(senhas[servico])
            print(servico, "-", senhas[servico], "-", forca)

    elif opcao == 6:
        try:
            arquivo = open("senhas_relatorio.txt", "w", encoding="utf-8")
            for servico in senhas:
                forca = avaliar_forca(senhas[servico])
                arquivo.write(servico + " - " + senhas[servico] + " - " + forca + "\n")
            arquivo.close()
            print("Relatorio exportado com sucesso!")
        except Exception as erro:
            print("Erro ao exportar:", erro)

    elif opcao == 7:
        print("Encerrando...")
        break

    else:
        print("Opcao invalida!")