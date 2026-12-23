# Receber dados do usuário
nome = input("Qual o seu nome? ")
salario_base = float(input("Qual seu salário base? R$"))
bonus = float(input("Qual o valor do seu bônus? R$"))

# Cálculos
salario_bruto = salario_base + bonus 
desconto = salario_bruto * (8/100)
salario_liquido = salario_bruto - desconto 

# Exibição na tela 
print(f"O funcionário {nome}, tem um salário bruto de R${salario_bruto:.2f}, teve um desconto de R${desconto:.2f} e seu salário líquido foi de R${salario_liquido:.2f}.")