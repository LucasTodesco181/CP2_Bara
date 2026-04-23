print("Calculadora Segura")
print("Digite 'sair' no primeiro numero para encerrar.")
print()
 
while True:
    entrada1 = input("Primeiro numero: ")
 
    if entrada1.lower() == "sair":
        print("Encerrando...")
        break
 
    try:
        n1 = float(entrada1)
        n2 = float(input("Segundo numero: "))
        op = input("Operacao (+, -, *, /): ")
 
        if op == "+":
            resultado = n1 + n2
        elif op == "-":
            resultado = n1 - n2
        elif op == "*":
            resultado = n1 * n2
        elif op == "/":
            resultado = n1 / n2
        else:
            raise ValueError("operacao invalida")
 
    except ValueError as e:
        print(f"Erro: {e}")
    except ZeroDivisionError:
        print("Erro: divisao por zero nao e permitida")
    else:
        print(f"Resultado: {n1} {op} {n2} = {resultado}")
    finally:
        print("Operacao processada.")
 
    print()