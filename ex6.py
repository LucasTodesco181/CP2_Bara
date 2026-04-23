acessos = {
    "192.168.0.1",
    "10.0.0.5",
    "172.16.0.3",
    "45.33.32.156",
    "198.51.100.7",
    "192.168.0.10",
    "203.0.113.5"
}
 
blacklist = {
    "45.33.32.156",
    "198.51.100.7",
    "5.196.1.129",
    "91.108.4.10",
    "203.0.113.5"
}
 
detectados = acessos & blacklist
seguros = acessos - blacklist
nao_apareceram = blacklist - acessos
todos = acessos | blacklist
 
print("--- BLACKLIST DE IPs ---")
print()
 
print(f"IPs maliciosos detectados ({len(detectados)}):")
for ip in sorted(detectados):
    print(f"   {ip}")
 
print()
print(f"IPs seguros ({len(seguros)}):")
for ip in sorted(seguros):
    print(f"   {ip}")
 
print()
print(f"IPs da blacklist que nao apareceram ({len(nao_apareceram)}):")
for ip in sorted(nao_apareceram):
    print(f"   {ip}")
 
print()
print(f"Total de IPs unicos (acessos + blacklist): {len(todos)}")