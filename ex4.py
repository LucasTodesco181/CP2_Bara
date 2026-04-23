
alunos = []
 
print("Digite o nome e a nota de 5 alunos:")
print()
 

for i in range(5):
    nome = input(f"Nome do aluno {i+1}: ")
    nota = float(input(f"Nota do aluno {i+1}: "))
    alunos.append((nome, nota))  
 
print()
print("--- RESULTADOS ---")
print()
 

soma = 0
for aluno in alunos:
    soma = soma + aluno[1]
 
media = soma / 5
print(f"Media da turma: {media:.2f}")
 

maior_nota = alunos[0][1]
menor_nota = alunos[0][1]
nome_maior = alunos[0][0]
nome_menor = alunos[0][0]
 
for aluno in alunos:
    if aluno[1] > maior_nota:
        maior_nota = aluno[1]
        nome_maior = aluno[0]
    if aluno[1] < menor_nota:
        menor_nota = aluno[1]
        nome_menor = aluno[0]
 
print(f"Maior nota: {maior_nota} - {nome_maior}")
print(f"Menor nota: {menor_nota} - {nome_menor}")
 

print()
print("Alunos acima da media:")
for aluno in alunos:
    if aluno[1] > media:
        print(f"  {aluno[0]} - {aluno[1]}")