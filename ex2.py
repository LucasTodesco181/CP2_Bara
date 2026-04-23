## Crie um programa que peça uma senha ao usuário repetidamente (usando while) 
# até que ela atenda TODOS os critérios: mínimo 8 caracteres,
#  pelo menos 1 letra maiúscula, pelo menos 1 letra minúscula, 
# pelo menos 1 número e pelo menos 1 caractere especial (!@#$%&*). 
# A cada tentativa inválida, informe quais critérios não foram atendidos.
# Use break para sair quando a senha for válida.
import re

def menu():
    print("A senha deve conter:")
    print("*No mínimo 8 caracteres")
    print("*Letra Maiúscula")
    print("*Letra Minúscula")
    print("*Caracteres especiais")
    print("*Números")
    print("----------------------")

##encontrados = re.findall(r'[^a-zA-Z0-9\s]', texto)
def _has_special_str(data: str):
    if re.findall(r'[^a-zA-Z0-9\s]', data) == []:
        return False    
    return True 
 
def main():
    count = 5

    while count != 0: 
        senha = input("Digite uma senha: ")

        has_8_char = 0
        has_lower_char = False
        has_upper_char = False
        has_special_char = False
        has_number = False
        
        for s in senha: 
            has_8_char += 1 
            if s.isupper():
                has_upper_char = True

            if s.islower():
                has_lower_char = True

            if _has_special_str(s):
                has_special_char = True

            if s.isdigit():
                has_number = True

        if has_upper_char and has_lower_char and has_8_char >= 8 and has_special_char and has_number:
            print("Senha válida")
            break
        print("Senha inválida")
        count -= 1 

        

menu()
main()