
# Saída esperada (frase 1):
# Frase: "Python para Seguranca"
# Vogais: 7
# Consoantes: 11

 
VOGAIS = "aeiouáéíóúâêîôûãõàèìòùäëïöü"
 
 
def contar(frase: str) -> tuple[int, int]:
    vogais = 0
    consoantes = 0
 
    for caractere in frase:
        letra = caractere.lower()       
 
        if letra in VOGAIS:             
            vogais += 1
        elif letra.isalpha():           
            consoantes += 1
        
 
    return vogais, consoantes
 
 
def exibir(frase: str) -> None:
    vogais, consoantes = contar(frase)
 
    print(f'Frase: "{frase}"')
 
    if vogais + consoantes == 0:
        print("  (nenhuma letra encontrada)\n")
        return
 
    barra_v = "█" * vogais
    barra_c = "█" * consoantes
 
    print(f"  Vogais:     {vogais:>3}  {barra_v}")
    print(f"  Consoantes: {consoantes:>3}  {barra_c}")
    print()
 
 

 
testes = [
    "Python para Seguranca",
    "Hello World 123!",
    "aeiou",
    "",
]
 
print("=" * 48)
print("      CONTADOR DE VOGAIS E CONSOANTES")
print("=" * 48)
print()
 
for frase in testes:
    exibir(frase)
 

 
print("=" * 48)
entrada = input("Digite sua frase: ")
exibir(entrada)