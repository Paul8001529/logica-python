# Receber dados do usuário 
distancia_percorrida = float(input("Qual a distância total percorrida? "))
consumo_medio = float(input("Qual o consumo médio do carro em km/l?  "))
preco_atual = float(input("Qual o preço atual do combustível? "))

# Cálculos 
result_consumido = distancia_percorrida / consumo_medio
result_total = result_consumido * preco_atual

# Exibição na tela
print(f"Você precisará de {result_consumido:.2f} litros e gastará R${result_total:.2f}")
