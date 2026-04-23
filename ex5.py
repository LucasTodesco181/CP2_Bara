texto = input("Digite um texto: ")
 
texto = texto.lower()
palavras = texto.split()
 
contagem = {}
for palavra in palavras:
    palavra = palavra.strip(".,!?;:\"'()")
    if palavra != "":
        if palavra in contagem:
            contagem[palavra] = contagem[palavra] + 1
        else:
            contagem[palavra] = 1
 
ordenado = sorted(contagem.items(), key=lambda x: x[1], reverse=True)
 
print()
print("--- CONTAGEM DE PALAVRAS ---")
print()
 
for palavra, quantidade in ordenado:
    print(f"  {palavra}: {quantidade}")
 
print()
print(f"Palavra mais usada: '{ordenado[0][0]}' ({ordenado[0][1]} vezes)")