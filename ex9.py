logs = [
    "2024-01-15 08:23:11 INFO 192.168.0.1 Login realizado com sucesso",
    "2024-01-15 08:45:02 WARNING 10.0.0.5 Tentativa de acesso negada",
    "2024-01-15 09:01:33 ERROR 45.33.32.156 Forca bruta detectada",
    "2024-01-15 09:15:44 ERROR 45.33.32.156 Multiplas tentativas de login",
    "2024-01-15 09:30:21 INFO 192.168.0.2 Arquivo baixado",
    "2024-01-15 10:02:10 ERROR 198.51.100.7 Porta de scan detectada",
    "2024-01-15 10:14:55 WARNING 172.16.0.3 CPU acima de 90%",
    "2024-01-15 10:33:40 ERROR 45.33.32.156 Tentativa de escalonamento",
    "2024-01-15 11:00:05 INFO 192.168.0.1 Logout realizado",
    "2024-01-15 11:22:18 ERROR 198.51.100.7 Payload malicioso bloqueado",
    "LOG CORROMPIDO SEM FORMATO",
    "2024-01-15 12:00:00 CRITICAL 10.0.0.9",
    "2024-01-15 12:45:30 WARNING 10.0.0.5 Disco quase cheio",
]
 
contagem = {"INFO": 0, "WARNING": 0, "ERROR": 0}
erros_por_ip = {}
logs_ok = []
logs_ruins = []
 
for log in logs:
    try:
        partes = log.split(" ", 4)
 
        if len(partes) < 5:
            raise ValueError("log incompleto")
 
        nivel = partes[2]
        ip = partes[3]
        mensagem = partes[4]
 
        if nivel not in ["INFO", "WARNING", "ERROR"]:
            raise ValueError("nivel invalido")
 
        contagem[nivel] = contagem[nivel] + 1
 
        if nivel == "ERROR":
            if ip not in erros_por_ip:
                erros_por_ip[ip] = 0
            erros_por_ip[ip] = erros_por_ip[ip] + 1
 
        logs_ok.append({"nivel": nivel, "ip": ip, "mensagem": mensagem})
 
    except ValueError as e:
        logs_ruins.append(log)
        print(f"log com problema: {log} -> {e}")
 
print()
print("--- RELATORIO ---")
print()
print(f"total de logs: {len(logs)}")
print(f"logs validos: {len(logs_ok)}")
print(f"logs com erro: {len(logs_ruins)}")
print()
print(f"INFO: {contagem['INFO']}")
print(f"WARNING: {contagem['WARNING']}")
print(f"ERROR: {contagem['ERROR']}")
 
print()
print("erros por ip:")
for ip in erros_por_ip:
    print(f"  {ip} -> {erros_por_ip[ip]} erro(s)")
 
ip_maior = ""
maior = 0
for ip in erros_por_ip:
    if erros_por_ip[ip] > maior:
        maior = erros_por_ip[ip]
        ip_maior = ip
 
print()
print(f"ip com mais erros: {ip_maior} com {maior} erros")