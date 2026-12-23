# Receber dados do usuário 
num = int(input("Digite um número inteiro: "))

resto = num % 2

# Estrutura de decisão
if (resto == 0): 
    print(f"O número {num} é par.")
else:
    print(f"O número {num} é ímpar.")