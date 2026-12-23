# Receber dados do usuário 
ano_atual = int(input("Qual o ano atual? ")) 
ano_nascimento= int(input("Qual o ano em que a pessoa nasceu? "))

# Estrutura de decisão
result = ano_atual - ano_nascimento 

if (result >= 18): 
    print("A idade da pessoa é maior ou igual a 18 anos. Ela pode tirar a CNH.")
else: 
    print(f"A idade dessa pessoa é menor que 18 anos. Ela não pode tirar a CNH.")