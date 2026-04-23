inventario = []
 
while True:
    print("\n--- INVENTARIO DE ATIVOS ---")
    print("[1] Cadastrar ativo")
    print("[2] Listar ativos")
    print("[3] Buscar por IP")
    print("[4] Alterar status")
    print("[5] Remover ativo")
    print("[6] Sair")
 
    opcao = input("\nEscolha: ")
 
    if opcao == "1":
        try:
            nome = input("Nome: ")
            tipo = input("Tipo (servidor/estacao/switch/roteador): ")
            if tipo not in ["servidor", "estacao", "switch", "roteador"]:
                raise ValueError("tipo invalido")
            ip = input("IP: ")
            for ativo in inventario:
                if ativo["ip"] == ip:
                    raise ValueError("IP ja cadastrado")
            status = input("Status (ativo/inativo): ")
            if status not in ["ativo", "inativo"]:
                raise ValueError("status invalido")
            inventario.append({"nome": nome, "tipo": tipo, "ip": ip, "status": status})
            print("Ativo cadastrado com sucesso!")
        except ValueError as e:
            print(f"Erro: {e}")
 
    elif opcao == "2":
        if len(inventario) == 0:
            print("Nenhum ativo cadastrado.")
        else:
            print()
            print(f"{'#':<4} {'Nome':<20} {'Tipo':<12} {'IP':<16} {'Status'}")
            print("-" * 60)
            for i, ativo in enumerate(inventario, 1):
                print(f"{i:<4} {ativo['nome']:<20} {ativo['tipo']:<12} {ativo['ip']:<16} {ativo['status']}")
 
    elif opcao == "3":
        try:
            ip = input("Digite o IP: ")
            encontrado = None
            for ativo in inventario:
                if ativo["ip"] == ip:
                    encontrado = ativo
                    break
            if encontrado is None:
                raise ValueError("ativo nao encontrado")
            print(f"\nNome  : {encontrado['nome']}")
            print(f"Tipo  : {encontrado['tipo']}")
            print(f"IP    : {encontrado['ip']}")
            print(f"Status: {encontrado['status']}")
        except ValueError as e:
            print(f"Erro: {e}")
 
    elif opcao == "4":
        try:
            ip = input("IP do ativo: ")
            encontrado = None
            for ativo in inventario:
                if ativo["ip"] == ip:
                    encontrado = ativo
                    break
            if encontrado is None:
                raise ValueError("ativo nao encontrado")
            novo_status = input("Novo status (ativo/inativo): ")
            if novo_status not in ["ativo", "inativo"]:
                raise ValueError("status invalido")
            encontrado["status"] = novo_status
            print("Status atualizado!")
        except ValueError as e:
            print(f"Erro: {e}")
 
    elif opcao == "5":
        try:
            ip = input("IP do ativo a remover: ")
            encontrado = None
            for ativo in inventario:
                if ativo["ip"] == ip:
                    encontrado = ativo
                    break
            if encontrado is None:
                raise ValueError("ativo nao encontrado")
            inventario.remove(encontrado)
            print("Ativo removido!")
        except ValueError as e:
            print(f"Erro: {e}")
 
    elif opcao == "6":
        print("Encerrando...")
        break
 
    else:
        print("Opcao invalida.")