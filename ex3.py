
import re
 
PADRAO_IP = re.compile(
    r"^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$"
)
 
def ip_valido(ip: str) -> bool:
    match = PADRAO_IP.match(ip.strip())
    if not match:
        return False
    return all(0 <= int(octeto) <= 255 for octeto in match.groups())
 
 
LINHA  = "─" * 42
DUPLA  = "═" * 42
 
def cabecalho():
    print(f"\n{DUPLA}")
    print("   🌐  GERENCIADOR DE LISTA DE IPs")
    print(DUPLA)
 
def menu():
    print(f"\n{LINHA}")
    print("  [1] Adicionar IP")
    print("  [2] Remover IP")
    print("  [3] Listar todos")
    print("  [4] Buscar IP")
    print("  [5] Sair")
    print(LINHA)
 
def ok(msg):   print(f"  ok  {msg}")
def erro(msg): print(f"  erro  {msg}")
def info(msg): print(f"  ℹnfo   {msg}")
 
 

 
def adicionar(lista: list, ip: str) -> None:
    ip = ip.strip()
    if not ip_valido(ip):
        erro(f'"{ip}" não é um endereço IPv4 válido.')
        return
    if ip in lista:
        erro(f"{ip} já existe na lista (posição {lista.index(ip) + 1}).")
        return
    lista.append(ip)
    ok(f"{ip} adicionado na posição {len(lista)}.")
 
 
def remover(lista: list, ip: str) -> None:
    ip = ip.strip()
    if ip in lista:
        pos = lista.index(ip) + 1
        lista.remove(ip)
        ok(f"{ip} removido (estava na posição {pos}).")
    else:
        erro(f"{ip} não encontrado na lista.")
 
 
def listar(lista: list) -> None:
    print(f"\n{LINHA}")
    if not lista:
        info("A lista está vazia.")
        return
    print(f"  {'Pos':<6} {'Endereço IP'}")
    print(f"  {'─'*4:<6} {'─'*15}")
    for i, ip in enumerate(lista, start=1):
        print(f"  {i:<6} {ip}")
    print(f"{LINHA}")
    info(f"Total: {len(lista)} IP(s) cadastrado(s).")
 
 
def buscar(lista: list, ip: str) -> None:
    ip = ip.strip()
    if ip in lista:
        pos = lista.index(ip) + 1
        ok(f"{ip} encontrado na posição {pos}.")
    else:
        erro(f"{ip} não está na lista.")
 
 

 
def main():
    ips: list[str] = []
    cabecalho()
 
    while True:
        menu()
        opcao = input("  Escolha uma opção: ").strip()
 
        if opcao == "1":
            ip = input("  Digite o IP a adicionar: ")
            adicionar(ips, ip)
 
        elif opcao == "2":
            ip = input("  Digite o IP a remover: ")
            remover(ips, ip)
 
        elif opcao == "3":
            listar(ips)
 
        elif opcao == "4":
            ip = input("  Digite o IP a buscar: ")
            buscar(ips, ip)
 
        elif opcao == "5":
            print(f"\n{DUPLA}")
            print("  👋  Encerrando o gerenciador. Até mais!")
            print(DUPLA)
            break                        # ← sai do while True
 
        else:
            erro("Opção inválida. Digite um número de 1 a 5.")
 
 
if __name__ == "__main__":
    main()