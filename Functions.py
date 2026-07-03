num1 = input("Digite um número: ")
num2 = input("Digite outro número: ")
op = input("Digite um operador (+, -, /, *): ")


while op not in ["+", "-", "/", "*"]:
    print("Operador inválido. Tente novamente.")
    op = input("Digite um operador (+, -, /, *): ")

if op == "+":
    resultado = float(num1) + float(num2)
elif op == "-":
    resultado = float(num1) - float(num2)
elif op == "/":
    resultado = float(num1) / float(num2)
elif op == "*":
    resultado = float(num1) * float(num2)
else:
    resultado = "Operador inválido"

print("O resultado é: ", resultado)


